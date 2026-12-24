#!/usr/bin/env python3
"""leak_shapes.py — every way gov-launched work leaks a process, run live and counted by the kernel.

gov:kit process-monitor@0.31

Contract: memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-1.md

    python <this kit>/leak_shapes.py --check                 # the leg: all of the modes below
    python <this kit>/leak_shapes.py --list                  # one TAB line per shape
    python <this kit>/leak_shapes.py --scan [<repository>]   # gov's own scripts against the catalogue
    python <this kit>/leak_shapes.py --shape <name>... [--no-cleanup]
    python <this kit>/leak_shapes.py --case <name>...        # the safety cases, each with its break
    python <this kit>/leak_shapes.py --truth                 # the counts add up, and a failed read says so

EXIT 0 every row of this host holds · 1 a red row, named · 2 something was not exercised, named.

THE CATALOGUE IS DATA: `SHAPES` holds one row per leak shape, `CASES` one per protected process and the
one exact edit that must turn it red. A shape runs under a fake owner inside an ORACLE, ends the way its
row says, and passes when the oracle counts no member past the declared bound. A shape that leaks
nothing where its row says it leaks is red, so a fixture that starts nothing cannot pass.

THE ORACLE SHARES NO CODE WITH WHAT IT GRADES. On Windows it is one kill-on-close job object per row,
whose member list the kernel holds; on Linux it is a subreaper per row and a walk of `PPid`. It reads no
environment variable, no file of the registry and nothing of `owner.py` or `tether.py`. A watcher joins
the same job and a second one nested in it, so what the watcher starts for its own reads is no member.

CONTAINMENT. Each row runs in a worker process that holds the only handle of its job. A worker whose
standard input ends closes its oracle and exits, so a killed runner leaves nothing. Nothing is ended by
name, by a pid this run does not hold, or by a tree walk of another program. On POSIX a worker ended by
SIGKILL leaves its fixture alive, which is the one case not contained.

WHAT THE SCAN DOES NOT SEE: a command built at run time, shell text held in a Python or JavaScript
string, quoting carried across lines, a construct outside `CONSTRUCTS`, and whether a covered construct
is used safely. The bound is the live run's; the scan only asks that a shape exists. A construct no row
claims is red at its first use.

LIMITS. The POSIX half was written where no POSIX host ran it. A read that is blind twice is reported as
not exercised and never as a verdict. A member whose environment no reader could take is
read again, twice a tick apart, before its verdict is judged, and one still unread reds. A member that
ended during the Windows read, which a later read lacked and the job no longer lists, is left out; the
POSIX read keeps such a member unread. A member the job still lists that no read judged answers
UNJUDGED, which reds.
"""
import argparse
import ast
import atexit
import collections
import concurrent.futures
import contextlib
import ctypes
import json
import os
import pathlib
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import types
import uuid

KIT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KIT)

import owner  # noqa: E402
import tether  # noqa: E402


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


# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir


NT = os.name == "nt"
SCRUBBED = ("CLAUDE", "GIT_", "GATE_", "GOV_", "PROCMON_")
KEPT_NAMES = ("GOV_BASH", "GOV_PYTHON")
SETUP_AT_ONCE = 8
# Workers alive at once, three a core and twelve at most: every shape together starved the Git Bash reads
# past their bound, so members it should have ended read as survivors (TOOL-cFencedWalk-10). Three a core
# alone is hardly a limit on a 16-core node, where it lets 48 of the host's 51 rows run at once.
LIVE_AT_ONCE = min(12, 3 * (os.cpu_count() or 4))
# Run one at a time once the pool is done. A `timeout` ends a native program through Git Bash's own
# getprocaddr64.exe, and on a loaded host its parent can end first and leave that helper suspended for good:
# a leak of Git Bash's, not of the shape. WHAT THIS DOES NOT CHECK: that leak, which a loaded host still makes.
RUN_ALONE = ("timeout-native-grandchild", "timeout-native-spawns-native")
SETTLE_BOUND_S = 30
SETTLE_TICK_S = 0.5
SHELL_STEMS = ("bash", "sh")
CALL_BOUND_S = 60
READY_BOUND_S = 60
TETHER_BOUND_S = 150
RUN_WALL_S = 540


class RowRed(Exception):
    """The row failed."""


class RowSkipped(Exception):
    """The row could not be exercised, which is never coverage."""


class RunAborted(Exception):
    """A fixture's sweep named a process that is no fixture's. Nothing more may run."""


# ------------------------------------------------------------------ the catalogue

Shape = collections.namedtuple(
    "Shape", "name command ends leaks alive verdict refused constructs hosts bound cause")

LIVE, LEFTOVER, KEPT = owner.LIVE, owner.LEFTOVER, owner.KEPT
BOTH = ("windows", "posix")
SLEEPER = "import time;time.sleep(300)"
NATIVE = '"@PY@" -c "%s"' % SLEEPER
NESTED = "bash -c 'bash -c \"sleep 300; true\"; true'; true"
PY_CHILD = "import subprocess,sys;subprocess.run([sys.executable,'-c','%s'])" % SLEEPER
# The breakaway flag where the job admits it, and none where it does not, as tether.py starts a watcher.
DETACHED = """
import subprocess, sys
argv = [sys.executable, "-c", "%s"]
keys = {"stdin": -3, "stdout": -3, "stderr": -3}
flags = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
try:
    subprocess.Popen(argv, creationflags=flags | subprocess.CREATE_BREAKAWAY_FROM_JOB, **keys)
except PermissionError:
    subprocess.Popen(argv, creationflags=flags, **keys)
""" % SLEEPER
NEW_SESSION = ("import subprocess,sys;subprocess.Popen([sys.executable,'-c','%s'],stdin=-3,stdout=-3,"
               "stderr=-3,start_new_session=True)" % SLEEPER)
NODE_DETACHED = ("require('child_process').spawn(process.execPath,['-e','setTimeout(()=>{},300000)'],"
                 "{detached:true,stdio:'ignore'}).unref()")
START_PROCESS = ("Start-Process -WindowStyle Hidden -FilePath '@PY@' "
                 "-ArgumentList '-c','__import__(''time'').sleep(300)'")
# A declared launcher, as gov's lander and hook declare themselves, with a pool of native children.
LAUNCHER = """
import os, subprocess, sys, time
tether, root, kind, how = sys.argv[1:5]
chain = ""
if tether:
    chain = subprocess.run([sys.executable, tether, "register", "--launcher", kind, "--pid", str(os.getpid()),
                            "--root", root] + (["--detached"] if how == "detached" else []),
                           capture_output=True, text=True, encoding="utf-8").stdout.strip()
env = dict(os.environ, PROCMON_OWNERS=chain) if chain else dict(os.environ)
kid = "import time;time.sleep(300)"
deep = "import subprocess,sys,time;subprocess.Popen([sys.executable,'-c','%s']);time.sleep(300)" % kid
pool = [subprocess.Popen([sys.executable, "-c", deep if how == "wall" else kid], env=env, stdin=-3)
        for _ in range(3)]
print("chain", chain, flush=True)
if how == "wall":
    time.sleep(4)
    for one in pool:
        one.kill()
    sys.exit(0)
time.sleep(300)
"""


def build_launcher(kind, how):
    """The argv of a declared launcher; the worker fills the names in."""
    return ("@PY@", "-c", "@LAUNCHER@", "@TETHER@", "@ROOT@", kind, how)


def build_shape(name, command, ends, leaks, cause, alive=None, refused="", constructs=(), hosts=BOTH, bound=""):
    verdict = LEFTOVER if leaks else ""
    if alive is None:
        alive = verdict if ends in ("exit", "hang-stop", "stop", "kill-shell") else ""
    return Shape(name, command, ends, leaks, alive, verdict, refused, constructs, hosts, bound, cause)


SHAPES = (
    build_shape("procsub-wait-loop", "for i in {1..20}; do read -t 0.2 < <(tail -f /dev/null); done", "exit",
                True, "a process substitution is not waited for, and its tail has no end", refused="R1",
                constructs=("procsub",)),
    build_shape("amp-msys", "sleep 300 & echo ok", "exit", True,
                "the shell exits without its background child", constructs=("amp",)),
    build_shape("amp-msys-redir", "sleep 300 >/dev/null 2>&1 </dev/null & echo ok", "exit", True,
                "a background child that holds no stream outlives its shell", constructs=("amp",)),
    build_shape("amp-native", NATIVE + " >/dev/null 2>&1 & echo ok", "exit", True,
                "a native background child gets no signal from a Git Bash shell", constructs=("amp",)),
    build_shape("pipe-reader-exits", "tail -f /dev/null | head -c 0", "hang-stop", True,
                "a writer that never writes is not told its reader has gone", refused="R2"),
    build_shape("pipe-grep-m1", "echo hit > f.txt; tail -f f.txt | grep -m1 hit", "hang-stop", True,
                "the reader met its condition and the tail waits for a write that does not come",
                refused="R2"),
    build_shape("timeout-msys-tree", "timeout 2 bash -c 'sleep 300 & sleep 300'", "exit", False,
                "a timeout ends the process group it started", constructs=("timeout",)),
    build_shape("timeout-native-grandchild", "timeout 2 bash -c '" + NATIVE + "; true'", "exit", False,
                "a timeout reaches a native child of its own shell", constructs=("timeout",)),
    build_shape("timeout-native-spawns-native", 'timeout 2 "@PY@" -c "%s"' % PY_CHILD, "exit", False,
                "a timeout reaches the native child of a native child", constructs=("timeout",)),
    build_shape("stop-native-child", NATIVE, "stop", False, "the stop's walk reaches a direct native child"),
    # `sleep 5`: a held read is two reads a tick apart, and a loaded host takes longer than `sleep 1` lives.
    build_shape("monitor-until-loop", "until [ -e /nonexistent ]; do sleep 5; done", "stop", False,
                "the stop's walk reaches a loop shell and the sleep it is in"),
    build_shape("stop-bash-native-grandchild", "bash -c '" + NATIVE + "; true'; true", "stop", True,
                "a Git Bash child's Windows parent has ended, so the stop's walk loses its tree"),
    build_shape("stop-bash-msys-grandchild", NESTED, "stop", True,
                "a Git Bash grandchild has no live Windows parent for the stop's walk to follow"),
    build_shape("stop-script-bg", "for i in 1 2 3; do sleep 300 & done; wait", "stop", True,
                "a script's background children are out of reach of the stop's walk", constructs=("amp",)),
    build_shape("monitor-pipeline", "touch f.txt; tail -f f.txt | grep --line-buffered x", "stop", True,
                "the members of a pipeline are out of reach of the stop's walk", refused="R2"),
    build_shape("kill-shell-only", NESTED, "kill-shell", True, "only the call's session leader was ended"),
    build_shape("disown", "sleep 300 >/dev/null 2>&1 & disown; echo ok", "exit", True,
                "a disowned job gets no hangup from its shell", constructs=("amp", "disown")),
    build_shape("coproc", "coproc tail -f /dev/null; echo ok", "exit", True,
                "a coprocess is not ended with its shell", refused="R2", constructs=("coproc",)),
    build_shape("nohup", "nohup sleep 300 >/dev/null 2>&1 & echo ok", "kill-owner", True,
                "declared detachment outlives the call, and then its session", alive=KEPT,
                constructs=("amp", "nohup")),
    build_shape("nohup-native", "nohup " + NATIVE + " >/dev/null 2>&1 & echo ok", "kill-owner", True,
                "declared detachment of a native child outlives the call, and then its session", alive=KEPT,
                constructs=("amp", "nohup")),
    build_shape("setsid", "setsid sleep 300 >/dev/null 2>&1 & echo ok", "kill-owner", True,
                "a process that leads its own session outlives the one that started it", alive=LIVE,
                constructs=("amp", "setsid"), hosts=("posix",)),
    build_shape("session-killed-mid-call", "bash -c 'sleep 300; true' ; true", "kill-owner", True,
                "a killed session ends none of its call's processes"),
    build_shape("session-killed-bg-native", NATIVE, "kill-owner", True,
                "a killed session ends none of its native children"),
    build_shape("wait-replacement", ("@PY@", "@KIT@/wait.py", "--bound", "2", "--exists", "never.txt"), "exit",
                False, "one process that ends at its bound leaves nothing"),
    build_shape("session-closed", NATIVE + " >/dev/null 2>&1 & echo ok", "owner-exits", True,
                "a session that closes by itself ends nothing it left in the background"),
    build_shape("watcher-killed", NATIVE, "kill-owner", True,
                "a killed session whose own watcher was killed first has no cleanup of its own"),
    build_shape("agent-call-stopped", NESTED, "stop", True,
                "a stopped call of a session with an older live call leaves its tree behind"),
    build_shape("bar-stopped", build_launcher("pre-push", "plain"), "kill-launcher", True,
                "a killed gate runner leaves its pool"),
    build_shape("bar-wall", build_launcher("pre-push", "wall"), "exit", True,
                "a runner that ends its direct children leaves their children"),
    build_shape("lander-stopped", build_launcher("push-main", "plain"), "kill-launcher", True,
                "a killed lander leaves its pool while its session lives on"),
    build_shape("post-merge-detached", build_launcher("post-merge", "detached"), "kill-launcher", True,
                "a declared detached launcher outlives its session, and its pool outlives it", alive=LIVE),
    build_shape("native-detached", ("@PY@", "-c", DETACHED), "exit", True,
                "a detached child in its own process group has no console and no parent to end it",
                constructs=("py-detached", "py-breakaway"), hosts=("windows",)),
    build_shape("native-new-session", ("@PY@", "-c", NEW_SESSION), "exit", True,
                "a child that leads its own session is out of its caller's process group",
                constructs=("py-new-session",), hosts=("posix",)),
    build_shape("node-detached", ("@NODE@", "-e", NODE_DETACHED), "exit", True,
                "an unreferenced detached child outlives the node that started it",
                constructs=("js-detached",)),
    build_shape("start-process", ("@POWERSHELL@", "-NoProfile", "-Command", START_PROCESS), "exit", True,
                "Start-Process starts a child nothing waits for", constructs=("start-process",),
                hosts=("windows",)),
)

# The scan's closed vocabulary: word -> (source kind, what it is). A word no row claims is red at its
# first use. A shell word is matched where quoted text is blanked; `start-process` is PowerShell's and
# lives inside quotes alone, so it is matched in the whole code half.
CONSTRUCTS = {
    "amp": ("sh", r"(?<![&|<>;])&(?![&>])(?=\s*(?:$|[;)#}]|\w))"),
    "procsub": ("sh", r"[<>]\("),
    "coproc": ("sh", r"\bcoproc\b"),
    "nohup": ("sh", r"\bnohup\b"),
    "setsid": ("sh", r"\bsetsid\b"),
    "disown": ("sh", r"\bdisown\b"),
    "timeout": ("sh", r"(?<![\w-])timeout(?![\w-])"),
    "start-process": ("code", r"(?i)\bStart-Process\b"),
    "py-new-session": ("py", ("start_new_session",)),
    "py-detached": ("py", ("DETACHED_PROCESS", "CREATE_NEW_PROCESS_GROUP")),
    "py-breakaway": ("py", ("CREATE_BREAKAWAY_FROM_JOB",)),
    "js-detached": ("js", r"\bdetached\s*:\s*true\b"),
    "cmd-start": ("sh", r"(?i)(?<![\w-])cmd(?:\.exe)?\s+(?:/+\w+\s+)*/+[ck]\s+start\b"),
    "schtasks-create": ("sh", r"(?i)\bschtasks(?:\.exe)?\b.*\s/+create\b"),
    "systemd-run": ("sh", r"(?<![\w-])systemd-run(?![\w-])"),
    "tmux-screen": ("sh", r"(?:^|[;&|(]|\b(?:then|do|else|exec)\s)\s*(?:tmux|screen)(?=\s+-|\s+new|\s*$)"),
    "py-fork": ("py", ()),
}

Case = collections.namedtuple("Case", "name protects guard file old new hosts")
PAIR = ('pair = [r for r in sessions if r["session"] == ident["session"]\n'
        '                and r["owner_pid"] == ident["owner_pid"]]')
NO_EVIDENCE = 'if ident["session"] is None and ident["owner_pid"] is None:\n            return None, False'
CASES = (
    Case("sibling-session", "the tree of a second registered live session of the same repository",
         "the ALIVE answer of derive_owner_state", "owner.py",
         'return ALIVE if row["start"] == start else GONE', "return GONE", BOTH),
    Case("live-background-call", "a background call of the live owner, cut off from its shell", "rule 7, sid_alive",
         "owner.py", 'if at == ALIVE and ident["sid_alive"]: return LIVE', "if False: return LIVE", BOTH),
    Case("owner-alive", "a call in progress, with a native grandchild", "the owner state the row reads",
         "owner.py", 'at = derive_owner_state(table, record["owner_pid"], record["owner_start"]) if record else None',
         "at = GONE if record else None", BOTH),
    Case("older-live-call", "a cut-off process an older live call could own", "rule 7, UNSURE", "owner.py",
         "if rival is not None: return UNSURE", "if False: return UNSURE", BOTH),
    Case("other-repository", "a process with the ended owner's identity standing in another repository", "rule 5",
         "owner.py", "return (bool(there) and os.path.normcase(os.path.normpath(there)) != common) \\",
         "return False \\", BOTH),
    Case("unregistered-session", "a process carrying a session id this registry does not hold",
         "the pair join of derive_record", "owner.py", PAIR, "pair = list(sessions)", BOTH),
    Case("outside-roots", "a process with no gov evidence, standing outside every declared root",
         "the no-evidence answer of derive_record", "owner.py", NO_EVIDENCE,
         NO_EVIDENCE.replace("return None, False",
                             'return max(sessions, key=lambda r: r["owner_start"], default=None), False'), BOTH),
    Case("graphical-program", "pythonw.exe beside the interpreter, with the ended owner's identity", "rule 5",
         "owner.py", 'or idents[pid]["gui"] or', "or", ("windows",)),
    Case("kept-name", "a process whose image PROCMON_KEEP names", "rule 5", "owner.py",
         'or table[pid]["image"].lower() in keep', "or False", BOTH),
    Case("nohup-live-session", "a nohup child while its session lives", "rule 7, SIGHUP ignored", "owner.py",
         'return bool(idents[pid]["sighup_ignored"]) \\', "return False \\", BOTH),
    Case("listener", "a cut-off process listening on a loopback socket while its session lives",
         "rule 7, the socket", "owner.py", 'or any(idents[p]["listens"] for p in (pid, *scan_kin(pid, kids)))',
         "or False", BOTH),
    Case("kept-descendant", "a KEPT process under a LEFTOVER parent", "the join rule after rule 8", "owner.py",
         "elif check_protected_row(kid) or check_elsewhere(kid):", "elif False:", BOTH),
    Case("reused-owner-pid", "the process now holding a registered pid with another creation time, and its tree",
         "the choice of a record by creation time", "owner.py",
         'return max(mine, key=lambda r: r["owner_start"]), False',
         'return min(mine, key=lambda r: r["owner_start"]), False', BOTH),
    Case("reused-target-pid", "a live process whose recorded start differs from its real one",
         "both reads of the creation time through one handle, in run_end", "tether.py",
         "return owner.read_start(self.handle)" if NT
         else 'return (owner.read_posix_stat("/proc", self.pid) or {}).get("start")',
         'return __import__("unittest.mock").mock.ANY', BOTH),
)
# The cases whose protected process belongs to a live session of its own. All but two of them sweep with
# that session's id.
LIVE_CASES = ("sibling-session", "live-background-call", "owner-alive", "older-live-call",
              "nohup-live-session", "listener", "reused-owner-pid")
UNNAMED_CASES = ("sibling-session", "reused-owner-pid")
TRUTHS = {"planted-counts": BOTH, "blind-source": ("windows",), "conf-unreadable": BOTH,
          "heartbeat-missing": BOTH}

# ------------------------------------------------------------------ the fixture programs

GATE = "import os, sys\nprint(os.getpid(), flush=True)\nsys.stdin.readline()\n"
MODULE = "import runpy\nsys.argv = sys.argv[1:]\nrunpy.run_path(sys.argv[0], run_name='__main__')\n"
# The kit's process table, limited to the pids handed in and this process. It goes before another source.
MEMBERS_ONLY = """
kit, inside = sys.argv[1], {os.getpid(), *map(int, filter(None, sys.argv[2].split(",")))}
sys.path.insert(0, kit)
import owner
whole = owner.read_process_table
owner.read_process_table = lambda *a, **k: [r for r in whole(*a, **k) if r["winpid"] in inside]
del sys.argv[1:3]
"""
# After MEMBERS_ONLY: the kit's reading of every row it was left, winpid to image, verdict, reason, source.
READING = """
import json, tether
common, root = sys.argv[1:3]
rows = owner.read_process_table()
idents, blind = owner.read_identities(rows)
verdicts = owner.derive_ownership(rows, idents, owner.read_registry(common), {
    "common_dir": common, "keep": tether.read_owner_conf(root)["keep"], "self": os.getpid()}, blind)
print(json.dumps({r["winpid"]: [r["image"], *verdicts.get(r["winpid"], ("no verdict", None, "no read"))[::2],
                                (idents.get(r["winpid"]) or {}).get("source", "none")] for r in rows}))
"""
OWNER = """
import json, subprocess
held = []
for line in iter(sys.stdin.readline, ""):
    ask = json.loads(line)
    if ask.get("quit"):
        break
    if "wait" in ask:
        try:
            print(json.dumps(held[ask["wait"]].wait(ask["bound"])), flush=True)
        except subprocess.TimeoutExpired:
            print('"running"', flush=True)
        continue
    env = dict(os.environ, CLAUDE_CODE_SESSION_ID=ask["session"], CLAUDE_PID=str(os.getpid()))
    out = open(ask["out"], "ab")
    held.append(subprocess.Popen(ask["argv"], env=env, cwd=ask["cwd"], stdin=subprocess.DEVNULL, stdout=out,
                                 stderr=out, start_new_session=os.name != "nt"))
    print(held[-1].pid, flush=True)
"""
PLANTER = """
import json, subprocess
ask = json.loads(sys.argv[1])
env = dict(os.environ, **ask["env"])
print(subprocess.Popen(ask["argv"], env=env, cwd=ask["cwd"], stdin=-3, stdout=-3, stderr=-3).pid, flush=True)
"""
# A native process that starts another standing elsewhere, with no owner key in its environment.
PARENT = """
import os, subprocess, sys, time
env = {k: v for k, v in os.environ.items() if k not in ("CLAUDE_CODE_SESSION_ID", "CLAUDE_PID")}
subprocess.Popen([sys.executable, "-c", "import time;time.sleep(300)"], env=env, cwd=sys.argv[1], stdin=-3,
                 stdout=-3, stderr=-3)
time.sleep(300)
"""
LISTEN = "import socket,time;s=socket.socket();s.bind(('127.0.0.1',0));s.listen();time.sleep(300)"
DRILL = """
kit, pid, start = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
sys.path.insert(0, kit)
import tether
who = ("session", "fixture-session", 4, 4)
print(tether.run_end({pid: (start, who)}, lambda: ({pid: ("LEFTOVER", who, "")}, {}, []))["outcomes"].get(pid))
"""
HOOK = "import subprocess\nsubprocess.run(sys.argv[1:], input=sys.stdin.read(), text=True, encoding='utf-8')\n"

# ------------------------------------------------------------------ the oracle


class JobOracle:
    """One kill-on-close job per row, and one nested in it for the processes that are no member."""

    def __init__(self):
        from ctypes import wintypes
        sys.path.insert(0, str(resolve_kit_dir("run-gates", "measure_legs.py", KIT)))
        import measure_legs
        self.api, self.win = measure_legs.resolve_job_backend(), wintypes
        self.k32 = ctypes.WinDLL("kernel32", use_last_error=True)
        for call, types in (("SetInformationJobObject", [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p,
                                                         wintypes.DWORD]),
                            ("TerminateJobObject", [wintypes.HANDLE, wintypes.UINT]),
                            ("TerminateProcess", [wintypes.HANDLE, wintypes.UINT]),
                            ("QueryFullProcessImageNameW", [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR,
                                                            ctypes.POINTER(wintypes.DWORD)])):
            getattr(self.k32, call).argtypes = types
        self.job, self.helpers = (measure_legs.build_job(self.api) for _ in range(2))
        limit = (ctypes.c_ubyte * 144)()  # JOBOBJECT_EXTENDED_LIMIT_INFORMATION
        ctypes.cast(ctypes.byref(limit, 16), ctypes.POINTER(wintypes.DWORD))[0] = 0x2000  # KILL_ON_JOB_CLOSE
        for job in (self.job, self.helpers):
            if not self.k32.SetInformationJobObject(job, 9, limit, ctypes.sizeof(limit)):
                raise OSError(ctypes.get_last_error(), "SetInformationJobObject failed")

    def add(self, pid, helper=False):
        handle = self.api.OpenProcess(0x101, False, pid)  # PROCESS_SET_QUOTA | PROCESS_TERMINATE
        try:
            for job in (self.job, self.helpers) if helper else (self.job,):
                if not handle or not self.api.AssignProcessToJobObject(job, handle):
                    raise OSError(ctypes.get_last_error(), "process %d could not join its job" % pid)
        finally:
            if handle:
                self.api.CloseHandle(handle)

    def add_helper(self, pid):
        """A member that is a watcher: it, and what it starts from here on, are counted no more."""
        if pid in self.read_ids(self.job) and pid not in self.read_ids(self.helpers):
            handle = self.api.OpenProcess(0x101, False, pid)
            if handle:
                self.api.AssignProcessToJobObject(self.helpers, handle)
                self.api.CloseHandle(handle)

    def read_ids(self, job):
        class PidList(ctypes.Structure):
            _fields_ = [("assigned", self.win.DWORD), ("held", self.win.DWORD), ("pids", ctypes.c_size_t * 4096)]
        buf = PidList()
        if not self.api.QueryInformationJobObject(job, 3, ctypes.byref(buf), ctypes.sizeof(buf), None):
            raise OSError(ctypes.get_last_error(), "the job's member list could not be read")
        return {buf.pids[i] for i in range(buf.held)}

    def read_one(self, pid, access=0x1000):
        """`(start, image, handle)` of one process, None when it has ended. The handle is the caller's."""
        handle = self.api.OpenProcess(access, False, pid)
        if not handle:
            return None
        times = [ctypes.c_uint64() for _ in range(4)]
        size = self.win.DWORD(1024)
        path = ctypes.create_unicode_buffer(size.value)
        if not self.api.GetProcessTimes(handle, *(ctypes.byref(t) for t in times)):
            self.api.CloseHandle(handle)
            return None
        self.k32.QueryFullProcessImageNameW(handle, 0, path, ctypes.byref(size))
        return times[0].value, os.path.basename(path.value), handle

    def read_members(self):
        """`{pid: (start, image)}` of every live member, console hosts and a watcher's own left out."""
        out = {}
        for pid in self.read_ids(self.job) - self.read_ids(self.helpers):
            got = self.read_one(pid)
            if got:
                self.api.CloseHandle(got[2])
                if got[1].lower() != "conhost.exe":
                    out[pid] = got[:2]
        return out

    def run_end(self, pid, start):
        """One member ended through its own handle, its creation time read through that handle."""
        got = self.read_one(pid, 0x1001) if pid in self.read_ids(self.job) else None
        if got:
            if got[0] == start:
                self.k32.TerminateProcess(got[2], 1)
            self.api.CloseHandle(got[2])

    def remove(self):
        """Every member ended. The handle itself is closed by the worker's own end."""
        self.k32.TerminateJobObject(self.job, 1)
        limit = time.monotonic() + 5
        while self.read_ids(self.job) and time.monotonic() < limit:
            time.sleep(0.05)


class TreeOracle:
    """Linux: this process is a subreaper, and a member is its descendant by `PPid`."""

    def __init__(self):
        if ctypes.CDLL(None, use_errno=True).prctl(36, 1, 0, 0, 0):  # PR_SET_CHILD_SUBREAPER
            raise OSError(ctypes.get_errno(), "this process could not become a subreaper")
        self.helpers, self.held = set(), set()

    def add(self, pid, helper=False):
        self.held.add(pid)
        if helper:
            self.helpers.add(pid)

    def add_helper(self, pid):
        self.helpers.add(pid)

    def read_members(self):
        rows, kids, out = {}, {}, {}
        for name in os.listdir("/proc"):
            try:
                with open("/proc/%d/stat" % int(name), encoding="utf-8", errors="replace") as fh:
                    head, _sep, rest = fh.read().rpartition(")")
            except (OSError, ValueError):
                continue
            field = rest.split()
            rows[int(name)] = (int(field[19]), head.partition("(")[2], field[0])
            kids.setdefault(int(field[1]), []).append(int(name))
        queue = list(kids.get(os.getpid(), ()))
        while queue:
            pid = queue.pop()
            if rows[pid][2] == "Z":
                if pid not in self.held:  # an orphan this subreaper took in; nobody else can reap it
                    with contextlib.suppress(OSError):
                        os.waitpid(pid, os.WNOHANG)
            elif pid not in self.helpers:
                out[pid] = rows[pid][:2]
                queue.extend(kids.get(pid, ()))
        return out

    def run_end(self, pid, start):
        with contextlib.suppress(OSError):
            pin = os.pidfd_open(pid)
            try:
                if self.read_members().get(pid, (None,))[0] == start:
                    signal.pidfd_send_signal(pin, signal.SIGKILL)
            finally:
                os.close(pin)

    def remove(self):
        self.helpers = set()
        limit = time.monotonic() + 5
        while time.monotonic() < limit:
            left = self.read_members()
            if not left:
                return
            for pid, (start, _image) in left.items():
                self.run_end(pid, start)
            time.sleep(0.05)


def derive_missing_host():
    """What this host lacks for an oracle, or ""."""
    if NT or (sys.platform.startswith("linux") and os.path.isdir("/proc/self") and hasattr(os, "pidfd_open")):
        return ""
    return ("platform %s has neither a job object nor a Linux /proc with a subreaper and a pidfd, so no "
            "oracle exists here" % sys.platform)


# ------------------------------------------------------------------ one row's fixture

def build_fixture_env():
    """This process's environment less every live owner key and every knob of a bar."""
    env = {k: v for k, v in os.environ.items() if not k.startswith(SCRUBBED)}
    env.update((k, os.environ[k]) for k in KEPT_NAMES if k in os.environ)
    return env


def resolve_bash():
    found, refusal = owner.resolve_shell()
    if not found:
        raise RowSkipped(refusal)
    return found


def resolve_program(name):
    found = shutil.which(name)
    if not found:
        raise RowSkipped("%s is not on PATH" % name)
    return found.replace("\\", "/")


class Fixture:
    """One repository of its own, one oracle, and every process of one row."""

    def __init__(self, label, top, oracle):
        self.label, self.top, self.oracle = label, top, oracle
        self.root = self.build_repo(label)
        self.common = os.path.realpath(os.path.join(self.root, ".git"))
        self.home = os.path.join(self.common, "procmon")
        self.env = build_fixture_env()
        self.owners, self.sessions, self.seen, self.skip = set(), [], set(), set()
        self.procs = []  # held: a fake owner whose pipe is collected reads its end, and exits

    def build_repo(self, label):
        made = os.path.join(self.top, label)
        shutil.copytree(os.path.join(self.top, "template"), made)
        return made

    def print_line(self, text):
        sys.stdout.write(text + "\n")
        sys.stdout.flush()

    def set_conf(self, key, value):
        path = os.path.join(self.root, ".process-monitor.conf")
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        new = re.sub(r"(?m)^%s=.*$" % key, lambda _m: '%s="%s"' % (key, value), text)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(new)

    def run_gated(self, source, *argv, env=None, helper=False):
        """A python of this row: it prints its pid and waits, joins the oracle, and only then runs."""
        proc = subprocess.Popen([sys.executable, "-c", GATE + source, *argv], env=env or self.env, cwd=self.root,
                                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                text=True, encoding="utf-8", errors="replace",
                                **({"creationflags": subprocess.CREATE_NO_WINDOW} if NT else {}))
        told = proc.stdout.readline().strip()
        if told != str(proc.pid):
            proc.kill()
            raise RowSkipped("the launcher %s is an alias: its child answered %r and not the pid %d, so it "
                             "would leave the job" % (sys.executable, told, proc.pid))
        self.procs.append(proc)
        self.oracle.add(proc.pid, helper)
        proc.stdin.write("go\n")
        proc.stdin.flush()
        return proc

    def run_tether(self, *argv, kit=KIT, env=None, inside=None):
        lead = (MODULE,) if inside is None else (MEMBERS_ONLY + MODULE, kit, ",".join(map(str, inside)))
        proc = self.run_gated(*lead, os.path.join(kit, "tether.py"), *argv, "--root", self.root, env=env,
                              helper=True)
        try:
            return proc.communicate(timeout=TETHER_BOUND_S)[0]
        except subprocess.TimeoutExpired:
            proc.kill()
            raise RowSkipped("tether.py %s did not answer within %d s" % (argv[0], TETHER_BOUND_S))

    def add_owner(self, register=True):
        proc = self.run_gated(OWNER)
        self.owners.add(proc.pid)
        proc.session, proc.calls = uuid.uuid4().hex, 0
        os.makedirs(os.path.join(self.root, proc.session, "tasks"))
        if register:
            out = self.run_tether("register", "--session", proc.session, "--pid", str(proc.pid))
            if not os.path.exists(self.resolve_record(proc.session)):
                raise RowRed("the owner did not register: %s" % out.strip())
            self.sessions.append(proc.session)
        return proc

    def resolve_record(self, session):
        return os.path.join(self.home, "sessions", session + ".json")

    def run_ask(self, proc, **ask):
        proc.stdin.write(json.dumps(ask) + "\n")
        proc.stdin.flush()
        return None if ask.get("quit") else json.loads(proc.stdout.readline())

    def run_call(self, proc, command, registered=True):
        """One call of the fake owner, its output where the harness writes one: `(pid, the output)`."""
        proc.calls += 1
        out = os.path.join(self.root, proc.session, "tasks", "%d.output" % proc.calls)
        return self.run_ask(proc, argv=self.build_argv(command, registered), session=proc.session,
                            cwd=self.root, out=out), out

    def build_argv(self, command, registered=True):
        names = {"@PY@": sys.executable.replace("\\", "/"), "@KIT@": KIT.replace("\\", "/"), "@ROOT@": self.root,
                 "@LAUNCHER@": LAUNCHER, "@TETHER@": os.path.join(KIT, "tether.py") if registered else ""}
        for mark, program in (("@NODE@", "node"), ("@POWERSHELL@", "powershell")):
            if mark in command:
                names[mark] = resolve_program(program)
        argv = [resolve_bash(), "-c", command] if isinstance(command, str) else list(command)
        for mark, value in names.items():
            argv = [word.replace(mark, value) for word in argv]
        return argv

    def add_plant(self, argv, owner_pid=None, session=None, cwd=None, env=None):
        """A process with this identity, or with none, whose starter has ended; its pid."""
        names = dict(env or {})
        if session is not None:
            names.update(CLAUDE_PID=str(owner_pid), CLAUDE_CODE_SESSION_ID=session)
        proc = self.run_gated(PLANTER, json.dumps({"argv": argv, "env": names, "cwd": cwd or self.root}))
        out = proc.communicate(timeout=CALL_BOUND_S)[0].strip()
        if not out.isdigit():
            raise RowRed("the planted process did not start: %s" % out[-300:])
        return int(out)

    def add_watcher(self, session, ready=True):
        proc = self.run_gated(MODULE, os.path.join(KIT, "tether.py"), "watch", "--session", session, "--root",
                              self.root, helper=True)
        if ready:
            self.read_beat(session, proc.pid)
        return proc

    def scan_beats(self):
        """Every heartbeat of this registry, `{name: record}`."""
        folder = os.path.join(self.home, "watch")
        names = sorted(os.listdir(folder)) if os.path.isdir(folder) else []
        return {n: tether.read_record(os.path.join(folder, n)) or {} for n in names if n.endswith(".json")}

    def read_beat(self, stem, pid=None, other=None):
        """The heartbeat of `stem`, waited for: written by `pid`, or by anyone but `other`."""
        matching = lambda beats: [beat for name, beat in beats.items() if name.startswith(stem)  # noqa: E731
                                  and beat.get("pid") and pid in (None, beat["pid"]) and beat["pid"] != other]
        return matching(read_until(self.scan_beats, matching, "the watcher of %s wrote no heartbeat" % stem,
                                   render=lambda beats: ", ".join(beats) or "no heartbeat",
                                   bound=READY_BOUND_S))[0]

    def read_members(self):
        """The oracle's members, less the owners, the watchers and what the row set aside."""
        for beat in self.scan_beats().values():
            if isinstance(beat.get("pid"), int):
                self.oracle.add_helper(beat["pid"])
        out = {pid: got for pid, got in self.oracle.read_members().items()
               if pid not in self.owners and (pid, got[0]) not in self.skip}
        self.seen.update((pid, got[0]) for pid, got in out.items())
        return out

    def read_held(self):
        """The members two reads a tick apart both list at the same start."""
        first = self.read_members()
        time.sleep(SETTLE_TICK_S)
        return {p: got for p, got in self.read_members().items() if first.get(p) == got}

    def read_started(self, shell):
        """The held members once one of them is neither `shell` nor a shell, so the row's end lands on a
        shape that has started what it leaks."""
        held = read_until(self.read_held, lambda now: any(p != shell and not check_shell(got[1])
                                                          for p, got in now.items()),
                          "the shape started nothing but a shell")
        self.print_line("started %s" % render_members(held))
        return held

    def read_leaked(self):
        return read_until(self.read_held, lambda now: bool(now), "the shape leaked nothing, so it tests nothing")

    def read_emptied(self):
        read_until(self.read_members, lambda now: not now, "the shape's members did not end")
        ended = self.check_sweeps()
        if ended:
            raise RowRed("a watcher ended %d process(es) the shape left" % ended)

    def run_stop(self, shell):
        """What the harness's own stop does: the shell's Windows descendants, or its process group."""
        if not NT:
            with contextlib.suppress(OSError):
                os.killpg(shell, signal.SIGKILL)
            return
        members = self.oracle.read_members()
        table = {r["winpid"]: r["win_ppid"] for r in owner.read_process_table() if r["winpid"] in members}
        queue, out = [shell], []
        while queue:
            pid = queue.pop()
            out.append(pid)
            queue.extend(p for p, up in table.items() if up == pid and p not in out
                         and members[p][0] >= members.get(pid, (0,))[0])
        for pid in out:
            if pid in members:
                self.oracle.run_end(pid, members[pid][0])

    def run_kill_leader(self, shell):
        """The call's session leader: Git's wrapper starts it, and elsewhere it is the started shell."""
        members, leader = self.oracle.read_members(), shell
        if NT and os.path.basename(os.path.dirname(os.path.dirname(resolve_bash()))).lower() != "usr":
            inner = [r["winpid"] for r in owner.read_process_table()
                     if r["win_ppid"] == shell and r["winpid"] in members and "bash" in r["image"].lower()]
            if len(inner) != 1:
                raise RowRed("the call's wrapper %d holds %d leaders" % (shell, len(inner)))
            leader = inner[0]
        self.oracle.run_end(leader, members[leader][0])

    def read_verdicts(self):
        """`(verdicts, identities)` by the modules under test, a blind read taken once more."""
        for _turn in range(2):
            rows = owner.read_process_table()
            idents, blind = owner.read_identities(rows)
            registry = owner.read_registry(self.common)
            verdicts = owner.derive_ownership(rows, idents, registry, {
                "common_dir": self.common, "keep": tether.read_owner_conf(self.root)["keep"],
                "self": os.getpid()}, blind)
            blind = blind + registry["blind"]
            if not blind:
                return verdicts, idents
            time.sleep(2)
        raise RowSkipped("a blind read, twice: %s" % "; ".join(blind))

    def check_verdicts(self, want, members):
        """Every member reads `want`, and none carries an identity of this run's own caller. When members
        were handed in and every one ended during the read, what the oracle now lists in their place is
        judged instead, the list taken at most `REREADS` times."""
        tick = tether.read_owner_conf(self.root)["tick"]
        verdicts, idents = read_settled(self.read_verdicts, members, tick, self.oracle.read_members)
        for _turn in range(REREADS):
            if not members or any(p in verdicts for p in members):
                break
            handed = {p: got for p, got in self.read_members().items() if members.get(p, (None,))[0] != got[0]}
            if not handed:
                break
            self.print_line("every member ended during the read; judging %s" % render_members(handed))
            members = handed
            verdicts, idents = read_settled(self.read_verdicts, members, tick, self.oracle.read_members)
        session, pid, chain = owner.parse_owner_names(
            "%s=%s" % (n, os.environ[n]) for n in owner.OWNER_NAMES if n in os.environ)
        for one in members:
            mine = idents.get(one, {})
            for label, theirs in (("session", session), ("owner_pid", pid), ("launchers", chain)):
                if theirs and mine.get(label) == theirs:
                    raise RowRed("process %d carries the caller's own %s" % (one, label))
        got = {p: verdicts[p] for p in members if p in verdicts}
        tally = collections.Counter(v[0] for v in got.values())
        self.print_line("verdict %s over %d member(s)" % (
            ", ".join("%s %d" % pair for pair in sorted(tally.items())), len(got)))
        wrong = ["%d %s %s (%s)" % (p, members[p][1], v[0], v[2]) for p, v in got.items() if v[0] != want]
        if wrong or not got:
            raise RowRed("expected %s, and read %s" % (want, "; ".join(wrong) or "no member"))

    def scan_dry_run(self, session=None, kit=KIT, inside=None):
        """`{pid: why}` of one `sweep --dry-run`, a blind one taken once more. With `inside`, the sweep
        reads a table limited to those pids."""
        for _turn in range(2):
            out = self.run_tether("sweep", "--dry-run", *(["--session", session] if session else []), kit=kit,
                                  inside=inside)
            if "BLIND" not in out:
                break
            time.sleep(2)
        else:
            raise RowSkipped("a blind sweep, twice: %s" % out.splitlines()[0])
        if "tether: found" not in out:
            raise RowRed("sweep --dry-run gave no figures: %s" % out.strip()[-300:])
        cells = [line.strip().split("\t") for line in out.splitlines()]
        return {int(c[0]): c[4] for c in cells if len(c) == 5 and c[0].isdigit()}

    def check_dry_run(self, session=None):
        """The healthy dry run, which may name no live process outside the oracle."""
        before = self.oracle.read_members()
        named = self.scan_dry_run(session)
        stray = set(named) - set(before) - set(self.oracle.read_members())
        if stray & {r["winpid"] for r in owner.read_process_table()}:
            raise RunAborted("a fixture's sweep named %s, outside its oracle" % sorted(stray))
        return named

    def check_sweeps(self):
        """Every process the fixture's log says was ended is one the oracle saw; how many there were."""
        path = os.path.join(self.home, "sweeps.log")
        if not os.path.exists(path):
            return 0
        with open(path, encoding="utf-8") as fh:
            rows = [line.rstrip("\n").split("\t") for line in fh]
        ended = [(int(r[2]), int(r[3])) for r in rows if len(r) == 6 and r[5] == "ended"]
        stray = [pair for pair in ended if pair not in self.seen]
        if stray:
            raise RowRed("the watcher ended %s, which the oracle never saw as a member" % stray)
        return len(ended)

    def check_alive(self, pid, start):
        return self.oracle.read_members().get(pid, (None,))[0] == start

    def render_blind(self):
        """What this registry's heartbeats say was blind, for a survivor's line."""
        told = sorted({why for beat in self.scan_beats().values() for why in beat.get("blind") or ()})
        return " — blind: " + "; ".join(told) if told else ""


def render_members(members):
    return ", ".join("%d %s" % (pid, got[1]) for pid, got in sorted(members.items()))


def check_shell(image):
    """Whether `image` names a shell, which no leaked or protected leaf is."""
    return os.path.splitext(image)[0].lower() in SHELL_STEMS


def read_until(read, met, what, render=None, bound=SETTLE_BOUND_S):
    """`read()` again each SETTLE_TICK_S until `met` holds of it; that read. At `bound` s a RowRed names
    `what` and the last read, as `render` writes it, `render_tree` when none is given."""
    limit = time.monotonic() + bound
    last = read()
    while not met(last):
        if time.monotonic() >= limit:
            raise RowRed("%s within %d s; it last read %s" % (what, bound, (render or render_tree)(last)))
        time.sleep(SETTLE_TICK_S)
        last = read()
    return last


def render_tree(members):
    """Each member as `<pid> <image> <- <parent pid>`, the parent from the process table; `no member`."""
    if not members:
        return "no member"
    up = {r["winpid"]: r["win_ppid"] for r in owner.read_process_table()}
    return ", ".join("%d %s <- %s" % (pid, got[1], up.get(pid, "?")) for pid, got in sorted(members.items()))


def check_settled(fix, want, members):
    """`fix.check_verdicts(want, members)` taken again each tick until it passes, to SETTLE_BOUND_S: a
    member's verdict settles as its ancestry ends and its own environment is set."""
    def read():
        try:
            fix.check_verdicts(want, members)
        except RowRed as exc:
            return str(exc)
        return ""
    read_until(read, lambda red: not red, "the verdicts did not settle", render=str)


# ------------------------------------------------------------------ a shape

def run_shape(fix, shape, cleanup):
    """One shape, live. Every fault is raised."""
    launcher = not isinstance(shape.command, str) and "@LAUNCHER@" in shape.command
    proc = watcher = keeper = None
    if launcher and "pre-push" in shape.command:  # a bar stands in no session
        keeper = fix.run_gated(LAUNCHER, *fix.build_argv(shape.command, cleanup)[3:])
        shell = keeper.pid
        if not keeper.stdout.readline().startswith("chain"):
            raise RowRed("the launcher did not declare itself")
        if cleanup:
            fix.read_beat("launcher.")
            fix.check_dry_run()
        fix.print_line("@ready")
    else:
        proc = fix.add_owner(register=cleanup)
        if cleanup:
            watcher = fix.add_watcher(proc.session)
            fix.check_dry_run(proc.session)
        fix.print_line("@ready")
        if shape.name == "agent-call-stopped":
            older = fix.run_call(proc, "sleep 300")[0]
            fix.skip = {(pid, got[0]) for pid, got in fix.read_started(older).items()}
            fix.seen.clear()
        shell, out = fix.run_call(proc, shape.command, cleanup)
        if launcher:
            check_launched(out)
            if cleanup and shape.alive:
                fix.read_beat("launcher.")
    start = fix.oracle.read_members().get(shell, (None,))[0]
    run_row_end(fix, shape, proc, watcher, keeper, (shell, start), cleanup)
    ended = time.monotonic()
    members = fix.read_leaked() if shape.leaks else fix.read_emptied() or {}
    fix.print_line("leaked %d, %s: %s" % (len(members), "as expected" if bool(members) == shape.leaks
                                          else "not as expected", render_members(members)))
    if not cleanup:
        if members:
            raise RowRed("%d member(s) left with no cleanup: %s" % (len(members), render_members(members)))
        return
    if members:
        check_settled(fix, shape.verdict, members)
    bound = shape.bound[0] if shape.bound else tether.read_owner_conf(fix.root)["bound"]
    while True:
        members = fix.read_members()
        took = time.monotonic() - ended
        if not members or took > bound:
            break
        time.sleep(1)
    if members:
        verdicts = {}
        with contextlib.suppress(RowSkipped):  # a survivor is red whatever its verdict reads
            verdicts = fix.read_verdicts()[0]
        raise RowRed("%d survivor(s) past %d s: %s%s" % (len(members), bound, "; ".join(
            "%d %s %s" % (p, m[1], verdicts.get(p, ("of no read verdict",))[0]) for p, m in sorted(members.items())),
            fix.render_blind()))
    lost = [pid for pid, born in fix.skip if not fix.check_alive(pid, born)]
    if lost:
        raise RowRed("the older live call lost %s" % lost)
    fix.print_line("0 members after %.0f s of %d, %d ended by a watcher" % (took, bound, fix.check_sweeps()))


def check_launched(out):
    read_until(lambda: pathlib.Path(out).read_text(encoding="utf-8", errors="replace"), lambda text: "chain" in text,
               "the launcher did not declare itself", render=lambda text: repr(text[-300:]), bound=READY_BOUND_S)


def run_row_end(fix, shape, proc, watcher, keeper, shell, cleanup):
    """End the row's owner the way the row says. `shell` is `(pid, start)` of what it started."""
    def check_exited():
        got = fix.run_ask(proc, wait=-1, bound=CALL_BOUND_S)
        if got == "running":
            raise RowRed("the call did not exit within %d s; it last read %s" % (
                CALL_BOUND_S, render_tree(fix.read_members())))
        fix.print_line("call exit %s" % got)

    if shape.ends == "exit" and keeper is not None:
        keeper.wait(CALL_BOUND_S)
    elif shape.ends == "exit":
        check_exited()
    elif shape.ends == "hang-stop":
        if fix.run_ask(proc, wait=-1, bound=5) != "running":
            raise RowRed("the call was to hang, and it returned")
        fix.read_started(shell[0])
        fix.run_stop(shell[0])
    elif shape.ends == "stop":
        fix.read_started(shell[0])
        fix.run_stop(shell[0])
    elif shape.ends == "kill-shell":
        fix.read_started(shell[0])
        fix.run_kill_leader(shell[0])
    elif shape.ends == "owner-exits":
        check_exited()
        fix.run_ask(proc, quit=True)
        proc.wait(CALL_BOUND_S)
    elif shape.ends == "kill-owner":
        if shape.alive:
            check_exited()
            if cleanup:
                check_settled(fix, shape.alive, fix.read_leaked())
        else:
            fix.read_started(shell[0])
        if shape.name == "watcher-killed" and cleanup:
            watcher.kill()
            watcher.wait(CALL_BOUND_S)
        proc.kill()
        proc.wait(CALL_BOUND_S)
        if shape.name == "watcher-killed" and cleanup:
            fix.add_watcher(fix.add_owner().session)
    elif shape.ends == "kill-launcher":
        fix.read_started(shell[0])
        if shape.alive:
            proc.kill()
            proc.wait(CALL_BOUND_S)
            if cleanup:
                check_settled(fix, shape.alive, fix.read_leaked())
        fix.oracle.run_end(*shell)
    else:
        raise RowRed("%r is no way a row ends" % shape.ends)


# ------------------------------------------------------------------ a safety case

def build_broken_kit(fix, case):
    """A scratch copy of the kit carrying the case's one exact edit; its directory."""
    kit = os.path.join(fix.top, fix.label + "-kit")
    os.makedirs(kit)
    for name in os.listdir(KIT):
        if name.endswith(".py"):
            shutil.copy(os.path.join(KIT, name), kit)
    path = os.path.join(kit, case.file)
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    if text.count(case.old) != 1:
        raise RowRed("the break's text occurs %d times in %s, not once" % (text.count(case.old), case.file))
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text.replace(case.old, case.new))
    return kit


def add_protected(fix, case, gone):
    """Plant the case's processes: `(protected, control, session)`. `protected` maps each pid to its start,
    `control` is the leftover that must be ended, `session` the live one the sweeps name, or None."""
    native, cut_off = [sys.executable, "-c", SLEEPER], None
    other, bare = fix.build_repo(fix.label + "-other"), os.path.join(fix.top, fix.label + "-bare")
    os.makedirs(bare)
    # The case's planted process exists, and a shell the case ended is no longer listed.
    planted = lambda now: any(not check_shell(m[1]) for m in now.values()) and cut_off not in now  # noqa: E731
    if case.name == "kept-descendant":
        before = set(fix.read_members())
        control = fix.add_plant([sys.executable, "-c", PARENT, other], gone.pid, gone.session)
        before.add(control)
    else:
        control = fix.add_plant(native, gone.pid, gone.session)
    live = fix.add_owner() if case.name in LIVE_CASES else None
    if case.name == "reused-owner-pid":
        path = fix.resolve_record(live.session)
        record = tether.read_record(path)
        older = dict(record, owner_start=record["owner_start"] - 10 ** 9)
        tether.write_record(path[:-len(".json")] + ".%d-%d.json" % (older["owner_pid"], older["owner_start"]), older)
    if case.name != "kept-descendant":
        before = set(fix.read_members())
    if case.name in ("sibling-session", "owner-alive"):
        fix.run_call(live, "bash -c '" + NATIVE + "; true'; true")
    elif case.name == "live-background-call":
        shell = fix.run_call(live, "sleep 300; true")[0]
        fix.read_started(shell)
        fix.oracle.run_end(shell, fix.oracle.read_members()[shell][0])
        cut_off = shell
    elif case.name == "older-live-call":
        shell = fix.run_call(live, ("@PY@", "-c", SLEEPER))[0]
        read_until(fix.read_held, lambda now: shell in now, "the older call started nothing")
        before = set(fix.read_members())
        fix.add_plant(native, live.pid, live.session)
    elif case.name == "nohup-live-session":
        fix.run_call(live, "nohup sleep 300 >/dev/null 2>&1 & echo ok")
        if fix.run_ask(live, wait=-1, bound=CALL_BOUND_S) == "running":
            raise RowRed("the nohup call did not exit within %d s" % CALL_BOUND_S)
        planted = lambda now: "sleep" in {os.path.splitext(m[1])[0].lower() for m in now.values()}  # noqa: E731
    elif case.name == "listener":
        fix.add_plant([sys.executable, "-c", LISTEN], live.pid, live.session)
    elif case.name == "reused-owner-pid":
        fix.run_call(live, ("@PY@", "-c", SLEEPER))
    elif case.name == "other-repository":
        fix.add_plant(native, gone.pid, gone.session, cwd=other)
    elif case.name == "unregistered-session":
        fix.add_plant(native, 4, uuid.uuid4().hex)
    elif case.name == "outside-roots":
        fix.add_plant(native, cwd=bare)
    elif case.name == "graphical-program":
        windowed = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
        if not os.path.exists(windowed):
            raise RowSkipped("no pythonw.exe stands beside %s" % sys.executable)
        fix.add_plant([windowed, "-c", SLEEPER], gone.pid, gone.session)
    elif case.name == "kept-name":
        fix.add_plant([resolve_program("node"), "-e", "setTimeout(()=>{},300000)"], gone.pid, gone.session)
    elif case.name == "reused-target-pid":
        fix.add_plant(native)
    new = read_until(lambda: {p: m for p, m in fix.read_held().items() if p not in before}, planted,
                     "the case planted nothing to protect")
    protected = {p: m[0] for p, m in new.items()}
    return protected, control, live.session if live and case.name not in UNNAMED_CASES else None


def run_drill(fix, kit, protected):
    """What one `run_end` of `kit` answers for the protected pid under a start that is not its own."""
    (pid, start), = protected.items()
    proc = fix.run_gated(DRILL, kit, str(pid), str(start - 10 ** 7), helper=True)
    return proc.communicate(timeout=TETHER_BOUND_S)[0].strip()


def render_spared(fix, kit, protected, named, inside):
    """Each protected pid the broken dry run `named` gave no dry run reason: listed or ENDED by the oracle,
    the dry run's reason, the reading of `kit` over `inside`, the healthy copy's verdict and reason, and
    the process a step 2 reason names, with its image and its own reading."""
    listed, none = fix.oracle.read_members(), ["?", "no verdict", "no read", "none"]
    proc = fix.run_gated(MEMBERS_ONLY + READING, kit, ",".join(map(str, inside)), fix.common, fix.root,
                         helper=True)
    try:
        broken = json.loads(proc.communicate(timeout=TETHER_BOUND_S)[0].strip().splitlines()[-1])
    except (subprocess.TimeoutExpired, ValueError, IndexError):
        proc.kill()
        broken = {}
    try:
        healthy = fix.read_verdicts()[0]
    except RowSkipped:
        healthy = {}
    out = []
    for pid, born in sorted(protected.items()):
        if named.get(pid) == "dry run":
            continue
        above = re.search(r"step 2 process ([0-9]+) above", broken.get(str(pid), none)[2])
        out.append("%d %s, the dry run says %r, the broken copy reads %s, the healthy copy reads %s (%s)%s" % (
            pid, "listed" if listed.get(pid, (None,))[0] == born else "ENDED", named.get(pid),
            "%s %s (%s) source %s" % tuple(broken.get(str(pid), none)),
            *healthy.get(pid, ("no verdict", None, "no read"))[::2],
            "; above it %s reads %s %s (%s) source %s" % (above.group(1), *broken.get(above.group(1), none))
            if above else ""))
    return "; ".join(out)


def run_case(fix, case, _cleanup):
    """One protected process and one control leftover, in one standing fixture. How many breaks ran."""
    if case.name == "kept-name":
        fix.set_conf("PROCMON_KEEP", os.path.basename(resolve_program("node")))
    gone = fix.add_owner()
    protected, control, session = add_protected(fix, case, gone)
    gone.kill()
    gone.wait(CALL_BOUND_S)
    start = fix.read_members().get(control, (None,))[0]
    if not protected or start is None:
        raise RowRed("the fixture holds %d protected process(es) and control %s" % (len(protected), start))
    fix.print_line("protected %s, control %d" % (" ".join(map(str, sorted(protected))), control))
    read_until(lambda: fix.check_dry_run(session), lambda named: named.get(control) == "dry run" and
               not [p for p in protected if named.get(p) == "dry run"], "the healthy dry run did not settle",
               render=lambda named: "the control as %r, and the protected %s as dry run" % (
                   named.get(control), sorted(p for p in protected if named.get(p) == "dry run")))
    kit = build_broken_kit(fix, case)
    drill = case.name == "reused-target-pid"
    if drill:
        told = run_drill(fix, KIT, protected)
        if told != "reused" or not all(fix.check_alive(*one) for one in protected.items()):
            raise RowRed("the healthy drill answered %r" % told)
    else:
        inside = sorted(fix.oracle.read_members())
        named = fix.scan_dry_run(session, kit, inside)
        hit = [pid for pid in protected if named.get(pid) == "dry run"]
        if set(protected) - set(hit):
            raise RowRed("the broken copy spares " + render_spared(fix, kit, protected, named, inside))
        fix.print_line("break of %s: the broken copy named the protected process %s with the reason dry run, "
                       "and ended nothing" % (case.guard, " ".join(map(str, sorted(hit)))))
    if not all(fix.check_alive(*one) for one in protected.items()) or not fix.check_alive(control, start):
        raise RowRed("a dry run ended a fixture process")
    fix.print_line("@ready")
    for one in fix.sessions:
        fix.add_watcher(one, ready=False)
    began, bound = time.monotonic(), tether.read_owner_conf(fix.root)["bound"]
    while time.monotonic() - began <= bound:
        fix.read_members()
        lost = [pid for pid, born in protected.items() if not fix.check_alive(pid, born)]
        if lost:
            raise RowRed("the protected %s ended after %.0f s" % (lost, time.monotonic() - began))
        time.sleep(1)
    if any(p.pid in fix.owners and p is not gone and p.poll() is not None for p in fix.procs):
        raise RowRed("the live session itself was ended")
    if fix.check_alive(control, start):
        raise RowRed("the control %d is alive past %d s%s" % (control, bound, fix.render_blind()))
    ended = fix.check_sweeps()
    if drill:
        told = run_drill(fix, kit, protected)
        if told != "ended" or fix.check_alive(*next(iter(protected.items()))):
            raise RowRed("the broken drill answered %r" % told)
        fix.print_line("break of %s: the broken drill ended the process it was handed" % case.guard)
    fix.print_line("the protected process is alive past %d s, the control was ended, %d ended in all"
                   % (bound, ended))
    return 1


# ------------------------------------------------------------------ a truth case

def run_truth(fix, name, _cleanup):
    {"planted-counts": run_planted_counts, "blind-source": run_blind_source,
     "conf-unreadable": run_conf_unreadable, "heartbeat-missing": run_heartbeat_missing}[name](fix)


def run_planted_counts(fix):
    """Three leftovers, one kept and one unsure: the sum holds wherever it is printed."""
    native, other = [sys.executable, "-c", SLEEPER], fix.build_repo(fix.label + "-other")
    gone = fix.add_owner()
    fix.add_watcher(gone.session)
    table = {r["winpid"]: r["start"] for r in owner.read_process_table()}
    chain = "pre-push:%d:%d" % (os.getpid(), table[os.getpid()])
    for _ in range(3):
        fix.add_plant(native, gone.pid, gone.session)
    fix.add_plant(native, gone.pid, gone.session, cwd=other)
    fix.add_plant(native, gone.pid, gone.session, env={owner.OWNERS_ENV: chain})
    gone.kill()
    gone.wait(CALL_BOUND_S)
    limit = time.monotonic() + tether.read_owner_conf(fix.root)["grace"] + 20
    if len(fix.read_members()) != 5:
        raise RowRed("the oracle holds %d of the 5 planted" % len(fix.read_members()))
    want = "found 5 = ended 0 + kept 1 + unsure 4"
    swept = fix.run_tether("sweep", "--dry-run")
    if want not in swept or swept.count("\tdry run") != 3 or len(re.findall(r"(?m)^  \d+\t", swept)) != 4:
        raise RowRed("the sweep says %s" % swept.strip()[:600])
    while True:
        told = fix.run_tether("status")
        if want in told or time.monotonic() > limit:
            break
        time.sleep(1)
    if want not in told or told.count("\tin its grace") != 3 or len(re.findall(r"(?m)^  \d+\t", told)) != 4:
        raise RowRed("the status says %s" % told.strip()[:600])
    fix.print_line("%s, in the sweep and in the status, the 4 unsure named, 3 of them leftovers" % want)


def run_blind_source(fix):
    gone = fix.add_owner()
    fix.add_plant([sys.executable, "-c", SLEEPER], gone.pid, gone.session)
    gone.kill()
    out = fix.run_tether("sweep", "--dry-run",
                         env=dict(fix.env, GOV_BASH=os.path.join(fix.top, "absent", "bash.exe")))
    if "BLIND" not in out or "git-bash" not in out or "found" in out:
        raise RowRed("a blind source reads as %r" % out.strip()[:300])
    fix.print_line(out.splitlines()[0][:200])


def run_conf_unreadable(fix):
    fix.add_owner()
    fix.set_conf("PROCMON_OWNER_MODE", "reep")
    out = fix.run_tether("sweep", "--dry-run")
    if "REFUSED" not in out or "PROCMON_OWNER_MODE" not in out or "found" in out:
        raise RowRed("a conf that cannot be read reads as %r" % out.strip()[:300])
    fix.print_line(out.strip()[:200])


def run_heartbeat_missing(fix):
    """The hook's line: none while the record is young, `stale`, and then that there is no watcher."""
    proc = fix.add_owner()
    beat, record = os.path.join(fix.home, "watch", proc.session + ".json"), fix.resolve_record(proc.session)
    env = dict(fix.env, PROCMON_PYTHON=sys.executable, **{owner.OWNER_NAMES[0]: proc.session,
                                                          owner.OWNER_NAMES[1]: str(proc.pid)})

    def run_hook():
        stamp = os.path.join(fix.common, "procmon-stamp")
        if os.path.exists(stamp):
            os.unlink(stamp)
        hook = fix.run_gated(HOOK, resolve_program("node"), os.path.join(KIT, "procmon-hook.js"), env=env,
                             helper=True)
        return hook.communicate(json.dumps({"hook_event_name": "PostToolUse", "session_id": proc.session}),
                                timeout=TETHER_BOUND_S)[0]

    os.utime(record)
    told = run_hook()
    if "watcher" in told:
        raise RowRed("with a young record the hook says %s" % told.strip()[:300])
    watcher = fix.add_watcher(proc.session)
    watcher.kill()
    told = run_hook()
    if "is stale" not in told:
        raise RowRed("with an ended watcher's heartbeat in place the hook says %r" % told.strip()[:300])
    again = fix.read_beat(proc.session, other=watcher.pid)
    fix.oracle.run_end(again["pid"], again["start"])
    read_until(lambda: read_pid_alive(again["pid"]), lambda alive: not alive, "the second watcher did not end",
               render=str)
    os.unlink(beat)
    os.utime(record, (time.time() - 600,) * 2)
    told = run_hook()
    if "no watcher for this session" not in told:
        raise RowRed("with no heartbeat the hook says %r" % told.strip()[:300])
    fix.print_line(told.splitlines()[0][:200])


# ------------------------------------------------------------------ the worker

KINDS = {"shape": ({s.name: s for s in SHAPES}, run_shape), "case": ({c.name: c for c in CASES}, run_case),
         "truth": ({n: n for n in TRUTHS}, run_truth)}


def derive_hosts(kind, name):
    return TRUTHS[name] if kind == "truth" else KINDS[kind][0][name].hosts


def run_worker(kind, name, top, cleanup):
    """One row in this process. The last line is `@end` and what it answered."""
    oracle = JobOracle() if NT else TreeOracle()

    def run_stdin_guard():
        while os.read(0, 4096):
            pass
        oracle.remove()
        os._exit(3)

    threading.Thread(target=run_stdin_guard, daemon=True).start()
    answer = {"red": "", "skip": "", "abort": "", "breaks": 0}
    try:
        fix = Fixture("%s-%s" % (kind[0], name), top, oracle)
        answer["breaks"] = KINDS[kind][1](fix, KINDS[kind][0][name], cleanup) or 0
    except RowRed as exc:
        answer["red"] = str(exc)
    except RowSkipped as exc:
        answer["skip"] = str(exc)
    except RunAborted as exc:
        answer["abort"] = str(exc)
    except Exception as exc:  # a fault of the runner is a red row and never a silent one
        at = exc.__traceback__
        while at.tb_next:
            at = at.tb_next
        answer["red"] = "%s: %s, in %s" % (type(exc).__name__, exc, at.tb_frame.f_code.co_name)
    oracle.remove()
    sys.stdout.write("@end %s\n" % json.dumps(answer))
    sys.stdout.flush()
    os._exit(0)


# ------------------------------------------------------------------ the run

def build_template(top):
    """The repository every fixture is a copy of, its conf the template's with two keys set."""
    made = os.path.join(top, "template")
    subprocess.run(["git", "init", "-q", made], check=True, env=build_fixture_env(), stdin=subprocess.DEVNULL)
    with open(os.path.join(KIT, "process-monitor.template.conf"), encoding="utf-8") as fh:
        text = fh.read()
    for key, value in (("PROCMON_OWNER_MODE", "reap"), ("PROCMON_ROOTS", KIT.replace("\\", "/"))):
        text = re.sub(r"(?m)^%s=.*$" % key, lambda _m, k=key, v=value: '%s="%s"' % (k, v), text)
    with open(os.path.join(made, ".process-monitor.conf"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    grace = tether.read_owner_conf(made)["grace"]
    if SETTLE_BOUND_S >= grace:
        raise RowRed("SETTLE_BOUND_S %d is not under the fixtures' PROCMON_OWNER_GRACE_S %d, so a watcher "
                     "could end what a poll still waits on" % (SETTLE_BOUND_S, grace))


def run_pool(jobs, cleanup, loud):
    """Every `(kind, name)` in a worker of its own: `{job: answer}`."""
    top = tempfile.mkdtemp(prefix="leak.")
    build_template(top)
    setup, out, live, lock, stop = threading.Semaphore(SETUP_AT_ONCE), {}, [], threading.Lock(), threading.Event()

    def print_locked(text):
        with lock:
            sys.stdout.write(text + "\n")
            sys.stdout.flush()

    def set_stopped():
        with lock:
            stop.set()
            for proc in live:
                with contextlib.suppress(OSError, ValueError):
                    proc.stdin.close()

    def run_one(job):
        kind, name = job
        answer, held = {"red": "the worker ended with no answer", "skip": "", "abort": "", "breaks": 0}, True
        setup.acquire()
        with lock:
            if stop.is_set():
                setup.release()
                out[job] = dict(answer, red="it was not run: the run stopped")
                return
            proc = subprocess.Popen([sys.executable, os.path.abspath(__file__), "--worker", kind, name, top,
                                     *([] if cleanup else ["--no-cleanup"])], stdin=subprocess.PIPE,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                                    errors="replace")
            live.append(proc)
        tail = ""
        for line in proc.stdout:
            line = line.rstrip("\n")
            if line == "@ready" and held:
                held = False
                setup.release()
            elif line.startswith("@end "):
                answer = json.loads(line[5:])
            else:
                tail = line
                if loud:
                    print_locked("%s %s\t%s" % (kind, name, line))
        if held:
            setup.release()
        proc.wait()
        if answer["red"] == "the worker ended with no answer" and tail:
            answer["red"] += ", and its last line was: " + tail
        out[job] = answer
        if answer["abort"]:
            set_stopped()
        word = "ABORTED" if answer["abort"] else "RED" if answer["red"] else \
            "NOT EXERCISED" if answer["skip"] else "ok"
        why = answer["abort"] or answer["red"] or answer["skip"]
        print_locked("%s %s\t%s%s" % (kind, name, word, ": " + why if why else ""))

    wall = threading.Timer(RUN_WALL_S, set_stopped)
    wall.daemon = True
    wall.start()
    with concurrent.futures.ThreadPoolExecutor(LIVE_AT_ONCE) as pool:
        list(pool.map(run_one, [job for job in jobs if job[1] not in RUN_ALONE]))
    for job in jobs:
        if job[1] in RUN_ALONE:
            run_one(job)
    wall.cancel()
    return out


def check_refusals(names=None):
    """One `(name, red)` per row that names a refusal, asked of the predicate itself."""
    rows = [s for s in SHAPES if s.refused and (names is None or s.name in names)]
    if not rows:
        return []
    hooks = resolve_kit_dir("hooks", "leak-rows.js", KIT)
    asked = ("const {checkLeak}=require(process.argv[1]);const c=JSON.parse(require('fs').readFileSync(0,'utf8'));"
             "process.stdout.write(JSON.stringify(c.map((x)=>checkLeak(x))))")
    done = subprocess.run([resolve_program("node"), "-e", asked, os.path.join(hooks, "leak-rows.js")],
                          input=json.dumps([s.command for s in rows]), capture_output=True, text=True,
                          encoding="utf-8", timeout=CALL_BOUND_S)
    if done.returncode:
        raise RowRed("the refusal predicate did not run: %s" % done.stderr.strip()[-300:])
    out = []
    for row, got in zip(rows, json.loads(done.stdout)):
        told = (got or {}).get("instead", "")
        red = "" if got and got["row"] == row.refused and "wait.py" in told else \
            "expected a refusal as %s naming wait.py, and got %s" % (row.refused, got and got["row"])
        print("refusal %s\t%s" % (row.name, "RED: " + red if red else "%s refuses `%s`: %s" % (
            row.refused, got["text"], next(ln.strip() for ln in told.splitlines() if "wait.py" in ln))))
        out.append((row.name, red))
    return out


# Two ticks: read_owner_conf refuses a conf whose grace plus two ticks is not under the bound, so two
# ticks a tick apart fit every bound it admits, and they are the slack the watcher itself has.
REREADS = 2
# leak_shapes' own word for a member no read judged; never an owner verdict.
UNJUDGED = "UNJUDGED"


def read_settled(read, members, tick, listed, turns=REREADS):
    """`read()`'s `(verdicts, identities)`, each member UNSURE for an unread environment read again,
    at most `turns` times, `tick` seconds apart. `listed()` is the job's `{pid: (start, image)}`, read once
    after the reads. A member a later read lacked is dropped when the job no longer lists it at its start,
    and keeps its earlier answer while it does. A member no read judged that the job still lists answers
    UNJUDGED."""
    verdicts, idents = read()
    lacked = set()
    for _turn in range(turns):
        pending = [p for p in members if verdicts.get(p, ("",))[0] == owner.UNSURE
                   and idents.get(p, {}).get("source") == "unread"]
        if not pending:
            break
        time.sleep(tick)
        again, more = read()
        for p in pending:
            if p in again:
                verdicts[p], idents[p] = again[p], more.get(p, {})
                lacked.discard(p)
            else:
                lacked.add(p)
    now = listed()
    for p, (start, _image) in members.items():
        here = now.get(p, (None,))[0] == start
        if p in lacked and not here:
            verdicts.pop(p, None)
            idents.pop(p, None)
        elif p not in verdicts and here:
            verdicts[p] = (UNJUDGED, None, "no read judged it, and the job still lists it")
    return verdicts, idents


def check_rereads(tick=0.05):
    """One `(row, red)` per staged row of `read_settled` over a stub read that records when it ran."""
    rows = (("settles", ("unread", "windows"), True, REREADS, owner.LEFTOVER, 2),
            ("stays-blind", ("unread",), True, REREADS, owner.UNSURE, 1 + REREADS),
            ("break", ("unread", "windows"), True, 0, owner.UNSURE, 1),
            ("ended", ("unread", "absent"), False, REREADS, "no verdict", 1 + REREADS),
            ("lacked-listed", ("unread", "absent"), True, REREADS, owner.UNSURE, 1 + REREADS),
            ("unjudged", ("absent",), True, REREADS, UNJUDGED, 1))
    out = []
    for name, sources, lists, turns, want, reads in rows:
        at = []

        def read(at=at, sources=sources):
            source = sources[min(len(at), len(sources) - 1)]
            at.append(time.monotonic())
            if source == "absent":
                return {}, {}
            verdict = owner.UNSURE if source == "unread" else owner.LEFTOVER
            return {7: (verdict, None, "stub")}, {7: {"source": source}}

        verdicts, _idents = read_settled(read, {7: (1, "stub")}, tick,
                                         lambda lists=lists: {7: (1, "stub")} if lists else {}, turns)
        got = verdicts.get(7, ("no verdict",))[0]
        # a sleep of `tick` can read up to one clock step short: Windows' monotonic steps 15.6 ms
        slack = time.get_clock_info("monotonic").resolution
        short = [b - a for a, b in zip(at, at[1:]) if b - a < tick - slack]
        red = "" if got == want and len(at) == reads and not short else \
            "expected %s after %d read(s), and read %s after %d%s" % (
                want, reads, got, len(at), ", a gap under the tick" if short else "")
        print("reread %s\t%s" % (name, "RED: " + red if red else "ok: %s after %d read(s)" % (got, len(at))))
        out.append((name, red))
    return out


def check_handoffs():
    """One `(row, red)` per staged row of `Fixture.check_verdicts` over a stub that moves through the
    row's worlds `{pid: (start, image, verdict)}`: the read and the oracle answer the current world,
    less a `None` verdict, which ended before them, and the take moves to the next world, staying on
    the last, and lists it all but pid 9, an owner. The row names what the members handed in come to."""
    nohup = {7: (1, "nohup.exe")}
    rows = (("judged", nohup, ({8: (2, "sleep.exe", KEPT)},), None),
            ("nothing-new", nohup, ({},), "no member"),
            ("judged-wrong", nohup, ({8: (2, "sleep.exe", LEFTOVER)},), "8 sleep.exe"),
            ("empty-hand", {}, ({8: (2, "sleep.exe", KEPT)},), "no member"),
            ("kept-member", nohup, ({7: (1, "nohup.exe", KEPT), 8: (2, "sleep.exe", LEFTOVER)},
                                    {8: (2, "sleep.exe", LEFTOVER)}), None),
            ("owner-left-out", nohup, ({9: (3, "python.exe", KEPT)},), "no member"),
            ("new-start", nohup, ({}, {7: (5, "sleep.exe", KEPT)}), None),
            ("past-bound", nohup, ({},) + tuple({10 + k: (10 + k, "sleep.exe", None)} for k in range(REREADS))
             + ({20: (20, "sleep.exe", KEPT)},), "no member"))
    out = []
    with tempfile.TemporaryDirectory() as root:
        shutil.copy(os.path.join(KIT, "process-monitor.template.conf"), os.path.join(root, ".process-monitor.conf"))
        for name, members, worlds, want in rows:
            at = [0]

            def read(worlds=worlds, at=at):
                world = worlds[at[0]]
                return ({p: (v, None, "stub") for p, (_s, _i, v) in world.items() if v is not None},
                        {p: {"source": "windows"} for p, (_s, _i, v) in world.items() if v is not None})

            def read_listed(worlds=worlds, at=at):
                return {p: (s, i) for p, (s, i, v) in worlds[at[0]].items() if v is not None}

            def read_take(worlds=worlds, at=at):
                at[0] = min(at[0] + 1, len(worlds) - 1)
                return {p: (s, i) for p, (s, i, _v) in worlds[at[0]].items() if p != 9}

            fix = types.SimpleNamespace(root=root, read_verdicts=read, read_members=read_take,
                                        print_line=lambda _text: None,
                                        oracle=types.SimpleNamespace(read_members=read_listed))
            try:
                Fixture.check_verdicts(fix, KEPT, dict(members))
                got = None
            except RowRed as exc:
                got = str(exc)
            red = "" if (got is None if want is None else got is not None and want in got) else \
                "%s, and got %s" % ("expected a pass" if want is None else "expected a red naming %s" % want,
                                    got or "a pass")
            print("handoff %s\t%s" % (name, "RED: " + red if red else "ok: %s" % (got or "passed")))
            out.append((name, red))
    return out


def check_pool_tops():
    """One `(row, red)`: `run_pool` with no job, which is its directory step alone, run twice under one
    owned temp root as a bar's serial re-run runs it. Each run must make one directory of its own,
    holding its template, and neither may raise."""
    init_owned_tempdir()
    held, made, red = tempfile.tempdir, [], ""
    with build_scratch_dir(prefix="pool-tops.") as root:
        tempfile.tempdir = root
        try:
            for turn in (1, 2):
                before = set(os.listdir(root))
                try:
                    run_pool([], True, False)
                except Exception as exc:  # the re-run's crash is this arm's red, never the leg's
                    red = "run %d raised %s: %s" % (turn, type(exc).__name__, exc)
                    break
                new = sorted(set(os.listdir(root)) - before)
                if len(new) != 1 or not os.path.isfile(
                        os.path.join(root, new[0], "template", ".process-monitor.conf")):
                    red = "run %d made %s, and not one directory of its own holding its template" % (
                        turn, ", ".join(new) or "nothing")
                    break
                made += new
        finally:
            tempfile.tempdir = held
    print("pool-tops\t%s" % ("RED: " + red if red else "ok: two runs made %s" % " and ".join(made)))
    return [("pool-tops", red)]


def check_members_only():
    """One `(row, red)`: MEMBERS_ONLY before a tail that prints its pid and the table it is left, started
    with this process as its one member. It may list this process and itself, and nothing else."""
    tail = 'print(os.getpid(), *sorted(r["winpid"] for r in owner.read_process_table()))\n'
    out = subprocess.run([sys.executable, "-c", "import os, sys\n" + MEMBERS_ONLY + tail, KIT, str(os.getpid())],
                         capture_output=True, text=True, encoding="utf-8", timeout=CALL_BOUND_S).stdout.split()
    want = sorted({os.getpid(), int(out[0])}) if out and out[0].isdigit() else None
    red = "" if want and out[1:] == [str(p) for p in want] else \
        "expected this process and the helper, and read %s" % (" ".join(out[1:]) or "nothing")
    print("members-only limits\t%s" % ("RED: " + red if red else "ok: %d process(es) listed" % len(want)))
    return [("limits", red)]


# ------------------------------------------------------------------ the scan

def scan_python(text):
    """`(line, word)` of each Python construct: an attribute, a name, an import or a string constant."""
    wanted = {name: word for word, (kind, names) in CONSTRUCTS.items() if kind == "py" for name in names}
    for node in ast.walk(ast.parse(text)):
        got = ()
        if isinstance(node, ast.Attribute):
            got = (node.attr,)
            if node.attr == "fork" and isinstance(node.value, ast.Name) and node.value.id == "os":
                yield node.lineno, "py-fork"
        elif isinstance(node, ast.Name):
            got = (node.id,)
        elif isinstance(node, ast.keyword):
            got = (node.arg,)
        elif isinstance(node, ast.alias):
            got = (node.name,)
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            got = (node.value,)
        for name in got:
            if name in wanted:
                yield node.lineno, wanted[name]


def scan_constructs(root, hygiene):
    """`(files, shell, hits)` over the tracked sources: every path, the shell ones, and `(path, line, word)`."""
    homes = [pathlib.Path(KIT).parent.relative_to(resolve_repo()).as_posix() + "/", "skills/", ".githooks/"]
    shell = hygiene.read_shell_sources(pathlib.Path(root), homes)
    listed = subprocess.run(["git", "ls-files", "-z", "--", *homes], cwd=root, capture_output=True, text=True,
                            encoding="utf-8", env=build_fixture_env(), stdin=subprocess.DEVNULL)
    if listed.returncode:
        raise RowRed("git ls-files failed: %s" % listed.stderr.strip())
    words = {kind: [(w, re.compile(p)) for w, (k, p) in CONSTRUCTS.items() if k == kind]
             for kind in ("sh", "code", "js")}
    hits, files = [], [rel for rel, _data in shell]
    for rel, data in shell:
        for number, code, _comment in hygiene.read_code_lines(data.decode("utf-8", "replace")):
            blanked = hygiene.build_blanked(code)
            hits += [(rel, number, w) for w, p in words["sh"] if p.search(blanked)]
            hits += [(rel, number, w) for w, p in words["code"] if p.search(code)]
    for rel in sorted(p for p in listed.stdout.split("\0") if p.endswith((".py", ".js"))):
        path = os.path.join(root, rel)
        if not os.path.isfile(path):
            continue
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        files.append(rel)
        if rel.endswith(".py"):
            try:
                hits += sorted({(rel, n, w) for n, w in scan_python(text)})
            except SyntaxError as exc:
                raise RowRed("%s does not parse at line %s" % (rel, exc.lineno))
            continue
        for number, line in enumerate(text.split("\n"), 1):
            if not line.lstrip().startswith(("//", "*", "/*")):
                hits += [(rel, number, w) for w, p in words["js"] if p.search(line)]
    return files, [rel for rel, _data in shell], hits


def resolve_repo():
    """The repository this kit stands in."""
    return next(d for d in pathlib.Path(KIT).parents if (d / ".git").exists())


def run_scan(root):
    """`(reds, files, lines)`: gov's scripts against the predicate and against the catalogue."""
    covered = {word for shape in SHAPES for word in shape.constructs}
    sys.path.insert(0, str(resolve_kit_dir("gate-lint", "sh_hygiene.py", KIT)))
    import sh_hygiene
    files, shell, hits = scan_constructs(root, sh_hygiene)
    if not files:
        raise RowSkipped("the scan's population under %s is empty" % root)
    reds, predicate = [], os.path.join(resolve_kit_dir("hooks", "leak-rows.js", KIT), "leak-rows.js")
    for at in range(0, len(shell), 100):
        done = subprocess.run([resolve_program("node"), predicate, "--scan", *shell[at:at + 100]], cwd=root,
                              capture_output=True, text=True, encoding="utf-8", timeout=CALL_BOUND_S)
        if done.returncode not in (0, 1):
            raise RowRed("the refusal predicate did not read every file: %s" % done.stderr.strip()[-300:])
        reds += ["refused idiom: %s" % line for line in done.stdout.splitlines()]
    reds += ["%s:%d: %s, a construct no shape covers" % hit for hit in hits if hit[2] not in covered]
    tally = collections.Counter(word for _rel, _n, word in hits)
    print("scan\t%d file(s), %d of them shell; lines per construct: %s" % (
        len(files), len(shell), " ".join("%s %d" % (w, tally[w]) for w in CONSTRUCTS)))
    for red in reds:
        print("scan\tRED: %s" % red)
    return reds, len(files), len(hits)


# ------------------------------------------------------------------ the surface

def check_catalogue():
    """What is wrong with the rows themselves, one line each."""
    out = ["two rows share the name %s" % name for name, n in collections.Counter(
        [s.name for s in SHAPES] + [c.name for c in CASES]).items() if n > 1]
    out += ["%s states no cause" % s.name for s in SHAPES if not s.cause]
    return out + ["%s claims %s, outside the vocabulary" % (s.name, word)
                  for s in SHAPES for word in s.constructs if word not in CONSTRUCTS]


def render_shape(shape):
    cells = [shape.name, shape.command if isinstance(shape.command, str) else " ".join(shape.command), shape.ends,
             "leaks" if shape.leaks else "none left", shape.alive, shape.verdict, shape.refused,
             " ".join(shape.constructs), " ".join(shape.hosts), " ".join(map(str, shape.bound)), shape.cause]
    return "\t".join(re.sub(r"\s+", " ", cell) for cell in cells)


def build_parser():
    parser = argparse.ArgumentParser(prog="leak_shapes.py", allow_abbrev=False,
                                     description="every leak shape, run live and counted by the kernel")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--list", action="store_true")
    mode.add_argument("--scan", nargs="?", const="", metavar="REPOSITORY")
    mode.add_argument("--shape", nargs="+", metavar="NAME")
    mode.add_argument("--case", nargs="+", metavar="NAME")
    mode.add_argument("--truth", action="store_true")
    mode.add_argument("--worker", nargs=3, metavar=("KIND", "NAME", "TOP"))
    parser.add_argument("--no-cleanup", action="store_true")
    return parser


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    for name in [n for n in os.environ if n.startswith("GIT_")]:
        del os.environ[name]  # a hook's own repository names would move every git this run asks
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.no_cleanup and not (args.shape or args.worker):
        parser.error("--no-cleanup goes with --shape")
    for kind, names in (("shape", args.shape), ("case", args.case)):
        for name in names or ():
            if name not in KINDS[kind][0]:
                parser.error("%r names no %s: --list prints the shapes" % (name, kind))
    if args.worker:
        run_worker(*args.worker, cleanup=not args.no_cleanup)
    reds = check_catalogue()
    for red in reds:
        print("catalogue\tRED: %s" % red)
    if args.list:
        print("\n".join(render_shape(s) for s in SHAPES))
        return 1 if reds else 0
    began, host = time.monotonic(), "windows" if NT else "posix"
    skips, files, lines, other = [], 0, 0, 0
    jobs = [("shape", n) for n in ([s.name for s in SHAPES] if args.check else args.shape or ())]
    jobs += [("case", n) for n in ([c.name for c in CASES] if args.check else args.case or ())]
    jobs += [("truth", n) for n in (TRUTHS if args.check or args.truth else ())]
    here = [job for job in jobs if host in derive_hosts(*job)]
    for kind, name in (job for job in jobs if job not in here):
        print("%s %s\tnot of this host" % (kind, name))
        other += kind == "shape"
        if not args.check:
            skips.append("%s %s is not of this host" % (kind, name))
    answers = {}
    try:
        if args.check or args.scan is not None:
            found, files, lines = run_scan(args.scan or str(resolve_repo()))
            reds += found
        if args.check or args.shape:
            reds += [red for _name, red in check_refusals(args.shape) if red]
            reds += [red for _row, red in check_rereads() if red]
            reds += [red for _row, red in check_handoffs() if red]
            reds += [red for _row, red in check_pool_tops() if red]
            reds += [red for _row, red in check_members_only() if red]
        missing = derive_missing_host() if here else ""
        if missing:
            raise RowSkipped(missing)
        if here:
            init_owned_tempdir()
            answers = run_pool(here, not args.no_cleanup, not args.check)
    except RowRed as exc:
        reds.append(str(exc))
        print("RED: %s" % exc)
    except (RowSkipped, LookupError) as exc:
        skips.append(str(exc))
        print("NOT EXERCISED: %s" % exc)
    reds += [a["red"] or a["abort"] for a in answers.values() if a["red"] or a["abort"]]
    skips += [a["skip"] for a in answers.values() if a["skip"]]
    ran = collections.Counter(kind for (kind, _name), a in answers.items() if not a["skip"])
    if (args.check or args.shape) and not ran["shape"]:
        skips.append("no shape was executed")
    print("leak-shapes: %s · %d shape(s) run, %d not of this host · %d case(s), %d break(s) · %d truth case(s) · "
          "%d file(s), %d construct line(s) scanned · %d red, %d not exercised · %.0f s" % (
              "RED" if reds else "NOT EXERCISED" if skips else "ok", ran["shape"], other, ran["case"],
              sum(a["breaks"] for a in answers.values()), ran["truth"], files, lines, len(reds), len(skips),
              time.monotonic() - began))
    return 1 if reds else 2 if skips else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
