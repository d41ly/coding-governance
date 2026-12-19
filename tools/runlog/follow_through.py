#!/usr/bin/env python3
"""follow_through.py — the follow-through test: is a code comment's pointer followed ACROSS builds, the
figure that decides whether `annotations.grammar` stays `voluntary` (TOOL-dLinkedLibrary-7 S6, S7).

    python <this kit>/follow_through.py
    python <this kit>/follow_through.py --baseline <since>..<until> --after <since>..<until>
    python <this kit>/follow_through.py --fixture --plant <case>

A bound is an ISO-8601 stamp or epoch seconds. With no window the thirty days before now are measured.

WHAT IT COUNTS. The population is this clone's transcripts, found as `memory_measure.py` finds them,
each transcript file one call sequence read through `extract.py#resolve_session_tree` and
`extract.py#read_records`, a shell command split by `extract.py#extract_segments`. A QUALIFYING READ is
a Read, or a shell `cat`, `head`, `tail`, `grep`, `rg`, `sed`, `Get-Content` or `Select-String`, of a
code file (CODE_SUFFIXES) whose read region, the file at the last commit before the read, holds a
comment line citing an id or a `memory/` path. A FOLLOW is a later call, within FOLLOW_CALLS calls, naming
the cited path or a `memory/` file whose name holds the cited id. It counts CROSS-BUILD only where the
followed record's build is none of the `memory/builds/<slug>/` folders the sequence named before the
code read; the rest print as `same-build` and are not counted. The CONTROL is the same count for the
cites of the next qualifying file in path order that the sequence did not read.

THE VERDICT, given both windows: `insufficient` where either holds under MIN_READS reads or
MIN_SESSIONS sessions; `keep voluntary` where the after window's cross-build rate is at least the
baseline's plus MARGIN_POINTS and at least its own control's plus MARGIN_POINTS; else
`choose pushed-at-read`. It recommends: the owner's policy file sets the value.

WHAT IT DOES NOT CHECK. A comment is a line opening with a comment marker (COMMENT_RE), so a trailing
comment is not read; a shell read's region is the whole file; a command nested in `bash -c` is not
descended into, as `extract_segments` states. It prints counts only and writes nothing; `--fixture`
plants under a scratch directory of the system temp dir and removes it.
"""
import os
import pathlib
import posixpath
import re
import subprocess
import sys
import tempfile
import time
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import extract as ex  # noqa: E402
import memory_measure as mm  # noqa: E402  the population's project dirs and the fixture transcript writer
import model as mdl  # noqa: E402  the kit's one path fold
import runlog_lib as rl  # noqa: E402

# Each PINNED by TOOL-dLinkedLibrary-7 S7: the follow window, the exact window printed beside it, the
# verdict's margin in percentage points, and each window's floor.
FOLLOW_CALLS = 10
EXACT_CALLS = 3
MARGIN_POINTS = 2
MIN_READS = 200
MIN_SESSIONS = 10
WINDOW_DAYS = 30
# ponytail: a code file by its suffix, since a kit imports no sibling kit's lexer; widen when a reading misses one
CODE_SUFFIXES = (".py", ".sh", ".js", ".mjs", ".cjs", ".ts", ".ps1")
COMMENT_RE = re.compile(r"^\s*(?:#|//|/\*|\*|<!--)")
ID_RE = re.compile(r"\b[A-Z]{2,8}-[a-z][A-Za-z0-9]+-[0-9]+\b")
MEMORY_PATH_RE = re.compile(r"\bmemory/[A-Za-z0-9._/-]*[A-Za-z0-9_/-]")
BUILD_RE = re.compile(r"(?:^|/)memory/builds/([A-Za-z0-9-]+)/")
SHELL_READS = ("cat", "head", "tail", "grep", "rg", "sed", "get-content", "select-string")
SHELL_PATTERNS = ("grep", "rg", "sed", "select-string")
PATH_INPUTS = ("file_path", "notebook_path", "path")
READ_LIMIT = 2000
VERDICTS = ("keep voluntary", "choose pushed-at-read", "insufficient")


def derive_rel(word, cwd, top) -> str | None:
    """`word` as a path relative to the clone at `top`, or to a `.claude/worktrees/<name>` worktree of it,
    case kept; a relative word resolved against `cwd`; None where it lies outside both."""
    s = str(word or "").replace("\\", "/")
    if not s:
        return None
    m = re.match(r"/([A-Za-z])(/|$)", s)
    if m:
        s = f"{m.group(1)}:{s[2:]}"
    if not (s.startswith("/") or re.match(r"[A-Za-z]:", s)):
        if not cwd:
            return posixpath.normpath(s)
        s = f"{str(cwd).replace(chr(92), '/').rstrip('/')}/{s}"
    s = posixpath.normpath(s)
    key, top_key = mdl.derive_path_key(s), mdl.derive_path_key(top)
    if not key.startswith(top_key + "/"):
        return None
    rel = s[len(top_key) + 1:]
    tree = re.match(r"\.claude/worktrees/[^/]+/(.+)$", rel)
    return tree.group(1) if tree else rel


def read_tool_calls(tree) -> list:
    """`[[(t, name, input, cwd)]]`: each transcript file's tool calls in file order, one list per file."""
    files = {}
    for _src, file_no, _n, rec in ex.read_records(tree):
        msg = rec.get("message")
        content = msg.get("content") if isinstance(msg, dict) else None
        for block in content if isinstance(content, list) else ():
            if isinstance(block, dict) and block.get("type") == "tool_use" and isinstance(block.get("input"), dict):
                files.setdefault(file_no, []).append((ex.parse_time(rec.get("timestamp")), block.get("name"),
                                                      block["input"], rec.get("cwd")))
    return [files[k] for k in sorted(files)]


def derive_call_paths(name, inp, cwd, top) -> tuple:
    """`(paths, reads)`: every repo-relative path the call names, and those it reads as `(path, first, last)`
    lines, `last` None for the whole file."""
    paths, reads = [], []
    if name in ("Bash", "PowerShell") and isinstance(inp.get("command"), str):
        # a PowerShell command is folded before it is split, since `\` is no escape there (memory_measure.py)
        command = inp["command"].replace("\\", "/") if name == "PowerShell" else inp["command"]
        for words, _sep in ex.extract_segments(command):
            head = words[0].replace("\\", "/").rsplit("/", 1)[-1].lower() if words else ""
            if head == "cd" and len(words) > 1:
                cwd = f"{str(cwd or '').rstrip('/')}/{words[1]}" if not re.match(r"[A-Za-z]:|/", words[1]) else words[1]
                continue
            plain = [w for w in words[1:] if not w.startswith("-")]
            if head in SHELL_PATTERNS:
                plain = plain[1:]
            for w in words[1:]:
                rel = derive_rel(w, cwd, top) if ("/" in w or "." in w) else None
                if rel:
                    paths.append(rel)
                    if head in SHELL_READS and w in plain:
                        reads.append((rel, 1, None))
        return paths, reads
    for key in PATH_INPUTS:
        rel = derive_rel(inp.get(key), cwd, top) if isinstance(inp.get(key), str) else None
        if rel:
            paths.append(rel)
            if name == "Read":
                first = int(inp.get("offset") or 1)
                reads.append((rel, first, first + int(inp.get("limit") or READ_LIMIT) - 1))
    return paths, reads


def read_git_text(top, *argv) -> str | None:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    p = subprocess.run(["git", "-C", str(top), *argv], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=env, stdin=subprocess.DEVNULL)
    return p.stdout if p.returncode == 0 else None


def read_region_cites(top, rel, first, last, t, cache) -> tuple:
    """The ids and `memory/` paths the comment lines of `rel`'s lines `first`..`last` cite, the file as the
    last commit before `t` holds it; `()` where it is no code file or holds none there."""
    if not rel.endswith(CODE_SUFFIXES) or rel.startswith("memory/") or t is None:
        return ()
    sha = cache.setdefault(("rev", int(t)), (read_git_text(top, "rev-list", "-1", f"--before={int(t)}", "HEAD") or "").strip())
    if not sha:
        return ()
    text = cache.setdefault((sha, rel), read_git_text(top, "show", f"{sha}:{rel}"))
    lines = (text or "").splitlines()[first - 1:last]
    said = " ".join(ln for ln in lines if COMMENT_RE.match(ln))
    return tuple(dict.fromkeys(ID_RE.findall(said) + [p.rstrip("/.") for p in MEMORY_PATH_RE.findall(said)]))


def derive_followed(cites, calls, at, limit) -> str | None:
    """The first path of the calls after `at`, up to `limit` of them, that follows a cite: the cited
    `memory/` path or one under it, or a `memory/` file whose name holds the cited id; else None."""
    for paths in calls[at + 1:at + 1 + limit]:
        for p in paths:
            for c in cites:
                if (c.startswith("memory/") and (p == c or p.startswith(c + "/"))) or \
                        (not c.startswith("memory/") and p.startswith("memory/") and c in p.rsplit("/", 1)[-1]):
                    return p
    return None


def derive_follow_through(projects_root, main_worktree, window) -> dict:
    """S6 over the transcripts of `window`, `(from, to)`: `{reads, sessions, cross, same, exact, control}`,
    each a count of qualifying reads."""
    out = {"reads": 0, "sessions": 0, "cross": 0, "same": 0, "exact": 0, "control": 0}
    cache, found = {}, []
    for project in mm.derive_project_dirs(projects_root, main_worktree):
        for main in sorted(project.glob("*.jsonl")):
            tree = ex.resolve_session_tree(main.stem, projects_root) if ex.SID_RE.fullmatch(main.stem) \
                else ex.build_session_tree(main)
            hits = 0
            for calls in read_tool_calls(tree):
                named = [derive_call_paths(n, i, c, main_worktree) for _t, n, i, c in calls]
                seq = [p for p, _r in named]
                for at, ((t, _n, _i, _c), (_p, reads)) in enumerate(zip(calls, named)):
                    if not mm.check_in_window(t, window):
                        continue
                    for rel, first, last in reads:
                        cites = read_region_cites(main_worktree, rel, first, last or 10 ** 9, t, cache)
                        if cites:
                            builds = {m.group(1) for p in (q for ps in seq[:at] for q in ps) for m in [BUILD_RE.search(p)] if m}
                            found.append((rel, cites, seq, at, builds))
                            hits += 1
            out["sessions"] += hits > 0
    population = sorted({rel for rel, *_ in found})
    cites_of = {}
    for rel, cites, *_ in found:
        cites_of.setdefault(rel, cites)
    for rel, cites, seq, at, builds in found:
        out["reads"] += 1
        hit = derive_followed(cites, seq, at, FOLLOW_CALLS)
        build = BUILD_RE.search(hit) if hit else None
        if hit and build and build.group(1) in builds:
            out["same"] += 1
        elif hit:
            out["cross"] += 1
            out["exact"] += derive_followed(cites, seq, at, EXACT_CALLS) is not None
        seen = {p for ps in seq for p in ps}
        control = next((p for p in population[population.index(rel) + 1:] if p not in seen), None)
        chit = derive_followed(cites_of[control], seq, at, FOLLOW_CALLS) if control else None
        cbuild = BUILD_RE.search(chit) if chit else None
        out["control"] += bool(chit) and not (cbuild and cbuild.group(1) in builds)
    return out


def derive_rate(count, measured) -> float:
    return round(100.0 * count / measured["reads"], 1) if measured["reads"] else 0.0


def derive_verdict(baseline, after) -> str:
    """S7's verdict over two measured windows, each `derive_follow_through`'s dict."""
    if any(w["reads"] < MIN_READS or w["sessions"] < MIN_SESSIONS for w in (baseline, after)):
        return "insufficient"
    rate = derive_rate(after["cross"], after)
    if rate >= derive_rate(baseline["cross"], baseline) + MARGIN_POINTS and \
            rate >= derive_rate(after["control"], after) + MARGIN_POINTS:
        return "keep voluntary"
    return "choose pushed-at-read"


def render_window_line(window, m) -> str:
    return (f"follow-through · {mm.render_utc(window[0])}..{mm.render_utc(window[1])} · {m['reads']} reads · "
            f"cross-build {m['cross']} ({derive_rate(m['cross'], m)}%) · control {derive_rate(m['control'], m)}% · "
            f"same-build {m['same']} · within {EXACT_CALLS} calls {derive_rate(m['exact'], m)}% · {m['sessions']} sessions")


# ---------------------------------------------------------------------------------- the fixture

FIXTURE_CLOCK = "2026-06-01T00:00:00Z"
FX_CODE = "src/a.py"
FX_SPEC = "memory/builds/dX/spec/2026-01-01-spec-TOOL-dX-3.md"


def build_plant_calls(case) -> list:
    """AC6's read sequences: the build folder read first or not, the code read, then the cited spec."""
    code, spec = ("Read", {"file_path": FX_CODE}, 10), ("Read", {"file_path": FX_SPEC}, 10)
    filler = [("Bash", {"command": "echo working"}, 2)] * FOLLOW_CALLS
    return {"same-build": [("Read", {"file_path": "memory/builds/dX/README.md"}, 10), code, spec],
            "cross-build": [code, spec],
            "beyond-window": [code, *filler, spec]}[case]


def print_follow_fixture(case) -> int:
    """Plant `case` and print what the CLI prints: one window line, or for `verdicts` each planted pair's
    verdict line."""
    if case == "verdicts":   # AC7: planted windows, each a measured dict
        def build_window(reads, cross, control=0, sessions=MIN_SESSIONS):
            return {"reads": reads, "sessions": sessions, "cross": cross, "same": 0, "exact": 0, "control": control}
        pairs = (("rise", build_window(300, 18), build_window(300, 27, 15)),
                 ("under-margin", build_window(300, 18), build_window(300, 21, 15)),
                 ("short", build_window(MIN_READS - 1, 12), build_window(300, 27, 15)))
        for label, base, after in pairs:
            print(f"follow-through · {label} · after {derive_rate(after['cross'], after)}% · baseline "
                  f"{derive_rate(base['cross'], base)}% · control {derive_rate(after['control'], after)}% · "
                  f"{min(base['reads'], after['reads'])} reads · verdict {derive_verdict(base, after)}")
        return 0
    td = tempfile.TemporaryDirectory(prefix="runlog-follow-")
    try:
        repo = pathlib.Path(td.name) / "repo"
        for rel, text in ((FX_CODE, "# see TOOL-dX-3 for why\nx = 1\n"), (FX_SPEC, "# TOOL-dX-3\n"),
                          ("memory/builds/dX/README.md", "# dX\n")):
            (repo / rel).parent.mkdir(parents=True, exist_ok=True)
            (repo / rel).write_bytes(text.encode("utf-8"))
        clock = ex.parse_time(FIXTURE_CLOCK)
        env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
               "GIT_AUTHOR_DATE": f"{int(clock) - mm.DAY_SECONDS} +0000", "GIT_COMMITTER_DATE": f"{int(clock) - mm.DAY_SECONDS} +0000"}
        for argv in (["init", "-q"], ["add", "-A"], ["-c", "user.name=fx", "-c", "user.email=fx@fixture.invalid",
                                                    "-c", "commit.gpgsign=false", "commit", "-q", "--no-verify", "-m", "fx"]):
            subprocess.run(["git", "-C", str(repo), *argv], check=True, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=env, stdin=subprocess.DEVNULL)
        top = str(repo).replace("\\", "/")
        projects = pathlib.Path(td.name) / "projects"
        sid = str(uuid.uuid4())
        mm.write_fixture_lines(projects / mm.PROJECT_NAME_RE.sub("-", top) / f"{sid}.jsonl",
                               mm.build_fixture_agent(clock, build_plant_calls(case), top))
        window = (clock - mm.DAY_SECONDS, clock + mm.DAY_SECONDS)
        print(render_window_line(window, derive_follow_through(projects, top, window)))
        return 0
    finally:
        td.cleanup()


def parse_window(value):
    since, dots, until = str(value).partition("..")
    window = (ex.parse_time(since), ex.parse_time(until))
    return window if dots and None not in window and window[0] < window[1] else None


def main(argv) -> int:
    plants = ("same-build", "cross-build", "beyond-window", "verdicts")
    if len(argv) == 3 and argv[:2] == ["--fixture", "--plant"] and argv[2] in plants:
        return print_follow_fixture(argv[2])
    flags = dict(zip(argv[0::2], argv[1::2]))
    windows = {k: parse_window(v) for k, v in flags.items()}
    if len(argv) % 2 or set(flags) not in (set(), {"--baseline", "--after"}) or None in windows.values():
        print("usage: follow_through.py [--baseline <since>..<until> --after <since>..<until>] | --fixture --plant "
              f"{'|'.join(plants)}; a bound is an ISO-8601 stamp or epoch seconds", file=sys.stderr)
        return 2
    try:
        top = str(mdl.resolve_repo_root())
        main_worktree = str(rl.resolve_journal_root(top).parent.parent)
        projects = ex.resolve_projects_root()
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    now = time.time()
    order = (["--baseline", "--after"] if windows else [None])
    measured = {}
    for key in order:
        window = windows.get(key) or (now - WINDOW_DAYS * mm.DAY_SECONDS, now)
        measured[key] = derive_follow_through(projects, main_worktree.replace("\\", "/"), window)
        print(render_window_line(window, measured[key]))
    if windows:
        print(f"follow-through · verdict {derive_verdict(measured['--baseline'], measured['--after'])}")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
