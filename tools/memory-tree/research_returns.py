#!/usr/bin/env python3
"""research_returns.py — the research-return kind: its selector, its check and its dated backfill (TOOL-dLinkedLibrary-13).

    python <prefix>/memory-tree/research_returns.py --check                    # the kind's check, also run by gen_build_index.py --check
    python <prefix>/memory-tree/research_returns.py --backfill                 # write the kind line on every unmarked return
    python <prefix>/memory-tree/research_returns.py --population <rev> [--missing]
    python <prefix>/memory-tree/research_returns.py --fixture [--plant <case>]

THE LINE. A research return declares its kind on a line holding exactly `kind: research-return` at column
0, in its own paragraph below the header run its Serves line opens, within the head
`tree_lib.read_bindings` reads, read by `tree_lib.read_declared_kind` alone. A design or instruments record
named research and written after the cutoff declares its own registered kind on the same line.

THE SELECTOR, `read_research_returns`: every tracked record bound `research` whose declared kind is
`research-return`, as `{path, build, date, question}`, `date` its file name's opening date and `question`
its first `# ` heading's text, else its file stem; sorted by build, date and path. The research view
(TOOL-dLinkedLibrary-6) calls it.

THE CHECK, `check_research_returns`, each finding naming its arm and path: (a) a kind declared on a record
whose Serves line does not bind `research`; (b) `research-return` on a record named `-instruments.md`; (c) a
kind naming no `[[record-kind]]` row of this kit's `record-kinds.toml`, or two kind lines; (d) while
`RESEARCH_RETURN_CUTOFF` is set, a research-named record bound `research` dated on or after it that declares
no kind, and a return the predicate selects dated before it that declares none, `not backfilled`. A blank
cutoff prints the arm's off line. Arms (a) to (c) read the hits of one `git grep` for `^kind: ` under the
builds folder, each through `read_declared_kind`, so a fenced line or one past the head is never a finding.

THE PREDICATE, `scan_predicate_population`: the debt comparison's `research_count.py` predicate, ported
and never imported: a `<memory root>/builds/**/*.md` whose first `**Serves:**` line binds `research` and
whose file name holds `research` in any case, less those ending `-instruments.md`. `--population <rev>`
prints its count at `<rev>`; `--missing` then lists each of those paths tracked at HEAD declaring no kind.

THE BACKFILL, `write_research_kinds`: a blank line and the kind line inserted after the header run of every
tracked record the predicate selects that declares no kind, the run being the Serves line and each line
directly below it that `BIND_RE` or `HEAD_EDGE_RE` matches, in the file's own line ending. A record whose
kind line would land past the head, or whose insert would push a header line out of it, is listed under
`not backfilled` with the reason `head window`. A second run writes nothing.

WHAT IT DOES NOT CHECK: a research-named record with no date opening its file name, which arm (d) skips;
whether a declared kind fits the record beyond arms (a) to (c); a record outside the builds folder.
Exit: 0 green, 1 a finding (or a fixture case that failed), 2 a refused read.
"""
from __future__ import annotations

import os
import pathlib
import re
import subprocess
import sys
import tempfile

KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import tree_lib  # noqa: E402  the head reader, the bindings and the git readers

SAY = "research-return"
KIND = "research-return"
KIND_LINE = f"kind: {KIND}"
CUTOFF_KEY = "RESEARCH_RETURN_CUTOFF"
INSTRUMENTS = "-instruments.md"
DATE_RE = re.compile(r"(?P<date>\d{4}-\d{2}-\d{2})-")
# the ported predicate's Serves read: the first such line anywhere in the text, as `research_count.py` reads it
SERVES_KIND_RE = re.compile(r"^\*\*Serves:\*\* (\S+)", re.M)


def run_git(root, *args) -> subprocess.CompletedProcess:
    """`git -C <root> <args>`, UTF-8 text, never raising on a non-zero exit, under the kit's git env less
    `tree_lib.GIT_ENV_LEAKS`, so a hook's `GIT_DIR` or a caller's pathspec mode never redirects the read."""
    env = {k: v for k, v in tree_lib.build_git_env().items() if k not in tree_lib.GIT_ENV_LEAKS}
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", stdin=subprocess.DEVNULL, env=env)


def read_conf(root) -> dict:
    """The tree's `.memory-tree.conf`, `MEMORY_ROOT` defaulted to `memory`."""
    from design_lib import read_design_conf   # noqa: E402  the conf's one reader
    conf = dict(read_design_conf(root))
    conf["MEMORY_ROOT"] = (conf.get("MEMORY_ROOT") or "memory").strip().strip("/") or "memory"
    return conf


def read_tracked(root) -> list:
    """Every tracked path at `root`; ValueError where git does not list them."""
    p = run_git(root, "ls-files", "-z")
    if p.returncode != 0:
        raise ValueError(f"git ls-files failed at {root}")
    return [x for x in p.stdout.split("\0") if x]


def read_cutoff(conf) -> str:
    """`RESEARCH_RETURN_CUTOFF`, "" when blank; ValueError where it is no `YYYY-MM-DD` date."""
    value = (conf.get(CUTOFF_KEY) or "").strip()
    if value and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError(f"{CUTOFF_KEY} {value!r} in .memory-tree.conf is no YYYY-MM-DD date")
    return value


def read_file_date(rel) -> str:
    """The date the file name opens with, "" where it opens with none."""
    mo = DATE_RE.match(rel.rsplit("/", 1)[-1])
    return mo.group("date") if mo else ""


def read_texts(root, paths) -> dict:
    """`{path: text}` of each working-tree file that reads as UTF-8, CRLF folded."""
    out = {}
    for rel in paths:
        try:
            out[rel] = tree_lib.read_text(os.path.join(root, rel))
        except (OSError, UnicodeDecodeError):
            continue
    return out


def scan_predicate_population(paths, texts, instruments=False) -> list:
    """The predicate (S6): each `.md` of `paths` whose first `**Serves:**` line in `texts` binds `research`
    and whose file name holds `research` in any case, less `-instruments.md` unless `instruments`."""
    out = []
    for rel in paths:
        if not rel.endswith(".md") or "research" not in rel.rsplit("/", 1)[-1].lower() or rel not in texts:
            continue
        mo = SERVES_KIND_RE.search(texts[rel])
        if mo and mo.group(1) == "research" and (instruments or not rel.endswith(INSTRUMENTS)):
            out.append(rel)
    return out


def read_named_paths(tracked, conf) -> list:
    """The tracked `.md` files under the builds folder whose name holds `research`: what the predicate reads."""
    builds = f"{conf['MEMORY_ROOT']}/builds/"
    return [p for p in tracked if p.startswith(builds) and p.endswith(".md")
            and "research" in p.rsplit("/", 1)[-1].lower()]


def read_kind_hits(root, tracked, conf) -> dict:
    """`{path: (name, why)}` for each record `tree_lib.record_paths` admits that one `git grep` finds a
    `^kind: ` line in and `read_declared_kind` reads a kind, or two, from."""
    m = conf["MEMORY_ROOT"]
    p = run_git(root, "grep", "-l", "-z", "-I", "-E", "^kind: ", "--", f"{m}/builds")
    if p.returncode not in (0, 1):
        raise ValueError(f"git grep over {m}/builds failed: {p.stderr.strip()}")
    hits = set(x for x in p.stdout.split("\0") if x) & set(tracked)
    out = {}
    for rel, text in read_texts(root, tree_lib.record_paths(sorted(hits), m)).items():
        name, why = tree_lib.read_declared_kind(text)
        if name or why:
            out[rel] = (name, why)
    return out


def read_kind_names(root) -> set:
    """The `name` of every `[[record-kind]]` row of this kit's registry; ValueError naming the file where it
    is absent or does not read."""
    import record_kinds   # noqa: E402  the registry's one reader, imported where a kind line needs it
    rel = f"{record_kinds.derive_kit_rel()}/{record_kinds.REGISTRY}"
    try:
        rows = record_kinds.read_record_kinds(root)
    except record_kinds.RecordKindsError as exc:
        raise ValueError(f"{rel} does not read: {exc}") from None
    if rows is None:
        raise ValueError(f"{rel} is absent, so no declared kind can be graded")
    return {r.get("name") for r in rows}


def read_question(rel, text) -> str:
    """The text of the record's first unfenced `# ` heading, its markers stripped, else the file stem."""
    for line in tree_lib.unfenced(text):
        if line.startswith("# "):
            return re.sub(r"[*`]", "", line[2:]).strip().rstrip("#").strip()
    return pathlib.PurePosixPath(rel).stem


def read_research_returns(root, tracked, conf) -> list:
    """S3: every tracked record bound `research` that declares `research-return`, as `{path, build, date,
    question}`, sorted by build, date and path. `tracked` None reads `git ls-files`."""
    tracked = read_tracked(root) if tracked is None else tracked
    hits = {p for p, (name, _why) in read_kind_hits(root, tracked, conf).items() if name == KIND}
    binds = tree_lib.read_bindings(root, sorted(hits), conf)
    texts = read_texts(root, sorted(hits))
    prefix = f"{conf['MEMORY_ROOT']}/builds/"
    rows = [{"path": p, "build": p[len(prefix):].split("/", 1)[0], "date": read_file_date(p),
             "question": read_question(p, texts.get(p, ""))}
            for p in sorted(hits) if binds.get(p, {}).get("state") == "bound" and binds[p]["kind"] == "research"]
    return sorted(rows, key=lambda r: (r["build"], r["date"], r["path"]))


def check_research_returns(root, tracked, conf) -> tuple:
    """S4: `(findings, notes)`, each finding `(<arm>) <path> · <why>`, each note a line to print as it is.
    ValueError where the cutoff, the tree or the registry does not read. `tracked` None reads `git ls-files`."""
    cutoff = read_cutoff(conf)
    tracked = read_tracked(root) if tracked is None else tracked
    hits = read_kind_hits(root, tracked, conf)
    findings, notes = [], []
    if hits:
        binds = tree_lib.read_bindings(root, sorted(hits), conf)
        names = read_kind_names(root)
        for rel, (name, why) in sorted(hits.items()):
            if why:
                findings.append(f"(c) {rel} · {why}: a record declares one kind")
                continue
            rec = binds.get(rel, {})
            if rec.get("state") != "bound" or rec.get("kind") != "research":
                findings.append(f"(a) {rel} · declares kind {name}, and its Serves line does not bind research")
            if name == KIND and rel.endswith(INSTRUMENTS):
                findings.append(f"(b) {rel} · declares {KIND} on an instruments record")
            if name not in names:
                findings.append(f"(c) {rel} · declares kind {name}, which names no row of the record-kind registry")
    if not cutoff:
        notes.append(f"{SAY}: dated arm off — {CUTOFF_KEY} is blank")
        return findings, notes
    paths = read_named_paths(tracked, conf)
    texts = read_texts(root, paths)
    for rel in scan_predicate_population(paths, texts, instruments=True):
        date = read_file_date(rel)
        if not date or tree_lib.read_declared_kind(texts[rel]) != (None, None):
            continue
        if date >= cutoff:
            findings.append(f"(d) {rel} · dated {date}, on or after {CUTOFF_KEY} {cutoff}, and declares no kind")
        elif not rel.endswith(INSTRUMENTS):
            findings.append(f"(d) {rel} · not backfilled: a return dated {date}, before {CUTOFF_KEY} {cutoff}, "
                            "declaring no kind; run research_returns.py --backfill")
    return findings, notes


def derive_insert_at(text) -> int | None:
    """The 0-based line index the blank line and the kind line go before: after the header run under the
    record's first head Serves line. None where the kind line would land past the head, or the insert would
    push a header line `BIND_RE` or `HEAD_EDGE_RE` matches out of it."""
    lines = text.split("\n")
    head = list(tree_lib.unfenced_lines(text))
    head = [(n, ln) for n, ln in head if ln is not None][:tree_lib.BIND_HEAD_LINES]
    at = next((i for i, (_n, ln) in enumerate(head) if (mo := tree_lib.BIND_RE.match(ln))
               and mo.group("key") == "Serves" and mo.group("rest").split("<!--", 1)[0].strip()), None)
    if at is None:
        return None
    end = head[at][0]   # the 1-based Serves line, so the 0-based index of the line after it
    while end < len(lines) and (tree_lib.BIND_RE.match(lines[end]) or tree_lib.HEAD_EDGE_RE.match(lines[end])):
        end += 1
    last = at + end - head[at][0]   # the header run's last line, as an index of the head
    if last + 2 >= tree_lib.BIND_HEAD_LINES:
        return None
    # every head line below the run moves down two, so one of the head's last two lines leaves it
    pushed = any(tree_lib.BIND_RE.match(ln) or tree_lib.HEAD_EDGE_RE.match(ln)
                 for _n, ln in head[tree_lib.BIND_HEAD_LINES - 2:])
    return None if pushed else end


def write_research_kinds(root, tracked=None, conf=None) -> tuple:
    """S5 `--backfill`: `(lines, exit)`, each path written, each `not backfilled` record, then `backfilled <n>`."""
    try:
        conf = conf or read_conf(root)
        tracked = read_tracked(root) if tracked is None else tracked
    except ValueError as exc:
        return [f"{SAY}: refused · {exc}"], 2
    paths = read_named_paths(tracked, conf)
    texts = read_texts(root, paths)
    lines, refused, written = [], [], 0
    for rel in scan_predicate_population(paths, texts):
        if tree_lib.read_declared_kind(texts[rel]) != (None, None):
            continue
        at = derive_insert_at(texts[rel])
        if at is None:
            refused.append(f"not backfilled · {rel} · head window")
            continue
        file = pathlib.Path(root, rel)
        raw = file.read_bytes().decode("utf-8")
        eol, parts = "\r\n" if "\r\n" in raw else "\n", raw.split("\n")
        if at < len(parts):
            parts[at:at] = [eol[:-1], KIND_LINE + eol[:-1]]
            raw = "\n".join(parts)
        else:   # the header run ends the file unterminated, and so does the kind line after it
            raw += eol + eol + KIND_LINE
        file.write_bytes(raw.encode("utf-8"))
        written += 1
        lines.append(rel)
    return lines + refused + [f"backfilled {written}"], 0


def read_rev_population(root, rev, conf) -> list:
    """The predicate's population at `rev`, read through `git ls-tree` and `git cat-file`; ValueError where the
    revision does not read."""
    m = conf["MEMORY_ROOT"]
    try:
        listed = tree_lib.read_git_output(root, ("ls-tree", "-r", "-z", "--name-only", rev, "--", f"{m}/builds/"))
    except OSError as exc:
        raise ValueError(str(exc)) from None
    paths = read_named_paths([p for p in listed.decode("utf-8", "replace").split("\0") if p], conf)
    try:
        blobs = tree_lib.read_blobs_at(root, [(rev, p) for p in paths])
    except OSError as exc:
        raise ValueError(str(exc)) from None
    return scan_predicate_population(paths, {p: t for (_r, p), t in blobs.items() if t is not None})


def run_population(root, rev, missing) -> tuple:
    """`--population <rev> [--missing]`: `(lines, exit)`."""
    try:
        conf = read_conf(root)
        pop = read_rev_population(root, rev, conf)
        tracked = set(read_tracked(root)) if missing else set()
    except ValueError as exc:
        return [f"{SAY}: refused · {exc}"], 2
    prefix = f"{conf['MEMORY_ROOT']}/builds/"
    builds = {p[len(prefix):].split("/", 1)[0] for p in pop}
    lines = [f"research returns at {rev}: {len(pop)} files in {len(builds)} builds"]
    if missing:
        held = [p for p in pop if p in tracked]
        blobs = tree_lib.read_blobs_at(root, [("HEAD", p) for p in held])
        gone = [p for p in held if blobs.get(("HEAD", p)) is None
                or tree_lib.read_declared_kind(blobs[("HEAD", p)])[0] is None]
        lines += gone + [f"missing {len(gone)}"]
    return lines, 0


def run_check(root) -> tuple:
    """`--check`: `(lines, exit)`."""
    try:
        findings, notes = check_research_returns(root, None, read_conf(root))
    except ValueError as exc:
        return [f"{SAY}: refused · {exc}"], 2
    return notes + findings + [f"{SAY}: {len(findings)} finding(s)"], 1 if findings else 0


# ------------------------------------------------------------------------------------------ the fixture
FIXTURE_UNIT = "TOOL-fRet-1"
FIXTURE_CUTOFF = "2026-06-01"
FIXTURE_BUILD = "memory/builds/fRet"
FIXTURE_DIR = f"{FIXTURE_BUILD}/build/2026-{{}}-build-{FIXTURE_UNIT}-research-{{}}.md"
RETURN = FIXTURE_DIR.format("07-01", "scout")
EARLY = FIXTURE_DIR.format("05-01", "early")
JOURNAL = f"{FIXTURE_BUILD}/prompts/2026-07-01-prompt-{FIXTURE_UNIT}-brief.md"
INSTRUMENT = FIXTURE_DIR.format("07-01", "probes-instruments")
DESIGN = FIXTURE_DIR.format("07-02", "design")
PLANTS = ("kind-line", "select", "design-unmarked", "instruments-unmarked", "not-backfilled", "marker-on-journal",
          "instruments-marked", "kind-unregistered", "cutoff-blank", "backfill", "host")


def render_record(title, token, kind=None) -> str:
    """A fixture record: its H1, its Serves and cause lines, its kind line where `kind` names one, a body."""
    head = f"# {title}\n\n**Serves:** {token} {FIXTURE_UNIT}\n**Caused-by:** {FIXTURE_UNIT}\n\n"
    return head + (f"kind: {kind}\n\n" if kind else "") + "the body\n"


def render_conf(cutoff) -> str:
    """The fixture's `.memory-tree.conf`, its cutoff `cutoff`."""
    return (f'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\n{CUTOFF_KEY}="{cutoff}"\n')


def write_fixture(top, plant) -> pathlib.Path:
    """The plant's repository under `top`: a conf arming the cutoff, a two-row registry (`research-return`,
    `instrument`), the build `fRet` (README, a spec) and four records, a marked return after the cutoff and
    one before it, a log record, an instruments record declaring `instrument`; committed."""
    import record_kinds   # noqa: E402  the kit's path inside a repository
    root = pathlib.Path(top, "repo")
    files = {
        ".memory-tree.conf": render_conf(FIXTURE_CUTOFF),
        f"{record_kinds.derive_kit_rel()}/{record_kinds.REGISTRY}": "".join(
            f'[[record-kind]]\nname = "{n}"\ntag = "record.{n}"\n\n' for n in (KIND, "instrument")),
        f"{FIXTURE_BUILD}/README.md": ("---\nslug: fRet\nnode: a\nopened: 2026-05-01\nstreams: tooling\nroster: TOOL\n"
                                       f"ids: {FIXTURE_UNIT}\n---\n\n# fRet\n"),
        f"{FIXTURE_BUILD}/spec/2026-05-01-spec-{FIXTURE_UNIT}.md": (
            f"# {FIXTURE_UNIT} — the fixture's unit\n\n"
            "**Status:** OPEN · rev-1 · 2026-05-01 · node a · Tier-1 · base 00000000\n"),
        RETURN: render_record("Scout return", "research", KIND),
        EARLY: render_record("Early return", "research", KIND),
        JOURNAL: render_record("A brief", "log"),
        INSTRUMENT: render_record("Probes", "research", "instrument"),
    }
    write_files(root, files)
    for args in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main")):
        p = run_git(root, *args)
        if p.returncode:
            raise ValueError(f"the fixture's git {args[0]} refused: {p.stderr.strip()}")
    write_commit(root, "research-returns fixture")
    return root


def write_files(root, files) -> None:
    """Each `{rel: text}` written under `root` as UTF-8 bytes, its lines ended as the text ends them."""
    for rel, text in files.items():
        p = pathlib.Path(root, rel)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))


def write_commit(root, msg) -> None:
    """Every change at `root` staged and committed, hooks off."""
    for args in (("add", "-A"), ("commit", "-q", "--no-verify", "--allow-empty", "-m", msg)):
        p = run_git(root, *args)
        if p.returncode:
            raise ValueError(f"the fixture's git {args[0]} refused: {p.stderr.strip()}")


def check_kind_line() -> tuple:
    """AC1: the line read on line 5, never inside a fence or past the head, and two lines read as a reason."""
    body = render_record("Kind line", "research").replace(f"**Caused-by:** {FIXTURE_UNIT}\n", "")   # its body on line 5
    cases = {
        "on line 5": (body.replace("the body\n", f"{KIND_LINE}\n"), (KIND, None)),
        "inside a fence": (body.replace("the body\n", f"```\n{KIND_LINE}\n```\n"), (None, None)),
        "past the head": (body + "line\n" * tree_lib.BIND_HEAD_LINES + f"{KIND_LINE}\n", (None, None)),
    }
    lines, ok = [], True
    for label, (text, want) in cases.items():
        got = tree_lib.read_declared_kind(text)
        ok &= got == want
        lines.append(f"{SAY}: fixture kind-line · {label} · {got}")
    two = tree_lib.read_declared_kind(body.replace("the body\n", f"{KIND_LINE}\n\nkind: instrument\n"))
    ok &= two[0] is None and "line 5" in (two[1] or "") and "line 7" in (two[1] or "")
    lines.append(f"{SAY}: fixture kind-line · two lines · {two}")
    return lines, ok


def check_backfill_plant(root) -> tuple:
    """AC6: three unmarked returns written once, two added lines each, the instruments record and the head-window
    record untouched, and a second run writing nothing."""
    planted = {FIXTURE_DIR.format("05-03", "a"): render_record("Return a", "research"),
               FIXTURE_DIR.format("05-03", "b"): render_record("Return b", "research").replace("\n", "\r\n"),
               FIXTURE_DIR.format("05-03", "c"): render_record("Return c", "research").split("\n", 2)[2]
               + "# Return c\n",
               FIXTURE_DIR.format("05-03", "d-instruments"): render_record("Probes d", "research"),
               FIXTURE_DIR.format("05-03", "e"): "# Return e\n" + "line\n" * 7 + render_record("e", "research")}
    write_files(root, planted)
    write_commit(root, "the backfill plant")
    first, _rc = write_research_kinds(root)
    numstat = run_git(root, "diff", "--numstat").stdout.split("\n")
    second, _rc = write_research_kinds(root)
    after = run_git(root, "diff", "--numstat").stdout.split("\n")
    written = sorted(list(planted)[:3])
    ok = (sorted(ln for ln in first if ln in planted) == written and first[-1] == "backfilled 3"
          and f"not backfilled · {list(planted)[4]} · head window" in first
          and sorted(x for x in numstat if x) == sorted(f"2\t0\t{p}" for p in written)
          and second == [f"not backfilled · {list(planted)[4]} · head window", "backfilled 0"] and after == numstat)
    return first + second + [f"{SAY}: fixture backfill · numstat · {x}" for x in numstat if x], ok


def check_host_plant(root) -> tuple:
    """AC10: `gen_build_index.py --check` in the rendered tree prints no kind heading and exits 0; with the
    `marker-on-journal` plant it prints the heading and exits 1 with no drift."""
    import gen_build_index as gbi   # noqa: E402  the host, at call time
    gen = str(KIT / "gen_build_index.py")
    write_files(root, {f"memory/{gbi.STALE_HEADER_WAIVER}": "# empty\n"})

    def run_gen(verb):
        p = subprocess.run([sys.executable, gen, verb], cwd=root, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", stdin=subprocess.DEVNULL,
                           env=dict(os.environ, PYTHONIOENCODING="utf-8"))   # a piped child takes the locale codec else
        return p.returncode, p.stdout + p.stderr

    rc, out = run_gen("--write")
    if rc:
        return [f"{SAY}: fixture host · --write exited {rc}: {out.strip()}"], False
    write_commit(root, "rendered")
    clean_rc, clean = run_gen("--check")
    write_files(root, {JOURNAL: render_record("A brief", "log", KIND)})
    run_git(root, "add", "-A")
    red_rc, red = run_gen("--check")
    heading = "build-index VERDICT — research-return"
    ok = (clean_rc == 0 and heading not in clean and red_rc == 1 and heading in red and JOURNAL in red
          and "DRIFT" not in red)
    return [f"{SAY}: fixture host · clean · exit {clean_rc}", *clean.strip().split("\n"),
            f"{SAY}: fixture host · planted · exit {red_rc}", *red.strip().split("\n")], ok


#: each check-graded plant: the files it writes, the conf it writes, the arm and path its finding names
CHECK_PLANTS = {
    None: ({}, None, None),
    "design-unmarked": ({DESIGN: render_record("A design", "research")}, None, ("(d)", DESIGN)),
    "instruments-unmarked": ({FIXTURE_DIR.format("07-02", "tools-instruments"): render_record("Tools", "research")},
                             None, ("(d)", FIXTURE_DIR.format("07-02", "tools-instruments"))),
    "not-backfilled": ({FIXTURE_DIR.format("05-02", "late"): render_record("Late", "research")}, None,
                       ("(d)", FIXTURE_DIR.format("05-02", "late"), "not backfilled")),
    "marker-on-journal": ({JOURNAL: render_record("A brief", "log", KIND)}, None, ("(a)", JOURNAL)),
    "instruments-marked": ({INSTRUMENT: render_record("Probes", "research", KIND)}, None, ("(b)", INSTRUMENT)),
    "kind-unregistered": ({RETURN: render_record("Scout return", "research", "scout-return")}, None, ("(c)", RETURN)),
    "cutoff-blank": ({FIXTURE_DIR.format("05-02", "late"): render_record("Late", "research")}, "", None),
}


def check_check_plant(root, plant) -> tuple:
    """AC3 to AC5: `--check` over the plant, exit 1 with one finding naming its arm and path, or exit 0 where
    the plant expects none, the off line printed under a blank cutoff."""
    files, cutoff, want = CHECK_PLANTS[plant]
    if cutoff is not None:
        files = {**files, ".memory-tree.conf": render_conf(cutoff)}
    write_files(root, files)
    run_git(root, "add", "-A")
    lines, rc = run_check(root)
    found = [ln for ln in lines if ln.startswith("(")]
    if want is None:
        ok = rc == 0 and not found and (cutoff != "" or f"{SAY}: dated arm off" in "\n".join(lines))
    else:
        ok = rc == 1 and len(found) == 1 and all(w in found[0] for w in want)
    return lines, ok


def check_select_plant(root) -> tuple:
    """AC2: the selector returns the returns declaring the kind alone, never the unmarked design record or the
    log record, with the build, date and H1 text of each."""
    write_files(root, {DESIGN: render_record("A design", "research")})
    run_git(root, "add", "-A")
    rows = read_research_returns(root, None, read_conf(root))
    want = [{"path": EARLY, "build": "fRet", "date": "2026-05-01", "question": "Early return"},
            {"path": RETURN, "build": "fRet", "date": "2026-07-01", "question": "Scout return"}]
    return [f"{SAY}: fixture select · {r}" for r in rows], rows == want


def run_fixture(plant) -> tuple:
    """`--fixture [--plant <case>]`: the case's repository under the system temp directory, its case run, then
    one `PASS` or `FAIL` line. -> `(lines, exit)`."""
    if plant is not None and plant not in PLANTS:
        return [f"{SAY}: refused · no plant {plant!r}: the plants are {', '.join(PLANTS)}"], 2
    label = plant or "none"
    if plant == "kind-line":
        lines, ok = check_kind_line()
    else:
        from deviation_join import remove_tree, set_fixture_env   # noqa: E402  the kit's fixture helpers
        top = pathlib.Path(tempfile.mkdtemp(prefix="rr-"))
        try:
            with set_fixture_env():
                root = write_fixture(top, plant)
                if plant == "backfill":
                    lines, ok = check_backfill_plant(root)
                elif plant == "host":
                    lines, ok = check_host_plant(root)
                elif plant == "select":
                    lines, ok = check_select_plant(root)
                else:
                    lines, ok = check_check_plant(root, plant)
        except (ValueError, OSError) as exc:
            return [f"{SAY}: fixture {label} could not be built: {exc}"], 2
        finally:
            remove_tree(top)
    return lines + [f"{SAY}: fixture {label} · {'PASS' if ok else 'FAIL'}"], 0 if ok else 1


def main(argv) -> int:
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    root = pathlib.Path(run_git(".", "rev-parse", "--show-toplevel").stdout.strip() or ".")
    if argv == ["--check"]:
        lines, rc = run_check(root)
    elif argv == ["--backfill"]:
        lines, rc = write_research_kinds(root)
    elif len(argv) in (2, 3) and argv[0] == "--population" and argv[1] and argv[2:] in ([], ["--missing"]):
        lines, rc = run_population(root, argv[1], argv[2:] == ["--missing"])
    elif argv == ["--fixture"]:
        lines, rc = run_fixture(None)
    elif len(argv) == 3 and argv[:2] == ["--fixture", "--plant"]:
        lines, rc = run_fixture(argv[2])
    else:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    for line in lines:
        print(line)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
