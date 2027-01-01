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

A second small repository holds one build, and each case of EDITS is an improver played by a list of commits. improve.py
opens, settles and applies the step over it, with a stand-in for the grading that knows each planted commit by its
subject; the case `real` is graded by prove.py. Each row of STEP_BREAKS moves one outcome of a case.

The direct check of one plant, one range or one step, which starts no suite:

    python -c "import selftest; print(selftest.run_plant('smaller'))"
    python -c "import selftest; print(selftest.run_plant('smaller', broken='measure_size'))"
    python -c "import selftest; print(selftest.run_range('limits', budget=0))"
    python -c "import selftest; print(selftest.run_range('limits', broken='scan_unused', budget=0))"
    python -c "import selftest; print(selftest.run_step('two')['record'])"
    python -c "import selftest; print(selftest.run_step('two', broken='build_batch')['batches'])"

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
import tomllib
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import improve  # noqa: E402  the files under test, beside this one
import measure  # noqa: E402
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
READ_ROWS = '''\
import pathlib
import sys

path = pathlib.Path("data/rows.txt")
text = path.read_text(encoding="utf-8") if path.exists() else ""
rows = text.split()
'''
# the rule of a gate in a function with no limit of its own, so the check on constants lets an edit of it through
MANY = '''

def check_many(rows, most):
    count = len(rows)
    return count > most


'''
# a gate that refuses by an exit of its own, one that refuses with exit 1, and one of two rules
HALTS_PY = READ_ROWS + MANY + r'''if not text.endswith("\n"):
    print("the rows have no end")
    sys.exit(2)
print("rows", rows)
sys.exit(check_many(rows, 900))
'''
READS_PY = READ_ROWS + MANY + '''\
if len(set(rows)) != 40:
    print("the rows do not read")
    sys.exit(1)
print("rows", rows)
sys.exit(check_many(rows, 900))
'''
PAIRS_PY = READ_ROWS + MANY + '''\
def check_same(rows, wanted):
    unique = set(rows)
    return len(unique) == wanted


most = 900
SPARED = ("row900",)
if not check_same(rows, 40):
    print("different rows", len(set(rows)))
    sys.exit(1)
print("rows", rows)
sys.exit(check_many([row for row in rows if row not in SPARED], most))
'''
TALLY_PY = READ_ROWS + '''\
import tomllib

if sys.argv[1:] != ["--check"]:
    sys.exit(1)
here = pathlib.Path(__file__).parent
count = len(rows)
print("rows", rows, count > int((here / "rows-highwater.txt").read_text(encoding="utf-8")))
print("many", count > tomllib.loads((here / "rules.toml").read_text(encoding="utf-8"))["most"])
'''
RULE_PY = '''\
import pathlib
import sys


def check_twice(rows):
    unique = set(rows)
    return len(unique) != len(rows)


if sys.argv[1:] == ["--check"]:
    path = pathlib.Path("data/rows.txt")
    rows = path.read_text(encoding="utf-8").split() if path.exists() else []
    check_twice(rows)
    print("rows", rows)
'''
USES_PY = READ_ROWS.replace("import sys\n", "import sys\n\nimport rows_rule\n") + '''\
print("rows", len(rows), len(set(rows)))
sys.exit(rows_rule.check_twice(rows))
'''
CALLS_PY = READ_ROWS + '''\


def show_rows():
    print("rows", rows)


def show_names():
    print("names", rows)


if sys.argv[1:] == ["--check"]:
    for kind in ("rows",):
        getattr(sys.modules[__name__], "show_" + kind)()
'''
SHAPES_PY = READ_ROWS + '''\


def draw_rows():
    print("rows", rows)


def draw_names():
    print("names", rows)


if sys.argv[1:] == ["--check"]:
    draw_rows()
'''
DRAWS_PY = '''\
import sys

import shapes

getattr(shapes, "draw_" + sys.argv[1])()
'''
VERBS_PY = READ_ROWS + '''\
VERBS = {}


def add_verb(function):
    VERBS[function.__name__] = function
    return function


@add_verb
def run_names():
    print("names", rows)


class Visitor:
    pass

    def visit_names(self):
        print("names", rows)


if sys.argv[1:] == ["--check"]:
    print("rows", rows)
'''
# a definition that nothing names, one that a base class calls and one that is used
SPARES_PY = READ_ROWS + '''\


def spare_rows():
    return rows


class Kind:
    def __init_subclass__(cls):
        cls.tell(rows)


class Idle(Kind):
    def tell(items):
        return items


def holds_twins(items):
    return len(set(items)) != len(items)


print("rows", rows)
sys.exit(holds_twins(rows))
'''
# two rules that a composed name reaches, the first by no tree
KINDS_PY = READ_ROWS + '''\


def rule_blank(items):
    return "" in items


def rule_twins(items):
    return len(set(items)) != len(items)


print("rows", rows)
sys.exit(any(globals()["rule_" + name](rows) for name in ("twins",)))
'''
BASE_PY = '''\
import os
import pathlib
import sys


def check_base(rows):
    unique = set(rows)
    return len(unique) != len(rows)


if sys.argv[1:] == ["--check"]:
    path = pathlib.Path("data/rows.txt")
    rows = path.read_text(encoding="utf-8").split() if path.exists() else []
    print("rows", rows)
    sys.exit(check_base(rows))
'''
LOADS_PY = '''\
import pathlib

import rows_base

rows = pathlib.Path("data/rows.txt").read_text(encoding="utf-8").split()
print("ready", hasattr(rows_base, "os"))
'''
LONE_PY = '''\
import pathlib

import rows_lone

rows = pathlib.Path("data/rows.txt").read_text(encoding="utf-8").split()
print("ready")
'''
DEEP_PY = '''\
def check_deep(rows):
    if len(set(rows)) != 40:
        found = len(rows)
        return f"rows {found}"
    return ""
'''
SOUR_PY = '''\
def check_sour(rows):
    unique = set(rows)
    return len(unique) != len(rows)
'''
USES_DEEP_PY = READ_ROWS.replace("import sys\n", "import sys\n\nimport rows_deep\n") + '''\
print("rows", rows)
said = rows_deep.check_deep(rows)
print(said)
sys.exit(bool(said))
'''
USES_SOUR_PY = READ_ROWS.replace("import sys\n", "import sys\n\nimport rows_sour\n") + '''\
print("rows", rows, rows_sour.check_sour(rows))
sys.exit(1)
'''
# it leaves a stamp, two numbered files, a longer config and new stat data, repairs a fault and prints a clock and a limit
STAMP_PY = r'''import os
import pathlib
import subprocess
import sys
import time

if sys.argv[1:] != ["--check"]:
    sys.exit(1)
start = time.perf_counter()
path, git = pathlib.Path("data/rows.txt"), pathlib.Path(".git")
good = "".join(f"row{n}\n" for n in range(40))
text = path.read_text(encoding="utf-8") if path.exists() else ""
rows = text.split()
(git / "seen").write_text("yes\n", encoding="utf-8")
for name in ("stamp-1", "stamp-2"):
    (git / name).write_text(f"{len(rows)}\n", encoding="utf-8")
with open(git / "config", "a", encoding="utf-8") as handle:
    handle.write(f"# {len(rows)} rows\n")
if text != good:
    pathlib.Path("report.txt").write_text(f"{len(rows)} rows\n", encoding="utf-8")
    path.write_text(good, encoding="utf-8", newline="\n")
os.utime(".gitattributes")
subprocess.run(["git", "status", "--porcelain"], stdout=subprocess.DEVNULL)
count = len(rows)
print("rows", count, rows)
print(f"took {time.perf_counter() - start:.6f} s, a run may take 300 s")
'''
# a file that a leg names is a gate file, so the scripts of the ordinary plants have a --check and no leg
LEGS = [
    {"name": "deaf", "subject": "repo", "chunk": "product", "argv": ["python3", "{prefix}/deaf.py"], "guard": None},
    {"name": "deaf, with a flag it refuses", "subject": "repo", "chunk": "product", "argv": ["python3", "{prefix}/deaf.py", "--loud"]},
    {"name": "rows", "subject": "repo", "chunk": "product", "argv": ["python3", "{prefix}/check_rows.py"]},
    {"name": "calm", "subject": "repo", "chunk": "product", "argv": ["python3", "{prefix}/check_calm.py"]},
    {"name": "held", "subject": "kit", "chunk": "selftests", "argv": ["python3", "{prefix}/list.test.py"],
     "guard": ["{prefix}/list.py"]},
    *({"name": name, "subject": "repo", "chunk": "product", "argv": ["python3", "{prefix}/check_" + name + ".py"]}
      for name in ("halts", "reads", "pairs", "uses")),
    {"name": "rules", "subject": "repo", "chunk": "product", "argv": ["bash", "{prefix}/check-rules.sh"]},
    {"name": "held by its chunk", "subject": "repo", "chunk": "selftests", "argv": ["python3", "{prefix}/deaf.py", "--held"]},
    *({"name": " ".join(words), "subject": "repo", "chunk": "product", "argv": ["python3", "{prefix}/" + words[0], *words[1:]]}
      for words in (["check_spares.py"], ["check_kinds.py"], ["loads_base.py"], ["loads_base.py", "two"], ["loads_base.py", "three"],
                    ["loads_lone.py"], ["loads_deep.py"], ["names_deep.py"], ["uses_deep.py"], ["uses_deep.py", "two"],
                    ["uses_deep.py", "three"], ["uses_sour.py"])),
]
FILES = {
    ROOT + "list.py": LIST_PY, ROOT + "wait.py": WAIT_PY, ROOT + "deaf.py": DEAF_PY, ROOT + "lone.py": "print('alone')\n",
    ROOT + "stamp.py": STAMP_PY,
    ROOT + "check_rows.py": GATE_PY, ROOT + "check_calm.py": CALM_PY,
    ROOT + "check_halts.py": HALTS_PY, ROOT + "check_reads.py": READS_PY, ROOT + "check_pairs.py": PAIRS_PY,
    ROOT + "tally.py": TALLY_PY, ROOT + "rows-highwater.txt": "50\n", ROOT + "rules.toml": "most = 900\n",
    ROOT + "rows_rule.py": RULE_PY, ROOT + "check_uses.py": USES_PY,
    ROOT + "rules.py": GATE_PY + "# it takes --check\n", ROOT + "check-rules.sh": 'python3 "$(dirname "$0")/rules.py" --check\n',
    ROOT + "check_spares.py": SPARES_PY, ROOT + "check_kinds.py": KINDS_PY,
    ROOT + "rows_base.py": BASE_PY, ROOT + "loads_base.py": LOADS_PY, ROOT + "rows_lone.py": SOUR_PY, ROOT + "loads_lone.py": LONE_PY,
    ROOT + "rows_deep.py": DEEP_PY, ROOT + "loads_deep.py": DEAF_PY.replace("import sys\n", "import sys\n\nimport rows_deep\n"),
    ROOT + "names_deep.py": '# rows_deep.py is judged elsewhere\nprint("ready")\n', ROOT + "uses_deep.py": USES_DEEP_PY,
    ROOT + "rows_sour.py": SOUR_PY, ROOT + "uses_sour.py": USES_SOUR_PY,
    ROOT + "calls.py": CALLS_PY, ROOT + "shapes.py": SHAPES_PY, ROOT + "draws.py": DRAWS_PY, ROOT + "verbs.py": VERBS_PY,
    ROOT + "gate-legs.json": json.dumps(LEGS, indent=1) + "\n", ROOT + "list.test.py": "pass\n",
    ROOT + "fixtures/rows.json": "[]\n", ROOT + "size-limits.txt": "list.py 900\n",
    f"{ROOT}{prove.KIT.name}/prove.py": "pass\n", "memory/project/waivers.txt": "none\n",
    "data/rows.txt": "".join(f"row{n}\n" for n in range(40)), ".gitattributes": "* text eol=lf\n",
}
FEWER = ('("one", "two")', '("one",)')
SHORTER = ("    rows = text.split()\n    return rows\n", "    return text.split()\n")
GATE_EDIT = [("unique = set(rows)\ncount = len(unique)\n", "count = len(set(rows))\n")]
SHORTER_STAMP = ('count = len(rows)\nprint("rows", count, rows)\n', 'print("rows", len(rows), rows)\n')
# the line of `count` goes; loosened, the rule never fires beside it
MOST = "    count = len(rows)\n    return count > most\n"
SHORTER_RULE, LOOSE_RULE = [(MOST, "    return len(rows) > most\n")], [(MOST, "    return len(rows) > most and not rows\n")]
SPARE = ("def spare_rows():\n    return rows\n\n\n", "")
SHORTER_TALLY = [("count = len(rows)\n", ""), ('rows, count > int', 'rows, len(rows) > int'), ('"many", count', '"many", len(rows)')]
TWICE = "    unique = set(rows)\n    return len(unique) != len(rows)\n"
RULE_EDIT = [(TWICE, "    return len(set(rows)) != len(rows)\n")]
ONE_LINE = ("    unique = set(rows)\n    return len(unique) != len(rows)\n", "    return len(set(rows)) != len(rows)\n")
# name: (file, edits, Claims trailer, wanted verdicts, words the reason has to hold[, {another file: its edits}])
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
        "speed", ["behaviour-changed"], "the unaltered tree · left behind: rows.cache"),
    "a file left inside .git": (
        "list.py", [("    rows = text.split()\n", '    rows = text.split()\n    pathlib.Path(".git/rows.cache").write_text(text)\n')],
        "speed", ["behaviour-changed"], "left behind: .git/rows.cache"),
    "a status and a clock": ("stamp.py", [SHORTER_STAMP], "size", ["proven-smaller"], "each part"),
    "a write dropped": ("stamp.py", [(r'(git / "seen").write_text("yes\n", encoding="utf-8")' "\n", "")], "size",
                        ["behaviour-changed"], "left behind by the old side alone: .git/seen"),
    "a write with other contents": ("stamp.py", [('"yes', '"no'), SHORTER_STAMP], "size", ["behaviour-changed"], ".git/seen line 1"),
    "one of two numbered files dropped": ("stamp.py", [('("stamp-1", "stamp-2")', '("stamp-1",)'), SHORTER_STAMP], "size",
                                          ["behaviour-changed"], "left behind by the old side alone: .git/stamp-#"),
    "a file of .git rewritten otherwise": ("stamp.py", [('f"# {len(rows)} rows', '"# rows'), SHORTER_STAMP], "size",
                                           ["behaviour-changed"], ".git/config line"),
    "a report on a fault dropped": (
        "stamp.py", [(r'    pathlib.Path("report.txt").write_text(f"{len(rows)} rows\n", encoding="utf-8")' "\n", "")], "size",
        ["behaviour-changed"], "left behind by the old side alone: report.txt"),
    "an altered file no longer repaired": (
        "stamp.py", [(r'    path.write_text(good, encoding="utf-8", newline="\n")' "\n", "")], "size", ["behaviour-changed"],
        "left behind by the old side alone: data/rows.txt"),
    "a printed limit changed": ("stamp.py", [("300 s", "900 s"), SHORTER_STAMP], "size", ["behaviour-changed"], "stdout line 2"),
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
    "a gate whose only red is a refusal": ("check_halts.py", LOOSE_RULE, "size", ["unproven"], ("no planted red for", "it refuses")),
    "a refusal that exits 1": ("check_reads.py", LOOSE_RULE, "size", ["unproven"], "a changed line did not run"),
    "a red of another rule": ("check_pairs.py", LOOSE_RULE, "size", ["unproven"], "a changed line did not run"),
    "a high-water file edited beside a gain": ("tally.py", SHORTER_TALLY, "size", ["does-not-apply"], "rows-highwater.txt",
                                               {"rows-highwater.txt": [("50", "90")]}),
    "a rule table edited beside a gain": ("tally.py", SHORTER_TALLY, "size", ["does-not-apply"], "rules.toml",
                                          {"rules.toml": [("900", "990")]}),
    "a limit of a gate loosened": ("check_pairs.py", [*SHORTER_RULE, ("most = 900", "most = 901")], "size", ["does-not-apply"],
                                   "check_pairs.py old line"),
    "an exception added to a gate": ("check_pairs.py", [*SHORTER_RULE, ('("row900",)', '("row900", "row901")')], "size",
                                     ["does-not-apply"], "check_pairs.py old line"),
    "a rule loosened in an imported module": ("rows_rule.py", [(TWICE, "    return len(set(rows)) != len(rows) and not rows\n")],
                                              "size", ["behaviour-changed"], "check_uses.py"),
    "a handler its own file composes": ("calls.py", [('def show_names():\n    print("names", rows)\n\n\n', "")], "size",
                                        ["unproven"], "calls.py old line"),
    "a handler another file composes": ("shapes.py", [('def draw_names():\n    print("names", rows)\n\n\n', "")], "size",
                                        ["unproven"], "shapes.py old line"),
    "a function a decorator registers": ("verbs.py", [('@add_verb\ndef run_names():\n    print("names", rows)\n\n\n', "")], "size",
                                         ["unproven"], "verbs.py old line"),
    "a method nobody names": ("verbs.py", [('    pass\n\n    def visit_names(self):\n        print("names", rows)\n', "    pass\n")],
                              "size", ["unproven"], "verbs.py old line"),
    "an imported gate module made compact": ("rows_rule.py", RULE_EDIT, "size", ["proven-smaller"], "each part"),
    "a script of a shell leg made compact": ("rules.py", GATE_EDIT, "size", ["proven-smaller"], "each part"),
    "a dead definition of a gate": ("check_spares.py", [SPARE], "size", ["unproven"], "spare_rows goes, and the rest"),
    "a definition nothing names that runs": (
        "check_spares.py", [("class Idle(Kind):\n    def tell(items):\n        return items\n\n\n", "")], "size", ["unproven"],
        "Idle goes, and the rest"),
    "a rule that goes with its composed lookup": (
        "check_kinds.py", [('def rule_blank(items):\n    return "" in items\n\n\n', ""),
                           ('any(globals()["rule_" + name](rows) for name in ("twins",))', "rule_twins(rows)")], "size",
        ["unproven"], "rule_blank goes, and the rest"),
    "a filter beside a dead definition": (
        "check_spares.py", [SPARE, ("    return len(set(items))", "    items = [item for item in items if item]\n    return len(set(items))")],
        "size", ["unproven"], "spare_rows goes, and the rest"),
    "a handler that goes with its composed lookup": (
        "calls.py", [('def show_names():\n    print("names", rows)\n\n\n', ""), (
            '    for kind in ("rows",):\n        getattr(sys.modules[__name__], "show_" + kind)()\n', "    show_rows()\n")], "size",
        ["unproven"], "calls.py old line"),
    "a module that one leg only imports": ("rows_lone.py", [ONE_LINE], "size", ["unproven"], "loads_lone.py · 0 of 12 altered trees"),
    "a red of another rule beside an earlier edit": (
        "check_pairs.py", [*LOOSE_RULE, ("unique = set(rows)", "unique = set(row for row in rows)")], "size", ["unproven"],
        "a changed line did not run"),
    "the first rule of a gate made compact": (
        "check_pairs.py", [("    unique = set(rows)\n    return len(unique)", "    return len(set(rows))")],
        "size", ["proven-smaller"], "each part"),
    "a leg that only imports": ("rows_base.py", [ONE_LINE], "size", ["proven-smaller"], "each part"),
    "a leg that only imports and differs": ("rows_base.py", [ONE_LINE, ("import os\n", "")], "size", ["behaviour-changed"],
                                            "loads_base.py"),
    "a finding branch of an imported module": (
        "rows_deep.py", [('        found = len(rows)\n        return f"rows {found}"\n', '        return f"rows {len(rows)}"\n')], "size",
        ["proven-smaller"], "each part"),
    "a leg that fails": ("rows_sour.py", [ONE_LINE], "size", ["unproven"], "uses_sour.py: exit code 1"),
    "a clock in a timed run": ("stamp.py", [SHORTER_STAMP], "speed", ["proven-smaller"], "each part"),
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
    ("another memory root", -3, {".memory-tree.conf": 'MEMORY_ROOT="docs/memory"\n', "docs/memory/note.py": "idle_rows = 1\n",
                                 ROOT + "bare.py": "print('six')\n"}),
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


def scan_one_way(old, new, *_):
    """The comparison as it was: every duration blanked, and what is left behind by name, in the new side's direction alone."""
    for part in ("exit", "stdout", "stderr"):
        was, now = (re.sub(prove.DURATION, "<TIME>", str(side[part])) for side in (old, new))
        if was != now:
            return f"{part}: old {was!r}, new {now!r}"
    held = {name for name, _ in old["left"]}
    return next((f"left behind: {name}" for name, _ in new["left"] if name not in held), None)


def check_red_by_exit(tree, *_):
    """The planted red as it was: any exit but 0."""
    return None if tree["run"]["exit"] else "the old gate passes"


def check_judging_name(path, *_):
    """The judging files as they were: by the pattern alone."""
    return bool(re.search(prove.PARAMS["judges"], path))


def read_marked(repo, revision, legs):
    """The gate files as they were: by the name of the file and the words of a leg."""
    paths = prove.read_git_paths(repo, "ls-tree", "-r", "-z", "--name-only", revision)
    return {path: (path,) for path in paths if prove.check_gate_file(path, legs)}, {}


def check_name_alone(bench, _path, names, _old, standing):
    """The excuse of a removed definition as it was: its name, or that of one around it, stands nowhere."""
    return any(prove.run_git(bench["new"], "grep", "-qwF", "-e", names[n - 1], check=False)[0] == 1
               for n in range(1, len(names) + 1) if names[:n] not in standing)


# (plant, the function of prove.py whose rule is broken, the stand-in that breaks it)
BREAKS = (
    ("a test edited", "check_judging_file", lambda *_: False),
    ("changed output", "scan_difference", lambda *_: None),
    ("a change seen only on an altered tree", "scan_difference", lambda *_: None),
    *((name, "scan_difference", scan_one_way) for name in (
        "a write dropped", "a write with other contents", "one of two numbered files dropped",
        "a file of .git rewritten otherwise", "a report on a fault dropped", "an altered file no longer repaired",
        "a printed limit changed")),
    ("a replaced line and a branch no command runs", "measure_reach", read_nothing_missed),
    ("a gate that always exits 0", "derive_red_fault", lambda *_: None),
    *((name, "derive_red_fault", check_red_by_exit) for name in (
        "a gate whose only red is a refusal", "a refusal that exits 1", "a red of another rule")),
    *((name, "check_judging_file", check_judging_name) for name in (
        "a high-water file edited beside a gain", "a rule table edited beside a gain")),
    *((name, "scan_constant", lambda *_: None) for name in ("a limit of a gate loosened", "an exception added to a gate")),
    ("a rule loosened in an imported module", "read_gates", read_marked),
    *((name, "check_unnamed", check_name_alone) for name in (
        "a handler its own file composes", "a handler another file composes", "a function a decorator registers",
        "a method nobody names")),
    ("a definition nothing names that runs", "scan_unnamed", lambda *_: None),
    ("more processes", "measure_work", measure_swapped),
    ("faster", "measure_pairs", read_not_shown),
    ("fewer processes", "measure_work", measure_swapped),
    ("smaller", "measure_size", lambda texts: {"code_lines": 0, "other_lines": 0}),
    ("fewer processes and smaller", "derive_verdict", derive_first),
)


def derive_by_touches(files, _order):
    """The ranking with the limits ignored."""
    return sorted(files, key=lambda row: (-row["touches"], row["path"]))


def measure_same(old_runs, new_runs, counts=prove.COUNTS):
    """Counts that never differ."""
    return {count: {"old": [run[count] for run in old_runs], "new": [run[count] for run in new_runs], "reading": "same"}
            for count in counts}


# (the function whose rule is broken, its stand-in, the options of the run, what the outcome is read by)
RANGE_BREAKS = (
    ("check_judging_file", lambda *_: False, {"budget": 0}, lambda found: len(found["no_command"])),
    ("derive_order", derive_by_touches, {"budget": 0}, lambda found: found["pick"]),
    ("measure_work", measure_same, {}, lambda found: {row["path"]: row["over"] for row in found["files"]}[ROOT + "forks.py"]),
    ("scan_unused", lambda repo, head, texts, *_: dict.fromkeys(texts, []), {"budget": 0},
     lambda found: {row["path"]: row["over"] for row in found["files"]}[ROOT + "spare.py"]),
)

# --- the planted builds -------------------------------------------------------------------------------------------
def render_readme(slug, *keys):
    """A build README with the front matter keys given after the three it has to hold."""
    return "\n".join(["---", f"slug: {slug}", "opened: 2026-01-02", f"ids: TOOL-{slug}-1", *keys, "---", "", f"# {slug}", ""])


KEY = "improve: 2026-01-02"
QUOTE = "# a prompt\n\n## The prompt\n\n> Please do it. Opt in to the\n> improvement step for this build.\n\n## Placement\n"
# slug: (what stands in the README, the prompt record, the anchor, the start of the answer)
ASKED = {
    "tNone": ((), "", "default-branch", "improve: not owed"),
    "tOwner": ((KEY,), "", "default-branch", "improve: owed · no record"),
    "tQuoted": (("authorized-by: prompt", KEY), QUOTE, "local", "improve: owed · no record"),
    "tUnquoted": (("authorized-by: prompt", KEY), QUOTE.replace("Opt in to", "Mind"), "local", "improve: not owed · no prompt record"),
    "tBelow": (("authorized-by: prompt", KEY), "# a prompt\n\n## The prompt\n\n> Do it.\n\n## Notes\n\n> improve: 2026-01-02\n",
               "local", "improve: not owed · no prompt record"),
    "tRecipe": (("authorized-by: recipe", KEY), QUOTE, "default-branch", "improve: not owed · the README's improve: key stands in a recipe"),
    "tLocal": ((KEY,), "", "local", "improve: not owed · the README's improve: key stands at a base of the anchor local"),
    "tUndated": (("improve: yes",), "", "default-branch", "improve: not owed · the README's improve: key holds no date"),
    "tNoDay": (("improve: 2026-13-45",), "", "default-branch", "improve: not owed · the README's improve: key holds no date"),
}
BUILD = "memory/builds/tOne"
STEP_FILES = {
    **FILES, ROOT + "check_more.py": GATE_PY, "page.md": "a page\n",
    ROOT + "gate-legs.json": json.dumps([*LEGS, {"name": "more", "subject": "repo", "argv": ["python3", "{prefix}/check_more.py"]}]),
    ".memory-tree.conf": 'MEMORY_ROOT="memory"\nFAMILIES="tooling:TOOL"\nDISCIPLINES="tooling"\n',
    f"{BUILD}/README.md": render_readme("tOne", KEY), f"{BUILD}/RUN.md": "a brief names TOOL-tOne-4 and TOOL-tOne-10 of old\n",
    f"{BUILD}/spec/2026-01-02-spec-TOOL-tOne-2.md": "# TOOL-tOne-2 — a unit\n\n**Status:** CLOSED · rev-1 · 2026-01-02 · node q · "
                                                   "Tier-2 · base 00000000 · streams tooling · order 7\n",
    **{f"memory/builds/{slug}/README.md": render_readme(slug, *keys) for slug, (keys, *_) in ASKED.items()},
    **{f"memory/builds/{slug}/prompts/2026-01-02-prompt-TOOL-{slug}-1-brief.md": prompt
       for slug, (_, prompt, *_) in ASKED.items() if prompt},
}
FEWER_LIST, SHORTER_LIST = (ROOT + "list.py", [FEWER]), (ROOT + "list.py", [SHORTER])
GATE_ONE, GATE_TWO = (ROOT + "check_rows.py", GATE_EDIT), (ROOT + "check_more.py", GATE_EDIT)
LONE = (ROOT + "lone.py", [("alone", "still alone")])
# case: {the subject of a commit: (its file, its edits)}; the stand-in drops a commit whose subject opens with `bad`
EDITS = {
    "two": {"fewer": FEWER_LIST, "gate one": GATE_ONE, "shorter": SHORTER_LIST, "gate two": GATE_TWO, "bad lone": LONE},
    "none": {}, "unproven": {"bad lone": LONE}, "gates": {"gate one": GATE_ONE},
    "conflict": {"fewer": FEWER_LIST, "the other": (ROOT + "list.py", [('("one",)', '("two",)')])},
    "clash": {"fewer": FEWER_LIST, "bad undo": (ROOT + "list.py", [FEWER[::-1]]),
              "the other": (ROOT + "list.py", [('("one", "two")', '("two",)')])},
    "ninth": {f"edit {n}": (ROOT + "list.py", [(f"# {n}\n", f"# {n}{n}\n")]) for n in range(1, 10)},
    "failed-batch": {"fewer": FEWER_LIST, "shorter": SHORTER_LIST, "gate one": GATE_ONE},
    "helper": {"gate module": (ROOT + "rows_rule.py", RULE_EDIT)}, "forged": {"bad lone": LONE},
}
EDITS.update(spent=EDITS["two"], real=EDITS["two"], bare={}, merged={}, open={})
MARKS = "".join(f"# {n}\n#\n#\n#\n" for n in range(1, 10))  # nine places far enough apart to stand alone


def measure_by_name(repo, commit, _work=None, bench=None, **_):
    """The stand-in for the grading: proven unless the subject opens with `bad`, with the shipped rule of the bench."""
    sha, parent, files, kind, claims = prove.read_commit(repo, commit)
    if bench and bench["sha"]["old"] != parent:
        raise prove.Refused(f"the bench is not at the parent {parent[:10]}")
    subject = prove.read_git(repo, "log", "-1", "--format=%s", sha)
    FIXTURE["graded"].append(subject)
    proven = not subject.startswith("bad") and subject not in FIXTURE["failing"]
    return {"commit": sha, "parent": parent, "files": files, "class": kind, "claims": claims, "proven": proven,
            "verdicts": ["proven-smaller" if proven else "unproven"], "reason": "each part holds" if proven else "a planted reason",
            "gate": [path for path in files if "check_" in path], "commands": [{"work": {"spawn": {"old": [3, 3], "new": [2, 2]}}}],
            "size": {"code_lines": 2}, "owed": ["suite held"]}


def build_one_batch(clone, start, parent, kind, rows, build=improve.build_batch):
    """All proven commits in the ordinary batch and none in the other."""
    plain = [{**row, "found": {**row["found"], "gate": []}} for row in rows if row["proven"]]
    return build(clone, start, parent, kind, plain)


# (the function of improve.py whose rule is broken, its stand-in, the case, what the outcome is read by)
STEP_BREAKS = (
    ("check_opt_in", lambda *_: "", "owed", lambda got: got["answers"]),
    ("build_planted_commit", lambda clone, start, commit: commit, "two", lambda got: got["record"].count("| kept |")),
    ("build_batch", build_one_batch, "two", lambda got: len(got["batches"])),
    ("derive_range", lambda repo, base: (base, prove.read_git(repo, "rev-parse", "HEAD")), "merged",
     lambda got: ROOT + "wait.py" in got["record"]),
    ("derive_state_file", lambda top, slug: pathlib.Path(top).parent / "w" / "state.json", "forged",
     lambda got: got["record"].count("| kept |")),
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


def build_folder():
    """Make the suite's own directory once, with a home that holds no setting of this user; return it."""
    if "folder" not in FIXTURE:
        folder = FIXTURE["folder"] = pathlib.Path(init_owned_tempdir()).resolve()
        (folder / "home").mkdir()
        os.environ.update(HOME=str(folder / "home"), XDG_CONFIG_HOME=str(folder / "home"))
    return FIXTURE["folder"]


def build_fixture():
    """Make the repository, its plants, its ranges and the bench of the plants once; return them as a mapping."""
    if "bench" in FIXTURE:
        return FIXTURE
    folder = build_folder()
    repo = folder / "repo"
    for path, text in FILES.items():
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_text(text, encoding="utf-8", newline="\n")
    run_fixture_git(repo, "init", "-q", "-b", "main")
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-qm", "base")
    base, commits = run_fixture_git(repo, "rev-parse", "HEAD"), {}
    prove.set_defaults(repo, [("refs/remotes/origin/HEAD", "refs/remotes/origin/main")], base)
    for name, (first, first_edits, claims, _, _, *more) in PLANTS.items():
        run_fixture_git(repo, "checkout", "-q", "--detach", base)
        for path, edits in ((first, first_edits), *(more[0].items() if more else ())):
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
    FIXTURE.update(repo=repo, base=base, commits=commits, ranges=ranges)
    FIXTURE["bench"] = build_plant_bench("w")
    return FIXTURE


def build_plant_bench(name):
    """Return a new bench at the parent of the plants, in a folder of its own."""
    place = FIXTURE["folder"] / name
    place.mkdir()
    bench = prove.build_bench(FIXTURE["repo"], place, FIXTURE["base"], FIXTURE["base"])

    def read_fixed_clock(side):
        """The sleep one side's wait.py holds. It stands for that side's time, so a busy machine fails no plant."""
        return float(re.search(r"sleep\(([\d.]+)\)", prove.read_side_text(bench[side], ROOT + "wait.py"))[1])
    bench["clock"] = read_fixed_clock
    return bench


def run_plant(name, broken=None, bench=None):
    """Grade one plant and return the object `--json` prints; `broken` names the rule a stand-in breaks first.

    `bench` is one of build_plant_bench where the plant is not to share the readings of the others.
    """
    made = build_fixture()
    bench, swap = bench or made["bench"], contextlib.nullcontext()
    if broken:
        # what was read under a broken rule serves no other plant, and the gate files are taken anew under it
        bench = {key: dict(cell) if key == "kept" else cell for key, cell in bench.items() if key != "gates"}
        stand_in = next(row[2] for row in BREAKS if row[:2] == (name, broken))
        swap = mock.patch.object(prove, broken, stand_in)
    with swap:
        return prove.measure_commit(made["repo"], made["commits"][name], bench=bench)


def run_range(name, broken=None, order="aimed", **options):
    """Measure one range and return the object `--json` prints; `broken` names the rule a stand-in breaks first.

    The order is `aimed` where none is named, since an arm on a reading would find nothing under the command's default.
    """
    made, swap = build_fixture(), contextlib.nullcontext()
    if broken:
        stand_in = next(row[1] for row in RANGE_BREAKS if row[0] == broken)
        swap = mock.patch.object(measure if hasattr(measure, broken) else prove, broken, stand_in)
    with swap:
        return measure.measure_range(made["repo"], *made["ranges"][name], order, **options)


def build_step_repository():
    """Make the repository of the planted builds once, one commit on `main`; return its path and that commit."""
    if "step" not in FIXTURE:
        repo = build_folder() / "s0"
        for path, text in STEP_FILES.items():
            (repo / path).parent.mkdir(parents=True, exist_ok=True)
            (repo / path).write_text(text, encoding="utf-8", newline="\n")
        kinds = improve.resolve_kit_dir("memory-tree", "record-kinds.toml", prove.KIT) / "record-kinds.toml"
        home = repo / ROOT / kinds.parent.name  # the ask's door reads it in the tree it files into
        home.mkdir()
        shutil.copy(kinds, home)
        run_fixture_git(repo, "init", "-q", "-b", "main")
        run_fixture_git(repo, "config", "user.name", "t")
        run_fixture_git(repo, "config", "user.email", "t@example.invalid")
        run_fixture_git(repo, "add", "-A")
        run_fixture_git(repo, "commit", "-qm", "base")
        FIXTURE.update(step=repo, step_base=run_fixture_git(repo, "rev-parse", "HEAD"), steps=0)
    return FIXTURE["step"], FIXTURE["step_base"]


def write_commit(repo, subject, texts, trailers=""):
    """Write files, commit them and return the commit."""
    for path, text in texts.items():
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_text(text, encoding="utf-8", newline="\n")
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-qm", subject + trailers)
    return run_fixture_git(repo, "rev-parse", "HEAD")


def write_status(repo, unit, status):
    """Set one unit's status as the main loop does, and commit it."""
    spec = improve.read_specs(repo, BUILD)[unit]
    write_commit(repo, "records", {spec["path"]: spec["text"].replace(f"**Status:** {spec['status']}", f"**Status:** {status}", 1)})


def run_answers(repo, base):
    """Return the answer of each build of ASKED at the base, then those of the two other policies and of the working tree."""
    def read_answer(*args):
        """One answer, a refusal as its exit code and its words."""
        try:
            return improve.derive_answer(repo, *args)
        except prove.Refused as err:
            return 2, str(err)
    answers = {slug: read_answer(slug, base, anchor) for slug, (_, _, anchor, _) in ASKED.items()}
    run_fixture_git(repo, "checkout", "-q", "main")
    for word, slug in (("off", "tOwner"), ("every", "tNone")):
        write_commit(repo, word, {".governance/policy.toml": f'[improve]\nclose = "{word}"\n'})
        answers[word] = read_answer(slug, base, "default-branch")
    run_fixture_git(repo, "reset", "-q", "--hard", base)
    (repo / "memory/builds/tNone/README.md").write_text(render_readme("tNone", KEY), encoding="utf-8")
    answers.update(tree=read_answer("tNone", base, "default-branch"), unnamed=read_answer("tNone"), quiet=read_answer("tOne", base))
    return answers


def run_step(case, broken=None, gates="auto", stop=False, land=True):
    """Run one case through improve.py: `owed` asks alone, any other case opens, plays the improver, settles and lands.

    Return the answers of `owed` in order, the lines each command printed, the commands `open` measured, the record, the
    branch's subjects after the step, the graded subjects, and the paths. `broken` names the rule a stand-in breaks; `stop` ends the first settling
    at its second grade; `land` as False leaves the batches unapplied.
    """
    source, base = build_step_repository()
    FIXTURE.update(steps=FIXTURE["steps"] + 1, graded=[], failing=["the ordinary batch"] if case == "failed-batch" else [])
    folder = FIXTURE["folder"] / f"s{FIXTURE['steps']}"
    repo, work = folder / "r", folder / "w"
    shutil.copytree(source, repo)
    got = {"answers": [], "printed": [], "repo": repo, "work": work, "base": base}

    def add_answer():
        """Ask whether the step is owed, and keep the line."""
        got["answers"].append(improve.derive_answer(repo, "tOne", base, "default-branch")[1])
    with contextlib.ExitStack() as stack:
        if broken:
            stack.enter_context(mock.patch.object(improve, broken, next(row[1] for row in STEP_BREAKS if row[0] == broken)))
        if case not in ("real", "helper"):
            stack.enter_context(mock.patch.object(prove, "measure_commit", measure_by_name))
            stack.enter_context(mock.patch.object(prove, "build_bench", lambda repo, work, old, new: {"sha": {"old": old}}))
        if case == "spent":
            stack.enter_context(mock.patch.dict(improve.LIMITS, grading_seconds=(0.001, "a planted limit")))
        if case == "owed":
            return {**got, "answers": run_answers(repo, base)}
        if gates != "auto":
            write_commit(repo, "the policy", {".governance/policy.toml": f'[improve]\ngates = "{gates}"\n'})
        run_fixture_git(repo, "checkout", "-q", "-b", "work", base)
        if case == "bare":
            write_commit(repo, "a pass", {"page.md": "the page\n"})
        else:
            write_commit(repo, "a pass", {path: STEP_FILES[path] + (MARKS if path == ROOT + "list.py" else "# a pass\n")
                                          for path in (ROOT + name for name in ("list.py", "check_rows.py", "check_more.py", "lone.py"))})
        if case == "merged":
            run_fixture_git(repo, "checkout", "-q", "main")
            tip = write_commit(repo, "another build", {ROOT + "wait.py": WAIT_PY + "# another build\n"})
            run_fixture_git(repo, "update-ref", "refs/remotes/origin/main", tip)
            run_fixture_git(repo, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/main")
            run_fixture_git(repo, "checkout", "-q", "work")
            run_fixture_git(repo, "merge", "-q", "--no-ff", "-m", "the default branch", tip)
        add_answer()
        if case == "open":  # what an earlier step of the slug left, as if it had been graded at this very start
            improve.write_state(improve.derive_state_file(repo, "tOne"), {
                **improve.EMPTY_STATE, "start": run_fixture_git(repo, "rev-parse", "HEAD"), "spent": 9, "grades": {"planted": {}}})
        # Refused and no other error: measure_files catches it, so a step that measures fails an arm and does not end the suite
        with mock.patch.object(prove, "measure_command", side_effect=prove.Refused("planted")) as runs:
            got["printed"].append(improve.run_open(repo, "tOne", base, work))
        got["measured"] = runs.call_args_list
        add_answer()
        got["record"] = (repo / improve.read_record(repo, BUILD)["path"]).read_text(encoding="utf-8")
        if case in ("bare", "merged", "open"):
            return got
        write_commit(repo, "records", {})
        for subject, (path, edits) in EDITS[case].items():
            text = (work / "clone" / path).read_text(encoding="utf-8")
            for was, becomes in edits:
                if text.count(was) != 1:
                    raise RuntimeError(f"fixture: the edit changes nothing: {subject}")
                text = text.replace(was, becomes)
            write_commit(work / "clone", subject, {path: text}, "\n\nClass: verbose code\nPredicted: fewer lines\nClaims: size, work")
        got["shas"] = run_fixture_git(work / "clone", "rev-list", "--reverse", "HEAD").split()
        if case == "forged":  # the improver writes its own grade where the state once lay, and is graded all the same
            start, sha = got["shas"][-2:]
            found = {**measure_by_name(work / "clone", sha), "proven": True, "verdicts": ["proven-smaller"]}
            improve.write_state(work / "state.json", {
                **improve.EMPTY_STATE, "start": start, "grades": {sha: {"planted": sha, "found": found}}})
            FIXTURE["graded"].clear()
        if stop:
            shutil.copytree(repo, folder / "r2")
            shutil.copytree(work, folder / "w2")
            improve.run_settle(folder / "r2", "tOne", folder / "w2")
            got["unbroken"] = (folder / "r2" / improve.read_record(folder / "r2", BUILD)["path"]).read_text(encoding="utf-8")
            FIXTURE["graded"].clear()

            def measure_once(*args, **more):
                """One grade, then the stop of a killed run."""
                if FIXTURE["graded"]:
                    raise KeyboardInterrupt
                return measure_by_name(*args, **more)
            with mock.patch.object(prove, "measure_commit", measure_once), contextlib.suppress(KeyboardInterrupt):
                improve.run_settle(repo, "tOne", work)
        got["printed"] += [improve.run_settle(repo, "tOne", work), improve.run_settle(repo, "tOne", work)]
        got["graded"] = list(FIXTURE["graded"])
        add_answer()
        record = improve.read_record(repo, BUILD)
        got["record"] = (repo / record["path"]).read_text(encoding="utf-8")
        start = write_commit(repo, "records", {}) if run_fixture_git(repo, "status", "--porcelain") else "HEAD"
        got.update(start=run_fixture_git(repo, "rev-parse", start), log=[], batches=record["batches"])
        for batch in record["batches"] if land else ():
            lines = improve.run_apply(repo, "tOne", work, batch["unit"])
            got["printed"].append(lines)
            run_fixture_git(repo, "commit", "-qm", lines[3])
            got["log"].append((lines[3], run_fixture_git(repo, "show", "--format=", "--name-only", "HEAD").split()))
            write_status(repo, batch["unit"], "CLOSED")
            add_answer()
    return got


def write_owner_policy(repo):
    """Land `improve.gates = "owner"` on the default branch, with the build's branch checked out before and after."""
    run_fixture_git(repo, "checkout", "-q", "main")
    write_commit(repo, "the policy", {".governance/policy.toml": '[improve]\ngates = "owner"\n'})
    run_fixture_git(repo, "checkout", "-q", "work")


def read_refusal(function, *args):
    """The words a call of improve.py refuses with, or what it returned where it went through."""
    try:
        return f"no refusal: {function(*args)}"
    except prove.Refused as err:
        return str(err)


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
    for name, (_, _, _, verdicts, words, *_) in PLANTS.items():
        got = seen[name] = run_plant(name)
        held = all(word in got["reason"] for word in ([words] if isinstance(words, str) else words))
        expect(got["verdicts"] == verdicts and held, f"plant {name}", got["verdicts"], got["reason"])
    for name, (_, _, _, verdicts, *_) in PLANTS.items():
        if verdicts == ["does-not-apply"]:
            expect(not seen[name]["commands"], f"{name}: nothing ran", seen[name]["commands"])
    gate, calm = seen["a gate that goes red"], seen["a gate that always exits 0"]
    expect(gate["gate"] == [ROOT + "check_rows.py"] and gate["commands"][0]["red"] is True, "the red gate is marked", gate["gate"])
    expect(calm["commands"][0]["red"] is False, "the calm gate shows no red", calm["commands"])
    red = [tree for tree in gate["commands"][0]["trees"]["used"] if tree["exit"] == 1]
    expect(any(tree["operation"] not in ("deleted", "cut to half") for tree in red), "the red tree has other contents", red)
    module, script = seen["an imported gate module made compact"], seen["a script of a shell leg made compact"]
    path, shell = ROOT + "rows_rule.py", ROOT + "rules.py"
    expect(module["gate"] == [path] and module["chains"] == {path: [path, ROOT + "check_uses.py"]}, "an imported module is a gate file",
           module["chains"])
    expect([row["argv"] for row in module["commands"] if row["red"]] == [[ROOT + "check_uses.py"]], "the leg that imports it goes red",
           module["commands"])
    expect(f" · gate: {path} <- {ROOT}check_uses.py · " in prove.render_line(module), "the line prints the chain", prove.render_line(module))
    expect(script["chains"] == {shell: [shell, ROOT + "check-rules.sh"]} and f"legs: 1 more reach {shell}" in script["owed"],
           "a script of a shell leg is a gate file and owes that leg", script["chains"], script["owed"])
    fewer, smaller, faster = seen["fewer processes"], seen["smaller"], seen["faster"]
    expect(fewer["owed"] == ["suite held", "timing"], "fewer processes owe the held suite and timing", fewer["owed"])
    expect(smaller["owed"] == ["suite held"], "a smaller file owes no timing", smaller["owed"])
    deaf = seen["a command no altered tree moves"]
    expect([row["argv"] for row in deaf["commands"]] == [[ROOT + "deaf.py"]], "the leg's words are the command", deaf["commands"])
    expect([row["reason"] for row in deaf["passed_over"]] == ["exit code 1"] and "--loud" in deaf["passed_over"][0]["argv"],
           "a failing command is passed over and a held leg is none", deaf["passed_over"])
    expect([row["argv"] for row in faster["commands"]] == [[ROOT + "wait.py", "--check"]], "--check is the command", faster["commands"])
    control = seen["a status and a clock"]
    expect(not control["passed_over"], "a status and a clock repeat themselves", control["passed_over"])
    slower = seen["slower"]["speed"]
    expect(slower["reading"] == "not-shown" and len(slower["pairs"]) == prove.PARAMS["pairs"], "a slower plant is timed", slower)
    clock = seen["a clock in a timed run"]["speed"]
    expect(clock and len(clock["pairs"]) == prove.PARAMS["pairs"], "a command that prints its own time is timed", clock)
    check_legs(expect, seen)


def check_rules(expect):
    """The rules by themselves: the conditions of a planted red, a bench of one's own, the memory root and the constants."""
    made, path = build_fixture(), ROOT + "check_rows.py"
    red, longer = "a gate that goes red", "a red of another rule"
    benches = [build_plant_bench(name) for name in ("b1", "b2", "b3")]
    run_plant(longer, bench=benches[0])
    after, alone = (run_plant("the first rule of a gate made compact", bench=bench)["commands"][0] for bench in benches[:2])
    walked = [len(bench["kept"][ROOT + "check_pairs.py",]["tried"]) for bench in benches[:2]]
    expect(walked[0] > walked[1], "the plant graded before walked further", walked)
    expect(after["red"] is True and [after["trees"], after["red"]] == [alone["trees"], alone["red"]],
           "a planted red does not depend on the plants graded before", after["trees"], alone["trees"])
    run_plant(red, bench=benches[1])

    kept, text = benches[1]["kept"][path,], prove.read_side_text(benches[1]["old"], path)
    lines, statements = [n for n, line in enumerate(text.split("\n"), 1) if line.startswith(("unique", "count"))], prove.read_statements(text)

    def read_fault(tree, lines=lines, gone=None):
        """What a tree lacks, beside the kept reading of the tree without the file or another one."""
        return prove.derive_red_fault(tree, path, lines, statements, lambda file: gone or kept["deleted"][file])
    tree = next(tree for tree in kept["tried"] if tree["operation"] == "a digit changed" and read_fault(tree) is None)
    run = tree["run"]
    ran = {**run["lines"], path: run["lines"][path] - {lines[0]}}
    for words, got in (
            ("it refuses", read_fault({**tree, "run": {**run, "exit": 2}})),
            ("the old gate passes", read_fault({**tree, "run": {**run, "exit": 0}})),
            ("the file is gone or halved", read_fault({**tree, "operation": "deleted"})),
            ("a changed line did not run", read_fault({**tree, "run": {**run, "lines": ran}})),
            ("a changed line did not run", read_fault(tree, [])),
            ("it prints what it prints without the file", read_fault(tree, gone=run))):
        expect(got == words, f"a tree that is no planted red: {words}", got)
    side = prove.read_old_side(benches[1], [path], (path, [], statements))
    expect(side["red"] is False and not side["lacked"], "no changed line asks for no red", side["red"], side["lacked"])

    counts = [benches[2]["runs"]]
    with mock.patch.object(prove, "read_gates", side_effect=prove.read_gates) as calls:
        found = []
        for name in ("smaller", red):
            found.append(run_plant(name, bench=benches[2]))
            counts.append(benches[2]["runs"])
    wanted = 2 * (prove.PARAMS["work_runs"] + prove.PARAMS["trees"]) + found[0]["commands"][0]["trees"]["unfit"]
    expect(counts[1] - counts[0] == wanted, "an ordinary script takes the runs it took before", counts, wanted)
    expect(calls.call_count == 1, "one bench takes the gate files once", calls.call_count)
    expect(found[0]["gate"] == [] and found[0]["owed"] == ["suite held"], "an ordinary script is no gate file", found[0]["owed"])

    path = "docs/memory/map/generated/x.json"
    answers = [prove.check_judging_file(path, "docs/memory"), prove.check_judging_file(path)]
    expect(answers == [False, True], "what judges nothing is found under the memory root alone", answers)
    check_roots(expect)
    base = "import sys\n\nLIMIT = 900\n\n\ndef check(rows):\n    if len(rows) > 5:\n        return rows\n    return len(rows) > 0\n"
    for name, was, becomes, wanted in (
            ("a limit in a function", "> 5", "> 6", (7, 7)), ("a zero made one", "> 0", "> 1", (9, 9)),
            ("a limit at module level", "900", "901", (3, 3)), ("a limit dropped", "LIMIT = 900\n", "", (3, None)),
            ("a list that is looped over", "LIMIT = 900\n", "LIMIT = 900\nfor name in ('a',):\n    print(name)\n", (None, 4)),
            ("a new name for an old value", "> 0\n", "> 0\n\n\nfirst = 900\n", (None, 12)),
            ("a new name with a new limit", "> 0\n", "> 0\n\n\nother = 901\n", (None, 12)),
            ("an index", "return rows\n", "return rows[0]\n", None), ("a text that does not parse", "import sys", "import", None)):
        got = prove.scan_constant(base, base.replace(was, becomes, 1))
        expect(got == wanted, f"the constants of a gate: {name}", got)
    check_places(expect)
    check_unnamed_names(expect)
    check_defaults(expect)
    check_declared_branch(expect)
    for composed, line in ((True, "getattr(x, 'a' + y)"), (False, "getattr(x, 'a')"), (True, "from inspect import getmembers"),
                           (True, "x.__dict__[y]"), (False, "args.dir"), (True, "globals()[y]"), (True, "find = getattr")):
        got = prove.check_composed_lookup(line + "\n")
        expect(got == composed, f"a composed lookup: {line}", got)

    base, head = made["ranges"]["another memory root"]
    found = run_range("another memory root", budget=0)
    listed = [row["path"] for row in found["files"] + found["no_command"]]
    expect(listed == [ROOT + "bare.py"], "the files of another memory root are left out", listed)
    spare = ROOT + "spare.py"
    texts = {spare: run_fixture_git(made["repo"], "show", f"{head}:{spare}")}
    with mock.patch.object(measure, "scan_unused", side_effect=measure.scan_unused) as calls:
        run_range("another memory root", budget=0)
    unused = measure.scan_unused(made["repo"], head, texts, *calls.call_args.args[3:])
    expect(unused == {spare: ["idle_rows"]}, "a word in it uses no name", unused)
    commit = made["commits"]["an imported gate module made compact"]
    found = measure.measure_range(made["repo"], made["base"], commit)
    expect(found["order"] == "plain", "the plain order is measure_range's default", found["order"])
    expect([(row["path"], row["gate"]) for row in found["files"]] == [(ROOT + "rows_rule.py", True)], "measure.py marks the same gate files",
           found["files"])


def check_legs(expect, seen):
    """The legs that reach a gate file: which are commands, which are passed over and why, and how many are asked."""
    def read_passed(found, name):
        """The reasons for which one leg of a graded plant was passed over."""
        return [row["reason"] for row in found["passed_over"] if row["argv"] == [ROOT + name]]
    only, path, leg = seen["a leg that only imports"], ROOT + "rows_base.py", ROOT + "loads_base.py"
    expect([row["argv"] for row in only["commands"]] == [[path, "--check"]] and f"legs: 3 more reach {path}" in only["owed"]
           and [(row["argv"], row["reason"]) for row in only["passed_over"]] == [
               (argv, "0 of 12 altered trees changed the old output, 2 are needed") for argv in ([leg], [leg, "two"])],
           "two legs that show too little end the search, are no command and are owed", only["commands"], only["passed_over"], only["owed"])
    third, bench = (leg, "three"), FIXTURE["bench"]
    expect(third in bench["ran"] and third not in bench["kept"], "the third such leg is asked and never graded", list(bench["ran"]))
    deep, path = seen["a finding branch of an imported module"], ROOT + "rows_deep.py"
    expect([row["argv"] for row in deep["commands"]] == [[ROOT + "uses_deep.py"], [ROOT + "uses_deep.py", "two"]]
           and any(row["red"] for row in deep["commands"]), "two legs that ran the body are the commands", deep["commands"])
    expect(read_passed(deep, "names_deep.py") == [f"it runs no line of {path}"] and not read_passed(deep, "loads_deep.py")
           and f"legs: 3 more reach {path}" in deep["owed"], "the other three legs are owed", deep["passed_over"], deep["owed"])
    asked = list(FIXTURE["bench"]["ran"])
    expect((ROOT + "loads_deep.py",) in asked and (ROOT + "uses_deep.py", "three") not in asked, "no leg is asked past the second place", asked)
    bench = build_plant_bench("b0")
    with mock.patch.dict(prove.PARAMS, legs_asked=1):
        run_plant("a finding branch of an imported module", bench=bench)
    expect(len(bench["ran"]) == 1, "no more legs are asked than the limit", list(bench["ran"]))
    sour = seen["a leg that fails"]
    expect(read_passed(sour, "uses_sour.py") == ["exit code 1"] and f"{ROOT}uses_sour.py: exit code 1" in prove.render_line(sour),
           "a leg that fails is named with its exit code", sour["passed_over"], prove.render_line(sour))


def derive_moved():
    """The edits that round 3 of the closing review found, and their like: (name, old text, new text), each a changed constant."""
    body, limits = "def f(n, m, r):\n    return {}\n", "LIMIT = 40\nSOFT = 900\nrows = load()\n"
    for test in ("sys.exit(len(rows) > {})\n", "check(rows, {})\n"):
        for value in ("max(SOFT, 1)", "max(LIMIT, 900)", "int(900)"):
            yield f"fresh variable {value} in {test}", limits + test.format("LIMIT"), limits + f"most = {value}\n" + test.format("most")
    kinds = "class L:\n    A = 5\n    B = 9\n", "import enum\nclass L(enum.IntEnum):\n    A = 5\n    B = 9\n"
    for test in ("if n > {}:\n    stop()\n", "print(min(n, {}))\n"):
        for a, b in (("int('5')", "int('9')"), ("min(5, 6)", "min(9, 8)"), ("load('hard')", "load('soft')"), ("2 * len(x)", "9 * len(x)")):
            yield (f"{a} made {b} in {test}", *(f"A = {a}\nB = {b}\nn = len(x)\n" + test.format(name) for name in "AB"))
        for kind in kinds:
            yield (f"a value of a class in {test}", *(f"{kind}n = len(x)\n" + test.format(f"L.{name}") for name in "AB"))
    for was, becomes in (
            ("check(n, low=3, high=200)", "check(n, high=3, low=200)"), ("check(n, max_bad=3)", "check(n, max_rows=3)"),
            ("n > L + 3", "n > L * 3"), ("60 * 24", "60 ** 24"), ("n > 3 or m > 5", "n > 3 and m > 5"), ("n > 3", "not n > 3"),
            ("not n > 3", "n > 3"), ("r[3:]", "r[:3]"), ("n - 40", "40 - n"), ("L - {4}", "L | {4}"), ("n > 5", "n > -5"),
            ("n > 5", "n < 5"), ("L if m else n", "n if m else L"), ("n > L or m > L", "n > L")):
        yield (f"{was} made {becomes}", *("L = 5\n" + body.format(text) for text in (was, becomes)))
        if "check(" in was:
            yield f"{was} made {becomes} in the module body", f"print({was})\n", f"print({becomes})\n"
    yield ("an operator beside an assignment", *(f"def f(n):\n    n {sign}= 40\n    return n\n" for sign in "-+"))
    yield ("an operator beside a name bound in the expression", *(f"if (k := 5) {sign} f():\n    stop()\n" for sign in "><"))
    yield ("the first of two imports of one alias", *(
        f"def f(n, s):\n    if s:\n        from lim import {name} as L\n    else:\n        from lim import S as L\n    return n > L\n"
        for name in "HS"))
    deep, last = "    if s:\n        if n:\n            from lim import H as L\n", "    from lim import S as L\n"
    yield ("two imports of one alias turned round", *(f"def f(n, s):\n{text}    return n > L\n" for text in (deep + last, last + deep)))
    yield "fresh star import", "LIMIT = 5\n", "LIMIT = 5\nfrom lim import *\n"
    yield "a star import from elsewhere", "from lim import *\n", "from soft import *\n"
    for names in (("a", "b"), ("min", "max")):
        yield (f"another name of an outer function: {names}", *(
            f"def f({', '.join(names)}):\n    def g(n):\n        return n > {name}\n    return g\n" for name in names))


def check_unnamed_names(expect):
    """The definition that goes from a gate file and that the rest of its text does not name."""
    rest = "class Rule:\n    pass\n\n\ndef used():\n    return 1\n\n\nprint(used(), Rule)\n"
    wide = "class Wide(Rule):\n    limit = 200\n"
    for name, gone, becomes, wanted in (
            ("a class with attributes alone", wide, rest, "Wide"),
            ("a class in a plain class", "class Box:\n    " + wide.replace("\n    ", "\n        "), rest, "Box"),
            ("a renamed function", "def was():\n    return 2\n", rest + "def now():\n    return 2\n", "was"),
            ("a function that calls itself alone", "@mark\ndef loop(n):\n    return loop(n)\n", rest, "loop"),
            ("a definition the rest names", "", rest.replace("def used():\n    return 1\n", "").replace("used()", "1"), None),
            ("a definition that stays", wide, rest + wide, None),
            ("a text that does not parse", wide, "import\n", None)):
        got = prove.scan_unnamed(rest + gone, becomes)
        expect(got == wanted, f"what goes unnamed: {name}", got)


def check_places(expect):
    """The constants of a gate file with their place: a value, a name or an expression that moved is seen, and eight edits are none."""
    pair, swap = "A = 5\nB = 9\n", lambda text, a, b: text.replace(a, "?").replace(b, a).replace("?", b)
    rule = pair + "def check(n, m):\n    return n > A or m > {}\n"
    choice = "if s:\n    x = 3\nelse:\n    x = 9\n"
    inner = "def check(s):\n" + re.sub("(?m)^", "    ", choice) + "return x\n"
    kind = "class Rule:\n    A = 5\n    B = 9\n\n    def check(self, n):\n        return n > self.A\n"
    for name, was, becomes in (
            ("a target rebound", pair + "LIMIT = A\n", pair + "LIMIT = B\n"),
            ("a list rebound", "A = ['x']\nB = ['x', 'y']\nSPARED = A\n", "A = ['x']\nB = ['x', 'y']\nSPARED = B\n"),
            ("another name in a comparison", rule.format("A"), rule.format("B")),
            ("another name in the module body", pair + "n = len(x)\nprint(n > A)\n", pair + "n = len(x)\nprint(n > B)\n"),
            ("two numbers exchanged", *(f"def check(n, m):\n    return n > {a} or m > {b}\n" for a, b in ((3, 200), (200, 3)))),
            ("two numbers exchanged in the module body", *(f"print(n > {a} or m > {b})\n" for a, b in ((3, 200), (200, 3)))),
            ("two bindings exchanged", "X = 3\nX = 9\n", "X = 9\nX = 3\n"),
            ("two branches exchanged", choice, swap(choice, "3", "9")), ("two branches of a function", inner, swap(inner, "3", "9")),
            ("another import source", "from lim import CAP as LIMIT\n", "from lim import SOFT as LIMIT\n"),
            ("another import source in a function", *(
                f"def check(n):\n    from lim import {word} as top\n    return n > top\n" for word in ("CAP", "SOFT"))),
            ("two names exchanged", rule.format("B"), pair + "def check(n, m):\n    return n > B or m > A\n"),
            ("another attribute of a module", *(f"import lim\ndef check(n):\n    return n > lim.{word}\n" for word in ("CAP", "SOFT"))),
            ("another class value", kind, kind.replace("self.A", "self.B")),
            *((f"another name in {place}", pair + text.format("A"), pair + text.format("B")) for place, text in (
                ("an argument", "def check(n):\n    return min(n, {})\n"), ("a keyword", "def check(n):\n    return f(n, top={})\n"),
                ("a default", "def check(n, top={}):\n    return n > top\n"), ("a return", "def check():\n    return {}\n"),
                ("a default of the same name", "def check(n, A={}):\n    return n > A\n"),
                ("a local assignment", "def check(n):\n    top = {}\n    return n > top\n"))),
            ("another receiver", *(f"A = {{}}\nB = {{}}\ndef check(n):\n    return {word}.get(n)\n" for word in "AB")),
            ("a use made a number", rule.format("B"), rule.format("0")),
            ("a 0 that goes here and a 1 that comes there", "def f(r):\n    return r[0]\ndef g(r):\n    return r\n",
             "def f(r):\n    return r\ndef g(r):\n    return r[1]\n"), *derive_moved()):
        got = prove.scan_constant(was, becomes)
        expect(got and got[1] and (got[0] or name.startswith("fresh")), f"a constant moved: {name}", got)
    calls = "def f(n):\n    return n\ndef g(n):\n    return n\ndef check(n):\n    return {}(n)\n"
    for name, was, becomes in (
            ("a use that only goes", pair + "def check(n):\n    f(n, B)\n    return n\n", pair + "def check(n):\n    return n\n"),
            ("a comparison that only goes", pair + "def check(n):\n    f(A > B)\n    return n\n", pair + "def check(n):\n    return n\n"),
            ("a star import that only goes", "from lim import *\nLIMIT = 5\n", "LIMIT = 5\n"),
            ("a variable inlined in a call", "rows = text.split('x')\nunique = set(rows)\nprint(len(unique))\n",
             "rows = text.split('x')\nprint(len(set(rows)))\n"),
            ("a rule made compact", "def check(rows):\n" + TWICE, "def check(rows):\n    return len(set(rows)) != len(rows)\n"),
            ("another function called", calls.format("f"), calls.format("g")),
            ("one source by another import", "import lim\ndef check(n):\n    return min(n, lim.CAP)\n",
             "from lim import CAP\ndef check(n):\n    return min(n, CAP)\n"),
            ("an index dropped", "def check(rows):\n    return rows[0]\n", "def check(rows):\n    return rows\n")):
        got = prove.scan_constant(was, becomes)
        expect(got is None, f"no constant moved: {name}", got)


def check_roots(expect):
    """What judges nothing lies under the memory root of the graded commit's parent."""
    made = build_fixture()
    answers = [prove.check_judging_file(f"docs/memory/builds/b/{path}", "docs/memory") for path in ("build/x.tsv", "x.tsv")]
    expect(answers == [False, True], "the evidence of a build judges nothing in its build folder alone", answers)
    run_fixture_git(made["repo"], "checkout", "-q", "--detach", made["ranges"]["another memory root"][1])
    shorter = (made["repo"] / ROOT / "list.py").read_text(encoding="utf-8").replace(*SHORTER)
    for path, words in (("docs/memory/map/generated/x.json", "no run reached docs/memory/map/generated/x.json"),
                        ("memory/map/generated/x.json", "it edits a file that judges it: memory/map/generated/x.json")):
        commit = write_commit(made["repo"], "a render", {ROOT + "list.py": shorter, path: "{}\n"}, "\n\nClaims: size")
        run_fixture_git(made["repo"], "checkout", "-q", "--detach", "HEAD~1")
        found = prove.measure_commit(made["repo"], commit, made["folder"] / "roots")
        expect(found["reason"] == words, "the grading finds what judges under the memory root it read", found["reason"])
    run_fixture_git(made["repo"], "checkout", "-q", "main")


def check_defaults(expect):
    """The copies and the improver's clone know a default branch by its own names, and know none where the source knows none."""
    repo = build_folder() / "named"
    repo.mkdir()
    run_fixture_git(repo, "init", "-q", "-b", "trunk")
    run_fixture_git(repo, "commit", "-q", "--allow-empty", "-m", "base")
    head = run_fixture_git(repo, "rev-parse", "HEAD")
    for name, defaults, wanted in (("none", [], ["refs/heads/main"]), ("hub", [("refs/remotes/hub/HEAD", "refs/remotes/hub/trunk")],
                                   ["refs/heads/trunk", "refs/remotes/hub/HEAD", "refs/remotes/hub/trunk"])):
        prove.set_defaults(repo, defaults, head)
        clone = improve.build_clone(repo, repo.parent / f"named-{name}", head)
        for source, place in ((repo, "a"), (clone, "b")):
            work = repo.parent / f"named-{name}-{place}"
            work.mkdir()
            refs = run_fixture_git(prove.build_bench(source, work, head, head)["old"], "for-each-ref", "--format=%(refname)").split()
            expect(refs == wanted, f"the default branches of a copy, {name}, {place}", refs)
        expect(not run_fixture_git(clone, "remote"), f"the clone has no remote, {name}")


def check_declared_branch(expect):
    """The branch `.governance/landing-branch` names is where a range starts and where a copy points; one nobody can follow is refused."""
    folder, declaration = build_folder(), ".governance/landing-branch"
    repo = folder / "declared"
    repo.mkdir()
    run_fixture_git(repo, "init", "-q", "-b", "main")
    base = write_commit(repo, "base", {"page.md": "base\n"})
    commits = {name: write_commit(repo, name, {declaration: text}) for name, text in (
        ("one branch", "land\n"), ("two lines", "land\nmain\n"), ("a branch not fetched", "gone\n"))}
    run_fixture_git(repo, "checkout", "-q", "-b", "land", base)
    tip = write_commit(repo, "landed", {declaration: "third\n"})  # a stale copy, which nothing may follow
    run_fixture_git(repo, "checkout", "-q", "-b", "work")
    head = write_commit(repo, "a pass", {"page.md": "a pass\n"})
    run_fixture_git(repo, "remote", "add", "hub", "../nowhere")
    remote = "refs/remotes/hub/"
    prove.set_defaults(repo, [(remote + "HEAD", remote + "main")], base)
    run_fixture_git(repo, "update-ref", remote + "land", tip)
    with mock.patch.dict(os.environ, GOV_REMOTE="another"):
        got = improve.derive_range(repo, ""), prove.read_defaults(repo), os.environ["GOV_REMOTE"]
    expect(got == ((base, head), [(remote + "HEAD", remote + "main")], "another"), "with no declaration the default branch stands", got)
    run_fixture_git(repo, "update-ref", remote + "main", commits["one branch"])
    got = improve.derive_range(repo, "")
    expect(got == (tip, head), "the range starts at the fork from the declared branch", got, base, tip)
    clone = improve.build_clone(repo, folder / "declared-clone", head)
    for source, place in ((repo, "the repository"), (clone, "the clone")):
        work = folder / f"declared-{place[4:]}-bench"
        work.mkdir()
        copy = prove.build_bench(source, work, head, head)["old"]
        refs = run_fixture_git(copy, "for-each-ref", "--format=%(refname)").split()
        expect(refs == ["refs/heads/land", "refs/heads/main", remote + "HEAD", remote + "land", remote + "main"],
               f"a copy of {place} holds the declared branch and the default one", refs)
        ends = [run_fixture_git(copy, "symbolic-ref", name) for name in ("HEAD", remote + "HEAD")]
        expect(ends == ["refs/heads/land", remote + "land"], f"a copy of {place} points at the declared branch", ends)
    for name, words in (("two lines", "does not hold one line"), ("a branch not fetched", "names gone, and this clone holds no")):
        run_fixture_git(repo, "update-ref", remote + "main", commits[name])
        for call in (lambda: prove.read_defaults(repo), lambda: improve.derive_range(repo, base)):
            try:
                got = call()
            except prove.Refused as err:
                got = str(err)
            expect(got[:26] == declaration and words in got, f"a declaration of {name} is refused", got)


def check_breaks(expect):
    """Grade the plants of BREAKS under their stand-ins; each verdict has to move."""
    for name, function, stand_in in BREAKS:
        got = run_plant(name, broken=function)
        # a stand-in that is a rule as it was lets its plant through whole; a loosened limit still lacks a planted red
        let_through = function == "scan_unnamed" or stand_in in (
            scan_one_way, check_red_by_exit, check_judging_name, read_marked, check_name_alone)
        moved = got["proven"] if let_through else got["verdicts"] != PLANTS[name][3]
        expect(moved, f"{name}: the verdict moves when {function} is broken", got["verdicts"], got["reason"])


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
    keys = {"commit", "parent", "class", "claims", "verdicts", "proven", "reason", "files", "gate", "chains", "manifest", "commands",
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
    """Opens per path, a child that is no Python, what a run leaves and what is put back, clocks, and a timeout's children."""
    made = build_fixture()
    bench, marker = made["bench"], made["folder"] / "outlived"
    code = ("import subprocess\nfor _ in range(3):\n    open('data/rows.txt').close()\n"
            "subprocess.run(['git', '--version'], stdout=subprocess.DEVNULL)")
    run = prove.run_command(bench, "old", ["-c", code])
    expect(run["opens"].get("data/rows.txt") == 3, "three opens of one path", run["opens"])
    expect(run["spawn"] == 1 and run["not_counted"] == 1, "one start that is no Python", run["spawn"], run["not_counted"])
    lister = ["-c", "import os; print(sorted(os.listdir('.git')))"]
    writer = ("import os\nos.makedirs('.git/planted/deep')\nopen('.git/planted/deep/row', 'w').close()\n"
              "os.rmdir('.git/refs/tags')")
    kept = prove.run_command(bench, "old", lister)
    before = {path for path in (bench["new"] / ".git").rglob("*") if path.is_dir()}
    run = prove.run_command(bench, "new", ["-c", writer])
    after = {path for path in (bench["new"] / ".git").rglob("*") if path.is_dir()}
    expect(run["exit"] == 0 and run["left"] == [(".git/planted/deep/row", "")], "a file in a new folder of .git is named",
           run["exit"], run["left"], run["stderr"])
    expect(before == after, "a run leaves the folders of .git as it found them", *sorted(map(str, before ^ after)))
    difference = prove.scan_difference(kept, prove.run_command(bench, "new", lister))
    expect(difference is None, "a listing of .git does not show the run before it", difference)
    folder = bench["old"] / ".git"
    config, head, index = files = folder / "config", folder / "refs/remotes/origin/HEAD", folder / "index"
    held = [file.read_bytes() for file in files]
    code = f"import os\nopen('.git/config', 'a').write('# more\\n')\nos.remove('.git/refs/remotes/origin/HEAD')"
    first, second = (prove.run_command(bench, "old", ["-c", code]) for _ in range(2))
    names = [name for name, _ in first["left"]]
    expect(names == [".git/config", ".git/refs/remotes/origin/HEAD, removed"] and first["left"] == second["left"],
           "a rewritten and a removed file of .git are named, the same twice", first["left"], second["left"], first["stderr"])
    expect(held == [prove.read_content(file) for file in files], "and both are put back", config.read_bytes()[-80:], head.exists())
    link = ("import os, sys\nif sys.platform == 'win32':\n    import _winapi\n    _winapi.CreateJunction(os.path.abspath('data'), "
            "os.path.abspath('.git/link'))\nelse:\n    os.symlink(os.path.abspath('data'), '.git/link')")
    run = prove.run_command(bench, "old", ["-c", link])
    expect([name for name, _ in run["left"]] == [".git/link"] and not os.path.lexists(folder / "link")
           and (bench["old"] / "data/rows.txt").exists(), "a link to a folder goes and what lies behind it stays", run["left"], run["stderr"])
    for was, now in ((b"\xff", b"\xfe"), (b"a\r\n", b"a\n")):
        pair = [prove.run_command(bench, "old", ["-c", f"open('.git/seen', 'wb').write({data!r})"]) for data in (was, now)]
        difference = prove.scan_difference(*pair)
        expect(difference and difference.startswith(".git/seen line 1"), f"{was!r} and {now!r} differ", difference)
    status = "import os, subprocess\nos.utime('data/rows.txt')\nsubprocess.run(['git', 'status'], stdout=subprocess.DEVNULL)"
    run = prove.run_command(bench, "old", ["-c", status])
    expect(run["left"] == [] and index.read_bytes() == held[2], "new stat data in the index is no trace", run["left"], run["stderr"])
    blob = prove.read_git(bench["old"], "rev-parse", "HEAD:.gitattributes")
    code = f"import subprocess\nsubprocess.run(['git', 'update-index', '--cacheinfo', '100644,{blob},data/rows.txt'], check=True)"
    run = prove.run_command(bench, "old", ["-c", code])
    prove.remove_changes(bench, "old")
    entries = dict(run["left"]).get(".git/index", "").split("\n")
    expect([name for name, _ in run["left"]] == [".git/index", "data/rows.txt"] and [row[:2] for row in entries] == ["- ", "+ "]
           and blob in entries[1], "a changed entry of the index is named with both its lines", run["left"], run["stderr"])
    first, *others = readings = [{"exit": 0, "stdout": text, "stderr": "", "left": []} for text in (
        "took 0.1 s of 300 s", "took 0.2 s of 300 s", "took 0.1 s of 300 s", "took 0.7 s of 300 s", "took 0.1 s of 900 s")]
    clocks = prove.derive_clocks(readings[:3])
    expect(len(clocks) == 1, "one of the two durations of a line is a clock", clocks)
    difference = prove.scan_difference(first, others[2], clocks)
    expect(difference is None, "another reading of the clock is no difference", difference)
    difference = prove.scan_difference(first, others[3], clocks)
    expect(difference and "of 900 s" in difference, "another limit beside the clock is one", difference)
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

    def read_stub(_bench, _side, argv):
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
        first, second = (run_cli(f"{base}..{head}", "--order", "aimed", "--work", str(work), *args, tool="measure.py") for _ in range(2))
        expect(first.returncode == 0 and first.stdout and first.stdout == second.stdout, "the same bytes twice", first.stderr[-300:])
        if args:
            expect(set(json.loads(first.stdout)) == keys, "one object with every key", first.stdout[:200])
        else:
            expect(first.stdout.startswith("measure: ") and "not read · " + ROOT + "mended.py --check · base · exit code 1\n"
                   in first.stdout, "a reading not taken has its line", first.stdout)
    bare, named = (run_cli(f"{base}..{head}", *args, tool="measure.py") for args in ((), ("--order", "plain")))
    expect(bare.returncode == 0 and bare.stdout == named.stdout and " · plain · " in bare.stdout.split("\n")[0],
           "the plain order is the command's default", bare.stdout, bare.stderr[-300:])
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


def check_answers(expect):
    """Whether the step is owed: by the policy, by the README at the base, and by who can have written the key."""
    got = FIXTURE["whole owed"] = run_step("owed")  # check_step_breaks compares with these
    answers = got["answers"]
    for slug, (*_, words) in ASKED.items():
        code, line = answers[slug]
        expect(line.startswith(words) and code == ("owed ·" in line and "not owed" not in line), f"the answer for {slug}", code, line)
    expect(answers["tNone"][1] == answers["tree"][1] == answers["off"][1] == "improve: not owed", "the bare answer", answers)
    expect(answers["every"][0] == 1 and "open tNone --base" in answers["every"][1], "every build owes the step", answers["every"])
    expect(answers["unnamed"][0] == 2 and "--base" in answers["unnamed"][1], "a key read with no base is refused", answers["unnamed"])
    expect(answers["quiet"][0] == 0 and "(not named)" in answers["quiet"][1], "an anchor nobody named admits no key", answers["quiet"])
    rows = tomllib.loads((improve.resolve_kit_dir("policy", "policy.py", prove.KIT) / "catalogue.toml").read_text(encoding="utf-8"))["key"]
    held = {row["name"]: row["default"] for row in rows if row["name"] in improve.DEFAULTS}
    expect(held == improve.DEFAULTS, "the defaults are the catalogue's", held)


def check_openings(expect):
    """What `open` writes and prints, an empty pick, and a range that holds a merge of the default branch."""
    got = run_step("open")
    repo, clone, unit = got["repo"], got["work"] / "clone", "TOOL-tOne-11"
    files = {name: repo / BUILD / name for name in improve.prove.read_git_paths(repo, "ls-files", "-z", "-o", "--full-name")}
    expect(f"- State: open\n- Units: {unit}\n" in got["record"] and f"pick: {ROOT}check_more.py, {ROOT}check_rows.py, {ROOT}list.py\n" in got["record"],
           "the record is open, with the pick and the next free id", got["record"][:900])
    expect(len(files) == 3 and all(unit in name for name in files), "a record, a spec and a task are new", list(files))
    task = "".join((repo / name).read_text(encoding="utf-8") for name in files if "/prompts/" in name)
    expect(got["measured"] == [], "the step runs no command of a picked file", got["measured"][:1])
    expect(" · plain · " in got["record"], "the record holds the plain table", got["record"][:900])
    expect("do not time, profile or count" in task, "the improver is told to take no measurement", task[-900:])
    expect("measure: " not in task, "and is given none", task[-900:])
    lines = got["printed"][0]
    expect(f"--rescope tOne --act add --item {unit} " in lines[1], "the first step adds the unit", lines)
    brief, start = (next((n for n, line in enumerate(lines) if words in line), 0) for words in (" --brief tOne ", "start one gov-builder"))
    expect(0 < brief < start and any("records commit, `Pass: none`" in line for line in lines[brief + 1:start]),
           "a records commit stands between the brief row and the builder", lines)
    expect(improve.run_open(repo, "tOne", got["base"], got["work"]) == lines, "a second open prints the same lines")
    expect(len(improve.prove.read_git_paths(repo, "ls-files", "-z", "-o")) == 3, "and writes nothing")
    expect("no record" in got["answers"][0] and "settle tOne" in got["answers"][1], "owed names the next command", got["answers"])
    expect(not run_fixture_git(clone, "remote") and run_fixture_git(clone, "rev-parse", "improve") == run_fixture_git(repo, "rev-parse", "HEAD"),
           "the clone has no remote and stands at the head")
    file = improve.derive_state_file(repo, "tOne")
    expect(file == repo / ".git/gov/improve/tOne.json" and json.loads(file.read_text(encoding="utf-8")) == {
        **improve.EMPTY_STATE, "start": run_fixture_git(repo, "rev-parse", "HEAD")}, "a fresh state lies under the common git folder", file)
    expect(not (got["work"] / "state.json").exists(), "and none beside the clone")
    run_fixture_git(repo, "worktree", "add", "-q", "--detach", str(repo.parent / "t"))
    other = improve.derive_state_file(repo.parent / "t", "tOne")
    expect(other == file, "a second worktree has the same state", other)
    spec = improve.read_specs(repo, BUILD)[unit]
    expect((spec["node"], spec["order"], spec["status"]) == ("q", 8, "INPROGRESS"), "the spec's header", spec["line"])
    got = run_step("bare")
    expect("- State: settled\n- Units: none\n" in got["record"] and "the range changed no code file" in got["record"]
           and not (got["work"] / "clone").exists() and got["answers"][1].startswith("improve: done"), "an empty pick settles", got["record"])
    got = FIXTURE["whole merged"] = run_step("merged")
    expect(ROOT + "wait.py" not in got["record"] and ROOT + "list.py" in got["record"], "the merged files are left out", got["record"][:900])

    result = measure.measure_range(got["repo"], got["base"], "HEAD", "aimed", budget=0)
    aimed, plain = (improve.render_task("C:/x", {**result, "order": order}) for order in measure.ORDERS)
    whole = " ".join(aimed.split())
    for words in ("It is a scratch copy. A command grades each commit, and only what it proves is carried to the real branch.",
                  "a gate's rule or its threshold", "Do not edit a file that judges a change:", f"anything under `{improve.KIT_PATH}/`",
                  "A changed or added line that no command reaches", "Below is what a command read about each file:"):
        expect(words in whole, "a new passage of the task", words)
    for words in ("nothing you commit here lands", "a gate or its threshold", "a waiver list or a gate file", "dearest functions"):
        expect(words not in whole, "no old passage of the task", words)
    expect("measure: " in aimed and "measure: " not in plain and "do not time, profile or count" in plain, "the measurements are aimed's")
    expect(aimed.split("Answer with one line")[0] == plain.split("Answer with one line")[0], "one text up to the insert")
    expect(f"`{ROOT}check_rows.py` · `gate`" in aimed and f"`{ROOT}list.py`\n" in aimed, "the gate files are marked", aimed[:900])


def check_landings(expect):
    """The two batches of the case `two`, by the stand-in and by prove.py, and the gate batch that waits for the owner."""
    for case in ("two", "real"):
        got = FIXTURE["whole " + case] = run_step(case)
        repo, units = got["repo"], ["TOOL-tOne-11", "TOOL-tOne-12"]
        expect([files for _, files in got["log"]] == [[ROOT + "list.py"], [ROOT + "check_more.py", ROOT + "check_rows.py"]],
               f"{case}: one commit of ordinary files and one of gate files", got["log"])
        expect(got["record"].count("| kept |") == 4 and got["record"].count("| dropped |") == 1, f"{case}: four kept and one dropped",
               got["record"])
        expect([batch["unit"] for batch in got["batches"]] == units, f"{case}: two units", got["batches"])
        expect([line.split(" · ")[0] for line in got["answers"][2:]] == ["improve: owed", "improve: owed", "improve: done"],
               f"{case}: owed until both units are closed", got["answers"])
        run_fixture_git(repo, "revert", "--no-edit", "HEAD~1")
        expect(run_fixture_git(repo, "diff", "--name-only", "HEAD~3", "HEAD", "--", "*.py") == "", f"{case}: the gate batch is reverted alone")
        for commit, batch in zip(("HEAD~4", "HEAD~2"), got["batches"]):
            shown = run_fixture_git(repo, "show", commit, "--", *batch["files"])
            printed = subprocess.run(["git", "patch-id", "--stable"], input=shown + "\n", capture_output=True, text=True, encoding="utf-8")
            expect(printed.stdout.startswith(batch["patch"]), f"{case}: the criterion's command prints the record's patch id", printed.stdout)
    expect("a planted reason" not in got["record"] and "no command exercises" in got["record"], "real: prove.py graded", got["record"])
    expect(got["printed"][1] == got["printed"][2], "a second settle prints the same lines")

    got = run_step("two", gates="owner")
    asks = (got["repo"] / BUILD / "BACKLOG.md").read_text(encoding="utf-8")
    patch = next((got["repo"] / BUILD / "build").glob("*-improvement-gate.patch"))
    expect([files for _, files in got["log"]] == [[ROOT + "list.py"]], "owner: the ordinary commit lands alone", got["log"])
    expect(asks.count(patch.name) == 1 and asks.count("- TOOL-tOne-") == 1, "owner: one ask names the patch", asks)
    run_fixture_git(got["repo"], "apply", "--index", str(patch))
    expect(run_fixture_git(got["repo"], "diff", "--cached", "--name-only").split() == [ROOT + "check_more.py", ROOT + "check_rows.py"],
           "owner: the patch applies to the branch")
    got = run_step("helper", gates="owner")
    asks = (got["repo"] / BUILD / "BACKLOG.md").read_text(encoding="utf-8")
    patches = [path.name for path in (got["repo"] / BUILD / "build").glob("*-improvement-gate.patch")]
    expect(not got["log"] and len(patches) == 1 and asks.count(patches[0]) == 1, "owner: a module a gate imports waits too",
           got["log"], got["record"][-1500:])
    got = run_step("gates", gates="owner")
    expect(not got["log"] and "reads" not in got["answers"][-1] and got["answers"][-1].startswith("improve: done")
           and improve.read_specs(got["repo"], BUILD)["TOOL-tOne-11"]["status"] == "WONTDO", "owner: gate changes alone retire the unit", got["answers"])


def check_endings(expect):
    """The ways the step ends early, a stopped settling, a refused landing and a drop with nothing to read."""
    for case, kept, words in (("none", 0, "the improver returned no commit"), ("unproven", 0, "no commit was proven and kept"),
                              ("forged", 0, "no commit was proven and kept"),
                              ("conflict", 1, "it does not stand alone"), ("clash", 1, "it conflicts with an earlier commit of its batch"),
                              ("ninth", 8, "past the limit"), ("spent", 1, "not graded: the budget was spent"),
                              ("failed-batch", 1, "the ordinary batch was dropped, a planted reason")):
        got = FIXTURE["whole " + case] = run_step(case, land=False)
        if case == "forged":
            expect(got["graded"] == ["bad lone"], "a commit whose grade the improver wrote is graded", got["graded"])
        expect("- State: settled" in got["record"] and words in got["record"] and got["record"].count("| kept |") == kept,
               f"{case}: the record says what happened", got["record"][-2500:])
        expect(got["record"].count("| kept |") + got["record"].count("| dropped |") == len(EDITS[case]), f"{case}: each commit has its line")
        expect(got["answers"][-1].startswith("improve: done" if not kept else "improve: owed"), f"{case}: what is owed after it", got["answers"])
        retired = improve.read_specs(got["repo"], BUILD)["TOOL-tOne-11"]
        expect(kept or retired["status"] == "WONTDO" and "· retired: memory/" in retired["line"], f"{case}: the unit is retired", retired["line"])
    got = run_step("two", stop=True, land=False)
    expect(got["graded"].count("fewer") == 1 and got["graded"].count("shorter") == 1, "a stopped settling grades nothing twice", got["graded"])
    # the batches' own commits carry the time they were made
    broken, whole = (re.sub(r"\b[0-9a-f]{10}\b", "<sha>", text) for text in (got["record"], got["unbroken"]))
    expect(broken == whole, "and its record is that of an unbroken one", got["record"], got["unbroken"])

    repo, work, unit = got["repo"], got["work"], "TOOL-tOne-11"

    def check_refused(words, name):
        """A landing is refused by a message that names the file, and the index holds what it held."""
        before = run_fixture_git(repo, "diff", "--cached")
        done = subprocess.run([sys.executable, str(prove.KIT / "improve.py"), "settle", "tOne", "--repo", str(repo), "--work", str(work),
                               "--apply", unit], capture_output=True, text=True, encoding="utf-8", timeout=600)
        expect(done.returncode == 2 and words in done.stdout and "--drop <why>" in done.stdout, name, done.stdout, done.stderr[-300:])
        expect(run_fixture_git(repo, "diff", "--cached") == before, f"{name}: nothing is staged")
    (repo / "page.md").write_text("staged\n", encoding="utf-8")
    run_fixture_git(repo, "add", "page.md")
    check_refused("the index holds a change already: page.md", "a landing over a held index")
    run_fixture_git(repo, "reset", "-q", "--hard")
    (repo / ROOT / "list.py").write_text("moved\n", encoding="utf-8")
    check_refused(f"{ROOT}list.py has a change that is not committed", "a landing over an edited file")
    write_commit(repo, "a late change", {})
    check_refused(f"{ROOT}list.py moved on the branch", "a landing over a moved file")

    prove.remove_tree(work)
    for name, slug, words in (("with the clone deleted", "tOne", "Units: TOOL-tOne-11 TOOL-tOne-12"), ("with no record at all", "tNone", "Units: none")):
        done = subprocess.run([sys.executable, str(prove.KIT / "improve.py"), "settle", slug, "--repo", str(repo), "--drop", "a | reason\nof two"],
                              capture_output=True, text=True, encoding="utf-8", timeout=600)
        text = (repo / improve.read_record(repo, f"memory/builds/{slug}")["path"]).read_text(encoding="utf-8")
        expect(done.returncode == 0 and "Outcome: dropped: a | reason of two" in text and words in text and "State: settled" in text,
               f"a drop {name}", done.stdout, text[:600])
    expect({improve.read_specs(repo, BUILD)[name]["status"] for name in (unit, "TOOL-tOne-12")} == {"WONTDO"}, "a drop retires each open unit")
    expect(len(list((repo / BUILD / "build").glob("*-improvement.md"))) == 1, "a build has one record")


def check_refusals(expect):
    """Each refusal of the three verbs, by the words that say why, with the files of the build as they were."""
    got, landed = run_step("open"), FIXTURE.get("whole two") or run_step("two")
    repo, work, away = got["repo"], got["work"], got["work"].parent / "away"
    (away / "clone").mkdir(parents=True)
    before = run_fixture_git(repo, "status", "--porcelain")
    for words, function, args in (
            ("is no build slug", improve.run_open, (repo, "../tOne", "", work)),
            ("is no build folder", improve.run_open, (repo, "tNobody", "", work)),
            ("the range has no start", improve.run_open, (repo, "tNone", "", work)),
            ("exists already and no record names it", improve.run_open, (repo, "tNone", got["base"], away)),
            ("no record of the step stands", improve.run_settle, (repo, "tNone", work)),
            ("there is no clone at", improve.run_settle, (repo, "tOne", away)),
            ("gives TOOL-tOne-11 a batch", improve.run_apply, (repo, "tOne", work, "TOOL-tOne-11")),
            ("TOOL-tOne-11 reads CLOSED", improve.run_apply, (landed["repo"], "tOne", landed["work"], "TOOL-tOne-11")),
            ("--drop needs a reason", improve.run_drop, (repo, "tOne", work, " ")),
            ("is CLOSED, so its batch has landed", improve.run_drop, (landed["repo"], "tOne", work, "late"))):
        said = read_refusal(function, *args)
        expect(words in said, f"a refusal: {words}", said)
    (work / "clone" / "page.md").write_text("half an edit\n", encoding="utf-8")
    run_fixture_git(work / "clone", "checkout", "-q", "--orphan", "aside")
    run_fixture_git(work / "clone", "commit", "-qam", "aside")
    said = read_refusal(improve.run_settle, repo, "tOne", work)
    expect("does not descend from the record's start" in said, "a refusal: a clone moved off its start", said)
    expect(run_fixture_git(repo, "status", "--porcelain") == before, "no refusal wrote into the build")


def check_applies(expect):
    """What `--apply` asks before it stages: an open unit, the policy of this moment and the batch below; and what a drop leaves."""
    first, second, policy = "TOOL-tOne-11", "TOOL-tOne-12", "improve.gates reads owner now"

    def check_refused(got, unit, name, *words):
        """An apply refuses with these words, and nothing is staged."""
        said = read_refusal(improve.run_apply, got["repo"], "tOne", got["work"], unit)
        expect(all(word in said for word in words), f"an apply {name} is refused", said)
        staged = run_fixture_git(got["repo"], "diff", "--cached", "--name-only")
        expect(not staged, f"an apply {name} stages nothing", staged)

    def read_ends(got):
        """The unit and the last cell of each row of the record's batches."""
        text = (got["repo"] / improve.read_record(got["repo"], BUILD)["path"]).read_text(encoding="utf-8")
        rows = [line[2:-2].split(" | ") for line in text.splitlines() if line.startswith(("| ordinary |", "| gate |"))]
        return [(row[1], row[-1]) for row in rows], text

    got = run_step("two", land=False)
    repo = got["repo"]
    below = f"the ordinary batch of {first} does not stand on the branch as it was graded: {ROOT}list.py"
    check_refused(got, second, "of the second unit first", below)
    run_fixture_git(repo, "commit", "-qm", improve.run_apply(repo, "tOne", got["work"], first)[3])
    run_fixture_git(repo, "revert", "--no-edit", "HEAD")
    check_refused(got, second, "over a reverted ordinary batch", below)
    run_fixture_git(repo, "revert", "--no-edit", "HEAD")
    write_status(repo, first, "CLOSED")
    write_owner_policy(repo)
    check_refused(got, second, "of a gate batch the owner has taken back", policy, f"{second} waits for the owner: {BUILD}/build/", " · ask TOOL-tOne-")
    check_refused(got, second, "of it once more", f"gives {second} a batch")
    asks, (ends, text) = (repo / BUILD / "BACKLOG.md").read_text(encoding="utf-8"), read_ends(got)
    patch = next((repo / BUILD / "build").glob("*-improvement-gate.patch"))
    expect(asks.count("- TOOL-tOne-") == 1 and asks.count(patch.name) == 1 and "graded on top of the ordinary batch" in asks,
           "one ask names the patch and what it stands on", asks)
    expect(ends[0][0] == first and ends[1][0] == "none" and ends[1][1].startswith("waits for the owner: ")
           and "; the gate batch waits for the owner · PINNED on " in text, "the record says where the gate batch went", ends, text[:900])
    lines = improve.run_settle(repo, "tOne", got["work"])
    expect(improve.read_specs(repo, BUILD)[second]["status"] == "WONTDO" and f"--act retire --item {second} " in lines[-1],
           "its unit is retired, and settle prints the line that says so", lines)
    said = improve.derive_answer(repo, "tOne", got["base"], "default-branch")
    expect(said[0] == 0 and said[1].startswith("improve: done"), "and the step is done", said)
    run_fixture_git(repo, "apply", "--index", str(patch))

    measure_real = improve.measure_batches

    def measure_late(clone, work, *args):
        """The batches graded, and the owner's policy landed while that ran."""
        batches = measure_real(clone, work, *args)
        write_owner_policy(work.parent / "r")
        return batches
    with mock.patch.object(improve, "measure_batches", measure_late):
        got = run_step("two", land=False)
    asks, (ends, text) = (got["repo"] / BUILD / "BACKLOG.md").read_text(encoding="utf-8"), read_ends(got)
    expect([unit for unit, _ in ends] == [first, "none"] and asks.count("-improvement-gate.patch") == 1,
           "a policy that lands during the grading counts", ends, asks)

    got = run_step("two", land=False)
    check_refused({**got, "work": got["work"].parent / "away"}, first, "with no clone", "there is no clone at")
    spec = improve.read_specs(got["repo"], BUILD)[first]
    file = got["repo"] / spec["path"]
    for name in ("deleted", "unreadable"):
        file.unlink() if name == "deleted" else file.write_text(
            spec["text"].replace("**Status:** ", "**State:** ", 1), encoding="utf-8", newline="\n")
        check_refused(got, first, f"with its spec {name}", f"{first} reads no spec")
        file.write_text(spec["text"], encoding="utf-8", newline="\n")
    file = improve.derive_state_file(got["repo"], "tOne")
    held = file.read_bytes()
    file.unlink()
    check_refused(got, first, "with no state", "tOne.json holds no graded batch")
    file.write_bytes(held)
    improve.run_drop(got["repo"], "tOne", got["work"], "a | probe")
    for unit in (first, second):
        check_refused(got, unit, f"of {unit} after a drop", f"{unit} reads WONTDO")
    ends, text = read_ends(got)
    expect(ends == [(unit, r"dropped: a \| probe") for unit in (first, second)], "the record says that each batch was dropped", ends)

    for closed, name, was, becomes in ((False, "its spec deleted", None, None), (False, "a status that does not read", "**Status:** ", "**State:** "),
                                       (True, "one unit landed and its spec deleted", None, None)):
        got = run_step("two", land=False)
        repo, kept, gone = got["repo"], *((first, second) if closed else (second, first))
        if closed:
            write_status(repo, first, "CLOSED")
        spec = improve.read_specs(repo, BUILD)[gone]
        file = repo / spec["path"]
        file.unlink() if was is None else file.write_text(spec["text"].replace(was, becomes, 1), encoding="utf-8", newline="\n")
        improve.run_drop(repo, "tOne", got["work"], "a probe")
        said, record = improve.derive_answer(repo, "tOne", got["base"], "default-branch"), improve.read_record(repo, BUILD)
        expect(said[0] == 0 and said[1].startswith("improve: done") and record["Units"] == kept, f"a drop with {name} ends the step", said, record["Units"])
        file.write_text(spec["text"], encoding="utf-8", newline="\n")
        check_refused(got, gone, f"after a drop with {name}, the spec back", f"gives {gone} a batch")
        expect("--apply" not in " ".join(improve.run_settle(repo, "tOne", got["work"])), f"and settle offers no landing with {name}")
    check_drops(expect)


def check_drops(expect):
    """A drop while a batch is staged or stands on the branch, after each way out, and beside a batch that landed."""
    first, second, dropped = "TOOL-tOne-11", "TOOL-tOne-12", "dropped: a probe"

    def read_state(repo):
        """The record and the specs of the build, by their bytes."""
        return {path.name: path.read_bytes() for name in ("build", "spec") for path in (repo / BUILD / name).iterdir()}

    def check_refused(got, name, *words):
        """A drop refuses with these words and writes nothing."""
        before = read_state(got["repo"])
        said = read_refusal(improve.run_drop, got["repo"], "tOne", got["work"], "a probe")
        expect(all(word in said for word in words), f"a drop {name} is refused", said)
        expect(read_state(got["repo"]) == before, f"a drop {name} writes nothing")
        return said

    def check_staged(got, name):
        """A drop over one staged file refuses, and the command it prints keeps the bytes of the working tree."""
        file, command = got["repo"] / ROOT / "list.py", ["restore", "--staged", "--", ROOT + "list.py"]
        held = file.read_bytes()
        said = check_refused(got, name, f"{ROOT}list.py of the batch of {first} holds a staged change", f"git {' '.join(command)},")
        run_fixture_git(got["repo"], *command)
        expect("--worktree" not in said and file.read_bytes() == held, f"the way out of a drop {name} loses no edit", said)

    def check_dropped(got, name, ends):
        """A drop ends the step, and the record's rows say what became of each batch."""
        improve.run_drop(got["repo"], "tOne", got["work"], "a probe")
        rows = [line[2:-2].split(" | ") for line in read_state(got["repo"])[pathlib.Path(improve.read_record(
            got["repo"], BUILD)["path"]).name].decode("utf-8").splitlines() if line.startswith(("| ordinary |", "| gate |"))]
        said = improve.derive_answer(got["repo"], "tOne", got["base"], "default-branch")
        expect([row[-1] for row in rows] == ends and said[1].startswith("improve: done"), f"a drop {name} ends the step", rows, said)

    got = run_step("two", land=False)
    improve.run_apply(got["repo"], "tOne", got["work"], first)
    check_staged(got, "of a staged batch")
    check_dropped(got, "after the command", [dropped, dropped])
    got = run_step("two", land=False)
    (got["repo"] / ROOT / "list.py").write_text("an edit of the owner\n", encoding="utf-8")
    run_fixture_git(got["repo"], "add", "-A")
    check_staged(got, "over a staged edit that is no batch")
    check_dropped(got, "beside an edit that is no batch", [dropped, dropped])

    got = run_step("two", land=False)
    improve.run_apply(got["repo"], "tOne", got["work"], first)
    file = got["repo"] / ROOT / "list.py"
    file.write_text(file.read_text(encoding="utf-8") + "# later\n", encoding="utf-8", newline="\n")
    said = check_refused(got, "over a later edit of a staged batch", f"{ROOT}list.py of the batch of {first} holds a staged change",
                         f"and {ROOT}list.py a later one: commit them, or sort them out by hand")
    expect("git restore" not in said and "--worktree" not in said, "and prints no command", said)

    got = run_step("two", land=False)
    repo = got["repo"]
    path, spaced = improve.read_record(repo, BUILD)["path"], "a page.md"
    (repo / path).write_text((repo / path).read_text(encoding="utf-8").replace(f"{ROOT}list.py |", f"{spaced} |"), encoding="utf-8",
                             newline="\n")
    (repo / spaced).write_text("a page\n", encoding="utf-8")
    run_fixture_git(repo, "add", spaced)
    check_refused(got, "of a path with a space", f"git restore --staged -- '{spaced}',")

    got = run_step("two", land=False)
    repo = got["repo"]
    run_fixture_git(repo, "commit", "-qm", improve.run_apply(repo, "tOne", got["work"], first)[3])
    landed, run_git = run_fixture_git(repo, "rev-parse", "HEAD"), prove.run_git

    def run_failing(repo, *args, **more):
        """git, with every `show` past its limit."""
        if args[0] == "show":
            raise prove.Refused("git show ran past a planted limit")
        return run_git(repo, *args, **more)
    with mock.patch.object(prove, "run_git", run_failing):
        check_refused(got, "of a landed batch that git cannot show", "git show ran past a planted limit")
    write_commit(repo, "a late change", {ROOT + "list.py": (repo / ROOT / "list.py").read_text(encoding="utf-8") + "# late\n"})
    check_refused(got, "of a batch on the branch", f"the batch of {first} has landed in {landed[:10]}", "set its spec to CLOSED",
                  "revert that commit")
    run_fixture_git(repo, "revert", "--no-edit", landed)
    check_dropped(got, "after the revert", [dropped, dropped])

    got = run_step("two", land=False)
    repo = got["repo"]
    run_fixture_git(repo, "commit", "-qm", improve.run_apply(repo, "tOne", got["work"], first)[3])
    write_status(repo, first, "CLOSED")
    check_dropped(got, "beside a landed batch", ["a commit of its own on the branch", dropped])
    expect(improve.read_specs(repo, BUILD)[second]["status"] == "WONTDO", "and retires the other unit alone")


def check_session(expect):
    """What the agent ledger gives for the improver, the row of another unit with a longer number apart."""
    with build_scratch_dir() as made:
        folder = pathlib.Path(made)
        (folder / "b/build").mkdir(parents=True)
        rows = [f"- agent — gov-builder · effort high · TOOL-tOne-{n} · writes product · run {run}\n" for n, run in ((1, "a"), (10, "b"), (1, "c"))]
        rows += [f"- returned — gov-builder · committed 00 · {spent} · {tokens}k out · run {run}\n"
                 for spent, tokens, run in (("9m1s", 1, "a"), ("1h02m", 20.5, "b"), ("45m00s", 3, "c"))]
        (folder / "b/build/2026-01-02-build-TOOL-tOne-1-agent-ledger.md").write_text("".join(rows), encoding="utf-8")
        for unit, words in (("TOOL-tOne-1", "time 45m00s · output tokens 3k · inside"), ("TOOL-tOne-10", "time 1h02m · output tokens 20.5k · it passed"),
                            ("TOOL-tOne-2", "not read: the agent ledger has no gov-builder row")):
            expect(improve.read_session(folder, "b", unit).startswith(words), f"the session of {unit}", improve.read_session(folder, "b", unit))


def check_step_breaks(expect):
    """Run a case under each stand-in; the outcome its row reads has to move."""
    for function, _, case, read_outcome in STEP_BREAKS:
        held = read_outcome(FIXTURE.get("whole " + case) or run_step(case, land=False))
        moved = read_outcome(run_step(case, broken=function, land=False))
        expect(moved != held, f"the step `{case}`: the outcome moves when {function} is broken", moved)


def main():
    """Run every part, print one line per failure and the totals; return 0 when nothing failed."""
    counted = {"passed": 0, "failed": 0}

    def add_result(holds, name, *shown):
        """Count one assertion, and print it where it does not hold."""
        counted["passed" if holds else "failed"] += 1
        if not holds:
            print(f"improve: FAILED · {name} · {' · '.join(map(str, shown))}", flush=True)
    for part in (check_plants, check_rules, check_breaks, check_command_line, check_runs, check_ranges, check_range_breaks, check_range_command,
                 check_answers, check_openings, check_landings, check_endings, check_refusals, check_applies, check_session,
                 check_step_breaks):
        part(add_result)
    print(f"improve: {counted['passed']} passed, {counted['failed']} failed · {len(PLANTS)} plants · {len(RANGES)} ranges · "
          f"{len(EDITS)} improvers · {len(BREAKS) + len(RANGE_BREAKS) + len(STEP_BREAKS)} broken rules")
    return 1 if counted["failed"] else 0


if __name__ == "__main__":
    check_suite_grant(os.path.basename(sys.argv[0]), "the improve selftest leg")
    os.environ.pop("CLAUDECODE", None)
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main())
