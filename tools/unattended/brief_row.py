#!/usr/bin/env python3
"""brief_row.py — the one Python reader of a `brief` row, and whether a row is owed (TOOL-aPunctualBrief-1).

    python brief_row.py at <slug> <unit> [--tree <commit>]    # the index where --tree is absent
    python brief_row.py --fixture

`at` runs in the repository its working directory sits in and prints one line:

    0  stdout  brief-row: usable · <unit> · <hash> <path>
    0  stdout  brief-row: not-owed · <unit> · <why>
    1  stdout  brief-row: unusable · <unit> · <word> · <detail>
    2  stderr  brief-row: did not run · <why>

`<word>` is `no-row`, `bad-hash`, `no-file`, `moved` or, of the index alone, `left-out`: the work tree's run
record ends in another row for the unit than the index's does. The LAST row of the unit decides, as it does
for `check-brief-recorded.sh`. A row is owed on that leg's terms, which `derive_owed` asks in its order.

The index is the one git hands a hook in `GIT_INDEX_FILE`, so a commit made with pathspecs is judged by the
tree it makes. Replace refs and grafts are off. `.unattended.conf` is read as text and never executed.

WHAT IT DOES NOT CHECK: whether the brief is any good, whether the row's stamp is true, and an object git
fails to read after the repository, the tree and the index have answered, which reads as absent.
"""
from __future__ import annotations

import argparse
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
    place = f"at {tree[:8]}" if tree else "in the index"
    rows = read_rows(read_text(objects, tree, run) or "", unit)
    if not rows:
        return "no-row", f"{run} holds no brief row for it {place}"
    _, digest, path = rows[-1]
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


def render_row(text="one\n", unit=FX_UNIT, path=FX_BRIEF, digest=None) -> str:
    """One brief row as the driver's `park` writes it, recording `text` as the brief's bytes."""
    return f"\n2026-02-03T00:00:00Z brief · item {unit} · reason {digest or derive_blob(text)} {path}\n"


#: The state every case departs from by one edit: owed, and usable.
FX_FILES = {
    CONF: "export MEMORY_ROOT='records'  # the root\nBRIEF_RECORDED_CUTOFF=\"\"\n"
          "  BRIEF_RECORDED_CUTOFF=\"2026-01-01\"  # the last assignment\n",
    f"{FX_ROOT}/README.md": "---\nopened: 2026-02-02\n---\n",
    FX_RUN: FX_HEAD + render_row(),
    FX_BRIEF: "one\n",
    "product.txt": "a\n",
}


def write_state(repo, **edits) -> None:
    """The work tree and the index set to `FX_FILES` under `edits`: `conf`, `readme`, `run`, `brief` or
    `product`, each the file's text, or None for no such file."""
    paths = dict(zip(("conf", "readme", "run", "brief", "product"), FX_FILES))
    wanted = FX_FILES | {paths[k]: v for k, v in edits.items()}
    for rel, text in wanted.items():
        path = repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if text is None:
            path.unlink(missing_ok=True)
        else:
            path.write_bytes(text.encode("utf-8"))
    run_git(repo, "add", "-A")


def write_commit(repo, **edits) -> str:
    """A commit holding `write_state`'s files, past every hook; its sha."""
    write_state(repo, **edits)
    run_git(repo, "commit", "-q", "--allow-empty", "--no-verify", "-m", "state")
    return run_git(repo, "rev-parse", "HEAD")


def build_fixture_repo(top) -> pathlib.Path:
    """A repository at `top/r` whose one hook, `commit-msg`, runs this module's `at` over the handed index."""
    repo, hooks = top / "r", top / "hooks"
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
        for case, line, said in (("a driver with no terminal set", 'PHASES_TERMINAL=""\n', "the driver's"),
                                 ("no policy kit", 'PHASES_TERMINAL="LANDED"\n', "the policy kit's")):
            kit = top / case.replace(" ", "-") / "kit"
            kit.mkdir(parents=True)
            for name in ("brief_row.py", "history_store.py"):
                shutil.copyfile(KIT / name, kit / name)
            (kit / "unattended.sh").write_bytes(line.encode("utf-8"))
            check_answer(case, 2, none + said, "tFx", FX_UNIT, "--tree", states[0], module=kit / "brief_row.py")
        if run_git(repo, "rev-parse", "HEAD") == head:
            print_case("the exit 2 cases committed their states", "HEAD did not move, so no conf case ran")
    print(f"{SAY}: fixture · {counts['cases']} case(s) · {counts['failed']} failed")
    return 1 if counts["failed"] else 0


def main(argv=None) -> int:
    """The command line: the `at` verb or the fixture; its exit."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    parser = argparse.ArgumentParser(prog="brief_row.py", description="whether a tree holds a unit's brief row")
    parser.add_argument("--fixture", action="store_true", help="stage every answer in a scratch repository")
    verb = parser.add_subparsers(dest="verb").add_parser("at", help="ask the index, or the commit --tree names")
    verb.add_argument("slug")
    verb.add_argument("unit")
    verb.add_argument("--tree")
    args = parser.parse_args(argv)
    if args.fixture:
        return run_fixture()
    if args.verb is None:
        parser.error("at <slug> <unit>, or --fixture")
    try:
        code, line = read_answer(args.slug, args.unit, args.tree)
    except Exception as exc:  # noqa: BLE001 - a crash would exit 1, which a caller reads as a refusal
        print(f"{SAY}: did not run · {exc}", file=sys.stderr)
        return 2
    print(f"{SAY}: {line}")
    return code


if __name__ == "__main__":
    sys.exit(main())
