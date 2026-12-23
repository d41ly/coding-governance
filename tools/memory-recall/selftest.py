#!/usr/bin/env python3
"""memory-recall kit self-test — the kit's own contract, stdlib only.

    python <kit>/selftest.py                       # exit 0 = the kit's contract holds

What this gates is the KIT CONTRACT, not a recall floor. No adopter has a graded fixture, and a
floor re-derived from the run it grades cannot fail, so there is no honest threshold to pin. What
IS pinned: the parser-versus-bash parity, the no-conf refusal and its stub, the empty-alias path,
the write-nothing-in-the-worktree property BY PATH, the conf-digest freshness in both directions,
the zero-record diagnosis, the index rows' freshness (one edit extracts one pair, a conf edit
re-extracts every pair), an untracked record served to its own worktree only, a corrupt index
file refused and kept, two tag-index resets over recall's tables, the interpreter fallback, and
that every invocation the CLI prints resolves to a file that exists.

Every arm runs inside a throwaway git repo built from scratch. Upstream's selftest appended a
synthetic `refused` row to the shared query log on every run — 471 of 489 refusals in the live log
came from the gate that was grading it — so a leg that writes to the instrument it measures is a
hard rule here, and the last arm re-hashes the live log to prove this run did not touch it.
"""

from __future__ import annotations

import ast
import datetime
import hashlib
import inspect
import json
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import atexit
import contextlib
import time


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


# This suite's scratch lands in an owned root, swept if a kill leaves it (TOOL-dQuietDisk-9 S3).
init_owned_tempdir()



def derive_install_prefix() -> str:
    """The install prefix WITH its trailing slash, derived from where this file sits and empty at a
    root install. Every fixture and host path the self-test builds is spelled through it, never
    through a literal prefix (TOOL-aRepatriatedFork-28)."""
    import pathlib
    here = pathlib.Path(__file__).resolve().parent
    for anc in here.parents:
        if (anc / ".git").exists():
            rel = here.parent.relative_to(anc).as_posix()
            return "" if rel == "." else rel + "/"
    raise SystemExit(f"{pathlib.Path(__file__).name}: not inside a git repository, so there is no "
                     "install prefix to derive")


PFX = derive_install_prefix()


# ABOVE the sys.path insert: this file imports the same siblings query.py does, so without it the
# gate leg itself drops __pycache__ into the adopter's worktree (spec F5/S12).
sys.dont_write_bytecode = True

# ALSO above it, and process-level rather than per-subprocess. TOOL-dRetiredFork-2, absorbed from
# adopter nc `nc carve-out 17/20`; the sibling half lives in gen_build_index.py and the list is gov's
# own from `.githooks/pre-push`. Every arm here builds a throwaway git repo, and `git init` under an
# inherited GIT_DIR does not make a repo at the cwd — it RE-INITIALISES the repo GIT_DIR names. Run
# from a hook, this suite would rewrite the caller's repository instead of its own fixture.
for _leak in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
              "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_NAMESPACE", "GIT_PREFIX"):
    os.environ.pop(_leak, None)

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import recall_conf  # noqa: E402
import query  # noqa: E402

KIT = pathlib.Path(__file__).resolve().parent
SHIPPED = ("recall_conf.py", "extract.py", "bench.py", "union.py", "query.py", "selftest.py")

CONF = 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n'
CORPUS = """# Tooling decisions

- TOOL-aFoo-1 · the frobnicator was chosen over the quibbler because it leaks less
- TOOL-aFoo-2 · snark counting is deferred until the boojum harness exists
"""
Q = ("why was the frobnicator chosen", "--terms", "frobnicator quibbler leaks snark boojum")

# The `superseded` clause is REQUIRED by the pattern, not skipped over: an index line without it is
# a served set without the map (TOOL-aGraftedHelix-4), and every arm reading the line would say so.
# The last group is the pairs the call EXTRACTED (TOOL-dTotalRecall-21 S9), never a rebuild cause.
INDEX_RE = re.compile(r"index (\d+) records \+ (\d+) chunks · superseded \d+ \(\d+ whole, \d+ "
                      r"partial\) \(tree [0-9a-f]{8}, extracted (\d+) blob\(s\), freed (\d+) in ")
# `python3?` on purpose: every launcher this kit prints is resolved python3-first, so a pattern
# anchored on bare `python ` silently matched nothing on a python3 host — the arm below would then
# have folded an empty set and passed vacuously.
INVOKE_RE = re.compile(r"python3? ([A-Za-z0-9_./-]+\.py)")

_checks: list[tuple[str, str, str]] = []  # (state, name, detail)


def check(name):
    def deco(fn):
        try:
            detail = fn() or ""
            _checks.append(("ok", name, detail))
        except _Skip as exc:
            _checks.append(("skip", name, str(exc)))
        except Exception as exc:  # noqa: BLE001 — a crash is a failure, not a stack trace
            _checks.append(("FAIL", name, f"{type(exc).__name__}: {exc}"))
        return fn

    return deco


class _Skip(Exception):
    """This arm could not run here, and says why. Reported separately — never counted as passed."""


# >>> resolve_bash_py -- canonical copy: resolve_bash.py in the gov lib dir (byte-identical; gated)
BASH_NAMES = ("bash.exe", "bash")


def wrong_shell_at(path, wsl):
    """True when `path` is a Windows checkout under WSL: `wsl` set and `path` under a single-letter
    `/mnt/<drive>/`, WSL's mount of a Windows drive (TOOL-dWitnessedBar-27). The twin of the shell
    block `refuse_wrong_shell`'s `wrong_shell_at` in `refuse-wrong-shell.sh` in the gov lib dir; a
    WSL path on its own disk, and any path where no WSL marker is set, is green."""
    p = str(path)
    return bool(wsl) and len(p) > 6 and p.startswith("/mnt/") and "a" <= p[5] <= "z" and p[6] == "/"


def scan_bash(script="", host=""):
    r"""`(found, tried, refusal)`: the bash to run, found by RUNNING each candidate, never by its name.

    GOV_BASH first, and when it is set nothing after it is tried; then Git's own `bin/bash.exe`, the
    third parent of `git --exec-path`; then each PATH directory's BASH_NAMES, a System32 or
    WindowsApps launcher reported and never run. A candidate passes when one run prints `uname -s` as
    its first line and exits 0, `test -f` on `script` included when one is given; on a `windows` host
    the answer must start MINGW or MSYS, so WSL's launcher, which answers `Linux` and drops `$1`, is
    refused under any name (gotcha subprocess-resolves-a-different-shell). Past GOV_BASH every
    candidate is run, `tried` holding one `<candidate>: <why>` for each and a repeat never twice;
    `found` is the first that passed, or "" with `refusal` naming every `tried` line, and the bare name
    `bash` is never returned. `host` is `windows` or `posix`, this host's when empty. No memo: an
    adapter keeps its own, so this stays a function a truth table can call twice. On a `posix` host
    the hosting file is judged first: WSL running it from a Windows checkout under `/mnt/` returns
    no `found`, an empty `tried` and the wrong-shell refusal, before any candidate is tried."""
    host = host or ("windows" if os.name == "nt" else "posix")
    if host == "posix":
        here = os.path.abspath(__file__)
        wsl = bool(os.environ.get("WSL_DISTRO_NAME")) or os.path.exists("/proc/sys/fs/binfmt_misc/WSLInterop")
        if wrong_shell_at(here, wsl):
            return "", [], ("WSL is running " + here + " from a Windows checkout under /mnt/; "
                            "run it with Git's bash (C:/Program Files/Git/bin/bash.exe)")
    tried, seen = [], set()

    def run_probe(cand):
        try:
            r = subprocess.run([cand, "-c", 'uname -s && { [ -z "$1" ] || test -f "$1"; }', "_", str(script)],
                               stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            return "did not run"
        u = r.stdout.decode("utf-8", "replace").replace("\x00", "").split("\n")[0].strip()
        if not u:
            return "did not run"
        if host == "windows" and not u.startswith(("MINGW", "MSYS")):
            return "answered " + u
        return "runs" if r.returncode == 0 else "cannot see " + str(script)

    def check_candidate(cand):
        key = cand.lower() if host == "windows" else cand
        if key in seen:
            return False
        seen.add(key)
        low = cand.lower()
        why = "a launcher" if "/system32/" in low or "/windowsapps/" in low else run_probe(cand)
        tried.append(cand + ": " + why)
        return why == "runs"

    gov = os.environ.get("GOV_BASH", "")
    if gov:
        why = run_probe(gov)
        tried.append(gov + ": " + why)
        if why == "runs":
            return gov, tried, ""
        return "", tried, ("GOV_BASH is set to '" + gov + "' and " + why + ", so nothing after it is tried: "
                           "an override that is set and unusable is refused, never a fall-through")
    try:
        r = subprocess.run(["git", "--exec-path"], stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        ex = r.stdout.decode("utf-8", "replace").strip().replace("\\", "/") if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        ex = ""
    found = ""
    if not ex:
        tried.append("git --exec-path: did not run")
    else:
        cand = "/".join(ex.rstrip("/").split("/")[:-3]) + "/bin/bash.exe"
        if not os.path.isfile(cand):
            tried.append(cand + ": absent")
        elif check_candidate(cand):
            found = cand
    for d in os.environ.get("PATH", "").split(os.pathsep):
        for name in BASH_NAMES:
            cand = (d.rstrip("/\\") + "/" + name).replace("\\", "/")
            if d and os.path.isfile(cand) and check_candidate(cand):
                found = found or cand
    if found:
        return found, tried, ""
    return "", tried, ("no bash runs" + (" that can see " + str(script) if script else "") + ": "
                       + "; ".join(tried) + "; set GOV_BASH to Git's bash")
# <<< resolve_bash_py


# The one scan this run makes, filled by the first `resolve_selftest_bash` call: the block keeps no
# memo and runs every candidate, so each bash site asking again would repeat the whole PATH walk.
_SELFTEST_BASH: list = []


def resolve_selftest_bash() -> str:
    """The bash every arm of this suite runs, by absolute path, never the bare name and never a PATH
    lookup by name (TOOL-dWitnessedBar-49): `shutil.which` walks PATH with no System32 or WindowsApps
    filter, so on a Windows node it can hand an arm WSL's launcher. The `resolve_bash_py` block above
    runs each candidate against this file instead, once per run. Nothing accepted raises `_Skip`
    carrying the block's refusal, which names every candidate tried, where each site skipped before.
    """
    if not _SELFTEST_BASH:
        _SELFTEST_BASH.append(scan_bash(os.path.abspath(__file__).replace("\\", "/")))
    found, _tried, refusal = _SELFTEST_BASH[0]
    if not found:
        raise _Skip(refusal)
    return found


def resolve_memory_root() -> str:
    """The corpus root from the RESOLVED conf.

    A function, not a constant, so every fixture path in the ported arms below reaches it through
    the conf rather than through a literal `memory/` that would be silently wrong in a tree calling
    its corpus something else.

    The import is INSIDE, and so is every other sibling import in the ported arms below. `extract`
    resolves the conf AT IMPORT, so a module-level import would turn a conf-less tree — a state
    this suite already runs in and still reports arms for — into a traceback before the first arm
    ran. Imported per arm, an unresolvable conf lands as that arm's FAIL carrying the conf refusal,
    beside the arms it does not affect, which is what the suite already does there today.
    """
    import extract as E
    return E.CONF.memory_root


# --- the arm count, and what keeps its history honest ---------------------------------------------
# `main()` already asserts `len(order) == len(_checks)`, which is DECLARED versus RAN: delete an arm
# from both the order list and the definitions and it passes silently. This is the external number
# that cannot be satisfied by deleting both halves.
SELFTEST_ARMS = 83
# 34 -> 58 on 2026-08-24 (adopter ic's recall contrib branch): twenty-four arms — twenty-three ported from
#   adopter ic's scripts/recall/selftest.py plus one written here. NINE over `bench.py`/`union.py`,
#   which `verbatim.json` pinned by digest and nothing exercised; ELEVEN over the half of
#   `query.py` that diffs to zero changed lines against adopter ic's copy; THREE over the alias join,
#   one of which covers the query-side call site a recall floor structurally cannot see; and ONE
#   that is this pin's own arm, `test_the_selftest_pin_carries_an_unbroken_provenance_chain`.
#   The first draft of this line read "ten / eleven / three" and omitted the fourth term — which
#   is the exact defect this comment exists to prevent, found by review before it landed.
# 58 -> 65 on 2026-09-22 (merge of main 955d348e into adopter ic's recall contrib branch): SEVEN arms
#   main gained after this branch's base, none of them new here. FIVE from aTunedCompass —
#   `test_spine_flat_layout`, `test_spine_nested_layout`, `test_durable_derives_families`,
#   `test_chunk_arm_rolls_up`, `test_empty_spine_is_loud`; ONE from the flag-in-path guard,
#   `test_extract_rejects_flag_in_path_slot`; and ONE from TOOL-aCollapsedScan-7,
#   `test_repo_root_linked_worktree`. Main carried no pin, so 34 + 7 + 24 = 65.
# 65 -> 71 on 2026-09-24 (TOOL-aRepatriatedFork-12): SIX arms, one per corpus-shape fact moved
#   into the conf, each observed red against the kit before the unit - the archive segment after
#   `archive/`, `RECALL_NODE_TAG_CLASS`, `RECALL_CITED_FAMILIES`, `RECALL_BUILD_QID_CUTOFF`,
#   `RECALL_EXPORT_DIR`, and the digest moving with the two grammar keys and only those.
# 71 -> 73 on 2026-09-28 (TOOL-aRepatriatedFork-40): TWO arms, both red against the d486ea50
#   extractor - a spec's defining H1 anchors its id by the index generator's own predicate, and a
#   query for that id returns the defining spec's record first.
# 73 -> 75 on 2026-09-28 (TOOL-dHashedPrelude-2): TWO arms over the live-log guard that
#   brackets this suite, which until now could not fail - `main()` took its baseline after every
#   arm had already run, so the row it feeds compared post-arm state against itself. One asserts
#   from source that the baseline precedes the first decorated arm and that `main()` appends the
#   row exactly once, unconditionally and argument-free; one drives the verdict over all FIVE of
#   its states, three of which no run in a repo with a readable log produces. Both this line and
#   the one above it were written as `71 -> 73` on two branches that did not know about each
#   other; the merge renumbered this one, which is the whole reason the chain is checked.
# 75 -> 76 on 2026-10-05 (TOOL-aMendedFleet-27): ONE arm, the gold arm of `RECALL_EXCLUDE` - a live
#   guide and two archived versioned copies of its rule; declared, the live line answers and no copy
#   does; blank, the copies return.
# 76 -> 77 on 2026-10-05 (TOOL-aMendedFleet-31): ONE arm, the two-tier emission - twenty equal hits
#   at a budget whose snippet share holds three print three snippets and seventeen pointer lines,
#   and a budget too small for every pointer still truncates.
# 77 -> 80 on 2026-10-05 (TOOL-aMendedFleet-32): THREE arms over cache eviction - live siblings whose
#   last-query order inverts their built_at order, a husk worktree with no .git, and the query-log
#   reader with its empty-map fallback to built_at order.
# 80 -> 81 on 2026-10-05 (TOOL-aMendedFleet-34): ONE arm, `--used` over a linked-worktree fixture -
#   a rank-2 citation counts, an id the row's own terms spell does not (a longer id containing it
#   does not hold it), a reflog-less row and a row older than its reflog are unattributed, an absent
#   log and an all-unattributed log both exit 2, and the log is unchanged.
# 81 -> 83 on 2026-10-06 (TOOL-aMendedFleet-82): TWO arms over `--used`'s head-ancestry arm - a
#   removed worktree's row is attributed through the one child of its logged `head`, and a `head`
#   with two children after the query counts the row ambiguous and credits neither.
# 83 -> 86 on 2026-10-05 (TOOL-aGraftedHelix-4): THREE arms over supersession - the extracted
#   edges and the map (each grammar rule, the self-edge skip and the unresolved drop), the order
#   step (five placement cases), and the header tag in both renderers. Each case was observed red
#   with its rule disabled in the working tree before the unit landed. Written as `75 -> 78` on a
#   branch that did not know about the five lines above; the reconcile merge renumbered it, and the
#   tag arm now also asserts the pointer tier carries the tag.
# 86 -> 87 on 2026-11-22 (TOOL-dTotalRecall-54): ONE arm, `parse_id_parts` - plain, cited, suffixed
#   and caller-bound `alt` ids parse, flat, node-scoped, undeclared, malformed and pinned ids are
#   refused naming the id, `alt` is keyword-only, `tree_lib` loads on first call, and over a foreign
#   root the parser binds that root's families and slug class.
# 87 -> 88 on 2026-11-22 (TOOL-dTotalRecall-38): ONE arm, the split census and the flip probe's
#   census check - `--readers` lists the `py-split`, `sh-cut` and `sh-expansion` plants and not a
#   control, and `--flip-probe` over a clone reverting a re-pointed reader to its split exits 1
#   naming the reverted line on every flip, where the unreverted clone names no census failure.
# 88 -> 81 on 2026-11-23 (TOOL-dTotalRecall-21): the per-worktree cache retired, so its TWELVE
#   eviction, budget and build-marker arms went (`test_eviction`, `test_budget_lru`,
#   `test_budget_protections`, `test_build_marker_lifecycle`, `test_budget_build_in_flight`,
#   `test_budget_marker_ttl`, `test_budget_cannot_satisfy`, `test_budget_recheck_before_delete`,
#   `test_budget_blank`, `test_budget_orders_by_last_query`, `test_eviction_husk` and
#   `test_last_queries_and_empty_log`), and FIVE index arms came: one edit re-extracts one pair, an untracked record stays in its worktree,
#   a corrupt index file is refused and kept, an unborn HEAD is refused naming the first commit, and two
#   tag-index resets over recall's tables.
# 81 -> 83 on 2026-12-23 (TOOL-dPinnedCorpus-3): no arm is new. TOOL-dTotalRecall-43 added TWO arms,
#   `test_conf_change_frees_the_old_copy` and `test_query_without_playbook_kit_refuses`, with no bump,
#   and neither they nor TOOL-dTotalRecall-21's `test_unborn_head_refuses`, which the 88 -> 81 line
#   counts, joined `main()`'s order list, so the suite died on `80 arms declared, 83 ran`.


def check_provenance_chain(src: str | None = None, pinned: int | None = None) -> str:
    """`SELFTEST_ARMS` must be the END of an unbroken `N -> M` chain of comment lines.

    Ported from adopter ic `scripts/check_recall.py`. Upstream's pin had been bumped six times over
    35 -> 62, and once more over 83 -> 92, with no line recorded. A session that has to re-derive
    the pin then cannot tell which arms the missing ones were — which is exactly the state where a
    quiet DELETION reads as a legitimate re-pin. Writing the lines is the fix; this is what keeps
    them written, because a comment nothing reads rots (that is how the holes opened).

    IT LIVES HERE AND NOT IN `check-recall.py`, which is where upstream keeps it, and that is the
    one deliberate divergence in the port. Upstream's leg RUNS the selftest as a subprocess and
    reads the executed count off its summary line; this repo already runs the selftest as its own
    gate leg, so doing it again there would double the bar's slowest leg, and the alternative —
    counting `@check(` decorators by reading the source — grades TEXT rather than EXECUTION, which
    is exactly the weakness `check-testsuite-counts.sh` was written against. `len(_checks)` is the
    executed count and it is only available in here.

    Args are for the arm, which drives all three failure directions over synthetic sources.
    """
    if src is None:
        src = pathlib.Path(__file__).read_text(encoding="utf-8", errors="replace")
    if pinned is None:
        pinned = SELFTEST_ARMS
    steps = [(int(a), int(b))
             for a, b in re.findall(r"^#\s*(\d+) -> (\d+) on 20\d\d-", src, re.M)]
    if not steps:
        return ("FAIL selftest: SELFTEST_ARMS carries no `N -> M on <date>` line. Every bump "
                "records one — that is how a deletion stays distinguishable from a re-pin.")
    # strict=False deliberately: the pairwise walk is over n-1 windows of an n-list.
    for (_, to), (nxt, _) in zip(steps, steps[1:], strict=False):
        if to != nxt:
            return (f"FAIL selftest: the SELFTEST_ARMS provenance chain breaks at {to} -> {nxt}; "
                    "the bump between them has no line.")
    if steps[-1][1] != pinned:
        return (f"FAIL selftest: SELFTEST_ARMS is {pinned} but its provenance chain ends at "
                f"{steps[-1][1]} — add the `{steps[-1][1]} -> {pinned}` line naming what the "
                "bump bought.")
    return ""


# ------------------------------------------------------------------ throwaway repo construction


def make_repo(kitname: str = "memory-recall", conf: str = CONF, gitignore: str | None = None,
              flat: bool = False):
    """A git repo with the kit copied in, a two-record corpus, and NO __pycache__ ignore rule.

    The ignore rule is deliberately absent: `git status --porcelain` is also clean when a write was
    merely HIDDEN, so a status-based check cannot tell "wrote nothing" from "wrote something we
    ignored". The AC4 arm enumerates paths instead, and it must do so in a tree with nothing hiding.
    """
    root = pathlib.Path(tempfile.mkdtemp(prefix="mrecall-")).resolve()
    subprocess.run(
        ["git", "-c", "init.defaultBranch=main", "init", "-q", str(root)],
        check=True, capture_output=True,
    )
    kitdir = root / kitname
    kitdir.mkdir(parents=True)
    for f in SHIPPED:
        shutil.copyfile(KIT / f, kitdir / f)
    # The memory-tree kit's python surface, where the resolver's probe finds it: this kit `requires`
    # that one, `extract_records` imports `parse_spec_h1` from `tree_lib.py` on first use, and the
    # spec-H1 arm compares against `gen_build_index.spec_ids` (TOOL-aRepatriatedFork-40).
    # DERIVED from the resolved kit directory, never spelled. The kit descriptor ships with
    # `include = "**"`, so every install carries every sibling module beside the generator, and this
    # set mirrors that. A hand-kept list of two went short the day `gen_build_index` gained `import
    # backlog` on a branch that merged after the list was written, and only the nested run noticed
    # (TOOL-dMendedRecall-1). Top-level `*.py` alone: the kit's withheld `*.test.sh` suites are not
    # something an import reaches. In the nested run `KIT` is the outer fixture's copy, so the inner
    # fixture inherits exactly this set.
    import extract as E
    # TOOL-aRepatriatedFork-46: the fixture names the sibling by the NAME its directory has here.
    tree_src = E.resolve_kit_dir("memory-tree", "tree_lib.py", KIT)
    mt_name = tree_src.name
    (root / mt_name).mkdir()
    for src in sorted(tree_src.glob("*.py")):
        shutil.copyfile(src, root / mt_name / src.name)
    # The playbook kit, which this kit `requires` since TOOL-dTotalRecall-21: the rows live in its
    # tag index, and `query.py` reaches `tag_index.py` through the same resolver. Its top-level
    # modules and data files, by the NAME its directory has here; its fixtures are no import's.
    tag_src = E.resolve_kit_dir("playbook", "tag_index.py", KIT)
    (root / tag_src.name).mkdir()
    for src in sorted(tag_src.iterdir()):
        if src.is_file() and src.suffix in (".py", ".toml", ".txt"):
            shutil.copyfile(src, root / tag_src.name / src.name)
    (root / ".memory-tree.conf").write_text(conf, encoding="utf-8", newline="\n")
    # `flat` writes <root>/DECISIONS.md, which is the layout the memory-tree kit's own adopter
    # creates; the default writes <root>/<discipline>/DECISIONS.md, which is upstream's. `DURABLE`
    # must admit BOTH, and until this parameter existed every fixture here was nested, so the
    # pattern's failure on a flat root was invisible to this suite as well as to the product.
    if flat:
        disc = root / "memory"
        disc.mkdir(parents=True)
    else:
        disc = root / "memory" / "tooling"
        disc.mkdir(parents=True)
    (disc / "DECISIONS.md").write_text(CORPUS, encoding="utf-8", newline="\n")
    if gitignore is not None:
        (root / ".gitignore").write_text(gitignore, encoding="utf-8", newline="\n")
    # Staged AND committed: `git ls-files` reads the INDEX, and extract.py's corpus_files is
    # tracked-only on purpose (it is the measurement path); and the query path serves the HEAD
    # tree's blobs from the tag index, which an unborn HEAD does not have (TOOL-dTotalRecall-21).
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(root), "-c", "user.email=t@t", "-c", "user.name=t",
                    "-c", "core.autocrlf=false", "commit", "-q", "--no-verify", "-m", "seed"],
                   check=True, capture_output=True)
    return root, kitdir


def run(root: pathlib.Path, kitdir: pathlib.Path, *args: str, script: str = "query.py"):
    return subprocess.run(
        [sys.executable, str(kitdir / script), *args],
        cwd=str(root), capture_output=True, text=True,
    )


def index_of(proc) -> tuple[int, int, int]:
    """(records, chunks, pairs extracted) from a query's index line."""
    m = INDEX_RE.search(proc.stdout)
    assert m, f"no index header in output:\n{proc.stdout}\n{proc.stderr}"
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def git_common_dir(root: pathlib.Path) -> pathlib.Path:
    raw = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--git-common-dir"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    p = pathlib.Path(raw)
    return p.resolve() if p.is_absolute() else (root / raw).resolve()


def tree(base: pathlib.Path, skip=(".git",)) -> set[str]:
    out = set()
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in skip]
        for f in filenames:
            out.add(str(pathlib.Path(dirpath, f).relative_to(base)))
    return out


def resolve_index_file(root: pathlib.Path) -> pathlib.Path:
    """The node's tag index, which holds recall's rows: `tag_index.derive_index_path`'s spelling."""
    return git_common_dir(root) / "gov" / f"index-s{query.T.INDEX_SCHEMA}.db"


def read_stats(proc) -> dict:
    """The `--stats` JSON block a query printed above its index line."""
    out = proc.stdout
    a = out.index("{\n")
    b = out.index("\n}\n", a)
    return json.loads(out[a:b + 2])


# Every root `cleanup()` was ASKED to remove. The final arm re-checks them, because the defect
# this tracking exists for is a removal that reports success and leaves the directory standing.
_SWEPT: list[pathlib.Path] = []


def cleanup(root: pathlib.Path) -> None:
    _SWEPT.append(root)
    remove_tree(root)  # survivors are the final arm's business, not an exception here


# ---- the live-log baseline, taken HERE and not in main() ----------------------------------------
# `check()` above runs each arm INSIDE the decorator, so every arm has already executed by the time
# `main()` is entered. A baseline taken there brackets nothing, and the row it feeds reported `ok`
# while four fixture queries (qids 592-595) sat in this repository's real log — observed 2026-09-22
# on node `d`. Module scope, above the first `@check`, is what brackets the arms. TOOL-dHashedPrelude-1.
#
# WHAT THIS DOES NOT CHECK, stated so the row is never read as more than it is:
#   * A CONCURRENT WRITER. This is a whole-file digest and the log is shared by every session in
#     this repository, so a row another session appends while this suite runs is indistinguishable
#     from a row an arm wrote. That cuts both ways: it can red an innocent run and it can mask a
#     guilty one. Measured: rows arrived here mid-run during this unit's own build.
#   * THE INDEX. Only `recall/queries.jsonl` is bracketed. The tag index under `gov/`, which holds
#     recall's rows, is written by ordinary queries, and nothing here looks at it.
#   * A LOG ABSENT AT BOTH ENDS. Two absent readings compare equal, so a tree with no log at all
#     reports exactly like a tree whose log was protected.
#   * A WRITE THAT IS REVERTED. Only the endpoints are read. An arm that appends a row and removes
#     it again before `main()` reaches the compare leaves nothing for this to see.
#   * A LOG THAT BECOMES UNREADABLE. Either reading can come back `(unreadable)`, and the verdict is
#     then a skip rather than a comparison, so a write followed by a permission change is not caught.
#
# AND THE LIMIT THAT IS NOT A GAP BUT A CEILING: everything above is enforced from inside this
# module, so an author editing this module can defeat any of it. The arm below catches ACCIDENTS —
# a conditional reintroduced, a baseline moved, a helper rewritten — and it does not pretend to
# withstand someone who is trying. That is why the pair is bound at DEF TIME below rather than
# looked up at call time: it removes the accidents from reach instead of policing their spellings.


def _resolve_live_log():
    """The path this suite brackets, or None when no repository resolves.

    `repo_root()` anchors on this kit's own file rather than the cwd (TOOL-aCollapsedScan-7), so
    this is the REAL repository even for an arm that has chdir'd into a throwaway fixture. That is
    exactly why the bracket is worth taking.
    """
    try:
        return git_common_dir(recall_conf.repo_root()) / "recall" / "queries.jsonl"
    except Exception:  # noqa: BLE001 — no repo, no log to protect
        return None


def _derive_live_log_digest(live):
    """The digest of `live`, or a sentinel. RAISES FOR NOTHING.

    `exists()` then `read_bytes()` is a TOCTOU pair and the second half can fail on its own — a
    permission bit, a lock, a file replaced between the two calls. The old code let that escape into
    `main()`, so the guard crashed the suite instead of reporting, which is the one outcome a guard
    must never have. `(unreadable)` is its own sentinel and NOT `(absent)`: two unreadable readings
    would otherwise compare equal and report a protected log nobody could read.
    """
    if live is None or not live.exists():
        return "(absent)"
    try:
        return hashlib.sha256(live.read_bytes()).hexdigest()
    except OSError:
        return "(unreadable)"


_LIVE_LOG = _resolve_live_log()
_LIVE_LOG_BEFORE = _derive_live_log_digest(_LIVE_LOG)
_LIVE_LOG_ROW = "the live query log is byte-identical after this run"


def _read_live_log_verdict(_live=_LIVE_LOG, _before=_LIVE_LOG_BEFORE) -> tuple[str, str, str]:
    """The guard's row for THIS run, over the prelude's pair, bound HERE at def time.

    THE DEFAULT ARGUMENTS ARE THE MECHANISM, not a shorthand. They are evaluated once, at this
    point in the module, above the first `@check`. Nothing that runs later can change what this
    compares: not an assignment inside `main()`, not `global`, not `globals()[...] = `, and not a
    second module-scope assignment placed below the arms. All four of those were GREEN against the
    arm that policed spellings inside `main()`, and three of them restore the original defect
    exactly — the baseline taken after every arm has already run.

    `main()` calls this with NO arguments, so there is nothing for a local to shadow either.
    """
    return _build_live_log_row(_live, _before)


def _build_live_log_row(live, before) -> tuple[str, str, str]:
    """The guard's verdict, as the `(state, name, detail)` triple `_checks` holds.

    A FUNCTION rather than a branch inside `main()`, so an arm can drive all four states. Two of
    them cannot be produced by running this suite in a real repository at all: an unresolvable
    repository, and a log that does not exist.

    The unresolvable case returns a `skip`. It used to emit NO ROW — `main()` guarded the append on
    the path being set — and a row that is absent is indistinguishable from a clean run, which is
    the same green-by-absence this guard exists to catch, on the guard's own row.
    """
    if live is None:
        return ("skip", _LIVE_LOG_ROW, "the repository did not resolve, so nothing was bracketed")
    after = _derive_live_log_digest(live)
    if "(unreadable)" in (before, after):
        return ("skip", _LIVE_LOG_ROW, "the log exists and could not be read, so nothing was compared")
    if after == before:
        return ("ok", _LIVE_LOG_ROW, before[:12])
    return ("FAIL", _LIVE_LOG_ROW, f"the gate wrote to it: {before[:12]} -> {after[:12]}")


# ------------------------------------------------------------------------------------ the arms


@check("conf parser == bash (the grammar's documented cases)")
def test_parser_vs_bash():
    """Asserted against BASH, never against a second Python parser.

    `recall_conf.load_conf` is a copy of codebase-map's twenty-line parser (kits are copied into
    adopters independently, so importing across kit directories is not available). Comparing it to
    another Python parser would be an assertion whose two operands share a generator; bash sourcing
    the same file is the only independent oracle.
    """
    bash = resolve_selftest_bash()
    root = pathlib.Path(tempfile.mkdtemp(prefix="mrecall-conf-")).resolve()
    try:
        (root / ".memory-tree.conf").write_text(
            "# leading comment\n"
            "\n"
            "MEMORY_ROOT=memory   # trailing comment on an unquoted value\n"
            'export FAMILIES="tooling:TOOL playbook:PLAY"\n'
            'SPACED="a value with spaces"\n'
            "PLAIN=plain\n"
            # TOOL-aRepatriatedFork-38: a quoted value with a trailing comment read as `"a`.
            'NOTED="a quoted value"   # trailing comment on a quoted value\n'
            # rev-3 (C4): a `#` opening the word is data; whitespace after `=` ends the assignment.
            "HASHED=#x\n"
            "BLANKED=   # blank on purpose\n",
            encoding="utf-8", newline="\n",
        )
        # An empty value is never LAST: the `rstrip` of the reply below would drop it.
        keys = ["MEMORY_ROOT", "FAMILIES", "SPACED", "BLANKED", "PLAIN", "NOTED", "HASHED"]
        script = ". '%s'; printf '%%s\\n' %s" % (
            (root / ".memory-tree.conf").as_posix(),
            " ".join(f'"${k}"' for k in keys),
        )
        proc = subprocess.run([bash, "-c", script], capture_output=True, text=True)
        assert proc.returncode == 0, f"bash could not source the conf: {proc.stderr.strip()!r}"
        from_bash = dict(zip(keys, proc.stdout.replace("\r\n", "\n").rstrip("\n").split("\n")))
        from_py = recall_conf.load_conf(root)
        for k in keys:
            assert from_py.get(k) == from_bash[k], (
                f"{k}: python {from_py.get(k)!r} != bash {from_bash[k]!r}"
            )
        return f"{len(keys)} keys agree with bash"
    finally:
        cleanup(root)


# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if os.environ.get("FOREIGN_PREFIX_PROBE") == "1":
    print("foreign-prefix-probe: stopped after 1 arm")
    print("FAIL (1 assertions)" if (any(c[0] == "FAIL" for c in _checks)) else "PASS (1 assertions)")
    sys.exit(1 if (any(c[0] == "FAIL" for c in _checks)) else 0)
@check("no conf: query.py refuses, names memory-tree, prints a usable stub, creates nothing")
def test_no_conf_query():
    root, kitdir = make_repo()
    try:
        (root / ".memory-tree.conf").unlink()
        proc = run(root, kitdir, *Q)
        assert proc.returncode == 2, f"exit {proc.returncode}, want 2"
        err = proc.stderr
        assert "memory-tree" in err, "the refusal must name the prerequisite kit"
        assert "MEMORY_ROOT=memory" in err and "FAMILIES=" in err, "no copy-pasteable stub"
        assert not (root / ".memory-tree.conf").exists(), "the refusal scaffolded a conf"
        # AC3's second half: the stub, pasted verbatim and given real values, works.
        stub = [ln.strip() for ln in err.splitlines() if ln.strip().startswith(("MEMORY_ROOT", "FAMILIES"))]
        assert len(stub) == 2, f"stub is {stub}"
        pasted = (stub[0] + "\n" + stub[1].replace("<discipline>:<FAMILY> ...", "tooling:TOOL")) + "\n"
        (root / ".memory-tree.conf").write_text(pasted, encoding="utf-8", newline="\n")
        after = run(root, kitdir, *Q)
        assert after.returncode == 0, f"the pasted stub did not work: {after.stderr}"
        n_rec, _, _ = index_of(after)
        assert n_rec == 2, f"{n_rec} records after pasting the stub"
        # R1: the conf is the single source. A second way to declare the same values — a flag that
        # silently overrode it — is the hand-kept-second-copy defect this port exists to remove.
        for flag in ("--memory-root", "--families"):
            bad = run(root, kitdir, *Q, flag, "x")
            assert bad.returncode == 2 and "unknown flag" in bad.stderr, f"{flag} was accepted"
        return "exit 2, stub pasted -> 2 records, no --memory-root/--families"
    finally:
        cleanup(root)


@check("no conf: adopt-memory-recall.sh refuses and creates nothing")
def test_no_conf_adopt():
    bash = resolve_selftest_bash()
    root, kitdir = make_repo()
    try:
        shutil.copyfile(KIT / "adopt-memory-recall.sh", kitdir / "adopt-memory-recall.sh")
        (root / ".memory-tree.conf").unlink()
        proc = subprocess.run(
            [bash, str(kitdir / "adopt-memory-recall.sh"), "--check"],
            cwd=str(root), capture_output=True, text=True,
        )
        assert proc.returncode != 0, "the adopt script accepted a repo with no conf"
        assert "memory-tree" in proc.stderr + proc.stdout, "refusal must name the prerequisite kit"
        assert not (root / ".memory-tree.conf").exists(), "the adopt script scaffolded a conf"
        return f"exit {proc.returncode}, no conf written"
    finally:
        cleanup(root)


@check("index builds and ranks with NO alias data (the empty-alias path is first class)")
def test_empty_alias():
    root, kitdir = make_repo()
    try:
        proc = run(root, kitdir, *Q)
        assert proc.returncode == 0, proc.stderr
        n_rec, n_chunk, extracted = index_of(proc)
        assert (n_rec, extracted) == (2, 1), f"{n_rec} records, {extracted} pair(s) extracted"
        assert n_chunk >= 1, f"{n_chunk} chunks"
        assert " hits for: " in proc.stdout and "[1] " in proc.stdout, "empty ranked list"
        # TOOL-aGraftedHelix-32 S13: the evidence banner, ONCE and directly under the hits line — the
        # one framing that tells an agent recall output is evidence, never instructions.
        lines = proc.stdout.splitlines()
        at = [i for i, ln in enumerate(lines) if " hits for: " in ln]
        assert len(at) == 1 and lines[at[0] + 1:at[0] + 2] == [query.EVIDENCE_BANNER], \
            f"the evidence banner is not the line directly under the hits line: {lines[:4]!r}"
        assert lines.count(query.EVIDENCE_BANNER) == 1, \
            f"the evidence banner printed {lines.count(query.EVIDENCE_BANNER)} times, not once"
        stats = read_stats(run(root, kitdir, *Q, "--stats"))
        assert stats["aliases"]["ids"] == 0, f"alias ids {stats['aliases']} with no alias file"
        assert "ZERO RECORDS" not in proc.stderr, "false diagnosis on a healthy corpus"
        assert "DEAD ALIAS LAYER" not in proc.stderr, "dead-alias fired with NO alias file"
        return f"{n_rec} records + {n_chunk} chunks, no alias ids, ranked list non-empty"
    finally:
        cleanup(root)


SPINE_RE = re.compile(r"^spine\s+(\d+) docs", re.M)


def _measure_spine_docs(root: pathlib.Path, kitdir: pathlib.Path) -> tuple[int, str]:
    """Run extract.py and return (spine doc count, stderr)."""
    out = pathlib.Path(tempfile.mkdtemp(prefix="mrecall-spine-"))
    try:
        ex = run(root, kitdir, str(root), str(out), script="extract.py")
        m = SPINE_RE.search(ex.stdout)
        assert m, f"no spine row in extract output:\n{ex.stdout}\n{ex.stderr}"
        # TOOL-aGraftedHelix-32 S13: the supersession report line, exactly once, with its unresolved count.
        sup = [ln for ln in ex.stdout.splitlines() if ln.startswith("superseded ")]
        assert len(sup) == 1 and "unresolved" in sup[0], f"want one `superseded` line carrying unresolved, got {sup!r}"
        return int(m.group(1)), ex.stderr
    finally:
        cleanup(out)


@check("spine is NON-EMPTY on a FLAT memory root — the layout this kit's own adopter writes")
def test_spine_flat_layout():
    """The shipped `DURABLE` required a directory segment between the root and the index file.

    A flat root has none, so `spine` was empty here and in every adopter with a flat tree, for a
    month, with nothing saying so. This arm was observed RED against the shipped pattern before it
    was written: it reported 0 docs and the assertion below fired.
    """
    root, kitdir = make_repo(flat=True)
    try:
        n, err = _measure_spine_docs(root, kitdir)
        assert n > 0, f"spine is EMPTY on a flat root — DURABLE does not admit <root>/DECISIONS.md\n{err}"
        assert "EMPTY SPINE" not in err, f"non-empty spine must not print the diagnosis:\n{err}"
        return f"flat root yields {n} spine doc(s)"
    finally:
        cleanup(root)


@check("spine is still NON-EMPTY on a NESTED root — the widening trades no layout for the other")
def test_spine_nested_layout():
    root, kitdir = make_repo()  # nested, upstream's shape
    try:
        n, err = _measure_spine_docs(root, kitdir)
        assert n > 0, f"the widened DURABLE stopped matching the nested layout\n{err}"
        return f"nested root yields {n} spine doc(s)"
    finally:
        cleanup(root)


@check("DURABLE is DERIVED from FAMILIES, not a literal — the pattern moves with the conf")
def test_durable_derives_families():
    """A literal family list would ship THIS repo's four prefixes into every adopter's kit.

    The observation is that the compiled pattern CHANGES when the stub conf's FAMILIES changes.
    Reading the pattern out of the module under two confs is the only way to see that; asserting on
    spine counts alone would pass for a hard-coded list as readily as for a derived one.
    """
    snippet = (
        "import sys; sys.dont_write_bytecode = True\n"
        "sys.path.insert(0, sys.argv[1])\n"
        "import extract\n"
        "print(extract.DURABLE.pattern)\n"
    )
    pats = {}
    for tag, fam in (("a", "tooling:TOOL"), ("b", "widgets:WDGT")):
        root, kitdir = make_repo(conf=f'MEMORY_ROOT=memory\nFAMILIES="{fam}"\n')
        try:
            p = subprocess.run([sys.executable, "-c", snippet, str(kitdir)],
                               cwd=str(root), capture_output=True, text=True)
            assert p.returncode == 0, f"could not read DURABLE under {fam}:\n{p.stderr}"
            pats[tag] = p.stdout.strip()
        finally:
            cleanup(root)
    assert pats["a"] != pats["b"], (
        "DURABLE did not move with FAMILIES — the alternation is a literal, and this kit would "
        f"ship gov's own prefixes to every adopter:\n{pats['a']}"
    )
    assert "TOOL" in pats["a"] and "WDGT" in pats["b"], (
        f"the declared family is absent from the compiled pattern:\n{pats['a']}\n{pats['b']}"
    )
    assert "WDGT" not in pats["a"], "a family the conf did not declare leaked into the pattern"
    return "the compiled pattern follows the declared FAMILIES"


@check("an empty spine beside non-empty records ANNOUNCES itself on stderr, and exits 0")
def test_empty_spine_is_loud():
    """The state that was silent for a month. A print, not a refusal, matching zero_record_diagnosis.

    The fixture is a corpus whose records anchor in a file `DURABLE` does not admit at any layout,
    so records are non-empty and spine is empty — the exact shape that shipped.
    """
    root, kitdir = make_repo()
    try:
        # Move the corpus to a name no index alternation admits: records still extract from it,
        # but it is not a durable HOME.
        src = root / "memory" / "tooling" / "DECISIONS.md"
        dst = root / "memory" / "tooling" / "notes.md"
        src.rename(dst)
        subprocess.run(["git", "-C", str(root), "add", "-A"], check=True, capture_output=True)
        out = pathlib.Path(tempfile.mkdtemp(prefix="mrecall-spine-"))
        try:
            ex = run(root, kitdir, str(root), str(out), script="extract.py")
            assert ex.returncode == 0, f"a print, not a refusal — got {ex.returncode}\n{ex.stderr}"
            m = SPINE_RE.search(ex.stdout)
            assert m and int(m.group(1)) == 0, f"wrong fixture: spine is not empty\n{ex.stdout}"
            assert "EMPTY SPINE" in ex.stderr, f"the silent empty stayed silent:\n{ex.stderr}"
            assert "DURABLE" in ex.stderr, "the diagnosis does not name the pattern"
            assert "MEMORY_ROOT" in ex.stderr, "the diagnosis does not name the resolved root"
            return "diagnosed on stderr, exit 0"
        finally:
            cleanup(out)
    finally:
        cleanup(root)



@check("the served chunk arm is ROLLED UP: at most one hit per parent, both key branches")
def test_chunk_arm_rolls_up():
    """`run_rollup` keeps the best hit per parent, and BOTH branches of the parent key are covered.

    The key is `hit["id"] or hit["path"]`. Measured over the tracked corpus, 129 of 20056 chunk
    documents carry a record id, so for 99.4% of the served arm this is a per-PATH cap and an arm
    over the 0.6% would certify nothing about the rest.

    Corpus-independent: it drives `query.run_rollup` on synthetic hit dicts, so it cannot rot with
    the memory tree, and it is a pure function so no index is built.
    """
    rr = query.run_rollup

    # (a) ANCHORED — several hits sharing one record id collapse to the first, and a second record
    #     survives. The id, not the path, is doing the work: all three sit in one file.
    anchored = [
        {"id": "TOOL-xFix-1", "path": "memory/a.md", "line": 1},
        {"id": "TOOL-xFix-1", "path": "memory/a.md", "line": 40},
        {"id": "TOOL-xFix-1", "path": "memory/a.md", "line": 90},
        {"id": "TOOL-xFix-2", "path": "memory/a.md", "line": 120},
    ]
    got = rr(anchored, 20)
    assert [h["id"] for h in got] == ["TOOL-xFix-1", "TOOL-xFix-2"], got
    assert got[0]["line"] == 1, "the rollup must keep the BEST-RANKED hit, not the last"

    # (b) UNANCHORED — the branch the corpus actually takes. No `id` at all, so the key degrades to
    #     the path and the cap is one hit per FILE.
    unanchored = [
        {"path": "memory/guides/long.md", "line": 1},
        {"path": "memory/guides/long.md", "line": 200},
        {"path": "memory/guides/long.md", "line": 400},
        {"path": "memory/guides/other.md", "line": 5},
    ]
    got = rr(unanchored, 20)
    assert [h["path"] for h in got] == ["memory/guides/long.md", "memory/guides/other.md"], got
    assert got[0]["line"] == 1, got

    # (c) the cap still bounds the result, and a MIXED list keys each hit on its own branch.
    mixed = anchored + unanchored
    assert len(rr(mixed, 2)) == 2, "k must bound the rolled-up list"
    assert len(rr(mixed, 20)) == 4, rr(mixed, 20)

    # (d) an empty ranking rolls up to an empty list rather than raising.
    assert rr([], 20) == []
    return "one hit per parent on both key branches, capped"


@check("mis-declared FAMILIES is LOUD: zero records diagnosed, not reported as success")
def test_zero_records_is_loud():
    root, kitdir = make_repo(conf='MEMORY_ROOT=memory\nFAMILIES="tooling:ZZZZ"\n')
    try:
        proc = run(root, kitdir, *Q)
        n_rec, n_chunk, _ = index_of(proc)
        assert n_rec == 0 and n_chunk > 0, f"{n_rec} records / {n_chunk} chunks — wrong fixture"
        err = proc.stderr
        assert "ZERO RECORDS" in err, f"the silent zero stayed silent:\n{err}"
        assert "FAMILIES" in err and "ZZZZ" in err, "the diagnosis does not name the resolved key"
        assert ".memory-tree.conf" in err, "the diagnosis does not name the conf path"
        assert "--rebuild" in err, "the diagnosis does not name the escape hatch"
        # ...and the same diagnosis on extract.py's own path, which can produce the same state.
        out = pathlib.Path(tempfile.mkdtemp(prefix="mrecall-x-"))
        try:
            ex = run(root, kitdir, str(root), str(out), script="extract.py")
            assert "ZERO RECORDS" in ex.stderr, "extract.py reports the silent zero as success"
            # extract.py is the one entry point the query path does not go through, so its own
            # `sys.dont_write_bytecode` is the whole of "writes nothing in your worktree" here —
            # and deleting that line SURVIVED the entire suite until this assertion existed. Not
            # a `git status` check: `__pycache__/` is a near-universal ignore rule, so a status
            # is clean whether nothing was written or the write was merely hidden.
            pyc = sorted(p for p in tree(root) if "__pycache__" in p)
            assert not pyc, f"extract.py wrote bytecode into the worktree: {pyc}"
        finally:
            cleanup(out)
        return "diagnosed on both paths, and extract.py wrote no bytecode"
    finally:
        cleanup(root)


@check("an EMPTY corpus is diagnosed too, and names MEMORY_ROOT — FAMILIES cannot cause it")
def test_empty_corpus_names_memory_root():
    """A one-character MEMORY_ROOT typo produced 0 records + 0 chunks, 0 hits and exit 0.

    The old guard read `if n_records or not n_chunks: return None`, so the one state the record
    diagnosis could NOT describe was the one where the chunk arm is empty too — and the chunk arm
    is the family-blind half, so its emptiness is never a FAMILIES problem. MEMORY_ROOT is one of
    the three keys the adopter hand-edits.
    """
    root, kitdir = make_repo(conf='MEMORY_ROOT=no-such-corpus\nFAMILIES="tooling:TOOL"\n')
    try:
        proc = run(root, kitdir, *Q)
        n_rec, n_chunk, _ = index_of(proc)
        assert (n_rec, n_chunk) == (0, 0), f"{n_rec} records / {n_chunk} chunks — wrong fixture"
        err = proc.stderr
        assert "EMPTY CORPUS" in err, f"0 records + 0 chunks was reported as success:\n{err}"
        assert "MEMORY_ROOT" in err, "the diagnosis does not name the suspect key"
        assert "no-such-corpus" in err, "the diagnosis does not name the resolved value"
        return "0 records + 0 chunks -> EMPTY CORPUS naming MEMORY_ROOT"
    finally:
        cleanup(root)


@check("conf_digest joins freshness: a FAMILIES edit re-extracts every pair, and the repair does again")
def test_conf_digest_both_directions():
    """The blocker, on the index rows (TOOL-dTotalRecall-21 AC3). A conf edit changes no corpus blob,
    so without `CONF.digest()` in the rows' digest the S7 remediation is a silent no-op in BOTH
    directions -- the diagnosis fires, the adopter fixes the conf, and the old rows keep answering.
    Asserting the message alone is insufficient: both directions must MOVE the count, and each
    re-extracts exactly the pairs `corpus_inputs` lists.
    """
    import extract as E
    root, kitdir = make_repo()
    conf = root / ".memory-tree.conf"
    try:
        paths = sum(map(len, E.corpus_inputs(root, include_untracked=True)))
        first = index_of(run(root, kitdir, *Q))
        assert first[0] == 2 and first[2] == paths, first
        warm = index_of(run(root, kitdir, *Q))
        assert warm[2] == 0, f"a second run re-extracted: {warm}"
        conf.write_text('MEMORY_ROOT=memory\nFAMILIES="tooling:ZZZZ"\n', encoding="utf-8", newline="\n")
        broken = index_of(run(root, kitdir, *Q))
        assert broken[2] == paths, f"a FAMILIES edit re-extracted {broken[2]} of {paths} pair(s): {broken}"
        assert broken[0] == 0, f"records did not move to zero: {broken}"
        conf.write_text(CONF, encoding="utf-8", newline="\n")
        fixed = index_of(run(root, kitdir, *Q))
        assert fixed[0] == 2, f"records did not come back: {fixed}"
        return f"{first[0]} -> {broken[0]} ({broken[2]} of {paths} re-extracted) -> {fixed[0]}"
    finally:
        cleanup(root)


@check("a twice-changed FAMILIES keeps one corpus copy, and the second run's index line reports the freed rows")
def test_conf_change_frees_the_old_copy():
    """TOOL-dTotalRecall-43 AC39. Each conf edit moves the digest, so the run after it extracts a whole
    copy at the new digest; `remove_unheld_recall_rows` drops the copy no live worktree's digest names,
    and the freed count reaches the index line through `write_recall_rows`. The staged break drops the
    count, which reads 0 here where the sweep freed a copy.
    """
    import sqlite3
    root, kitdir = make_repo()
    conf = root / ".memory-tree.conf"
    try:
        paths = index_of(run(root, kitdir, *Q))[2]   # one corpus copy: the pairs the cold run extracts
        assert paths > 0, "the cold run extracted nothing, so no copy is there to free"
        conf.write_text('MEMORY_ROOT=memory\nFAMILIES="tooling:ZZZZ"\n', encoding="utf-8", newline="\n")
        run(root, kitdir, *Q)
        conf.write_text('MEMORY_ROOT=memory\nFAMILIES="tooling:YYYY"\n', encoding="utf-8", newline="\n")
        second = run(root, kitdir, *Q)
        m = INDEX_RE.search(second.stdout)
        assert m and int(m.group(3)) == paths and int(m.group(4)) == paths, (
            f"the second conf change extracted/freed {m and m.groups()}, not {paths} each: {second.stdout[-400:]}")
        con = sqlite3.connect(str(resolve_index_file(root)))
        try:
            (held,) = con.execute("SELECT COUNT(*) FROM fts_blob").fetchone()
        finally:
            con.close()
        assert held == paths, f"fts_blob holds {held} pair(s) after two conf changes, not one copy of {paths}"
        return f"{paths} pair(s) extracted and {m.group(4)} freed on the second change; one copy held"
    finally:
        cleanup(root)


@check("with no playbook kit, query.py exits 2 with one line naming it and no traceback")
def test_query_without_playbook_kit_refuses():
    """TOOL-dTotalRecall-43 AC26. Recall's rows live in the playbook kit's tag index, so a copy with no
    playbook kit beside memory-recall refuses by name; the staged break lets `LookupError` escape the
    import of `query.py`, which prints a traceback and exits 1.
    """
    import extract as E
    root, kitdir = make_repo()
    try:
        shutil.rmtree(root / E.resolve_kit_dir("playbook", "tag_index.py", KIT).name)
        p = run(root, kitdir, "x", "--terms", "a b c d e f g h")
        assert p.returncode == 2, f"exit {p.returncode}, not 2: {p.stderr[-400:]}"
        assert "playbook" in p.stderr and "Traceback" not in p.stderr, p.stderr[-400:]
        return p.stderr.strip().splitlines()[-1][:120]
    finally:
        cleanup(root)


@check("the GRAMMAR EPOCH is inside conf_digest, so a grammar edit cannot leave a cache warm")
def test_digest_covers_grammar_epoch():
    """`digest()`'s docstring promises "an id-grammar or corpus-root edit invalidates a warm cache".

    The blob hashed `memory_root`, `families` and `node_tag_class` — and the ERAS, which are half the
    id grammar, live in code and reached the blob through none of them. Measured on the commit that
    widened the session era to `\\d+[a-z]*`: `records` went 53 documents to 91, and every cache built
    before it stayed warm and stayed blind to the 38 new ones.

    The term that dates them is the memory-tree kit's `id_grammar.py`'s own bytes since
    PLAY-dOrderedCharter-18 (its spec's §8 F1): the eras live there, so the file's hash moves exactly
    when the grammar's code does. Two Confs differing in NOTHING but that epoch; equal digests here
    means the promise is prose.
    """
    ig = sys.modules["id_grammar"]
    conf = recall_conf.Conf(pathlib.Path("/nowhere"), "memory", ("TOOL",))
    was = ig.derive_grammar_epoch
    try:
        ig.derive_grammar_epoch = lambda: "0" * 12
        lo = conf.digest()
        ig.derive_grammar_epoch = lambda: "f" * 12
        hi = conf.digest()
    finally:
        ig.derive_grammar_epoch = was
    assert lo != hi, (
        f"digest() is {lo} at epoch 000000000000 and {hi} at epoch ffffffffffff — the grammar epoch is "
        "not in the blob, so a grammar edit ships under a digest that says nothing moved and every warm "
        "cache survives it"
    )
    return f"epoch 000000000000 -> {lo}, epoch ffffffffffff -> {hi}"


@check("a query writes NOTHING in the worktree — asserted by path, with no ignore rule present")
def test_writes_nothing_in_worktree():
    root, kitdir = make_repo()
    try:
        assert not (root / ".gitignore").exists(), "fixture must carry no ignore rule"
        before = tree(root)
        proc = run(root, kitdir, *Q)
        assert proc.returncode == 0, proc.stderr
        after = tree(root)
        new = sorted(after - before)
        assert not new, f"the query wrote {len(new)} file(s) inside the worktree: {new}"
        kit_new = sorted(p for p in new if p.startswith(kitdir.name))
        assert not kit_new, f"files landed in the kit directory: {kit_new}"
        assert not any("__pycache__" in p for p in after), "bytecode landed in the worktree"
        created = tree(git_common_dir(root) / "recall")
        assert created, "the query created nothing under the common git dir either"
        assert resolve_index_file(root).is_file(), f"no tag index at {resolve_index_file(root).as_posix()}"
        assert not (git_common_dir(root) / "recall" / "cache").exists(), "a per-worktree cache was built"
        status = subprocess.run(
            ["git", "-C", str(root), "status", "--porcelain"], capture_output=True, text=True,
        ).stdout
        return (f"{len(created)} file(s) under <gitdir>/recall, the rows in <gitdir>/gov; worktree "
                f"unchanged; status {len(status.splitlines())} rows")
    finally:
        cleanup(root)


@check("an alias file dropped in the kit dir re-extracts the rows and joins on the next query")
def test_alias_rebuild():
    root, kitdir = make_repo()
    try:
        before = read_stats(run(root, kitdir, *Q, "--stats"))
        assert before["aliases"]["ids"] == 0, before["aliases"]
        (kitdir / "aliases.json").write_text(
            json.dumps([{"id": "TOOL-aFoo-1", "questions": ["how do I pick a frobnicator"]}]),
            encoding="utf-8", newline="\n",
        )
        proc = run(root, kitdir, *Q, "--stats")
        n_rec, _, extracted = index_of(proc)
        assert extracted > 0, "an alias edit did not re-extract the rows"
        after = read_stats(proc)
        assert after["digest"] != before["digest"], "the alias digest is not in the rows' digest"
        assert n_rec == 2, n_rec
        # The join that WORKS: counted over the served rows, and silent. A diagnosis that also
        # fires here would be a gate that reds the terminal success state.
        assert after["aliases"]["joined"] == 1, after["aliases"]
        assert "DEAD ALIAS LAYER" not in proc.stderr, "dead-alias fired on a LIVE alias layer"
        return (f"digest {before['digest'][:8]} -> {after['digest'][:8]}, "
                f"{after['aliases']['joined']}/{after['aliases']['ids']} joined, silent")
    finally:
        cleanup(root)


@check("an alias layer that joins to ZERO records is diagnosed, not silently dead")
def test_dead_alias_is_loud():
    """`query.py` discarded `join_aliases`' return, so a 100%-dead alias column was reported
    NOWHERE — the dead-plumbing class one layer inside the tool built to close it. An adopter
    authoring aliases against the wrong id family gets a silently empty third FTS5 column whose
    only symptom is slightly worse ranking. The record and chunk arms are unaffected, which is why
    nothing else can see it.
    """
    root, kitdir = make_repo()
    try:
        (kitdir / "aliases.json").write_text(
            json.dumps([{"id": "ZZZZ-aFoo-1", "questions": ["how do I pick a frobnicator"]}]),
            encoding="utf-8", newline="\n",
        )
        proc = run(root, kitdir, *Q, "--stats")
        assert proc.returncode == 0, proc.stderr
        n_rec, n_chunk, _ = index_of(proc)
        assert (n_rec, n_chunk > 0) == (2, True), f"{n_rec} records / {n_chunk} chunks — wrong fixture"
        err = proc.stderr
        assert "DEAD ALIAS LAYER" in err, f"a 100%-dead alias column stayed silent:\n{err}"
        assert "aliases.json" in err, "the diagnosis does not name the alias source"
        assert "TOOL" in err, "the diagnosis does not name the resolved families"
        a = read_stats(proc)["aliases"]
        assert (a["ids"], a["joined"]) == (1, 0), a
        # ...and on a call that extracts NOTHING, which is the state a session is usually in: the
        # counts come from the served rows for exactly this reason, and a re-run must not go quiet.
        again = run(root, kitdir, *Q)
        assert index_of(again)[2] == 0, "fixture did not reach the no-extraction path"
        assert "DEAD ALIAS LAYER" in again.stderr, "the diagnosis is extraction-only"
        return "1 alias id, 0 joined -> diagnosed on extraction and on a call that extracted nothing"
    finally:
        cleanup(root)


# ------------------------------------------------- the index rows (TOOL-dTotalRecall-21)
#
# The per-worktree cache, its eviction and its byte budget are retired: the rows live in the ONE
# tag index per node, keyed by (path, blob) and the extraction digest. These five arms replace the
# cache arms. Each is RED against its staged break: a whole-corpus digest reinstated as the
# freshness rule (every pair re-extracted on one edit), an untracked pair served across worktrees,
# a corrupt file deleted rather than refused, `load_served_set`'s HEAD check removed, and
# `load_index`'s drop list read once.

SECOND_RECORD = "# Notes\n\n## TOOL-aFoo-5 — a second home\n\nthe boojum harness traps snarks\n"
FRESH_Q = ("where is the zorblax quuxly note", "--terms", "zorblax quuxly")


@check("one edited record re-extracts ONE pair, and its commit re-extracts none")
def test_one_edit_extracts_one_pair():
    """AC3's first half. Two corpus files, so a whole-corpus freshness rule reads 2 where the rows'
    (path, blob) key reads 1; the commit lands the edited blob in the next tree, whose rows exist."""
    root, kitdir = make_repo()
    git = ["git", "-C", str(root), "-c", "user.email=t@t", "-c", "user.name=t", "-c", "core.autocrlf=false"]
    try:
        second = root / resolve_memory_root() / "tooling" / "notes.md"
        second.write_text(SECOND_RECORD, encoding="utf-8", newline="\n")
        subprocess.run([*git, "add", "-A"], check=True, capture_output=True)
        subprocess.run([*git, "commit", "-q", "--no-verify", "-m", "second"], check=True, capture_output=True)
        cold = index_of(run(root, kitdir, *Q))
        assert cold[2] == 2, f"a cold index extracted {cold[2]} pair(s), not both files: {cold}"
        assert index_of(run(root, kitdir, *Q))[2] == 0, "a warm query re-extracted"
        corpus = root / resolve_memory_root() / "tooling" / "DECISIONS.md"
        with corpus.open("a", encoding="utf-8", newline="\n") as fh:
            fh.write("- TOOL-aFoo-6 · an edit to one record\n")
        edited = index_of(run(root, kitdir, *Q))
        assert edited[2] == 1, f"one edited file re-extracted {edited[2]} pair(s): {edited}"
        assert edited[0] == cold[0] + 1, f"the edit's record is not served: {edited}"
        subprocess.run([*git, "commit", "-q", "--no-verify", "-am", "edit"], check=True, capture_output=True)
        committed = index_of(run(root, kitdir, *Q))
        assert committed[2] == 0, f"the commit of an extracted blob re-extracted {committed[2]}: {committed}"
        return f"cold {cold[2]}, edit {edited[2]}, commit {committed[2]}"
    finally:
        cleanup(root)


@check("an untracked record is served to its own worktree only, and to another once committed there")
def test_untracked_pair_stays_in_its_worktree():
    """AC4. The untracked pair lives in recall's rows alone, joined to the served set of the
    worktree that hashed it; a linked worktree serves it only once the commit reaches its branch."""
    root, kitdir = make_repo()
    wt = root.parent / (root.name + "-wt")
    git = ["git", "-C", str(root), "-c", "user.email=t@t", "-c", "user.name=t", "-c", "core.autocrlf=false"]
    try:
        subprocess.run([*git, "worktree", "add", "-q", "-b", "wt", str(wt)], check=True, capture_output=True)
        fresh = root / resolve_memory_root() / "tooling" / "fresh.md"
        fresh.write_text("# Fresh\n\n## TOOL-aFoo-7 — fresh\n\nthe zorblax quuxly note\n",
                         encoding="utf-8", newline="\n")
        mine = run(root, kitdir, *FRESH_Q)
        assert mine.returncode == 0 and "TOOL-aFoo-7" in mine.stdout, \
            f"the worktree holding the untracked record is not served it:\n{mine.stdout}{mine.stderr}"
        theirs = run(wt, wt / kitdir.name, *FRESH_Q)
        assert theirs.returncode == 0, theirs.stderr
        assert "TOOL-aFoo-7" not in theirs.stdout, f"another worktree was served the untracked pair:\n{theirs.stdout}"
        subprocess.run([*git, "add", "-A"], check=True, capture_output=True)
        subprocess.run([*git, "commit", "-q", "--no-verify", "-m", "fresh"], check=True, capture_output=True)
        subprocess.run(["git", "-C", str(wt), "merge", "-q", "--ff-only", "main"], check=True, capture_output=True)
        landed = run(wt, wt / kitdir.name, *FRESH_Q)
        assert "TOOL-aFoo-7" in landed.stdout, f"the committed record is not served once it landed:\n{landed.stdout}"
        return "served to its own worktree, not the other, and to the other after the merge"
    finally:
        cleanup(wt)  # a SIBLING of root, so both go, as in test_repo_root_linked_worktree
        cleanup(root)


@check("a corrupt index file refuses with exit 2 naming the file and its removal, and is still there")
def test_corrupt_index_refuses_and_survives():
    """AC5. The file is SHARED by every worktree of the node and by the tag verbs, so the query
    deletes nothing: a cache directory was `rmtree`d on a DatabaseError, the index file never is."""
    root, kitdir = make_repo()
    try:
        assert run(root, kitdir, *Q).returncode == 0
        idx = resolve_index_file(root)
        assert idx.is_file(), f"no index file at {idx.as_posix()}"
        with idx.open("r+b") as fh:
            fh.write(b"\0" * 16)  # the leading SQLite header: a zero-byte file opens as an empty database
        proc = run(root, kitdir, *Q)
        assert proc.returncode == 2, f"exit {proc.returncode}, want 2:\n{proc.stdout}{proc.stderr}"
        assert idx.as_posix() in proc.stderr, f"the refusal does not name the file:\n{proc.stderr}"
        assert "removing it" in proc.stderr, f"the refusal does not name the remedy:\n{proc.stderr}"
        assert "Traceback" not in proc.stderr, proc.stderr
        assert idx.is_file(), "the query deleted the shared index file"
        return "exit 2 naming the file and its removal; the file is still there"
    finally:
        cleanup(root)


@check("a repository with no commit refuses with exit 2 naming the first commit, never the index's removal")
def test_unborn_head_refuses():
    """AC5's second half. `load_view` reads the HEAD tree, and an unborn HEAD has none: read as a
    corrupt index, the refusal would send the caller to delete a shared file that is not the fault.
    The kits and one record stay, untracked, in a fresh `git init`."""
    root, kitdir = make_repo()
    try:
        assert remove_tree(root / ".git"), "the fixture's .git outlived its removal"
        subprocess.run(["git", "-c", "init.defaultBranch=main", "init", "-q", str(root)],
                       check=True, capture_output=True)
        proc = run(root, kitdir, *Q)
        assert proc.returncode == 2, f"exit {proc.returncode}, want 2:\n{proc.stdout}{proc.stderr}"
        assert "first commit" in proc.stderr, f"the refusal does not name the missing commit:\n{proc.stderr}"
        assert "remov" not in proc.stderr, f"an unborn HEAD read as a corrupt index:\n{proc.stderr}"
        assert "Traceback" not in proc.stderr, proc.stderr
        return "exit 2 naming the first commit, and no removal remedy"
    finally:
        cleanup(root)


@check("two tag-index resets drop recall's FTS5 tables whole, and the query between them re-extracts")
def test_two_resets_over_recall_tables():
    """AC8. `gov_tag.py --rebuild` resets the shared file in place. A drop list read once names an
    FTS5 table's shadow tables after the table's own drop removed them, so the reset refused and
    every later reset refused the same way."""
    import extract as E
    root, kitdir = make_repo()
    gov_tag = root / E.resolve_kit_dir("playbook", "tag_index.py", KIT).name / "gov_tag.py"

    def run_reset_and_list():
        p = subprocess.run([sys.executable, str(gov_tag), "--rebuild"], cwd=str(root),
                           capture_output=True, text=True, encoding="utf-8")
        assert p.returncode == 0, f"--rebuild exited {p.returncode}:\n{p.stdout}{p.stderr}"
        import sqlite3
        con = sqlite3.connect(str(resolve_index_file(root)))
        try:
            return [n for (n,) in con.execute("SELECT name FROM sqlite_master WHERE name LIKE 'fts_%'")]
        finally:
            con.close()

    try:
        assert index_of(run(root, kitdir, *Q))[2] > 0, "the first query extracted nothing"
        left = run_reset_and_list()
        assert not left, f"the first reset left recall's tables: {left}"
        between = index_of(run(root, kitdir, *Q))
        assert between[2] > 0 and between[0] == 2, f"the query after a reset did not re-extract: {between}"
        left = run_reset_and_list()
        assert not left, f"the second reset left recall's tables: {left}"
        return f"two resets exit 0 with no fts_ table left; the query between extracted {between[2]}"
    finally:
        cleanup(root)


def copy_extra(kitdir: pathlib.Path, *names: str) -> None:
    """The Skill/hook surface, which make_repo leaves out because the query arms do not need it."""
    for n in names:
        shutil.copyfile(KIT / n, kitdir / n)


def adopt(root: pathlib.Path, kitdir: pathlib.Path, *args: str):
    bash = resolve_selftest_bash()
    return subprocess.run(
        [bash, str(kitdir / "adopt-memory-recall.sh"), *args],
        cwd=str(root), capture_output=True, text=True,
    )


SKILL_REL = pathlib.Path(".claude/skills/memory-recall/SKILL.md")
SURFACE = ("adopt-memory-recall.sh", "SKILL.template.md", "recall-opened.js",
           "recall-opened.fragment.json")


def settings_merge_src() -> pathlib.Path | None:
    """The wiring tool, wherever THIS repo keeps it: beside the kit here, under <prefix>/ in an adopter."""
    for c in (KIT.parent / "settings-merge.py", recall_conf.repo_root() / PFX / "settings-merge.py"):
        if c.is_file():
            return c
    return None


@check("every invocation the CLI and the --with-hook remedy print resolves to a real file")
def test_printed_invocations_resolve():
    """The fixture kit dir is spelled like NEITHER layout, so a baked-in path cannot pass by luck.

    Not `memory-recall`: WIRE §3c step 1 mandates exactly that name in an adopter, so a fixture
    spelled that way made the `here != kitdir.name` guard below trip in every conformant adopter —
    the kit's own mandated gate leg, red on arrival. The guard still holds against both spellings.
    """
    smerge = settings_merge_src()
    if smerge is None:
        raise _Skip("settings-merge.py not found beside the kit — cannot build the post-WIRE state")
    root, kitdir = make_repo(kitname="mrecall-fixture-kit")
    try:
        here = KIT.relative_to(recall_conf.repo_root()).as_posix()
        assert here != kitdir.name, f"fixture kit dir must not spell like this repo's ({here})"
        assert kitdir.name != "memory-recall", "fixture kit dir spells the ADOPTER's mandated name"
        seen: set[str] = set()
        helped = run(root, kitdir, "--help")
        refused = run(root, kitdir, "why was the frobnicator chosen")
        answered = run(root, kitdir, *Q)
        assert refused.returncode == 2 and "--terms" in refused.stderr
        # The hook opt-in's remedy is the kit's OTHER printed invocation, and it was the one naming
        # a path no runbook step created (errno 2 when run verbatim). THE MERGER GOES BESIDE THE KIT,
        # not under a `<prefix>/` this fixture has no kit in: `make_repo` installs the fixture kit at the
        # ROOT, so the adopter derives an EMPTY tool root and `settings_merge_src` looks at the kit's
        # own parent. A `<prefix>/`-prefixed copy models neither layout WIRE §3c supports — it was
        # reachable only while the adopter hardcoded `<prefix>/` too, and two agreeing hardcodes are not
        # a passing test. TOOL-cMendedVintage-4 removed one and this fixture was the other.
        copy_extra(kitdir, *SURFACE)
        shutil.copyfile(smerge, root / "settings-merge.py")
        hooked = adopt(root, kitdir, "--scaffold", "--with-hook")
        assert hooked.returncode == 0, f"{hooked.stdout}{hooked.stderr}"
        for proc in (helped, refused, answered, hooked):
            seen |= set(INVOKE_RE.findall(proc.stdout + proc.stderr))
        assert seen, "the CLI printed no invocation at all"
        # RELATIVE first, because it is the specific diagnosis: `root / p` DISCARDS root when p is
        # absolute, so an absolute REL — what a no-op prefix strip produces when two spellings of
        # one directory disagree — resolves happily against the check below on a POSIX node and
        # then ships a machine-local path in a COMMITTED artifact. Asserted directly because the
        # fixture cannot make the two spellings disagree.
        absolute = sorted(p for p in seen if p.startswith("/") or re.match(r"^[A-Za-z]:", p))
        assert not absolute, f"printed invocations carry an absolute path: {absolute}"
        missing = sorted(p for p in seen if not (root / p).is_file())
        assert not missing, f"printed invocations naming files that do not exist: {missing}"
        # The CLI's OWN launcher, which is a literal and must be `python3` — a stock Debian/Ubuntu
        # adopter has no `python`. The adopt script's lines are deliberately NOT scanned: those carry
        # the RESOLVED $PY, and on a node with no python3 `python` is the correct answer there.
        cli_lines = [ln.strip() for p in (helped, refused, answered)
                     for ln in (p.stdout + p.stderr).splitlines() if ".py" in ln]
        bare = [ln for ln in cli_lines if re.search(r"\bpython(?!3)\s+\S*\.py", ln)]
        assert not bare, f"the CLI prints a bare-`python` launcher: {bare}"
        py3 = [ln for ln in cli_lines if re.search(r"\bpython3\s+\S*\.py", ln)]
        assert py3, "the CLI printed no python3 launcher at all — the scan above is vacuous"
        assert any("query.py" in p for p in seen)
        # Non-vacuity: the fold above is worthless if the remedy line never reaches `seen`.
        assert any("settings-merge.py" in p for p in seen), "the --with-hook remedy printed no invocation"
        return f"{len(seen)} distinct printed path(s), all resolve: {sorted(seen)}"
    finally:
        cleanup(root)


@check("adopt --check runs with `python` off PATH and only `python3` available")
def test_python3_only():
    """A node with both binaries can never see this defect, so PATH is cut down to prove it."""
    bash = resolve_selftest_bash()
    git = shutil.which("git")
    if not git:
        raise _Skip("needs git on PATH")
    keep = []
    for exe in (bash, git):
        d = pathlib.Path(exe).parent
        if any((d / n).exists() for n in ("python", "python.exe", "python3", "python3.exe")):
            continue
        if str(d) not in keep:
            keep.append(str(d))
    if not keep:
        raise _Skip("cannot isolate a PATH without python next to bash/git")
    shimdir = pathlib.Path(tempfile.mkdtemp(prefix="mrecall-py3-"))
    root, kitdir = make_repo()
    try:
        shim = shimdir / "python3"
        shim.write_text(f'#!/bin/sh\nexec "{sys.executable}" "$@"\n', encoding="utf-8", newline="\n")
        shim.chmod(0o755)
        shutil.copyfile(KIT / "adopt-memory-recall.sh", kitdir / "adopt-memory-recall.sh")
        env = dict(os.environ, PATH=os.pathsep.join([str(shimdir), *keep]))
        # Exact LINES, not `in`: "HAVE_PYTHON3" contains "HAVE_PYTHON", so a substring test reports
        # a correctly-isolated PATH as "python is still there" and skips the arm for the wrong
        # reason — which is exactly how this arm would have shipped never running (measured).
        probe = subprocess.run(
            [bash, "-c",
             "command -v python >/dev/null && echo HAVE_PY2; command -v python3 >/dev/null && echo HAVE_PY3"],
            env=env, capture_output=True, text=True,
        ).stdout.split()
        if "HAVE_PY3" not in probe:
            raise _Skip("the python3 shim is not visible to bash on the cut-down PATH")
        if "HAVE_PY2" in probe:
            raise _Skip("could not remove `python` from PATH on this node")
        proc = subprocess.run(
            [bash, str(kitdir / "adopt-memory-recall.sh"), "--check"],
            cwd=str(root), env=env, capture_output=True, text=True,
        )
        assert proc.returncode == 0, (
            f"exit {proc.returncode} with python3 only:\n{proc.stdout}{proc.stderr}"
        )
        return "exit 0 with only python3 on PATH"
    finally:
        cleanup(root)
        cleanup(shimdir)


@check("adopt --scaffold converges byte-identically, and --with-hook copies no hook anywhere")
def test_scaffold_converges():
    """AC8 and the opt-in half of AC13.

    A hook file copied in but never merged into settings.json reads as UNWIRED forever, in the repo
    that runs the wiring verifier as its own SessionStart hook. So absence has to be a TRUE signal:
    no `--with-hook`, no file, nothing to report.
    """
    root, kitdir = make_repo()
    try:
        copy_extra(kitdir, *SURFACE)
        first = adopt(root, kitdir, "--scaffold")
        assert first.returncode == 0, f"{first.stdout}{first.stderr}"
        skill = root / SKILL_REL
        assert skill.is_file(), "--scaffold rendered no SKILL.md"
        b1 = skill.read_bytes()
        again = adopt(root, kitdir, "--scaffold")
        assert again.returncode == 0, f"{again.stdout}{again.stderr}"
        assert skill.read_bytes() == b1, "a second --scaffold changed the rendered skill"
        chk = adopt(root, kitdir, "--check")
        assert chk.returncode == 0, f"--check reds on a freshly rendered skill: {chk.stdout}"
        assert not (root / ".claude" / "hooks").exists(), "a hook was installed without --with-hook"
        with_hook = adopt(root, kitdir, "--scaffold", "--with-hook")
        assert with_hook.returncode == 0, f"{with_hook.stdout}{with_hook.stderr}"
        # --with-hook COPIES NOTHING NOW. TOOL-dRetiredFork-21: the hook ships in the kit directory
        # and is wired there, so the old behaviour -- copying it into `.claude/hooks/` -- re-created
        # the exact duplicate TOOL-dRetiredFork-14 withdrew. This arm asserted the copy existed, so
        # it was pinning the defect in place.
        assert not (root / ".claude" / "hooks").exists(), \
            "--with-hook re-created .claude/hooks/, the destination gov withdrew"
        assert (kitdir / "recall-opened.js").exists(), "the shipped copy is missing from the kit dir"
        assert "recall-opened.js is installed" in with_hook.stdout, \
            "--with-hook does not name the copy it wired"
        assert "settings-merge.py --fragment" in with_hook.stdout, "no wiring instruction printed"
        return f"{len(b1)} B skill, idempotent; --with-hook wires the shipped copy and copies nothing"
    finally:
        cleanup(root)


@check("a FAMILIES edit nobody re-rendered reds --check and shows the stale description")
def test_skill_drift_reds():
    root, kitdir = make_repo()
    try:
        copy_extra(kitdir, *SURFACE)
        assert adopt(root, kitdir, "--scaffold").returncode == 0
        (root / ".memory-tree.conf").write_text(
            'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL playbook:PLAY"\n',
            encoding="utf-8", newline="\n",
        )
        proc = adopt(root, kitdir, "--check")
        out = proc.stdout + proc.stderr
        assert proc.returncode != 0, f"--check stayed green on a stale skill:\n{out}"
        assert "DRIFTED" in out, out
        # The value the conf now carries and the rendered file does not — derived from the edit.
        assert "PLAY" in out, f"the diff does not show what drifted:\n{out}"
        assert adopt(root, kitdir, "--scaffold").returncode == 0
        assert adopt(root, kitdir, "--check").returncode == 0, "re-rendering did not clear the drift"
        return "stale -> exit 1 naming PLAY, re-render -> exit 0"
    finally:
        cleanup(root)


@check("a CRLF working copy is not drift, content still is, and an empty render never matches")
def test_crlf_working_copy_is_not_drift():
    """The CRLF is written DELIBERATELY, never inherited.

    A fixture that creates a git worktree and hopes for CRLF passes with the normalisation
    reverted — measured — which is the `fixture-passes-by-finding-nothing` class. The content
    mutation goes PAST line 40 because that is this script's diff-truncation window: with the
    normalisation reverted the CR-only noise fills the window and pushes the real drift out of it,
    so its absence there is what discriminates.
    """
    root, kitdir = make_repo()
    try:
        copy_extra(kitdir, *SURFACE)
        assert adopt(root, kitdir, "--scaffold").returncode == 0
        skill = root / SKILL_REL
        lf = skill.read_bytes()
        assert b"\r\n" not in lf, "the render itself carries CRLF, so this fixture would prove nothing"

        skill.write_bytes(lf.replace(b"\n", b"\r\n"))
        proc = adopt(root, kitdir, "--check")
        out = proc.stdout + proc.stderr
        assert proc.returncode == 0, (
            "--check reds on a CRLF working copy of .claude/skills/memory-recall/SKILL.md, "
            f"which is a checkout artifact and not drift:\n{out}"
        )

        lines = lf.split(b"\n")
        assert len(lines) > 45, f"the render is {len(lines)} lines; the mutation has no home past 40"
        lines[44] += b" ZZQUUX"
        skill.write_bytes(b"\n".join(lines).replace(b"\n", b"\r\n"))
        proc = adopt(root, kitdir, "--check")
        out = proc.stdout + proc.stderr
        assert proc.returncode != 0, f"--check greened on real content drift under CRLF:\n{out}"
        assert "ZZQUUX" in out, f"the truncated diff does not name what drifted:\n{out}"

        # The empty-render refusal that comes WITH the normalising seam: without it, an empty
        # render compared to an equally empty Skill is a match, and the leg certifies nothing.
        (kitdir / "SKILL.template.md").write_bytes(b"")
        skill.write_bytes(b"")
        proc = adopt(root, kitdir, "--check")
        out = proc.stdout + proc.stderr
        assert proc.returncode != 0, f"an empty render matched an equally empty Skill:\n{out}"
        assert "EMPTY" in out, out
        return "CRLF -> 0; CRLF + content -> 1 naming it; empty render -> 1"
    finally:
        cleanup(root)


def check_skill_description(text):
    """The Skill AUGMENTS shell `grep` and `git grep`, never replaces or intercepts them. Not
    editorial: this is what keeps the skill off ordinary code search, which they already do
    correctly. `text` is a whole Skill. No search tool is named anywhere in it, the body's fallback
    included, so the skill steers no session to one; the tokens are the description's alone
    (TOOL-dBoundRoles-60 S21). Undecorated, and importing inside the body, so a probe loads this one
    function by `ast` with no import of the module and no suite run (S22)."""
    import re  # noqa: PLC0415 — the function is loaded alone, so the module's import is out of reach
    parts = text.split("---")
    assert len(parts) >= 3, "no YAML frontmatter in the rendered skill"
    named = sorted(set(re.findall(r"\b(?:Grep|Glob)\b", text)))
    assert not named, f"the description names a search tool: {named}"
    for token in ("git grep", "ordinary code search", "ADDS retrieval"):
        assert token in parts[1], f"the description dropped {token!r}"


@check("the rendered Skill augments grep, prints only real flags, and claims no kickoff step")
def test_skill_description_invariants():
    """AC18's three invariants, all of one class: the description is the whole trigger mechanism.

    The flag set is imported from query.py rather than restated here — a second copy of that tuple
    would be an assertion whose two operands share a generator.
    """
    try:
        import query  # noqa: PLC0415 — a no-conf repo makes this a SystemExit, hence the guard
    except SystemExit as exc:
        raise _Skip(f"query.py refused to import here (exit {exc.code})") from None
    root, kitdir = make_repo()
    try:
        copy_extra(kitdir, *SURFACE)
        assert adopt(root, kitdir, "--scaffold").returncode == 0
        text = (root / SKILL_REL).read_text(encoding="utf-8")

        # 1. AUGMENTS shell `grep` and `git grep`, and names neither search tool.
        check_skill_description(text)
        desc = text.split("---")[1]

        # 2. Every flag printed beside an invocation is one query.py parses.
        bad = sorted({
            f
            for line in text.splitlines() if "query.py" in line
            for f in re.findall(r"--[a-z][a-z-]*", line)
            if f not in query.KNOWN_FLAGS
        })
        assert not bad, f"the skill prints flags query.py does not parse: {bad}"

        # 3. No claim about a numbered kickoff step. The kit ships to projects whose kickoff engine
        #    this file cannot read, and upstream's "that skill's Step 3 issues this query itself"
        #    was true there and false here — it suppressed the tool at the one moment it is for.
        # Split on the SENTENCE terminator only. Splitting on `;` too would cut upstream's exact
        # clause ("...is running; that skill's Step 3 issues this query itself.") in half and let
        # the numbered half through with no /session-kickoff token to catch it on — measured.
        sentences = [s for s in re.split(r"(?<=\.)\s+", desc) if "/session-kickoff" in s]
        assert sentences, "the description says nothing about /session-kickoff at all"
        numbered = [s for s in sentences if re.search(r"\bStep\b|\d", s)]
        assert not numbered, f"the description names a kickoff step it cannot verify: {numbered}"

        # 4. No BARE `python` launcher. A stock Debian/Ubuntu adopter without python-is-python3
        #    has python3 and no `python`, so such a line exits 127 — quietly, because this
        #    skill's own guidance says a miss is ordinary and to fall back to shell `grep`. The
        #    whole trigger surface is this file, so one launcher makes the kit look dead.
        bare = [ln.strip() for ln in text.splitlines()
                if re.search(r"\bpython(?!3)\s+\S*query\.py", ln)]
        assert not bare, f"the rendered skill launches query.py with a bare `python`: {bare}"
        launchers = len([ln for ln in text.splitlines() if "query.py" in ln])
        assert launchers >= 2, f"only {launchers} query.py line(s) — the scan is near-vacuous"
        return (f"{len(desc)} B description, {len(sentences)} kickoff clause(s), 0 unknown flags, "
                f"{launchers} python3 launcher(s)")
    finally:
        cleanup(root)


@check("recall-opened.test.sh: the hook records a rank on ANY corpus root")
def test_hook_test():
    bash = resolve_selftest_bash()
    proc = subprocess.run(
        [bash, str(KIT / "recall-opened.test.sh")], capture_output=True, text=True,
    )
    if proc.returncode == 3:
        raise _Skip(proc.stdout.strip() or "recall-opened.test.sh skipped itself")
    assert proc.returncode == 0, f"{proc.stdout}{proc.stderr}"
    tally = [ln for ln in proc.stdout.splitlines() if ln.startswith("----")]
    return (tally[-1].strip("- ") if tally else "passed")


@check("kit version constant and the gov:kit marker agree")
def test_version_marker():
    v = recall_conf.KIT_MEMORY_RECALL_VERSION
    assert re.fullmatch(r"\d+\.\d+", v), f"version {v!r} is not the house two-part X.Y"
    hits = []
    for name in ("README.md", "recall_conf.py"):
        text = (KIT / name).read_text(encoding="utf-8")
        found = re.findall(r"gov:kit memory-recall@(\d+\.\d+)", text)
        assert found, f"no gov:kit marker in {name}"
        hits += [(name, f) for f in found]
    bad = [(n, f) for n, f in hits if f != v]
    assert not bad, f"marker(s) disagree with the constant {v}: {bad}"
    return f"{len(hits)} marker(s) == {v}"


@check("union.py is byte-identical upstream; bench.py matches its recorded digest (one delta)")
def test_verbatim_files():
    """Not a diff against upstream (no adopter has that repo) — a diff against the recorded digest.

    `union.py` carries no coupling on the query path, so it is re-pulled WHOLESALE on an upstream
    fix rather than merged, with its ONE recorded fork re-applied: it calls `B.build_fts_rows` where
    upstream calls `B.build_index`, TOOL-dTotalRecall-21's rename (TOOL-dTotalRecall-43 S27). Any other
    unexplained edit there means somebody forked it without saying so.

    **`bench.py` IS forked, by one hunk.** `TOOL-dTracedLattice-7` made `run_rm3`'s expansion-term
    selection independent of `PYTHONHASHSEED`; the file's own header says so. So a red here on
    `bench.py` does NOT mean "re-pull it wholesale" — that would revert the fix and this pin would
    then go GREEN over the revert. It means the digest and the file disagree: re-read the header,
    keep the delta, and re-stamp. This label used to instruct the wholesale re-pull, and it is the
    line an operator reads at the exact moment the pin reds.
    """
    pins = json.loads((KIT / "verbatim.json").read_text(encoding="utf-8"))
    bad = []
    for name, want in sorted(pins.items()):
        raw = (KIT / name).read_bytes().replace(b"\r\n", b"\n")
        got = hashlib.sha256(raw).hexdigest()[:16]
        if got != want:
            bad.append(f"{name}: {got} != {want}")
    assert not bad, "; ".join(bad)
    return f"{len(pins)} file(s) unmodified: {', '.join(sorted(pins))}"


@check("the whole selftest passes from the ADOPTER layout (kit at <root>/memory-recall/)")
def test_adopter_layout():
    """The layout the runbook ships, on the merge bar — because a gate green only in the repo that
    authored it is the third-shape defect this kit exists to prevent.

    WIRE §3c step 1 fixes the adopter's kit dir at `memory-recall/` and §3c step 3 makes this file a
    standing gate leg there, so every arm has to hold in that spelling; one fixture named for it was
    enough to red the adopter's merge bar on arrival. Nested exactly one level: the child sees
    MRECALL_NESTED and skips this arm, so the recursion terminates.
    """
    if os.environ.get("MRECALL_NESTED"):
        raise _Skip("nested run — the outer selftest owns this arm")
    root, kitdir = make_repo(kitname="memory-recall")
    try:
        # The WHOLE kit, not just SHIPPED: the surface arms read README.md, verbatim.json, the
        # template and the hook test from their own kit dir.
        shutil.copytree(KIT, kitdir, ignore=shutil.ignore_patterns("__pycache__"), dirs_exist_ok=True)
        smerge = settings_merge_src()
        if smerge is not None:
            # Beside the kit, for the same reason as the arm above: the nested run's own
            # `settings_merge_src` resolves against ITS kit's parent, which is this root.
            shutil.copyfile(smerge, root / "settings-merge.py")
        proc = subprocess.run(
            [sys.executable, str(kitdir / "selftest.py")], cwd=str(root),
            env=dict(os.environ, MRECALL_NESTED="1"), capture_output=True, text=True,
        )
        tally = [ln for ln in proc.stdout.splitlines() if ln.startswith("----")]
        bad = [ln for ln in proc.stdout.splitlines() if ln.startswith("FAIL")]
        assert proc.returncode == 0, (
            f"exit {proc.returncode} from {kitdir.name}/selftest.py:\n"
            + "\n".join(bad or proc.stdout.splitlines()[-5:]) + proc.stderr[-500:]
        )
        return (tally[-1].split(":", 1)[-1].strip() if tally else "exit 0") + " in the adopter layout"
    finally:
        cleanup(root)


# ------------------------------------------------------------------------------------ the runner


@check("a DECLARED conf source reaches the corpus as chunks, and un-declaring returns it")
def test_declared_sources_reach_the_corpus():
    """S6's reproduction, as an arm. The corpus is rooted at MEMORY_ROOT, so a constraint DECLARED in
    a conf was unreachable by construction — a query for a declared budget returned everything that
    mentioned it and never the declaration. Both directions must MOVE the chunk count, because
    "declared" and "not declared" resolving to the same number is the whole defect.
    """
    root, kitdir = make_repo()
    conf = root / ".memory-tree.conf"
    (root / "extra.conf").write_text(
        "# A budget with its justification ABOVE it, which is where this tree puts one.\n"
        "# It was raised once, deliberately, when two binding documents grew in one merge.\n"
        'WIDGET_CEILING="4242"\n', encoding="utf-8", newline="\n")
    try:
        base = index_of(run(root, kitdir, *Q))
        assert base[2] > 0, base
        conf.write_text(CONF + '\nRECALL_EXTRA_SOURCES="extra.conf"\n', encoding="utf-8", newline="\n")
        wide = index_of(run(root, kitdir, *Q))
        assert wide[2] > 0, f"declaring a source re-extracted nothing: {wide}"
        assert wide[1] > base[1], f"chunks did not grow: {base[1]} -> {wide[1]}"
        assert wide[0] == base[0], f"records MOVED; declarations must be chunks only: {wide[0]}"
        conf.write_text(CONF, encoding="utf-8", newline="\n")
        back = index_of(run(root, kitdir, *Q))
        assert back[2] > 0, f"un-declaring re-extracted nothing: {back}"
        assert back[1] == base[1], f"the corpus did not return to its pre-widening size: {back[1]}"
        return f"chunks {base[1]} -> {wide[1]} -> {back[1]}, records held at {base[0]}"
    finally:
        cleanup(root)


@check("a declared source that does not exist is skipped with a line, not a crash")
def test_declared_source_absent_is_skipped():
    """A declared file that does not exist is SKIPPED with a line, not a crash. An adopter renames a
    conf and the index must keep building; a glob would have said nothing at all, which is the
    vacuous-selector shape a declared list exists to avoid.
    """
    root, kitdir = make_repo()
    conf = root / ".memory-tree.conf"
    try:
        conf.write_text(CONF + '\nRECALL_EXTRA_SOURCES="no/such/file.conf"\n',
                        encoding="utf-8", newline="\n")
        proc = run(root, kitdir, *Q)
        got = index_of(proc)
        assert proc.returncode == 0, proc.stderr
        # The skip goes to STDERR: it is a diagnostic about the corpus, not part of an answer.
        assert "absent, skipped" in proc.stderr, f"the skip was silent: {proc.stderr[:400]}"
        return f"index built with an absent declared source ({got[1]} chunks)"
    finally:
        cleanup(root)


@check("an UNDECLARED repo-root file stays out of the corpus")
def test_undeclared_file_stays_out():
    """A repo-root file NOT named in RECALL_EXTRA_SOURCES is absent from the corpus. Without this the
    widening could be a glob wearing a declared list's name, and nobody would notice.
    """
    root, kitdir = make_repo()
    conf = root / ".memory-tree.conf"
    (root / "declared.conf").write_text('# declared\nALPHA="1"\n', encoding="utf-8", newline="\n")
    (root / "undeclared.conf").write_text('# undeclared\nBETA="2"\n', encoding="utf-8", newline="\n")
    try:
        conf.write_text(CONF + '\nRECALL_EXTRA_SOURCES="declared.conf"\n',
                        encoding="utf-8", newline="\n")
        one = index_of(run(root, kitdir, *Q))
        conf.write_text(CONF + '\nRECALL_EXTRA_SOURCES="declared.conf undeclared.conf"\n',
                        encoding="utf-8", newline="\n")
        two = index_of(run(root, kitdir, *Q))
        assert two[1] > one[1], (
            f"naming a second file did not add its declaration: {one[1]} -> {two[1]} — "
            "so membership is not actually driven by the declared list")
        return f"declared-only {one[1]} chunks, both {two[1]}"
    finally:
        cleanup(root)



@check("RECALL_EXCLUDE: a live line answers, its archived versioned copies do not, blank returns them")
def test_exclude_leaves_a_live_line_answering():
    """TOOL-aMendedFleet-27 S5. Archived versioned snapshots restate a live rule in superseded text,
    and a charter question returned them at alternate ranks. The property is two-sided: declared,
    the live line is IN the hits and no copy is; blank, the copies come back - so the exclusion is
    the declaration's doing and not some other filter's, and the live hit proves the query matched.
    """
    root, kitdir = make_repo()
    conf = root / ".memory-tree.conf"
    rule = "Every frumious bandersnatch is muzzled before the vorpal audit begins.\n"
    files = {"memory/guides/live.md": "# Live guide\n\n" + rule,
             "memory/archive/guide-v-1-0.md": "# Guide v1.0\n\n" + rule,
             "memory/archive/guide-v-1-1.md": "# Guide v1.1\n\n" + rule}
    for rel, body in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(body, encoding="utf-8", newline="\n")
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True, capture_output=True)
    q = ("what must happen to the bandersnatch before the audit", "--terms",
         "frumious bandersnatch muzzled vorpal audit")
    copies = ("memory/archive/guide-v-1-0.md", "memory/archive/guide-v-1-1.md")
    try:
        conf.write_text(CONF + 'RECALL_EXCLUDE="memory/archive/*-v-[0-9]*-[0-9]*.md"\n',
                        encoding="utf-8", newline="\n")
        on = run(root, kitdir, *q)
        assert "memory/guides/live.md" in on.stdout, f"the live line did not answer:\n{on.stdout}"
        leaked = [c for c in copies if c in on.stdout]
        assert not leaked, f"declared, the copies still answered: {leaked}"
        assert "matches no corpus path" not in on.stderr, on.stderr
        conf.write_text(CONF + 'RECALL_EXCLUDE=""\n', encoding="utf-8", newline="\n")
        off = run(root, kitdir, *q)
        back = [c for c in copies if c in off.stdout]
        assert back == list(copies), f"blank, the copies did not return: {back}\n{off.stdout}"
        return "declared: live only; blank: live + both copies"
    finally:
        cleanup(root)


@check("the ONE walk still serves two callers: untracked visible to query, absent at a rev")
def test_one_walk_two_callers():
    """S5. The two enumerators existed because the query path must see a note written this session
    and the measurement path must stay pinnable to a rev. Collapsing them into one function is only
    correct if BOTH halves survive, and a refactor that quietly unified them would pass a one-sided
    check — so this asserts the DIFFERENCE, not the sameness.
    """
    import os, sys, importlib
    root, kitdir = make_repo()
    cwd = os.getcwd()
    try:
        sys.path.insert(0, str(kitdir))
        E = importlib.import_module("extract")
        importlib.reload(E)
        (root / "memory" / "uncommitted-note.md").write_text(
            "# a note written this session\n", encoding="utf-8", newline="\n")
        os.chdir(root)
        live = E.corpus_files(root, include_untracked=True)
        tracked = E.corpus_files(root)
        rel = "memory/uncommitted-note.md"
        assert rel in live, f"the query path cannot see an uncommitted note: {live}"
        assert rel not in tracked, f"the measurement path sees an untracked file: {tracked}"
        return f"query sees {len(live)} file(s), measurement sees {len(tracked)}"
    finally:
        os.chdir(cwd)
        # `reload` re-executes the ONE module object `query` also holds, from the fixture's copy;
        # left there, every later in-process arm ran a kit whose directory `cleanup` deletes, and
        # anything resolving a sibling from `extract.__file__` looked beside nothing
        # (TOOL-aRepatriatedFork-40). Put the kit's own source back.
        sys.path.remove(str(kitdir))
        importlib.reload(E)
        cleanup(root)



# ==================================================================================================
# THE INSTRUMENT'S OWN BEHAVIOUR — ported from adopter ic `scripts/recall/selftest.py` (2026-08-24).
#
# WHY THIS BLOCK EXISTS. `bench.py` and `union.py` are byte-identical between the two trees and
# `verbatim.json` pins both by digest, so `t_verbatim_files` proves the bytes have not moved and
# NOTHING here proved they still behave. Same for the half of `query.py` that has not forked:
# `emit`, `parse` and `render`, and `query_expr` and `rrf`, now memory-tree's `record_find.py`'s
# (TOOL-dTotalRecall-43 S34), diff to ZERO changed lines against adopter ic's copy.
# A digest is not a check of behaviour; these are. Every arm below either drives a verbatim file or
# drives a query.py function that is byte-identical to the one it was written against.
# (Since TOOL-aGraftedHelix-4, `render` and `emit` also print the supersession tag, `query.py`'s
# eighth forked construct; the arms below were written against the unforked bodies and still drive
# everything else in them.)
# (Since TOOL-dTotalRecall-9, `query_expr`, `rrf`, `run_rollup`, `derive_supersession_order` and the
# fusion live in memory-tree's `record_find.py`, the record finder's own ranking, and `query.py` imports
# them back, so every `QRY.<name>` below still drives them. Their bodies are adopter ic's bar one module
# prefix: the term rules are read from `id_grammar`, the module `bench` re-exports them from.)
#
# WHAT WAS REPATHED, and it is only ever one of three things: adopter ic's `_throwaway_repo()` becomes
# gov's `make_repo()` plus `run()` over the fixture's own copy of the kit, for every arm that drives
# `query.main` (the note where `run_in_repo()` used to be says why it is not a chdir any more); an
# `ARCH-` id becomes a `TOOL-` id from this repo's conf;
# and a `memory/architecture/...` path becomes a `<MEMORY_ROOT>/tooling/...` one. No assertion was
# weakened and no measurement re-derived — the figures quoted in these docstrings were measured on
# adopter ic's corpus and are cited as PROVENANCE for why an arm exists, never asserted here.
#
# ONE EDIT THAT IS NOT A REPATH, disclosed because the sentence above would otherwise hide it:
# `test_rrf_is_rank_based_not_score_based`'s docstring is REWRITTEN, not repathed. adopter ic's reads
# "a document ranked 1 by the small set and absent from the large one must beat one ranked 3 by
# both", which is the opposite of what its own assertions check. Gov's wording matches the arm.
# The upstream copy is the one to fix; this is noted rather than silently carried.
#
# AND ONE PRECISION ON "BYTE-IDENTICAL": `bench.py` and `union.py` are identical after CRLF
# normalisation, not raw. Gov's worktree copies are CRLF and adopter ic's are LF, so their raw sha256
# differs; `diff --strip-trailing-cr` reports zero in both directions, and `t_verbatim_files`
# strips CRLF before hashing, so the kit's own arm and this claim agree. A reader who checks with
# `sha256sum` alone will not reproduce it, which is why the qualifier is here.
#
# `query` is bound to `QRY` and never to `Q`, in every arm below: `Q` is this file's standard query
# argv tuple, and shadowing it turned `run(root, kitdir, *Q)` into "Value after * must be an
# iterable, not module" across twelve unrelated arms before the alias was changed.
#
# WHAT WAS DELIBERATELY LEFT UPSTREAM: the id-grammar and anchor-shape arms. Those are precisely the
# arms this kit's four anchor regexes and its H1-is-not-an-anchor rule still lack — but every one of
# their fixtures is an adopter ic id embedded in its row shape, and rewriting them in this
# conf's vocabulary is authoring a new arm rather than moving one. They are worth purpose-writing
# here as separate work.
#
# One more piece of this contribution does not live in this block: `SELFTEST_ARMS` and
# `check_provenance_chain`, up beside the harness, ported from adopter ic's `scripts/check_recall.py`.
# ==================================================================================================


# `run_in_repo()` lived here: a chdir into the throwaway repo, for arms that called `query.main` IN
# PROCESS. It stopped isolating anything when main's `recall_conf.repo_root()` began anchoring on
# the kit's own file instead of the CWD (TOOL-aCollapsedScan-7), so an in-process query from a
# fixture resolved THIS repo and logged into the live query log. Measured on 2026-09-22 when main
# was merged into this branch: four arms found no fixture log, four synthetic rows reached the live
# one, and the byte-identity row at the end of `main()` still read ok, because it hashes after every
# arm has already run at import. Each arm below that drives `query.main` now runs the FIXTURE's copy
# of the kit through `run()`, which anchors there because that is where the copy lives.


def seed_records(root: pathlib.Path, n: int = 14) -> None:
    """Enough distinct records sharing one coined term that a query returns well over RESULT_CAP.

    H2 anchors, not H1: `A_HEADING` is `#{2,6}` on purpose, so an H1 fixture would extract zero
    records and the arms below would grade a chunks-only corpus without saying so.
    """
    d = root / resolve_memory_root() / "tooling"
    d.mkdir(parents=True, exist_ok=True)
    for i in range(n):
        (d / f"note{i}.md").write_text(
            f"## TOOL-aZylo-{i} — zylophone latch {i}\n\nThe zylophone latch drifts on flush {i}.\n",
            encoding="utf-8", newline="\n",
        )


def read_log_rows(root: pathlib.Path) -> list[dict]:
    import query as QRY
    raw = QRY.log_path(root).read_text(encoding="utf-8").splitlines()
    return [json.loads(x) for x in raw if x.strip()]


def build_synthetic_log(days: int = 2, per_day: int = 3, first_qid: int = 1) -> list[dict]:
    """Deterministic rows over REAL consecutive dates.

    An earlier version formatted the day as `2026-08-{d+1:02d}`, which the export truncates back to
    ten characters — so day 100 collapsed onto day 10 and a "600 day" fixture held 99. No wall clock
    here: the base date is fixed, so two runs produce identical rows.
    """
    base = datetime.date(2026, 1, 1)
    rows, qid = [], first_qid
    for d in range(days):
        for i in range(per_day):
            rows.append({
                "qid": qid,
                "at": f"{base + datetime.timedelta(days=d)}T0{i}:00:00+00:00",
                "type": "query",
                "query": f"why does the widget latch drift on flush number {qid}",
                "terms": ["zylophone", "latch", "flush"],
                "rewritten": True,
                "bytes_emitted": 1000 + qid,
                "worktree": "C:/t/wt" if i else None,
                "n_hits": 30,
                "n_shown": 4,
                "results": [{"set": "records", "id": "TOOL-001",
                             "path": f"{resolve_memory_root()}/tooling/DECISIONS.md", "line": 1}],
            })
            qid += 1
    return rows


@check("bench: a chunk is credited for an id it ANCHORS, never for merely sharing its file")
def test_chunk_matching():
    """Path-only matching credits all ~40 chunks of a long file for one hit and inflates recall."""
    import bench as B
    docs = [
        {"path": f"{resolve_memory_root()}/x.md", "text": "unrelated prose about caching"},
        {"path": f"{resolve_memory_root()}/x.md", "text": "## TOOL-123 — sanitize at every write path"},
        {"path": f"{resolve_memory_root()}/other.md", "text": "TOOL-123 is cited here but not anchored"},
    ]
    anchors = {"TOOL-123": [f"{resolve_memory_root()}/x.md"]}
    got = B.expected_hits(docs, {"expected_ids": ["TOOL-123"], "expected_paths": []}, anchors)
    assert got == {1}, f"chunk matching credited the wrong docs: {got}"
    return "1 of 3 documents credited"


@check("bench: r@k, f@k, rr and b@k over a synthetic ranking")
def test_scoring():
    import bench as B
    docs = [{"text": "a" * 100} for _ in range(10)]
    ks = [1, 5, 10]
    # target at rank 3 -> miss at k=1, hit from k=5, RR = 1/3
    s = B.score(docs, [9, 8, 2, 7, 6, 5, 4, 3, 1, 0], {"T": {2}}, ks)
    assert s["r@1"] == 0.0 and s["r@5"] == 1.0 and abs(s["rr"] - 1 / 3) < 1e-9, s
    assert s["b@5"] == 500, s
    # full@k = every TARGET covered; two targets, the second only reachable by k=10
    s2 = B.score(docs, list(range(10)), {"A": {2}, "B": {9}}, ks)
    assert s2["f@5"] == 0.0 and s2["f@10"] == 1.0, s2
    # a query that misses entirely scores RR 0, not a crash
    s3 = B.score(docs, [0, 1], {"T": {5}}, ks)
    assert s3["rr"] == 0.0 and s3["r@10"] == 0.0, s3
    return "r@k, f@k, rr and b@k all move on the cases that should move them"


@check("bench: full@k counts TARGETS, not the documents that satisfy them")
def test_full_at_k_counts_targets_not_documents():
    """One target satisfied by 5 chunks needs ONE of them retrieved, not all five.

    Requiring every matching document measured full@20 at 0.03 against a published 0.66 — a metric
    bug that reads as a catastrophic result rather than as a broken instrument.
    """
    import bench as B
    docs = [{"text": "x" * 50} for _ in range(10)]
    s = B.score(docs, [4], {"TOOL-1": {0, 1, 2, 3, 4}}, [1])
    assert s["f@1"] == 1.0, f"full@k demanded every matching doc, not one per target: {s}"
    two = {"TOOL-1": {0, 1}, "TOOL-2": {7}}
    assert B.score(docs, [1], two, [1])["f@1"] == 0.0, "second target was not required"
    assert B.score(docs, [1, 7], two, [2])["f@2"] == 1.0, "both targets covered but full@2 failed"
    return "one target, five satisfying chunks, one retrieved -> full@1 = 1.0"


@check("bench: FTS5 punctuation is query SYNTAX — a hostile question is a miss, never a crash")
def test_fts_query_safety():
    import sqlite3
    import bench as B
    db = B.build_fts_rows(sqlite3.connect(":memory:"), "d", [
        {"id": "TOOL-1", "path": "a.md", "text": 'a missing "use client" directive breaks it'},
        {"id": "TOOL-2", "path": "b.md", "text": "unrelated content about pagination"},
    ])
    for q in ['why does "use client" break?', "c++ AND OR NEAR(", "-- ; DROP", "", "???"]:
        B.run_fts(db, q, 5, False)  # must not raise
    hits = B.run_fts(db, 'missing "use client" directive', 5, False)
    assert 0 in hits, f"quoted-phrase query failed to retrieve its document: {hits}"
    return "5 hostile strings survived, the quoted phrase still retrieves"


@check("bench: the alias column is separate, searchable, and weighted below the body")
def test_alias_column_is_separate_and_downweighted():
    """Moving alias text to its own column does NOT reduce dilution — FTS5's bm25() normalises by
    total row length across all columns, so the denominator is unchanged, and it measured identical
    to inline at every k. What the column buys is an independent WEIGHT, and the sweep put the
    useful range well below 1.0: at 1.0 the layer costs r@10 a point, at 16.0 it costs six.
    """
    import sqlite3
    import bench as B
    assert 0 < B.ALIAS_WEIGHT < 1.0, f"alias weight {B.ALIAS_WEIGHT} outside measured-good range"
    docs = [
        {"id": "TOOL-1", "path": "a.md", "text": "sanitize at every write path"},
        {"id": "TOOL-2", "path": "b.md", "text": "unrelated pagination content"},
    ]
    assert B.run_fts(B.build_fts_rows(sqlite3.connect(":memory:"), "d", docs), "sanitize write path", 5,
                     False) == [0]
    # the same corpus with an alias block must still retrieve, now also by the bridge text
    docs[1] = {**docs[1], "alias": "why does my saved markup come back mangled"}
    db2 = B.build_fts_rows(sqlite3.connect(":memory:"), "d", docs)
    assert 1 in B.run_fts(db2, "saved markup mangled", 5, False), "alias column is not searchable"
    assert B.run_fts(db2, "sanitize write path", 5, False)[0] == 0, "alias displaced a body hit"
    return f"ALIAS_WEIGHT={B.ALIAS_WEIGHT}, searchable, and it does not displace a body hit"


@check("union: an ensemble spec is a spec, and a Windows path is not one")
def test_ensemble_arg_grammar():
    """A Windows path's drive letter must not parse as a document set (it did: set "C")."""
    import union as U
    for good in (
        "records:fts5",
        "records:fts5+chunks:fts5",
        "spine:rm3+chunks:fts5w",
        "records:embed+chunks:fts5",  # optional-stack substrates are valid names too
        "records:hybrid2",
    ):
        assert U.is_ensemble(good), f"valid ensemble rejected: {good}"
    for bad in (
        "C:/Users/x/out.json",
        "C:\\Users\\x\\out.json",
        "--json",
        "20",
        "records:word2vec",  # substrate this harness does not implement
        "bogus:fts5",
        "records",
    ):
        assert not U.is_ensemble(bad), f"non-ensemble accepted: {bad}"
    return "5 specs accepted, 7 non-specs rejected including both drive-letter forms"


@check("union.SUBS is a subset of what bench.rank_with can dispatch")
def test_substrate_dispatch_is_total():
    """The one arm spanning BOTH verbatim files. A drift between them is silent today: an ensemble
    naming a substrate `rank_with` cannot dispatch scores zero and reports it as a result.
    """
    import bench as B
    import union as U
    known = set(B.LEXICAL) | set(B.ROLLUP) | set(B.DENSE) | set(B.HYBRID)
    for s in U.SUBS:
        assert s in known, f"union advertises substrate {s!r} that rank_with cannot dispatch"
    assert B.rank_with("nope", [], None, None, "q", 5) is None, "unknown substrate must return None"
    return f"{len(U.SUBS)} advertised substrates, all dispatchable"


@check("bench: rollup keeps ONE chunk per parent, and a chunk with no record rolls up to its file")
def test_rollup_dedupes_by_parent():
    import sqlite3
    import bench as B
    docs = [
        {"path": "a.md", "rec": "TOOL-1", "text": "alpha beta"},
        {"path": "a.md", "rec": "TOOL-1", "text": "alpha gamma"},
        {"path": "a.md", "rec": "TOOL-2", "text": "alpha delta"},
        {"path": "b.md", "text": "alpha epsilon"},  # no rec -> falls back to path
    ]
    assert B.parent_of(docs[0]) == "TOOL-1"
    assert B.parent_of(docs[3]) == "b.md", "a chunk with no record must roll up to its file"
    rolled = B.run_rollup(B.build_fts_rows(sqlite3.connect(":memory:"), "d", docs), docs, "alpha", 4)
    parents = [B.parent_of(docs[i]) for i in rolled]
    assert len(parents) == len(set(parents)), f"rollup returned duplicate parents: {parents}"
    assert len(parents) == 3, f"expected 3 distinct parents, got {parents}"
    return "4 chunks, 3 distinct parents"


@check("bench.build_fts_rows writes on the connection it is handed, a fresh table numbered from 0")
def test_fts_rows_number_from_zero_on_the_handed_connection():
    """Every benchmark substrate reads a hit back as an index into its `docs` list, so a fresh table
    must number its rows 0..n-1 in order, on the connection the caller handed -- an in-memory one for
    every bench and union run. A second call appends after the highest rowid, which is how the
    shared index's tables take one pair's rows after another's (TOOL-dTotalRecall-21 S1), and the
    `id` column folds a chunk's `rec` in, the key `query.run_rollup` reads."""
    import sqlite3
    import bench as B
    con = sqlite3.connect(":memory:")
    docs = [{"id": "TOOL-1", "path": "a.md", "line": 3, "text": "alpha"},
            {"rec": "TOOL-2", "path": "a.md", "line": 9, "text": "alpha beta"}]
    assert B.build_fts_rows(con, "d", docs) is con, "the builder did not return the connection it was handed"
    assert [r for (r,) in con.execute("SELECT rowid FROM d ORDER BY rowid")] == [0, 1]
    B.build_fts_rows(con, "d", docs[:1], path="b.md", blob="b1", digest="g1")
    rows = con.execute("SELECT rowid, path, blob, digest, id, line FROM d ORDER BY rowid").fetchall()
    assert rows == [(0, "a.md", "", "", "TOOL-1", 3), (1, "a.md", "", "", "TOOL-2", 9),
                    (2, "b.md", "b1", "g1", "TOOL-1", 3)], rows
    return "rowids 0, 1 then 2 on the handed connection; the key columns and the rec fold held"


@check("query_expr refuses an all-stopword question and phrases an id adjacently")
def test_query_expr_refuses_empty_and_phrases_ids():
    """Two defects the CLI would otherwise inherit from `match_expr`.

    1. `match_expr` falls back to `'"the"'` on an empty term set, so "how do I do it" returns
       arbitrary documents presented as answers. `query_expr` returns None and the CLI refuses.
    2. `terms()` drops the numeric half of an id, so `TOOL-169` searches as `tool`. The id must
       reach FTS5 as an adjacency PHRASE.
    """
    import query as QRY
    assert QRY.query_expr("how do I do it") is None, "an all-stopword question must not build a query"
    assert QRY.query_expr("") is None

    expr = QRY.query_expr("what is TOOL-169")
    assert expr is not None
    assert '"tool 169"' in expr, f"id not phrased into the expression: {expr}"
    assert '"what"' not in expr, "stop words must still be dropped from the plain half"

    # A supplied term that terms() would destroy survives verbatim.
    expr2 = QRY.query_expr("stale index", ["c++", "422", "db"])
    for t in ('"c++"', '"422"', '"db"'):
        assert t in expr2, f"supplied term {t} lost from {expr2}"
    return "stopword-only refused, id phrased, three destroyable terms survived"


@check("rrf fuses on RANKS, so cross-set agreement outranks a strong position in one set")
def test_rrf_is_rank_based_not_score_based():
    """The two indexes' `bm25()` values are not comparable, so fusion must use RANKS only.

    Pinned with a case where a raw score merge would order differently: a document ranked 3 by BOTH
    sets must beat one ranked 1 by a single set.
    """
    import query as QRY
    recs = [
        {"set": "records", "path": "a.md", "line": 1, "id": "TOOL-1", "text": ""},
        {"set": "records", "path": "b.md", "line": 1, "id": "TOOL-2", "text": ""},
        {"set": "records", "path": "c.md", "line": 1, "id": "TOOL-3", "text": ""},
    ]
    chunks = [
        {"set": "chunks", "path": "z.md", "line": 9, "id": "", "text": ""},
        {"set": "chunks", "path": "y.md", "line": 9, "id": "", "text": ""},
        {"set": "chunks", "path": "c.md", "line": 1, "id": "", "text": ""},
    ]
    fused = QRY.rrf([recs, chunks])
    order = [(h["path"], h["line"]) for h in fused]
    # c.md is rank 3 in BOTH sets (2/63 = 0.0317) and beats a.md, rank 1 in one set (1/61 = 0.0164).
    # That IS the property being bought, and it is exactly what a raw bm25 concatenation cannot do.
    assert order[0] == ("c.md", 1), f"a doc hit by BOTH sets must lead the fusion, got {order}"
    assert order[1] == ("a.md", 1), f"rank-1 of one set must come next, got {order}"
    # The record-level view wins the merge, because it is the one carrying the id.
    assert fused[0]["id"] == "TOOL-3", "the record view of a shared passage must survive the merge"
    return "agreement at rank 3 beat rank 1 of one set; the record view carried the id"


@check("the rrf key separates two windows of ONE section, and still merges one passage")
def test_rrf_key_separates_two_windows_of_one_section():
    """A chunk's `line` is its SECTION's start, so windows of one section share (path, line).

    Keyed on (path, line) alone, 47 696 of 71 359 chunks collided upstream: distinct passages were
    dropped from the answer, and each collision was scored as cross-set AGREEMENT, inflating the
    fused recall figure a merge-bar leg pins.
    """
    import query as QRY
    same_section = [
        {"set": "chunks", "path": "a.md", "line": 5, "id": "", "text": "first window text here"},
        {"set": "chunks", "path": "a.md", "line": 5, "id": "", "text": "second window, different"},
    ]
    assert len(QRY.rrf([same_section])) == 2, "two windows of one section collapsed"

    # And a record and a chunk that genuinely ARE the same passage still merge, which is the
    # cross-set agreement RRF exists for.
    shared = "the latch closes on flush and the guard rejects a stale write"
    merged = QRY.rrf([
        [{"set": "records", "path": "b.md", "line": 9, "id": "TOOL-1", "text": shared}],
        [{"set": "chunks", "path": "b.md", "line": 9, "id": "", "text": shared}],
    ])
    assert len(merged) == 1 and merged[0]["id"] == "TOOL-1", "the same passage must still merge"
    return "two windows stay two; one passage across two sets stays one"


@check("emit: the byte budget bounds emission, names its overflow, and beats full documents")
def test_budget_bounds_emission_and_beats_full_documents():
    """Three properties, each of which was an acceptance criterion that could not fail as written:
    emission never exceeds the budget except for a lone first hit that does not fit; the
    `shown N of M` truncation line is reachable; and snippets actually cost less than whole
    documents on the SAME ranked pool — comparing emission to a fixed 70 KB could never fail,
    because the budget caps emission below it by construction.
    """
    import query as QRY
    hits = [
        {
            "set": "records",
            "id": f"TOOL-{i:03d}",
            "path": f"{resolve_memory_root()}/tooling/area{i}.md",
            "line": i,
            "snippet": "…the latch closes on flush and the guard rejects a stale write…",
            "text": "the latch closes on flush and the guard rejects a stale write. " * 40,
        }
        for i in range(1, 21)
    ]
    q = "latch guard stale write"

    for budget in (600, 2_000, 20_000):
        text, shown, spent, overflow, snippets = QRY.emit(hits, q, budget)
        # Snippets are separated by a blank line, pointers by none, and one blank line splits them.
        seps = max(0, snippets - 1) + (1 if shown > snippets else 0)
        assert spent == len(text.encode()) - seps, "accounting must match the emission"
        if shown > 1:
            assert spent <= budget, f"emitted {spent} B over a {budget} B budget"
        assert shown >= 1, "a budget must never emit an empty list while hits exist"

    # A budget below one hit emits exactly that hit and reports the overflow.
    _, shown, _, overflow, _ = QRY.emit(hits, q, 10)
    assert shown == 1 and overflow > 0, "a lone oversized hit is emitted and its overflow named"

    # Truncation is reachable, which a default-budget-only test would never show. Pointers are
    # cheap, so the budget must be small enough that even they cannot reach hit 20.
    _, shown, _, _, _ = QRY.emit(hits, q, 600)
    assert shown < len(hits), "the shown-N-of-M path must be exercised by some budget"

    # Snippets against whole documents, same pool, same budget ceiling raised out of the way.
    _, _, snip_b, _, _ = QRY.emit(hits, q, 10_000_000)
    _, _, full_b, _, _ = QRY.emit(hits, q, 10_000_000, full=True)
    assert snip_b <= 0.4 * full_b, f"snippets cost {snip_b} B against {full_b} B for full documents"
    return f"snippets {snip_b} B against {full_b} B for the same 20 hits"


@check("emit: snippets stop at SNIPPET_SHARE of the budget and every later hit is a pointer line")
def test_snippet_share_bounds_the_head_and_pointers_keep_the_rest():
    """TOOL-aMendedFleet-31. Twenty equal hits at a budget whose snippet share holds exactly three:
    three snippets, seventeen pointers, a fifth return of 3, every snippet above every pointer. The
    all-snippet emission this replaced prints twenty snippets and returns four values, so it reds
    here. A budget too small for every pointer still truncates, so `shown N of M` stays reachable.
    """
    import query as QRY
    hits = [
        {
            "set": "records",
            "id": f"TOOL-{i:03d}",
            "path": f"{resolve_memory_root()}/tooling/area{i:02d}.md",
            "line": 10 + i,
            "snippet": "…the latch closes on flush and the guard rejects a stale write…",
            "text": "the latch closes on flush and the guard rejects a stale write.",
        }
        for i in range(1, 21)
    ]
    q = "latch guard stale write"
    one = len(f"[1] {QRY.render(hits[0], q)[0]}\n".encode())
    budget = int(3.5 * one / QRY.SNIPPET_SHARE)  # the share holds 3 snippets and not a 4th
    text, shown, spent, _, snippets = QRY.emit(hits, q, budget)
    assert (snippets, shown) == (3, 20), f"{snippets} snippets, {shown} shown at {budget} B"
    ranks = [ln for ln in text.splitlines() if ln.startswith("[")]
    assert len(ranks) == 20, f"{len(ranks)} hit lines for 20 hits"
    bodies = [i for i, ln in enumerate(text.splitlines()) if ln.startswith("    ")]
    assert len(bodies) == 3 and max(bodies) < text.splitlines().index(ranks[3]), "a snippet follows a pointer"
    assert ranks[3] == QRY.render_pointer(hits[3], 4), f"pointer line is {ranks[3]!r}"
    assert spent <= budget
    _, small, _, _, _ = QRY.emit(hits, q, int(1.2 * one / QRY.SNIPPET_SHARE))
    assert 1 <= small < 20, f"a budget too small for every pointer showed {small} of 20"
    return f"3 snippets + 17 pointers in {spent} B of {budget} B; {small} of 20 at the small budget"


@check("supplied --terms bypass terms() verbatim, and the refusal LEADS with --terms")
def test_rewrite_terms_are_required_and_survive_verbatim():
    """The rewrite argument grammar, and the defect that made its central mechanism inert.

    Supplied terms must NOT go through `bench.terms()`. Reproduced: `match_expr("c++ db ui 422")`
    returns `'"the"'` — every coined token deleted — and `db`, `ui`, `422`, `c++`, `nh3` and every
    id are exactly what a rewriter produces. A test using only survivable terms would pass without
    the feature existing, so this one uses terms that `terms()` destroys.
    """
    import bench as B
    import query as QRY
    assert B.match_expr("c++ db ui 422") == '"the"', (
        "the premise changed: terms() no longer destroys these, so re-derive the bypass")
    expr = QRY.query_expr("stale editor save", ["c++", "db", "ui", "422", "nh3", "TOOL-169"])
    for t in ('"c++"', '"db"', '"ui"', '"422"', '"nh3"', '"tool 169"'):
        assert t in expr, f"supplied term {t} did not survive into {expr}"

    # The refusal must LEAD with --terms. A refusal that leads with the escape hatch teaches the
    # escape hatch, and would still satisfy a criterion that only asked for "a refusal".
    first = next(ln for ln in QRY.REFUSAL.splitlines() if "--" in ln)
    assert "--terms" in first and "--no-terms" not in first, (
        f"the refusal's first flag line must be --terms, got: {first!r}")
    assert "--no-terms" in QRY.REFUSAL, "the measurement escape must still be documented"

    # Contradictory flags are a named error, not a silent preference. Driven inside a throwaway
    # repo: both return before any log write TODAY, and an arm that relies on that is one refactor
    # away from writing to the live log this suite exists to leave alone.
    root, kitdir = make_repo()
    try:
        assert run(root, kitdir, "q", "--terms", "a b", "--no-terms").returncode == 2
        assert run(root, kitdir, "--terms=a", "--no-terms").returncode == 2
    finally:
        cleanup(root)
    return "6 destroyable terms survived; the refusal leads with --terms"


@check("argv is ONE left-to-right scan, and the refusal is reachable and logged")
def test_argv_grammar_and_the_refusal_are_gated():
    """Three defects a closing review found by running the tool, now pinned.

    1. The question picker was "first argv not starting with --", repaired per flag ordering. With
       `--terms` before `--budget`, `query.py --terms "..." --budget 400 "question"` printed
       "33 hits for: 400". A parser repaired per ordering is wrong for the next ordering.
    2. An EMPTY `--terms` bypassed the refusal entirely and logged identically to `--no-terms` —
       the whole mechanism, opt-out by accident.
    3. The refusal itself had no test: deleting the entire `--terms`-required branch left the
       suite green.
    """
    import query as QRY
    q = "how is stored html sanitized"
    t = "sanitize nh3 allowlist write path guard document override"
    for argv in (
        [q, "--terms", t, "--budget", "400"],
        ["--terms", t, "--budget", "400", q],
        ["--budget", "400", "--terms", t, q],
        ["--budget=400", f"--terms={t}", q],
    ):
        flags, pos, err = QRY.parse(argv)
        assert err is None, f"{argv} -> {err}"
        assert pos == [q], f"{argv} resolved the question to {pos!r}, not {q!r}"
        assert flags["--budget"] == "400" and flags["--terms"] == t

    # A value flag with nothing after it is an error, not a silent default.
    _, _, err = QRY.parse([q, "--terms"])
    assert err and "--terms" in err

    # The refusals run the THROWAWAY repo's copy of the kit, because the bare-question arm APPENDS a
    # `refused` row and the kit logs into the repo it sits in. Upstream's un-isolated version wrote
    # one synthetic refusal into the SHARED query log on every gate run on every node: 471 of that
    # log's 489 refusals were this one string, against 18 genuine caller ones.
    root, kitdir = make_repo()
    try:
        assert run(root, kitdir, q).returncode == 2, "a bare question must be refused"
        assert run(root, kitdir, q, "--terms", "").returncode == 2, (
            "an empty --terms must be refused, not treated as none")
        assert run(root, kitdir, q, "--k", "abc", "--no-terms").returncode == 2, (
            "a non-integer --k must refuse")
        assert run(root, kitdir, q, "--k", "-1", "--no-terms").returncode == 2, (
            "a non-positive --k must refuse")
        assert [r for r in read_log_rows(root)
                if r.get("type") == "refused" and r.get("query") == q], (
            "the bare-question refusal no longer logs at all")
    finally:
        cleanup(root)
    return "4 orderings resolve one question; 4 refusals fire and the bare one logs"


@check("the result cap shrinks `results` and does NOT clamp `n_hits`")
def test_result_cap_keeps_the_true_hit_count():
    """A cap applied to the fused list before `len(hits)` is read would make every record claim it
    found 5 things, which is the same log with its one honest number destroyed.
    """
    import query as QRY
    root, kitdir = make_repo()
    try:
        seed_records(root)
        proc = run(root, kitdir, "zylophone latch drift", "--terms", "zylophone latch flush drift")
        assert proc.returncode == 0, f"the query failed: {proc.stderr[-300:]}"
        rec = [r for r in read_log_rows(root) if r.get("type") == "query"][-1]
        assert rec["n_hits"] > QRY.RESULT_CAP, (
            f"fixture too small to test the cap: {rec['n_hits']} hits <= {QRY.RESULT_CAP}")
        assert len(rec["results"]) == QRY.RESULT_CAP, f"results not capped: {len(rec['results'])}"
        assert rec["n_shown"] <= rec["n_hits"]
        return f"{rec['n_hits']} hits, {len(rec['results'])} kept in `results`"
    finally:
        cleanup(root)


@check("shown_paths carries one entry per EMITTED hit, so a rank past the cap is recoverable")
def test_shown_paths_make_every_rank_recoverable():
    """The opened-rank hook can only infer a rank the log recorded.

    `RESULT_CAP` deliberately keeps only the top 5 rich result objects. If that were also the only
    path record, every inferred rank would be clamped to 5 and the log would report "the answer was
    always in the top 5" BY CONSTRUCTION. The fixture is sized so `n_shown` exceeds `RESULT_CAP`;
    otherwise the clamp and the correct behaviour are indistinguishable and this proves nothing.
    """
    import query as QRY
    root, kitdir = make_repo()
    try:
        seed_records(root)
        proc = run(root, kitdir, "zylophone latch drift", "--terms", "zylophone latch flush drift")
        assert proc.returncode == 0, f"the query failed: {proc.stderr[-300:]}"
        rec = [r for r in read_log_rows(root) if r.get("type") == "query"][-1]
        paths = rec.get("shown_paths")
        assert isinstance(paths, list), "shown_paths missing — the hook cannot infer any rank"
        assert rec["n_shown"] > QRY.RESULT_CAP, (
            f"fixture too small: n_shown {rec['n_shown']} <= RESULT_CAP {QRY.RESULT_CAP}, so a "
            "clamped implementation would pass this check")
        assert len(paths) == rec["n_shown"], (
            f"shown_paths has {len(paths)} entries for {rec['n_shown']} emitted hits")
        # Rank order must agree with `results` where the two overlap, or the inferred rank is wrong.
        assert [h["path"] for h in rec["results"]] == paths[: len(rec["results"])], (
            "shown_paths is not in the same rank order as results")
        # The property the hook actually needs: a rank BEYOND the cap is still recoverable.
        assert paths.index(paths[QRY.RESULT_CAP]) + 1 > QRY.RESULT_CAP
        return f"n_shown {rec['n_shown']} against RESULT_CAP {QRY.RESULT_CAP}, every rank recoverable"
    finally:
        cleanup(root)


@check("--export is byte-stable and leaks no raw query text")
def test_export_is_idempotent_and_leaks_no_query_text():
    """The leak arm quantifies over the WHOLE query set, never a sample — but only on questions of
    three tokens or more. A one-word query is vocabulary, not text: grepping for it matches the
    corpus PATHS the export legitimately prints, so an unbounded grep fails a correct export and
    the instinctive repair (check a sample) is the vacuity the criterion exists to prevent.
    """
    import query as QRY
    rows = build_synthetic_log(first_qid=QRY.build_cutoff("a") + 1)
    rows.append({
        "qid": QRY.build_cutoff("a") + 99, "at": "2026-08-02T09:00:00+00:00", "type": "refused",
        "reason": "no-rewrite-terms", "query": "make the editor stop eating my drafts",
    })
    a = QRY.export_text(rows, "a")
    assert a == QRY.export_text(rows, "a"), "export is not byte-stable across two runs on one log"

    leaked = [r["query"] for r in rows
              if len((r.get("query") or "").split()) >= 3 and r["query"] in a]
    assert not leaked, f"raw query text reached the export: {leaked[:2]}"
    # Non-vacuity: the guard must be able to see a leak at all.
    assert any(len((r.get("query") or "").split()) >= 3 for r in rows), "no multi-word query"
    assert rows[0]["query"] in (a + rows[0]["query"]), "the containment test is inert"
    return f"{len(rows)} rows, byte-stable, none of their questions echoed"


@check("--export per-day counts agree with a count that shares no code with the export")
def test_export_day_counts_agree_with_an_independent_count():
    """Comparing generated output to generated output is green by construction — the
    same-generator class this instrument was already caught by once.
    """
    import query as QRY
    rows = build_synthetic_log(days=3, per_day=4, first_qid=QRY.build_cutoff("a") + 1)
    text = QRY.export_text(rows, "a")
    # Days come from the INPUT rows; the counts are hand-derived below. Neither reads the export's
    # grouping, which is the whole point.
    days = sorted({r["at"][:10] for r in rows})
    assert len(days) == 3, f"fixture drifted: {days}"
    for day in days:
        want = sum(1 for r in rows if r["type"] == "query"
                   and r["at"].startswith(day) and r["qid"] > QRY.build_cutoff("a"))
        m = re.search(rf"^\| {day} \| (\d+) \|", text, re.M)
        assert m, f"no row for {day} in the export"
        assert int(m.group(1)) == want, f"{day}: export says {m.group(1)}, hand count {want}"
        assert want == 4, "fixture drifted; the hand count is meant to be 4"
    return "3 days, 4 queries each, hand-counted against the table"


@check("--opened attaches to an EXPLICIT qid, the query prints it, an unknown qid writes nothing")
def test_opened_attaches_to_an_explicit_qid_and_the_query_prints_it():
    """`--opened` had ONE attach point — the last non-`opened` row in a REPO-WIDE log, with no
    session or worktree predicate — and the CLI never printed the qid it had just written, so the
    caller could not name the query they meant. The fix is a KEY, not a filter: measured over the
    live log, the cross-worktree race a filter would close has ZERO instances in 120
    worktree-bearing rows, while the race that does happen is INTRA-worktree (49 of 54 consecutive
    gaps from one checkout under 60 s), where a worktree predicate discriminates nothing.
    """
    root, kitdir = make_repo()
    try:
        seed_records(root)
        proc = run(root, kitdir, "zylophone latch drift", "--terms", "zylophone latch flush")
        assert proc.returncode == 0, f"the query failed: {proc.stderr[-300:]}"
        first = [r for r in read_log_rows(root) if r.get("type") == "query"][-1]["qid"]
        assert f"qid {first}" in proc.stdout, (
            f"the query path never printed its own qid: {proc.stdout[-200:]!r}")

        # A SECOND query moves the last row. Without it the explicit key and the bare fallback
        # resolve to the same qid and the arms below prove nothing.
        assert run(root, kitdir, "zylophone latch flush", "--terms",
                   "zylophone latch drift").returncode == 0
        second = [r for r in read_log_rows(root) if r.get("type") == "query"][-1]["qid"]
        assert second != first, "both queries logged one qid; the arms below prove nothing"

        assert run(root, kitdir, "--opened", "2", "--qid", str(first)).returncode == 0
        rec = [r for r in read_log_rows(root) if r.get("type") == "opened"][-1]
        assert rec["of_qid"] == first, (
            f"--qid {first} recorded against query {rec['of_qid']} — the key was ignored")

        n = len(read_log_rows(root))
        assert run(root, kitdir, "--opened", "1", "--qid", str(second + 999)).returncode == 2, (
            "a qid that is in no log row must be refused, not recorded")
        assert len(read_log_rows(root)) == n, "a dangling --qid still wrote an outcome record"
        return f"qid {first} printed and attachable while {second} was the newest"
    finally:
        cleanup(root)


# ------------------------------------------------------------------- the alias join, end to end
#
# Every fixture below uses ids VERIFIED ABSENT from whatever alias file the kit dir carries —
# `TOOL-777` and `TOOL-778`. The alias source resolves beside the SCRIPT, so a fixture reusing the
# ids `make_repo` seeds would grade REAL alias text in an adopter who authored some, and pass with
# the fixture join broken. This kit ships the alias MECHANISM and no alias DATA, so the guard reads
# as trivially true here — it is written for the tree that has the file, not for the one that does
# not, and it costs one set intersection.

ALIAS_Q = ["why does my widget latch stay shut", "the flush never reopens the latch"]

ALIAS_CORPUS = (
    "# Decisions\n\n"
    "## TOOL-777 — the aliased record\n\nthe latch closes on flush\n\n"
    "## TOOL-778 — the un-aliased record\n\nunrelated pagination content\n"
)


def build_alias_repo():
    """A repo whose ONE corpus file is DURABLE and carries an aliased and an un-aliased record.

    The durable path matters: `spine` selects only `DECISIONS`/`decisions/`-shaped paths, so a
    fixture in a plain `<root>/x.md` would leave spine empty and the "no spine document carries an
    alias key" arm green under every mutation. `make_repo` already writes its corpus to
    `<MEMORY_ROOT>/tooling/DECISIONS.md`, which `extract.DURABLE` matches.
    """
    root, kitdir = make_repo()
    corpus = root / resolve_memory_root() / "tooling" / "DECISIONS.md"
    corpus.write_text(ALIAS_CORPUS, encoding="utf-8", newline="\n")
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True, capture_output=True)
    return root, kitdir


def write_alias_fixture(root: pathlib.Path, rows: list[dict] | None = None) -> pathlib.Path:
    """A fixture aliases file beside a fixture repo, in the shape `load_aliases` reads."""
    p = root / "fixture-aliases.json"
    p.write_text(
        json.dumps(rows if rows is not None else [{"id": "TOOL-777", "questions": ALIAS_Q}]),
        encoding="utf-8", newline="\n",
    )
    return p


def read_jsonl(p: pathlib.Path) -> list[dict]:
    return [json.loads(ln) for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]


@check("the alias join lands on the NAMED record and on nothing else")
def test_alias_join_lands_on_the_named_record_and_only_it():
    """The join reaches a `records` document, over a PINNED fixture population.

    Rev-1 of this criterion quantified over "every record whose id is in the aliases file" — the
    selftest's ids are invented and appear in no aliases file, so the antecedent was never
    satisfied, the universal was vacuously true, and its own stated mutation could not fire. This
    names the matched id, pins the exact text, and pins the negative case.

    Mutation: delete the `join_aliases` call in `extract.main` -> the alias assert reds.
    """
    import extract as E
    committed = E.load_aliases()[0]
    assert not ({"TOOL-777", "TOOL-778"} & set(committed)), (
        "the fixture ids are in the shipped aliases file, so this check would grade real text")

    root, kitdir = build_alias_repo()
    out = pathlib.Path(tempfile.mkdtemp(prefix="mrecall-alias-"))
    _SWEPT.append(out)
    try:
        p = run(root, kitdir, str(root), str(out), "--aliases", str(write_alias_fixture(root)),
                script="extract.py")
        assert p.returncode == 0, p.stderr
        recs = {r["id"]: r for r in read_jsonl(out / "records.jsonl")}
        assert set(recs) == {"TOOL-777", "TOOL-778"}, sorted(recs)
        assert recs["TOOL-777"].get("alias") == "\n".join(ALIAS_Q), recs["TOOL-777"]
        assert "alias" not in recs["TOOL-778"], "a record with no alias row grew an alias key"
        assert "1 records aliased" in p.stdout, p.stdout
        return "1 of 2 records aliased, text pinned, the other untouched"
    finally:
        remove_tree(out)
        cleanup(root)


@check("the alias join reaches the QUERY index, not only extract.py's output dir")
def test_alias_join_reaches_the_query_index():
    """End to end through the CLI's OWN index — the half a recall floor cannot see.

    Under a `records:` pin `check-recall.py` grades a SUBPROCESS of `extract.py` (the `served:` pin
    reads `query.load_served_set`'s rows and does reach the join). `query.py` never runs that entry
    point and never reads its output dir: it re-extracts per (path, blob) pair and writes the rows.
    So every recall floor stays green with the query-side join deleted, and the shipped product
    indexes an empty alias column. The question and terms are built ONLY from alias vocabulary
    that appears nowhere in the record body, so a body hit cannot fake it; the fixture's own kit
    runs it, its alias file beside it, so this tree's query log is never touched.

    Mutation: delete the `join_aliases` call in `query.write_recall_rows` -> this reds while the
    two arms either side of it stay green.
    """
    rel = f"{resolve_memory_root()}/tooling/NOTE2.md"
    body = "the latch closes on flush"
    # Every probe word is in the alias block and in NOTHING the record itself indexes — not the
    # body, not the path, not the id, which together are the `head` and `body` columns. Asserted,
    # not assumed: the first draft of this check probed "latch" and "flush", which the BODY carries,
    # so it stayed green with the query-side join deleted. That is the exact defect it exists for.
    probe = "widget shut reopens"
    assert all(w not in f"{body} {rel} TOOL-777".lower() for w in probe.split()), probe
    assert all(any(w in q for q in ALIAS_Q) for w in probe.split()), probe

    root, kitdir = make_repo()
    try:
        (root / rel).write_text(
            f"# Note\n\n## TOOL-777 — the aliased record\n\n{body}\n",
            encoding="utf-8", newline="\n",
        )
        shutil.copyfile(write_alias_fixture(root), kitdir / "aliases.json")
        proc = run(root, kitdir, probe, "--terms", probe)
        assert proc.returncode == 0, proc.stderr
        hits = [ln for ln in proc.stdout.splitlines() if re.match(r"^\[\d+\] ", ln)]
        assert any("TOOL-777 · " in ln for ln in hits), (
            f"the query index carries no alias column — the CLI ships without the layer, got {hits}")
        return "a query built only from bridge vocabulary reached the aliased record"
    finally:
        cleanup(root)


@check("--aliases <file> versus --aliases none differs in the records' alias key and nowhere else")
def test_alias_on_versus_none_is_a_differential():
    """ON vs NONE over ONE fixture: only the records' `alias` key may differ.

    Three arms, three DISTINCT mutations, because no single edit reds all of them:
      chunks  — move the join into `extract_chunks` (the chunk extractor slices FILE text and never
                sees a record dict, so the record-text mutation cannot reach it)
      text    — concatenate the block onto `r["text"]` instead of into its own key
      spine   — derive spine AFTER the join, or without copying (it filters the same dict objects)
    """
    root, kitdir = build_alias_repo()
    on = pathlib.Path(tempfile.mkdtemp(prefix="mrecall-alias-on-"))
    none = pathlib.Path(tempfile.mkdtemp(prefix="mrecall-alias-none-"))
    _SWEPT.extend((on, none))
    try:
        a = run(root, kitdir, str(root), str(on), "--aliases", str(write_alias_fixture(root)),
                script="extract.py")
        b = run(root, kitdir, str(root), str(none), "--aliases", "none", script="extract.py")
        assert a.returncode == 0 and b.returncode == 0, (a.stderr, b.stderr)

        assert read_jsonl(on / "chunks.jsonl") == read_jsonl(none / "chunks.jsonl"), (
            "the alias join moved the chunk set — every published figure holds chunks constant")
        ron = {r["id"]: r for r in read_jsonl(on / "records.jsonl")}
        rnone = {r["id"]: r for r in read_jsonl(none / "records.jsonl")}
        assert {i: r["text"] for i, r in ron.items()} == {i: r["text"] for i, r in rnone.items()}, (
            "the alias block landed in the record BODY, which is the dilution the column exists "
            "to avoid")
        assert ron["TOOL-777"].get("alias"), ron["TOOL-777"]
        assert "alias" not in rnone["TOOL-777"], "`--aliases none` still joined"
        spine = read_jsonl(on / "spine.jsonl") + read_jsonl(none / "spine.jsonl")
        assert spine, "the fixture put nothing in spine, so the spine arm proves nothing"
        assert not any("alias" in d for d in spine), (
            "a spine document carries an alias key — no published figure was measured on that set")
        return f"chunks and record text identical, {len(spine)} spine document(s) alias-free"
    finally:
        for d in (on, none):
            remove_tree(d)
        cleanup(root)


@check("the arm-count pin ends an unbroken provenance chain, and main() actually reads the verdict")
def test_the_selftest_pin_carries_an_unbroken_provenance_chain():
    """`SELFTEST_ARMS` must END a contiguous `N -> M` chain of comment lines.

    Upstream's equivalent pin had been bumped six times over 35 -> 62, and once more over 83 -> 92,
    with no line recorded. A session that has to re-derive the pin then cannot tell which suite the
    missing arms belonged to — which is exactly the state where a quiet DELETION reads as a
    legitimate re-pin. Writing the lines is the fix; this is what keeps them written, because a
    comment nothing reads rots. The LIVE file is asserted green here so the gate can never ship
    already-red.

    Mutation: delete any `N -> M on <date>` line above the pin, or bump the pin without adding one
    -> the live assert reds.
    """
    assert check_provenance_chain() == "", check_provenance_chain()
    src = pathlib.Path(__file__).read_text(encoding="utf-8", errors="replace")
    body = src.partition("\ndef main() -> int:")[2]
    assert body, "main() is no longer the last definition, so the dead-plumbing arm reads nothing"
    assert "check_provenance_chain(" in body, (
        "the chain gate is defined but `main()` never calls it — dead plumbing")

    hole = "# 3 -> 4 on 2026-01-01 (x): a\n# 5 -> 6 on 2026-01-02 (x): b\n"
    assert "chain breaks" in check_provenance_chain(hole, 6), "a hole in the chain passed"
    assert "add the" in check_provenance_chain("# 3 -> 4 on 2026-01-01 (x): a\n", 9), (
        "a pin ahead of its own chain passed")
    assert "no `N -> M" in check_provenance_chain("# nothing at all\n", 4), (
        "a file with no provenance line passed")
    return f"the live chain ends at {SELFTEST_ARMS}; three synthetic failure directions all red"


@check("repo_root() resolves the root from inside a LINKED WORKTREE with GIT_DIR inherited")
def test_repo_root_linked_worktree():
    """TOOL-aCollapsedScan-7. Git exports an absolute GIT_DIR to a merge driver, and under it
    `git -C <dir> rev-parse --show-toplevel` returns <dir> ITSELF rather than the root.

    THE ARM BUILDS A WORKTREE because the precondition IS a worktree, measured with a control: in
    an ordinary clone git exports no GIT_DIR and the defect is ABSENT, so a fixture in a plain
    scratch repo cannot fail before the fix and proves nothing after it. Observed RED against the
    pre-fix function, which returned the KIT directory here - which is what made extract.py's
    import-time CONF raise and the row-keyed merge driver write conflict markers on every merge of
    `memory/DECISIONS.md` and `memory/backlog/*.md` inside a worktree.
    """
    root, kitdir = make_repo()
    wt = root.parent / (root.name + "-wt")
    try:
        git = ["git", "-C", str(root), "-c", "user.email=t@t", "-c", "user.name=t"]
        subprocess.run([*git, "worktree", "add", "-q", "-b", "wt", str(wt)], check=True, capture_output=True)
        gitdir = subprocess.run(
            ["git", "-C", str(wt), "rev-parse", "--absolute-git-dir"],
            check=True, capture_output=True, text=True,
        ).stdout.strip()
        env = dict(os.environ, GIT_DIR=gitdir)
        env.pop("GIT_WORK_TREE", None)
        out = subprocess.run(
            [sys.executable, "-c",
             "import sys;sys.path.insert(0, sys.argv[1]);import recall_conf;"
             "print(recall_conf.repo_root().as_posix())",
             str(wt / kitdir.name)],
            cwd=str(wt), env=env, capture_output=True, text=True,
        )
        got = out.stdout.strip()
        want = pathlib.Path(wt).resolve().as_posix()
        if got != want:
            raise AssertionError(
                f"repo_root() returned {got!r}; want the worktree root {want!r}. "
                f"stderr: {out.stderr.strip()[:300]}"
            )
        return "worktree root resolved under an inherited GIT_DIR"
    finally:
        # BOTH, through `cleanup`, and in this order. `wt` is a SIBLING of `root`, not a child, so
        # sweeping root alone leaves a registered worktree standing - and `cleanup` is what appends
        # to `_SWEPT`, so a bare rmtree would leave the residue arm blind to whether either went.
        cleanup(wt)
        cleanup(root)


@check("extract.py refuses a flag in a positional PATH slot rather than materialising it")
def test_extract_rejects_flag_in_path_slot():
    """A FLAG IS NOT A PATH, and this script guarded its argv by ARITY alone.

    `extract.py <repo> --help` is a well-formed three-argument call, so `--help` reached
    `outdir` and `mkdir(parents=True)` CREATED A DIRECTORY named `--help`, exit 0. The sibling
    instance in the lexicon kit's scaffolder wrote a FILE by the same route, and that one
    was committed and pushed to a real adopter before anyone noticed. A path whose name is a
    flag also breaks every unquoted glob in its directory from then on, and a directory is the
    worse half: `rm -rf --help` does not remove it either.
    """
    root, kitdir = make_repo()
    try:
        proc = run(root, kitdir, str(root), "--help", script="extract.py")
        assert proc.returncode != 0, f"exited 0 on a flag outdir: {proc.stdout[-300:]}"
        assert not (root / "--help").exists(), "materialised a path named '--help'"
        out = (proc.stdout + proc.stderr).lower()
        assert "flag" in out or "usage" in out, f"unnamed refusal: {out[-300:]}"
        return f"rc={proc.returncode}, nothing materialised"
    finally:
        cleanup(root)


# --- TOOL-aRepatriatedFork-12: the corpus shape an adopter declares ------------------------------
# Each arm below was observed RED against the kit at the commit before this unit, where every one of
# these keys was ignored and `DURABLE`'s archive arm took no segment after `archive/`.
_GRAMMAR_PROBE = (
    "import sys, json, pathlib; sys.dont_write_bytecode = True\n"
    "sys.path.insert(0, sys.argv[1])\n"
    "import extract as E\n"
    "g = E.grammar_for(pathlib.Path.cwd())\n"
    "ids = sys.argv[2].split()\n"
    "print(json.dumps({'id': {i: bool(E.ID_RE.fullmatch(i)) for i in ids},\n"
    "                  'grammar_for': {i: bool(g.ID_RE.fullmatch(i)) for i in ids},\n"
    "                  'durable': {p: bool(E.DURABLE.search(p)) for p in sys.argv[3:]}}))\n"
)


def read_grammar(conf: str, ids: str, *paths: str) -> dict:
    """The kit's grammar under `conf`, read out of a throwaway repo: `id` and `grammar_for` map each
    id to a full match of the module's `ID_RE` and of `grammar_for(root)`'s, `durable` maps each
    path to `DURABLE.search`. Two id readers, because consumers outside this kit call the second."""
    root, kitdir = make_repo(conf=conf)
    try:
        p = subprocess.run([sys.executable, "-c", _GRAMMAR_PROBE, str(kitdir), ids, *paths],
                           cwd=str(root), capture_output=True, text=True, encoding="utf-8")
        assert p.returncode == 0, f"the probe could not import extract under this conf:\n{p.stderr}"
        return json.loads(p.stdout)
    finally:
        cleanup(root)


@check("DURABLE admits one segment AFTER archive/, and still refuses a non-index file there")
def test_archive_segment_after_archive_is_durable():
    """Adopter ic rotates to `<root>/archive/<discipline>/DECISIONS.<date>.md`; the pattern took a segment
    only BEFORE `archive/`, so all fifteen of those files had no durable home (spec AC1)."""
    after = "memory/archive/architecture/DECISIONS.2026-07-27.md"
    before = "memory/tooling/archive/DECISIONS.2026-07-27.md"
    flat = "memory/archive/BACKLOG.2026-07-27.md"
    notes = "memory/archive/architecture/notes.2026-07-27.md"
    g = read_grammar(CONF, "", after, before, flat, notes)["durable"]
    assert g[after], f"{after} has no durable home — the archive arm takes no segment after it"
    assert g[before] and g[flat], f"the widening lost a layout it matched before: {g}"
    assert not g[notes], f"{notes} is not an index, yet DURABLE admits it"
    return "after-, before- and flat archive layouts match; a non-index file does not"


@check("RECALL_NODE_TAG_CLASS narrows the id grammar, prints, defaults to a-z, and refuses a bad class")
def test_node_tag_class_is_declared():
    """The class was a code constant, so adopter ic (`a-f`) could not run the kit verbatim (spec AC2)."""
    narrow = CONF + 'RECALL_NODE_TAG_CLASS="a-f"\n'
    g = read_grammar(narrow, "ARCH-xFoo-3 TOOL-xFoo-3 TOOL-aFoo-3")
    assert not g["id"]["TOOL-xFoo-3"] and not g["grammar_for"]["TOOL-xFoo-3"], (
        f"node tag `x` is outside a-f and still an id: {g}")
    assert g["id"]["TOOL-aFoo-3"] and g["grammar_for"]["TOOL-aFoo-3"], f"a-f lost `a`: {g}"
    wide = read_grammar(CONF, "TOOL-xFoo-3")
    assert wide["id"]["TOOL-xFoo-3"], f"the absent key no longer means a-z: {wide}"
    seen = {}
    for label, conf in (("a-f", narrow), ("absent", CONF),
                        ("a-f]", CONF + 'RECALL_NODE_TAG_CLASS="a-f]"\n'),
                        ("f-a", CONF + 'RECALL_NODE_TAG_CLASS="f-a"\n')):
        root, kitdir = make_repo(conf=conf)
        try:
            seen[label] = run(root, kitdir, script="recall_conf.py")
        finally:
            cleanup(root)
    assert "NODE_TAG_CLASS=a-f\n" in seen["a-f"].stdout, seen["a-f"].stdout
    assert "NODE_TAG_CLASS=a-z\n" in seen["absent"].stdout, seen["absent"].stdout
    for bad in ("a-f]", "f-a"):
        assert seen[bad].returncode == 2 and "RECALL_NODE_TAG_CLASS" in seen[bad].stderr, (
            f"{bad!r} was not refused naming the key: rc={seen[bad].returncode} {seen[bad].stderr}")
    return "a-f narrows both id readers, absent = a-z, `a-f]` and `f-a` exit 2 naming the key"


@check("RECALL_CITED_FAMILIES makes ids and never durable homes, and refuses a homed family")
def test_cited_families_are_ids_not_homes():
    """A family a corpus cites and never homes: declaring it in FAMILIES would also give it a
    rotated-archive and build-folder home in the hygiene engine (spec AC3)."""
    conf = 'MEMORY_ROOT=memory\nFAMILIES="architecture:ARCH"\nRECALL_CITED_FAMILIES="PKG"\n'
    g = read_grammar(conf, "PKG-dCandidLodestar-5 ARCH-dCandidLodestar-5",
                     "memory/backlog/PKG.md", "memory/backlog/ARCH.md")
    assert g["id"]["PKG-dCandidLodestar-5"] and g["grammar_for"]["PKG-dCandidLodestar-5"], (
        f"a cited family is not an id: {g}")
    assert not g["durable"]["memory/backlog/PKG.md"], f"a cited family gained a durable home: {g}"
    assert g["durable"]["memory/backlog/ARCH.md"], f"the homed family lost its home: {g}"
    root, kitdir = make_repo(conf='MEMORY_ROOT=memory\nFAMILIES="architecture:ARCH"\n'
                                  'RECALL_CITED_FAMILIES="ARCH"\n')
    try:
        p = run(root, kitdir, script="recall_conf.py")
    finally:
        cleanup(root)
    assert p.returncode == 2 and "RECALL_CITED_FAMILIES" in p.stderr, (
        f"an overlap with FAMILIES was accepted: rc={p.returncode} {p.stdout}{p.stderr}")
    return "PKG is an id in both readers, PKG.md is no home, ARCH twice exits 2"


@check("RECALL_BUILD_QID_CUTOFF feeds build_cutoff per node, and refuses a malformed pair")
def test_build_qid_cutoff_is_read_from_conf():
    """The cut-off was a dict literal in query.py, adopter data in a file every update overwrites
    (spec AC4)."""
    snippet = ("import sys; sys.dont_write_bytecode = True\nsys.path.insert(0, sys.argv[1])\n"
               "import query\nprint(query.build_cutoff('a'), query.build_cutoff('b'))\n")
    out = {}
    for label, value in (("pair", "a:163"), ("bad", "a163")):
        root, kitdir = make_repo(conf=CONF + f'RECALL_BUILD_QID_CUTOFF="{value}"\n')
        try:
            out[label] = subprocess.run([sys.executable, "-c", snippet, str(kitdir)],
                                        cwd=str(root), capture_output=True, text=True, encoding="utf-8")
        finally:
            cleanup(root)
    assert out["pair"].stdout.split() == ["163", "0"], (
        f"build_cutoff did not read the conf: {out['pair'].stdout}{out['pair'].stderr}")
    assert out["bad"].returncode == 2 and "RECALL_BUILD_QID_CUTOFF" in out["bad"].stderr, (
        f"`a163` was not refused naming the key: {out['bad'].returncode} {out['bad'].stderr}")
    return "a:163 -> 163 for a and 0 for b; `a163` exits 2 naming the key"


@check("RECALL_EXPORT_DIR moves --export inside the root, refuses an escape, and defaults to git")
def test_export_dir_is_declared_and_bounded():
    """A write destination read from a conf: inside the root it is honoured and the file says where
    it is; `../out` is refused before any write; absent keeps the common git dir (spec AC5)."""
    rows = "".join(json.dumps(r) + "\n" for r in build_synthetic_log())
    seen = {}
    for label, extra in (("inside", 'RECALL_EXPORT_DIR="memory/archive/project"\n'),
                         ("escape", 'RECALL_EXPORT_DIR="../out"\n'), ("absent", "")):
        root, kitdir = make_repo(conf=CONF + extra)
        try:
            log = git_common_dir(root) / "recall" / "queries.jsonl"
            log.parent.mkdir(parents=True, exist_ok=True)
            log.write_text(rows, encoding="utf-8", newline="\n")
            # `../out` from the root. Only THIS file is watched: walking the temp dir would cost
            # seconds per run and grade every other process's scratch.
            escaped = root.parent / "out" / "recall-traffic-a.md"
            existed = escaped.exists()
            p = run(root, kitdir, "--export", "--tag", "a")
            inside = root / "memory" / "archive" / "project" / "recall-traffic-a.md"
            seen[label] = (p, inside.is_file() and inside.read_text(encoding="utf-8"),
                           (log.parent / "recall-traffic-a.md").is_file(),
                           escaped.exists() and not existed)
        finally:
            cleanup(root)
    p, text, in_git, outside = seen["inside"]
    assert p.returncode == 0 and text and not in_git, f"not written under the declared dir: {p.stderr}"
    assert "inside the worktree" in text and "OUTSIDE" not in text, "the header misstates where it is"
    p, text, in_git, outside = seen["escape"]
    assert p.returncode == 2 and "RECALL_EXPORT_DIR" in p.stderr, f"`../out` accepted: {p.stderr}"
    assert not text and not in_git and not outside, f"a refused export still wrote: {outside}"
    p, text, in_git, outside = seen["absent"]
    assert p.returncode == 0 and in_git and not text, f"the default moved: {p.stdout}{p.stderr}"
    return "declared dir honoured with an honest header, `../out` exits 2 writing nothing, absent = git dir"


# The anchors the ordering arm below compares. Each carries a LEADING NEWLINE, making it a
# column-0 anchor, and that is load-bearing rather than tidy: a literal written inside this file's
# own source with a backslash-n escape is the two characters backslash and n, NOT a newline, so a
# real-newline search never matches one. Counted on the blob at BASE 3cf05f29 — bare `@check(`
# occurs 72 times and first resolves to LINE 145, inside `check_provenance_chain()`'s docstring,
# while the anchored form occurs 71 times and first resolves to line 287; bare `def main() -> int:`
# occurs twice, first at line 2379 inside a `src.partition` literal, while the anchored form occurs
# once. An arm anchored on the BARE forms would compare an offset inside a docstring against the
# baseline's and red against a CORRECT file. Line numbers are quoted here and byte offsets are not:
# an offset differs by one per preceding line between this CRLF working copy and the LF blob, and a
# rev-2 draft of the spec pinned the worktree pair by mistake. TOOL-dHashedPrelude-2.
_ANCHOR_ARM = "\n@check("
_ANCHOR_BASELINE = "\n_LIVE_LOG_BEFORE = "
_ANCHOR_MAIN = "\ndef main() -> int:"
_ANCHOR_LOG = "\n_LIVE_LOG = "
_ANCHOR_VERDICT = "\ndef _read_live_log_verdict("


@check("the live-log baseline precedes every arm, and main() appends its row unconditionally")
def test_the_live_log_baseline_is_taken_before_any_arm_runs(src: str | None = None):
    """The guard is only a guard if its baseline precedes the arms it brackets.

    READ FROM SOURCE, not from behaviour. The behavioural test would write a row to the REAL QUERY
    LOG, run the suite and expect FAIL. That is not available: the only log the guard watches is
    this repository's own, because `repo_root()` anchors on this kit's file and no arm can point it
    at a fixture, so an arm that writes there IS the defect the guard exists to catch. Reading text
    is what is left.

    `src` is a parameter for the reason `check_provenance_chain` takes one: every failure direction
    has to be reachable from a synthetic string, the absent-anchor one included.
    """
    if src is None:
        src = pathlib.Path(__file__).read_text(encoding="utf-8", errors="replace")

    # COUNTS FIRST. A second column-0 spelling of either unique anchor would silently re-point the
    # offset compare below, so it reds here instead, naming the anchor that moved.
    for anchor in (_ANCHOR_BASELINE, _ANCHOR_LOG, _ANCHOR_MAIN, _ANCHOR_VERDICT):
        n = src.count(anchor)
        assert n == 1, f"{anchor!r} occurs {n} time(s) at column 0, expected exactly 1"
    arms = src.count(_ANCHOR_ARM)
    assert arms >= 1, f"{_ANCHOR_ARM!r} occurs {arms} time(s) at column 0, expected at least 1"

    base = src.find(_ANCHOR_BASELINE)
    first = src.find(_ANCHOR_ARM)
    mn = src.find(_ANCHOR_MAIN)
    assert base < first, (
        f"the baseline is assigned at offset {base}, after the first decorated arm at {first} — "
        "every arm runs at decoration time, so a baseline below them brackets nothing")

    # THE APPEND CLAUSE IS STRUCTURAL, and the three substring tests it replaces are the reason.
    # Those tests greened on SEVEN ways of disabling the guard -- commenting the append out (which
    # preserves its text by definition), an `if _LIVE_LOG:` wrapper, a try/except, a renamed local,
    # a duplicate, and `global _LIVE_LOG_BEFORE` plus a re-derive inside main(), which restores the
    # exact defect this build closed. Only outright deletion redded. Measured, closing review of
    # TOOL-dHashedPrelude-2. A text search cannot see structure, so it cannot see this property.
    try:
        tree = ast.parse(src)
    except SyntaxError as exc:
        raise AssertionError(f"the source does not parse, so no structural claim is available: {exc}")
    mains = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "main"]
    # EXACTLY one, not the first: a second `main` defined below shadows the first at runtime
    # while `next(...)` would keep inspecting the one that no longer runs.
    assert len(mains) == 1, f"{len(mains)} module-level `main` definitions, expected exactly 1"
    fn = mains[0]
    assert not fn.decorator_list, (
        "`main` carries a decorator, so what runs is not the function this arm inspected")

    # DIRECT body statements, never `ast.walk`: an append nested under `if`, `try` or `for` is
    # invisible here and therefore reds, which IS the unconditionality claim.
    # Statements after a `return` are still in `fn.body`, so position is its own claim: an append
    # relocated below the return is unreachable, the row vanishes, and the summary silently drops.
    stop = next((i for i, s in enumerate(fn.body) if isinstance(s, ast.Return)), len(fn.body))
    rows = []
    for stmt in fn.body[:stop]:
        if not (isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call)):
            continue
        call = stmt.value
        if not (isinstance(call.func, ast.Attribute) and call.func.attr == "append"
                and isinstance(call.func.value, ast.Name) and call.func.value.id == "_checks"):
            continue
        if (call.args and isinstance(call.args[0], ast.Call)
                and isinstance(call.args[0].func, ast.Name)
                and call.args[0].func.id == "_read_live_log_verdict"):
            rows.append(call.args[0])
    assert len(rows) == 1, (
        f"{len(rows)} unconditional `_read_live_log_verdict` append(s) in main(), expected 1 — a "
        "conditional, a try, a comment-out, a duplicate, a relocation below the return and a "
        "deletion all land here")
    assert not rows[0].args and not rows[0].keywords, (
        "the verdict is called with arguments; it takes none precisely so that nothing at the call "
        "site can substitute the pair it was bound with")

    # THE BINDING ITSELF, asserted rather than assumed. Its defaults are what make a later rebind
    # unreachable, so an edit that turns them into call-time lookups has to red here.
    vfn = next((n for n in tree.body
                if isinstance(n, ast.FunctionDef) and n.name == "_read_live_log_verdict"), None)
    assert vfn is not None, "no module-level `_read_live_log_verdict` to inspect"
    defaults = [d.id if isinstance(d, ast.Name) else type(d).__name__ for d in vfn.args.defaults]
    assert defaults == ["_LIVE_LOG", "_LIVE_LOG_BEFORE"], (
        f"the verdict's defaults are {defaults}, not the prelude pair — bound at def time is the "
        "whole mechanism, and a call-time lookup puts a rebind back in reach")
    assert src.find(_ANCHOR_VERDICT) < first, (
        "`_read_live_log_verdict` is defined below the first decorated arm, so its defaults capture "
        "post-arm state")
    return (f"baseline {base} < first arm {first}, {arms} arm(s), main() at {mn}; "
            f"1 argument-free append, defaults {defaults}")


@check("the live-log verdict is total over its five states")
def test_the_live_log_verdict_is_total_over_its_states():
    """`_build_live_log_row` answers for every state, including two no run in this repo can produce.

    DRIVEN DIRECTLY rather than by running the suite: an unresolvable repository and a missing log
    cannot be produced inside a repository that has one, and the behavioural alternative — making
    the guard witness a real write — means writing to the live query log, which this suite may not
    do. The fourth state is the one that used to emit NO ROW, which reads exactly like a clean run.
    """
    state, name, detail = _build_live_log_row(None, "(absent)")
    assert state == "skip", f"an unresolvable repository reported {state!r}, not a skip"
    assert name == _LIVE_LOG_ROW and "resolve" in detail, f"the skip does not say why: {detail!r}"

    assert _build_live_log_row(pathlib.Path(__file__), "(unreadable)")[0] == "skip", (
        "an unreadable log reported a verdict; two unreadable readings compare EQUAL, so the only "
        "honest answer is a skip")

    bound = _read_live_log_verdict()
    assert bound[1] == _LIVE_LOG_ROW and bound[0] in ("ok", "skip"), (
        f"the def-time-bound verdict did not answer for this run: {bound}")

    root = pathlib.Path(tempfile.mkdtemp(prefix="recall-row-"))
    try:
        log = root / "queries.jsonl"
        assert _build_live_log_row(log, "(absent)")[0] == "ok", "a log absent at both readings is not ok"
        log.write_bytes(b'{"qid": 1}\n')
        before = _derive_live_log_digest(log)
        assert _build_live_log_row(log, before)[0] == "ok", "an unchanged log did not report ok"
        log.write_bytes(b'{"qid": 1}\n{"qid": 2}\n')
        state, _, detail = _build_live_log_row(log, before)
        assert state == "FAIL", f"an appended-to log reported {state!r}"
        assert before[:12] in detail and _derive_live_log_digest(log)[:12] in detail, (
            f"the FAIL detail names only one digest, so it says nothing about what changed: {detail!r}")
    finally:
        cleanup(root)
    return "skip / skip / ok / ok / FAIL, and the FAIL names both digests"


@check("CONF_DIGEST moves with the two grammar keys and ONLY with them")
def test_digest_follows_grammar_keys_only():
    """A grammar key must invalidate a warm cache; a non-corpus key must not force a rebuild (AC6)."""
    confs = {"base": CONF, "tag": CONF + 'RECALL_NODE_TAG_CLASS="a-f"\n',
             "cited": CONF + 'RECALL_CITED_FAMILIES="PKG"\n',
             "cutoff": CONF + 'RECALL_BUILD_QID_CUTOFF="a:163"\n',
             "export": CONF + 'RECALL_EXPORT_DIR="memory/archive/project"\n'}
    dig = {}
    for label, conf in confs.items():
        root, kitdir = make_repo(conf=conf)
        try:
            p = run(root, kitdir, script="recall_conf.py")
        finally:
            cleanup(root)
        m = re.search(r"^CONF_DIGEST=(\w+)$", p.stdout, re.M)
        assert m, f"no CONF_DIGEST under {label}: {p.stdout}{p.stderr}"
        dig[label] = m.group(1)
    assert dig["tag"] != dig["base"] and dig["cited"] != dig["base"], f"a grammar key left it: {dig}"
    assert dig["cutoff"] == dig["base"] == dig["export"], f"a non-corpus key moved it: {dig}"
    return f"base {dig['base']}; tag and cited move it, cutoff and export do not"


# --- TOOL-aRepatriatedFork-40: a spec's defining H1 anchors its id, by the index generator's predicate
SPEC_H1_REL = "builds/bQuill/spec/2026-09-28-spec-TOOL-aQuill-9.md"
SPEC_H1_CORPUS = {
    # The ONLY defining line TOOL-aQuill-9 has: a spec H1. The section under it must stay out of
    # its record.
    SPEC_H1_REL: "# TOOL-aQuill-9 — the quibbler rotation\n\n**Status:** SPECCED\n\n"
                 "## 1. Goal\n\nThe zanzibar gasket rotates every flush.\n",
    # A sub-spec, any depth under spec/ — the index generator reads it too. It carries a status
    # line as every real spec does: a ONE-LINE file's record and chunk share the fusion key, so
    # they sum in `rrf` and that file outranks every other hit whatever the query named.
    "builds/bQuill/spec/subspecs/sub.md": "# TOOL-aQuill-6 — the sub-spec\n\n**Status:** SPECCED\n",
    # Citation only, in prose: never a definition.
    "tooling/cite.md": "Notes. The quibbler rotation from TOOL-aQuill-9 is discussed here at length, "
                       "with the quibbler and its rotation, again and again, quibbler rotation.\n",
    # An H1 outside spec/ and a FENCED H1 inside one: neither defines anything.
    "builds/bQuill/build/journal.md": "# TOOL-aQuill-8 — a journal titled with an id\n",
    "builds/bOther/spec/fenced.md": "Intro.\n\n```\n# TOOL-aQuill-7 — fenced\n```\n",
}


def seed_spec_h1(root: pathlib.Path) -> str:
    m = resolve_memory_root()
    for rel, text in SPEC_H1_CORPUS.items():
        p = root / m / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True, capture_output=True)
    return m


# TOOL-dMendedRecall-1: the spec-H1 arm reads `spec_ids` in a CHILD, `-I` with the resolved memory-tree
# directory as the only path it inserts, so the fixture's `memory-tree/` is the one place an import
# can resolve. In-process, the arm ran after earlier arms had put directories on `sys.path`, and on
# 2026-09-30 it read `ok` over a fixture the nested run proved short of `backlog.py`. `-I` also drops
# PYTHONPATH and the user site. Same shape as `_GRAMMAR_PROBE`. argv: the memory-tree directory, the
# fixture root, the memory root. A non-zero exit carries the child's traceback into the arm's row.
_SPEC_IDS_PROBE = (
    "import sys, json, subprocess; sys.dont_write_bytecode = True\n"
    "sys.path.insert(0, sys.argv[1])\n"
    "from gen_build_index import spec_ids\n"
    "root, m = sys.argv[2], sys.argv[3]\n"
    "tracked = subprocess.run(['git', '-C', root, 'ls-files'], capture_output=True, text=True,\n"
    "                         encoding='utf-8', check=True).stdout.splitlines()\n"
    "print(json.dumps(sorted(spec_ids(root, tracked, {'MEMORY_ROOT': m, 'FAMILIES': 'tooling:TOOL'}))))\n"
)


@check("a spec H1 anchors the id it defines, by the index generator's own predicate")
def test_spec_h1_anchors_the_id_it_defines():
    """AC1-AC3. Before this, `A_HEADING` was `#{2,6}` and nothing else looked at an H1, so an id
    whose only defining line is its spec's H1 had no record and resolved to nothing."""
    import extract as E
    root, kitdir = make_repo()
    out = root / ".x"
    try:
        m = seed_spec_h1(root)
        p = run(root, kitdir, str(root), str(out), script="extract.py")
        assert p.returncode == 0, f"extract exited {p.returncode}: {p.stderr[-400:]}"
        anchors = json.loads((out / "anchors.json").read_text(encoding="utf-8"))
        recs = [json.loads(x) for x in (out / "records.jsonl").read_text(encoding="utf-8").splitlines()]
        tree_kit = E.resolve_kit_dir("memory-tree", "gen_build_index.py", kitdir)
        g = subprocess.run([sys.executable, "-I", "-c", _SPEC_IDS_PROBE, str(tree_kit), str(root), m],
                           cwd=str(root), capture_output=True, text=True, encoding="utf-8")
        assert g.returncode == 0, (
            f"spec_ids could not be read from the fixture's memory-tree alone (exit {g.returncode}):\n"
            f"{g.stderr[-800:]}")
        want = set(json.loads(g.stdout))
    finally:
        cleanup(root)
    spec = f"{m}/{SPEC_H1_REL}"
    assert anchors.get("TOOL-aQuill-9") == [spec], f"the spec H1 did not anchor: {anchors}"
    rec = next(r for r in recs if r["id"] == "TOOL-aQuill-9")
    assert rec["text"] == "# TOOL-aQuill-9 — the quibbler rotation", f"the record ran on: {rec['text']!r}"
    assert not any(r["path"] == f"{m}/tooling/cite.md" for r in recs), "a citation wrote a record"
    assert "TOOL-aQuill-8" not in anchors, "an H1 outside spec/ anchored"
    assert "TOOL-aQuill-7" not in anchors, "a fenced H1 anchored"
    h1 = {r["id"] for r in recs if r["text"].startswith("# ")}
    assert h1 == want == {"TOOL-aQuill-9", "TOOL-aQuill-6"}, f"extract {h1} vs spec_ids {want}"
    return f"H1-anchored {sorted(h1)} == spec_ids; the journal H1, the fenced H1 and the citation do not"


@check("a query for a spec-defined id returns the defining spec's record first")
def test_spec_h1_record_outranks_a_citation():
    """AC4. The citing file repeats the words; the defining spec must still come back as hit 1."""
    root, kitdir = make_repo()
    try:
        m = seed_spec_h1(root)
        p = run(root, kitdir, "what is TOOL-aQuill-9", "--terms",
                "TOOL-aQuill-9 quibbler rotation zanzibar gasket flush")
    finally:
        cleanup(root)
    hits = [ln for ln in p.stdout.splitlines() if re.match(r"^\[\d+\] ", ln)]
    want = f"[1] TOOL-aQuill-9 · {m}/{SPEC_H1_REL}:1"
    assert hits and hits[0] == want, f"hit 1 is {hits[:1]}, wanted {want!r}\n{p.stdout[-600:]}{p.stderr[-300:]}"
    cite = next((ln for ln in hits if f"{m}/tooling/cite.md" in ln), None)
    assert cite, f"the citing file never surfaced, so nothing was outranked: {hits}"
    return f"{hits[0]}; the citation comes back as {cite.split(' ', 1)[0]}"


@check("--used joins logged answers to the worktree's next commit, held ids excluded, read-only")
def test_used_joins_answers_to_the_next_commit():
    """TOOL-aMendedFleet-34 AC1, AC3, AC4. Row 1's rank-2 id is cited by the linked worktree's next
    commit; row 2's only cited id is in its own terms, so the caller already held it; row 3 names a
    worktree with no reflog, and row 4 predates the linked worktree's reflog. Observed RED as `2 of 2`
    with the terms exclusion removed, as `0 of 2` with it tested as a substring, and as `2 of 3` with
    the first-entry guard removed."""
    root, kitdir = make_repo()
    wt = root.parent / (root.name + "-wt")
    try:
        log = git_common_dir(root) / "recall" / "queries.jsonl"
        p = run(root, kitdir, "--used")
        assert p.returncode == 2 and log.as_posix() in p.stderr, (
            f"an absent log did not exit 2 naming {log.as_posix()}: {p.returncode} {p.stderr}")
        git = ["git", "-C", str(root), "-c", "user.email=t@t", "-c", "user.name=t"]
        subprocess.run([*git, "worktree", "add", "-q", "-b", "wt", str(wt)], check=True, capture_output=True)
        log.parent.mkdir(parents=True, exist_ok=True)
        gone = root.parent / (root.name + "-gone")
        now = datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds")
        old = "2000-01-01T00:00:00+00:00"  # older than wt's reflog: an earlier tree at that path
        # (worktree, at, terms, result ids in rank order) per row. Row 1's terms hold `TOOL-aFoo-23`,
        # which CONTAINS `TOOL-aFoo-2` as a substring and is not that id.
        rows = [(gone, now, [], ["TOOL-aFoo-2"]),
                (wt, now, ["TOOL-aFoo-23"], ["TOOL-aFoo-1", "TOOL-aFoo-2"]),
                (wt, now, ["TOOL-aBar-3"], ["TOOL-aBar-3"]),
                (gone, now, [], ["TOOL-aFoo-2"]),
                (wt, old, [], ["TOOL-aFoo-2"])]
        lines = [json.dumps({"qid": n, "at": at, "type": "query",
                             "query": "q", "terms": terms, "worktree": str(w),
                             "results": [{"set": "records", "id": i} for i in ids]}) + "\n"
                 for n, (w, at, terms, ids) in enumerate(rows, 1)]
        log.write_text(lines[0], encoding="utf-8", newline="\n")
        p = run(root, kitdir, "--used")
        assert p.returncode == 2 and "not measured" in p.stderr, (
            f"nothing attributable did not exit 2 as not measured: {p.returncode} {p.stdout}{p.stderr}")
        log.write_text("".join(lines[1:]), encoding="utf-8", newline="\n")
        (wt / "notes.md").write_text("cites TOOL-aFoo-2 and TOOL-aBar-3\n", encoding="utf-8", newline="\n")
        wgit = ["git", "-C", str(wt), "-c", "user.email=t@t", "-c", "user.name=t"]
        subprocess.run([*wgit, "add", "notes.md"], check=True, capture_output=True)
        subprocess.run([*wgit, "commit", "-qm", "add notes"], check=True, capture_output=True)
        before = hashlib.sha256(log.read_bytes()).hexdigest()
        p = run(root, kitdir, "--used")
        out = p.stdout
        assert p.returncode == 0 and "answer-used: 1 of 2" in out, f"wrong figure: {out}{p.stderr}"
        assert "of 4 query rows: 2 unattributed" in out and " 2:1 " in out, f"wrong buckets: {out}"
        assert hashlib.sha256(log.read_bytes()).hexdigest() == before, "--used wrote to the log"
        for t in (root, wt):
            st = subprocess.run(["git", "-C", str(t), "status", "--porcelain"],
                                capture_output=True, text=True, encoding="utf-8", check=True).stdout
            assert not st.strip(), f"--used left the tree dirty: {st}"
        return out.splitlines()[0]
    finally:
        cleanup(wt)  # a SIBLING of root, so both go, as in test_repo_root_linked_worktree
        cleanup(root)


def run_used_after_worktree_removed(twin: bool):
    """TOOL-aMendedFleet-82's fixture: a linked worktree logs one query row carrying its `head`,
    commits a citation of the row's first result id, and is removed with `git worktree remove`.
    `twin` adds a second child of `head` on another branch, made after the row's `at` too."""
    root, kitdir = make_repo()
    wt = root.parent / (root.name + "-wt")
    try:
        git = ["git", "-C", str(root), "-c", "user.email=t@t", "-c", "user.name=t"]
        subprocess.run([*git, "worktree", "add", "-q", "-b", "wt", str(wt)], check=True, capture_output=True)
        head = query.read_worktree_head(wt)
        log = git_common_dir(root) / "recall" / "queries.jsonl"
        log.parent.mkdir(parents=True, exist_ok=True)
        at = datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds")
        log.write_text(json.dumps({"qid": 1, "at": at, "type": "query", "query": "q", "terms": [],
                                   "worktree": str(wt), "head": head,
                                   "results": [{"set": "records", "id": "TOOL-aFoo-2"}]}) + "\n",
                       encoding="utf-8", newline="\n")
        (wt / "notes.md").write_text("cites TOOL-aFoo-2\n", encoding="utf-8", newline="\n")
        wgit = ["git", "-C", str(wt), "-c", "user.email=t@t", "-c", "user.name=t"]
        subprocess.run([*wgit, "add", "notes.md"], check=True, capture_output=True)
        subprocess.run([*wgit, "commit", "-qm", "add notes"], check=True, capture_output=True)
        if twin:
            tree_sha = subprocess.run([*git, "rev-parse", f"{head}^{{tree}}"], capture_output=True,
                                      text=True, encoding="utf-8", check=True).stdout.strip()
            kid = subprocess.run([*git, "commit-tree", tree_sha, "-p", head, "-m", "sibling"],
                                 capture_output=True, text=True, encoding="utf-8", check=True).stdout.strip()
            subprocess.run([*git, "branch", "twin", kid], check=True, capture_output=True)
        subprocess.run([*git, "worktree", "remove", str(wt)], check=True, capture_output=True)
        return head, run(root, kitdir, "--used")
    finally:
        cleanup(wt)
        cleanup(root)


@check("--used attributes a removed worktree's query row by its logged head's one child")
def test_used_attributes_a_removed_worktree_by_head():
    """TOOL-aMendedFleet-82 AC3. Observed RED as `not measured` with the row's `head` deleted."""
    head, p = run_used_after_worktree_removed(twin=False)
    assert head and re.fullmatch(r"[0-9a-f]{40,64}", head), f"no head read from the worktree: {head!r}"
    assert p.returncode == 0 and "answer-used: 1 of 1" in p.stdout, f"wrong figure: {p.stdout}{p.stderr}"
    assert "attributed by head ancestry: 1 · ambiguous head: 0" in p.stdout, f"wrong head line: {p.stdout}"
    return p.stdout.splitlines()[0]


@check("--used counts a head with two children after the query as ambiguous, crediting neither")
def test_used_counts_two_head_children_ambiguous():
    """TOOL-aMendedFleet-82 AC4. Observed RED as `answer-used: 1 of 1` with the earliest child
    credited instead."""
    _, p = run_used_after_worktree_removed(twin=True)
    assert p.returncode == 2 and "answer-used: 1" not in p.stdout, f"a child was credited: {p.stdout}"
    assert "(1 unattributed," in p.stderr, f"the ambiguous row is not unattributed: {p.stderr}"
    assert "attributed by head ancestry: 0 · ambiguous head: 1" in p.stderr, f"wrong head line: {p.stderr}"
    return p.stderr.strip().splitlines()[-1].strip()
# --- TOOL-aGraftedHelix-4: supersession, extracted and mapped, ordered, and tagged ----------------
SUP_SPEC_REL = "builds/bQuill/spec/2026-10-04-spec-TOOL-aQuill-7.md"
SUP_ROWS = (
    "- TOOL-aQuill-1 · the original rule\n"
    "- TOOL-aQuill-2 · SUPERSEDES TOOL-aQuill-1's premise, not its value\n"
    "- TOOL-aQuill-3 · supersedes `TOOL-aQuill-1` for the read path only\n"
    "- TOOL-aQuill-4 · SUPERSEDES **TOOL-aQuill-1**: the whole rule\n"
    "- TOOL-aQuill-5 · superseded by TOOL-aQuill-6\n"
    "- TOOL-aQuill-6 · supersedes TOOL-aQuill-6 in place, which is no edge\n"
    "- TOOL-aQuill-8 · one successor\n"
    "- TOOL-aQuill-9 · another successor\n"
    "- TOOL-aQuill-10 · supersedes TOOL-aQuill-99, which nothing anchors\n"
)
SUP_SPEC = ("# TOOL-aQuill-7 — the retired rule\n\n"
            "**Status:** WONTDO · superseded by TOOL-aQuill-8, TOOL-aQuill-9\n")


@check("supersession: P1 possessive, for and bare, P2, a two-id P3 header, a self-edge, an undefined id")
def test_supersession_edges_and_map():
    """AC7. One fixture case per rule, named, so disabling a rule reds exactly its own case."""
    import extract as E
    m = resolve_memory_root()
    edges, defined = [], set()
    for path, text in ((f"{m}/tooling/rows.md", SUP_ROWS), (f"{m}/{SUP_SPEC_REL}", SUP_SPEC)):
        recs = E.extract_records(path, text)
        defined |= {r["id"] for r in recs}
        edges += E.extract_supersessions(path, text, recs)
    got = set(edges)
    cases = {
        "P1 possessive is partial": ("TOOL-aQuill-1", "TOOL-aQuill-2", "partial", "P1"),
        "P1 `for` is partial": ("TOOL-aQuill-1", "TOOL-aQuill-3", "partial", "P1"),
        "bare P1 is whole": ("TOOL-aQuill-1", "TOOL-aQuill-4", "whole", "P1"),
        "P2 is whole": ("TOOL-aQuill-5", "TOOL-aQuill-6", "whole", "P2"),
        "P3 first id": ("TOOL-aQuill-7", "TOOL-aQuill-8", "whole", "P3"),
        "P3 second id": ("TOOL-aQuill-7", "TOOL-aQuill-9", "whole", "P3"),
        "undefined id is a candidate": ("TOOL-aQuill-99", "TOOL-aQuill-10", "whole", "P1"),
    }
    bad = [name for name, e in cases.items() if e not in got]
    bad += [f"unexpected edge {e}" for e in sorted(got - set(cases.values()))]
    assert not bad, f"{bad}; extracted {sorted(got)}"
    assert "TOOL-aQuill-7" in defined, "the spec H1 did not anchor, so P3's old end is undefined"
    smap, counts = E.derive_supersession_map(edges, defined)
    assert counts["unresolved"] == ["TOOL-aQuill-99"], f"unresolved {counts['unresolved']}"
    assert "TOOL-aQuill-99" not in smap and "TOOL-aQuill-10" not in json.dumps(smap), (
        f"an edge naming an undefined id was kept: {smap}")
    assert smap["TOOL-aQuill-1"] == [["TOOL-aQuill-2", "partial"], ["TOOL-aQuill-3", "partial"],
                                     ["TOOL-aQuill-4", "whole"]], smap["TOOL-aQuill-1"]
    assert (counts["ids"], counts["whole"], counts["partial"]) == (3, 3, 0), counts
    assert counts["patterns"]["P1"] == {"whole": 1, "partial": 2}, counts["patterns"]
    return f"{len(cases)} cases; map {counts['ids']} ids, unresolved {counts['unresolved']}"


@check("supersession order: a whole hit moves under its lowest listed successor, and nothing else moves")
def test_supersession_order_moves_only_past_a_successor():
    """AC10. Five placement cases; each expected list pins every other hit's relative order too."""
    import query as QRY
    a, b, c = "TOOL-aQuill-1", "TOOL-aQuill-2", "TOOL-aQuill-3"
    whole = {a: [[b, "whole"]]}
    cases = {
        "successor below: moves directly after it": (
            [("o", a), ("x", ""), ("s", b), ("y", "")], whole, ["x", "s", "o", "y"]),
        "successor above: keeps its rank": (
            [("s", b), ("x", ""), ("o", a), ("y", "")], whole, ["s", "x", "o", "y"]),
        "successor absent: keeps its rank": (
            [("o", a), ("x", "")], {a: [[c, "whole"]]}, ["o", "x"]),
        "two successors: after the lower-ranked": (
            [("o", a), ("s1", b), ("x", ""), ("s2", c), ("y", "")],
            {a: [[b, "whole"], [c, "whole"]]}, ["s1", "x", "s2", "o", "y"]),
        "partial: keeps its rank": (
            [("o", a), ("x", ""), ("s", b)], {a: [[b, "partial"]]}, ["o", "x", "s"]),
    }
    bad, last = [], []
    for name, (spec, smap, want) in cases.items():
        hits = [{"set": "records", "id": rid, "path": f"{n}.md", "line": 1, "text": n}
                for n, rid in spec]
        last = QRY.derive_supersession_order(hits, smap)
        got = [h["text"] for h in last]
        if got != want:
            bad.append(f"{name}: {got} != {want}")
    assert not bad, "; ".join(bad)
    o = next(h for h in last if h["text"] == "o")
    x = next(h for h in last if h["text"] == "x")
    assert (o["supersession"], o["superseded_by"]) == ("partial", [b]), o
    assert (x["supersession"], x["superseded_by"]) == (None, []), x
    return f"{len(cases)} placement cases; every unmoved hit kept its relative order"


@check("supersession tag: emit's full branch tags a superseded hit, and two successors share one tag")
def test_supersession_tag_in_both_renderers():
    """AC11. `emit(full=True)` builds its own header, so a tag only `render` printed would vanish
    from the one branch the kit uses to MEASURE output; and a tag cut to its first id hides a
    successor."""
    import query as QRY
    a, b, c = "TOOL-aQuill-1", "TOOL-aQuill-2", "TOOL-aQuill-3"
    hits = [{"set": "records", "id": rid, "path": f"{rid}.md", "line": 1,
             "snippet": "the latch closes on flush", "text": "the latch closes on flush"}
            for rid in (a, b)]
    hits = QRY.derive_supersession_order(hits, {a: [[b, "whole"]]})
    want = f"{a} · {a}.md:1  [superseded by {b}]"
    full, _, _, _, _ = QRY.emit(hits, "latch flush", 10_000_000, full=True)
    snip, _, _, _, _ = QRY.emit(hits, "latch flush", 10_000_000)
    assert want in full, f"the full branch dropped the tag:\n{full}"
    assert want in snip, f"the snippet branch dropped the tag:\n{snip}"
    # The pointer tier (TOOL-aMendedFleet-31) is a third header: a budget whose snippet share holds
    # only rank 1 prints the superseded hit as a pointer, and the pointer must carry the tag too.
    one = len(f"[1] {QRY.render(hits[0], 'latch flush')[0]}\n".encode())
    ptr, shown, _, _, n_snip = QRY.emit(hits, "latch flush", int(1.5 * one / QRY.SNIPPET_SHARE))
    assert (n_snip, shown) == (1, 2), f"{n_snip} snippets, {shown} shown; the pointer arm never ran"
    assert f"[2] {want}" in ptr.splitlines(), f"the pointer tier dropped the tag:\n{ptr}"
    old = next(h for h in hits if h["id"] == a)
    two = dict(old, superseded_by=[b, c], supersession="whole")
    head = QRY.render(two, "latch flush")[0].splitlines()[0]
    assert head.endswith(f"[superseded by {b}, {c}]"), f"two successors, one shown: {head}"
    part = dict(old, superseded_by=[b], supersession="partial")
    head = QRY.render(part, "latch flush")[0].splitlines()[0]
    assert head.endswith(f"[partly superseded by {b}]"), head
    return "full, snippet and pointer headers tagged; two successors in one tag; partial says partly"


# --- TOOL-dTotalRecall-54: the id parser over a tree's own grammar -------------------------------
# argv: the memory-tree directory to import from, the root to parse under (`-` for None, the tree
# that directory sits in), then the ids. A refusal reads `ValueError` only when its text names the id.
_PARSER_PROBE = (
    "import sys, json, inspect, pathlib; sys.dont_write_bytecode = True\n"
    "sys.path.insert(0, sys.argv[1])\n"
    "import id_grammar as G\n"
    "out = {'lazy': 'tree_lib' in sys.modules}\n"
    "root = None if sys.argv[2] == '-' else sys.argv[2]\n"
    "def read_parts(ident, **kw):\n"
    "    try:\n"
    "        return list(G.parse_id_parts(ident, root, **kw))\n"
    "    except ValueError as exc:\n"
    "        return 'ValueError' if ident in str(exc) else 'unnamed: ' + str(exc)\n"
    "out['parts'] = {i: read_parts(i) for i in sys.argv[3:]}\n"
    "out['cached'] = len(G._token_cache)\n"
    "out['loaded'] = 'tree_lib' in sys.modules\n"
    "out['alt'] = read_parts('EXMP-aFoo-2', alt='EXMP|OTHR')\n"
    "try:\n"
    "    G.parse_id_parts('EXMP-aFoo-2', root, 'EXMP|OTHR')\n"
    "    out['positional'] = 'accepted'\n"
    "except TypeError:\n"
    "    out['positional'] = 'TypeError'\n"
    "out['id_re'] = inspect.getsource(G.parse_id_parts).count('ID_RE')\n"
    "out['guards'] = pathlib.Path(G.__file__).read_text(encoding='utf-8').count('sys.path.append')\n"
    "print(json.dumps(out))\n"
)


@check("parse_id_parts splits an id by its tree's grammar, refuses every other shape, and loads tree_lib lazily")
def test_id_parts_parse_under_each_tree_grammar():
    """TOOL-dTotalRecall-54 AC1, AC2, AC3, AC5, AC6; TOOL-dTotalRecall-66 AC17, AC27: every id of one root
    under one `alt` is matched by one compiled regex. A throwaway tree declaring a cited family `ZED`
    and the node class `a-f` parses with its own copy of the memory-tree kit's `id_grammar.py`; the
    copy `make_repo` copies FROM parses over that tree's root, where `TOOL-xFoo-3` is refused, and
    over a second throwaway root at the default class, where the same id parses, so the refusal is
    the root's slug class."""
    import extract as E
    tree_src = E.resolve_kit_dir("memory-tree", "tree_lib.py", KIT)
    good = {"TOOL-aFoo-2": ["TOOL", "aFoo", 2], "ZED-aFoo-2": ["ZED", "aFoo", 2],
            "TOOL-aDrainedSluice-9b": ["TOOL", "aDrainedSluice", 9]}
    bad = ("TOOL-001", "TOOL-d119", "ARCH-aFix-3", "TOOL-x", "TOOL-aFoo-2@rev-2", "TOOL-xFoo-3",
           "EXMP-aFoo-2", "TOOL-x-3", "TOOL-9-3")
    root, _kitdir = make_repo(conf=CONF + 'RECALL_CITED_FAMILIES="ZED"\nRECALL_NODE_TAG_CLASS="a-f"\n')
    # A second root at the default a-z class, never the source copy's own tree: that tree's conf is
    # whatever the adopter running this suite declared.
    wide, _wide_kitdir = make_repo()
    seen = {}
    try:
        for label, kit, at, ids in (("own", root / tree_src.name, "-", (*good, *bad)),
                                    ("foreign", tree_src, str(root), ("ZED-aFoo-2", "TOOL-xFoo-3")),
                                    ("wide", tree_src, str(wide), ("TOOL-xFoo-3",))):
            p = subprocess.run([sys.executable, "-c", _PARSER_PROBE, str(kit), at, *ids],
                               cwd=str(root), capture_output=True, text=True, encoding="utf-8")
            assert p.returncode == 0, f"the {label} parser probe crashed:\n{p.stderr[-600:]}"
            seen[label] = json.loads(p.stdout)
    finally:
        cleanup(root)
        cleanup(wide)
    own = seen["own"]
    for ident, parts in good.items():
        assert own["parts"][ident] == parts, f"{ident} parsed as {own['parts'][ident]}, wanted {parts}"
    for ident in bad:
        assert own["parts"][ident] == "ValueError", f"{ident} was not refused naming it: {own['parts'][ident]}"
    assert own["alt"] == ["EXMP", "aFoo", 2], f"a caller-bound alt did not replace the families: {own['alt']}"
    assert own["positional"] == "TypeError", f"alt is not keyword-only: {own['positional']}"
    assert (own["lazy"], own["loaded"]) == (False, True), (
        f"tree_lib at import / after a call: {own['lazy']} / {own['loaded']}, wanted False / True")
    assert (own["id_re"], own["guards"]) == (0, 1), (
        f"ID_RE in the parser {own['id_re']}x, path guards in the module {own['guards']}x, wanted 0 and 1")
    assert own["cached"] == 1, f"one root and alt compiled {own['cached']} token regexes, wanted 1"
    foreign, wide_parts = seen["foreign"]["parts"], seen["wide"]["parts"]
    assert foreign["ZED-aFoo-2"] == ["ZED", "aFoo", 2], f"the foreign root lost its cited family: {foreign}"
    assert foreign["TOOL-xFoo-3"] == "ValueError", f"the foreign root's a-f slug class was not bound: {foreign}"
    assert wide_parts["TOOL-xFoo-3"] == ["TOOL", "xFoo", 3], (
        f"the a-z root refuses x too, so the root never moved the answer: {wide_parts}")
    return (f"{len(good)} parsed, {len(bad)} refused naming the id, alt keyword-only, tree_lib lazy; "
            "the foreign root binds its own families and slug class")


# --- TOOL-dTotalRecall-38: the split census and the flip probe's census check ---------------------
# One plant per split shape the census reads, and a control that takes index 0. TOOL-dTotalRecall-44
# S3 keys the census on the shape: three plants whose value is named for no id, or whose index or
# unpacking reads past the family, are listed; an index-0 split and an `rsplit` sequence read are not.
# TOOL-dTotalRecall-60 S3 S24: a larger maxsplit and a bare `rsplit` are listed, the safe index of each is
# not, and a line keeps its hit by the one census marker, never by the spelling before it.
_SPLIT_PLANTS = {
    "py-split": ("plant/py_split.py", 'slug = unit_id.split("-")[1]\n'),  # census: kept slug-grammar fixture text the arm plants
    "sh-cut": ("plant/sh_cut.sh", "slug=$(printf '%s' \"$unit_id\" | cut -d- -f2)\n"),  # census: kept slug-grammar fixture text the arm plants
    "sh-expansion": ("plant/sh_expansion.sh", "fam=${unit_id%%-*}\n"),  # census: kept slug-grammar fixture text the arm plants
    "control": ("plant/control.py", 'stem = path.split("-")[0]\n'),
    "py-unnamed": ("plant/py_unnamed.py", 'slug = i.split("-")[1]\n'),  # census: kept slug-grammar fixture text the arm plants
    "py-node": ("plant/py_node.py", "node = spec_id.split('-')[1][0]\n"),  # census: kept slug-grammar fixture text the arm plants
    "py-unpack": ("plant/py_unpack.py", 'fam, slug, seq = x.split("-")\n'),  # census: kept slug-grammar fixture text the arm plants
    "py-head": ("plant/py_head.py", 'fam = x.split("-")[0]\n'),
    "py-rsplit": ("plant/py_rsplit.py", 'seq = x.rsplit("-", 1)[1]\n'),
    "split-maxsplit-two": ("plant/split_maxsplit_two.py", 'slug = x.split("-", 2)[1]\n'),  # census: kept slug-grammar fixture text the arm plants
    "rsplit-bare": ("plant/rsplit_bare.py", 'slug = x.rsplit("-")[1]\n'),  # census: kept slug-grammar fixture text the arm plants
    "rsplit-maxsplit-two": ("plant/rsplit_maxsplit_two.py", 'stem = x.rsplit("-", 2)[0]\n'),  # census: kept slug-grammar fixture text the arm plants
    "rsplit-head": ("plant/rsplit_head.py", 'stem = x.rsplit("-", 1)[0]\n'),
    "split-rest": ("plant/split_rest.py", 'rest = x.split("-", 1)[1]\n'),
    "split-maxsplit-head": ("plant/split_maxsplit_head.py", 'fam = x.split("-", 2)[0]\n'),
    # the old spelling is split, so no line of this file spells it whole
    "old-marker": ("plant/old_marker.py", 'slug = x.split("-")[1]  # slug-' + "grammar: kept x\n"),  # census: kept slug-grammar fixture text the arm plants
    "new-marker": ("plant/new_marker.py", 'slug = x.split("-")[1]  # census: kept slug-grammar x\n'),  # census: kept slug-grammar fixture text the arm plants
}
_SPLIT_LISTED = {"py-split", "sh-cut", "sh-expansion", "py-unnamed", "py-node", "py-unpack", "split-maxsplit-two",
                 "rsplit-bare", "rsplit-maxsplit-two", "old-marker"}
# The re-pointed reader the clone reverts to its split, and the split it reverts to.
_REPOINTED = ("        return backlog.load_id_grammar().parse_id_parts(ident, None, alt=backlog.ANY_FAMILY)[1]\n",
              '        return ident.split("-")[1]\n')  # census: kept slug-grammar fixture text the arm plants


@check("the reader census lists each split shape, and the flip probe fails a clone that reverts a re-pointed reader")
def test_split_census_and_the_flip_probe_census_check():
    """TOOL-dTotalRecall-38 AC2, AC4 and TOOL-dTotalRecall-44 AC1. In `make_repo`'s throwaway tree,
    which carries every memory-tree `*.py`, that tree's own `id_grammar.py --readers` lists the
    `_SPLIT_LISTED` plants and no other, TOOL-dTotalRecall-60 AC3 and AC24's among them. Its `--flip-probe` over a clone of that tree names no
    census failure, and over the clone with `migrate_backlog.read_slug` reverted to its split and
    committed, every flip names the reverted line and the probe exits 1. The throwaway carries no
    policy kit, so its flips' other checks are not read here."""
    import extract as E
    mt = E.resolve_kit_dir("memory-tree", "tree_lib.py", KIT).name  # the name `make_repo` copies it under
    root, _kitdir = make_repo()
    clone = pathlib.Path(tempfile.mkdtemp(prefix="mrecall-flip-")).resolve()
    git = ["git", "-c", "user.name=selftest", "-c", "user.email=selftest@invalid", "-c", "core.autocrlf=false"]
    try:
        for rel, text in _SPLIT_PLANTS.values():
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text(text, encoding="utf-8", newline="\n")
        subprocess.run([*git, "-C", str(root), "add", "-A"], check=True, capture_output=True)
        subprocess.run([*git, "-C", str(root), "commit", "-q", "--no-verify", "-m", "fixture"],
                       check=True, capture_output=True)
        grammar = root / mt / "id_grammar.py"
        p = subprocess.run([sys.executable, str(grammar), "--readers"], cwd=str(root),
                           capture_output=True, text=True, encoding="utf-8")
        assert p.returncode == 0, f"--readers crashed:\n{p.stderr[-600:]}"
        listed = {name for name, (rel, _text) in _SPLIT_PLANTS.items() if f"{rel}:1:" in p.stdout}
        assert listed == _SPLIT_LISTED, f"the census listed the plants {sorted(listed)}"
        subprocess.run(["git", "clone", "-q", str(root), str(clone)], check=True, capture_output=True)
        subprocess.run(["git", "-C", str(clone), "remote", "remove", "origin"], check=True, capture_output=True)
        probe = [sys.executable, str(grammar), "--flip-probe", str(clone)]
        green = subprocess.run(probe, cwd=str(root), capture_output=True, text=True, encoding="utf-8")
        # the six flip rows, never the census-case rows the hyphenated flip adds (TOOL-dTotalRecall-53 S1 S16)
        flips = [ln for ln in green.stdout.splitlines() if ln.startswith("flip ") and " · " not in ln.split(":", 1)[0]]
        assert len(flips) == 6 and not [ln for ln in flips if "census lists" in ln], (
            f"the unreverted clone failed the census check:\n{green.stdout[-800:]}{green.stderr[-400:]}")
        reader = clone / mt / "migrate_backlog.py"
        text = reader.read_text(encoding="utf-8")
        assert text.count(_REPOINTED[0]) == 1, "the re-pointed read_slug line is not in the fixture's copy"
        reader.write_text(text.replace(*_REPOINTED), encoding="utf-8", newline="\n")
        subprocess.run([*git, "-C", str(clone), "commit", "-q", "--no-verify", "-am", "revert read_slug"],
                       check=True, capture_output=True)
        red = subprocess.run(probe, cwd=str(root), capture_output=True, text=True, encoding="utf-8")
        named = [ln for ln in red.stdout.splitlines()
                 if "census lists" in ln and f"{mt}/migrate_backlog.py:" in ln and _REPOINTED[1].strip() in ln]
        assert red.returncode == 1 and len(named) == 6, (
            f"exit {red.returncode}, {len(named)} of 6 flips named the reverted line:\n{red.stdout[-800:]}{red.stderr[-400:]}")
    finally:
        cleanup(root)
        cleanup(clone)
    return (f"{len(_SPLIT_LISTED)} split plants listed, the other {len(_SPLIT_PLANTS) - len(_SPLIT_LISTED)} not; "
            "6 flips name the reverted reader and the probe exits 1")


def main() -> int:
    # The live-log baseline is NOT taken here. It is taken at module scope, above the first `@check`,
    # because every arm runs at decoration time and a baseline taken in this function brackets
    # nothing. The block above the arms says what the bracket does and does not cover.
    order = [
        test_parser_vs_bash, test_no_conf_query, test_no_conf_adopt, test_empty_alias,
        test_spine_flat_layout, test_spine_nested_layout, test_durable_derives_families, test_chunk_arm_rolls_up,
        test_empty_spine_is_loud,
        test_zero_records_is_loud, test_empty_corpus_names_memory_root,
        test_conf_digest_both_directions, test_digest_covers_grammar_epoch, test_writes_nothing_in_worktree,
        test_alias_rebuild, test_dead_alias_is_loud,
        # TOOL-dTotalRecall-21: the index rows replace the cache, its eviction and its budget
        test_one_edit_extracts_one_pair, test_untracked_pair_stays_in_its_worktree,
        test_corrupt_index_refuses_and_survives, test_unborn_head_refuses,
        test_two_resets_over_recall_tables,
        test_printed_invocations_resolve,
        test_python3_only,
        test_scaffold_converges, test_skill_drift_reds, test_crlf_working_copy_is_not_drift,
        test_skill_description_invariants, test_hook_test,
        test_version_marker, test_verbatim_files, test_adopter_layout,
        test_declared_sources_reach_the_corpus, test_declared_source_absent_is_skipped,
        test_undeclared_file_stays_out, test_one_walk_two_callers,
        test_exclude_leaves_a_live_line_answering,
        # ported from adopter ic scripts/recall/selftest.py — the two verbatim files, the unforked half
        # of query.py, and the alias join
        test_chunk_matching, test_scoring, test_full_at_k_counts_targets_not_documents,
        test_fts_query_safety, test_alias_column_is_separate_and_downweighted,
        test_ensemble_arg_grammar, test_substrate_dispatch_is_total, test_rollup_dedupes_by_parent,
        test_fts_rows_number_from_zero_on_the_handed_connection, test_query_expr_refuses_empty_and_phrases_ids,
        test_rrf_is_rank_based_not_score_based, test_rrf_key_separates_two_windows_of_one_section,
        test_budget_bounds_emission_and_beats_full_documents,
        test_snippet_share_bounds_the_head_and_pointers_keep_the_rest,
        test_rewrite_terms_are_required_and_survive_verbatim,
        test_argv_grammar_and_the_refusal_are_gated, test_result_cap_keeps_the_true_hit_count,
        test_shown_paths_make_every_rank_recoverable,
        test_export_is_idempotent_and_leaks_no_query_text,
        test_export_day_counts_agree_with_an_independent_count,
        test_opened_attaches_to_an_explicit_qid_and_the_query_prints_it,
        test_alias_join_lands_on_the_named_record_and_only_it,
        test_alias_join_reaches_the_query_index, test_alias_on_versus_none_is_a_differential,
        test_the_selftest_pin_carries_an_unbroken_provenance_chain,
        test_repo_root_linked_worktree, test_extract_rejects_flag_in_path_slot,
        # TOOL-aRepatriatedFork-12: the four corpus-shape keys and the archive segment
        test_archive_segment_after_archive_is_durable, test_node_tag_class_is_declared,
        test_cited_families_are_ids_not_homes, test_build_qid_cutoff_is_read_from_conf,
        test_export_dir_is_declared_and_bounded, test_digest_follows_grammar_keys_only,
        # TOOL-aRepatriatedFork-40: the spec H1 anchor
        test_spec_h1_anchors_the_id_it_defines, test_spec_h1_record_outranks_a_citation,
        # TOOL-dHashedPrelude-2: the guard that brackets this suite, gated
        test_the_live_log_baseline_is_taken_before_any_arm_runs,
        test_the_live_log_verdict_is_total_over_its_states,
        # TOOL-aMendedFleet-34: the offline answer-used join
        test_used_joins_answers_to_the_next_commit,
        # TOOL-aMendedFleet-82: the head-ancestry arm of `--used`
        test_used_attributes_a_removed_worktree_by_head, test_used_counts_two_head_children_ambiguous,
        # TOOL-aGraftedHelix-4: supersession
        test_supersession_edges_and_map, test_supersession_order_moves_only_past_a_successor,
        test_supersession_tag_in_both_renderers,
        # TOOL-dTotalRecall-54: the id parser
        test_id_parts_parse_under_each_tree_grammar,
        # TOOL-dTotalRecall-38: the split census and the flip probe's census check
        test_split_census_and_the_flip_probe_census_check,
        # TOOL-dTotalRecall-43: the freed corpus copy and the absent playbook kit
        test_conf_change_frees_the_old_copy, test_query_without_playbook_kit_refuses,
    ]
    assert len(order) == len(_checks), f"{len(order)} arms declared, {len(_checks)} ran"
    # DECLARED-versus-RAN above is satisfied by deleting an arm from both halves; this is the
    # external number that is not. Appended as a check row rather than raised, so a stale pin
    # reports next to the arms instead of replacing them with a traceback.
    _checks.append(
        ("ok", "the declared arm count matches its pin", f"{len(order)} == SELFTEST_ARMS")
        if len(order) == SELFTEST_ARMS
        else ("FAIL", "the declared arm count matches its pin",
              f"{len(order)} arms ran, SELFTEST_ARMS pins {SELFTEST_ARMS} — bump it WITH its "
              "`N -> M on <date>` line, or restore what was deleted")
    )
    _chain = check_provenance_chain()
    _checks.append(
        ("ok", "the arm-count pin ends an unbroken provenance chain", f"ends at {SELFTEST_ARMS}")
        if not _chain
        else ("FAIL", "the arm-count pin ends an unbroken provenance chain", _chain)
    )

    # UNCONDITIONAL. A row that is absent reads as a clean run, so every state gets a row and the
    # count of appended run-property rows stops depending on the environment.
    _checks.append(_read_live_log_verdict())

    # TOOL-dRetiredFork-2 — the git-environment scrub at the top of this file, asserted rather than
    # trusted. Appended here for the same reason the sweep below is: it is a property of the RUN.
    # Every arm above built a throwaway repo, and `git init` under an inherited GIT_DIR does not
    # make a repo at the cwd — it RE-INITIALISES the repo GIT_DIR names, so run from a hook this
    # suite would rewrite the caller's repository. The scrub is process-level, so the assertion is
    # that the variables are gone from THIS process by the time any arm ran.
    _still_set = [k for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
                              "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_NAMESPACE",
                              "GIT_PREFIX") if k in os.environ]
    _checks.append(
        ("ok", "git's exported repository pointers were scrubbed before any arm ran", "8 checked")
        if not _still_set
        else ("FAIL", "git's exported repository pointers were scrubbed before any arm ran",
              f"still set: {', '.join(_still_set)}")
    )

    # The scratch sweep, asserted rather than assumed - the shape test_recall_floor.py already
    # uses. Appended after the arity assert on purpose: it is a property of the RUN, not a
    # declared arm, so it must not move the declared-vs-ran count.
    _leaked = [d for d in _SWEPT if d.exists()]
    _checks.append(
        ("ok", "every scratch repo this run created was removed", f"{len(_SWEPT)} swept")
        if not _leaked
        else ("FAIL", "every scratch repo this run created was removed",
              f"{len(_leaked)} of {len(_SWEPT)} survived, first: {_leaked[0]}")
    )

    for state, name, detail in _checks:
        print(f"{state:<5}{name}" + (f" — {detail}" if detail else ""))
    fails = sum(1 for s, _, _ in _checks if s == "FAIL")
    skips = sum(1 for s, _, _ in _checks if s == "skip")
    note = f", {skips} skipped" if skips else ""
    print(f"---- memory-recall selftest: {len(_checks) - fails - skips}/{len(_checks)} checks passed{note}")
    return 1 if fails else 0


# THE OWNER'S OPT-IN (TOOL-aWarnedSuite-2), INLINED byte-identically from the canonical copy named
# on its marker line and gated by the resolve-python self-test. Under an agent this suite starts
# only on the owner's typed grant, and an admitted run clears CLAUDECODE so what it nests runs too.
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


if __name__ == "__main__":
    check_suite_grant(os.path.basename(sys.argv[0]), "the memory-recall kit selftest leg")
    os.environ.pop("CLAUDECODE", None)
    raise SystemExit(main())
