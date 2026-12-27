#!/usr/bin/env python3
"""selftest — the improve kit's self-test, withheld from adopters (kit.toml).

    python <this kit>/selftest.py

It builds one small repository in an owned temp directory, with a manifest, two gates and a few scripts, and commits one
plant per row of PLANTS. All plants share a parent, so they share one bench and its old readings. Each row says the
verdict its plant has to get and words the reason has to hold, so a plant whose commands never ran fails. Each row of
BREAKS then grades one plant again with one rule of prove.py replaced by a stand-in that breaks it, and fails where the
verdict stays: a check nobody saw fail proves nothing.

The same repository holds the ranges of RANGES, whose commits are dated. measure.py reads them, each file of the range
`limits` passes the limits its row of OVER names, and each row of RANGE_BREAKS moves one outcome.

The direct check of one plant or one range, which starts no suite:

    python -c "import selftest; print(selftest.run_plant('smaller'))"
    python -c "import selftest; print(selftest.run_plant('smaller', broken='measure_size'))"
    python -c "import selftest; print(selftest.run_range('limits', budget=0))"
    python -c "import selftest; print(selftest.run_range('limits', broken='scan_unused', budget=0))"

What it does NOT see: how noise moves a time. The timed plants run for real and are timed by a fixed clock.
"""
import atexit
import contextlib
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import measure  # noqa: E402  the files under test, beside this one
import prove  # noqa: E402


# >>> remove_tree_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# A TREE REMOVAL THAT NEVER SWALLOWS A READ-ONLY FILE (TOOL-dQuietDisk-9 S1). git writes its objects
# read-only, and on Windows an unlink of one raises, so `rmtree(..., ignore_errors=True)` left every
# fixture repository's objects in the temp folder. The hook clears the bit on the failing path and
# retries it once; a removal that still fails raises nothing and answers False, as `ignore_errors` did.
def remove_tree(path) -> bool:
    """`path` removed, read-only files included; True when it is gone. Never raises."""
    def set_writable(func, failed, _exc):
        try:
            os.chmod(failed, 0o700)
            func(failed)
        except OSError:
            pass
    try:
        shutil.rmtree(path, onexc=set_writable)
    except OSError:
        pass
    return not os.path.lexists(path)


@contextlib.contextmanager
def build_scratch_dir(prefix=None):
    """A fresh `tempfile.mkdtemp` directory for the `with` block, removed by `remove_tree` on exit."""
    made = tempfile.mkdtemp(prefix=prefix)
    try:
        yield made
    finally:
        remove_tree(made)
# <<< remove_tree_py


# >>> owned_work_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# THE OWNED ROOT A PROCESS SITS IN: the nearest of `path` and its parents named `gate-work.*` and
# holding an `owner` file, a bar's `$WORK` or a suite's own root (TOOL-dQuietDisk-9 S2).
def resolve_owned_work(path):
    """The owned `gate-work.*` directory at or above `path`, a pathlib.Path, or None."""
    here = pathlib.Path(path).absolute()
    for d in (here, *here.parents):
        if d.name.startswith("gate-work.") and (d / "owner").is_file():
            return d
    return None
# <<< owned_work_py


# >>> owned_tempdir_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# A PYTHON SUITE'S OWNED ROOT (TOOL-dQuietDisk-9 S2, S9). Nested in an owned root, a bar's or another
# suite's, it takes that temp dir and makes nothing. Otherwise it sweeps each dead `py:` owner's root
# of this repository, or of a common dir that names no directory, makes `gate-work.*` with an owner
# line and `tmp`, points `tempfile` and the `TMPDIR`, `TEMP` and `TMP` its children read there, and
# removes the whole root at exit. A kill leaves the root with its owner, for the next suite to sweep.
def read_pid_alive(pid) -> bool:
    """False only when `pid` is provably gone; any error reads as alive, so a sweep can only keep."""
    if os.name == "nt":
        # Never `os.kill` here: signal 0 on Windows is CTRL_C_EVENT, sent to the pid's console group.
        try:
            import ctypes
            k32 = ctypes.WinDLL("kernel32", use_last_error=True)
            k32.OpenProcess.restype = ctypes.c_void_p
            handle = k32.OpenProcess(0x1000, False, int(pid))  # PROCESS_QUERY_LIMITED_INFORMATION
            if not handle:
                return ctypes.get_last_error() != 87  # ERROR_INVALID_PARAMETER: no such process
            try:
                code = ctypes.c_ulong()
                if not k32.GetExitCodeProcess(ctypes.c_void_p(handle), ctypes.byref(code)):
                    return True
                return code.value == 259  # STILL_ACTIVE
            finally:
                k32.CloseHandle(ctypes.c_void_p(handle))
        except (OSError, AttributeError, ValueError):
            return True
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False
    except (OSError, ValueError):
        return True
    return True


def scan_dead_scratch(ambient, common) -> list:
    """Removes each `gate-work.*` directly under `ambient` whose owner names a dead `py:` pid and
    `common`, or an absolute common dir that names no directory; an empty `common` removes nothing.
    Returns the roots removed, and says one stderr line per root it sweeps."""
    removed = []
    if not common:
        return removed
    try:
        names = sorted(os.listdir(ambient))
    except OSError:
        return removed
    for name in names:
        root = os.path.join(ambient, name)
        if not name.startswith("gate-work.") or not os.path.isdir(root):
            continue
        try:
            with open(os.path.join(root, "owner"), encoding="utf-8") as fh:
                fields = fh.readline().rstrip("\r\n").split("\t")
        except (OSError, UnicodeDecodeError):
            continue
        pid = fields[0][3:] if fields[0].startswith("py:") else ""
        if len(fields) < 2 or not (pid.isascii() and pid.isdigit()):
            continue
        if fields[1] != common and (not os.path.isabs(fields[1]) or os.path.isdir(fields[1])):
            continue
        if read_pid_alive(int(pid)):
            continue
        print(f"owned-scratch: sweeping the scratch of a dead suite (pid {pid}): {root}", file=sys.stderr)
        if remove_tree(root):
            removed.append(root)
    return removed


def init_owned_tempdir() -> str:
    """The temp dir this process's scratch lands in, owned and removed at exit; see the block's head."""
    ambient = tempfile.gettempdir()
    if resolve_owned_work(ambient) is not None:
        tempfile.tempdir = ambient
        return ambient
    try:
        got = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
                             capture_output=True, text=True, encoding="utf-8", errors="replace",
                             check=False, stdin=subprocess.DEVNULL)
        common = got.stdout.strip() if got.returncode == 0 else ""
    except OSError:
        common = ""
    scan_dead_scratch(ambient, common)
    root = tempfile.mkdtemp(prefix="gate-work.", dir=ambient)
    atexit.register(remove_tree, root)
    staged = os.path.join(root, f"owner.{os.getpid()}.tmp")
    with open(staged, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"py:{os.getpid()}\t{common}\t{int(time.time())}\n")
    os.replace(staged, os.path.join(root, "owner"))
    tmp = os.path.join(root, "tmp")
    os.mkdir(tmp)
    tempfile.tempdir = tmp
    for name in ("TMPDIR", "TEMP", "TMP"):
        os.environ[name] = tmp
    return tmp
# <<< owned_tempdir_py


# >>> suite_grant_py — canonical copy: suite_grant.py in gov's lib dir (byte-identical; gated)
def check_suite_grant(name, covers):
    """Return when this launch may run the suite <name>; else print the refusal and exit 77."""
    import os
    import re
    import sys
    import time
    if not os.environ.get("CLAUDECODE"):
        return
    life = 43200
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", sid):
        sid = ""
    now = int(time.time())
    common = ""
    if sid:
        # walk up from the suite's own directory to the nearest .git; a FILE means a linked
        # worktree: its gitdir line, then the commondir file beside it, relative to the file's dir
        d = os.path.abspath(os.path.dirname(sys.argv[0]) or ".")
        while True:
            dot = os.path.join(d, ".git")
            if os.path.isdir(dot):
                common = dot
                break
            if os.path.isfile(dot):
                try:
                    with open(dot, encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                if not line.startswith("gitdir: ") or len(line) == len("gitdir: "):
                    break
                g = line[len("gitdir: "):]
                if not re.match(r"/|[A-Za-z]:", g):
                    g = os.path.join(d, g)
                try:
                    with open(os.path.join(g, "commondir"), encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                common = g if not line else line if re.match(r"/|[A-Za-z]:", line) else os.path.join(g, line)
                break
            up = os.path.dirname(d)
            if up == d:
                break
            d = up
    if common:
        try:
            with open(os.path.join(common, "suite-grants", sid + ".tsv"), encoding="utf-8",
                      errors="replace", newline="") as fh:
                for raw in fh:
                    at, s, names = (re.split(r"\t+", raw.rstrip("\n").strip("\t"), maxsplit=2) + ["", ""])[:3]
                    names = names.rstrip("\r")
                    if not at.isdigit() or not at.isascii():
                        continue
                    if s == sid and 0 <= now - int(at) <= life:
                        if (" %s " % name) in (" %s " % names) or " all " in (" %s " % names):
                            return
        except OSError:
            pass
    sys.stdout.flush()
    sys.stdout.buffer.write(("skipped — %s · owner opt-in absent\n  %s covers %s. To let an agent run it "
                             "in this session, the owner types this line in chat: slow suites: %s\n"
                             % (name, name, covers, name)).encode("utf-8"))
    sys.stdout.buffer.flush()
    sys.exit(77)
# <<< suite_grant_py


ROOT = prove.ROOT_SLASH  # the fixture's kits sit where this repository's do
LIST_PY = '''\
import pathlib
import subprocess
import sys


def read_rows():
    text = pathlib.Path("data/rows.txt").read_text(encoding="utf-8")
    rows = text.split()
    return rows


def spare_helper():
    return 1


def show(rows):
    if len(rows) > 900:
        print("too many")
    for name in ("one", "two"):
        subprocess.run(["git", "--version"], stdout=subprocess.DEVNULL)
    total = 0
    for row in rows:
        total += len(row)
    print("rows", len(rows), "size", total, rows)


if sys.argv[1:] == ["--check"]:
    show(read_rows())
'''
WAIT_PY = '''\
import pathlib
import sys
import time

if sys.argv[1:] != ["--check"]:
    sys.exit(1)
rows = pathlib.Path("data/rows.txt").read_text(encoding="utf-8").split()
time.sleep(0.2)
print("rows", rows)
'''
DEAF_PY = '''\
import pathlib
import sys

if sys.argv[1:]:
    sys.exit(1)
text = pathlib.Path("data/rows.txt").read_text(encoding="utf-8")
print("ready")
'''
GATE_PY = '''\
import pathlib
import sys

path = pathlib.Path("data/rows.txt")
rows = path.read_text(encoding="utf-8").split() if path.exists() else []
unique = set(rows)
count = len(unique)
print("rows", count)
sys.exit(count != 40)
'''
CALM_PY = GATE_PY.replace("sys.exit(count != 40)", "sys.exit(0)")
# a file that a leg names is a gate file, so the scripts of the ordinary plants have a --check and no leg
LEGS = [
    {"name": "deaf", "subject": "repo", "chunk": "product", "argv": ["python3", "{prefix}/deaf.py"], "guard": None},
    {"name": "deaf, with a flag it refuses", "subject": "repo", "chunk": "product", "argv": ["python3", "{prefix}/deaf.py", "--loud"]},
    {"name": "rows", "subject": "repo", "chunk": "product", "argv": ["python3", "{prefix}/check_rows.py"]},
    {"name": "calm", "subject": "repo", "chunk": "product", "argv": ["python3", "{prefix}/check_calm.py"]},
    {"name": "held", "subject": "kit", "chunk": "selftests", "argv": ["python3", "{prefix}/list.test.py"],
     "guard": ["{prefix}/list.py"]},
    {"name": "held by its chunk", "subject": "repo", "chunk": "selftests", "argv": ["python3", "{prefix}/deaf.py", "--held"]},
]
FILES = {
    ROOT + "list.py": LIST_PY, ROOT + "wait.py": WAIT_PY, ROOT + "deaf.py": DEAF_PY, ROOT + "lone.py": "print('alone')\n",
    ROOT + "check_rows.py": GATE_PY, ROOT + "check_calm.py": CALM_PY,
    ROOT + "gate-legs.json": json.dumps(LEGS, indent=1) + "\n", ROOT + "list.test.py": "pass\n",
    ROOT + "fixtures/rows.json": "[]\n", ROOT + "size-limits.txt": "list.py 900\n",
    f"{ROOT}{prove.KIT.name}/prove.py": "pass\n", "memory/project/waivers.txt": "none\n",
    "data/rows.txt": "".join(f"row{n}\n" for n in range(40)), ".gitattributes": "* text eol=lf\n",
}
FEWER = ('("one", "two")', '("one",)')
SHORTER = ("    rows = text.split()\n    return rows\n", "    return text.split()\n")
GATE_EDIT = [("unique = set(rows)\ncount = len(unique)\n", "count = len(set(rows))\n")]
# name: (file, edits, Claims trailer, wanted verdicts, words the reason has to hold)
PLANTS = {
    "fewer processes": ("list.py", [FEWER], "work", ["proven-less-work"], "each part"),
    "smaller": ("list.py", [SHORTER], "size", ["proven-smaller"], "each part"),
    "fewer processes and smaller": ("list.py", [FEWER, SHORTER], "work, size", ["proven-less-work", "proven-smaller"], "each part"),
    "faster": ("wait.py", [("time.sleep(0.2)", "time.sleep(0.0)")], "speed", ["proven-faster"], "each part"),
    "a removed definition nobody names": ("list.py", [("def spare_helper():\n    return 1\n\n\n", "")], "size",
                                          ["proven-smaller"], "each part"),
    "changed output": ("list.py", [('print("rows"', 'print("Rows"')], "size", ["behaviour-changed"],
                       "the unaltered tree · stdout line 1: old `rows 40"),
    "a change seen only on an altered tree": (
        "list.py", [("    return rows\n", "    return rows if len(rows) == 40 else rows[:1]\n")], "size",
        ["behaviour-changed"], "data/rows.txt, "),
    "a file left for the next run": (
        "list.py", [("    rows = text.split()\n", '    rows = text.split()\n    pathlib.Path("rows.cache").write_text(text)\n')],
        "speed", ["behaviour-changed"], "the unaltered tree · left behind: ?? rows.cache"),
    "a file left inside .git": (
        "list.py", [("    rows = text.split()\n", '    rows = text.split()\n    pathlib.Path(".git/rows.cache").write_text(text)\n')],
        "speed", ["behaviour-changed"], "left behind: .git/rows.cache"),
    "a comment": ("list.py", [("    total = 0\n", "    total = 0  # the sum\n")], "size", ["no-gain"], "no speed"),
    "more processes": ("list.py", [('("one", "two")', '("one", "two", "three")')], "work", ["no-gain"], "spawn is higher"),
    "slower": ("wait.py", [("time.sleep(0.2)", "time.sleep(0.4)")], "speed", ["no-gain"], "no speed"),
    "a replaced line and a branch no command runs": (
        "list.py", [("    rows = text.split()\n", "    rows = list(text.split())\n    if len(rows) == 900:\n        rows = []\n")],
        "size", ["unproven"], "list.py new line 10"),
    "an old line no command runs": ("list.py", [('        print("too many")\n', '        print("many")\n')], "size",
                                    ["unproven"], "list.py old line 18"),
    "a command no altered tree moves": ("deaf.py", [('print("ready")', 'print("rea" "dy")')], "size", ["unproven"], "0 of 12"),
    "a gate that goes red": ("check_rows.py", GATE_EDIT, "size", ["proven-smaller"], "each part"),
    "a gate that always exits 0": ("check_calm.py", GATE_EDIT, "size", ["unproven"], "no planted red for " + ROOT + "check_calm.py"),
    "a script with no command": ("lone.py", [("alone", "still alone")], "size", ["unproven"],
                                 f"no command exercises {ROOT}lone.py"),
    "a test edited": ("list.test.py", [("pass", "assert True")], "size", ["does-not-apply"], "list.test.py"),
    "a fixture edited": ("fixtures/rows.json", [("[]", "[1]")], "size", ["does-not-apply"], "fixtures/rows.json"),
    "a waiver list edited": ("/memory/project/waivers.txt", [("none", "one")], "size", ["does-not-apply"], "waivers.txt"),
    "the manifest edited": ("gate-legs.json", [('"rows"', '"the rows"')], "size", ["does-not-apply"], "gate-legs.json"),
    "a limits file edited": ("size-limits.txt", [("900", "901")], "size", ["does-not-apply"], "size-limits.txt"),
    "the improve kit edited": (prove.KIT.name + "/prove.py", [("pass", "assert True")], "size", ["does-not-apply"], "prove.py"),
    "an empty commit": ("list.py", [], "size", ["does-not-apply"], "changes nothing"),
}

# --- the planted ranges -------------------------------------------------------------------------------------------
READ_PY = '''\
import os
import pathlib
import subprocess
import sys

if sys.argv[1:] != ["--check"]:
    sys.exit(2)
for name in ("one",):
    subprocess.run(["git", "--version"])
rows = pathlib.Path("data/rows.txt").read_text(encoding="utf-8").split()
print("rows", len(rows))
'''
SHOWN = 'print("rows", len(rows))\n'
HEAD_TIME = 1780000000  # the head of the range `limits`; it lies more than a window before any run of this suite
SETUP = {
    **{ROOT + name: READ_PY for name in ("long.py", "starts.py", "spare.py", "forks.py", "reads.py", "again.py",
                                         "busy.py", "sour.py")},
    ROOT + "mended.py": READ_PY + "sys.exit(1)\n", ROOT + "moody.py": READ_PY + "print(os.getpid())\n",
    ROOT + "bare.py": "print('bare')\n", ROOT + "gone.py": READ_PY,
    "data/more.txt": "more\n", "page.md": "a page\n",
}
# (range that ends here or None, days before the head, {path: its new text, None to delete it}), in commit order
STEPS = (
    ("setup", 40, SETUP),
    (None, 5, {
        ROOT + "long.py": READ_PY + "# a line of prose\n" * 60,
        ROOT + "starts.py": READ_PY + 'if len(rows) > 900:\n    os.system("git --version")\n',
        ROOT + "spare.py": READ_PY + "\n\ndef idle_rows():\n    return 1\n",
        ROOT + "forks.py": READ_PY.replace('("one",)', '("one", "two")'),
        ROOT + "reads.py": READ_PY + 'pathlib.Path("data/more.txt").read_bytes()\n',
        ROOT + "again.py": READ_PY + 'pathlib.Path("data/rows.txt").read_bytes()\n',
        ROOT + "fresh.py": 'import pathlib\n\n# --check reads two files\nfor name in ("rows", "more"):\n'
                           '    print(len(pathlib.Path(f"data/{name}.txt").read_bytes()))\n',
        ROOT + "mended.py": READ_PY, ROOT + "moody.py": READ_PY, ROOT + "sour.py": READ_PY + "sys.exit(1)\n",
        ROOT + "busy.py": READ_PY + "# one\n", ROOT + "bare.py": "print('one')\n", ROOT + "gone.py": None,
        ROOT + "list.test.py": "assert True\n", ROOT + "fixtures/plan.py": "pass\n", "memory/note.py": "pass\n",
        f"{ROOT}{prove.KIT.name}/prove.py": "assert True\n"}),
    (None, 4, {ROOT + "busy.py": READ_PY + "# two\n", ROOT + "bare.py": "print('two')\n"}),
    (None, 3, {ROOT + "busy.py": READ_PY + "# three\n", ROOT + "bare.py": "print('three')\n",
               ROOT + "starts.py": READ_PY + 'if len(rows) > 901:\n    os.system("git --version")\n'}),
    ("limits", 0, {ROOT + "bare.py": "print('four')\n"}),
    ("a page alone", -1, {"page.md": "the page\n"}),
    ("a file with no command alone", -2, {ROOT + "bare.py": "print('five')\n"}),
)
RANGES = tuple(name for name, *_ in STEPS[1:] if name)
# the files of the range `limits` in the order they have to be ranked, each with the limits it has to pass
OVER = {ROOT + name: over for name, over in (
    ("again.py", ["open", "repeat"]), ("starts.py", ["launches"]), ("forks.py", ["spawn"]), ("long.py", ["net_lines"]),
    ("reads.py", ["open"]), ("spare.py", ["unused"]), ("busy.py", []), ("fresh.py", []), ("mended.py", []), ("moody.py", []))}
TOUCHES = {ROOT + "busy.py": 3, ROOT + "bare.py": 4, ROOT + "starts.py": 2}  # each other file has one


def read_nothing_missed(*_):
    """Reach as if every changed line had run."""
    return {"changed": 1, "reached": 1, "missed": []}


def read_not_shown(*_):
    """A timing that never clears zero."""
    return {"pairs": [], "median": 0, "interval": [0, 0], "reading": "not-shown"}


def measure_swapped(old_runs, new_runs, measure=prove.measure_work):
    """The counts compared the wrong way round."""
    return measure(new_runs, old_runs)


def derive_first(found, settled, derive=prove.derive_verdict):
    """The first proven verdict alone."""
    verdicts, reason = derive(found, settled)
    return verdicts[:1], reason


# (plant, the function of prove.py whose rule is broken, the stand-in that breaks it)
BREAKS = (
    ("a test edited", "check_judging_file", lambda path: False),
    ("changed output", "scan_difference", lambda old, new: None),
    ("a change seen only on an altered tree", "scan_difference", lambda old, new: None),
    ("a replaced line and a branch no command runs", "measure_reach", read_nothing_missed),
    ("a gate that always exits 0", "check_planted_red", bool),
    ("more processes", "measure_work", measure_swapped),
    ("faster", "measure_pairs", read_not_shown),
    ("fewer processes", "measure_work", measure_swapped),
    ("smaller", "measure_size", lambda texts: {"code_lines": 0, "other_lines": 0}),
    ("fewer processes and smaller", "derive_verdict", derive_first),
)


def derive_by_touches(files, order):
    """The ranking with the limits ignored."""
    return sorted(files, key=lambda row: (-row["touches"], row["path"]))


def measure_same(old_runs, new_runs, counts=prove.COUNTS):
    """Counts that never differ."""
    return {count: {"old": [run[count] for run in old_runs], "new": [run[count] for run in new_runs], "reading": "same"}
            for count in counts}


# (the function whose rule is broken, its stand-in, the options of the run, what the outcome is read by)
RANGE_BREAKS = (
    ("check_judging_file", lambda path: False, {"budget": 0}, lambda found: len(found["no_command"])),
    ("derive_order", derive_by_touches, {"budget": 0}, lambda found: found["pick"]),
    ("measure_work", measure_same, {}, lambda found: {row["path"]: row["over"] for row in found["files"]}[ROOT + "forks.py"]),
    ("scan_unused", lambda repo, head, texts: dict.fromkeys(texts, []), {"budget": 0},
     lambda found: {row["path"]: row["over"] for row in found["files"]}[ROOT + "spare.py"]),
)
FIXTURE = {}


def run_fixture_git(repo, *args, at=None):
    """Run git in the fixture with no setting of this machine; return its output, or stop at its error."""
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    if at is not None:
        env.update(GIT_AUTHOR_DATE=f"@{at} +0000", GIT_COMMITTER_DATE=f"@{at} +0000")
    done = subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args],
                          capture_output=True, text=True, encoding="utf-8", env=env, timeout=120)
    if done.returncode:
        raise RuntimeError(f"fixture: git {args[0]}: {done.stderr.strip()}")
    return done.stdout.strip()


def build_ranges(repo, base):
    """Commit STEPS on top of the base, and return {range: (its base, its head)}."""
    run_fixture_git(repo, "checkout", "-q", "--detach", base)
    ranges, start = {}, None
    for name, days, texts in STEPS:
        for path, text in texts.items():
            file = repo / path
            if text is None:
                file.unlink()
                continue
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(text, encoding="utf-8", newline="\n")
        run_fixture_git(repo, "add", "-A")
        run_fixture_git(repo, "commit", "-qm", name or "a step", at=HEAD_TIME - days * 86400)
        if name:
            head = run_fixture_git(repo, "rev-parse", "HEAD")
            ranges[name], start = (start, head), head
    return ranges


def build_fixture():
    """Make the repository, its plants, its ranges and the bench of the plants once; return them as a mapping."""
    if FIXTURE:
        return FIXTURE
    folder = pathlib.Path(init_owned_tempdir()).resolve()
    home = folder / "home"
    home.mkdir()
    os.environ.update(HOME=str(home), XDG_CONFIG_HOME=str(home))  # prove.py's git calls read no setting of this user
    repo = folder / "repo"
    for path, text in FILES.items():
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_text(text, encoding="utf-8", newline="\n")
    run_fixture_git(repo, "init", "-q", "-b", "main")
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-qm", "base")
    base, commits = run_fixture_git(repo, "rev-parse", "HEAD"), {}
    for name, (path, edits, claims, _, _) in PLANTS.items():
        run_fixture_git(repo, "checkout", "-q", "--detach", base)
        file = repo / (path[1:] if path.startswith("/") else ROOT + path)
        text = file.read_text(encoding="utf-8")
        for was, becomes in edits:
            if text.count(was) != 1:
                raise RuntimeError(f"fixture: the plant changes nothing: {name}")
            text = text.replace(was, becomes)
        file.write_text(text, encoding="utf-8", newline="\n")
        run_fixture_git(repo, "commit", "-q", "--allow-empty", "-am", f"{name}\n\nClass: verbose code\nClaims: {claims}")
        commits[name] = run_fixture_git(repo, "rev-parse", "HEAD")
    run_fixture_git(repo, "merge", "-q", "--no-ff", "-m", "a merge", commits["smaller"])
    commits["a merge"] = run_fixture_git(repo, "rev-parse", "HEAD")
    ranges = build_ranges(repo, base)
    run_fixture_git(repo, "checkout", "-q", "main")
    (folder / "w").mkdir()
    bench = prove.build_bench(repo, folder / "w", base, base)

    def read_fixed_clock(side):
        """The sleep one side's wait.py holds. It stands for that side's time, so a busy machine fails no plant."""
        return float(re.search(r"sleep\(([\d.]+)\)", prove.read_side_text(bench[side], ROOT + "wait.py"))[1])
    bench["clock"] = read_fixed_clock
    FIXTURE.update(folder=folder, repo=repo, commits=commits, ranges=ranges, bench=bench)
    return FIXTURE


def run_plant(name, broken=None):
    """Grade one plant and return the object `--json` prints; `broken` names the rule a stand-in breaks first."""
    made = build_fixture()
    bench, swap = made["bench"], contextlib.nullcontext()
    if broken:
        bench = {**bench, "kept": dict(bench["kept"])}  # old readings taken under a broken rule serve no other plant
        stand_in = next(row[2] for row in BREAKS if row[:2] == (name, broken))
        swap = mock.patch.object(prove, broken, stand_in)
    with swap:
        return prove.measure_commit(made["repo"], made["commits"][name], bench=bench)


def run_range(name, broken=None, **options):
    """Measure one range and return the object `--json` prints; `broken` names the rule a stand-in breaks first."""
    made, swap = build_fixture(), contextlib.nullcontext()
    if broken:
        stand_in = next(row[1] for row in RANGE_BREAKS if row[0] == broken)
        swap = mock.patch.object(measure if hasattr(measure, broken) else prove, broken, stand_in)
    with swap:
        return measure.measure_range(made["repo"], *made["ranges"][name], **options)


def derive_digest(folder):
    """One digest over the name and bytes of every file of a directory, .git included."""
    total = hashlib.sha256()
    for path in sorted(path for path in folder.rglob("*") if path.is_file()):
        total.update(f"{path.relative_to(folder).as_posix()}\0".encode() + hashlib.sha256(path.read_bytes()).digest())
    return total.hexdigest()


def run_cli(subject, *args, tool="prove.py"):
    """Run a command of the kit over the fixture as a person does; return the finished process."""
    made = build_fixture()
    return subprocess.run([sys.executable, str(prove.KIT / tool), subject, "--repo", str(made["repo"]), *args],
                          capture_output=True, text=True, encoding="utf-8", timeout=600)


def check_plants(expect):
    """Grade every plant, and read the parts of the object that a verdict does not show."""
    seen = {}
    for name, (_, _, _, verdicts, words) in PLANTS.items():
        got = seen[name] = run_plant(name)
        expect(got["verdicts"] == verdicts and words in got["reason"], f"plant {name}", got["verdicts"], got["reason"])
    for name, (_, _, _, verdicts, _) in PLANTS.items():
        if verdicts == ["does-not-apply"]:
            expect(not seen[name]["commands"], f"{name}: nothing ran", seen[name]["commands"])
    gate, calm = seen["a gate that goes red"], seen["a gate that always exits 0"]
    expect(gate["gate"] == [ROOT + "check_rows.py"] and gate["commands"][0]["red"] is True, "the red gate is marked", gate["gate"])
    expect(calm["commands"][0]["red"] is False, "the calm gate shows no red", calm["commands"])
    fewer, smaller, faster = seen["fewer processes"], seen["smaller"], seen["faster"]
    expect(fewer["owed"] == ["suite held", "timing"], "fewer processes owe the held suite and timing", fewer["owed"])
    expect(smaller["owed"] == ["suite held"], "a smaller file owes no timing", smaller["owed"])
    deaf = seen["a command no altered tree moves"]
    expect([row["argv"] for row in deaf["commands"]] == [[ROOT + "deaf.py"]], "the leg's words are the command", deaf["commands"])
    expect([row["reason"] for row in deaf["passed_over"]] == ["exit code 1"] and "--loud" in deaf["passed_over"][0]["argv"],
           "a failing command is passed over and a held leg is none", deaf["passed_over"])
    expect([row["argv"] for row in faster["commands"]] == [[ROOT + "wait.py", "--check"]], "--check is the command", faster["commands"])
    slower = seen["slower"]["speed"]
    expect(slower["reading"] == "not-shown" and len(slower["pairs"]) == prove.PARAMS["pairs"], "a slower plant is timed", slower)


def check_breaks(expect):
    """Grade the plants of BREAKS under their stand-ins; each verdict has to move."""
    for name, function, _ in BREAKS:
        got = run_plant(name, broken=function)
        expect(got["verdicts"] != PLANTS[name][3], f"{name}: the verdict moves when {function} is broken", got["verdicts"])


def check_command_line(expect):
    """The exit codes, what stdout holds, and a repository and work directory left as they were."""
    made = build_fixture()
    work, commits, before = made["folder"] / "cli", made["commits"], derive_digest(made["repo"])
    work.mkdir()
    done = run_cli(commits["smaller"], "--work", str(work))
    expect(done.returncode == 0 and done.stdout.count("\n") == 1 and "proven-smaller" in done.stdout, "a proven line", done.stdout)
    expect(not list(work.iterdir()), "the work directory is empty again", list(work.iterdir()))
    done = run_cli(commits["a script with no command"], "--work", str(work))
    expect(done.returncode == 1 and done.stdout.count("\n") == 1 and "unproven" in done.stdout, "an unproven line", done.stdout)
    done = run_cli(commits["a merge"])
    expect(done.returncode == 2 and "REFUSING" in done.stdout and "merge" in done.stdout, "a merge is refused", done.stdout)
    done = run_cli(commits["smaller"], "--work", str(made["repo"] / "inside"))
    expect(done.returncode == 2 and "inside the repository" in done.stdout, "a work directory inside is refused", done.stdout)
    done = run_cli(commits["smaller"], "--json", "--work", str(work))
    keys = {"commit", "parent", "class", "claims", "verdicts", "proven", "reason", "files", "gate", "manifest", "commands",
            "passed_over", "reach", "size", "speed", "owed", "not_counted", "node", "python", "params"}
    try:
        held = set(json.loads(done.stdout))
    except ValueError:
        held = set()
    expect(done.returncode == 0 and held == keys, "stdout is one object with every key", sorted(held ^ keys), done.stdout[:200])
    expect(derive_digest(made["repo"]) == before, "the caller's repository is unchanged")
    with mock.patch.object(prove, "measure_reach", side_effect=RuntimeError("planted")):
        try:
            prove.measure_commit(made["repo"], commits["smaller"], work)
            expect(False, "a planted exception is raised")
        except RuntimeError:
            expect(not list(work.iterdir()), "the copies go after an exception", list(work.iterdir()))


def check_runs(expect):
    """Opens counted per path, a child that is no Python counted as such, and a timeout that leaves no child."""
    made = build_fixture()
    bench, marker = made["bench"], made["folder"] / "outlived"
    code = ("import subprocess\nfor _ in range(3):\n    open('data/rows.txt').close()\n"
            "subprocess.run(['git', '--version'], stdout=subprocess.DEVNULL)")
    run = prove.run_command(bench, "old", ["-c", code])
    expect(run["opens"].get("data/rows.txt") == 3, "three opens of one path", run["opens"])
    expect(run["spawn"] == 1 and run["not_counted"] == 1, "one start that is no Python", run["spawn"], run["not_counted"])
    child = f"import time; time.sleep(6); open({str(marker)!r}, 'w').close()"
    code = f"import subprocess, sys, time\nsubprocess.Popen([sys.executable, '-c', {child!r}])\ntime.sleep(60)"
    run = prove.run_command(bench, "old", ["-c", code], limit=2)
    expect(run["exit"] == "TIMEOUT", "a run past its bound is a timeout", run["exit"])
    time.sleep(7)
    expect(not marker.exists(), "no child outlives a timeout")
    lines = (prove.KIT / "prove.py").read_text(encoding="utf-8").split("\n")
    blocks = [n for n, line in enumerate(lines) if re.match(r"# (>>>|<<<) (run_bounded_py|run_tree_kill_py)\b", line)]
    calls = [n for n, line in enumerate(lines) if re.search(r"subprocess\.(run|Popen|call|check_)", line)]
    inside = [n for n in calls if any(a < n < b for a, b in zip(blocks[::2], blocks[1::2]))]
    expect(calls and calls == inside, "every subprocess call sits in the two bounded blocks", calls, blocks)


def check_ranges(expect):
    """The readings, the ranking and what is said of a reading that was not taken."""
    found = run_range("limits")
    files = {row["path"]: row for row in found["files"]}
    for path, over in OVER.items():
        expect(path in files and files[path]["over"] == over, f"{path} passes its limits and no other", files.get(path))
    expect(list(files) == list(OVER) and found["pick"] == list(OVER)[:4], "the aimed order and its pick", list(files), found["pick"])
    bare = {row["path"]: row for row in found["no_command"]}
    touches = {path: row["touches"] for path, row in {**files, **bare}.items()}
    expect(touches == {path: TOUCHES.get(path, 1) for path in touches}, "touches of the window alone", touches)
    expect(list(bare) == [ROOT + "bare.py", ROOT + "sour.py"] and bare[ROOT + "sour.py"]["reason"] == "exit code 1",
           "the files no command can prove, and no judging file, record or deleted file", bare)
    expect(files[ROOT + "spare.py"]["unused"] == ["idle_rows"], "the unused name", files[ROOT + "spare.py"]["unused"])
    again = files[ROOT + "again.py"]["commands"][0]
    expect({"path": "data/rows.txt", "opens": 2} in again["repeated"], "the repeated path", again["repeated"])
    # the full reason of moody.py quotes a process id, which would differ from run to run
    for name, why, spawn in (("mended.py", "exit code 1", 1), ("moody.py", "it does not repeat itself", 1),
                             ("fresh.py", "the file is not in the base", 0)):
        command = files[ROOT + name]["commands"][0]
        expect(command["not_read"] == {"base": why} and command["spawn"] == {"old": None, "new": spawn, "reading": None}
               and command["open"]["new"] > 1 and command["open"]["old"] is None, f"{name} shows the head's counts alone", command)
    expect(not found["budget_reached"] and found["empty"] is None, "a full run says nothing is missing", found["empty"])

    with mock.patch.object(prove, "build_bench", side_effect=RuntimeError("a bench was built")):
        idle, plain = run_range("limits", budget=0), run_range("limits", order="plain")
    FIXTURE["whole"] = {"{}": found, json.dumps({"budget": 0}): idle}  # check_range_breaks compares with these
    reasons = [command["not_read"] for row in idle["files"] for command in row["commands"]]
    expect(reasons and all(why["head"] == "the budget of 0 s was spent" for why in reasons) and idle["budget_reached"],
           "a budget of 0 leaves every command unread and says so", reasons)
    expect({row["path"]: row["over"] for row in idle["files"]}[ROOT + "long.py"] == ["net_lines"], "git is read with no budget")
    ranked = [row["path"] for row in plain["files"]]
    expect(ranked == sorted([*OVER, ROOT + "sour.py"], key=lambda path: (-TOUCHES.get(path, 1), path)), "the plain order", ranked)
    taken = [row[key] for row in plain["files"] for key in measure.SOURCE_READINGS] + [
        value for row in plain["files"] for command in row["commands"] for key in measure.RUN_COUNTS for value in command[key].values()]
    expect(taken and set(taken) == {None}, "the plain order takes no reading", taken)

    def read_stub(bench, side, argv):
        """One command refused, one slower than the budget, the others alike."""
        if argv[0] == ROOT + "starts.py":
            raise prove.Refused("planted")
        time.sleep(3 if argv[0] == ROOT + "forks.py" else 0)
        return [{"spawn": 1, "open": 1, "opens": {}, "not_counted": 0} for _ in range(3)], None
    with mock.patch.object(prove, "measure_command", read_stub):
        found = run_range("limits", budget=3)
    left = {row["path"][len(ROOT):]: row["commands"][0]["not_read"] for row in found["files"]}
    spent = "the budget of 3 s was spent"
    expect(left["starts.py"] == {"head": "prove.py refused the run"} and left["again.py"] is None and left["busy.py"] is None,
           "one refused run leaves the others standing", left)
    expect(left["forks.py"] == {"base": spent} and left["long.py"] == {"head": spent, "base": spent} and found["budget_reached"],
           "a spent budget cuts the rest and says so", left)


def check_range_breaks(expect):
    """Measure the range under each stand-in; the outcome its row reads has to move."""
    whole = build_fixture().get("whole", {})
    for function, _, options, read_outcome in RANGE_BREAKS:
        held = whole.get(json.dumps(options)) or run_range("limits", **options)
        got = read_outcome(run_range("limits", broken=function, **options))
        expect(got != read_outcome(held), f"the range `limits`: the outcome moves when {function} is broken", got)


def check_range_command(expect):
    """What measure.py prints, the same bytes twice, its refusals, and a repository and directory left as they were."""
    made = build_fixture()
    work, before = made["folder"] / "ranges", derive_digest(made["repo"])
    work.mkdir()
    base, head = made["ranges"]["limits"]
    keys = {"base", "head", "order", "limits", "files", "pick", "no_command", "budget_reached", "empty"}
    for args in (("--json",), ()):
        first, second = (run_cli(f"{base}..{head}", "--work", str(work), *args, tool="measure.py") for _ in range(2))
        expect(first.returncode == 0 and first.stdout and first.stdout == second.stdout, "the same bytes twice", first.stderr[-300:])
        if args:
            expect(set(json.loads(first.stdout)) == keys, "one object with every key", first.stdout[:200])
        else:
            expect(first.stdout.startswith("measure: ") and "not read · " + ROOT + "mended.py --check · base · exit code 1\n"
                   in first.stdout, "a reading not taken has its line", first.stdout)
    for name, lines, words in (("a page alone", 1, "the range changed no code file"),
                               ("a file with no command alone", 3, "no changed code file has a command")):
        done = run_cli("..".join(made["ranges"][name]), tool="measure.py")
        expect(done.returncode == 0 and words in done.stdout and done.stdout.count("\n") == lines, f"{name}: the reason", done.stdout)
    expect(f"no command · {ROOT}bare.py" in done.stdout, "the file with no command is listed", done.stdout)
    for text in (head, f"{base}...{head}", f"{head}..{base}", f"{base}..nothing"):
        done = run_cli(text, tool="measure.py")
        expect(done.returncode == 2 and "REFUSING" in done.stdout, "a range that is none is refused", text, done.stdout)
    with mock.patch.object(prove, "measure_command", side_effect=RuntimeError("planted")):
        try:
            run_range("limits", work=work)
            expect(False, "a planted exception is raised")
        except RuntimeError:
            pass
    expect(not list(work.iterdir()), "the work directory is empty again", list(work.iterdir()))
    expect(derive_digest(made["repo"]) == before, "the repository of the range is unchanged")


def main():
    """Run every part, print one line per failure and the totals; return 0 when nothing failed."""
    counted = {"passed": 0, "failed": 0}

    def add_result(holds, name, *shown):
        """Count one assertion, and print it where it does not hold."""
        counted["passed" if holds else "failed"] += 1
        if not holds:
            print(f"improve: FAILED · {name} · {' · '.join(map(str, shown))}", flush=True)
    for part in (check_plants, check_breaks, check_command_line, check_runs, check_ranges, check_range_breaks, check_range_command):
        part(add_result)
    print(f"improve: {counted['passed']} passed, {counted['failed']} failed · {len(PLANTS)} plants · {len(RANGES)} ranges · "
          f"{len(BREAKS) + len(RANGE_BREAKS)} broken rules")
    return 1 if counted["failed"] else 0


if __name__ == "__main__":
    check_suite_grant(os.path.basename(sys.argv[0]), "the improve selftest leg")
    os.environ.pop("CLAUDECODE", None)
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main())
