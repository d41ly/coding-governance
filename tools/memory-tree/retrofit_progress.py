#!/usr/bin/env python3
"""retrofit_progress.py -- the retrofit's progress, one line per ledger population: its count when seeded, its
count now and its drain over the period (TOOL-dLinkedLibrary-10).

    python <prefix>/memory-tree/retrofit_progress.py [--days <n>]
    python <prefix>/memory-tree/retrofit_progress.py --fixture --plant <case> [--days <n>]
    python <prefix>/memory-tree/retrofit_progress.py --selftest

It prints one TAB-separated line per registration `legacy_ledger.read_registrations` returns,
`<population> <state> <seeded> <now> <drained>`, and exits 0; it prints nothing where none is registered.
The state is the home's, `absent`, `unarmed` or `armed`, by `read_home_state`, and `-` stands for each count
an absent or unarmed population cannot have. `seeded` sums the rows of the home's blob at the commit that
added it, `now` the rows of the working file, and `drained` is, over each key of the home's blob at the
period start, that count less the key's count now where positive, a key gone now counting whole. The period
start is HEAD's newest first-parent commit at least `--days` days old, `RETROFIT_PERIOD_DAYS` by default;
where it holds no blob of the home, the seed blob stands in. A home written and not yet committed reads its
seeded count as its count now and its drain as 0.

A blob is a ledger blob only where its first line is `render_header` of its registration, the test
`check_home_readable` applies; any other blob is pre-ledger, an older grammar or field set, and is never
parsed. An armed home whose seed blob is pre-ledger prints `regrammared`, its seeded count `-` and its drain
`-` unless the period start holds a ledger blob of it. A pre-ledger period-start blob reads as no blob there.

Exit 2 on a refusal, one stderr line: registrations that do not read, a git read that fails, or a malformed
row in the working home or a ledger blob, naming the home.

A `site` key whose path a rename since the base blob's commit moved is read under the path now, through the
ledger factory's own re-key (TOOL-dLinkedLibrary-52 S53), so a renamed file's rows are no drain.

WHAT IT DOES NOT CHECK. A home renamed without a rename carry reads its seed from the new path's first add.
A key of another kind renamed inside the period counts as drained. A widened key raises `now` and is never
read as a drain.
A regrammared home's first blob in the ledger grammar is not sought, so its seeded count is never shown.
"""
from __future__ import annotations

import argparse
import contextlib
import functools
import io
import json
import os
import pathlib
import posixpath
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True

KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import legacy_ledger as LL  # noqa: E402  the ledger factory, this kit's copy
from tree_lib import read_adding_commits, read_blobs_at, read_git_output  # noqa: E402  the history readers
import atexit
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

SAY = "retrofit_progress"
SELFTEST_LEG = "retrofit progress selftest"
RETROFIT_PERIOD_DAYS = 30  # the window test.seed measures an adopter's drain load over (retrofit record, [seed])
DAY_S = 86400
LEDGER_TAIL = ("sha", "disposition")


def parse_ledger_blob(reg, text, where):
    """-> the rows of a ledger blob, or None for a pre-ledger one or none: a blob is a ledger blob only where
    its first line is `render_header(reg)`. A malformed row is ValueError naming `where`."""
    if text is None or text.split("\n", 1)[0].rstrip("\r") != LL.render_header(reg):
        return None
    at = tuple(i for i, f in enumerate(reg.fields) if f in reg.verbatim)
    rows, bad = LL._parse_rows(text.split("\n"), len(reg.fields), LEDGER_TAIL, at)
    if bad:
        raise ValueError("%s: %s" % (where, LL.render_malformed(bad[0])))
    return rows


def read_period_start(root, days):
    """HEAD's newest first-parent commit at least `days` days old, or None where it has none."""
    cutoff = int(time.time()) - days * DAY_S
    out = read_git_output(root, ("rev-list", "-1", "--first-parent", "--before=@%d" % cutoff, "HEAD"))
    return out.decode("utf-8", "replace").strip() or None


@functools.lru_cache(maxsize=None)
def read_renames_at(root, sha):
    """`legacy_ledger.read_renames(root, sha)`, read once per base commit however many homes it serves."""
    return tuple(LL.read_renames(root, sha))


def derive_drained(root, reg, base, sha, now):
    """Over each key of `base`, the rows at `sha`, its count less the key's count in `now` where positive, a key
    gone counting whole, after each path a rename since `sha` moved is re-keyed to the path now, by the ledger
    factory's own carry (TOOL-dLinkedLibrary-52 S53), so a renamed file's rows are no drain."""
    if reg.key == "site":   # the one key kind the factory re-keys, so no other pays the diff
        base, _applied = LL._derive_rekeyed_rows(reg, base, read_renames_at(root, sha))
    return sum(max(count - now.get(key, (0,))[0], 0) for key, (count, *_rest) in base.items())


def derive_progress(root, days):
    """-> `(population, state, seeded, now, drained)` per registration, each count an int or "-"."""
    regs = LL.read_registrations(root)
    states = {r.home: LL.read_home_state(pathlib.Path(root, r.home)) for r in regs}
    armed = [r for r in regs if states[r.home] == "armed"]
    now = {}
    for r in armed:
        rows, bad = LL.read_ledger(root, r)
        if bad:
            raise ValueError("%s: %s" % (r.home, LL.render_malformed(bad[0])))
        now[r.home] = rows
    seeds, period = {}, None
    if armed:
        dirs = {}
        for r in armed:
            dirs.setdefault(posixpath.dirname(r.home), []).append(r.home)
        for d, homes in sorted(dirs.items()):  # one adding-commit read per parent directory
            seeds.update(read_adding_commits(root, ":(glob)%s*" % (d + "/" if d else ""), homes))
        period = read_period_start(root, days)
    blobs = read_blobs_at(root, [(seeds[r.home], r.home) for r in armed if r.home in seeds]
                          + [(period, r.home) for r in armed if period])
    out = []
    for r in regs:
        if states[r.home] != "armed":
            out.append((r.population, states[r.home], "-", "-", "-"))
            continue
        rows = now[r.home]
        count = sum(n for n, *_rest in rows.values())
        if r.home not in seeds:
            out.append((r.population, "armed", count, count, 0))
            continue
        sha = seeds[r.home]
        seed = parse_ledger_blob(r, blobs.get((sha, r.home)), "%s at %s" % (r.home, sha[:12]))
        start = parse_ledger_blob(r, blobs.get((period, r.home)), "%s at %s" % (r.home, period[:12])) if period else None
        base, at = (start, period) if start is not None else (seed, sha)
        drained = derive_drained(root, r, base, at, rows) if base is not None else "-"
        if seed is None:
            out.append((r.population, "regrammared", "-", count, drained))
        else:
            out.append((r.population, "armed", sum(n for n, *_rest in seed.values()), count, drained))
    return out


def run_progress(root, days):
    """Print `derive_progress`'s lines at `root`; -> 0, or 2 with one stderr line on a refusal."""
    try:
        lines = derive_progress(root, days)
    except (OSError, ValueError) as exc:
        print("%s: %s" % (SAY, (str(exc).splitlines() or [type(exc).__name__])[0]), file=sys.stderr)
        return 2
    for line in lines:
        print("\t".join(str(x) for x in line))
    return 0


# ------------------------------------------------------------------------------------------- the fixture
FIXTURE_ENV = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
FIX_SHA = "a" * 12
FIX_HEADER_A = "# ledger · pf · key key a · direction shrink-only · drain key"   # `pf`'s header under fields `a`


def render_table(population, fields=("name",), key="key"):
    """One `[[ledger]]` table, its home `pop/<population>.txt`."""
    table = {"population": population, "seed": [], "key": key, "fields": list(fields), "drain": "key",
             "direction": "shrink-only", "home": "pop/%s.txt" % population, "leg": "fixture leg"}
    return "[[ledger]]\n" + "".join("%s = %s\n" % (k, json.dumps(v)) for k, v in table.items()) + "\n"


def render_ledger(population, rows, fields=("name",), key="key"):
    """A ledger file under its registration's header, one `<key> <count> <sha> seeded` row per `(key, count)`."""
    reg = LL.Registration(population, (), key, tuple(fields), "key", "shrink-only", "", "")
    body = ["\t".join([*key, str(n), FIX_SHA, "seeded"]) for key, n in rows]
    return "\n".join([LL.render_header(reg), *body]) + "\n"


# Each plant: its tables, its commits as `(days back, {home: text})` in order, and its working files.
PLANTS = {
    "two-populations": (
        [render_table("pa"), render_table("pb")],
        [(40, {"pop/pa.txt": render_ledger("pa", [(("k",), 5), (("j",), 4)])}),
         (31, {"pop/pa.txt": render_ledger("pa", [(("k",), 4), (("j",), 3)])})],
        {"pop/pa.txt": render_ledger("pa", [(("k",), 3), (("j",), 2)])}),
    "unarmed": (
        [render_table("pu")],
        [(0, {"pop/pu.txt": render_ledger("pu", []) + LL.UNARMED_LEAD + "exit 1 · " + FIX_SHA + "\n"})],
        {}),
    "uncommitted": (
        [render_table("pc")], [], {"pop/pc.txt": render_ledger("pc", [(("k",), 2), (("j",), 1)])}),
    "malformed": (
        [render_table("pm")], [], {"pop/pm.txt": render_ledger("pm", []) + "k\t0\t%s\tseeded\n" % FIX_SHA}),
    "regrammared": (
        [render_table("pr")],
        [(40, {"pop/pr.txt": "a\t3\ta reason\n"}),
         (20, {"pop/pr.txt": render_ledger("pr", [(("a",), 6)])})],
        {"pop/pr.txt": render_ledger("pr", [(("a",), 4)])}),
    "changed-fields": (
        [render_table("pf", ("a", "b"))],
        [(40, {"pop/pf.txt": "%s\na\t3\t%s\tseeded\n" % (FIX_HEADER_A, FIX_SHA)}),
         (20, {"pop/pf.txt": render_ledger("pf", [(("x", "y"), 5)], ("a", "b"))})],
        {"pop/pf.txt": render_ledger("pf", [(("x", "y"), 4)], ("a", "b"))}),
    # TOOL-dLinkedLibrary-52 AC25: a file holding three rows renamed inside the period, its rows carried
    "rename": (
        [render_table("pn", ("path", "name"), "site")],
        [(40, {"src/a.py": "x = 1\n", "pop/pn.txt": render_ledger(
            "pn", [(("src/a.py", n), 1) for n in ("x", "y", "z")], ("path", "name"), "site")}),
         (10, {"src/a.py": None, "src/b.py": "x = 1\n", "pop/pn.txt": render_ledger(
             "pn", [(("src/b.py", n), 1) for n in ("x", "y", "z")], ("path", "name"), "site")})],
        {}),
}
# What each plant prints, PINNED (section 4 "The fixture plants"): `(plant, days) -> (exit, stdout lines,
# stderr needles)`.
WANTS = {
    ("two-populations", 30): (0, ["pa\tarmed\t9\t5\t2", "pb\tabsent\t-\t-\t-"], []),
    ("two-populations", 45): (0, ["pa\tarmed\t9\t5\t4", "pb\tabsent\t-\t-\t-"], []),
    ("unarmed", 30): (0, ["pu\tunarmed\t-\t-\t-"], []),
    ("uncommitted", 30): (0, ["pc\tarmed\t3\t3\t0"], []),
    ("malformed", 30): (2, [], ["pop/pm.txt", "the count is not a positive integer"]),
    ("regrammared", 30): (0, ["pr\tregrammared\t-\t4\t-"], []),
    ("regrammared", 15): (0, ["pr\tregrammared\t-\t4\t2"], []),
    ("changed-fields", 30): (0, ["pf\tregrammared\t-\t4\t-"], []),
    ("changed-fields", 15): (0, ["pf\tregrammared\t-\t4\t1"], []),
    ("rename", 30): (0, ["pn\tarmed\t3\t3\t0"], []),
}


def run_git_in(top, *args, days_back=0):
    """One git call in a fixture repository, its commit dated `days_back` days ago; RuntimeError on failure."""
    env = dict(FIXTURE_ENV)
    stamp = "%d +0000" % (int(time.time()) - days_back * DAY_S)
    env.update(GIT_AUTHOR_DATE=stamp, GIT_COMMITTER_DATE=stamp)
    p = subprocess.run(["git", "-C", str(top), *args], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=env, stdin=subprocess.DEVNULL)
    if p.returncode != 0:
        raise RuntimeError("git %s: %s" % (" ".join(args), (p.stderr or p.stdout).strip()))
    return p.stdout


def write_files(top, files):
    """Write each `{path: text}` under `top`, bytes as given, a None text removing the path."""
    for rel, text in files.items():
        p = pathlib.Path(top, rel)
        if text is None:
            p.unlink()
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))


def build_plant(top, case):
    """The plant's scratch repository at `top`: `kit/kit.toml` holding its tables, committed with its first
    commit, or alone now where it has none, then each later commit, then its working files."""
    tables, commits, working = PLANTS[case]
    pathlib.Path(top).mkdir(parents=True)
    run_git_in(top, "init", "-q", "-b", "main")
    for k, v in (("user.email", "fixture@example.invalid"), ("user.name", "fixture"), ("core.autocrlf", "false"),
                 ("commit.gpgsign", "false"), ("core.hooksPath", ".no-hooks")):
        run_git_in(top, "config", k, v)
    write_files(top, {"kit/kit.toml": 'id = "fix"\n\n' + "".join(tables)})
    for n, (days_back, files) in enumerate(commits or [(0, {})]):
        write_files(top, files)
        run_git_in(top, "add", "-A")
        run_git_in(top, "commit", "-q", "--no-verify", "-m", "plant %d" % n, days_back=days_back)
    write_files(top, working)
    return top


def run_fixture(case, days):
    """Build one plant in the owned temp root and print its lines at `days`; -> the derivation's exit."""
    scratch = tempfile.mkdtemp(prefix="rp")
    try:
        return run_progress(build_plant(pathlib.Path(scratch, case), case), days)
    finally:
        remove_tree(scratch)


def run_selftest():
    """Every plant against its PINNED lines, each built once; -> 0 when every check held, else 1."""
    failed, checks = [], 0
    scratch = tempfile.mkdtemp(prefix="rp")
    try:
        for case in PLANTS:
            try:
                top = build_plant(pathlib.Path(scratch, case), case)
            except (OSError, RuntimeError) as exc:
                failed.append(case)
                print("FAIL · %s · the plant did not build: %s" % (case, exc))
                continue
            for (plant, days), (want_rc, want_out, needles) in WANTS.items():
                if plant != case:
                    continue
                checks += 1
                out, err = io.StringIO(), io.StringIO()
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    rc = run_progress(top, days)
                got_err = err.getvalue().splitlines()
                ok = (rc == want_rc and out.getvalue().splitlines() == want_out
                      and (not needles or (len(got_err) == 1 and all(n in got_err[0] for n in needles))))
                print("%s · %s · --days %d · exit %d, expected %d" % ("PASS" if ok else "FAIL", case, days, rc, want_rc))
                if not ok:
                    failed.append("%s --days %d" % (case, days))
                    print("".join("    | %s\n" % ln for ln in (out.getvalue() + err.getvalue()).splitlines()), end="")
    finally:
        remove_tree(scratch)
    print("%s · %s · %d plants, %d checks, %d failed" % (SELFTEST_LEG, "FAIL" if failed else "PASS", len(PLANTS),
                                                         checks, len(failed)))
    return 1 if failed or not checks else 0


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="retrofit_progress.py", allow_abbrev=False,
                                 description="the retrofit's progress per ledger population")
    ap.add_argument("--days", type=int, default=RETROFIT_PERIOD_DAYS, help="the period, in days")
    ap.add_argument("--fixture", action="store_true", help="run one plant, with --plant")
    ap.add_argument("--plant", choices=list(PLANTS))
    ap.add_argument("--selftest", action="store_true", help="every plant against its pinned lines")
    a = ap.parse_args(argv)
    if a.days < 1 or bool(a.fixture) != bool(a.plant) or (a.selftest and (a.fixture or a.days != RETROFIT_PERIOD_DAYS)):
        ap.print_usage(sys.stderr)
        print("%s: --days is a positive integer; --fixture takes --plant; --selftest takes neither" % SAY,
              file=sys.stderr)
        return 2
    if a.selftest or a.fixture:
        init_owned_tempdir()
        return run_selftest() if a.selftest else run_fixture(a.plant, a.days)
    try:
        root = read_git_output(os.getcwd(), ("rev-parse", "--show-toplevel")).decode("utf-8", "replace").strip()
    except OSError as exc:
        print("%s: %s" % (SAY, exc), file=sys.stderr)
        return 2
    return run_progress(root, a.days)


if __name__ == "__main__":
    raise SystemExit(main())
