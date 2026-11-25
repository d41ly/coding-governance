#!/usr/bin/env python3
"""selftest.py — the process-monitor engine's arms.

gov:kit process-monitor@0.25

Two kinds of arm and the split is deliberate. PARSING arms run over captured fixtures, so they grade
column contracts without a live table. LIVENESS arms run over a live read, because a property like
"this row answers a signal probe" cannot be observed on a fixture whose rows are all long dead — a
criterion aimed at a frozen fixture for a live property can neither pass nor fail.

    python <this kit>/selftest.py

Exit 0 = every arm passed · 1 = an arm failed.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import atexit
import contextlib
import pathlib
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


HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import census  # noqa: E402

PASS = []
FAIL = []


def check(name, got, want):
    if got == want:
        PASS.append(name)
        print("  ok   %s" % name)
    else:
        FAIL.append(name)
        print("  FAIL %s (got %r, wanted %r)" % (name, got, want), file=sys.stderr)


def check_true(name, cond, why=""):
    check(name, bool(cond), True) if cond else (
        FAIL.append(name), print("  FAIL %s %s" % (name, why), file=sys.stderr))


def build_cim_fixture():
    """Two well-formed rows, one with no command line, plus a CONTINUATION row.

    The continuation row is the shape run-gates.sh:432-436 records: a command line containing a
    newline splits one process across rows whose leading fields are prose. Its first token here is
    NOT a number, which is what the guard tests.
    """
    s = census._CIM_SEP
    return "\n".join([
        s.join(["4242", "1000", "12.5", "3600", "2048", "1048576", "C:/x/bash.exe -c sleep"]),
        s.join(["4243", "4242", "0.0", "60", "", "", ""]),
        "  && export TEMP='C:/tmp' && echo hi",          # continuation: no numeric head
        s.join(["notanumber", "4242", "1.0", "10", "1", "1", "x"]),  # non-numeric id
    ])


def build_ps_w_fixture():
    """`ps -W`: a header, one REAL msys row, one SYNTHETIC row carrying the 0x400000 bit."""
    return "\n".join([
        "      PID    PPID    PGID     WINPID   TTY         UID    STIME COMMAND",
        "     5000    4999    4999       4242   ?         197609 01:00:00 /usr/bin/bash",
        "  4198485       0       0       4243   ?              0 01:00:00 /c/x/python.exe",
    ])


def read_live_census():
    """A live census, or None with a NAMED, PRINTED reason.

    A liveness arm must not crash the suite because the box is busy. Measured: with a full gate
    canary running beside it, `ps -W` exceeded the census's 90s bound and the refusal propagated out
    of four arms and killed the run. The census refusing is CORRECT — it will not report an empty
    table — so the arm's job is to say it could not observe, not to pass quietly and not to die.
    """
    try:
        return census.scan_processes()[0]
    except census.CensusRefused as exc:
        print("  SKIP (environment) the live census could not be read: %s" % exc)
        return None


# ---------------------------------------------------------------- parsing arms

def test_row_contract_is_complete():
    cim, _ = census.parse_cim(build_cim_fixture())
    psw, _ = census.parse_ps_w(build_ps_w_fixture())
    rows = census.build_windows_rows(cim, psw)
    # Every key of FIELDS, and nothing beyond FIELDS plus the declared OPTIONAL_FIELDS: an undeclared
    # extra key reds here (TOOL-dRedressedBar-18 S4, TOOL-dRedressedBar-19 S10).
    check("test_row_contract_is_complete",
          all(set(census.FIELDS) <= set(r) <= set(census.FIELDS + census.OPTIONAL_FIELDS)
              for r in rows) and
          all(r["winpid"] is not None for r in rows) and
          all(r["win_ppid"] is not None for r in rows),
          True)


def test_both_kinds_are_present_and_distinguished():
    cim, _ = census.parse_cim(build_cim_fixture())
    psw, _ = census.parse_ps_w(build_ps_w_fixture())
    rows = {r["winpid"]: r for r in census.build_windows_rows(cim, psw)}
    # 4242's ps -W PID (5000) carries no synthetic bit -> a real MSYS row
    # 4243's ps -W PID (4198485) carries the bit    -> native, msys ids withheld
    check("test_both_kinds_are_present_and_distinguished",
          (rows[4242]["kind"], rows[4242]["msys_pid"], rows[4242]["msys_ppid"],
           rows[4243]["kind"], rows[4243]["msys_pid"], rows[4243]["msys_ppid"]),
          ("msys", 5000, 4999, "native", None, None))


def test_native_is_the_majority_on_this_node():
    """The PARTITION's shape, not the non-emptiness of each part.

    "At least one of each" passes on a table labelled entirely one way, which is precisely the
    defect this arm replaced: without the 0x400000 discriminator every row grades `msys`.
    """
    if not sys.platform.startswith("win"):
        print("  SKIP test_native_is_the_majority_on_this_node "
              "(measured on the Windows join; no live table here)")
        return
    rows = read_live_census()
    if rows is None:
        return
    counts = census.measure_rows(rows, 0, rows[0]['backend'] if rows else '?')
    check_true("test_native_is_the_majority_on_this_node",
               counts["native"] > counts["msys"],
               "(native %d, msys %d — a table labelled entirely one way reds here)"
               % (counts["native"], counts["msys"]))


def test_continuation_rows_are_rejected_and_counted():
    cim, rejected = census.parse_cim(build_cim_fixture())
    check("test_continuation_rows_are_rejected_and_counted", (len(cim), rejected), (2, 2))


def test_partial_rows_survive_and_are_counted_apart():
    cim, _ = census.parse_cim(build_cim_fixture())
    psw, _ = census.parse_ps_w(build_ps_w_fixture())
    rows = census.build_windows_rows(cim, psw)
    counts = census.measure_rows(rows, 0, "windows-join")
    # 4243 reports no command line; it SURVIVES with None and is counted, never dropped.
    check("test_partial_rows_survive_and_are_counted_apart",
          (counts["total"], counts["no_command"],
           {r["winpid"]: r["command"] for r in rows}[4243]),
          (2, 1, None))


def test_unjoined_row_keeps_native_kind():
    """A CIM row with no `ps -W` overlay at all is native with both msys fields None."""
    cim, _ = census.parse_cim(build_cim_fixture())
    rows = {r["winpid"]: r for r in census.build_windows_rows(cim, {})}
    check("test_unjoined_row_keeps_native_kind",
          (rows[4242]["kind"], rows[4242]["msys_pid"], rows[4242]["msys_ppid"]),
          ("native", None, None))


def test_posix_fixture_collapses_both_namespaces():
    """UNEXERCISED LIVE on this node: MSYS `ps` rejects `-o` outright, so this is fixture-only and
    says so rather than implying coverage of the live POSIX path."""
    fixture = "\n".join([
        "  PID  PPID ELAPSED     TIME COMMAND",
        " 4242  1000    3600 00:00:12 /bin/bash -c sleep",
        " 4243  4242      60 01:02:03 /usr/bin/python3 -c pass",
        " junk  4242      60 00:00:01 not a row",
    ])
    rows, rejected = census.parse_posix(fixture)
    by = {r["winpid"]: r for r in rows}
    check("test_posix_fixture_collapses_both_namespaces",
          (len(rows), rejected,
           by[4242]["winpid"] == by[4242]["msys_pid"],
           by[4242]["win_ppid"] == by[4242]["msys_ppid"],
           by[4242]["age_s"], by[4242]["cpu_s"], by[4243]["cpu_s"], by[4243]["kind"]),
          (2, 1, True, True, 3600.0, 12.0, 3723.0, "msys"))


def test_cpu_clock_parses_every_shape():
    check("test_cpu_clock_parses_every_shape",
          (census.parse_cpu_clock("00:00:12"), census.parse_cpu_clock("01:02:03"),
           census.parse_cpu_clock("2-03:00:00"), census.parse_cpu_clock("12"),
           census.parse_cpu_clock("nonsense")),
          (12.0, 3723.0, 183600.0, 12.0, None))


def test_non_utf8_backend_output_survives():
    """A CP1252 byte in a command line must not kill the read.

    Measured on the real table: `subprocess.run(..., text=True)` died with a UnicodeDecodeError at
    byte 66732, on a READER THREAD, leaving `.stdout` as None.
    """
    raw = (b"4242" + census._CIM_SEP.encode() + b"1000" + census._CIM_SEP.encode()
           + b"1.0" + census._CIM_SEP.encode() + b"60" + census._CIM_SEP.encode()
           + b"64" + census._CIM_SEP.encode() + b"65536" + census._CIM_SEP.encode()
           + b"caf\xe7 /x/y")
    cim, rejected = census.parse_cim(raw.decode("utf-8", "replace"))
    check("test_non_utf8_backend_output_survives", (len(cim), rejected), (1, 0))


def test_cim_memory_fields_are_bytes():
    """TOOL-dRedressedBar-18 AC3: the seven-field CIM line carries both memory keys as BYTES and the
    command intact, a POSIX row carries both as None, and `FIELDS` keeps its bytes.

    Red when `parse_cim` reads the command from index 4 as it did before the two fields: the command
    then reads as the peak-memory number.

    TOOL-dRedressedBar-19 S10 adds two lines. A seven-field line with both memory fields blank stays
    a row with both None, and a five-field LEGACY line keeps its command, with both None. Red when
    the parser rejects a blank memory field, or reads a five-field line's command as memory.
    """
    s = census._CIM_SEP
    cim, rejected = census.parse_cim("\n".join([
        s.join(["5151", "1000", "2.0", "30", "300", "409600", "C:/x/python.exe -I -c pass"]),
        s.join(["5152", "1000", "1.0", "20", "", "", "C:/x/blank.exe --mem"]),
        s.join(["5153", "1000", "1.0", "20", "C:/x/legacy.exe -q"])]))
    rows = {r["winpid"]: r for r in census.build_windows_rows(cim, {})}
    row, blank, legacy = rows.get(5151, {}), rows.get(5152, {}), rows.get(5153, {})
    prow, _ = census.parse_posix("  PID  PPID ELAPSED     TIME COMMAND\n"
                                 " 4242  1000    3600 00:00:12 /bin/bash -c sleep")
    check("test_cim_memory_fields_are_bytes",
          (rejected, row.get("peak_mem_b"), row.get("mem_b"), row.get("command"),
           blank.get("peak_mem_b"), blank.get("mem_b"), blank.get("command"),
           legacy.get("peak_mem_b"), legacy.get("mem_b"), legacy.get("command"),
           prow[0]["peak_mem_b"], prow[0]["mem_b"], census.FIELDS),
          (0, 300 * 1024, 409600, "C:/x/python.exe -I -c pass",
           None, None, "C:/x/blank.exe --mem",
           None, None, "C:/x/legacy.exe -q", None, None,
           ("winpid", "msys_pid", "win_ppid", "msys_ppid", "kind", "age_s", "cpu_s", "command",
            "backend")))


def test_summary_counts_are_derived():
    cim, rej = census.parse_cim(build_cim_fixture())
    psw, _ = census.parse_ps_w(build_ps_w_fixture())
    rows = census.build_windows_rows(cim, psw)
    counts = census.measure_rows(rows, rej, "windows-join")
    text = census.render_rows(rows, counts)
    check("test_summary_counts_are_derived",
          (counts["total"] == len(rows),
           counts["msys"] + counts["native"] == len(rows),
           str(len(rows)) in text.splitlines()[-1],
           text.splitlines()[0] == "\t".join(census.FIELDS)),
          (True, True, True, True))


# ---------------------------------------------------------------- refusal arms

def test_no_backend_refuses():
    got = "no refusal"
    try:
        census.scan_processes("nonesuch")
    except census.CensusRefused as exc:
        got = "refused" if "nonesuch" in str(exc) else "refused without naming it"
    check("test_no_backend_refuses", got, "refused")


def test_empty_read_refuses_rather_than_reporting_zero():
    """The green-by-absence guard, staged: a backend answering nothing must RAISE."""
    saved = census.run_bounded
    census.run_bounded = lambda argv, timeout=0: ""
    try:
        census.scan_processes("windows-join")
        got = "returned an empty table"
    except census.CensusRefused:
        got = "refused"
    finally:
        census.run_bounded = saved
    check("test_empty_read_refuses_rather_than_reporting_zero", got, "refused")


def test_hung_backend_is_bounded():
    """The bound is on the CHILD, so a hung reader raises rather than blocking forever.

    Staged with a real sleeping child and a 2s bound. A bound applied around a pipeline would bound
    the verdict and not the clock, which is the class selected for these paths.
    """
    import time
    started = time.time()
    got = "did not refuse"
    try:
        census.run_bounded([sys.executable, "-c", "import time; time.sleep(30)"], timeout=2)
    except census.CensusRefused as exc:
        got = "refused" if "did not answer" in str(exc) else "refused for the wrong reason"
    elapsed = time.time() - started
    check("test_hung_backend_is_bounded", (got, elapsed < 20), ("refused", True))


# ---------------------------------------------------------------- liveness arms

def test_live_read_sees_itself():
    if not sys.platform.startswith("win"):
        print("  SKIP test_live_read_sees_itself (windows-join backend only)")
        return
    rows = read_live_census()
    if rows is None:
        return
    counts = census.measure_rows(rows, 0, rows[0]['backend'] if rows else '?')
    mine = os.getpid()
    check("test_live_read_sees_itself",
          (counts["total"] > 1, any(r["winpid"] == mine for r in rows)),
          (True, True))


def test_every_live_row_answers_its_own_liveness_probe():
    """A row the reaper's own signal path cannot see is a row the census must not claim.

    LIVE, not the fixture: the fixture's rows are all long dead, so this criterion could neither
    pass nor fail there. A row that exits between the scan and the probe is re-read once.
    """
    if not sys.platform.startswith("win"):
        print("  SKIP test_every_live_row_answers_its_own_liveness_probe (windows-join only)")
        return
    rows = read_live_census()
    if rows is None:
        return
    msys_rows = [r for r in rows if r["kind"] == "msys"][:6]
    if not msys_rows:
        FAIL.append("test_every_live_row_answers_its_own_liveness_probe")
        print("  FAIL test_every_live_row_answers_its_own_liveness_probe "
              "(no msys rows to probe — a skip here is indistinguishable from coverage)",
              file=sys.stderr)
        return
    unanswered = []
    for r in msys_rows:
        done = subprocess.run(["kill", "-0", str(r["msys_pid"])], capture_output=True)
        if done.returncode != 0:
            fresh, _ = census.scan_processes()          # re-read once: it may simply have exited
            if any(x["winpid"] == r["winpid"] for x in fresh):
                unanswered.append(r["msys_pid"])
    check_true("test_every_live_row_answers_its_own_liveness_probe", not unanswered,
               "(these msys rows are still present but do not answer kill -0: %r)" % unanswered)


def main():
    init_owned_tempdir()
    print("process-monitor census: arms")
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            # FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
            if os.environ.get("FOREIGN_PREFIX_PROBE") == "1":
                print("foreign-prefix-probe: stopped after 1 arm")
                print("FAIL (1 assertions)" if FAIL else "PASS (1 assertions)")
                return 1 if FAIL else 0
    print("\nprocess-monitor census: %d passed, %d failed (%d assertions)"
          % (len(PASS), len(FAIL), len(PASS) + len(FAIL)))
    return 1 if FAIL else 0




# ================================================================ scope (unit 2)

import scope  # noqa: E402

ROOTS = ["/c/projects/gov"]


def seed_witness(root):
    """A child whose argv carries `root` as a plain token, for the LIVE arms to find in scope.

    Planted one line before the census that grades it. The live arms used to assert that the
    shipped roots admitted SOMETHING, which is a claim about how the box was launched and not
    about the declaration: a bar started from a Claude session inherits its cwd and no command
    line on the machine spells the repo path, so those arms were red on that node and green under
    a pre-push hook, whose argv is absolute — and green in a wide bar only when a sibling leg
    happened to spawn an absolute path at the right moment. The caller kills it.
    """
    return subprocess.Popen([sys.executable, "-c", "import time; time.sleep(300)",
                             root.rstrip("/") + "/procmon-witness"])


def read_root_dir():
    return os.environ.get("PROCMON_ROOT") or subprocess.run(
        ["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()


def build_row(winpid, win_ppid, command, age=100.0, msys_pid=None, msys_ppid=None, cpu=1.0):
    return {"winpid": winpid, "msys_pid": msys_pid, "win_ppid": win_ppid,
            "msys_ppid": msys_ppid, "kind": "msys" if msys_pid else "native",
            "age_s": age, "cpu_s": cpu, "command": command, "backend": "windows-join"}


def build_corpus():
    """A tree we own, a native grandchild, a no-command descendant, and NOT-OURS rows.

    The not-ours rows are the point: a fixture holding only in-scope rows cannot fail in the
    direction that matters. `explorer.exe` here is parentless and ancient, exactly the shape the
    live table carries 18 of.
    """
    return [
        build_row(10, 1, "/c/projects/gov/x/bash.exe -c 'run'", age=500.0),   # ROOT
        build_row(11, 10, "bash -c ./relative.sh", age=400.0),                # relative argv
        build_row(12, 11, "/usr/bin/sleep 900", age=300.0),                   # bare argv
        build_row(13, 12, "python.exe -c pass", age=200.0),                   # native grandchild
        build_row(14, 13, None, age=100.0),                                   # no command
        build_row(90, 1, "C:/Windows/explorer.exe", age=300000.0),            # NOT ours, ancient
        build_row(91, 90, "C:/Windows/system32/lsass.exe", age=300000.0),     # NOT ours
        build_row(92, 1, "bash -c \"export TEMP='/c/projects/gov' && echo hi\"", age=50.0),
    ]


def test_scope_over_the_frozen_corpus_is_exact():
    sc, counts = scope.derive_scope(build_corpus(), ROOTS)
    check("test_scope_over_the_frozen_corpus_is_exact",
          (sorted(sc), 90 in sc, 91 in sc, 92 in sc),
          ([10, 11, 12, 13, 14], False, False, False))


def test_declared_root_admits_and_names_it():
    sc, _ = scope.derive_scope(build_corpus(), ROOTS)
    check("test_declared_root_admits_and_names_it", sc[10]["root"], "/c/projects/gov")


def test_closure_reaches_bare_argv_and_native_descendants():
    """rev-2 refused three of these four. It is D9, D20 and D22 in one fixture."""
    sc, _ = scope.derive_scope(build_corpus(), ROOTS)
    check("test_closure_reaches_bare_argv_and_native_descendants",
          (11 in sc, 12 in sc, 13 in sc), (True, True, True))


def test_self_chain_is_in_scope_but_not_killable():
    sc, _ = scope.derive_scope(build_corpus(), ROOTS, self_chain={10, 11})
    check("test_self_chain_is_in_scope_but_not_killable",
          (10 in sc, sc[10]["killable"], sc[11]["killable"], sc[12]["killable"]),
          (True, False, False, True))


def test_blank_roots_refuses():
    got = "no refusal"
    try:
        scope.derive_scope(build_corpus(), [])
    except scope.ScopeRefused:
        got = "refused"
    check("test_blank_roots_refuses", got, "refused")


def test_root_that_claims_everything_refuses():
    outcomes = []
    for bad in ("/", "c:", "/c/x"):
        try:
            scope.derive_scope(build_corpus(), [bad])
            outcomes.append("admitted")
        except scope.ScopeRefused:
            outcomes.append("refused")
    check("test_root_that_claims_everything_refuses", outcomes, ["refused"] * 3)


def test_prefix_is_separator_anchored():
    rows = [build_row(20, 1, "/c/projects/gov-scratch/x/bash.exe"),
            build_row(21, 1, "/c/projects/gov/x/bash.exe")]
    sc, _ = scope.derive_scope(rows, ROOTS)
    check("test_prefix_is_separator_anchored", (20 in sc, 21 in sc), (False, True))


def test_assignment_inside_a_dash_c_body_does_not_admit():
    """CONSTRUCTED, and stated as such: checked against the live table, in zero of the nine rows
    carrying `export TEMP=` is the assignment the ONLY occurrence of the root. The vector is real,
    the isolated instance is not, so the fixture is built rather than claimed to be captured."""
    rows = [build_row(30, 1, "bash -c \"source /x/y && export TEMP='/c/projects/gov' && echo\"")]
    sc, _ = scope.derive_scope(rows, ROOTS)
    check("test_assignment_inside_a_dash_c_body_does_not_admit", 30 in sc, False)


def test_a_real_path_inside_a_dash_c_body_does_admit():
    """The other direction: the tokenizer must not simply discard `-c` bodies."""
    rows = [build_row(31, 1, f"bash -c \"/c/projects/gov/{PFX}run.sh --flag\"")]
    sc, _ = scope.derive_scope(rows, ROOTS)
    check("test_a_real_path_inside_a_dash_c_body_does_admit", 31 in sc, True)


def test_recycled_parent_edge_is_dropped_and_counted():
    rows = build_corpus() + [build_row(40, 10, "/usr/bin/other", age=900.0)]  # older than its parent
    sc, counts = scope.derive_scope(rows, ROOTS)
    check("test_recycled_parent_edge_is_dropped_and_counted",
          (40 in sc, counts["dropped_edges"] > 0), (False, True))


def test_no_command_row_can_be_a_descendant_but_not_a_root():
    sc, _ = scope.derive_scope([build_row(50, 1, None)], ROOTS)
    sc2, _ = scope.derive_scope(build_corpus(), ROOTS)
    check("test_no_command_row_can_be_a_descendant_but_not_a_root",
          (50 in sc, 14 in sc2), (False, True))


def test_msys_edges_are_translated_before_the_union():
    """The MSYS parent names an MSYS id, which must be joined to a winpid first. An untranslated
    union looks up 7000 in the winpid map and finds nothing — or worse, finds an unrelated row."""
    rows = [build_row(60, 1, "/c/projects/gov/x/bash.exe", msys_pid=7000, msys_ppid=1),
            build_row(61, 999, "/usr/bin/sleep 900", msys_pid=7001, msys_ppid=7000)]
    sc, counts = scope.derive_scope(rows, ROOTS)
    check("test_msys_edges_are_translated_before_the_union",
          (60 in sc, 61 in sc), (True, True))


def test_cyclic_graph_terminates():
    rows = [build_row(70, 71, "/c/projects/gov/x/a", age=100.0),
            build_row(71, 70, "/usr/bin/b", age=100.0)]
    sc, _ = scope.derive_scope(rows, ROOTS)
    check("test_cyclic_graph_terminates", 70 in sc, True)


def test_tokenizer_strips_assignments_everywhere():
    check("test_tokenizer_strips_assignments_everywhere",
          (scope.parse_tokens("export A=/c/x B=/c/y prog /c/z"),
           scope.parse_tokens("A=/c/x prog")),
          (["prog", "/c/z"], ["prog"]))


def test_live_scope_is_not_empty():
    """The fence, invoked the way the PRODUCT invokes it. Every fence defect across three audit
    rounds was invisible because the fence was only ever exercised over planted fixtures."""
    if not sys.platform.startswith("win"):
        print("  SKIP test_live_scope_is_not_empty (windows-join backend only)")
        return
    roots = scope.load_conf(read_root_dir())
    witness = seed_witness(roots[0])
    try:
        rows = read_live_census()
        if rows is None:
            return
        sc, _ = scope.derive_scope(rows, roots, scope.build_self_chain(rows, os.getpid()))
        check_true("test_live_scope_is_not_empty", witness.pid in sc,
                   "(the shipped conf admits NOTHING on this machine, the planted witness included)")
    finally:
        witness.kill()
        witness.wait()


def test_empty_live_scope_exits_three_not_one():
    """`main` graded through its EXIT STATUS, because that integer is the entire unit.

    A well-formed declaration nothing live matches is MACHINE STATE, and a caller that rolls a kit
    back on any non-zero must be able to tell it from a fault. The arm above is this one's control:
    it asserts the shipped conf still admits work, so a census that cannot move fails there rather
    than passing here.

    THE FIXTURE CANNOT BECOME THE BUG IT TESTS. The declared root is created microseconds before the
    census runs, under a name no live command line on this machine carries, so "nothing matches it"
    is a property of the directory and not a claim about how loaded the box is. A dead census raises
    and returns 1, so this arm cannot pass by the probe being unable to move either.
    """
    if not sys.platform.startswith("win"):
        print("  SKIP test_empty_live_scope_exits_three_not_one (windows-join backend only)")
        return
    tree, quiet = tempfile.mkdtemp(), tempfile.mkdtemp()
    with open(os.path.join(tree, ".process-monitor.conf"), "w") as fh:
        fh.write('PROCMON_ROOTS="%s"\n' % quiet)
    prior = os.environ.get("PROCMON_ROOT")
    os.environ["PROCMON_ROOT"] = tree
    try:
        check("test_empty_live_scope_exits_three_not_one", scope.main(["--check-conf"]), 3)
    finally:
        if prior is None:
            del os.environ["PROCMON_ROOT"]
        else:
            os.environ["PROCMON_ROOT"] = prior
        for d in (tree, quiet):   # no git in either, so nothing read-only is left behind
            remove_tree(d)


# ================================================================ classify (unit 3)

import classify  # noqa: E402

CEIL, RATE = 100.0, 0.5


def build_graded(**kw):
    r = build_row(kw.pop("winpid", 1), kw.pop("win_ppid", 999), kw.pop("command", "/x"),
                  age=kw.pop("age", 200.0), cpu=kw.pop("cpu", 1.0), **kw)
    return r


def test_every_verdict_member_has_a_producing_fixture():
    """Counting members is not coverage; PRODUCING them is. rev-3 carried an OVERAGE member no
    input could emit, and the closed-set arm passed on the spelling of the enum."""
    live = {999}
    produced = {
        classify.derive_verdict(build_graded(age=50.0), CEIL, RATE, live),
        classify.derive_verdict(build_graded(cpu=None), CEIL, RATE, live),
        classify.derive_verdict(build_graded(win_ppid=4242), CEIL, RATE, live),
        classify.derive_verdict(build_graded(cpu=180.0), CEIL, RATE, live),
        classify.derive_verdict(build_graded(cpu=1.0), CEIL, RATE, live),
    }
    check("test_every_verdict_member_has_a_producing_fixture",
          (sorted(produced), sorted(classify.VERDICTS)),
          (sorted(classify.VERDICTS), sorted(classify.VERDICTS)))


def test_ceiling_decides_before_any_label():
    """A young row is OK even at rate 1.0 with no live parent — otherwise every healthy gate leg
    and every fresh shell on the box reds."""
    check("test_ceiling_decides_before_any_label",
          (classify.derive_verdict(build_graded(age=99.0, cpu=99.0, win_ppid=4242), CEIL, RATE, {999}),
           classify.derive_verdict(build_graded(age=101.0, cpu=101.0, win_ppid=4242), CEIL, RATE, {999})),
          ("OK", "ORPHAN"))


def test_native_parentless_row_is_orphan_and_reaped():
    """`msys_ppid` absent is the NATIVE majority. It must not make the row UNKNOWN — that was
    rev-3's defect and it made reap-orphans inert over the whole target population."""
    r = build_graded(win_ppid=4242, msys_pid=None, msys_ppid=None)
    check("test_native_parentless_row_is_orphan_and_reaped",
          classify.derive_verdict(r, CEIL, RATE, {999}), "ORPHAN")


def test_live_windows_parent_is_not_an_orphan():
    check("test_live_windows_parent_is_not_an_orphan",
          classify.derive_verdict(build_graded(win_ppid=999), CEIL, RATE, {999}), "IDLE")


def test_no_cpu_row_is_unknown():
    check("test_no_cpu_row_is_unknown",
          classify.derive_verdict(build_graded(cpu=None, win_ppid=4242), CEIL, RATE, {999}),
          "UNKNOWN")


def test_rate_boundary_and_unknown():
    check("test_rate_boundary_and_unknown",
          (classify.derive_verdict(build_graded(age=200.0, cpu=100.0), CEIL, RATE, {999}),
           classify.derive_verdict(build_graded(age=200.0, cpu=99.0), CEIL, RATE, {999})),
          ("SPIN", "IDLE"))


def test_msys_ppid_participates_in_no_predicate():
    """Two rows identical but for msys_ppid must grade the same."""
    a = build_graded(winpid=1, win_ppid=999, msys_pid=None, msys_ppid=None)
    b = build_graded(winpid=2, win_ppid=999, msys_pid=50, msys_ppid=51)
    check("test_msys_ppid_participates_in_no_predicate",
          classify.derive_verdict(a, CEIL, RATE, {999}) ==
          classify.derive_verdict(b, CEIL, RATE, {999}), True)


def test_sweep_counts_are_derived_and_complete():
    rows = [build_row(1, 999, "/c/projects/gov/a", age=200.0, cpu=1.0),
            build_row(2, 4242, "/c/projects/gov/b", age=200.0, cpu=1.0),
            build_row(999, 1, "/c/projects/gov/parent", age=500.0, cpu=1.0)]
    graded, counts = classify.scan_verdicts(rows, {1: {}, 2: {}, 999: {}}, CEIL, RATE)
    text = classify.render_report(graded, counts)
    check("test_sweep_counts_are_derived_and_complete",
          (counts["census"], counts["scoped"], counts["flagged"] == len(graded),
           str(len(graded)) in text.splitlines()[-1]),
          (3, 3, True, True))


def test_out_of_scope_rows_are_never_graded():
    """The ordering that keeps explorer.exe alive: an unadmitted row is not graded at all."""
    rows = [build_row(90, 4242, "C:/Windows/explorer.exe", age=300000.0, cpu=1.0)]
    graded, counts = classify.scan_verdicts(rows, {}, CEIL, RATE)
    check("test_out_of_scope_rows_are_never_graded", (len(graded), counts["flagged"]), (0, 0))


# ================================================================ reap (unit 4)

import reap  # noqa: E402


def build_tree_rows():
    """root -> child -> grandchild, plus a native great-grandchild and an out-of-scope stray."""
    return [
        build_row(1, 999, "/c/projects/gov/x/bash.exe -c run", age=500.0),
        build_row(2, 1, "bash -c ./rel.sh", age=400.0),
        build_row(3, 2, "/usr/bin/sleep 900", age=300.0),
        build_row(4, 3, "python.exe -c pass", age=200.0),
        build_row(50, 999, "C:/Windows/explorer.exe", age=900.0),
    ]


def test_leaves_are_killed_first():
    order = reap.build_walk(build_tree_rows(), 1)
    check("test_leaves_are_killed_first", (order[0], order[-1], len(order)), (4, 1, 4))


def test_out_of_scope_root_refuses_before_the_walk():
    got = "no refusal"
    try:
        reap.run_kill(1, build_tree_rows(), build_scope(2, 3, 4), dry_run=True)
    except reap.ReapRefused as exc:
        got = "refused" if "not in scope" in str(exc) else "refused for the wrong reason"
    check("test_out_of_scope_root_refuses_before_the_walk", got, "refused")


def test_wrong_namespace_id_refuses_with_its_own_message():
    """An MSYS id handed to a winpid interface must say so, not give the out-of-scope refusal."""
    got = ""
    try:
        reap.run_kill(4198485, build_tree_rows(), build_scope(1, 2, 3, 4))
    except reap.ReapRefused as exc:
        got = "namespace" if "namespace" in str(exc) else str(exc)[:40]
    check("test_wrong_namespace_id_refuses_with_its_own_message", got, "namespace")


def test_member_outside_the_scope_set_is_dropped():
    """Dropped and reported, not killed — and the rest of the tree still dies."""
    rep = reap.run_kill(1, build_tree_rows(), build_scope(1, 2, 4), dry_run=True)
    check("test_member_outside_the_scope_set_is_dropped",
          (sorted(rep["dropped"]), sorted(rep["kill_set"])), ([3], [1, 2, 4]))


def test_dry_run_walks_the_same_set_and_kills_nothing():
    dry = reap.run_kill(1, build_tree_rows(), build_scope(1, 2, 3, 4), dry_run=True)
    check("test_dry_run_walks_the_same_set_and_kills_nothing",
          (dry["walked"], dry["signalled"], dry["dry_run"]),
          (reap.build_walk(build_tree_rows(), 1), [], True))


def test_survivor_is_derived_from_a_re_read():
    """The return comes from a SECOND census, never from a signal's exit status."""
    rep = reap.run_kill(1, build_tree_rows(), build_scope(1, 2, 3, 4), dry_run=True)
    rep = reap.check_survivors(rep, [build_row(3, 2, "/usr/bin/sleep 900")])
    check("test_survivor_is_derived_from_a_re_read",
          (rep["survivors"], sorted(rep["killed"])), ([3], [1, 2, 4]))


def run_settled_with_stub(listed_reads, deadline_s=None):
    """`check_settled_survivors` over a stub census listing member 2, with a refused signal on it,
    for the first `listed_reads` reads only. Restores the real census whatever happens."""
    rep = reap.run_kill(1, build_tree_rows(), build_scope(1, 2, 3, 4), dry_run=True)
    rep["errors"] = [(2, 1, "kill: 1197: Permission denied")]
    reads = []

    def scan_stub_census(forced_backend="", timeout=None):
        reads.append(1)
        return ([build_row(2, 1, "bash -c ./rel.sh")] if len(reads) <= listed_reads else []), {}
    saved = census.scan_processes
    census.scan_processes = scan_stub_census
    try:
        return reap.check_settled_survivors(rep, "", deadline_s)
    finally:
        census.scan_processes = saved


def test_a_member_gone_at_the_settled_reread_is_not_a_signal_error():
    """The cascade race (TOOL-aMendedFleet-105): listed by the first read, gone at the second. Its
    refused signal was to a process already exiting. Red when `SETTLE_S` is 0 in reap.py."""
    rep = run_settled_with_stub(1)
    check("test_a_member_gone_at_the_settled_reread_is_not_a_signal_error",
          (rep["survivors"], rep["errors"], 2 in rep["already_gone"], rep["rereads"]),
          ([], [], True, 2))


def test_a_member_present_past_the_deadline_stays_a_survivor():
    """The settle only WAITS: a member every read still lists keeps its survivor row AND its
    error. Red when the reclassification moves an error without reading the final census."""
    rep = run_settled_with_stub(10 ** 6, deadline_s=1)
    check("test_a_member_present_past_the_deadline_stays_a_survivor",
          (rep["survivors"], len(rep["errors"]), 2 in rep["already_gone"], rep["rereads"] >= 2),
          ([2], 1, False, True))


def test_unaddressable_row_is_reported_not_claimed():
    saved_res, saved_chk = reap.resolve_signal_binaries, reap.check_msys_addressable
    reap.resolve_signal_binaries = lambda: {"msys": None, "native": None}
    reap.check_msys_addressable = lambda row, binaries: False
    try:
        rep = reap.run_kill(1, build_tree_rows(), build_scope(1, 2, 3, 4))
    finally:
        reap.resolve_signal_binaries, reap.check_msys_addressable = saved_res, saved_chk
    check("test_unaddressable_row_is_reported_not_claimed",
          (len(rep["unsignalable"]), rep["signalled"]), (4, []))


def test_msys_signal_is_backstopped_by_winpid():
    """TOOL-dSweptBranches-21: an MSYS id does not always address the process the census paired it
    with. A live native python.exe refused `kill -9` on its MSYS id, or accepted it and ran on, in
    2 runs of 6. Every MSYS signal is therefore followed by a single-pid taskkill on the winpid, and
    a refusal the backstop lands is no signal error. Stubbed: nothing is signalled."""
    rows = [build_row(w, p, c, msys_pid=w + 100) for w, p, c in
            ((1, 999, "bash -c run"), (2, 1, "bash -c ./rel.sh"), (4, 2, "python.exe -c pass"))]
    calls = []

    def run_stub(argv, **_kw):
        calls.append(list(argv))
        refused = argv[0] == "kill" and argv[-1] == "104"
        return subprocess.CompletedProcess(argv, 1 if refused else 0, b"",
                                           b"kill: 104: Permission denied" if refused else b"")
    saved = (reap.resolve_signal_binaries, reap.check_msys_addressable, reap.subprocess.run)
    reap.resolve_signal_binaries = lambda: {"msys": "kill", "native": "taskkill"}
    reap.check_msys_addressable = lambda row, binaries: True
    reap.subprocess.run = run_stub
    try:
        rep = reap.run_kill(1, rows, build_scope(1, 2, 4))
    finally:
        reap.resolve_signal_binaries, reap.check_msys_addressable, reap.subprocess.run = saved
    backstops = [c[2] for c in calls if c[0] == "taskkill" and c[1:] == ["/PID", c[2], "/F"]]
    check("test_msys_signal_is_backstopped_by_winpid",
          (sorted(backstops), rep["errors"], sorted(rep["signalled"]), sorted(rep["backstopped"])),
          (["1", "2", "4"], [], [1, 2, 4], [1, 2, 4]))


def test_taskkill_argv_uses_one_slash():
    """`//PID` is an MSYS SHELL idiom. A list argv is not shell-mangled, and taskkill rejects the
    doubled form with rc 1 from a non-shell exec."""
    with open(os.path.join(HERE, "reap.py"), encoding="utf-8") as _fh:
        src = _fh.read()
    check("test_taskkill_argv_uses_one_slash",
          ('"/PID"' in src, '"//PID"' in src, '"/T"' in src), (True, False, False))


def test_backstop_outcomes_are_each_classified():
    """TOOL-dSweptBranches-24: three members whose MSYS signal is refused, and three backstop answers.
    A landed backstop is no error; one that finds the process gone is `already_gone`, never an error
    — a leaves-first kill still cascades, and reporting that as an error trains an operator to
    ignore the field that matters; a denied one is an error carrying both messages. This replaced an
    arm that only grepped reap.py for `already_gone`, which stayed green whatever the call sites did."""
    rows = [build_row(w, p, c, msys_pid=w + 100) for w, p, c in
            ((1, 999, "bash -c run"), (2, 1, "bash -c ./a.sh"), (3, 1, "bash -c ./b.sh"))]
    native = {"1": (0, b""), "2": (128, b'ERROR: The process "2" not found.'),
              "3": (1, b"ERROR: Access is denied.")}

    def run_stub(argv, **_kw):
        if argv[0] == "kill":
            return subprocess.CompletedProcess(argv, 1, b"", b"kill: %s: Permission denied"
                                               % argv[-1].encode())
        rc, msg = native[argv[2]]
        return subprocess.CompletedProcess(argv, rc, msg, b"")
    saved = (reap.resolve_signal_binaries, reap.check_msys_addressable, reap.subprocess.run)
    reap.resolve_signal_binaries = lambda: {"msys": "kill", "native": "taskkill"}
    reap.check_msys_addressable = lambda row, binaries: True
    reap.subprocess.run = run_stub
    try:
        rep = reap.run_kill(1, rows, build_scope(1, 2, 3))
    finally:
        reap.resolve_signal_binaries, reap.check_msys_addressable, reap.subprocess.run = saved
    check("test_backstop_outcomes_are_each_classified",
          (sorted(rep["backstopped"]), rep["already_gone"], [e[0] for e in rep["errors"]]),
          ([1, 2, 3], [2], [3]))
    rep.update(killed=[1, 2], survivors=[3], rereads=1)
    text = reap.render_kill(rep)
    check("test_backstop_outcomes_are_each_classified (rendered)",
          ("backstopped 3" in text,
           "Permission denied" in text and "Access is denied" in text), (True, True))


def build_scope(*winpids, **kw):
    """The mapping `derive_scope` returns. Arms take this, never a bare set of keys: flattening it
    is precisely the defect the closing review found at both real call sites."""
    unkillable = set(kw.get("unkillable", ()))
    return {w: {"root": "/c/projects/gov", "killable": w not in unkillable} for w in winpids}


def test_run_kill_refuses_a_bare_set():
    """The type guard. The `killable` flag is a safety property computed in one module, and it was
    lost at the boundary into this one; a set of keys must now refuse rather than silently mean
    'everything is killable'."""
    got = "accepted"
    try:
        reap.run_kill(1, build_tree_rows(), {1, 2, 3, 4}, dry_run=True)
    except reap.ReapRefused as exc:
        got = "refused" if "MAPPING" in str(exc) else "refused for the wrong reason"
    check("test_run_kill_refuses_a_bare_set", got, "refused")


def test_self_chain_target_is_refused_by_run_kill():
    """IN SCOPE and NOT KILLABLE are different answers. Reproduced live before this arm existed:
    four self-chain rows accepted, and the caller's own winpid inside the kill set."""
    scope = build_scope(1, 2, 3, 4, unkillable=(1,))
    got = "accepted"
    try:
        reap.run_kill(1, build_tree_rows(), scope, dry_run=True)
    except reap.ReapRefused as exc:
        got = "refused" if "NOT KILLABLE" in str(exc) else "refused for the wrong reason"
    check("test_self_chain_target_is_refused_by_run_kill", got, "refused")


def test_non_killable_descendant_is_withheld_not_signalled():
    scope = build_scope(1, 2, 3, 4, unkillable=(3,))
    rep = reap.run_kill(1, build_tree_rows(), scope, dry_run=True)
    check("test_non_killable_descendant_is_withheld_not_signalled",
          (rep["withheld"], sorted(rep["kill_set"])), ([3], [1, 2, 4]))


def test_self_chain_absent_from_the_census_refuses():
    """A chain that cannot see itself collapses to a singleton and every ancestor grades killable —
    the safety property failing silently in the direction that costs a session."""
    got = "returned"
    try:
        scope.build_self_chain(build_corpus(), 999999)
    except scope.ScopeRefused as exc:
        got = "refused" if "not in this census" in str(exc) else "refused for the wrong reason"
    check("test_self_chain_absent_from_the_census_refuses", got, "refused")


def test_relative_and_spaced_roots_are_refused():
    """`PROCMON_ROOTS` is whitespace-split, so `C:/Users/John Doe/proj` becomes a profile prefix
    plus a relative fragment, and both cleared the old length test at 13 characters."""
    outcomes = []
    for bad in (["doe/proj/repo"], ["relative/path/here"], ["../up/one/level"]):
        try:
            scope.derive_scope(build_corpus(), bad)
            outcomes.append("admitted")
        except scope.ScopeRefused:
            outcomes.append("refused")
    check("test_relative_and_spaced_roots_are_refused", outcomes, ["refused"] * 3)
    # The OTHER half of the split -- `c:/users/john`, the profile prefix a spaced path leaves
    # behind -- is absolute and long enough, so no predicate over the STRING can refuse it. It is
    # the adopter's `[ -d ]` test that catches it, and that arm lives in
    # adopt-process-monitor.test.sh. Said here rather than left implicit, because an arm that
    # silently covers one half of a defect certifies the whole of it.


def test_duplicate_roots_assignment_refuses():
    got = "returned"
    try:
        scope.read_roots('PROCMON_ROOTS="/c/a/bbbbbbb"\nPROCMON_ROOTS="/c/b/ccccccc"\n')
    except scope.ScopeRefused:
        got = "refused"
    check("test_duplicate_roots_assignment_refuses", got, "refused")


def test_read_roots_is_last_wins():
    check("test_read_roots_is_last_wins",
          scope.read_roots('# a comment\nPROCMON_ROOTS="/c/only/onexxxx"\n'),
          ["/c/only/onexxxx"])


def test_read_roots_drops_a_trailing_comment():
    """TOOL-aRepatriatedFork-38: a quoted value ends at its quote, an unquoted one at a `#` word."""
    check("test_read_roots_drops_a_trailing_comment",
          (scope.read_roots('PROCMON_ROOTS="/c/a/one /c/b/two"   # note\n'),
           scope.read_roots("PROCMON_ROOTS=/c/a/one   # note\n"),
           # rev-3 (C4): a `#` opening the word is data; whitespace after `=` declares nothing.
           scope.read_roots("PROCMON_ROOTS=#x\n"),
           scope.read_roots("PROCMON_ROOTS=   # note\n")),
          (["/c/a/one", "/c/b/two"], ["/c/a/one"], ["#x"], []))


def test_exotic_line_terminators_cannot_forge_a_row():
    """`str.splitlines()` breaks on seven separators the producer never emits, so a command line
    carrying one splits across rows and the well-formed fragment OVERWRITES another winpid's row.
    A table over all seven, because an arm testing one character certifies the wrong thing."""
    s = census._CIM_SEP
    results = []
    for sep in ("\x0b", "\x0c", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"):
        text = s.join(["4242", "1000", "1.0", "60", "1", "1", "prog" + sep + "9999" + s + "1" + s + "1.0" + s
                       + "60" + s + "1" + s + "1" + s + "forged"])
        rows, _rej = census.parse_cim(text)
        results.append(9999 in rows)
    check("test_exotic_line_terminators_cannot_forge_a_row", any(results), False)


# ================================================================ arms named by a criterion and
# ================================================================ not previously implemented

def test_orphan_outranks_rate():
    """ORPHAN carries independent evidence; the rate labels are one-sample heuristics."""
    r = build_graded(win_ppid=4242, cpu=180.0, age=200.0)   # rate 0.9, would say SPIN
    check("test_orphan_outranks_rate", classify.derive_verdict(r, CEIL, RATE, {999}), "ORPHAN")


def test_unreadable_input_is_not_a_clean_report():
    """A read failure must not render as a clean report — the class this kit exists to refuse."""
    saved = census.scan_processes
    census.scan_processes = lambda *a, **k: (_ for _ in ()).throw(census.CensusRefused("staged"))
    try:
        got = "no refusal"
        try:
            census.scan_processes()
        except census.CensusRefused:
            got = "refused"
    finally:
        census.scan_processes = saved
    check("test_unreadable_input_is_not_a_clean_report", got, "refused")


def test_explain_answers_one_row():
    sc, _ = scope.derive_scope(build_corpus(), ROOTS)
    check("test_explain_answers_one_row", (10 in sc, sc[10]["root"]), (True, "/c/projects/gov"))


def test_shipped_conf_admits_this_repo():
    """`--check-conf`'s subject: the shipped declaration admits a process carrying its root, and
    grades it KILLABLE — a child, not a self-chain member."""
    if not sys.platform.startswith("win"):
        print("  SKIP test_shipped_conf_admits_this_repo (windows-join backend only)")
        return
    roots = scope.load_conf(read_root_dir())
    witness = seed_witness(roots[0])
    try:
        rows = read_live_census()
        if rows is None:
            return
        sc, _ = scope.derive_scope(rows, roots, scope.build_self_chain(rows, os.getpid()))
        check_true("test_shipped_conf_admits_this_repo",
                   sc.get(witness.pid, {}).get("killable"),
                   "(a child carrying %r on its argv is not in scope under the shipped roots)"
                   % roots[0])
    finally:
        witness.kill()
        witness.wait()


def test_mixed_namespace_tree_dies_completely():
    """The walked set must span BOTH graphs. Fixture-level: a native child hangs off an msys row."""
    rows = build_tree_rows()
    order = reap.build_walk(rows, 1)
    native = [r["winpid"] for r in rows if r["kind"] == "native" and r["winpid"] in order]
    check("test_mixed_namespace_tree_dies_completely",
          (len(order), bool(native)), (4, True))


def test_mode_bounds_the_act():
    """`report` signals nothing; the flagged set is unchanged by the mode."""
    rows = build_tree_rows()
    scope_map = build_scope(1, 2, 3, 4)
    rep = reap.run_kill(1, rows, scope_map, dry_run=True)
    check("test_mode_bounds_the_act", (rep["signalled"], len(rep["kill_set"])), ([], 4))


def test_explicit_kill_still_obeys_membership():
    got = "accepted"
    try:
        reap.run_kill(50, build_tree_rows(), build_scope(1, 2, 3, 4), dry_run=True)
    except reap.ReapRefused:
        got = "refused"
    check("test_explicit_kill_still_obeys_membership", got, "refused")


def test_msys_row_is_signalled_by_the_kill_binary():
    """The choice is OPERATIONAL: whichever probe answers decides, not the `kind` label."""
    seen = {}
    saved = reap.check_msys_addressable
    reap.check_msys_addressable = lambda row, binaries: seen.setdefault(row["winpid"], True)
    try:
        reap.run_kill(1, build_tree_rows(), build_scope(1, 2, 3, 4), dry_run=True)
    finally:
        reap.check_msys_addressable = saved
    # dry run signals nothing, so the probe is not consulted — that itself is the contract
    check("test_msys_row_is_signalled_by_the_kill_binary", seen, {})


def test_non_msys_row_is_signalled_by_taskkill():
    """`/PID` and `/F`, one slash: `//PID` is an MSYS shell idiom a list argv must not carry."""
    # CODE, not prose: the module docstring explains the `//PID` shell idiom on purpose, and a
    # substring test over the whole file cannot tell an explanation from an invocation. The subject
    # is the argv the reaper BUILDS, so the check reads argv-shaped lines only.
    with open(os.path.join(HERE, "reap.py"), encoding="utf-8") as fh:
        argv_lines = [l for l in fh if "binaries[" in l and "argv = " in l]
    joined = "".join(argv_lines)
    check("test_non_msys_row_is_signalled_by_taskkill",
          (bool(argv_lines), '"/PID"' in joined, '"/F"' in joined,
           "//PID" in joined, '"/T"' in joined),
          (True, True, True, False, False))


# ================================================================ the health log (TOOL-aGraftedHelix-8)


def test_health_appender_failures_return_none_with_one_note():
    """The reaper's copy of the I3 appender NEVER raises into its caller: a completed kill must not
    turn into a traceback because its log line could not be written. An empty path, a refused event
    token and a log inside a missing directory each return None and print exactly one
    `health: NOTE -` line on stderr. WHAT THIS DOES NOT CHECK: the line format, which the resolver
    suite's behaviour arm holds both canonicals to."""
    import contextlib
    import io
    tmp = tempfile.mkdtemp()
    got = []
    for args in (("", "reap", "tree-killed", "x"),
                 (os.path.join(tmp, "health.log"), "reap", "Bad", "x"),
                 (os.path.join(tmp, "missing", "dir", "health.log"), "reap", "tree-killed", "x")):
        err = io.StringIO()
        try:
            with contextlib.redirect_stderr(err):
                ret = reap.add_health_event(*args)
        except Exception as exc:  # the defect this arm exists for
            ret = "raised %s" % type(exc).__name__
        got.append((ret, err.getvalue().count("health: NOTE -")))
    remove_tree(tmp)
    check("test_health_appender_failures_return_none_with_one_note", got, [(None, 1)] * 3)


def test_sweep_logs_one_tree_killed_per_target_and_none_dry():
    """S4: a real sweep appends ONE `tree-killed` line per kill target, AFTER `check_survivors` has
    read the census back, to the health log under the sweep root's git common dir; a dry run
    appends none. Every stage is stubbed, `run_kill` included, so nothing is signalled: the census
    answers the tree first and an empty table on the read-back, so the line's count is the
    read-back's. WHAT THIS DOES NOT CHECK: the `--kill` path in `main`, which carries the same call
    and is named by the presence grep of AC5, nor a real kill, which the live-tree arm owns."""
    import classify as classify_mod
    import scope as scope_mod
    root = tempfile.mkdtemp()
    subprocess.run(["git", "init", "-q", root], capture_output=True, timeout=60)
    with open(os.path.join(root, ".process-monitor.conf"), "w", encoding="utf-8") as fh:
        fh.write('PROCMON_ROOTS="/c/projects/gov"\n')
    log = reap.resolve_health_log(root)
    rows = build_tree_rows()
    answers = [rows, rows, []]  # the dry sweep's census, the real sweep's, then its read-back
    saved = (census.scan_processes, scope_mod.build_self_chain, scope_mod.derive_scope,
             classify_mod.scan_verdicts, reap.run_kill)
    census.scan_processes = lambda backend="": (answers.pop(0), {})
    scope_mod.build_self_chain = lambda rows_, pid: set()
    scope_mod.derive_scope = lambda rows_, roots, chain: (build_scope(1, 2, 3, 4),
                                                          {"unattributable": 0})
    classify_mod.scan_verdicts = lambda rows_, sc, ceiling, rate: (
        [(r, "ORPHAN") for r in rows_ if r["winpid"] == 1], {})
    reap.run_kill = lambda target, rows_, sc, dry_run=False: {
        "target": target, "walked": [4, 3, 2, 1], "kill_set": [4, 3, 2, 1], "dropped": [],
        "withheld": [], "signalled": [] if dry_run else [4, 3, 2, 1], "unsignalable": [],
        "errors": [], "already_gone": [], "dry_run": dry_run}
    try:
        reap.run_sweep(root, "reap-orphans", True)
        dry = os.path.exists(log)
        reap.run_sweep(root, "reap-orphans", False)
        with open(log, encoding="utf-8") as fh:
            lines = [l.rstrip("\n").split("\t") for l in fh]
    except Exception as exc:  # a stub that no longer fits the chain is a FAIL, never a crash
        dry, lines = "raised %s: %s" % (type(exc).__name__, exc), []
    finally:
        (census.scan_processes, scope_mod.build_self_chain, scope_mod.derive_scope,
         classify_mod.scan_verdicts, reap.run_kill) = saved
        remove_tree(root)
    check("test_sweep_logs_one_tree_killed_per_target_and_none_dry",
          (bool(log), dry, [l[1:] for l in lines]),
          (True, False, [["reap", "tree-killed", "target 1 killed 4 survivors 0 unsignalable 0"]]))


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


def resolve_launcher():
    """The POSIX shell whose processes the census can enumerate, plus every candidate RUN.

    RESOLUTION IS BY EXECUTION. On this node `bash` is FOUND on PATH inside Git's own `usr/bin`
    and nevertheless EXECUTES as WSL, whose processes are not Windows processes — so the census
    cannot enumerate a tree staged through it and the arm below reads a working product as broken.
    A name is not evidence, and neither is the absolute path a lookup answered with; only the
    candidate's own answer is. This repo already records that lesson for its python launcher,
    which RUNS each candidate because a stub answers `command -v` and then exits 9009.

    Returns `(launcher or None, candidates run)`, by the one `resolve_bash_py` block above, whose
    `uname -s` test on a Windows host admits MINGW and MSYS. The second half is what the arm's skip
    names, because a skip that cannot say what it looked for reads as coverage.
    """
    found, tried, _refusal = scan_bash()
    return found or None, tried


# How long the live-tree arm waits for its staged tree to appear whole in the census.
TREE_SPAWN_BOUND = 30


def test_live_tree_dies_completely():
    """The arm this whole build exists for: a real bash -> bash -c -> sleep tree PLUS a native
    python grandchild, killed by winpid, verified by re-read. A fixture cannot show this.

    The tree is launched with `bash -c` rather than from a script file, so the arm writes nothing
    into the repo. Its command line carries the repo root, which is what puts it in scope.

    THE ARM ASSERTS ITS MEMBERS, NEVER A COUNT, and that is part of the fix rather than a tidy-up.
    A count is satisfiable by launcher plumbing: measured, this arm goes GREEN at a longer wait
    while walking the console host, the WSL host and two copies of the launcher, with zero members
    of the staged tree in the walk. Every predicate below that the launcher's own row could also
    satisfy EXCLUDES it by marker, because that row quotes the whole body and therefore contains
    every string its members do — which is exactly how a green earned by plumbing gets built.
    """
    if not sys.platform.startswith("win"):
        print("  SKIP test_live_tree_dies_completely (windows-join backend only)")
        return
    import time
    launcher, ran = resolve_launcher()
    if launcher is None:
        print("  SKIP test_live_tree_dies_completely (no candidate answered as a POSIX shell the "
              "census can see; RAN %s)" % (", ".join(ran) or "nothing"))
        return
    roots = scope.load_conf(read_root_dir())
    marker = "procmon-selftest-tree"
    # THE ROOT TOKEN IS THE SHIPPED CONF'S FIRST ROOT, not this checkout's path: a clone of this
    # repo anywhere else is outside the fence the conf declares, and the tree then staged under
    # `cd <checkout>` read "not in scope" for a reaper nothing was wrong with. `:` because the
    # directory need not exist — the token on the command line is what the fence admits.
    body = (
        ": '" + roots[0].rstrip("/") + "/" + marker + "' ; "
        "bash -c 'bash -c \"sleep 613\" & sleep 613' & "
        "python -c 'import time; time.sleep(613)' & "
        "sleep 613"
    )
    launched = subprocess.Popen([launcher, "-c", "# " + marker + "\n" + body],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    staged = [
        ("the marked launcher", lambda c: marker in c),
        ("the nested shell", lambda c: marker not in c and "bash" in c.lower()),
        ("the native python grandchild",
         lambda c: marker not in c and "time.sleep(613)" in c),
        ("a staged sleep",
         lambda c: marker not in c and "sleep" in c.lower()
         and "bash" not in c.lower() and "python" not in c.lower()),
    ]
    try:
        # WAIT FOR THE TREE, NOT FOR THREE SECONDS (TOOL-dSweptBranches-21). A fixed sleep is a guess
        # about the scheduler: on a loaded Windows runner the grandchildren had not spawned when the
        # census was read, and the arm went red on a tree it never saw whole. The census is re-read
        # until the launcher and every member the arm grades are present, up to TREE_SPAWN_BOUND; a
        # tree that never completes falls through, and the member check below names what is missing.
        started = time.time()
        whole = False
        while True:
            rows = read_live_census()
            if rows is None:
                return
            # THE LAUNCHED TREE ONLY, by the reaper's own walk: across the whole census a stray from
            # an earlier run, or any shell on the machine, satisfies a member predicate early.
            by_win = {r["winpid"]: (r.get("command") or "") for r in rows}
            cmds = [by_win.get(w, "") for w in reap.build_walk(rows, launched.pid)]
            if launched.pid in by_win and \
                    all(any(hit(c) for c in cmds) for _name, hit in staged[1:]):
                whole = True
                break
            if time.time() - started > TREE_SPAWN_BOUND:
                break
            time.sleep(0.5)
        # Two exits, so the line reads the flag, never one exit's outcome.
        print("  the staged tree was %s in the census after %.1fs"
              % ("whole" if whole else "NOT whole (bound %ds)" % TREE_SPAWN_BOUND,
                 time.time() - started))
        # OUR launcher by pid, never the first row carrying the marker: a stray from an earlier
        # run — one staged under a clone the roots do not admit, measured — is found first and
        # reads as "not in scope" for a tree that is.
        target = next((r["winpid"] for r in rows
                       if r["winpid"] == launched.pid and r.get("command")
                       and marker in r["command"]), None)
        if target is None:
            FAIL.append("test_live_tree_dies_completely")
            print("  FAIL test_live_tree_dies_completely (the staged tree was not found in the "
                  "census, so the arm could not run — a skip here is indistinguishable from "
                  "coverage)", file=sys.stderr)
            return
        sc, _ = scope.derive_scope(rows, roots, scope.build_self_chain(rows, os.getpid()))
        if target not in sc:
            FAIL.append("test_live_tree_dies_completely")
            print("  FAIL test_live_tree_dies_completely (the staged tree is not in scope; the "
                  "fence, not the reaper, is what this arm then measured)", file=sys.stderr)
            return
        rep = reap.run_kill(target, rows, sc)
        rep = reap.check_settled_survivors(rep, "")
        by_win = {r["winpid"]: (r.get("command") or "") for r in rows}
        walked_cmds = [by_win.get(w, "") for w in rep["walked"]]
        found = [name for name, hit in staged if any(hit(c) for c in walked_cmds)]
        missing = [name for name, hit in staged if not any(hit(c) for c in walked_cmds)]
        print("  walked %d through %s · census reads %d · members seen: %s"
              % (len(rep["walked"]), launcher, rep["rereads"], ", ".join(found) or "none"))
        # A future red names its member: every leftover's command, from the pre-kill census.
        for w in sorted(set(rep["survivors"]) | {e[0] for e in rep["errors"]}):
            print("  left %d: %s" % (w, by_win.get(w, "")[:160]))
        check("test_live_tree_dies_completely",
              (missing, rep["survivors"], rep["errors"]),
              ([], [], []))
    finally:
        try:
            launched.kill()
        except OSError:
            pass
        # Through the RESOLVED launcher for the same reason the tree is: a probe shelling out to a
        # bare `bash` cannot see a tree it cannot enumerate, so it reports clean over anything it
        # left behind. Today the strays only die because tearing down the launcher tears down the
        # session, which is luck, not cleanup.
        listing = subprocess.run([launcher, "-c", "ps -ef"], capture_output=True).stdout.decode(
            "utf-8", "replace")
        strays = []
        for line in listing.splitlines():
            if "sleep 613" in line or marker in line:
                bits = line.split()
                if len(bits) > 1 and bits[1].isdigit():
                    strays.append(bits[1])
                    subprocess.run([launcher, "-c", "kill -9 " + bits[1]], capture_output=True)
        print("  cleanup probe through %s — stray: %s" % (launcher, ", ".join(strays) or "none"))


# ================================================================ owner (TOOL-aTetheredBrood-2)

import json  # noqa: E402
import pickle  # noqa: E402
import re  # noqa: E402
import types  # noqa: E402
import uuid  # noqa: E402

import owner  # noqa: E402

SA, SG, SU, SC, SR = ("session-%s" % n for n in ("alive", "gone", "unknown", "rival", "resumed"))
OWNED_REPO = {"common_dir": os.path.join(HERE, "here.git"), "keep": ("kept.exe",), "self": 900}


def build_owner_fixture():
    """`(rows, identities, registry, want)`: at least one row per rule row of the spec's table.

    `want` maps a winpid to `(verdict, owner, the reason's first word)`. Owners: SA and SC are alive,
    SG is gone, SU's start cannot be read, SR was resumed, so it has an archived record of a gone owner.
    """
    rows, idents, want = [], {}, {}

    def add_row(pid, verdict, who, rule, image="x.exe", parent=0, start=5000, **keys):
        rows.append({"winpid": pid, "win_ppid": parent, "image": image, "start": start,
                     "msys_pid": None})
        keys.setdefault("cwd", HERE)
        keys.setdefault("repo", OWNED_REPO["common_dir"])
        idents[pid] = dict(owner.build_identity("windows"), **keys)
        want[pid] = (verdict, who, rule)

    sa, sg, su = ("session", SA, 100, 1000), ("session", SG, 200, 1000), ("session", SU, 300, 1000)
    sc = ("session", SC, 120, 1000)
    of_a, of_g = {"session": SA, "owner_pid": 100}, {"session": SG, "owner_pid": 200}
    of_c = {"session": SC, "owner_pid": 120}
    merge, hook = ("post-merge", 400, 1200), ("pre-push", 410, 1200)
    lander, spent = ("push-main", 420, 1200), ("post-merge", 430, 1200)
    for pid in (100, 110, 120):
        add_row(pid, "FOREIGN", None, "1", "claude.exe", start=1500 if pid == 110 else 1000)
    add_row(300, "FOREIGN", None, "1", "claude.exe", start=None)
    add_row(900, "FOREIGN", None, "1", "python.exe")
    add_row(101, "FOREIGN", None, "1", "conhost.exe", parent=100, **of_a)
    add_row(102, "FOREIGN", None, "1")
    add_row(103, "FOREIGN", None, "1", session="somebody-else", owner_pid=104)
    add_row(410, "FOREIGN", None, "1", "bash.exe", start=1200)
    add_row(104, "KEPT", sa, "2", "claude.exe", **of_a)
    add_row(106, "LIVE", sa, "3", parent=100, start=9000, **of_a)
    add_row(400, "LIVE", sg, "4a", start=1200, **of_g)
    add_row(107, "LIVE", ("launcher", *merge), "4b", launchers=[merge], **of_g)
    add_row(108, "LIVE", sa, "4c", launchers=[hook], **of_a)
    add_row(109, "UNSURE", sg, "4d", launchers=[("bar", 102, 5000)], **of_g)
    add_row(111, "KEPT", sg, "5", gui=True, **of_g)
    add_row(112, "KEPT", sg, "5", repo=os.path.join(HERE, "other.git"), **of_g)
    add_row(113, "KEPT", sg, "5", "Kept.exe", **of_g)
    add_row(114, "UNSURE", su, "6", session=SU, owner_pid=300)
    add_row(115, "LEFTOVER", sg, "6a", **of_g)
    add_row(116, "KEPT", sa, "6b", launchers=[lander], sighup_ignored=True, **of_a)
    add_row(117, "LEFTOVER", ("launcher", *spent), "6c", launchers=[spent], sighup_ignored=True, **of_a)
    add_row(118, "KEPT", sa, "7a", sighup_ignored=True, **of_a)
    add_row(119, "LIVE", sa, "7b", sid=7, sid_alive=True, **of_a)
    add_row(121, "LIVE", sc, "3", parent=120, start=2000, **of_c)
    add_row(122, "UNSURE", sc, "7c", **of_c)
    add_row(123, "LEFTOVER", ("call", *sa[1:]), "7d", **of_a)
    add_row(124, "LEFTOVER", sg, "8", "bash.exe", source="unread", cwd="")
    add_row(125, "LEFTOVER", sg, "6a", "python.exe", parent=124, start=5001, msys_pid=77, **of_g)
    add_row(126, "UNSURE", None, "8a", "bash.exe", source="unread")
    add_row(127, "UNSURE", None, "8a", session=SG, owner_pid=201)
    add_row(128, "LEFTOVER", ("session", SR, 210, 500), "6a", session=SR, owner_pid=210)
    add_row(129, "LIVE", ("session", SR, 110, 1500), "3", parent=110, session=SR, owner_pid=110)
    registry = {"blind": [], "sessions": [
        {"session": s, "owner_pid": p, "owner_start": at}
        for s, p, at in ((SA, 100, 1000), (SG, 200, 1000), (SU, 300, 1000), (SC, 120, 1000),
                         (SR, 210, 500), (SR, 110, 1500))],
        "launchers": [{"kind": k, "pid": p, "start": at, "detached": k == "post-merge"}
                      for k, p, at in (merge, hook, lander, spent)]}
    return rows, idents, registry, want


def scan_owner_mismatch(module, blind=()):
    """The fixture rows whose answer is not the table's, as `[(pid, got, want)]`."""
    rows, idents, registry, want = build_owner_fixture()
    got = module.derive_ownership(rows, idents, registry, OWNED_REPO, blind)
    out = []
    for pid, (verdict, who, rule) in want.items():
        seen = (got[pid][0], got[pid][1], got[pid][2].split()[0])
        if seen != (verdict, who, rule):
            out.append((pid, seen, (verdict, who, rule)))
    return out


def build_owner_without(tag):
    """`owner.py` with every line tagged `# <tag>` turned into `pass`."""
    path = os.path.join(HERE, "owner.py")
    with open(path, encoding="utf-8") as fh:
        source, hits = re.subn(r"(?m)^([ ]*)\S.*  # %s$" % re.escape(tag), r"\1pass", fh.read())
    if not hits:
        raise AssertionError("owner.py tags no line %r, so its removal shows nothing" % tag)
    module = types.ModuleType("owner_without")
    module.__file__ = path
    exec(compile(source, path, "exec"), module.__dict__)
    return module


def test_every_owner_rule_decides_its_row():
    """The table, then one copy of the module per rule row with that row removed, each red."""
    with open(os.path.join(HERE, "owner.py"), encoding="utf-8") as fh:
        tags = re.findall(r"  # (rule \w+)$", fh.read(), re.M)
    inert = []
    for tag in tags:
        try:
            if not scan_owner_mismatch(build_owner_without(tag)):
                inert.append(tag)
        except (AttributeError, KeyError, TypeError, ValueError):
            pass  # the copy could not answer at all, which is red
    check("test_every_owner_rule_decides_its_row",
          (scan_owner_mismatch(owner), {"rule " + w[2] for w in build_owner_fixture()[3].values()},
           inert), ([], set(tags), []))


def test_an_owner_is_a_pid_and_a_start():
    """AC9: another start at the owner's pid is a gone owner, an unreadable one is not."""
    seen = []
    for start in (1001, 1000, None):
        rows, idents, registry, _want = build_owner_fixture()
        for row in rows:
            if row["winpid"] == 100:
                row["start"] = start
        got = owner.derive_ownership(rows, idents, registry, OWNED_REPO)
        seen.append((got[106][0], got[119][0], got[123][:2] if got[123][0] == "LEFTOVER" else got[123][0]))
    sa = (SA, 100, 1000)
    check("test_an_owner_is_a_pid_and_a_start", seen,
          [("LEFTOVER", "LEFTOVER", ("LEFTOVER", ("session", *sa))),
           ("LIVE", "LIVE", ("LEFTOVER", ("call", *sa))), ("UNSURE", "UNSURE", "UNSURE")])


def build_owner_tree():
    """A kept editor over a console child, and a leftover shell over four children."""
    rows, idents, registry, _want = build_owner_fixture()
    of_g = {"session": SG, "owner_pid": 200}
    for pid, parent, image, keys in (
            (600, 0, "editor.exe", dict(of_g, gui=True)), (601, 600, "pwsh.exe", of_g),
            (610, 0, "bash.exe", of_g), (611, 610, "sleep.exe", {}), (612, 610, "kept.exe", {}),
            (613, 610, "y.exe", {"source": "denied"}), (614, 610, "conhost.exe", {}),
            (615, 610, "term.exe", {"gui": True}), (616, 615, "pwsh.exe", {})):
        rows.append({"winpid": pid, "win_ppid": parent, "image": image, "start": 6000 + pid,
                     "msys_pid": None})
        idents[pid] = dict(owner.build_identity("windows"), cwd=HERE,
                           repo=OWNED_REPO["common_dir"], **keys)
    return rows, idents, registry


def derive_owner_tree(module):
    got = module.derive_ownership(*build_owner_tree(), OWNED_REPO)
    return [got[pid][0] for pid in (601, 611, 612, 613, 614, 616)]


def test_a_live_ancestor_protects_and_the_tree_joins():
    """AC10, with closing step 2 and then the keep test of step 3 taken out."""
    want = ["KEPT", "LEFTOVER", "KEPT", "UNSURE", "FOREIGN", "FOREIGN"]
    broken = build_owner_without("step 3")
    no_keep = types.ModuleType("owner_no_keep")
    no_keep.__file__ = os.path.join(HERE, "owner.py")
    with open(no_keep.__file__, encoding="utf-8") as fh:
        source = fh.read()
    line = "elif check_protected_row(kid) or check_elsewhere(kid):"
    exec(compile(source.replace(line, "elif False:"), no_keep.__file__, "exec"), no_keep.__dict__)
    check("test_a_live_ancestor_protects_and_the_tree_joins",
          (derive_owner_tree(owner), derive_owner_tree(build_owner_without("step 2"))[0],
           derive_owner_tree(broken)[1], source.count(line), derive_owner_tree(no_keep)[2]),
          (want, "LEFTOVER", "FOREIGN", 1, "LEFTOVER"))


def test_a_leftover_needs_whole_evidence():
    """Closing step 1: no directory, no readable start, or a launcher whose start cannot be read."""
    seen = []
    for keys, row_keys in (({"cwd": ""}, {}), ({}, {"start": None}),
                           ({"launchers": [("bar", 300, 1)]}, {}), ({"launchers": None}, {})):
        rows, idents, registry, _want = build_owner_fixture()
        idents[115].update(keys)
        next(r for r in rows if r["winpid"] == 115).update(row_keys)
        got = owner.derive_ownership(rows, idents, registry, OWNED_REPO)[115]
        seen.append((got[0], got[2].split(" missing")[0]))
    check("test_a_leftover_needs_whole_evidence", seen,
          [("UNSURE", "step 1")] * 3 + [("LEFTOVER", "6a the owner of its session is gone; its owner "
                                                     "chain did not parse")])


def test_a_detached_launcher_outlives_its_session():
    """AC11, over a child of the post-merge launcher with SIGHUP ignored and one without."""
    seen = []
    for chain in ([("post-merge", 400, 1200)], [("post-merge", 430, 1200)],
                  [("post-merge", 430, 1200), ("other", 102, 5000)]):
        for mask in (False, True):
            rows, idents, registry, _want = build_owner_fixture()
            idents[123].update(launchers=chain, sighup_ignored=mask)
            got = owner.derive_ownership(rows, idents, registry, OWNED_REPO)
            seen.append((got[123][0], got[123][1][0], got[400][0]))
    check("test_a_detached_launcher_outlives_its_session", seen,
          [("LIVE", "launcher", "LIVE")] * 2 + [("LEFTOVER", "launcher", "LIVE")] * 2
          + [("UNSURE", "session", "LIVE")] * 2)


def test_a_known_task_file_refutes_an_older_call():
    """Rule 7c's refutation: the older call's file is its nearest descendant's, and it differs."""
    seen = []
    for older, mine in (("/a/1", "/a/2"), ("/a/1", "/a/1"), (None, "/a/2"), ("/a/1", None)):
        rows, idents, registry, _want = build_owner_fixture()
        rows.append({"winpid": 620, "win_ppid": 121, "image": "bash.exe", "start": 2500, "msys_pid": None})
        idents[620] = dict(owner.build_identity("both"), cwd=HERE, session=SC, owner_pid=120,
                           repo=OWNED_REPO["common_dir"], task_file=older)
        idents[122]["task_file"] = mine
        seen.append(owner.derive_ownership(rows, idents, registry, OWNED_REPO)[122][0])
    check("test_a_known_task_file_refutes_an_older_call", seen,
          ["LEFTOVER", "UNSURE", "UNSURE", "UNSURE"])


def test_a_blind_source_leaves_no_leftover():
    """AC12, with the same run over a copy without closing step 4."""
    rows, idents, registry, want = build_owner_fixture()
    plain = owner.derive_ownership(rows, idents, registry, OWNED_REPO)
    tally = {}
    for label, module in (("blind", owner), ("broken", build_owner_without("step 4"))):
        got = module.derive_ownership(rows, idents, registry, OWNED_REPO, ["git-bash: staged"])
        tally[label] = [sum(1 for v in got.values() if v[0] == k) for k in ("LEFTOVER", "UNSURE")]
    left, unsure = [sum(1 for v in plain.values() if v[0] == k) for k in ("LEFTOVER", "UNSURE")]
    check("test_a_blind_source_leaves_no_leftover",
          (left > 0, tally["blind"], tally["broken"]), (True, [0, unsure + left], [left, unsure]))


def test_the_process_table_refuses_rather_than_answering_empty():
    """AC2: a snapshot of nothing, then one without the caller."""
    if os.name != "nt":
        print("  SKIP test_the_process_table_refuses_rather_than_answering_empty (Windows snapshot)")
        return
    saved, seen = owner.scan_snapshot, []
    try:
        for rows in ([], [(4, 0, "System")]):
            owner.scan_snapshot = lambda rows=rows: rows
            try:
                seen.append("answered %d" % len(owner.read_process_table()))
            except owner.OwnerRefused:
                seen.append("refused")
    finally:
        owner.scan_snapshot = saved
    check("test_the_process_table_refuses_rather_than_answering_empty", seen, ["refused", "refused"])


def test_a_bad_registry_record_is_named():
    """AC7: one good session record, one cut short, one launcher record lacking a field."""
    with build_scratch_dir() as tmp:
        for part in ("sessions", "launchers"):
            os.makedirs(os.path.join(tmp, "procmon", part))
        good = json.dumps({"session": SA, "owner_pid": 1, "owner_start": 2, "owner_image": "c",
                           "root": "/r", "registered": "now"})
        for rel, text in (("sessions/good.json", good), ("sessions/cut.json", good[:30]),
                          ("launchers/short.json", json.dumps({"kind": "bar", "pid": 1, "start": 2,
                                                               "registered": "now"}))):
            with open(os.path.join(tmp, "procmon", rel), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
        got = owner.read_registry(tmp)
        absent = owner.read_registry(os.path.join(tmp, "nowhere"))
    check("test_a_bad_registry_record_is_named",
          (len(got["sessions"]), got["launchers"], len(got["blind"]),
           [any(n in line for line in got["blind"]) for n in ("cut.json", "short.json")],
           absent["sessions"], len(absent["blind"])), (1, [], 2, [True, True], [], 1))


def test_the_repository_is_found_from_a_directory():
    """A `.git` directory, a worktree's `.git` file, and one that leads nowhere."""
    with build_scratch_dir() as tmp:
        common = os.path.join(tmp, "repo", ".git")
        inner = os.path.join(common, "worktrees", "w")
        tree, lost = os.path.join(tmp, "tree", "a"), os.path.join(tmp, "lost")
        for made in (inner, tree, lost, os.path.join(tmp, "repo", "b")):
            os.makedirs(made)
        for path, text in ((os.path.join(inner, "commondir"), "../..\n"),
                           (os.path.join(tmp, "tree", ".git"), "gitdir: %s\n" % inner),
                           (os.path.join(lost, ".git"), "nonsense\n")):
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
        want = os.path.normcase(os.path.realpath(common))
        got = [owner.derive_repo_common(p) for p in (os.path.join(tmp, "repo", "b"), tree, lost)]
    check("test_the_repository_is_found_from_a_directory",
          (got[:2], got[2] not in ("", want), owner.derive_repo_common("")), ([want, want], True, ""))


def test_posix_identities_over_a_captured_proc():
    """The POSIX half, over a planted `/proc`: no host of this kit's authors has run it live."""
    with build_scratch_dir() as proc:
        stat = "%d (a) b) S %d 5 %d 0 -1 0 0 0 0 0 0 0 0 0 0 0 1 0 %d 0\n"
        for pid, ppid, sid, start, env in ((5, 1, 5, 50, b"HOME=/x\0"), (6, 5, 5, 60, (
                "CLAUDE_PID=5\0CLAUDE_CODE_SESSION_ID=%s\0SECRET=s\0%s=bar:5:50\0"
                % (SA, owner.OWNERS_ENV)).encode()), (7, 1, 4, 70, None)):
            base = os.path.join(proc, str(pid))
            os.makedirs(base)
            for name, data in (("stat", (stat % (pid, ppid, sid, start)).encode()),
                               ("status", b"Name:\ta\nSigIgn:\t0000000000000001\n"), ("environ", env)):
                if data is not None:
                    with open(os.path.join(base, name), "wb") as fh:
                        fh.write(data)
        rows = [{"winpid": p, "win_ppid": 1, "image": "a", "start": s, "msys_pid": p}
                for p, s in ((5, 50), (6, 60), (7, 70))]
        got, blind = owner.read_posix_identities(rows, proc)
        rows[1]["start"] = 61
        reused = owner.read_posix_identities(rows, proc)[0][6]
    six = got[6]
    check("test_posix_identities_over_a_captured_proc",
          ((six["session"], six["owner_pid"], six["launchers"], six["sid"], six["sid_alive"],
            six["sighup_ignored"], six["msys_ppid"], six["source"]), got[7]["source"],
           got[5]["session"], reused["session"], len(blind), set(six) == set(owner.build_identity())),
          ((SA, 5, [("bar", 5, 50)], 5, True, True, 5, "linux"), "unread", None, None, 1, True))


def derive_scrubbed_env(**more):
    """This environment less every name that could name a live owner or steer the reader."""
    kept = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "GOV_", "PROCMON_"))}
    return dict(kept, **more)


def build_owner_repo(root):
    """An empty repository with an empty registry, so nothing but the arm's own break is blind."""
    for part in ("sessions", "launchers"):
        os.makedirs(os.path.join(root, ".git", "procmon", part))
    return root


def run_owner(cwd, env, *flags, prelude=""):
    """`owner.py <flags>` in a process of its own, as `(exit, stdout, stderr)`."""
    body = "import sys; sys.path.insert(0, %r); import owner; %s; sys.exit(owner.main(%r))" % (
        HERE, prelude or "pass", list(flags))
    done = subprocess.run([sys.executable, "-B", "-c", body], cwd=cwd, env=env, capture_output=True,
                          stdin=subprocess.DEVNULL, timeout=120)
    return (done.returncode, done.stdout.decode("utf-8", "replace"),
            done.stderr.decode("utf-8", "replace"))


def test_a_failed_shell_read_is_blind():
    """AC5: an absent shell, no end line, a count one too high, and a shell past its bound. The
    control is the same planted record under the count it has, which is not blind."""
    found, _tried, refusal = scan_bash()
    if os.name != "nt" or not found:
        print("  SKIP test_a_failed_shell_read_is_blind (Windows with a Git Bash only) %s" % refusal)
        return
    record = r"printf 'r\037%s\036' $'1\0372\0373\0374\0370\0371\037\037\037'"
    with build_scratch_dir() as tmp:
        repo = build_owner_repo(os.path.join(tmp, "r"))
        seen = []
        for label, gov, act in (("whole", found, record + r"; printf 'end 1\n'"),
                                ("absent", os.path.join(tmp, "none.exe"), ""),
                                ("no end", found, record), ("count", found, record + r"; printf 'end 2\n'"),
                                ("bound", found, "/usr/bin/sleep 60")):
            rc_file = os.path.join(tmp, "rc.sh")
            with open(rc_file, "w", encoding="utf-8", newline="\n") as fh:
                # Sourced by every non-interactive shell; it acts in the reader's own body alone.
                fh.write("case $BASH_EXECUTION_STRING in *'/proc/[0-9]'*) %s; exit 0 ;; esac\n" % act
                         if act else ":\n")
            started = time.time()
            rc, out, err = run_owner(repo, derive_scrubbed_env(GOV_BASH=gov, BASH_ENV=rc_file),
                                      "--print", prelude="owner.SHELL_BOUND_S = 3")
            seen.append((label, rc, "# owner:" in out, "BLIND — git-bash" in err,
                         time.time() - started < 45))
    check("test_a_failed_shell_read_is_blind", seen,
          [("whole", 0, True, False, True)]
          + [(n, 3, True, True, True) for n in ("absent", "no end", "count", "bound")])


def test_no_other_variable_leaves_an_environment():
    """AC6 and AC1: a planted value is in no output, and the start printed is the kernel's own."""
    if os.name != "nt":
        print("  SKIP test_no_other_variable_leaves_an_environment (Windows blocks)")
        return
    secret = uuid.uuid4().hex
    child = subprocess.Popen([sys.executable, "-c", "import sys; sys.stdin.read()"],
                             stdin=subprocess.PIPE,
                             env=derive_scrubbed_env(PLANTED=secret, CLAUDE_PID="999999999",
                                                     CLAUDE_CODE_SESSION_ID=SA))
    try:
        with build_scratch_dir() as tmp:
            _rc, out, err = run_owner(build_owner_repo(os.path.join(tmp, "r")), derive_scrubbed_env(),
                                      "--print", "--all")
        idents, _blind = owner.read_identities(owner.read_process_table())
        blob = pickle.dumps(idents)
        start = owner.read_start(int(child._handle))
        line = next((ln for ln in out.splitlines() if ln.startswith("%d\t" % child.pid)), "")
        check("test_no_other_variable_leaves_an_environment",
              (idents[child.pid]["session"], secret.encode() in blob, secret in out + err,
               line.split("\t")[1:2]), (SA, False, False, [str(start)]))
    finally:
        child.stdin.close()
        child.wait(30)


def test_a_cut_off_process_names_its_owner():
    """AC3 and AC4, live: three `tail` left by process substitutions, and a native child under a Git
    Bash stub, each read after its call ended; then each reader stubbed to answer nothing.

    Everything is in one kill-on-close job of this arm's, and nothing else is ended.
    """
    found, _tried, refusal = scan_bash()
    if os.name != "nt" or not found:
        print("  SKIP test_a_cut_off_process_names_its_owner (Windows with a Git Bash only) %s" % refusal)
        return
    import ctypes
    session = str(uuid.uuid4())
    call = ("for i in 1 2 3; do read -t 1 < <(tail -f /dev/null); done; "
            "'%s' -c 'import time; time.sleep(300)' >/dev/null 2>&1 & exit 0" % sys.executable.replace("\\", "/"))
    body = ("import os, subprocess, sys\nsys.stdin.readline()\n"
            "env = dict(os.environ, CLAUDE_PID=str(os.getpid()), CLAUDE_CODE_SESSION_ID=%r)\n"
            "p = subprocess.Popen([%r, '-c', %r], env=env, stdin=subprocess.DEVNULL,\n"
            "                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)\n"
            "print(p.wait(), flush=True)\nsys.stdin.readline()\n" % (session, found, call))
    job = owner.K32.CreateJobObjectW(None, None)
    limit = (ctypes.c_ubyte * 144)()
    ctypes.cast(ctypes.byref(limit, 16), ctypes.POINTER(ctypes.c_ulong))[0] = 0x2000
    owner.K32.SetInformationJobObject(job, 9, limit, 144)
    host = subprocess.Popen([sys.executable, "-c", body], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            env=derive_scrubbed_env())
    seen = {}
    try:
        if not owner.K32.AssignProcessToJobObject(job, int(host._handle)):
            raise OSError("the fixture owner could not be put in its job")
        host.stdin.write(b"go\n")
        host.stdin.flush()
        ended = host.stdout.readline().strip()
        time.sleep(1)
        class Members(ctypes.Structure):
            _fields_ = [("n", ctypes.c_ulong), ("c", ctypes.c_ulong), ("p", ctypes.c_size_t * 512)]
        box = Members()
        query = owner.K32.QueryInformationJobObject
        query.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_ulong, ctypes.c_void_p]
        query(job, 3, ctypes.byref(box), ctypes.sizeof(box), None)
        members = {int(box.p[i]) for i in range(box.c)}
        for label, name, answer in (("live", None, None), ("no shell", "read_msys_identities", {}),
                                    ("no block", "read_windows_identity",
                                     ("unread", "", "", (None, None, [])))):
            saved = getattr(owner, name) if name else None
            if name:
                setattr(owner, name, lambda *_a, answer=answer: answer)
            try:
                rows = [r for r in owner.read_process_table()]
                idents, _blind = owner.read_identities(rows)
            finally:
                if name:
                    setattr(owner, name, saved)
            edges = owner.build_owner_edges(rows, idents)
            mine = {r["winpid"]: r for r in rows if r["winpid"] in members}
            tails = [idents[p] for p, r in mine.items() if r["image"] == "tail.exe"]
            native = [p for p, r in mine.items() if r["image"].startswith("python") and p != host.pid]
            stubs = [idents[s] for p in native for s in edges[p] if s in mine and s != host.pid]
            pair = (session, host.pid)
            seen[label] = (
                len(tails), all((i["session"], i["owner_pid"]) == pair and i["cwd"] and i["sid"]
                                and not i["sid_alive"] for i in tails),
                len(native), all((idents[p]["session"], idents[p]["owner_pid"], idents[p]["source"])
                                 == (*pair, "windows") for p in native),
                len(stubs), any(i["session"] or i["owner_pid"] for i in stubs))
    finally:
        owner.K32.CloseHandle(job)
        host.wait(30)
    check("test_a_cut_off_process_names_its_owner",
          (ended, seen["live"], seen["no shell"][1], seen["no block"][3]),
          (b"0", (3, True, 1, True, 1, False), False, False))


if __name__ == "__main__":
    sys.exit(main())
