#!/usr/bin/env python3
"""brief_row.py — the one Python reader of a `brief` row, and whether a row is owed (TOOL-aPunctualBrief-1).

    python brief_row.py at <slug> <unit> [--tree <commit>]    # the index where --tree is absent
    python brief_row.py settle                                # the leg's violations on stdin
    python brief_row.py --fixture

`at` runs in the repository its working directory sits in and prints one line:

    0  stdout  brief-row: usable · <unit> · <hash> <path>
    0  stdout  brief-row: not-owed · <unit> · <why>
    1  stdout  brief-row: unusable · <unit> · <word> · <detail>
    2  stderr  brief-row: did not run · <why>

`<word>` is `no-row`, `bad-hash`, `no-file`, `moved` or, of the index alone, `left-out`: the work tree's run
record ends in another row for the unit than the index's does. The LAST row of the unit decides, as it does
for `check-brief-recorded.sh`. A row is owed on that leg's terms, which `derive_owed` asks in its order.

`settle` answers that leg's violations from history (TOOL-aPunctualBrief-3). Each line in is `<unit> TAB <build
folder> TAB <base> TAB <build commit>`, both commits full shas, and each has one line out, in the same order:

    late TAB <unit> TAB <build commit>                       a row written by then and committed later joins there
    misread TAB <unit> TAB <build commit> TAB <pass commit>  a records commit was picked, and the pass commit is good
    stands TAB <unit> TAB <build commit>                     nothing in history settles it

It exits 0 with every line answered, or 2 with the `did not run` line on stderr and nothing on stdout.

The index is the one git hands a hook in `GIT_INDEX_FILE`, so a commit made with pathspecs is judged by the
tree it makes. Replace refs and grafts are off. `.unattended.conf` is read as text and never executed.

WHAT IT DOES NOT CHECK: whether the brief is any good, whether the row's stamp is true, for which `settle` takes
the run's word, and an object git fails to read after the repository, the tree and the index have answered,
which reads as absent.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import importlib.util
import os
import pathlib
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
KIT = pathlib.Path(os.path.abspath(__file__)).parent
sys.path.insert(0, str(KIT))

import history_store  # noqa: E402 - the kit's object reader, beside this file

SAY = "brief-row"
CONF = ".unattended.conf"
DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
#: A slug or unit that stays inside the build folder it is joined to.
NAME = re.compile(r"(?!\.{1,2}$)[^\s/\\]+")
SHA = re.compile(r"[0-9a-f]{40}(?:[0-9a-f]{24})?")
#: A build's run record, or one `--preflight` retired.
RUN_RECORD = re.compile(r"(.+)/RUN(?:\.[A-Z]+\.[0-9a-f]{8})?\.md")


def read_text(objects, tree, path):
    """The text of the blob at `path` in `tree`, the index where `tree` is empty, or None where there is none."""
    raw = objects.read(f"{tree}:{path}")
    return None if raw is None else raw.decode("utf-8", "replace")


def read_rows(text, unit) -> list:
    """`(stamp, hash, path)` of each `<stamp> brief · item <unit> · reason <hash> <path>` line, in file order."""
    rows = []
    for line in text.split("\n"):
        stamp, found, rest = line.removesuffix("\r").partition(f" brief · item {unit} · reason ")
        if found and re.fullmatch(r"\S+", stamp):
            digest, _, path = rest.partition(" ")
            rows.append((stamp, digest, path))
    return rows


def check_row(objects, tree, run, unit):
    """None where the unit's last row in the run record `run` joins a file of `tree`, else `(word, detail)`."""
    rows = read_rows(read_text(objects, tree, run) or "", unit)
    if not rows:
        return "no-row", f"{run} holds no brief row for it " + (f"at {tree[:8]}" if tree else "in the index")
    return check_join(objects, tree, rows[-1])


def check_join(objects, tree, row):
    """None where `row`, the last of a unit, names a file of `tree` at its hash, else `(word, detail)`."""
    place = f"at {tree[:8]}" if tree else "in the index"
    _, digest, path = row
    if not re.fullmatch(r"[0-9a-f]{12}", digest):
        return "bad-hash", f"its last row carries '{digest}', which is not twelve lowercase hex digits"
    info = objects.read_info(f"{tree}:{path}") if path else None
    if info is None or info[1] != "blob":
        return "no-file", f"its last row names '{path}', which is no file {place}"
    if not info[0].startswith(digest):
        return "moved", f"its last row records {digest} and {path} is {info[0][:12]} {place}"
    return None


def parse_conf_value(text, key) -> str:
    """The value the last assignment of `key` gives, its quotes and a trailing comment dropped, or "" where
    nothing assigns it. ValueError on a value the shell would expand, which no reader of text can know."""
    found = re.findall(rf"^[ \t]*(?:export[ \t]+)?{key}=(.*)$", text, re.M)
    raw = found[-1] if found else ""
    value = raw[1:].partition(raw[0])[0] if raw[:1] in ('"', "'") else re.split(r"[\s;]", raw, maxsplit=1)[0]
    if "$" in value or "`" in value:
        raise ValueError(f"{CONF} sets {key} from an expansion, and it is read as text: {value}")
    return value


def derive_run_path(objects, tree, slug) -> str:
    """The repository path of the build's run record, under the `MEMORY_ROOT` the tree's conf sets."""
    root = parse_conf_value(read_text(objects, tree, CONF) or "", "MEMORY_ROOT").rstrip("/")
    return f"{root or 'memory'}/builds/{slug}/RUN.md"


def read_terminal_phases(driver) -> set:
    """The phases of the `PHASES_TERMINAL="..."` line of `driver`, by the brief-recorded leg's own line
    grammar. ValueError where the file does not read or the line is no set of phase words."""
    try:
        text = pathlib.Path(driver).read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        raise ValueError(f"the driver beside this module does not read: {exc}") from None
    found = re.search(r'^PHASES_TERMINAL="(.*)"[ \t\r]*$', text, re.M)
    words = found[1].split() if found else []
    if not words or not all(re.fullmatch(r"[A-Z]+", w) for w in words):
        raise ValueError(f"the driver's PHASES_TERMINAL is no set of phase words: {driver}")
    return set(words)


def load_fact_reader():
    """`read_run_fact` of the policy kit's `guard.py`. ValueError where no such kit is installed or it does not load."""
    try:
        path = history_store.resolve_kit_dir("policy", "guard.py", KIT) / "guard.py"
        spec = importlib.util.spec_from_file_location("brief_row_guard", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.read_run_fact
    except (Exception, SystemExit) as exc:  # noqa: BLE001 - whatever stops the load, the phase stays unread
        raise ValueError(f"the policy kit's guard.py, which reads the phase, does not load: {exc}") from None


def derive_owed(objects, tree, slug):
    """`(owed, why)`: whether a commit of this build owes a brief row at `tree`, as the brief-recorded leg
    decides it. ValueError where the answer cannot be read."""
    conf = read_text(objects, tree, CONF)
    cutoff = parse_conf_value(conf or "", "BRIEF_RECORDED_CUTOFF")
    if not cutoff:
        return False, f"no {CONF} is there" if conf is None else f"{CONF} sets no BRIEF_RECORDED_CUTOFF"
    if not DATE.fullmatch(cutoff):
        raise ValueError(f"{CONF} sets BRIEF_RECORDED_CUTOFF to '{cutoff}', which is no ISO date")
    run = derive_run_path(objects, tree, slug)
    readme = read_text(objects, tree, run.removesuffix("RUN.md") + "README.md") or ""
    opened = re.search(r"^opened:[ \t]*([^\r\n]*)", readme, re.M)
    if not opened or not DATE.fullmatch(opened[1]):
        return False, "its build README carries no opened: date"
    if opened[1] < cutoff:
        return False, f"its build opened {opened[1]}, before the cutoff {cutoff}"
    record = read_text(objects, tree, run)
    if record is None:
        return False, f"{run} is not there"
    terminal = read_terminal_phases(KIT / "unattended.sh")
    phase = load_fact_reader()(record, "phase")
    if phase in terminal:
        return False, f"its run reads {phase}"
    return True, f"its run reads {phase or 'no phase'}"


def set_git_env(index: bool) -> None:
    """This process's git children pinned: no replace ref, no graft, and the handed index kept where `index`."""
    os.environ.update(GIT_NO_REPLACE_OBJECTS="1", GIT_GRAFT_FILE="/dev/null")
    if index:
        history_store.GIT_ENV_LEAKS = tuple(n for n in history_store.GIT_ENV_LEAKS if n != "GIT_INDEX_FILE")


def run_git(repo, *args) -> str:
    """One git answer in `repo`, its last newline dropped. ValueError carrying git's first line that is no hint."""
    try:
        return history_store.run_git(repo, *args).decode("utf-8", "replace").rstrip("\n")
    except subprocess.CalledProcessError as exc:
        lines = exc.stderr.decode("utf-8", "replace").split("\n")
        said = next((ln.strip() for ln in lines if ln.strip() and not ln.startswith("hint:")), "")
        raise ValueError(f"git {args[0]} exited {exc.returncode}: {said or 'nothing said'}") from None
    except OSError as exc:
        raise ValueError(f"git did not start: {exc}") from None


def read_answer(slug, unit, commit=None):
    """`(exit, line)` of the `at` verb. ValueError where the question has no answer."""
    for name in (slug, unit):
        if not NAME.fullmatch(name):
            raise ValueError(f"'{name}' is no slug or unit id")
    set_git_env(index=commit is None)
    top = pathlib.Path(run_git(".", "rev-parse", "--show-toplevel"))
    if commit is None:
        # BatchReader answers None for a failed git as for an absent object, so the index is asked first.
        handed = os.environ.get("GIT_INDEX_FILE")
        if handed is not None and not (top / handed).is_file():
            raise ValueError(f"GIT_INDEX_FILE names no file: {handed}")
        run_git(top, "ls-files", "--", CONF)
        tree = ""
    else:
        tree = run_git(top, "rev-parse", "--verify", "--end-of-options", commit + "^{commit}")
    objects = history_store.BatchReader(top)
    try:
        owed, why = derive_owed(objects, tree, slug)
        if not owed:
            return 0, f"not-owed · {unit} · {why}"
        run = derive_run_path(objects, tree, slug)
        last = read_rows(read_text(objects, tree, run), unit)[-1:]
        bad = check_row(objects, tree, run, unit)
    finally:
        objects.remove()
    if bad is None:
        return 0, f"usable · {unit} · {last[0][1]} {last[0][2]}"
    if not tree:
        try:
            held = read_rows((top / run).read_text(encoding="utf-8", errors="replace"), unit)[-1:]
        except OSError:
            held = []
        if held and held != last:
            bad = "left-out", f"the last row of {run} in the work tree, {held[0][1]} {held[0][2]}, is not in this commit"
    return 1, f"unusable · {unit} · {bad[0]} · {bad[1]}"


# ---- settle: what history answers for a violation of the brief-recorded leg ------------------------------

def parse_stamp(stamp):
    """The moment an ISO stamp names, or None where it is no time or names no zone."""
    try:
        when = datetime.datetime.fromisoformat(stamp)
    except ValueError:
        return None
    return when if when.tzinfo else None


def read_run_records(top, objects, head, folders) -> dict:
    """The texts of each build folder's run records at `head`, the retired ones by name and `RUN.md` last."""
    found = {folder: [] for folder in folders}
    parents = sorted({folder.rpartition("/")[0] for folder in folders})
    for path in sorted(run_git(top, "ls-tree", "-r", "-z", "--name-only", head, "--", *parents).split("\0")):
        record = RUN_RECORD.fullmatch(path)
        if record and record[1] in found:
            text = read_text(objects, head, path)
            if text is None:
                raise ValueError(f"git listed {path} at {head[:8]} and did not read it")
            found[record[1]].append(text)
    return found


def check_late_row(objects, commit, rows) -> bool:
    """Whether the newest of `rows`, `(moment, row)` pairs oldest first, written by `commit`'s committer time
    joins at it. An older row that joins does not rescue a newer one that does not."""
    made = parse_stamp(commit["date"])
    due = [row for moment, row in rows if moment <= made]
    return bool(due) and check_join(objects, commit["sha"], due[-1]) is None


def derive_memory_root(folder) -> str:
    """The memory root a build folder stands under, "" where that is the repository's own."""
    return "/".join(folder.split("/")[:-2])


def check_records_pick(commit, folder) -> bool:
    """Whether `commit`, a build commit, is a records commit: one parent, no `Pass:` value, and at least one
    path, each under the memory root. A merge lists no path. A root that is the repository's own holds every
    path, so nothing tells a records commit there and the answer is False."""
    root = derive_memory_root(folder)
    return bool(len(commit["parents"]) == 1 and not any(commit["trailers"]["Pass"]) and root and commit["paths"]
                and all(path.startswith(root + "/") for path in commit["paths"]))


def scan_pass_commit(commits, pick, unit, folder):
    """The earliest of `commits` after `pick` with one parent, the unit in its `Pass:` value and a path outside
    the build's folder, or None. None too where an untrailered build of the unit comes first, one parent, a `Pass:`
    value that is empty or holds `none`, the unit in its subject and a path outside the memory root: a row stamped
    after it would pass at the later commit. A commit whose value names other units alone is theirs, whatever its
    subject says, and the walk goes on."""
    from commit_trailers import derive_tokens
    root, shas = derive_memory_root(folder), [c["sha"] for c in commits]
    for commit in commits[shas.index(pick) + 1:] if pick in shas else []:
        if len(commit["parents"]) != 1:
            continue
        named = derive_tokens(" ".join(commit["trailers"]["Pass"]))
        if unit in named:
            if any(not path.startswith(folder + "/") for path in commit["paths"]):
                return commit
        elif ((not named or "none" in named) and unit in derive_tokens(commit["subject"])
              and any(not path.startswith(root + "/") for path in commit["paths"])):
            return None
    return None


def parse_violations(text) -> list:
    """`[unit, folder, base, build commit]` of each line. ValueError on no line, or one that is not that."""
    if not text:
        raise ValueError("stdin is empty, and settle answers the violations it is handed")
    asked = [line.split("\t") for line in text.removesuffix("\n").split("\n")]
    for at, cells in enumerate(asked, 1):
        if len(cells) != 4 or not all(cells) or not all(SHA.fullmatch(sha) for sha in cells[2:]):
            raise ValueError(f"line {at} is not a unit, a build folder, a base and a build commit, tab-separated, "
                             f"both commits full shas: {ascii(chr(9).join(cells)[:200])}")
    return asked


def read_settlements(text) -> str:
    """The output of `settle` for the input `text`, whole. ValueError or OSError where a line has no answer."""
    # Imported here, since `at` runs in a hook and reads no log.
    from commit_trailers import read_commits
    from commit_trailers import run_git as run_log
    asked = parse_violations(text)
    set_git_env(index=False)
    top = pathlib.Path(run_git(".", "rev-parse", "--show-toplevel"))
    head = run_git(top, "rev-parse", "--verify", "HEAD^{commit}")
    # The names go in on stdin, past any limit on an argument list; the bases ride along to be read at all.
    names = "".join(f"{sha}\n" for sha in dict.fromkeys(sha for cells in asked for sha in cells[2:]))
    named = {c["sha"]: c for c in read_commits(top, ["--no-walk=unsorted", "--stdin"], ("Pass",), files=True,
                                               run=lambda repo, argv: run_log(repo, argv, names.encode("ascii")))}
    unread = [sha for cells in asked for sha in cells[2:] if sha not in named]
    if unread:
        raise ValueError(f"no commit reads at {unread[0]}")
    objects, logs, answers = history_store.BatchReader(top), {}, []
    try:
        records = read_run_records(top, objects, head, {cells[1] for cells in asked})
        for unit, folder, base, sha in asked:
            found = [(parse_stamp(row[0]), row) for record in records[folder] for row in read_rows(record, unit)]
            rows = sorted((pair for pair in found if pair[0]), key=lambda pair: pair[0])
            answer = ["stands", unit, sha]
            if check_late_row(objects, named[sha], rows):
                answer[0] = "late"
            elif check_records_pick(named[sha], folder):
                if (folder, base) not in logs:
                    logs[folder, base] = read_commits(top, ["--reverse", f"{base}..{head}"], ("Pass",), files=True)
                good = scan_pass_commit(logs[folder, base], sha, unit, folder)
                if good and (check_row(objects, good["sha"], f"{folder}/RUN.md", unit) is None
                             or check_late_row(objects, good, rows)):
                    answer = ["misread", unit, sha, good["sha"]]
            answers.append("\t".join(answer) + "\n")
    finally:
        objects.remove()
    return "".join(answers)


# ---- --fixture: a scratch repository, each answer staged beside the state it is told from --------------

FX_UNIT = "TOOL-tFx-1"
FX_ROOT = "records/builds/tFx"
FX_RUN = f"{FX_ROOT}/RUN.md"
FX_BRIEF = f"{FX_ROOT}/prompts/brief.md"
FX_HEAD = "# run\n\n## Run facts\nphase: BUILDING\n\n## Parked\n"


def derive_blob(text) -> str:
    """The first twelve digits of the blob git makes of `text`."""
    data = text.encode("utf-8")
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()[:12]


def render_row(text="one\n", unit=FX_UNIT, path=FX_BRIEF, digest=None, stamp="2026-02-03T00:00:00Z") -> str:
    """One brief row as the driver's `park` writes it, recording `text` as the brief's bytes."""
    return f"\n{stamp} brief · item {unit} · reason {digest or derive_blob(text)} {path}\n"


#: The state every case departs from by one edit: owed, and usable.
FX_FILES = {
    CONF: "export MEMORY_ROOT='records'  # the root\nBRIEF_RECORDED_CUTOFF=\"\"\n"
          "  BRIEF_RECORDED_CUTOFF=\"2026-01-01\"  # the last assignment\n",
    f"{FX_ROOT}/README.md": "---\nopened: 2026-02-02\n---\n",
    FX_RUN: FX_HEAD + render_row(),
    FX_BRIEF: "one\n",
    "product.txt": "a\n",
    "records/guides/x.md": None,
}


def write_state(repo, **edits) -> None:
    """The work tree and the index set to `FX_FILES` under `edits`: `conf`, `readme`, `run`, `brief`,
    `product` or `guide`, each the file's text, or None for no such file."""
    paths = dict(zip(("conf", "readme", "run", "brief", "product", "guide"), FX_FILES, strict=True))
    wanted = FX_FILES | {paths[k]: v for k, v in edits.items()}
    for rel, text in wanted.items():
        path = repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if text is None:
            path.unlink(missing_ok=True)
        else:
            path.write_bytes(text.encode("utf-8"))
    run_git(repo, "add", "-A")


def write_commit(repo, message="state", **edits) -> str:
    """A commit of `message` holding `write_state`'s files, past every hook; its sha."""
    write_state(repo, **edits)
    run_git(repo, "commit", "-q", "--allow-empty", "--no-verify", "-m", message)
    return run_git(repo, "rev-parse", "HEAD")


def build_fixture_repo(top) -> pathlib.Path:
    """A repository at `top/r` whose one hook, `commit-msg`, runs this module's `at` over the handed index."""
    repo, hooks = top / "r", top / "fxhooks"
    hooks.mkdir()
    hook = hooks / "commit-msg"
    hook.write_bytes(f'#!/bin/sh\nexec "{pathlib.Path(sys.executable).as_posix()}" '
                     f'"{(KIT / "brief_row.py").as_posix()}" at tFx {FX_UNIT}\n'.encode("utf-8"))
    hook.chmod(0o755)
    run_git(top, "init", "-q", "--template=", str(repo))
    for key, value in (("core.autocrlf", "false"), ("core.hooksPath", str(hooks)), ("commit.gpgsign", "false"),
                       ("user.name", "fx"), ("user.email", "fx@example.invalid")):
        run_git(repo, "config", key, value)
    return repo


def read_shell_paths(repo, commits) -> list:
    """What `read_brief_paths` of the kit's shell library prints for the fixture's unit at each commit."""
    from fix_keeps import scan_bash  # the one bash finder, needed by this case alone
    lib = (KIT / "lib-unattended.sh").as_posix()
    bash, _tried, refusal = scan_bash(lib)
    if not bash:
        raise ValueError(refusal)
    script = '. "$1"; u=$2; r=$3; shift 3; for c; do printf "%s\\n" "= $(read_brief_paths "$c" "$u" "$r" | tr "\\n" " ")"; done'
    done = subprocess.run([bash, "-c", script, "_", lib, FX_UNIT, FX_RUN, *commits], cwd=repo, capture_output=True,
                          stdin=subprocess.DEVNULL)
    return [ln[1:].strip() for ln in done.stdout.decode("utf-8", "replace").split("\n") if ln.startswith("=")]


def check_settlements(repo, other, print_case) -> None:
    """The `settle` cases over `repo`, each in its own commits, with `other` a commit outside them all."""
    os.environ["GIT_COMMITTER_DATE"] = "2026-02-04T00:00:00Z"  # after the stamp of a default row
    passed = f"the build\n\nPass: {FX_UNIT}\n"
    opened = {"run": FX_HEAD, "product": "0\n", "brief": None}
    records = opened | {"readme": "opened: 2026-02-02\nmore\n"}
    built = {"run": FX_HEAD, "product": "b\n"}
    noted = {"product": "b\n"}

    def check_settle(case, code, want, handed, cwd=repo, **env) -> None:
        """One `settle` call over `handed`: its exit, and its whole output or, at exit 2, its one stderr line."""
        done = subprocess.run([sys.executable, str(KIT / "brief_row.py"), "settle"], cwd=cwd, env=os.environ | env,
                              input=handed.encode("utf-8"), capture_output=True)
        said, erred = done.stdout.decode("utf-8", "replace"), done.stderr.decode("utf-8", "replace")
        good = not said and erred.startswith(f"{SAY}: did not run · {want}") if code else said == want
        print_case("settle, " + case, "" if good and done.returncode == code
                   else f"exit {done.returncode}, wanted {code} and {ascii(want)}: {said}{erred}".strip())

    def check_history(case, word, *steps, merged=False, retired=None, good=-1) -> str:
        """`settle` over a base and one commit for each `(message, edits)` of `steps`: the first is the build
        commit, a merge where `merged`, and the one at `good`, for `misread`, the pass commit. `retired` is the
        text of a retired run record the last commit adds. The line handed in."""
        archive = repo / FX_ROOT / "RUN.LANDED.0123abcd.md"
        base, made = write_commit(repo, **opened), []
        for message, edits in steps:
            if retired and len(made) == len(steps) - 1:
                archive.write_bytes(retired.encode("utf-8"))
            if merged and not made:
                write_state(repo, **edits)
                tree = run_git(repo, "write-tree")
                made.append(run_git(repo, "commit-tree", tree, "-p", base, "-p", other, "-m", message))
                run_git(repo, "update-ref", "HEAD", made[0])
            else:
                made.append(write_commit(repo, message, **edits))
        archive.unlink(missing_ok=True)
        answer = (word, FX_UNIT, made[0], *((made[good],) if word == "misread" else ()))
        handed = "\t".join((FX_UNIT, FX_ROOT, base, made[0])) + "\n"
        check_settle(case, 0, "\t".join(answer) + "\n", handed)
        return handed

    # the late rule
    line = check_history("a late row in RUN.md", "late", (passed, built), ("records", noted))
    unit, folder, base, made = line.removesuffix("\n").split("\t")
    check_settle("two violations, answered in the order they came", 0,
                 f"stands\t{unit}0\t{made}\nlate\t{unit}\t{made}\n", line.replace(unit, unit + "0") + line)
    for case, handed, want in (
            ("an empty stdin", "", "stdin is empty"),
            ("a blank line after one that is good", line + "\n", "line 2 is not"),
            ("three fields", "\t".join((unit, folder, base)) + "\n", "line 1 is not"),
            ("a short sha", "\t".join((unit, folder, base, made[:12])) + "\n", "line 1 is not"),
            ("a build commit that does not read", "\t".join((unit, folder, base, "1" * 40)) + "\n", "`git log"),
            ("a base that is no commit", line.replace(base, run_git(repo, "rev-parse", "HEAD^{tree}")), "no commit"),
            ("one line that reads and one that does not", line + line.replace(made, "1" * 40), "`git log")):
        check_settle(case, 2, want, handed)
    check_settle("no repository", 2, "git rev-parse", line, cwd=repo.parent,
                 GIT_CEILING_DIRECTORIES=str(repo.parent.parent))
    check_history("a late row in a retired record", "late", (passed, built), ("records", built),
                  retired=FX_HEAD + render_row())
    check_history("no row anywhere", "stands", (passed, built), ("records", built))
    for case, word, rows in (
            ("a row stamped after the commit", "stands", render_row(stamp="2026-02-04T00:00:01Z")),
            ("a row stamped at the commit's own second", "late", render_row(stamp="2026-02-04T00:00:00Z")),
            ("a row whose stamp is no time", "stands", render_row(stamp="soon")),
            ("a row whose stamp names no zone", "stands", render_row(stamp="2026-02-03T00:00:00")),
            ("a late row whose file moved", "stands", render_row("zero\n")),
            ("a newer row that moved over an older one that joins", "stands",
             render_row() + render_row("zero\n", stamp="2026-02-03T00:00:01Z")),
            ("the newest by its stamp, not by its place", "late",
             render_row() + render_row("zero\n", stamp="2026-02-02T00:00:00Z")),
            ("the later in the file of two with one stamp", "late", render_row("zero\n") + render_row())):
        check_history(case, word, (passed, built), ("records", noted | {"run": FX_HEAD + rows}))

    # the misread rule: no brief is in the build commit's tree, so the late rule never settles one there
    aside = (f"another\n\nPass: {FX_UNIT}0\n", built | {"brief": None})
    inside = (f"records\n\nPass: {FX_UNIT}\n", aside[1] | {"run": FX_HEAD + "\n"})
    check_history("a records pick with a trailered pass commit", "misread", ("the spec", records), aside, inside,
                  (passed, {"product": "c\n"}))
    check_history("a product path in the pick", "stands", ("the spec", records | {"product": "b\n"}),
                  (passed, {"product": "c\n"}))
    check_history("a pick that carries a Pass: value", "stands", ("the spec\n\nPass: none\n", records), (passed, noted))
    check_history("a pick that wrote no path", "stands", ("the spec", opened), (passed, noted))
    check_history("a merge as the pick", "stands", ("the spec", records), (passed, noted), merged=True)
    check_history("a build with no trailer between the pick and a trailered fix", "stands", ("the spec", records),
                  (f"{FX_UNIT} builds it", built | {"brief": None}),
                  (passed, {"product": "c\n", "run": FX_HEAD + render_row(stamp="2026-02-04T00:00:01Z")}))
    check_history("a sibling's pass that names the unit, before the pass commit", "misread", ("the spec", records),
                  (f"what {FX_UNIT} left\n\nPass: {FX_UNIT}0\n", aside[1]), (passed, {"product": "c\n"}))
    check_history("a records commit that names the unit, before the pass commit", "misread", ("the spec", records),
                  (f"{FX_UNIT} noted in a guide", records | {"guide": "x\n"}), (passed, {"product": "c\n"}))
    check_history("a pass commit with no row", "stands", ("the spec", records), (passed, built))
    check_history("a first pass commit that fails, and a later one that is good", "stands", ("the spec", records),
                  (passed, built | {"brief": None}), (passed, {"product": "c\n"}))
    check_history("a pass commit whose own row came late", "misread", ("the spec", records), (passed, built),
                  ("records", noted), good=1)
    del os.environ["GIT_COMMITTER_DATE"]


def run_fixture() -> int:
    """Every case printed as it ends, then the count; 1 where one failed."""
    counts = {"cases": 0, "failed": 0}
    for name in [n for n in os.environ if n.startswith("GIT_")]:
        del os.environ[name]

    def print_case(case, why) -> None:
        """One case's line: `ok` where `why` is empty."""
        counts["cases"] += 1
        counts["failed"] += bool(why)
        print(f"{SAY}: fixture · {case} · " + (f"FAIL, {why}" if why else "ok"), flush=True)

    def check_answer(case, code, needle, *argv, cwd=None, module=KIT / "brief_row.py", **env) -> None:
        """One `at` call: its exit, and its one line on the stream that exit names."""
        done = subprocess.run([sys.executable, str(module), "at", *(argv or ("tFx", FX_UNIT))], cwd=cwd or repo,
                              env=os.environ | env, capture_output=True)
        said, other = done.stdout.decode("utf-8", "replace"), done.stderr.decode("utf-8", "replace")
        if code == 2:
            said, other = other, said
        good = done.returncode == code and said.startswith(f"{SAY}: {needle}") and said.count("\n") == 1 and not other
        print_case(case, "" if good else f"exit {done.returncode}, wanted {code} and '{needle}': {said}{other}".strip())

    def check_tree(case, code, needle, **edits) -> str:
        """`check_answer` over a commit of `edits`; the commit."""
        made = write_commit(repo, **edits)
        check_answer(case, code, needle, "tFx", FX_UNIT, "--tree", made)
        return made

    def check_hooked(where, tree) -> None:
        """A pathspec commit and a whole-index commit of one staged state, through the hook, in `tree`."""
        write_state(tree, run=FX_HEAD)
        run_git(tree, "commit", "-q", "--allow-empty", "--no-verify", "-m", "no row yet")
        write_state(tree, product="b\n")
        before = run_git(tree, "rev-parse", "HEAD")
        done = subprocess.run(["git", "commit", "-q", "-m", "x", "--", "product.txt"], cwd=tree, capture_output=True)
        said = (done.stdout + done.stderr).decode("utf-8", "replace").strip()
        held = done.returncode and run_git(tree, "rev-parse", "HEAD") == before and " · left-out · " in said
        print_case(f"git commit -- <path> leaves the staged row out, in {where}", "" if held else f"exit {done.returncode}: {said}")
        done = subprocess.run(["git", "commit", "-q", "-F", "-"], cwd=tree, input=b"x\n", capture_output=True)
        said = (done.stdout + done.stderr).decode("utf-8", "replace").strip()
        held = not done.returncode and run_git(tree, "rev-parse", "HEAD") != before and ": usable · " in said
        print_case(f"git commit -F - takes the staged row, in {where}", "" if held else f"exit {done.returncode}: {said}")

    with history_store.build_scratch_dir(prefix="brief-row-") as scratch:
        top = pathlib.Path(scratch).resolve()
        repo = build_fixture_repo(top)
        good = f"usable · {FX_UNIT} · {derive_blob('one' + chr(10))} {FX_BRIEF}"
        bad = f"unusable · {FX_UNIT} · "
        free = f"not-owed · {FX_UNIT} · "
        none = "did not run · "

        # the twin of every case below, then each word one edit away from it
        states = [
            check_tree("an owed tree whose row joins", 0, good),
            check_tree("no-row", 1, bad + "no-row", run=FX_HEAD),
            check_tree("bad-hash", 1, bad + "bad-hash", run=FX_HEAD + render_row(digest=derive_blob("one\n").upper())),
            check_tree("no-file", 1, bad + "no-file", brief=None),
            check_tree("no-file, a folder", 1, bad + "no-file", run=FX_HEAD + render_row(path=FX_ROOT)),
            check_tree("moved", 1, bad + "moved", brief="two\n"),
            check_tree("a re-brief, whose last row joins", 0, good, run=FX_HEAD + render_row("zero\n") + render_row()),
            check_tree("an id that prefixes another", 1, bad + "no-row", run=FX_HEAD + render_row(unit=FX_UNIT + "0")),
            check_tree("a CRLF run record", 0, good, run=(FX_HEAD + render_row()).replace("\n", "\r\n")),
        ]
        check_tree("a last row that moved while an earlier one joins", 1, bad + "moved",
                   run=FX_HEAD + render_row() + render_row("zero\n"))
        check_tree("a row quoted inside another row", 1, bad + "no-row",
                   run=FX_HEAD + "\n2026-02-03T00:00:00Z park · item x · reason of" + render_row()[1:])
        joined = states[:-1]  # not the CRLF record: the shell reader keeps the CR on the path, so it joins nothing
        try:
            shell = read_shell_paths(repo, joined)
            set_git_env(index=False)
            objects = history_store.BatchReader(repo)
            want = [FX_BRIEF if check_row(objects, c, FX_RUN, FX_UNIT) is None else "" for c in joined]
            objects.remove()
            why = "" if shell == want and any(want) and not all(want) else f"the shell read {shell}, this module {want}"
        except ValueError as exc:
            why = str(exc)
        print_case("read_brief_paths names the brief where check_row answers None", why)

        # each reason no row is owed, over a tree with no row, which an owed tree is refused for
        ended = FX_HEAD.replace("BUILDING", "LANDED")
        check_tree("not-owed, no conf", 0, free + f"no {CONF}", run=FX_HEAD, conf=None)
        check_tree("not-owed, a blank cutoff", 0, free + f"{CONF} sets no", run=FX_HEAD,
                   conf=FX_FILES[CONF] + "BRIEF_RECORDED_CUTOFF=  # off\n")
        check_tree("not-owed, no opened: date", 0, free + "its build README", run=FX_HEAD, readme="opened: soon\n")
        check_tree("not-owed, opened before the cutoff", 0, free + "its build opened 2025-12-31", run=FX_HEAD,
                   readme="opened: 2025-12-31\n")
        check_tree("owed, opened on the cutoff", 1, bad + "no-row", run=FX_HEAD, readme="opened: 2026-01-01\n")
        check_tree("not-owed, no run record", 0, free + f"{FX_RUN} is not there", run=None)
        check_tree("not-owed, a finished run", 0, free + "its run reads LANDED", run=ended)
        check_tree("owed, a phase only outside the facts", 1, bad + "no-row",
                   run=FX_HEAD.replace("phase: BUILDING\n", "") + "phase: LANDED\n")

        # a replace ref over the run record: git alone reads the row it plants, and this module does not
        old, new = (run_git(repo, "rev-parse", f"{c}:{FX_RUN}") for c in (states[1], states[0]))
        run_git(repo, "replace", old, new)
        os.environ.pop("GIT_NO_REPLACE_OBJECTS", None)  # the pin the case above set, which the module must set itself
        seen = bool(read_rows(run_git(repo, "cat-file", "blob", old), FX_UNIT))
        print_case("the planted replace ref is one git follows", "" if seen else "git did not follow it")
        check_answer("a replace ref over the run record", 1, bad + "no-row", "tFx", FX_UNIT, "--tree", states[1])
        run_git(repo, "replace", "-d", old)

        # the index
        write_state(repo)
        check_answer("the index, its row staged", 0, good)
        write_state(repo, run=FX_HEAD)
        check_answer("the index, no row anywhere", 1, bad + "no-row")
        (repo / FX_RUN).write_bytes(FX_FILES[FX_RUN].encode("utf-8"))
        check_answer("left-out, a row the index lacks", 1, bad + "left-out")
        write_state(repo, run=FX_HEAD + render_row("zero\n"))
        check_answer("the index, moved and recorded nowhere", 1, bad + "moved")
        (repo / FX_RUN).write_bytes((FX_HEAD + render_row("zero\n") + render_row()).encode("utf-8"))
        check_answer("left-out, a re-brief the index lacks", 1, bad + "left-out")

        # the two commits, through the hook, where git hands it the index
        check_hooked("the main checkout", repo)
        run_git(repo, "worktree", "add", "-q", "-b", "linked", str(top / "w"), states[1])
        check_hooked("a linked worktree", top / "w")

        # every question that has no answer, asked of a state that answers above
        write_state(repo)
        head = run_git(repo, "rev-parse", "HEAD")
        (top / "junk").write_bytes(b"no index\n")
        check_answer("no repository", 2, none + "git rev-parse", cwd=top, GIT_CEILING_DIRECTORIES=str(top.parent))
        check_answer("a --tree that names no commit", 2, none + "git rev-parse exited 128: fatal",
                     "tFx", FX_UNIT, "--tree", "nowhere")
        check_answer("an index git cannot list", 2, none + "git ls-files", GIT_INDEX_FILE=str(top / "junk"))
        check_answer("a GIT_INDEX_FILE that names no file", 2, none + "GIT_INDEX_FILE", GIT_INDEX_FILE=str(top / "gone"))
        check_answer("the handed index is not read under --tree", 0, good, "tFx", FX_UNIT, "--tree", states[0],
                     GIT_INDEX_FILE=str(top / "gone"))
        for slug, unit in (("a/b", FX_UNIT), ("..", FX_UNIT), ("tFx", "TOOL tFx")):
            check_answer(f"a name that is none, {slug} {unit}", 2, none + "'", slug, unit)
        for case, conf in (("a cutoff that is no date", "BRIEF_RECORDED_CUTOFF=soon\n"),
                           ("a cutoff the shell would expand", 'BRIEF_RECORDED_CUTOFF="$WHEN"\n')):
            check_tree(case, 2, none + CONF, conf=FX_FILES[CONF] + conf)
        if run_git(repo, "rev-parse", "HEAD") == head:
            print_case("the exit 2 cases committed their states", "HEAD did not move, so no conf case ran")
        for case, line, said in (("a driver with no terminal set", 'PHASES_TERMINAL=""\n', "the driver's"),
                                 ("no policy kit", 'PHASES_TERMINAL="LANDED"\n', "the policy kit's")):
            kit = top / case.replace(" ", "-") / "kit"
            kit.mkdir(parents=True)
            for name in ("brief_row.py", "history_store.py"):
                shutil.copyfile(KIT / name, kit / name)
            (kit / "unattended.sh").write_bytes(line.encode("utf-8"))
            check_answer(case, 2, none + said, "tFx", FX_UNIT, "--tree", states[0], module=kit / "brief_row.py")
        check_settlements(repo, states[0], print_case)
    print(f"{SAY}: fixture · {counts['cases']} case(s) · {counts['failed']} failed")
    return 1 if counts["failed"] else 0


def main(argv=None) -> int:
    """The command line: the `at` verb, the `settle` verb or the fixture; its exit."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    parser = argparse.ArgumentParser(prog="brief_row.py", description="whether a tree holds a unit's brief row")
    parser.add_argument("--fixture", action="store_true", help="stage every answer in a scratch repository")
    verbs = parser.add_subparsers(dest="verb")
    verbs.add_parser("settle", help="answer the brief-recorded leg's violations, one to a line of stdin")
    verb = verbs.add_parser("at", help="ask the index, or the commit --tree names")
    verb.add_argument("slug")
    verb.add_argument("unit")
    verb.add_argument("--tree")
    args = parser.parse_args(argv)
    if args.fixture:
        return run_fixture()
    if args.verb is None:
        parser.error("at <slug> <unit>, settle, or --fixture")
    try:
        if args.verb == "settle":
            code, said = 0, read_settlements(sys.stdin.buffer.read().decode("utf-8"))
        else:
            code, line = read_answer(args.slug, args.unit, args.tree)
            said = f"{SAY}: {line}\n"
    except Exception as exc:  # noqa: BLE001 - a crash would exit 1, which a caller reads as a refusal
        print(f"{SAY}: did not run · {exc}", file=sys.stderr)
        return 2
    sys.stdout.write(said)
    return code


if __name__ == "__main__":
    sys.exit(main())
