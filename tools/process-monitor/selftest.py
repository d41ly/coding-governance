#!/usr/bin/env python3
"""selftest.py — the process-monitor engine's arms.

gov:kit process-monitor@0.34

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
    saved = census.run_backend
    census.run_backend = lambda argv, timeout=0: ""
    try:
        census.scan_processes("windows-join")
        got = "returned an empty table"
    except census.CensusRefused:
        got = "refused"
    finally:
        census.run_backend = saved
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
        census.run_backend([sys.executable, "-c", "import time; time.sleep(30)"], timeout=2)
    except census.CensusRefused as exc:
        got = "refused" if "did not answer" in str(exc) else "refused for the wrong reason"
    elapsed = time.time() - started
    check("test_hung_backend_is_bounded", (got, elapsed < 20), ("refused", True))


def test_backend_answers_bytes_or_names_why_not():
    """`run_backend` off its pipe (TOOL-dFurnishedOrders-46): a descendant that inherits the output and
    outlives the bound holds nothing, a lone carriage return comes back as written, and a program that is
    not there refuses saying so. This does not check that the descendant ends: it exits by itself.
    """
    held = ("import subprocess, sys; subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)']); "
            "sys.stdout.buffer.write(b'a' + bytes([13]) + b'b')")
    got = []
    for argv in ([sys.executable, "-c", held], ["no-such-census-backend"]):
        try:
            got.append(census.run_backend(argv, timeout=45))
        except census.CensusRefused as exc:
            got.append("not runnable" if "not runnable" in str(exc) else str(exc))
    check("test_backend_answers_bytes_or_names_why_not", got, ["a\rb", "not runnable"])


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


def read_health_fields(repo):
    """The health lines of `repo`'s journal, each a `[source, event, detail]` list, read through the runtime
    kit's `journal.py read --producer health`, never by TAB position (TOOL-dWellOiledMachine-34 §8 F6); []
    where no runtime kit resolves beside this one or the read prints nothing."""
    from leak_shapes import resolve_kit_dir
    try:
        kit = resolve_kit_dir("runtime", "journal.py", HERE)
    except LookupError:
        return []
    p = subprocess.run([sys.executable, os.path.join(str(kit), "journal.py"), "read", "--producer", "health"],
                       cwd=repo, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    rows = [dict(f.split("=", 1) for f in line.split("\t") if "=" in f) for line in p.stdout.splitlines() if line]
    return [[r.get("source"), r.get("class"), r.get("detail")] for r in rows]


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
        lines = read_health_fields(root)
    except Exception as exc:  # a stub that no longer fits the chain is a FAIL, never a crash
        dry, lines = "raised %s: %s" % (type(exc).__name__, exc), []
    finally:
        (census.scan_processes, scope_mod.build_self_chain, scope_mod.derive_scope,
         classify_mod.scan_verdicts, reap.run_kill) = saved
        remove_tree(root)
    check("test_sweep_logs_one_tree_killed_per_target_and_none_dry",
          (bool(log), dry, lines),
          (True, False, [["reap", "tree-killed", "target 1 killed 4 survivors 0 unsignalable 0"]]))


from owner import scan_bash  # noqa: E402


def resolve_launcher():
    """The POSIX shell whose processes the census can enumerate, plus every candidate RUN.

    RESOLUTION IS BY EXECUTION. On this node `bash` is FOUND on PATH inside Git's own `usr/bin`
    and nevertheless EXECUTES as WSL, whose processes are not Windows processes — so the census
    cannot enumerate a tree staged through it and the arm below reads a working product as broken.
    A name is not evidence, and neither is the absolute path a lookup answered with; only the
    candidate's own answer is. This repo already records that lesson for its python launcher,
    which RUNS each candidate because a stub answers `command -v` and then exits 9009.

    Returns `(launcher or None, candidates run)`, by the one `resolve_bash_py` block of `owner.py`, whose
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

import ast  # noqa: E402
import io  # noqa: E402
import json  # noqa: E402
import pickle  # noqa: E402
import re  # noqa: E402
import types  # noqa: E402
import uuid  # noqa: E402
from unittest import mock  # noqa: E402

import owner # noqa: E402

SA, SG, SU, SC, SR, SO = ("session-%s" % n
                           for n in ("alive", "gone", "unknown", "rival", "resumed", "owner"))
OWNED_REPO = {"common_dir": os.path.join(HERE, "here.git"), "keep": ("kept.exe",), "self": 900}


def build_owner_fixture():
    """`(rows, identities, registry, want)`: at least one row per rule row of the spec's table.

    `want` maps a winpid to `(verdict, owner, the reason's first word)`. Owners: SA and SC are alive,
    SG is gone, SU's start cannot be read, SR was resumed, so it has an archived record of a gone owner.
    SO's owner, 132, is alive and registered and no identity names it. Rows 131 to 135 each decide
    one part of a keeping predicate that no other row reaches.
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
    add_row(900, "FOREIGN", None, "1", "python.exe", parent=131)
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
    add_row(131, "KEPT", sg, "2", **of_g)
    add_row(132, "KEPT", sg, "2", start=1000, **of_g)
    add_row(133, "FOREIGN", None, "1", "nohup.exe", start=4000)
    add_row(134, "KEPT", sa, "7a", parent=133, **of_a)
    add_row(135, "KEPT", sa, "7a", listens=True, **of_a)
    registry = {"blind": [], "sessions": [
        {"session": s, "owner_pid": p, "owner_start": at}
        for s, p, at in ((SA, 100, 1000), (SG, 200, 1000), (SU, 300, 1000), (SC, 120, 1000),
                         (SR, 210, 500), (SR, 110, 1500), (SO, 132, 1000))],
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


def build_kit_copy(name, source):
    """`source` run as a module whose `__file__` is `name` in this kit, so that its imports resolve
    as the landed file's do."""
    module = types.ModuleType(os.path.splitext(name)[0] + "_copy")
    module.__file__ = os.path.join(HERE, name)
    exec(compile(source, module.__file__, "exec"), module.__dict__)
    return module


def build_owner_without(tag):
    """`owner.py` with every line tagged `# <tag>` turned into `pass`."""
    with open(os.path.join(HERE, "owner.py"), encoding="utf-8") as fh:
        source, hits = re.subn(r"(?m)^([ ]*)\S.*  # %s$" % re.escape(tag), r"\1pass", fh.read())
    if not hits:
        raise AssertionError("owner.py tags no line %r, so its removal shows nothing" % tag)
    return build_kit_copy("owner.py", source)


def scan_owner_parts(tree):
    """`[(predicate name, or node, operand index)]`: each operand of each `or` inside the `check_`
    predicates nested in `derive_ownership`, over one parse of `owner.py`."""
    derive = next(n for n in tree.body
                  if isinstance(n, ast.FunctionDef) and n.name == "derive_ownership")
    return [(pred.name, node, i)
            for pred in derive.body
            if isinstance(pred, ast.FunctionDef) and pred.name.startswith("check_")
            for node in ast.walk(pred) if isinstance(node, ast.BoolOp) and isinstance(node.op, ast.Or)
            for i in range(len(node.values))]


def test_every_owner_rule_decides_its_row():
    """The table, then one copy of the module per rule row with that row removed, each red, and one
    per part of a keeping predicate with that part removed, each losing a row the table wants KEPT."""
    with open(os.path.join(HERE, "owner.py"), encoding="utf-8") as fh:
        source = fh.read()
    tags = re.findall(r"  # (rule \w+)$", source, re.M)
    inert = []
    for tag in tags:
        try:
            if not scan_owner_mismatch(build_owner_without(tag)):
                inert.append(tag)
        except (AttributeError, KeyError, TypeError, ValueError):
            pass  # the copy could not answer at all, which is red
    parts = scan_owner_parts(ast.parse(source))
    inert_parts = []
    for k in range(len(parts)):
        tree = ast.parse(source)
        _name, node, i = scan_owner_parts(tree)[k]
        part = ast.unparse(node.values.pop(i))
        try:
            copy = build_kit_copy("owner.py", ast.unparse(tree))
            lost = [pid for pid, _got, want in scan_owner_mismatch(copy) if want[0] == "KEPT"]
        except (AttributeError, KeyError, TypeError, ValueError):
            lost = []  # a raise shows no row decided
        if not lost:
            inert_parts.append(part)
    check("test_every_owner_rule_decides_its_row",
          (scan_owner_mismatch(owner), {"rule " + w[2] for w in build_owner_fixture()[3].values()},
           inert, inert_parts, {name for name, _node, _i in parts}),
          ([], set(tags), [], [], {"check_protected_row", "check_elsewhere", "check_detached"}))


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
    with open(os.path.join(HERE, "owner.py"), encoding="utf-8") as fh:
        source = fh.read()
    line = "elif check_protected_row(kid) or check_elsewhere(kid):"
    no_keep = build_kit_copy("owner.py", source.replace(line, "elif False:"))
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
    kept = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "GIT_", "GOV_", "PROCMON_"))}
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


def test_a_shell_read_survives_sighup():
    """Unit 8 AC1 and AC2: a HUP to the read's shell before its count and before its `find` leaves the
    read answered, TERM being the control that the stage sends; and a probe ended by HUP is asked again."""
    found, _tried, refusal = scan_bash()
    if os.name != "nt" or not found:
        print("  SKIP test_a_shell_read_survives_sighup (Windows with a Git Bash only) %s" % refusal)
        return
    seen, saved, kept = [], os.environ.get("BASH_ENV"), owner._SHELL[:]
    with build_scratch_dir() as tmp:
        os.environ["BASH_ENV"] = rc_file = os.path.join(tmp, "rc.sh")

        def write_rc(text):
            with open(rc_file, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)

        try:
            for sig, at in (("HUP", "n=0"), ("HUP", "/usr/bin/find*"), ("TERM", "n=0")):
                # Sourced by every non-interactive shell; it acts in the reader's own body alone.
                write_rc("case $BASH_EXECUTION_STRING in *'/proc/[0-9]'*) trap 'case $BASH_COMMAND in "
                         "%s) kill -%s $$ ;; esac' DEBUG ;; esac\n" % (at, sig))
                try:
                    seen.append(bool(owner.read_msys_identities()))
                except owner.OwnerRefused as exc:
                    seen.append(str(exc).rpartition(": ")[2])
            owner._SHELL.clear()
            write_rc("case $BASH_EXECUTION_STRING in uname*) kill -HUP $$ ;; esac\n")
            seen.append(bool(owner.resolve_shell()[0]))
            write_rc(":\n")
            seen.append(bool(owner.resolve_shell()[0]))
            # Unit 21 AC6: a hangup before the trap line, which BASH_ENV runs ahead of, on each start,
            # on the first start alone, and TERM as the control that no other exit is started again.
            starts = os.path.join(tmp, "starts").replace("\\", "/")
            for act in ("kill -HUP $$", "(( ${#c[@]} == 1 )) && kill -HUP $$", "kill -TERM $$"):
                with open(starts, "w", encoding="utf-8", newline="\n"):
                    pass
                write_rc("case $BASH_EXECUTION_STRING in *'/proc/[0-9]'*) echo >>'%s'; "
                         "mapfile -t c <'%s'; %s ;; esac\n" % (starts, starts, act))
                try:
                    got = bool(owner.read_msys_identities())
                except owner.OwnerRefused as exc:
                    got = str(exc).rpartition(": ")[2]
                with open(starts, encoding="utf-8") as fh:
                    seen.append((got, len(fh.read().splitlines())))
        finally:
            owner._SHELL[:] = kept
            os.environ.pop("BASH_ENV")
            if saved is not None:
                os.environ["BASH_ENV"] = saved
    check("test_a_shell_read_survives_sighup", seen,
          [True, True, "exit 3840", False, True,
           ("exit 256 on each of %d starts" % owner.MSYS_STARTS, owner.MSYS_STARTS), (True, 2),
           ("exit 3840", 1)])


def test_a_hung_shell_read_names_its_msys_pid():
    """TOOL-aNamedWedge-2 AC1 to AC4: a read that hangs in its second row's environ or status names that
    row's msys pid, wedged when the probe of it hangs too and not wedged when the probe answers; a hang
    in the row's winpid read, before its first printf, names no pid rather than the whole row before.
    The probe's `$1` is logged and must be the named pid, and no probe runs before-row (V2)."""
    found, _tried, refusal = scan_bash()
    if os.name != "nt" or not found:
        print("  SKIP test_a_hung_shell_read_names_its_msys_pid (Windows with a Git Bash only) %s" % refusal)
        return
    seen, want = [], []
    saved, kept, bound = os.environ.get("BASH_ENV"), owner._SHELL[:], owner.SHELL_BOUND_S
    with build_scratch_dir() as tmp:
        os.environ["BASH_ENV"] = rc_file = os.path.join(tmp, "rc.sh")
        log = os.path.join(tmp, "row2").replace("\\", "/")
        probed = os.path.join(tmp, "probed").replace("\\", "/")
        # The function shadows one builtin in the read's body alone: on row 2 it logs the row's msys pid
        # and hangs there. The probe's own shell, matched on its `/proc/$1/`, logs its `$1` and sleeps
        # first only when that is row 2's pid, so a probe handed any other field reads not wedged.
        hang = "printf '%s\\n' \"${d#/proc/}\" >'@L@'; /usr/bin/sleep 60"
        fns = {
            "environ": "mapfile() { (( ++k == 2 )) && { @H@; }; builtin mapfile \"$@\"; }",
            "status": "read() { if [[ $* == '-r a b' && $d != \"$l\" ]]; then l=$d; (( ++k == 2 )) && { @H@; }; "
                      "fi; builtin read \"$@\"; }",
            "winpid": "read() { [[ $* == '-r w' ]] && (( ++k == 2 )) && { @H@; }; builtin read \"$@\"; }"}
        try:
            owner.SHELL_BOUND_S = 3
            for case, at, probe in (("environ-wedged", "environ", "/usr/bin/sleep 60"),
                                    ("environ-slow", "environ", ":"),
                                    ("status-wedged", "status", "/usr/bin/sleep 60"),
                                    ("before-row", "winpid", ":")):
                for name in (log, probed):
                    with open(name, "w", encoding="utf-8", newline="\n"):
                        pass
                with open(rc_file, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write("case $BASH_EXECUTION_STRING in\n*'/proc/[0-9]'*) k=0 l=\n  %s ;;\n"
                             "*'/proc/$1/'*) printf '%%s\\n' \"$1\" >'%s'\n"
                             "  [[ $1 == \"$(<'%s')\" ]] && { %s; } ;;\nesac\n"
                             % (fns[at].replace("@H@", hang).replace("@L@", log), probed, log, probe))
                try:
                    got = "answered %s" % bool(owner.read_msys_identities())
                except owner.OwnerRefused as exc:
                    got = "did not answer" + str(exc).partition("did not answer")[2]
                with open(log, encoding="utf-8") as fh:
                    pid = fh.read().strip()
                with open(probed, encoding="utf-8") as fh:
                    seen.append((case, got, fh.read().strip()))
                head = "did not answer within 3s"
                want.append((case, head if case == "before-row" else (
                    "%s on msys pid %s, which is wedged: a probe of its status and environ did not answer "
                    "within 3s either" % (head, pid)) if probe != ":" else (
                    "%s on msys pid %s, which is not wedged: a probe of its status and environ answered, "
                    "so the host was slow" % (head, pid)), "" if case == "before-row" else pid))
        finally:
            owner.SHELL_BOUND_S = bound
            owner._SHELL[:] = kept
            os.environ.pop("BASH_ENV")
            if saved is not None:
                os.environ["BASH_ENV"] = saved
    check("test_a_hung_shell_read_names_its_msys_pid", seen, want)


def test_a_dead_read_resumes_after_its_last_whole_row():
    """Unit 41 AC1 to AC5: a start killed by a hangup in its third row's environ read is resumed after
    that row, which is kept with no environment; with no death one start walks every row, and a death
    on every start is blind after `MSYS_STARTS` starts, each walking on from the one before it. Unit 43:
    a start hung up before its first row keeps the resume point (`pretrap`), and a refusal prints the
    figure its count check compares (`count`)."""
    found, _tried, refusal = scan_bash()
    if os.name != "nt" or not found:
        print("  SKIP test_a_dead_read_resumes_after_its_last_whole_row (Windows with a Git Bash only) %s"
              % refusal)
        return
    seen, saved, shells, want_pid = [], os.environ.get("BASH_ENV"), owner._SHELL[:], None
    # TOOL-aMendedHold-7: every dying start passes `dies_on` rows, so the every-start case walks
    # `held` of them. The arm holds that many Git Bash rows of its own, in one kill-on-close job, and
    # asserts that they outlived its last case; a child the job missed ends at the leg's ceiling.
    dies_on = 3
    held = dies_on * owner.MSYS_STARTS
    with open(os.path.join(HERE, os.pardir, "gate-legs.json"), encoding="utf-8") as fh:
        ceiling = next(leg["ceiling"] for leg in json.load(fh)
                       if leg["name"] == "process-monitor census selftest")
    job, spawner, alive = build_kill_job(), None, None
    with build_scratch_dir() as tmp:
        os.environ["BASH_ENV"] = rc_file = os.path.join(tmp, "rc.sh")
        starts = os.path.join(tmp, "starts").replace("\\", "/")
        walk = os.path.join(tmp, "walk").replace("\\", "/")
        # The function shadows the body's one `mapfile` of an environ: it logs the row with its start's
        # number, and on its third call it clears the trap and hangs its own shell up mid-row. `@PRE@`
        # runs before the body's `trap '' HUP`, so a hangup there ends a start before its first row.
        rc = (r"""case $BASH_EXECUTION_STRING in *'/proc/[0-9]'*) echo >>'@S@'; mapfile -t c <'@S@'; k=0; @PRE@
  mapfile() { printf '%s %s %s\n' "${#c[@]}" "$d" "$w" >>'@W@'
    if (( ++k == @K@ )) && @WHEN@; then trap - HUP; kill -HUP $$; while :; do :; done; fi
    builtin mapfile "$@"; } ;; esac
""").replace("@S@", starts).replace("@W@", walk).replace("@K@", str(dies_on))
        try:
            # The spawner starts nothing until it is a member of the job, as `run_gated` does.
            spawner = subprocess.Popen(
                [found, "-c", "read -r _ || exit 1; trap '' HUP; "
                 'for ((i = 0; i < $1; i++)); do /usr/bin/sleep "$2" >/dev/null 2>&1 & done; '
                 "echo held; read -r _ || exit 1; j=($(jobs -pr)); echo ${#j[@]}",
                 "_", str(held), str(ceiling)], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
            if not owner.K32.AssignProcessToJobObject(job, int(spawner._handle)):
                spawner.kill()
                raise OSError("the spawner could not be put in its job")
            spawner.stdin.write(b"go\n")
            spawner.stdin.flush()
            if spawner.stdout.readline().strip() != b"held":
                raise OSError("the spawner did not hold its %d Git Bash rows" % held)
            for row, when, pre in (("none", "false", ":"), ("once", "(( ${#c[@]} == 1 ))", ":"),
                                   ("every", ":", ":"),
                                   ("pretrap", "(( ${#c[@]} == 1 ))", "(( ${#c[@]} == 2 )) && kill -HUP $$")):
                for path in (starts, walk):
                    with open(path, "w", encoding="utf-8", newline="\n"):
                        pass
                with open(rc_file, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(rc.replace("@WHEN@", when).replace("@PRE@", pre))
                try:
                    got = owner.read_msys_identities()
                except owner.OwnerRefused as exc:
                    got = str(exc).rpartition(": ")[2]
                with open(starts, encoding="utf-8") as fh:
                    n = len(fh.read().splitlines())
                by = {}
                with open(walk, encoding="utf-8") as fh:
                    for line in fh.read().splitlines():
                        k, d, w = (line.split(" ", 2) + ["", ""])[:3]
                        by.setdefault(int(k), []).append((d, w))

                def check_present(rows):
                    return isinstance(got, dict) and all(int(w) in got for _d, w in rows if w.isdigit())

                answer = bool(got) if isinstance(got, dict) else got
                if row == "none":
                    seen.append((n, answer, check_present(by.get(1, []))))
                elif row == "once":
                    first, second = by.get(1, []), by.get(2, [])
                    died = first[2] if len(first) > 2 else ("", "")
                    ident = got.get(int(died[1])) if isinstance(got, dict) and died[1].isdigit() else None
                    seen.append((n, (ident["count"], ident["session"], ident["owner_pid"], ident["launchers"],
                                     ident["msys_pid"]) if ident else answer,
                                 bool(second) and all(d > died[0] for d, _w in second),
                                 check_present(first[:2] + second)))
                    want_pid = int(died[0][len("/proc/"):]) if died[0][len("/proc/"):].isdigit() else None
                elif row == "pretrap":
                    first, third = by.get(1, []), by.get(3, [])
                    died = first[2] if len(first) > 2 else ("", "")
                    seen.append((n, by.get(2, []), bool(third) and all(d > died[0] for d, _w in third),
                                 check_present(first[:2] + third)))
                else:
                    on = all(len(by.get(k, [])) == 3 for k in range(1, n + 1)) and len(by) == n and all(
                        d > by[k - 1][2][0] for k in range(2, n + 1) for d, _w in by[k])
                    seen.append((got if isinstance(got, str) else answer, n, on))
            spawner.stdin.write(b"count\n")
            spawner.stdin.flush()
            alive = spawner.stdout.readline().strip()
        finally:
            owner.K32.CloseHandle(job)
            if spawner:
                spawner.communicate(timeout=30)
            owner._SHELL[:] = shells
            os.environ.pop("BASH_ENV")
            if saved is not None:
                os.environ["BASH_ENV"] = saved
    # One kept row, and a last start whose end line counts two rows but which printed one.
    rec = "r\x1f%d\x1f%d\x1f1\x1f1\x1f0\x1f0\x1f\x1f\x1f\x1e"
    try:
        owner.parse_msys_identities(rec % (11, 21) + rec % (12, 22) + "end 2\n", 1)
        seen.append("answered")
    except owner.OwnerRefused as exc:
        seen.append(str(exc))
    seen.append(alive == b"%d" % held)
    check("test_a_dead_read_resumes_after_its_last_whole_row", seen,
          [(1, True, True), (2, (0, None, None, [], want_pid), True, True),
           ("exit 256 on each of %d starts" % owner.MSYS_STARTS, owner.MSYS_STARTS, True),
           (3, [], True, True), "the shell listed 3 rows and printed 2", True])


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
    job = build_kill_job()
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


def test_a_native_image_keeps_its_own_hup_mask():
    """A shell read that marks a native image HUP-ignored, as Cygwin's fabricated `/proc` does under
    the reader's `trap '' HUP`, leaves that image's `sighup_ignored` as its Windows read left it."""
    if os.name != "nt":
        print("  SKIP test_a_native_image_keeps_its_own_hup_mask (Windows identity join)")
        return
    me = os.getpid()
    rows = [r for r in owner.read_process_table() if r["winpid"] == me]
    shell = {me: {"msys_pid": 9, "msys_ppid": 1, "sid": 9, "sid_alive": True, "sighup_ignored": True,
                  "session": None, "owner_pid": None, "launchers": [], "count": 0, "task_file": None}}
    saved, owner.read_msys_identities = owner.read_msys_identities, lambda: shell
    try:
        idents, _blind = owner.read_identities(rows)
    finally:
        owner.read_msys_identities = saved
    check("test_a_native_image_keeps_its_own_hup_mask",
          (len(rows), idents[me]["msys_pid"], idents[me]["sighup_ignored"]), (1, 9, None))


def test_an_ended_row_has_no_verdict():
    """Unit 21 AC2: a row with no identity is judged as an unread one and then left out, over both owner
    fixtures; and live, a sleeper ended after the table read has no identity."""
    moved = {}
    for name, (rows, idents, registry) in (("fixture", build_owner_fixture()[:3]),
                                           ("tree", build_owner_tree())):
        for pid in sorted(idents):
            without = {p: i for p, i in idents.items() if p != pid}
            got = owner.derive_ownership(rows, without, registry, OWNED_REPO)
            want = owner.derive_ownership(rows, {**without, pid: owner.build_identity()},
                                          registry, OWNED_REPO)
            want.pop(pid)
            diff = sorted(p for p in want.keys() | got.keys() if got.get(p) != want.get(p))
            if name == "fixture":
                text = owner.render_ownership(rows, without, got, [], show_all=True)
                if any(ln.startswith("%d\t" % pid) for ln in text.splitlines()) \
                        or "# owner: %d row(s)" % (len(rows) - 1) not in text:
                    diff.append("render")
            if diff:
                moved["%s %d" % (name, pid)] = diff
    live = staged = "SKIP"
    if os.name == "nt":
        # Unit 22: staged, a moved start is dropped, a refused one is kept unread, and a third reads.
        rows = [{"winpid": pid, "win_ppid": 0, "image": "staged.exe", "start": start, "msys_pid": None}
                for pid, start in ((4000001, 5), (4000002, None), (4000003, None))]
        stubs = {"read_process_table": [{"winpid": 4000001, "start": 6}, {"winpid": 4000002, "start": 6},
                                        {"winpid": 4000003, "start": None}],
                 "read_windows_identity": ("windows", "", "", (None, None, [])),
                 "read_msys_identities": {}}
        saved = {name: getattr(owner, name) for name in stubs}
        try:
            for name, answer in stubs.items():
                setattr(owner, name, lambda *_a, answer=answer: answer)
            idents, _blind = owner.read_identities(rows)
        finally:
            for name, fn in saved.items():
                setattr(owner, name, fn)
        staged = (4000001 in idents, idents.get(4000002, {}).get("source"),
                  idents.get(4000003, {}).get("source"))
        job = build_kill_job()
        try:
            sleeper = run_gated(job, "import time; time.sleep(300)", env=derive_scrubbed_env())
            rows = owner.read_process_table()
            sleeper.kill()
            sleeper.wait(30)
            sleeper.stdin.close()
            idents, _blind = owner.read_identities(rows)
            live = (any(r["winpid"] == sleeper.pid for r in rows), sleeper.pid in idents,
                    os.getpid() in idents)
        finally:
            owner.K32.CloseHandle(job)
    check("test_an_ended_row_has_no_verdict", (moved, live, staged),
          ({}, (True, False, True) if os.name == "nt" else "SKIP",
           (False, "unread", "windows") if os.name == "nt" else "SKIP"))


def test_an_unanswering_shell_reads_unsure():
    """Unit 21 AC5: a Git Bash sleeper that names its session reads it while it runs; suspended, it does
    not answer Cygwin's environment request, and it reads count 0, unread and UNSURE by rule 8a.

    Everything is in one kill-on-close job of this arm's, and nothing else is ended or suspended.
    """
    found, _tried, refusal = scan_bash()
    if os.name != "nt" or not found:
        print("  SKIP test_an_unanswering_shell_reads_unsure (Windows with a Git Bash only) %s" % refusal)
        return
    import ctypes
    session, me = str(uuid.uuid4()), os.getpid()
    body = "import subprocess\nsubprocess.run([%r, '-c', 'echo $$; exec /usr/bin/sleep 120'], stdin=subprocess.DEVNULL)" % found
    job, host, seen = build_kill_job(), None, []
    try:
        host = run_gated(job, body, stdout=subprocess.PIPE,
                         env=derive_scrubbed_env(CLAUDE_CODE_SESSION_ID=session, CLAUDE_PID=str(me)))
        msys = int(host.stdout.readline().strip() or 0)
        table = {r["winpid"]: r for r in owner.read_process_table()}
        registry = {"blind": [], "launchers": [],
                    "sessions": [{"session": session, "owner_pid": me, "owner_start": table[me]["start"]}]}
        repo = {"common_dir": owner.derive_repo_common(HERE), "keep": (), "self": me}
        winpid = []

        def scan_sleeper():
            listed = owner.read_msys_identities()
            hit = [w for w, v in listed.items() if v["msys_pid"] == msys]
            rows = {r["winpid"]: r for r in owner.read_process_table()}
            winpid[:] = [w for w in hit if w in rows and rows[w]["image"].lower().startswith("sleep")]
            return bool(winpid)

        if not msys or not check_until(scan_sleeper, 30):
            raise OSError("the Git Bash sleeper was not found by its msys pid %d" % msys)
        sleeper = winpid[0]

        def read_once():
            rows = owner.read_process_table()
            idents, blind = owner.read_identities(rows)
            verdict = owner.derive_ownership(rows, idents, registry, repo, blind).get(sleeper, ("", None, ""))
            return owner.read_msys_identities()[sleeper]["count"], idents[sleeper], verdict

        _count, ident, verdict = read_once()
        seen.append((ident["session"] == session, verdict[0] != "FOREIGN" and not verdict[2].startswith("8a")))
        handle = owner.K32.OpenProcess(0x0800, False, sleeper)  # PROCESS_SUSPEND_RESUME
        if not handle:
            raise OSError("the sleeper could not be opened to suspend")
        try:
            owner.NT.NtSuspendProcess(ctypes.c_void_p(handle))
            count, ident, verdict = read_once()
            seen.append((count, ident["source"], verdict[0], verdict[2].split()[0]))
        finally:
            owner.NT.NtResumeProcess(ctypes.c_void_p(handle))
            owner.K32.CloseHandle(handle)
    finally:
        owner.K32.CloseHandle(job)
        if host:
            host.wait(30)
    check("test_an_unanswering_shell_reads_unsure", seen, [(True, True), (0, "unread", "UNSURE", "8a")])


# ================================================================ tether (TOOL-aTetheredBrood-3)

import tether  # noqa: E402

TETHER_CONF = ('PROCMON_OWNER_MODE="%s"\nPROCMON_OWNER_BOUND_S="%s"\nPROCMON_OWNER_TICK_S="%s"\n'
               'PROCMON_OWNER_GRACE_S="%s"\n')


def build_kill_job():
    """A job whose members end when its last handle closes, so no fixture outlives its arm."""
    import ctypes
    job = owner.K32.CreateJobObjectW(None, None)
    limit = (ctypes.c_ubyte * 144)()
    ctypes.cast(ctypes.byref(limit, 16), ctypes.POINTER(ctypes.c_ulong))[0] = 0x2000
    owner.K32.SetInformationJobObject(job, 9, limit, 144)
    return job


def run_gated(job, body, **keys):
    """A python process that runs `body` only once it is a member of `job`."""
    proc = subprocess.Popen([sys.executable, "-B", "-c", "import sys; sys.stdin.readline()\n" + body],
                            stdin=subprocess.PIPE, **keys)
    if not owner.K32.AssignProcessToJobObject(job, int(proc._handle)):
        proc.kill()
        raise OSError("the fixture could not be put in its job")
    proc.stdin.write(b"go\n")
    proc.stdin.flush()
    return proc


def run_tether(job, repo, *argv, **keys):
    """`tether.py <argv>` as a member of `job`, its standard input closed behind the gate."""
    body = "sys.path.insert(0, %r); import tether; sys.exit(tether.main(%r))" % (
        HERE, [argv[0], "--root", repo, *argv[1:]])
    keys.setdefault("env", derive_scrubbed_env())
    return run_gated(job, body, cwd=repo, **keys)


def check_until(test, bound_s):
    """Whether `test()` came true inside the bound."""
    limit = time.monotonic() + bound_s
    while not test():
        if time.monotonic() >= limit:
            return False
        time.sleep(0.2)
    return True


def build_tether_repo(root, mode="reap", bound=12, tick=1, grace=3):
    """A git repository with a conf of its own and no registry yet."""
    subprocess.run(["git", "init", "-q", root], capture_output=True, timeout=60, env=derive_scrubbed_env())
    with open(os.path.join(root, ".process-monitor.conf"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TETHER_CONF % (mode, bound, tick, grace))
    return root


def build_tether_with(old, new, name="tether.py"):
    """`tether.py`, or the kit file `name`, with one line changed, compiled under its own path so that its
    imports resolve."""
    path = os.path.join(HERE, name)
    with open(path, encoding="utf-8") as fh:
        source = fh.read()
    if source.count(old) != 1:
        raise AssertionError("%s holds %r %d times, so its removal shows nothing"
                             % (name, old, source.count(old)))
    return build_kit_copy(name, source.replace(old, new))


def read_conf_answer(text):
    with build_scratch_dir() as tmp:
        with open(os.path.join(tmp, ".process-monitor.conf"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        try:
            return tether.read_owner_conf(tmp)["mode"]
        except tether.TetherRefused as exc:
            return "refused " + next(iter(re.findall("PROCMON_[A-Z_]+", str(exc))), "")


def test_owner_conf_is_never_defaulted():
    """Unit 3 AC3: each refused row names its key, equality of the bound arithmetic among them."""
    good = TETHER_CONF % ("report", 120, 20, 40)
    with open(os.path.join(HERE, "process-monitor.template.conf"), encoding="utf-8") as fh:
        shipped = fh.read()
    rows = (shipped, good, good.split("\n", 1)[1], TETHER_CONF % ("kill", 120, 20, 40),
            TETHER_CONF % ("report", 120, 0, 40), TETHER_CONF % ("report", 120, "2x", 40),
            good + 'PROCMON_OWNER_TICK_S="20"\n', TETHER_CONF % ("report", 120, 20, 80))
    check("test_owner_conf_is_never_defaulted", [read_conf_answer(text) for text in rows],
          ["report", "report", "refused PROCMON_OWNER_MODE", "refused PROCMON_OWNER_MODE",
           "refused PROCMON_OWNER_TICK_S", "refused PROCMON_OWNER_TICK_S",
           "refused PROCMON_OWNER_TICK_S", "refused PROCMON_OWNER_GRACE_S"])


SOWN, SSIB, SGONE = "session-own", "session-sibling", "session-gone"
TETHER_CALLERS = {"watch": ({"own": (100, 10), "session": None}, {1, 3, 4}),
                  "any": ({"own": None, "session": None}, {3, 4}),
                  "named": ({"own": None, "session": SSIB}, {2, 3, 4})}


def build_tether_table():
    """`(verdicts, rows, registry)`: own and sibling alive, a session and a launcher gone, and row 9,
    which nobody owns."""
    own, sib = ("call", SOWN, 100, 10), ("call", SSIB, 200, 10)
    gone, bar = ("session", SGONE, 300, 10), ("launcher", "bar", 400, 10)
    verdicts = {100: ("FOREIGN", None, "1 no"), 200: ("FOREIGN", None, "1 no"),
                1: ("LEFTOVER", own, "7d cut off"), 2: ("LEFTOVER", sib, "7d cut off"),
                3: ("LEFTOVER", gone, "6a gone"), 4: ("LEFTOVER", bar, "6c gone"),
                5: ("KEPT", ("session", *own[1:]), "7a detached"),
                6: ("UNSURE", ("session", *own[1:]), "7c a rival"),
                7: ("KEPT", ("session", *own[1:]), "2 an owner process"),
                8: ("KEPT", ("session", *own[1:]), "8 its native child 7: 2 an owner process"),
                9: ("UNSURE", None, "8a unread")}
    rows = {pid: {"winpid": pid, "image": "x.exe", "start": 10 if pid > 99 else 50} for pid in verdicts}
    registry = {"blind": [], "launchers": [{"kind": "bar", "pid": 400, "start": 10, "detached": False}],
                "sessions": [{"session": s, "owner_pid": p, "owner_start": 10}
                             for s, p in ((SOWN, 100), (SSIB, 200), (SGONE, 300))]}
    return verdicts, rows, registry


def derive_tether_reads(*reads, authority=None, grace=3, kit=tether):
    """`derive_targets` over reads: each is its time, one number for both clocks or the pair, and a dict of
    changes to the table. The confirmed winpids after the last, and the counts."""
    seen, now = {}, 0
    for now, (at, change) in enumerate(reads):
        verdicts, rows, registry = build_tether_table()
        verdicts.update(change.get("verdicts", {}))
        for pid in change.get("drop", ()):
            del verdicts[pid], rows[pid]
        for pid, start in change.get("starts", {}).items():
            rows[pid]["start"] = start
        registry["blind"] = change.get("blind", [])
        caller = authority or TETHER_CALLERS["watch"][0]
        at = at if isinstance(at, tuple) else (at, at)
        targets, seen = kit.derive_targets(verdicts, rows, registry, caller, seen, at, grace)
        counts = kit.derive_counts(verdicts, rows, registry, caller, seen, at, grace, {}, "report mode")
    return set(targets), counts


def test_tether_targets_need_two_reads_a_grace_apart():
    """Unit 3 AC5: what stands between two reads that agree confirms nothing."""
    none, unsure = {}, {"verdicts": {1: ("UNSURE", ("session", SOWN, 100, 10), "7c a rival")}}
    other = {"verdicts": {1: ("LEFTOVER", ("session", SOWN, 100, 10), "6a gone")}}
    rows = [((0, none), (3, none)), ((0, none),), ((0, none), (2, none)),
            ((0, none), (2, unsure), (3, none)), ((0, other), (3, none)),
            ((0, {"starts": {1: 51}}), (3, none)), ((0, none), (2, {"blind": ["x"]}), (3, none))]
    check("test_tether_targets_need_two_reads_a_grace_apart",
          [1 in derive_tether_reads(*reads)[0] for reads in rows],
          [True, False, False, False, False, False, False])


def test_tether_acts_inside_its_authority():
    """Unit 3 AC6: each caller's owners, the sum in every case, and null figures under a blind entry."""
    got, want = [], []
    for authority, targets in TETHER_CALLERS.values():
        confirmed, counts = derive_tether_reads((0, {}), (3, {}), authority=authority)
        own = authority["own"] is not None
        got.append((confirmed, counts["found"],
                    counts["found"] == counts["ended"] + counts["kept"] + counts["unsure"],
                    counts["unsure"] == len(counts["unsure_names"]), counts["kept"]))
        want.append((targets, len(targets) + 2 * own + 1, True, True, int(own)))
    blind = derive_tether_reads((0, {}), (3, {"blind": ["x"]}))[1]
    check("test_tether_acts_inside_its_authority",
          (got, [blind[k] for k in ("found", "ended", "kept", "unsure")]), (want, [None] * 4))


def test_tether_counts_an_unowned_unsure_row():
    """Unit 3 AC20: counted at a read a grace later, under every caller, and never a target."""
    got = []
    for authority in (a for a, _targets in TETHER_CALLERS.values()):
        for reads in (((0, {}),), ((0, {}), (3, {}))):
            targets, counts = derive_tether_reads(*reads, authority=authority)
            got.append((9 in targets, [(n["owner"], n["why"]) for n in counts["unsure_names"]
                                       if n["winpid"] == 9]))
    gone = {"drop": (9,)}
    live = {"verdicts": {9: ("LIVE", ("session", SOWN, 100, 10), "3 live")}}
    foreign = {"verdicts": {9: ("FOREIGN", None, "1 no")}}
    left = {"verdicts": {9: ("LEFTOVER", ("call", SOWN, 100, 10), "7d cut off")}}
    for reads in (((0, {}), (3, gone)), ((0, {}), (3, live)), ((0, {}), (3, foreign)),
                  ((0, {}), (2, {"blind": ["x"]}), (3, {})), ((0, {}), (1, live), (3, {}))):
        targets, counts = derive_tether_reads(*reads)
        got.append((9 in targets, [n for n in counts["unsure_names"] if n["winpid"] == 9]))
    lent = [9 in derive_tether_reads(*reads)[0]
            for reads in (((0, {}), (2, left), (4, left)), ((0, {}), (2, left), (5, left)))]
    check("test_tether_counts_an_unowned_unsure_row", (got, lent),
          ([(False, []), (False, [("", "8a unread")])] * 3 + [(False, [])] * 5, [False, True]))


def test_tether_counts_no_protected_row_under_a_leftover():
    """Unit 10 AC8 and AC9: 617, kept by step 3 under rule 2, is not counted kept and 612, under rule 5,
    is. Every reason over both owner fixtures, alone and behind a native child, matches
    PROTECTED_REASON exactly when it holds the rule-2 text, read from fixture row 104."""
    def derive_tree_kept(with_617=True, drop=None):
        """`(verdicts, kept)` over `build_owner_tree` and row 617, a child of leftover 610 with no evidence
        of its own and the live owner of a session record, under the watch caller; `drop` is a row left out."""
        rows, idents, registry = build_owner_tree()
        if with_617:
            rows.append({"winpid": 617, "win_ppid": 610, "image": "z.exe", "start": 6617, "msys_pid": None})
            idents[617] = dict(owner.build_identity("windows"), cwd=HERE, repo=OWNED_REPO["common_dir"])
            registry["sessions"].append({"session": SO, "owner_pid": 617, "owner_start": 6617})
        rows = [r for r in rows if r["winpid"] != drop]
        verdicts = owner.derive_ownership(rows, idents, registry, OWNED_REPO)
        counts = tether.derive_counts(verdicts, {r["winpid"]: r for r in rows}, registry,
                                      TETHER_CALLERS["watch"][0], {}, 0, 3, {}, "report mode")
        return verdicts, counts["kept"]
    verdicts, kept = derive_tree_kept()
    rows, idents, registry, _want = build_owner_fixture()
    fixture = owner.derive_ownership(rows, idents, registry, OWNED_REPO)
    rule2 = fixture[104][2]
    reasons = [why for got in (verdicts, fixture) for _v, _who, why in got.values()]
    wrong = [why for one in reasons for why in (one, "8 its native child 1: " + one)
             if bool(tether.PROTECTED_REASON.match(why)) != (rule2 in why)]
    check("test_tether_counts_no_protected_row_under_a_leftover",
          (kept - derive_tree_kept(False)[1], derive_tree_kept(drop=612)[1] - kept,
           verdicts[617][2].startswith("step 3 under leftover 610, 2 "),
           verdicts[612][2].startswith("step 3 under leftover 610, 5 "), rule2.startswith("2 "), wrong),
          (0, -1, True, True, True, []))


def test_tether_order_puts_git_first():
    """Unit 3 AC9, pure: the outer git, the inner one, the rest youngest first; and held under a git
    that is no target."""
    rows = {pid: {"winpid": pid, "image": image} for pid, image in (
        (1, "bash.exe"), (2, "git.exe"), (3, "bash.exe"), (4, "git.exe"), (5, "sleep.exe"))}
    edges = {1: set(), 2: {1}, 3: {2}, 4: {3}, 5: {3}}
    targets = {pid: (pid * 10, None) for pid in rows}
    held = {pid: t for pid, t in targets.items() if pid != 2}
    check("test_tether_order_puts_git_first",
          (tether.derive_order(targets, rows, edges), tether.derive_order(held, rows, edges),
           tether.derive_order(held, {p: r for p, r in rows.items() if p != 2}, edges)),
          (([2, 4, 5, 3, 1], set()), ([1], {3, 4, 5}), ([4, 5, 3, 1], set())))


def build_idle_tree(job, depth=1):
    """A chain of idle python processes, as the first one's Popen and `{winpid: start}`."""
    body = ("import os, subprocess, sys, time; n = int(os.environ['IDLE']); print(os.getpid(), flush=True); "
            "n > 1 and subprocess.Popen([sys.executable, '-c', os.environ['IDLE_BODY']], "
            "env=dict(os.environ, IDLE=str(n - 1)), stdin=subprocess.DEVNULL); time.sleep(300)")
    proc = run_gated(job, body, stdout=subprocess.PIPE,
                     env=derive_scrubbed_env(IDLE=str(depth), IDLE_BODY=body))
    pids = [int(proc.stdout.readline()) for _ in range(depth)]
    rows = {r["winpid"]: r["start"] for r in owner.read_process_table()}
    return proc, {pid: rows[pid] for pid in pids}


def run_end_once(module, targets, verdict="LEFTOVER", blind=(), who="x"):
    """`module.run_end` over a judgement that answers one verdict for every target."""
    judge = lambda: ({pid: (verdict, who, "") for pid in targets}, {}, list(blind))
    return module.run_end({pid: (start, "x") for pid, start in targets.items()}, judge)


def check_listed(pid, start):
    return any(r["winpid"] == pid and r["start"] == start for r in owner.read_process_table())


def test_tether_ends_through_one_handle():
    """Unit 3 AC7 and AC8, live: a start off by one, then each second judgement that is not the first,
    end nothing; and each is red in a copy without its comparison."""
    if os.name != "nt":
        print("  SKIP test_tether_ends_through_one_handle (Windows handles)")
        return
    reread = "elif start is None or pin.read_start() != start:"
    again = "if blind or got[0] != owner.LEFTOVER or got[1] != who:"
    job, got, broken = build_kill_job(), [], []
    try:
        proc, one = build_idle_tree(job)
        pid, start = next(iter(one.items()))
        handles = []
        import ctypes
        count = ctypes.c_ulong()
        for module, keys, shift in ((tether, {}, 1), (tether, {"verdict": "LIVE"}, 0),
                                    (tether, {"verdict": "UNSURE"}, 0), (tether, {"who": "y"}, 0),
                                    (tether, {"blind": ["x"]}, 0)):
            owner.K32.GetProcessHandleCount(ctypes.c_void_p(-1), ctypes.byref(count))
            handles.append(count.value)
            got.append((run_end_once(module, {pid: start + shift}, **keys)["outcomes"][pid],
                        check_listed(pid, start)))
        owner.K32.GetProcessHandleCount(ctypes.c_void_p(-1), ctypes.byref(count))
        for copy, keys, shift in (
                (build_tether_with(again, "if False:"), {"verdict": "LIVE"}, 0),
                (build_tether_with(reread, "elif False:"), {}, 1)):
            stub = []
            copy.PIN = type("Pin", (copy.WindowsPin,), {
                "run_terminate": lambda self: stub.append(1) or False,
                "read_start": (lambda self: start + shift) if shift else copy.WindowsPin.read_start})
            settle, reap.SETTLE_S = reap.SETTLE_S, 0  # its refused end waits for nothing here
            try:
                run_end_once(copy, {pid: start + shift}, **keys)
            finally:
                reap.SETTLE_S = settle
            broken.append(bool(stub))
        # The last read before the end, alone: the first answers the recorded start, the next does not.
        turns = iter((start + 1, start, start))
        moved = type("Pin", (tether.WindowsPin,), {"read_start": lambda self: next(turns)})
        saved, tether.PIN = tether.PIN, moved
        try:
            got.append((run_end_once(tether, {pid: start + 1})["outcomes"][pid], check_listed(pid, start)))
        finally:
            tether.PIN = saved
        proc.kill()
        proc.wait(30)
        _proc, tree = build_idle_tree(job, 3)
        pids = sorted(tree, key=tree.get)
        saved, tether.PIN = tether.PIN, type("Pin", (tether.WindowsPin,), {"run_terminate": lambda self: True})
        settle, reap.SETTLE_S = reap.SETTLE_S, 0
        try:
            lied = run_end_once(tether, tree)["outcomes"]
        finally:
            tether.PIN, reap.SETTLE_S = saved, settle
        done = run_end_once(tether, tree)
        try:
            refused = run_end_once(tether, {}) and tether.run_end({1}, None)
        except tether.TetherRefused:
            refused = "refused"
    finally:
        owner.K32.CloseHandle(job)
    check("test_tether_ends_through_one_handle",
          (got, max(handles[1:] + [count.value]) - handles[1] <= 1, broken, set(lied.values()),
           done["outcomes"], done["order"], [check_listed(p, tree[p]) for p in pids], refused),
          ([("reused", True)] + [("changed", True)] * 4 + [("reused", True)], True, [True, True],
           {"survivor"}, dict.fromkeys(tree, "ended"), pids[::-1], [False] * 3, "refused"))


def test_tether_holds_a_hook_under_its_git():
    """Unit 3 AC9, live: the real git over an alias that sleeps. Held while git is no target; git goes
    first when it is one."""
    if os.name != "nt" or not shutil.which("git"):
        print("  SKIP test_tether_holds_a_hook_under_its_git (Windows with git only)")
        return
    job, seen = build_kill_job(), []
    try:
        with build_scratch_dir() as tmp:
            repo = build_tether_repo(os.path.join(tmp, "r"))
            host = run_gated(job, "import subprocess\nsubprocess.run(['git', '-c', 'alias.z=!sleep 300; :', 'z'])",
                             cwd=repo, env=derive_scrubbed_env(), stdout=subprocess.DEVNULL)

            def read_tree():
                rows = {r["winpid"]: r for r in owner.read_process_table()}
                idents, _blind = owner.read_identities(list(rows.values()))
                edges = owner.build_owner_edges(list(rows.values()), idents)
                mine = {p: rows[p] for p in rows if host.pid in owner.scan_kin(p, edges)
                        and rows[p]["image"].lower() != owner.CONSOLE_HOST}
                return mine, edges

            check_until(lambda: any(r["image"] == "sleep.exe" for r in read_tree()[0].values()), 30)
            mine, edges = read_tree()
            gits = {p for p, r in mine.items() if tether.check_git_image(r["image"])}
            sleeps = {p: mine[p]["start"] for p in mine if mine[p]["image"] == "sleep.exe"}
            for pids in (set(mine) - gits, set(mine)):
                targets = {p: (mine[p]["start"], "x") for p in pids}
                judge = lambda: ({p: ("LEFTOVER", "x", "") for p in mine}, edges, [])
                report = tether.run_end(targets, judge)
                seen.append((set(report["outcomes"].values()),
                             [check_listed(p, s) for p, s in sleeps.items()],
                             bool(report["order"]) and report["order"][0] in gits))
            host.wait(30)
    finally:
        owner.K32.CloseHandle(job)
    check("test_tether_holds_a_hook_under_its_git",
          (bool(gits), len(sleeps), seen[0], seen[1][0] <= {"ended", "already gone"}, seen[1][1:]),
          (True, 1, ({"held by git"}, [True], False), True, ([False], True)))


def build_owned_host(job, repo, session):
    """A fixture owner of `session` in `job`, with one idle child that carries its names."""
    body = ("import os, subprocess\nenv = dict(os.environ, CLAUDE_PID=str(os.getpid()), "
            "CLAUDE_CODE_SESSION_ID=%r)\np = subprocess.Popen([sys.executable, '-c', "
            "'import time; time.sleep(300)'], env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL)\n"
            "print(p.pid, flush=True)\nsys.stdin.readline()\n" % session)
    host = run_gated(job, body, cwd=repo, env=derive_scrubbed_env(), stdout=subprocess.PIPE)
    pid = int(host.stdout.readline())
    rows = {r["winpid"]: r["start"] for r in owner.read_process_table()}
    made = run_tether(job, repo, "register", "--session", session, "--pid", str(host.pid),
                      stderr=subprocess.DEVNULL)
    return host, (pid, rows[pid]), made.wait(60)


def test_tether_watcher_outlives_its_owner():
    """Unit 3 AC10 and AC11, live: of two watchers of one owner one is left; with both ended, the watcher
    of a second session ends what the first owner left and nothing of its own; and it goes on past the
    end of its own owner, ends what that left, and removes every record."""
    if os.name != "nt":
        print("  SKIP test_tether_watcher_outlives_its_owner (Windows fixtures)")
        return
    one, two = "session-one", "session-two"
    job, quiet = build_kill_job(), {"stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
    try:
        with build_scratch_dir() as tmp:
            repo = build_tether_repo(os.path.join(tmp, "r"))
            home = os.path.join(repo, ".git", "procmon")
            host1, kid1, rc1 = build_owned_host(job, repo, one)
            host2, kid2, rc2 = build_owned_host(job, repo, two)
            pair = [run_tether(job, repo, "watch", "--session", one, **quiet) for _ in range(2)]
            alone = check_until(lambda: sum(p.poll() is None for p in pair) == 1, 30)
            for proc in pair:
                proc.kill()
            last = run_tether(job, repo, "watch", "--session", two, **quiet)
            beat = os.path.join(home, "watch", two + ".json")
            beats = check_until(lambda: os.path.exists(beat), 30)
            host1.kill()
            ended = check_until(lambda: not check_listed(*kid1), 30)
            spared = check_listed(*kid2)
            host2.kill()
            ended2 = check_until(lambda: not check_listed(*kid2), 30)
            status = last.wait(60)
            left = sorted(os.listdir(os.path.join(home, "sessions")) + os.listdir(os.path.join(home, "watch")))
    finally:
        owner.K32.CloseHandle(job)
    check("test_tether_watcher_outlives_its_owner",
          ((rc1, rc2), alone, beats, ended, spared, ended2, status, left),
          ((0, 0), True, True, True, True, True, 0, []))


def test_tether_starts_its_watcher_detached():
    """Unit 3 AC12, live: the caller's pipe ends at once, and the watcher has no live parent, stands in
    the registry and carries no owner key. It goes when its job does."""
    if os.name != "nt":
        print("  SKIP test_tether_starts_its_watcher_detached (Windows parameters)")
        return
    job, got = build_kill_job(), {}
    try:
        with build_scratch_dir() as tmp:
            repo = build_tether_repo(os.path.join(tmp, "r"), "report")
            home = os.path.realpath(os.path.join(repo, ".git", "procmon"))
            host, _kid, _rc = build_owned_host(job, repo, SA)
            env = derive_scrubbed_env(CLAUDE_PID=str(host.pid), CLAUDE_CODE_SESSION_ID=SA,
                                      **{owner.OWNERS_ENV: "bar:1:1"})
            made = run_tether(job, repo, "register", "--watch", env=env, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT)
            beat = os.path.join(home, "watch", SA + ".json")
            out = made.communicate(timeout=60)[0]  # ends only when nobody holds the pipe
            check_until(lambda: os.path.exists(beat), 30)
            held = tether.read_record(beat) or {}
            rows = {r["winpid"]: r for r in owner.read_process_table()}
            row = rows.get(held.get("pid"), {"start": None, "win_ppid": None})
            source, _path, cwd, names = owner.read_windows_identity(held.get("pid", 0), row["start"])
            got = (made.returncode, "REFUSED" in out.decode("utf-8", "replace"), source,
                   os.path.normcase(cwd) == os.path.normcase(home), names, row["win_ppid"] in rows)
            host.kill()
            check_until(lambda: not os.path.exists(beat), 2)
            owner.K32.CloseHandle(job)
            job = None
            check_until(lambda: not check_listed(held.get("pid"), row["start"]), 20)
    finally:
        if job:
            owner.K32.CloseHandle(job)
    check("test_tether_starts_its_watcher_detached", got,
          (0, False, "windows", True, (None, None, []), False))


def test_residue_needs_every_condition():
    """TOOL-aLeashedReaper-1 AC5: one record that fits ends the wait for proof, and each change of one thing
    names its own condition."""
    def derive_fault(born=105, now=200, cause="attended", session=SA, more=(), **change):
        record = dict({"group": 7, "start": 100, "limit": 10, "session": SA, "cause": "attended",
                       "window": (100, 110)}, **change)
        return tether.derive_residue_fault(7, born, [record, *more], session, cause, now)

    other = {"group": 7, "start": 90, "limit": 30, "session": SG, "cause": "attended", "window": (90, 120)}
    unproved, foreign = "no start record holds its group and its start", "a start record of another run fits it"
    got = [derive_fault(), derive_fault(session=SG, cause="run:a"), derive_fault(group=8), derive_fault(born=111),
           derive_fault(born=99), derive_fault(more=(other,)),
           derive_fault(more=(dict(other, window=(90, 104)),)), derive_fault(now=110),
           derive_fault(limit=0), derive_fault(session="-", more=(dict(other, session="-"),))]
    check("test_residue_needs_every_condition", got,
          ["", foreign, unproved, unproved, unproved, foreign, "", "its limit has not passed",
           "its leg has no limit", foreign])
    mine = {"session": SG, "cause": "run:a"}
    check("test_residue_owner_is_a_session_or_a_run",
          [tether.check_own_record(mine, SA, "run:a"), tether.check_own_record(mine, SA, "run:b"),
           tether.check_own_record(dict(mine, cause="attended"), SA, "attended"),
           tether.check_own_record(dict(mine, session="-", cause="x"), "-", "attended")],
          [True, False, False, False])


def test_residue_reads_the_start_records():
    """TOOL-aLeashedReaper-1 AC5: the window closes at the leg's end where a `.leg` row says it, else at the
    earlier of the limit and the run's last write; a line that is no record is none, in either worktree."""
    with build_scratch_dir() as tmp:
        runs = [os.path.join(tmp, *part, "gate-run", "r") for part in ((), ("worktrees", "x"))]
        rows = {(0, "0.start"): "7\t100\t10\tse\tattended\n", (0, "0.leg"): "n\ttimeout\t124\t2\t0\t104500000000\t-\t0\n",
                (0, "0.retry.start"): "8\t100\t10\tse\tattended\n", (0, "1.start"): "-\t100\t0\tse\tattended\n",
                (0, "2.start"): "9\t100\t10\tse\n", (1, "0.start"): "10\t100\t0\t-\trun:a\n"}
        for (at, name), text in rows.items():
            os.makedirs(runs[at], exist_ok=True)
            with open(os.path.join(runs[at], name), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            os.utime(os.path.join(runs[at], name), (107, 107))
        got = sorted((r["group"], r["window"], r["cause"]) for r in tether.read_start_records(tmp))
        os.utime(os.path.join(runs[0], "2.start"), (500, 500))
        late = sorted((r["group"], r["window"][1]) for r in tether.read_start_records(tmp))
    check("test_residue_reads_the_start_records", (got, late),
          ([(7, (100, 104.5), "attended"), (8, (100, 107.0), "attended"), (10, (100, 100), "run:a")],
           [(7, 104.5), (8, 110), (10, 100)]))


def run_residue_stubbed(repo, msys="90 1 7 900", command="bash.exe wedge.sh", image="bash.exe", parent=1,
                        more=(), caller=1, conf=TETHER_CONF % ("reap", 120, 20, 40)):
    """`(what it printed, what it ended)` for `cmd_residue` over stubs: no live process is read or ended.
    Process 900, of group 7, began at 1005 s, and `repo` holds the one start record that proves it."""
    run, out, ended = os.path.join(repo, ".git", "gate-run", "r"), io.StringIO(), []
    os.makedirs(run, exist_ok=True)
    for path, text in ((os.path.join(run, "0.start"), "7\t1000\t10\t%s\tattended\n" % SA),
                       (os.path.join(run, "0.leg"), "n\ttimeout\t124\t10\t0\t1010000000000\t-\t0\n"),
                       (os.path.join(repo, ".process-monitor.conf"), conf)):
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    table = [{"winpid": pid, "win_ppid": up, "image": name, "start": (born + 11644473600) * 10 ** 7}
             for pid, up, name, born in ((900, parent, image, 1005), (os.getpid(), caller, "python.exe", 1008), *more)]
    with mock.patch.multiple(owner, resolve_shell=lambda: ("bash", ""), read_process_table=lambda: table,
                             run_shell=lambda argv, bound: msys + "\nend\n", read_command=lambda pid, start: command,
                             read_windows_identity=lambda pid, start: ("windows", "", repo, None)), \
            mock.patch.object(tether, "run_residue_end", lambda pid, start: ended.append(pid) or ("ended", True)), \
            mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": SA}), contextlib.redirect_stdout(out):
        try:
            tether.cmd_residue(types.SimpleNamespace(root=repo, cause="attended"))
        except tether.TetherRefused as exc:
            print("refused: %s" % exc)
    return out.getvalue().splitlines(), ended


def test_residue_guards_keep_the_verb_off():
    """TOOL-aLeashedReaper-1, the review's H2 H3 M1 M4 L1: a process that every record proves is ended, and one
    guard alone keeps each other one. A parent is live where msys lists it: after an `exec`, with a partial
    row, or with another Windows pid by the second read. A leg still runs while msys lists its group's leader,
    whose row may be partial too. Red with that guard cut."""
    if os.name != "nt":
        print("  SKIP test_residue_guards_keep_the_verb_off (the verb does nothing here)")
        return
    conf = TETHER_CONF % ("reap", 120, 20, 40)
    with build_scratch_dir() as tmp:
        repo, other = (build_tether_repo(os.path.join(tmp, name)) for name in ("r", "x"))
        for root in (repo, other):
            open(os.path.join(root, "wedge.sh"), "w", encoding="utf-8").close()
        copy = os.path.join(repo, ".git", "gate-pass.12", "fx", "leg.sh")
        cases = {
            "control": {}, "python3": {"image": "python3.exe"}, "copy gone": {"command": 'bash.exe "%s"' % copy},
            "copy gone, no record": {"command": "bash.exe .git/gate-pass.12/fx/leg.sh", "msys": "90 1 8 900"},
            "windows parent": {"parent": 901, "more": [(901, 1, "bash.exe", 1001)]},
            "exec parent": {"msys": "90 91 7 900\n91 1 7 901", "more": [(901, 1, "sleep.exe", 1007)]},
            "partial parent": {"msys": "90 91 7 900\n91"}, "moved parent": {"msys": "90 91 7 900\n91 1 7 950"},
            "leader listed": {"msys": "90 1 7 900\n7 1 7 950"}, "partial leader": {"msys": "90 1 7 900\n7"},
            "leader listed, report": {"msys": "90 1 7 900\n7 1 7 950", "conf": conf.replace("reap", "report")},
            "own chain": {"caller": 900}, "image": {"image": "cat.exe"},
            "other repository": {"command": "bash.exe " + os.path.join(other, "wedge.sh").replace("\\", "/")},
            "script gone": {"command": "bash.exe gone.sh"},
            "other copy gone": {"command": 'bash.exe "%s"' % copy.replace(repo, other)}, "-c": {"command": "bash.exe -c wedge.sh"},
            "-m": {"command": "python.exe -m wedge.sh"}, "-e": {"command": "node.exe -e wedge.sh"},
            "keep": {"conf": conf + 'PROCMON_KEEP="Bash.exe"\n'}, "report": {"conf": conf.replace("reap", "report")},
            "off": {"conf": conf.replace("reap", "off")}, "no key": {"conf": 'PROCMON_ROOTS="/x"\n'},
            "some keys": {"conf": 'PROCMON_OWNER_MODE="reap"\n'}}
        got = {name: run_residue_stubbed(repo, **case) for name, case in cases.items()}
    said = "tether: residue: "
    none, left = ([said + "0 candidate(s), 0 ended, 0 left"], []), said + "1 candidate(s), 0 ended, 1 left"
    want = dict.fromkeys(cases, none)
    for name, script in (("control", "wedge.sh"), ("python3", "wedge.sh"), ("copy gone", "fx/leg.sh")):
        want[name] = (["tether: residue ended 900 %s group 7" % script, said + "1 candidate(s), 1 ended, 0 left"], [900])
    for name, script, why in (("keep", "wedge.sh", "PROCMON_KEEP names its image"),
                              ("report", "wedge.sh", "report mode, else it would be ended"),
                              ("leader listed", "wedge.sh", "its leg still runs"),
                              ("partial leader", "wedge.sh", "its leg still runs"),
                              ("leader listed, report", "wedge.sh", "its leg still runs"),
                              ("copy gone, no record", "fx/leg.sh", "no start record holds its group and its start")):
        want[name] = (["tether: residue left 900 %s: %s" % (script, why), left], [])
    want["off"] = ([said + "PROCMON_OWNER_MODE is off, so nothing was read or ended"], [])
    want["no key"] = ([said + "the conf declares no PROCMON_OWNER_ key, so nothing was read or ended"], [])
    want["some keys"] = (["refused: PROCMON_OWNER_BOUND_S is not declared, and it has no default"], [])
    for name in cases:
        check("test_residue_guards_keep_the_verb_off: " + name, got[name], want[name])


def test_residue_end_spares_a_reused_pid():
    """TOOL-aLeashedReaper-1, the second review's H2, live: the real end leaves a process whose start is not the
    one judged, or was never read, and ends it by its true start. Red when the start is not read again, and, as
    the pinned read fails too in the None case, when None is let match None."""
    if os.name != "nt":
        print("  SKIP test_residue_end_spares_a_reused_pid (Windows handles)")
        return
    job, got = build_kill_job(), []
    try:
        idle = run_gated(job, "import time; time.sleep(300)", env=derive_scrubbed_env())
        born = {r["winpid"]: r["start"] for r in owner.read_process_table()}[idle.pid]
        for start in (born + 1, None, born):
            with mock.patch.object(tether.WindowsPin, "read_start", lambda self: None) if start is None \
                    else contextlib.nullcontext():
                got.append((tether.run_residue_end(idle.pid, start), idle.poll() is None))
    finally:
        owner.K32.CloseHandle(job)
    check("test_residue_end_spares_a_reused_pid", got,
          [(("reused", False), True), (("reused", False), True), (("ended", True), False)])


def test_residue_ends_its_own_leftover():
    """TOOL-aLeashedReaper-1 AC4, live: a leg under a short `timeout` leaves a child that ignores TERM. A
    record of another session leaves it, naming the condition; the run's own record ends it, once in the output
    and once in the health log. Red when the verb asks the process's environment for its owner: it has none."""
    bash = owner.resolve_shell()[0] if os.name == "nt" else ""
    if not bash:
        print("  SKIP test_residue_ends_its_own_leftover (Windows with Git Bash only)")
        return
    job, got = build_kill_job(), []
    try:
        with build_scratch_dir() as tmp:
            repo = build_tether_repo(os.path.join(tmp, "r"))
            run = os.path.join(repo, ".git", "gate-run", "r")
            os.makedirs(run)
            for name, text in (("wedge.sh", "trap '' TERM\ncat /proc/$$/winpid > pid\nwhile :; do sleep 1; done\n"),
                               ("leg.sh", "bash wedge.sh &\nwait\n")):
                with open(os.path.join(repo, name), "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(text)
            start = int(time.time())
            leg = run_gated(job, "import subprocess\nsubprocess.run([%r, '-c', 'timeout 3 bash leg.sh & "
                                 "echo $! > group; wait'])" % bash, cwd=repo, env=derive_scrubbed_env())
            leg.wait(60)
            group, pid = (int(open(os.path.join(repo, n), encoding="utf-8").read()) for n in ("group", "pid"))
            born = {r["winpid"]: r["start"] for r in owner.read_process_table()}.get(pid)
            with open(os.path.join(run, "0.leg"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write("n\ttimeout\t124\t3\t0\t%d\t-\t0\n" % time.time_ns())
            for session in (SG, SA):
                with open(os.path.join(run, "0.start"), "w", encoding="utf-8", newline="\n") as fh:
                    fh.write("%d\t%d\t1\t%s\tattended\n" % (group, start, session))
                verb = run_tether(job, repo, "residue", "--cause", "attended", stdout=subprocess.PIPE,
                                  env=derive_scrubbed_env(CLAUDE_CODE_SESSION_ID=SA))
                out = verb.communicate(timeout=60)[0].decode("utf-8", "replace").splitlines()
                got.append((verb.returncode, [line.replace(str(pid), "P").replace(str(group), "G") for line in out],
                            check_listed(pid, born)))
            with open(os.path.join(repo, ".git", "runlog", "health.log"), encoding="utf-8") as fh:
                log = [line for line in fh if "class=tree-killed\tsource=tether" in line]
    finally:
        owner.K32.CloseHandle(job)
    check("test_residue_ends_its_own_leftover", (born is not None, got, len(log)),
          (True, [(0, ["tether: residue left P wedge.sh: a start record of another run fits it",
                       "tether: residue: 1 candidate(s), 0 ended, 1 left"], True),
                  (0, ["tether: residue ended P wedge.sh group G",
                       "tether: residue: 1 candidate(s), 1 ended, 0 left"], False)], 1))


def test_tether_logs_what_it_ended():
    """Unit 3 AC13: one sweep line per target, one health line per owner, no command line, the cap, and
    a verifying read that raises."""
    if os.name != "nt":
        print("  SKIP test_tether_logs_what_it_ended (Windows handles)")
        return
    job = build_kill_job()
    try:
        with build_scratch_dir() as home:
            fixtures = [build_idle_tree(job) for _ in range(3)]
            targets = {pid: start for _proc, one in fixtures for pid, start in one.items()}
            denied = list(targets)[2]
            table = {pid: {"image": "python.exe"} for pid in targets}

            class Refused(tether.WindowsPin):
                def __init__(self, pid):
                    super().__init__(pid)
                    self.failure = "denied" if pid == denied else self.failure

            subprocess.run(["git", "init", "-q", home], capture_output=True, timeout=60)
            log, sweeps = reap.resolve_health_log(home), os.path.join(home, "sweeps.log")
            saved, tether.PIN = tether.PIN, Refused
            try:
                report = run_end_once(tether, targets)
            finally:
                tether.PIN = saved
            who = ("call", SA, 1, 2)
            tether.write_outcomes(home, log, {p: (s, who) for p, s in targets.items()}, table, report)
            with open(sweeps, encoding="utf-8") as fh:
                swept = [line.rstrip("\n").split("\t") for line in fh]
            health = read_health_fields(home)
            with open(sweeps, "w", encoding="utf-8", newline="\n") as fh:
                fh.writelines("%d\n" % n for n in range(tether.SWEEP_LOG_CAP_LINES))
            tether.add_sweep_line(home, "x")
            with open(sweeps, encoding="utf-8") as fh:
                capped = fh.read().splitlines()
            last, read, calls = {denied: targets[denied]}, owner.read_process_table, []

            def read_once():
                calls.append(1)
                if len(calls) > 1:
                    raise owner.OwnerRefused("staged")
                return read()

            owner.read_process_table = read_once
            try:
                unread = run_end_once(tether, last)["outcomes"]
            finally:
                owner.read_process_table = read
    finally:
        owner.K32.CloseHandle(job)
    check("test_tether_logs_what_it_ended",
          (sorted(line[5] for line in swept), {line[1] for line in swept}, {len(line) for line in swept},
           health, (len(capped), capped[0]), unread),
          (["denied", "ended", "ended"], {"call:%s:1:2" % SA}, {6},
           [["tether", "tree-killed", "owner call:%s:1:2 denied 1 ended 2 unpinned 0" % SA]],
           (tether.SWEEP_LOG_CAP_LINES // 2 + 1, str(tether.SWEEP_LOG_CAP_LINES // 2)), {denied: "unverified"}))


def test_tether_reads_an_ending_target_as_gone():
    """Unit 8 AC3 and AC4, live: a refused end whose process the verifying read shows gone is already
    gone, and the sweep exits 0; one still listed, or a read that raises, is denied."""
    if os.name != "nt":
        print("  SKIP test_tether_reads_an_ending_target_as_gone (Windows handles)")
        return
    # The end is under way: Windows refuses a second one, and the handle is not signalled yet.
    pin = ("import tether\nclass Pin(tether.WindowsPin):\n"
           "    def run_terminate(self): return super().run_terminate() and False\n"
           "    def check_exited(self, wait_s=0): return False\n"
           "tether.PIN = Pin\n")
    job = build_kill_job()
    try:
        with build_scratch_dir() as tmp:
            repo = build_tether_repo(os.path.join(tmp, "r"))
            host, _kid, made = build_owned_host(job, repo, SA)
            host.kill()
            host.wait(30)
            body = "sys.path.insert(0, %r)\n%ssys.exit(tether.main(['sweep', '--root', %r]))" % (HERE, pin, repo)
            swept = run_gated(job, body, cwd=repo, env=derive_scrubbed_env(), stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT)
            swept.communicate(timeout=120)
            log = reap.resolve_health_log(repo)
            # The registry's home is the common dir git prints, a read sharing nothing with
            # `tether.resolve_home`, never the health log's folder under `runlog/` (TOOL-dWellOiledMachine-34 S8).
            common = subprocess.run(["git", "-C", repo, "rev-parse", "--path-format=absolute", "--git-common-dir"],
                                    capture_output=True, text=True, encoding="utf-8", timeout=60).stdout.strip()
            with open(os.path.join(common, "procmon", "sweeps.log"), encoding="utf-8") as fh:
                words = [line.rstrip("\n").split("\t")[-1] for line in fh]
            health = ""
            if os.path.exists(log):
                with open(log, encoding="utf-8") as fh:
                    health = fh.read()
        _proc, one = build_idle_tree(job)
        (target, start), read, calls = next(iter(one.items())), owner.read_process_table, []

        def read_once():
            calls.append(1)
            if len(calls) > 1:
                raise owner.OwnerRefused("staged")
            return read()

        saved, tether.PIN = tether.PIN, type("Pin", (tether.WindowsPin,), {"run_terminate": lambda self: False})
        settle, reap.SETTLE_S = reap.SETTLE_S, 1
        try:
            live = run_end_once(tether, one)
            owner.read_process_table = read_once
            unread = run_end_once(tether, one)
        finally:
            owner.read_process_table, tether.PIN, reap.SETTLE_S = read, saved, settle
        spared = check_listed(target, start)
    finally:
        owner.K32.CloseHandle(job)
    check("test_tether_reads_an_ending_target_as_gone",
          (made, swept.returncode, words, "tree-killed" in health, live["outcomes"], live["order"],
           unread["outcomes"], len(calls), spared),
          (0, 0, ["already gone"], False, {target: "denied"}, [], {target: "denied"}, 2, True))


SHARE_CONF = {"mode": "report", "bound": 120, "tick": 20, "grace": 40, "keep": ()}
SHARE_ROW = "r\x1f%d\x1f%d\x1f1\x1f1\x1f0\x1f0\x1f\x1f\x1f\x1e"
SHARE_TEXT = SHARE_ROW % (os.getpid(), os.getpid()) + "end 1\n"
# The same with a process, 9, that the gone session started.
SHARE_OWNED = SHARE_TEXT.replace("end 1", "r\x1f8\x1f9\x1f1\x1f1\x1f0\x1f4\x1f%s\x1f1\x1f\x1eend 2" % SGONE)
SHARE_GONE, SHARE_LIVE =("session", SGONE, 1, 1), ("session", SOWN, os.getpid(), 5)
SHARE_LEFT = {9: ("LEFTOVER", SHARE_GONE, "6a gone")}


class ShareFixture:
    """A registry of its own, for one copy of `tether.py`, over a clock that only a stub moves. No shell is
    started and no live process is read. `took` is how long a scan lasts, and `answer` what it returns.
    `after` is the process table once the shell has run, where it is not `rows`, `fault` what the tick's own
    table read raises, and `judged` each scan the stub judge was handed."""

    def __init__(self, root, kit=tether, who=SHARE_LIVE):
        """The records of `who`, whose watcher this is, and of an owner that is gone."""
        self.kit, self.common, self.now, self.log = kit, os.path.join(root, uuid.uuid4().hex), 1000.0, []
        self.took, self.answer, self.act, self.wall = 0, (SHARE_TEXT, 0), lambda: None, 1.7e9
        self.after, self.fault, self.judged, self.lent = None, None, [], None
        self.home = os.path.join(self.common, "procmon")
        for part in ("sessions", "launchers", "watch"):
            os.makedirs(os.path.join(self.home, part))
        sessions = [{"session": one[1], "owner_pid": one[2], "owner_start": one[3], "owner_image": "x", "root": "",
                     "registered": 0} for one in {who, SHARE_GONE}]
        for record in sessions:
            tether.write_record(self.resolve_record(record["session"]), record)
        self.registry = {"blind": [], "launchers": [], "sessions": sessions}
        self.path, self.beat = os.path.join(self.home, "scan.json"), tether.derive_beat_path(self.home, who)
        self.rows = [{"winpid": pid, "win_ppid": 0, "msys_pid": None, "image": image, "start": 5}
                     for pid, image in ((os.getpid(), "python.exe"), (9, "x.exe"))]
        self.watch = {"owner": who, "record": self.resolve_record(who[1]), "home": self.home, "log": "",
                      "conf": None, "seen": {}, "gone": {}, "unread": None, "ended_total": 0, "used": 0,
                      "me": (os.getpid(), 5), "authority": {"own": who[2:], "session": None}}

    def resolve_record(self, session):
        """Where the registry keeps the record of `session`."""
        return os.path.join(self.home, "sessions", session + ".json")

    def read_clock(self):
        """The watcher's own clock, logged."""
        self.log.append("clock")
        return self.now

    def read_table(self):
        """The process table, logged: `after` once the shell has run, where that is set."""
        self.log.append("table")
        return self.after if self.after and "shell" in self.log else self.rows

    def read_again(self):
        """The table a tick reads for itself, logged, or `fault`."""
        self.log.append("again")
        if self.fault:
            raise self.fault
        return self.rows

    def read_text(self):
        """The shell's answer after `took` seconds, logged, or its refusal."""
        self.log.append("shell")
        self.now += self.took
        if isinstance(self.answer, Exception):
            raise self.answer
        return self.answer

    def run_sleep(self, seconds):
        """The sleep of the wait for a scanner: it moves the clock, and `act` is what happens meanwhile."""
        self.now += seconds
        self.act()
        time.sleep(0.001)

    def write_scan(self, **change):
        """`scan.json` as another watcher leaves it now, but for `change`."""
        tether.write_record(self.path, dict({"taken": self.wall + self.now, "starts": {os.getpid(): 5},
                                             "text": SHARE_TEXT, "kept": 0}, **change))

    def run_stubbed(self, act, *args):
        """`act(*args)` over the fixture's clock, table and shell."""
        clock = types.SimpleNamespace(time=lambda: self.wall + self.now, monotonic=lambda: self.now,
                                      sleep=self.run_sleep)
        with mock.patch.object(self.kit, "time", clock), mock.patch.multiple(
                owner, read_msys_text=self.read_text, read_process_table=self.read_table):
            return act(*args)

    def read_shared(self, used=0):
        """`(at, rows, scan, own)` for a watcher whose last scan was at `used`; `own` is None where it does
        not agree with the shells started."""
        del self.log[:]
        at, rows, scan, own = self.run_stubbed(self.kit.read_shared, dict(self.watch, used=used), SHARE_CONF,
                                               self.read_clock)
        return at, rows, scan, own if own == ("shell" in self.log) else None

    def build_share(self, taken, own=False, wait=0):
        """A `share` that waits, then hands out the scan `lent`, taken at `taken` on the fixture's clock."""
        self.lent = object()

        def read_lent(_watch, _conf, clock):
            """The clock is read after the wait, as `read_shared` does."""
            self.now += wait
            return (clock(), self.wall + taken), self.rows if own else None, self.lent, own
        return read_lent

    def run_tick(self, share, verdicts=SHARE_LEFT, at=None):
        """`(status, calls of read.table, why the leftover is counted)` of one tick at `at`."""
        self.now = at or self.now
        del self.log[:]
        code = self.run_stubbed(self.kit.run_tick, self.watch, types.SimpleNamespace(
            conf=lambda: SHARE_CONF, clock=self.read_clock, table=self.read_again, share=share,
            judge=lambda rows, conf, scan=None: self.judged.append(scan) or (verdicts, self.registry, {})))
        names = (tether.read_record(self.beat) or {}).get("unsure_names", [])
        return code, self.log.count("again"), [one["why"] for one in names]

    def run_built_tick(self):
        """`(shells started, blind lines, found, seen)` of one tick over the readers `build_readers` makes, with
        the Windows half stubbed: this process is read, and 9 refuses, so only a scan names its owner."""
        del self.log[:]
        read = self.kit.build_readers("", self.common)
        read.conf, read.clock = lambda: SHARE_CONF, self.read_clock
        with mock.patch.multiple(
                owner, read_window_pids=set, read_listener_pids=set, resolve_shell=lambda: ("", ""),
                read_windows_identity=lambda pid, start: (
                    "denied" if pid == 9 else "windows", "", self.home, (None, None, []))):
            self.run_stubbed(self.kit.run_tick, self.watch, read)
        beat = tether.read_record(self.beat)
        return self.log.count("shell"), beat["blind"], beat["found"], list(self.watch["seen"])


def run_refused_lock(*_args):
    """A lock that another process holds, or a share whose lock file does not open."""
    raise PermissionError("the lock is held, or its file does not open")


def scan_share_faults(kit, owners, tmp, job, only=None):
    """The safety cases of the shared scan that fail over `kit` and `owners`, copies of `tether.py` and of
    `owner.py`: each of them, or `only` one."""
    def build_left(**change):
        """A fixture with a scan another watcher left, taken a second ago but for `change`."""
        world = ShareFixture(tmp, kit)
        world.write_scan(**dict({"taken": world.wall + world.now - 1}, **change))
        return world

    def check_rescanned(**change):
        """Is the scan that `change` damages passed over for one of the watcher's own?"""
        return build_left().read_shared()[3] is False and build_left(**change).read_shared()[3] is True

    def check_keys():
        """Does an own scan leave a file of the four keys?"""
        world = ShareFixture(tmp, kit)
        return world.read_shared()[3] and sorted(tether.read_record(world.path)) == ["kept", "starts", "taken", "text"]

    def check_once():
        """Is a scan this watcher used already passed over?"""
        world = build_left()
        at, _rows, _scan, own = world.read_shared()
        return own is False and world.read_shared(used=at[1])[3] is True

    def check_half():
        """Is half a file passed over?"""
        world = build_left()
        with open(world.path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write('{"taken": 1')
        return world.read_shared()[3] is True

    def check_nested():
        """Is a file that raises no `ValueError` when it is read scanned over?"""
        world = ShareFixture(tmp, kit)
        with open(world.path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write('{"taken":' + "[" * 200000)
        try:
            return world.read_shared()[3] is True and "text" in tether.read_record(world.path)
        except RecursionError:
            return False

    def check_vouched():
        """Does `starts` leave out a pid reused during the scan, and one that only the second table has?"""
        world = ShareFixture(tmp, kit)
        world.after = [world.rows[0], dict(world.rows[1], start=6), dict(world.rows[1], winpid=10)]
        world.read_shared()
        return tether.read_record(world.path)["starts"] == {str(os.getpid()): 5}

    def check_startless():
        """Does a row whose start was refused, so that `starts` cannot hold it, take nothing from the scan?"""
        rows = [{"winpid": pid, "start": start} for pid, start in ((os.getpid(), 5), (9, None))]
        old = {"msys_pid": 77, "msys_ppid": 1, "sid": 7, "sid_alive": True, "sighup_ignored": True,
               "session": SA, "owner_pid": 4, "launchers": [], "count": 9, "task_file": None}
        with mock.patch.multiple(
                owners, read_process_table=lambda: rows, read_window_pids=set, read_listener_pids=set,
                resolve_shell=lambda: ("", ""),
                read_windows_identity=lambda pid, start: ("denied", "", "", (None, None, []))):
            got = owners.read_identities(rows, lambda: ({os.getpid(): 5}, {9: old}))[0][9]
        return [got[k] for k in ("session", "owner_pid", "msys_pid", "source")] == [None, None, None, "denied"]

    def check_resumed():
        """Is a scan that kept a row of an ended start left, and borrowed?"""
        world = ShareFixture(tmp, kit)
        world.answer = (SHARE_ROW % (4, 4) + SHARE_TEXT, 1)
        return (world.read_shared()[3], world.read_shared()[3]) == (True, False)

    def check_refused():
        """Does a refused scan make its watcher blind and leave no file?"""
        world = ShareFixture(tmp, kit)
        world.answer = owner.OwnerRefused("blind")
        _at, rows, scan, own = world.read_shared()
        try:
            scan()
        except owner.OwnerRefused:
            return rows is None and own is True and not os.path.exists(world.path)
        return False

    def run_waited(ends):
        """`(seconds waited, own, left)` behind a scanner in `job` that hangs, or that `ends` at once."""
        world = ShareFixture(tmp, kit)
        holder = run_gated(job, "import msvcrt, time; f = open(%r, 'ab'); msvcrt.locking(f.fileno(), "
                                "msvcrt.LK_NBLCK, 1); print(1, flush=True); time.sleep(60)"
                           % os.path.join(world.home, "scan.lock"), stdout=subprocess.PIPE)
        try:
            holder.stdout.readline()
            if ends:
                world.act = lambda: holder.poll() is None and (holder.kill(), holder.wait(30))
            own = world.read_shared()[3]
            return world.now - 1000, own, os.path.exists(world.path)
        finally:
            holder.kill()
            holder.communicate(timeout=30)

    def check_grace():
        """Neither clock alone makes a leftover of age."""
        return [1 in derive_tether_reads(((0, 0), {}), (at, {}), kit=kit)[0]
                for at in ((3, 3), (3, 2), (2, 3))] == [True, False, False]

    def check_reread():
        """Does the read right before an end take no shared scan?"""
        got = []

        def read_verdicts(_rows, _conf, scan=None):
            """A judgement that keeps the scan it was handed."""
            got.append(scan)
            return {}, {"blind": []}, {}
        with mock.patch.object(kit, "run_end", lambda targets, judge: judge()):
            kit.run_judged_end(types.SimpleNamespace(judge=read_verdicts, table=list), SHARE_CONF, {})
        return got == [None]

    def check_reused():
        """Is a row whose start the scan did not see unread?"""
        mine = [r for r in owner.read_process_table() if r["winpid"] == os.getpid()]
        return [owners.read_identities(mine, lambda: ({os.getpid(): mine[0]["start"] - back}, {}))[0]
                [os.getpid()]["source"] for back in (0, 1)] == ["windows", "unread"]

    wall = 1.7e9 + 1000
    cases = {
        "four keys only": check_keys, "one scan twice": check_once, "half a file": check_half,
        "a resumed scan": check_resumed, "a refused scan": check_refused, "each clock alone": check_grace,
        "the read before an end": check_reread, "a reused id": check_reused,
        "a deeply nested file": check_nested, "what a scan vouches for": check_vouched,
        "a row with no start": check_startless,
        "too old": lambda: check_rescanned(taken=wall - 41),
        "from the future": lambda: check_rescanned(taken=wall + 60),
        "a reader younger than the scan": lambda: check_rescanned(starts={os.getpid(): 4}),
        "no end line": lambda: check_rescanned(text=SHARE_ROW % (4, 4)),
        "rows no count vouches for": lambda: check_rescanned(text=SHARE_ROW % (4, 4) + SHARE_TEXT),
        "a hung scanner": lambda: run_waited(False) == (30, True, True),
        "a dead scanner": lambda: run_waited(True)[0] < 15}
    return [name for name in ([only] if only else cases) if not cases[name]()]


# Each guard of the shared scan as its line without it, by the case that then fails: `owner.py`'s two, then
# `tether.py`'s.
SHARE_OWNER_GUARDS = (
    ("a reused id", "starts.get(pid) != row", "False and row"),
    ("a row with no start", 'if starts is not None and row["start"] is None:', "if False:"))
SHARE_GUARDS = (
    ("a deeply nested file", "except Exception:  # a damaged file",
     "except (KeyError, TypeError, ValueError, AttributeError, owner.OwnerRefused):  # a damaged file"),
    ("what a scan vouches for", '    starts = {r["winpid"]: r["start"] for r in rows\n'
     '              if r["start"] is not None and after.get(r["winpid"]) == r["start"]}\n', "    starts = after\n"),
    ("one scan twice", "used < taken <=", "used <= taken <="),
    ("each clock alone", "all(b - a >= grace for a, b in zip(first, now))", "now[0] - first[0] >= grace"),
    ("each clock alone", "all(b - a >= grace for a, b in zip(first, now))", "now[1] - first[1] >= grace"),
    ("too old", "<= taken + limit", "<= taken + 1e9"),
    ("from the future", "taken <= time.time() <=", "taken and time.time() <="),
    ("a reader younger than the scan", " and starts.get(me[0]) == me[1]:", ":"),
    ("a resumed scan", '"kept": kept})', '"kept": 0})'),
    ("a hung scanner", "SCAN_WAIT_TICKS = 1.5", "SCAN_WAIT_TICKS = 9"),
    ("a dead scanner", "if got or held or time", "if got or time"),
    ("the read before an end", "read.judge(read.table(), conf)", "read.judge(read.table(), conf, 'shared')"),
    ("four keys only", '"text": text,', '"text": text, "env": 1,'))


def test_tether_shares_one_scan():
    """TOOL-aLeashedReaper-3 AC3: every safety case holds, and each guard taken out fails the case beside it."""
    if os.name != "nt":
        print("  SKIP test_tether_shares_one_scan (no scan is shared off Windows)")
        return
    job = build_kill_job()
    try:
        with build_scratch_dir() as tmp:
            whole = scan_share_faults(tether, owner, tmp, job)
            got = [scan_share_faults(build_tether_with(old, new), owner, tmp, job, case)
                   for case, old, new in SHARE_GUARDS]
            got += [scan_share_faults(tether, build_tether_with(old, new, "owner.py"), tmp, job, case)
                    for case, old, new in SHARE_OWNER_GUARDS]
    finally:
        owner.K32.CloseHandle(job)
    check("test_tether_shares_one_scan", (whole, got),
          ([], [[case] for case, _old, _new in SHARE_GUARDS + SHARE_OWNER_GUARDS]))


def scan_share_tick_faults(kit, tmp):
    """The cases of a tick over a shared scan that fail over `kit`, a copy of `tether.py`."""
    import msvcrt
    aged, young, got = ["report mode"], ["in its grace"], {}

    world = ShareFixture(tmp, kit)
    world.run_tick(run_refused_lock)
    got["no lock file"] = world.run_tick(world.build_share(1000), at=1040.0) == (None, 1, young)
    world = ShareFixture(tmp, kit)
    world.run_tick(world.build_share(970))
    got["no lock file, two graces on"] = world.run_tick(run_refused_lock, at=1080.0) == (None, 1, aged)

    # The scanner holds the lock through the first ten seconds of the first tick, then its scan is there.
    world = ShareFixture(tmp, kit)
    world.act = lambda: world.now == 1010 and world.write_scan(taken=world.wall + 1001)
    with mock.patch.object(msvcrt, "locking", run_refused_lock):
        seen = [world.run_tick(kit.read_shared)]
        for world.now in (1041.0, 1061.0):
            world.write_scan()
            seen.append(world.run_tick(kit.read_shared))
    got["a wait before a borrowed scan"] = seen == [(None, 1, young), (None, 1, young), (None, 1, aged)]

    world = ShareFixture(tmp, kit)
    world.took = 11
    seen = [world.run_tick(kit.read_shared)]
    os.unlink(world.path)
    world.took = 3
    seen.append(world.run_tick(kit.read_shared, at=1040.0))
    got["two own scans of different length"] = seen == [(None, 0, young), (None, 0, aged)]

    world = ShareFixture(tmp, kit)
    world.run_tick(None)
    got["nothing shared"] = world.watch["seen"] == {(9, 5): (SHARE_GONE, (1000.0, 1000.0))}

    world = ShareFixture(tmp, kit)
    at, rows, _scan, own = world.read_shared()
    seen = [(at[0], rows is world.rows, own, world.log[:])]
    at, rows, _scan, own = world.read_shared()
    seen.append((at[0], rows, own, world.log))
    got["the order of the reads"] = seen == [(1000.0, True, True, ["clock", "table", "shell", "table"]),
                                             (1000.0, None, False, ["clock"])]

    world = ShareFixture(tmp, kit)
    world.run_tick(world.build_share(1000), {})
    spent, seen = world.resolve_record(SGONE), []
    for at, own in ((1121.0, False), (1141.0, True)):
        world.run_tick(world.build_share(at, own), {}, at)
        seen.append(os.path.exists(spent))
    got["a prune on a borrowed scan"] = seen == [True, False]

    world, asked = ShareFixture(tmp, kit, SHARE_GONE), []
    world.run_tick(world.build_share(1000), {})
    held = os.path.exists(world.beat)

    def read_lent(*args):
        """A share that says it was asked."""
        asked.append(1)
        return world.build_share(1121)(*args)
    code = world.run_tick(read_lent, {}, 1121.0)[0]
    got["a last tick"] = (held, code, asked, os.path.exists(world.watch["record"]), os.path.exists(world.beat)) \
        == (True, 0, [], False, False)

    def run_broken_share(*_args):
        """A share that fails in a way nobody foresaw."""
        raise RuntimeError("x")
    world = ShareFixture(tmp, kit)
    try:
        seen = world.run_tick(run_broken_share), os.path.exists(world.beat), world.judged
    except RuntimeError:
        seen = "it left the tick"
    got["a share that raises"] = seen == ((None, 1, young), True, [None])

    # An owner is first seen gone, or the table first fails, after a wait of 30 s.
    for name, who in (("the watcher's owner ends in the wait", SHARE_GONE),
                      ("another owner ends in the wait", SHARE_LIVE)):
        world = ShareFixture(tmp, kit, who)
        world.run_tick(world.build_share(1000, wait=30), {})
        got[name] = world.watch["gone"] == {SHARE_GONE: 1030.0}
    world = ShareFixture(tmp, kit)
    world.fault = owner.OwnerRefused("no table")
    world.run_tick(world.build_share(1000, wait=30), {})
    got["the table fails after the wait"] = world.watch["unread"] == 1030.0
    world = ShareFixture(tmp, kit, SHARE_GONE)
    world.run_tick(world.build_share(1000), {})
    seen = [(world.run_tick(world.build_share(1100, wait=30), {}, 1100.0)[0], os.path.exists(world.beat))]
    seen.append((world.run_tick(run_refused_lock, {}, 1131.0)[0], os.path.exists(world.beat)))
    got["a wait past the bound"] = seen == [(None, True), (0, False)]

    seen = []
    for own in (False, True):
        world = ShareFixture(tmp, kit)
        world.run_tick(world.build_share(1000, own))
        seen.append(world.judged == [world.lent])
    got["the scan the judge is handed"] = seen == [True, True]

    # Its own scan, then the same one as another watcher would borrow it, then a refused one.
    world = ShareFixture(tmp, kit)
    world.answer = (SHARE_OWNED, 0)
    seen = [world.run_built_tick()]
    world.now, world.watch["used"] = 1005.0, 0
    seen.append(world.run_built_tick())
    world.now, world.answer = 1050.0, owner.OwnerRefused("no answer")
    seen.append(world.run_built_tick())
    got["the readers of a watcher"] = seen == [(1, [], 1, [(9, 5)]), (0, [], 1, [(9, 5)]),
                                               (1, ["git-bash: no answer"], None, [])]
    return {name for name, holds in got.items() if not holds}


# One line of the tick changed, by a case that then fails.
SHARE_TICK_GUARDS = (
    ("no lock file", "lent or ((read.clock(), time.time()),", "lent or ((read.clock(),) * 2,"),
    ("a wait before a borrowed scan", '    with open(os.path.join(watch["home"], "scan.lock"), "ab") as lock:\n',
     '    early = clock()\n    clock = lambda: early\n'
     '    with open(os.path.join(watch["home"], "scan.lock"), "ab") as lock:\n'),
    ("two own scans of different length", "    return at, rows, starts, listed\n",
     "    return (clock(), at[1]), rows, starts, listed\n"),
    ("a prune on a borrowed scan", " and one not in named and own:", " and one not in named:"),
    ("a last tick", 'if now - watch["gone"].get(who, now) < conf["bound"]:', "if True:"),
    ("a share that raises", "except Exception:  # no lock file", "except OSError:  # no lock file"),
    ("the watcher's owner ends in the wait", "setdefault(who, at[0])", "setdefault(who, now)"),
    ("another owner ends in the wait", "setdefault(one, at[0])", "setdefault(one, now)"),
    ("the table fails after the wait", 'at[0] if watch["unread"] is None', 'now if watch["unread"] is None'),
    ("a wait past the bound", 'elif now - watch["gone"].setdefault(who,', 'elif at[0] - watch["gone"].setdefault(who,'),
    ("the scan the judge is handed", "conf, scan)", "conf)"),
    ("the readers of a watcher", "read_identities(rows, scan)", "read_identities(rows)"),
    ("the readers of a watcher", 'share=read_shared if os.name == "nt" else None)', "share=None)"))


def test_tether_ticks_over_a_shared_scan():
    """TOOL-aLeashedReaper-3 AC4 and AC5: which two reads are a grace apart, which table a tick judges over,
    and that only a scan of the watcher's own prunes; each staged line fails the case beside it."""
    if os.name != "nt":
        print("  SKIP test_tether_ticks_over_a_shared_scan (no scan is shared off Windows)")
        return
    with build_scratch_dir() as tmp:
        whole = scan_share_tick_faults(tether, tmp)
        missed = [case for case, old, new in SHARE_TICK_GUARDS
                  if case not in scan_share_tick_faults(build_tether_with(old, new), tmp)]
    check("test_tether_ticks_over_a_shared_scan", (whole, missed), (set(), []))


def test_tether_status_names_every_state():
    """Unit 3 AC15: a fresh heartbeat alone answers 0, and no state prints the word that means nothing
    was wrong."""
    table = {1: {"start": 10}, 2: {"start": 20}}
    record = {"session": SA, "owner_pid": 1, "owner_start": 10, "registered": 0}
    beat = {"owner": "session:%s:1:10" % SA, "pid": 2, "start": 20, "at": 990, "tick": 20, "mode": "reap",
            "found": 0, "ended": 0, "kept": 0, "unsure": 0, "unsure_names": [], "ended_total": 0,
            "blind": [], "exiting": False}
    blind = dict(beat, blind=["git-bash: staged"], found=None)
    got, text = [], ""
    for beats in ([beat], [dict(beat, at=900)], [dict(beat, start=21)], [], [blind]):
        lines, code = tether.render_status({"sessions": [record], "launchers": [], "blind": []}, beats,
                                           table, 1000, 20)
        text += "\n".join(lines)
        got.append((code, re.findall("heartbeat ([a-z]+)", lines[0])))
    young = tether.render_status({"sessions": [dict(record, registered=950)], "launchers": [], "blind": []},
                                 [], table, 1000, 20)[1]
    check("test_tether_status_names_every_state",
          (got, young, "clean" in text.lower(), "git-bash: staged" in text, SA in text),
          ([(0, ["fresh"]), (1, ["stale"]), (1, ["stale"]), (1, ["missing"]), (1, ["blind"])], 0, False,
           True, True))


# ================================================================ the session hook (TOOL-aTetheredBrood-6)

HOOK_SESSION = "session-of-the-hook"
HOOK_FRAGMENTS = ("procmon-hook.fragment.json", "procmon-session.fragment.json")
HOOK_BEAT = {"owner": "session:x:1:1", "start": 1, "at": 0, "tick": 20, "mode": "report", "found": 0,
             "ended": 0, "kept": 0, "unsure": 0, "unsure_names": [], "ended_total": 0, "blind": [],
             "exiting": False}


class HookFixture:
    """A repository holding a copy of the hook, its two fragments, a conf from the template, and a
    `tether.py` and a `reap.py` that are stubs: the one writes a line to `calls`, the other prints nothing.
    `budgets` is the pair of `budget-ms` written over the shipped ones, a call's and a session start's."""

    def __init__(self, root, tether="open(sys.argv[0] + '.calls', 'a').write('x')", reap="pass",
                 declared=True, old="", new="", budgets=()):
        self.root, self.kit = root, os.path.join(root, "kit")
        self.home = os.path.join(root, ".git", "procmon")
        self.calls = os.path.join(self.kit, "tether.py.calls")
        self.stamp = os.path.join(root, ".git", "procmon-stamp")
        subprocess.run(["git", "init", "-q", root], capture_output=True, timeout=60,
                       env=derive_scrubbed_env())
        os.makedirs(self.kit)
        with open(os.path.join(HERE, "procmon-hook.js"), encoding="utf-8") as fh:
            hook = fh.read()
        if old and hook.count(old) != 1:
            raise AssertionError("procmon-hook.js holds %r %d times" % (old, hook.count(old)))
        self.write_file("procmon-hook.js", hook.replace(old, new) if old else hook)
        for at, name in enumerate(HOOK_FRAGMENTS):
            with open(os.path.join(HERE, name), encoding="utf-8") as fh:
                row = json.load(fh)
            if budgets:
                row["budget-ms"] = budgets[at]
            self.write_file(name, json.dumps(row))
        if tether is not None:
            self.write_file("tether.py", "import sys, time\n%s\n" % tether)
        self.write_file("reap.py", reap + "\n")
        with open(os.path.join(HERE, "process-monitor.template.conf"), encoding="utf-8") as fh:
            conf = fh.read()
        self.write_file("../.process-monitor.conf",
                        conf if declared else conf.replace("\nPROCMON_OWNER_", "\n# PROCMON_OWNER_"))

    def write_file(self, name, text, age=0):
        path = os.path.join(self.kit, *name.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        os.utime(path, (time.time() - age,) * 2)

    def write_beat(self, text, age=0):
        """A heartbeat, or none under None, beside a session record no younger than a minute."""
        self.write_file("../.git/procmon/sessions/%s.json" % HOOK_SESSION, "{}", 90)
        if text is not None:
            self.write_file("../.git/procmon/watch/%s.json" % HOOK_SESSION, text, age)

    def run_hook(self, event="PostToolUse", **env):
        """`(exit, stdout, calls of tether.py)` of one run off the throttle."""
        for path in (self.calls, self.stamp):
            if os.path.exists(path):
                os.unlink(path)
        return self.run_hook_here(event, **env)

    def run_hook_here(self, event="PostToolUse", **env):
        done = subprocess.run(
            [shutil.which("node"), os.path.join(self.kit, "procmon-hook.js")], cwd=self.root, timeout=170,
            input=json.dumps({"hook_event_name": event, "session_id": HOOK_SESSION}).encode("utf-8"),
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=self.derive_env(**env))
        calls = os.path.getsize(self.calls) if os.path.exists(self.calls) else 0
        return done.returncode, done.stdout.decode("utf-8", "replace"), calls

    def derive_env(self, **env):
        return derive_scrubbed_env(**{"CLAUDE_PROJECT_DIR": self.root, "PROCMON_PYTHON": sys.executable,
                                      **env})


def build_beat(names=0, **keys):
    """A heartbeat's text: a watcher alive as this process, with `names` unsure processes named."""
    listed = [{"winpid": 4000 + n, "start": 1, "image": "tail.exe", "owner": "",
               "why": "an older live call could own it"} for n in range(names)]
    return json.dumps(dict(HOOK_BEAT, pid=os.getpid(), unsure=names, unsure_names=listed, **keys))


def test_hook_names_every_heartbeat_state():
    """Unit 6 AC3: each of the six states is one line naming itself, three of them start a watcher
    again, and a young session is silent."""
    gone = subprocess.Popen([sys.executable, "-c", "pass"])
    gone.wait(60)  # its handle is held, so no other process takes the number
    dead = dict(json.loads(build_beat()), pid=gone.pid)
    rows = (("no watcher for this session", None, 0), ("is unreadable", build_beat()[:40], 0),
            ("is off, by PROCMON_OWNER_MODE", build_beat(mode="off", found=None), 0),
            ("is stale, its heartbeat 8", build_beat(), 80),
            ("is stale, its heartbeat", json.dumps(dead), 0),
            ("BLIND, so nothing was counted or ended: one, two",
             build_beat(blind=["one", "two"], found=None, ended=None, kept=None), 0))
    got = []
    for told, beat, age in rows:
        with build_scratch_dir() as tmp:
            fixture = HookFixture(os.path.join(tmp, "r"))
            fixture.write_beat(beat, age)
            code, out, calls = fixture.run_hook()
        got.append((code, out.count("\n"), told in out, out.endswith("; started again\n"), calls,
                    bool(re.search(r"\bclean\b", out))))
    with build_scratch_dir() as tmp:
        fixture = HookFixture(os.path.join(tmp, "r"))
        fixture.write_beat(None)
        os.utime(os.path.join(fixture.home, "sessions", HOOK_SESSION + ".json"))
        young = fixture.run_hook()
    lost, seen = (0, 1, True, True, 1, False), (0, 1, True, False, 0, False)
    check("test_hook_names_every_heartbeat_state", (got, young),
          ([lost, lost, seen, lost, lost, seen], (0, "", 0)))


def test_hook_and_watcher_read_a_heartbeat_alike():
    """Unit 10 AC1 to AC3: a beat of each mode of `tether.MODES` and null, 0 s or 80 s old at a tick of
    20, of a live or an exited pid, read by the hook and by `check_watch_held` of a younger watcher. The
    hook reads stale exactly where the watcher does not hold, and an off beat off only while young; the
    younger watcher then takes the slot of the old live one."""
    gone = subprocess.Popen([sys.executable, "-c", "pass"])
    gone.wait(60)  # its handle is held, so no other process takes the number
    who, start, got, want = ("launcher", "bar", 1, 1), 5000, [], []
    with build_scratch_dir() as tmp:
        fixture = HookFixture(os.path.join(tmp, "r"))
        for mode in tether.MODES + (None,):
            for age in (0, 80):
                for pid in (os.getpid(), gone.pid):
                    unread = {"blind": ["conf: unread"], "found": None, "ended": None,
                              "kept": None} if mode is None else {}
                    beat = dict(json.loads(build_beat(**unread)), mode=mode, pid=pid, start=start,
                                at=time.time() - age, owner=tether.render_owner(who))
                    fixture.write_beat(json.dumps(beat), age)
                    _code, out, calls = fixture.run_hook()
                    hook = "off" if "cleanup is off" in out else "stale" if "is stale" in out else "fresh"
                    table = {pid: {"winpid": pid, "start": start}} if pid == os.getpid() else {}
                    held = tether.check_watch_held(beat, table, (os.getpid(), start + 1), who)
                    got.append((mode, age, pid == gone.pid, hook, out.endswith("; started again\n"), calls,
                                held))
                    young = age == 0 and pid != gone.pid
                    told = ("off" if age == 0 else "stale") if mode == "off" else "fresh" if young else "stale"
                    want.append((mode, age, pid == gone.pid, told, told == "stale", int(told == "stale"), young))
        home = os.path.join(tmp, "home")
        os.makedirs(os.path.join(home, "watch"))
        path = tether.derive_beat_path(home, who)
        old = dict(HOOK_BEAT, pid=os.getpid(), start=start, at=time.time() - 80)
        tether.write_record(path, dict(old, owner=tether.render_owner(who)))
        me = (os.getpid(), start + 1)
        taken = tether.write_heartbeat({"owner": who, "home": home, "me": me},
                                       dict(old, start=me[1], at=time.time()),
                                       {me[0]: {"winpid": me[0], "start": start}})
        mine = tether.read_record(path)["start"]
    check("test_hook_and_watcher_read_a_heartbeat_alike", (len(got), got, taken, mine),
          (4 * len(tether.MODES + (None,)), want, True, me[1]))


def test_hook_counts_and_silence():
    """Unit 6 AC4 and AC5: every unsure process is named or in the number left, figures that do not add
    up are said so, zeros are silent, and a null figure is not a zero."""
    with build_scratch_dir() as tmp:
        fixture, out = HookFixture(os.path.join(tmp, "r")), {}
        for tag, beat in (("five", build_beat(3, found=5, ended=1, kept=1, ended_total=7)),
                          ("many", build_beat(12, found=12)),
                          ("sum", build_beat(3, found=6, ended=1, kept=1)),
                          ("names", build_beat(0, found=1).replace('"unsure": 0', '"unsure": 1')),
                          ("past", build_beat(0, ended_total=2)), ("none", build_beat()),
                          ("null", build_beat(found=None))):
            fixture.write_beat(beat)
            code, text, calls = fixture.run_hook()
            out[tag] = [code, calls] + text.splitlines()
    say = "process-monitor: "
    named = ["  unsure %d tail.exe: an older live call could own it" % n for n in range(4000, 4012)]
    check("test_hook_counts_and_silence",
          (out["five"], out["many"][:-1], "4 more are left" in out["many"][-1],
           out["many"][-1].endswith("/kit/tether.py status"), [len(out[t]) for t in ("sum", "names")],
           ["do not add up" in out[t][2] for t in ("sum", "names")], out["past"][2:], out["none"],
           (out["null"][:2], len(out["null"]), "is unreadable" in out["null"][2])),
          ([0, 0, say + "found 5 = ended 1 + kept 1 + unsure 3 (ended since the watcher started: 7, mode "
            "report)"] + named[:3],
           [0, 0, say + "found 12 = ended 0 + kept 0 + unsure 12 (ended since the watcher started: 0, mode "
            "report)"] + named[:8], True, True, [3, 3], [True, True],
           [say + "found 0 = ended 0 + kept 0 + unsure 0 (ended since the watcher started: 2, mode report)"],
           [0, 0], ([0, 1], 3, True)))


def read_job_total(job):
    """How many processes were ever in `job`."""
    import ctypes
    got = (ctypes.c_ulong * 12)()
    owner.K32.QueryInformationJobObject(ctypes.c_void_p(job), 1, got, 48, None)
    return got[9]


def test_hook_throttled_path_starts_nothing():
    """Unit 6 AC2: on the throttle the job counts node alone and nothing is printed; off it, with no
    python at all, the missing watcher is said."""
    with build_scratch_dir() as tmp:
        fixture = HookFixture(os.path.join(tmp, "r"))
        fixture.write_beat(None)
        bare = {"PROCMON_PYTHON": os.path.join(tmp, "no-such-python"), "PATH": ""}
        total = 1
        fixture.write_file("../.git/procmon-stamp", "")
        if os.name == "nt":
            import ctypes
            job = build_kill_job()
            try:
                # Suspended and with no console, so the job counts node from its start and no console host.
                proc = subprocess.Popen([shutil.which("node"), os.path.join(fixture.kit, "procmon-hook.js")],
                                        cwd=tmp, env=fixture.derive_env(**bare), stdin=subprocess.PIPE,
                                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, creationflags=0xC)
                owner.K32.AssignProcessToJobObject(job, int(proc._handle))
                ctypes.WinDLL("ntdll").NtResumeProcess(ctypes.c_void_p(int(proc._handle)))
                payload = json.dumps({"hook_event_name": "PostToolUse", "session_id": HOOK_SESSION})
                out = proc.communicate(payload.encode("utf-8"), timeout=60)[0]
                throttled, total = (proc.returncode, out.decode("utf-8", "replace"), 0), read_job_total(job)
            finally:
                owner.K32.CloseHandle(job)
        else:
            throttled = fixture.run_hook_here(**bare)
        os.utime(fixture.stamp, (time.time() - 3600,) * 2)
        code, text, _calls = fixture.run_hook_here(**bare)
    check("test_hook_throttled_path_starts_nothing",
          (throttled, total, code, [line for line in text.splitlines() if "no watcher for this" in line]),
          ((0, "", 0), 1, 0, ["process-monitor: no watcher for this session, so what it leaves behind is "
                              "not cleaned up; starting it again failed: python did not start (ENOENT)"]))


def test_hook_halves_are_independent():
    """Unit 6 AC6: a `tether.py` that exits 1, hangs or is absent is one line at SessionStart, the census
    half prints all the same, and the other way round; every exit is 0. The hang runs under a bound of 2 s
    in a copy, since the shipped bound alone would cost a ninth of this suite's ceiling (PINNED)."""
    row, boom = "print('ORPHAN x')", "raise SystemExit('boom')"
    flagged = "process-monitor: 1 process(es) past the declared ceiling and still running:"
    got = []
    for tether_py, bound in (("sys.exit('tether: REFUSED: staged')", ""), ("time.sleep(60)", "2000"),
                             (None, "")):
        with build_scratch_dir() as tmp:
            fixture = HookFixture(os.path.join(tmp, "r"), tether_py, row, new="TETHER_BOUND_MS = " + bound,
                                  old="TETHER_BOUND_MS = 20000" if bound else "")
            fixture.write_beat(None)
            started = time.monotonic()
            code, out, _calls = fixture.run_hook("SessionStart")
            got.append((code, [line.split("failed: ")[-1] for line in out.splitlines()[:2]],
                        time.monotonic() - started < 25))
    with build_scratch_dir() as tmp:
        fixture = HookFixture(os.path.join(tmp, "r"), reap=boom)
        fixture.write_beat(build_beat(0, found=1, kept=1))
        code, out, calls = fixture.run_hook("SessionStart")
        got.append((code, calls, [line[:30] for line in out.splitlines() if line.startswith("process-")]))
    with build_scratch_dir() as tmp:
        # A throw of the owner half itself is one line, and the census half runs after it.
        fixture = HookFixture(os.path.join(tmp, "r"), reap=row, old="  const conf = fs.readFileSync(",
                              new="  const conf = undefined.x(")
        code, out, _calls = fixture.run_hook()
        got.append((code, out.splitlines()[:2]))
    check("test_hook_halves_are_independent", got,
          [(0, ["tether: REFUSED: staged", flagged], True), (0, ["no answer within 2 s", flagged], True),
           (0, ["there is no tether.py beside this hook", flagged], True),
           (0, 1, ["process-monitor: found 1 = end", "process-monitor: could NOT run"]),
           (0, ["process-monitor: the owner half could NOT run — TypeError", flagged])])


def test_hook_ends_inside_its_budget():
    """TOOL-aSparedStart-3 AC1 to AC5: a census, then a `tether.py`, that hangs is one line naming the bound
    it had, inside the budget of the event's own fragment, and the stamp is left, so the next call starts
    nothing. The budgets here are small ones; the hung-census arm of the adopter's suite runs the shipped."""
    hang = "import sys, time\nopen(sys.argv[0] + '.calls', 'a').write('x')\ntime.sleep(60)"
    cut = "process-monitor: could NOT run — the census did not answer within"
    call, session = 5000, 7000

    def run_timed(fixture, event="PostToolUse"):
        """Exit, whether it ended inside the budget, the lines less the seconds a cut-off one names, and
        those seconds."""
        started = time.monotonic()
        code, out, _calls = fixture.run_hook(event)
        inside = time.monotonic() - started < (session if event == "SessionStart" else call) / 1000
        bounds = [float(n) for n in re.findall(r"within ([0-9.]+) s$", out, re.M)]
        return code, inside, re.sub(r"within [0-9.]+ s$", "within", out, flags=re.M).splitlines(), bounds

    def measure_starts(fixture):
        """How often the reap.py stub was started."""
        path = os.path.join(fixture.kit, "reap.py.calls")
        return os.path.getsize(path) if os.path.exists(path) else 0

    with build_scratch_dir() as tmp:
        fixture = HookFixture(os.path.join(tmp, "r"), reap=hang, budgets=(call, session))
        fixture.write_beat(build_beat())
        code, inside, lines, bounds = run_timed(fixture)
        census = (code, inside, lines, [1 <= n < 3 for n in bounds], os.path.exists(fixture.stamp),
                  fixture.run_hook_here()[:2], measure_starts(fixture))
        fixture.write_beat(build_beat())
        code, inside, lines, bounds = run_timed(fixture, "SessionStart")
        start = (code, inside, lines, [3 < n < 5 for n in bounds], measure_starts(fixture))
    with build_scratch_dir() as tmp:
        fixture = HookFixture(os.path.join(tmp, "r"), hang.split("\n", 1)[1], hang, budgets=(call, session))
        fixture.write_beat(None)
        code, inside, lines, bounds = run_timed(fixture)
        owner_half = (code, inside, [line.split("up; ")[-1] for line in lines], [1 <= n < 3 for n in bounds],
                      os.path.exists(fixture.stamp), fixture.run_hook_here()[1:], measure_starts(fixture))
    with build_scratch_dir() as tmp:
        fixture, read, shipped = HookFixture(os.path.join(tmp, "r")), [], []
        for name in HOOK_FRAGMENTS:
            with open(os.path.join(HERE, name), encoding="utf-8") as fh:
                shipped.append(json.load(fh)["budget-ms"])
        asked = "const h = require(process.argv[1]); console.log(h.readBudgetMs(false), h.readBudgetMs(true))"
        for broken in (None, "", "{"):
            if broken == "":
                os.unlink(os.path.join(fixture.kit, HOOK_FRAGMENTS[1]))
            elif broken:
                fixture.write_file(HOOK_FRAGMENTS[1], broken)
            told = subprocess.run([shutil.which("node"), "-e", asked, os.path.join(fixture.kit, "procmon-hook.js")],
                                  capture_output=True, text=True, encoding="utf-8", timeout=60).stdout
            read.append([int(n) for n in told.split()])
    check("test_hook_ends_inside_its_budget", (census, start, owner_half, read),
          ((0, True, [cut], [True], True, (0, ""), 1), (0, True, [cut], [True], 2),
           (0, True, ["starting it again failed: no answer within",
                      "process-monitor: could NOT run — no time was left to start the census"], [True], True,
            ("", 1), 0), [shipped, [10000, 10000], [10000, 10000]]))


def test_hook_undeclared_starts_nothing():
    """Unit 6 AC7: with no owner key in the conf it is one line at SessionStart, nothing later, no call
    and no registry. With no valid session id, nothing is registered either, and that is said."""
    with build_scratch_dir() as tmp:
        fixture = HookFixture(os.path.join(tmp, "r"), declared=False)
        code, out, calls = fixture.run_hook("SessionStart")
        later = fixture.run_hook()
        made = os.path.exists(fixture.home)
    check("test_hook_undeclared_starts_nothing",
          (code, out.count("\n"), "the owner cleanup is undeclared" in out, calls, later, made),
          (0, 1, True, 0, (0, "", 0), False))


def test_unattributable_counts_what_it_says():
    """Unit 6 AC8: every row in no closure with no live parent, whatever its command line."""
    rows = [build_row(20, 1, "/usr/bin/tail -f x"),               # parentless, with a command line
            build_row(21, 1, None),                               # parentless, with none
            build_row(22, 20, "/usr/bin/sleep 5", age=500.0),     # its parent is younger than it
            build_row(23, 20, "/usr/bin/cat", age=50.0),          # under a live parent out of scope
            build_row(24, 1, "/c/projects/gov/x/bash.exe")]       # a parentless declared root
    held = scope.derive_scope(rows, ROOTS)[1]
    check("test_unattributable_counts_what_it_says", (held["in_scope"], held["unattributable"]), (1, 3))


if __name__ == "__main__":
    sys.exit(main())
