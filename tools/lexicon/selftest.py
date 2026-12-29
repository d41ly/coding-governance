#!/usr/bin/env python3
"""selftest.py — red and green fixtures for every predicate this kit ships.

    python <prefix>/lexicon/selftest.py

EVERY ARM ASSERTS A MESSAGE OR AN EFFECT, never an exit code alone. An exit code tells you the run
failed; it does not tell you it failed FOR THE REASON THE ARM EXISTS TO PROVE, and a fixture that
reds for an unrelated parse error while the arm scores a pass is the fixture-passes-by-finding-
nothing class this tree has a record about.

Each case runs the kit AS INSTALLED: the kit directory is copied into a throwaway git repo and the
engine runs there. That is not ceremony — the waiver registries live in the kit directory, so an
in-place run would read THIS repo's waivers while grading a fixture corpus, and the waiver arms
would be judging the wrong file.
"""

import contextlib
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path
import atexit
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


# This suite's scratch lands in an owned root, swept if a kill leaves it (TOOL-dQuietDisk-9 S3).
init_owned_tempdir()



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
    check_suite_grant(os.path.basename(sys.argv[0]), "the lexicon selftest leg")
    os.environ.pop("CLAUDECODE", None)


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
# TOOL-aSparedSpawn-9 S1: the fixtures' identity and line endings, once for every git this file
# runs, in place of two to four `git config` processes per fixture repository.
os.environ.update(GIT_AUTHOR_NAME="lexicon selftest", GIT_AUTHOR_EMAIL="selftest@example.invalid",
                  GIT_COMMITTER_NAME="lexicon selftest", GIT_COMMITTER_EMAIL="selftest@example.invalid",
                  GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="core.autocrlf", GIT_CONFIG_VALUE_0="false")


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


def resolve_bash() -> str:
    """The bash that shares THIS filesystem, by absolute path — never the bare name `bash`.

    On a Windows host the loader resolves a bare `bash` from System32 BEFORE PATH, and what sits
    there is the WSL launcher: with no distribution behind it every arm reds on "no installed
    distributions", and with one it runs a bash that sees `/mnt/c/` rather than this tree. So the
    one `resolve_bash_py` block above (TOOL-dWitnessedBar-26) runs each candidate against this file
    by its absolute forward-slashed path — starting is not evidence, since a WSL bash starts fine.
    Nothing accepted, or an override that cannot see the tree, is exit 2 naming the refusal, never a
    fall-through to the bare name, which is the defect itself made silent.
    """
    found, _tried, refusal = scan_bash(os.path.abspath(__file__).replace("\\", "/"))
    if found:
        return found
    print(f"lexicon selftest: {refusal}", file=sys.stderr)
    raise SystemExit(2)


BASH = resolve_bash()



KIT = Path(__file__).resolve().parent
# TOOL-aRepatriatedFork-46: every fixture names this kit by the NAME its directory has in this install.
KIT_NAME = KIT.name
FAILURES: list[str] = []
PASSES = 0


# =================================================================================================
# THE CROSS-SURFACE ARM — every graded name, both verbs, one verdict.
#
# THE CLOSING REVIEW'S ONE STRUCTURAL FINDING, and it is worth more than the seventeen fixes under
# it: this kit's SUPPLY surface (`--suggest`, the scaffolder, the rendered Skill) was tested against
# SCRATCH declarations while its DEMAND surface (`--check`) was tested against the real tree. Every
# blocker and three of four highs lived in that gap. Three of them were one defect wearing three
# faces — the advisor gating P1 on a `vocab` flag the grader does not read (B2), routing on the raw
# argument while the grader routes on the stem (M1), and testing the surface AFTER routing had
# rewritten the cell key (H3) — and no arm anywhere could see any of them, because no arm ever asked
# the two verbs about ONE name.
#
# WHAT IT ASSERTS, over EVERY name an armed cell grades and not merely over the offenders:
#
#   1. VERDICT. `--suggest` says `OK` for a name exactly when the grader finds no offence in it —
#      no offence being (no convention violation in its cell) AND (not a P1 verb offender, where
#      the cell's surface is the one P1 grades) AND (not a P2 suffix offender, likewise).
#   2. CELL. Where the answer names the cell it answered in, that cell is the one the grader routed
#      the name into — selector and all. A `file` cell is asked with the PATH, which is what an
#      author holds and what forces the stemming and the routing to happen in the right order.
#
# THE POPULATION IS EVERY GRADED NAME, DELIBERATELY. Over offenders alone the arm goes blind on a
# clean cell, which is precisely the population a routing bug hides in — the routed cell that
# disagrees today may hold nothing that offends today. It also gives the arm a live population on a
# green tree, so `0 disagreements` is a measurement rather than an empty set.
#
# IT RUNS AS A SUBPROCESS AGAINST A ROOT so it can be pointed at a kit copy `run_case` has PATCHED.
# The break has to be staged inside the engine — no fixture corpus can reach an ordering defect —
# and two engines cannot be imported into one interpreter, because `lexicon.py` reaches its siblings
# through `sys.path`.
# =================================================================================================


def read_surface_disagreements(root):
    """`(verdict_rows, cell_rows, asked, cell_assertions)` for one repo root.

    Imports the engine from `root/<prefix>/lexicon`, so the caller chooses WHICH engine is graded.
    Nothing here prints and nothing here decides; the `--agree` block below is the only reporter.
    """
    import contextlib as _ctx
    import io as _sio
    import re as _re
    root = Path(root).resolve()
    kit = root / PFX / KIT_NAME
    sys.path.insert(0, str(kit))
    import lexicon as _lex

    conf = _lex.load_conf(root / _lex.CONF_NAME)
    declared = {e: (p, m) for e, p, m in _lex.langs(conf)}
    measured = _lex.measure_pass(root, kit, conf, declared,
                                 _lex.canon.build_clusters(conf.get("CANON") or {}))
    cells = conf.get("CELLS") or {}

    # THE GRADER'S OFFENCES, keyed on `(ext, surface, name)` so a predicate reaches only the surface
    # it actually grades. `PREDICATE_SURFACES` is read rather than restated, for the reason
    # `run_suggest` reads it: a second copy of that mapping is a second answer waiting to disagree.
    offence = set()
    for kind in _lex.KINDS:
        surf = _lex.PREDICATE_SURFACES[kind]
        for o in measured["offenders"][kind]:
            offence.add((_lex.ext_of(o.path), surf, o.text))
    for cell, row in measured["cells"].items():
        if not row["graded"] or row["convention"] == "dark":
            continue
        ext, surf, _k, _l = _lex.parse_cell_key(cell)
        for _p, _l2, nm, _v, _m in row["verdicts"]:
            offence.add((ext, surf, nm))

    asks = []
    for cell, row in measured["cells"].items():
        if not row["graded"] or row["convention"] == "dark":
            continue
        ext, surf, _k, _l = _lex.parse_cell_key(cell)
        parent = f"{ext}.{surf}"
        # `--as` ADDRESSES THE PARENT and refuses a selector, so a selector'd row is asked through
        # its parent — which is exactly the ask an author makes and exactly where the routing has to
        # agree. A parent the declaration does not carry, or carries `dark`, has no answerable ask.
        if parent not in cells or cells[parent][0] == "dark":
            continue
        for path, _l2, nm in row["names"]:
            asks.append((path if surf == "file" else nm, parent, cell,
                         (ext, surf, nm) in offence))

    verdict_rows, cell_rows, seen, assertions = [], [], set(), 0
    for asked_name, parent, grader_cell, is_offence in asks:
        if (asked_name, parent) in seen:
            continue
        seen.add((asked_name, parent))
        buf = _sio.StringIO()
        with _ctx.redirect_stdout(buf):
            _lex.run_suggest(root, asked_name, parent)
        out = buf.getvalue()
        # `OK — ` AT THE HEAD OF A LINE IS THE SUPPLY VERB'S ONLY GREEN SHAPE. Asserted on the line
        # head rather than as a substring: the notes this verb appends can carry the word.
        said_ok = any(ln.startswith("OK — ") for ln in out.splitlines())
        if said_ok == is_offence:
            verdict_rows.append((asked_name, parent,
                                 "grader:offence" if is_offence else "grader:clean",
                                 (out.strip().splitlines() or ["<silent>"])[-1]))
        m = _re.search(r"cell `([^`]+)`", out)
        if m:
            assertions += 1
            if m.group(1) != grader_cell:
                cell_rows.append((asked_name, parent, grader_cell, m.group(1)))
    return verdict_rows, cell_rows, len(seen), assertions


if len(sys.argv) > 2 and sys.argv[1] == "--agree":
    # NOT A USER-FACING MODE. It exists so the arm can be pointed at a PATCHED kit copy; the suite
    # itself is still `python <prefix>/lexicon/selftest.py` with no arguments.
    _v, _c, _asked, _assertions = read_surface_disagreements(sys.argv[2])
    print(f"AGREE asked={_asked} cell_assertions={_assertions} "
          f"verdict_bad={len(_v)} cell_bad={len(_c)}")
    for _r in _v[:15]:
        print("  VERDICT " + " | ".join(str(x) for x in _r))
    for _r in _c[:15]:
        print("  CELL " + " | ".join(str(x) for x in _r))
    raise SystemExit(1 if (_v or _c) else 0)

BASE_CONF = """\
BANNED_SUFFIXES="Manager Helper Util"
LANGS="py:python-ast:parser conf::dark"
VERB_OFFENDER_PIN="0"
SUFFIX_OFFENDER_PIN="0"
ratified="2026-08-16 node d"

VERBS:
  build   create a new value and return it — NOT `create`
  load    read from a store into memory — NOT `fetch`
  add     append to an existing collection — NOT `push`
"""


#: BASE_CONF plus the CELLS block `--suggest --as` needs, and SEPARATE FROM IT on purpose
#: (TOOL-aSurfacedLexicon-8). A `CELLS` block arms the convention predicate over the fixture corpus,
#: so folding these rows into `BASE_CONF` would re-grade the hundred-odd arms that use it for
#: `--check` and change what they measure. `--suggest` returns before the corpus walk, so nothing
#: here is ever walked.
#:
#: The `vocab` rows span five conventions because the shape table below asks each name for the cell
#: whose convention it ALREADY satisfies — which is what keeps every expected answer in that table
#: byte-identical to what it was before `--as` existed, while additionally proving each answer is
#: legal in the cell it was asked for.
SUGGEST_CONF = BASE_CONF.replace(
    'LANGS="py:python-ast:parser conf::dark"',
    'LANGS="py:python-ast:parser js:js-regex:probe md::dark sh:shell-tokens:parser conf::dark"'
).replace(
    "  add     append to an existing collection — NOT `push`",
    "  cmd     a subcommand entry point one level down — NOT `command`\n"
    "  add     append to an existing collection — NOT `push`"
) + """
CELLS:
  py.function  snake  vocab
  js.function  camel  vocab
  js.type      pascal  vocab
  py.constant  screaming  vocab
  md.file      kebab  vocab
  py.type      pascal
  py.file      snake
  sh.file      dark
  py.function+prefix:cmd_  camel  vocab
  py.function+decorator:route  snake
  py.function+prefix:Fetch  pascal
  py.function+prefix:FETCH  screaming
  sh.function  kebab
"""


def check(label: str, cond: bool, detail: str = "") -> None:
    global PASSES
    if cond:
        PASSES += 1
    else:
        FAILURES.append(f"{label}{(' — ' + detail) if detail else ''}")


def run_case(files: dict, conf: str | None, waivers: dict | None = None, args: tuple = (),
             patch: tuple | None = None, drop: tuple = ()):
    """Build a throwaway repo, run the engine in it, return (exit_code, output).

    `patch` is `(old, new)` applied to the COPIED `lexicon.py` before the run, and it exists for the
    two arms no fixture corpus can reach: a default-OFF promotion constant, whose refusing half must
    be observed at THIS unit's landing rather than at the order that flips it, and a mechanism that
    can only be broken from inside the engine. It edits the copy in the throwaway repo and never
    this tree. The replacement is ASSERTED to have happened — a `patch` whose `old` is not present
    would leave the arm running unmodified code and scoring a pass, which is the arm-that-cannot-
    fail class every staged break in this file exists to avoid.

    `drop` names kit files to DELETE from the copy, and it exists for the guards whose failing case
    is an ABSENT subject rather than a wrong one. Like `patch`, the deletion is ASSERTED: naming a
    file that is not there would leave the arm grading an untouched kit and scoring a pass.
    """
    with build_scratch_dir() as td:
        root = Path(td)
        shutil.copytree(KIT, root / PFX / KIT_NAME,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        if patch is not None:
            # A 3-tuple names the kit FILE to patch; a 2-tuple keeps the original `lexicon.py`
            # default byte for byte. The scaffold's S7 guard reads a sibling module, so the staged
            # break that proves it has to land in that file rather than in the engine.
            _rel, _old, _new = patch if len(patch) == 3 else ("lexicon.py", patch[0], patch[1])
            _engine = root / PFX / KIT_NAME / _rel
            _src = _engine.read_text(encoding="utf-8")
            if _old not in _src:
                raise SystemExit(f"selftest: patch target not found in {_rel}: {_old!r}")
            _engine.write_text(_src.replace(_old, _new), encoding="utf-8", newline="\n")
        for name in drop:
            _victim = root / PFX / KIT_NAME / name
            if not _victim.is_file():
                raise SystemExit(f"selftest: drop target not present in the kit copy: {name}")
            _victim.unlink()
        for name in ("lexicon-verb-waivers.txt", "lexicon-suffix-waivers.txt"):
            (root / PFX / KIT_NAME / name).unlink(missing_ok=True)
        for name, body in (waivers or {}).items():
            (root / PFX / KIT_NAME / name).write_text(body, encoding="utf-8")
        for rel, body in files.items():
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(body, encoding="utf-8")
        if conf is not None:
            (root / ".lexicon.conf").write_text(conf, encoding="utf-8")
        subprocess.run(["git", "init", "-q", "--template="], cwd=root, check=True)
        # Stage ONLY the fixture files. The kit is copied in so that its waiver registries and its
        # imports resolve the way an installed kit's do, but it is left UNTRACKED on purpose: the
        # corpus is `git ls-files`, so a tracked kit would put its own sources into the population
        # every arm is grading. The first cut staged `-A` and every case failed on the kit's own
        # identifiers — a fixture measuring itself rather than its fixture.
        subprocess.run(["git", "add", "--", *files, *([".lexicon.conf"] if conf is not None else [])],
                       cwd=root, check=True, capture_output=True)
        r = subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/lexicon.py", *args], cwd=root,
                           capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr


# ---- P1: the verb predicate ---------------------------------------------------------------------
code, out = run_case({"core/a.py": "def build_index():\n    pass\n"}, BASE_CONF)
check("P1 green: a declared verb passes", code == 0, out)
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
import os  # noqa: E402 — read once, for the probe flag alone
if os.environ.get("FOREIGN_PREFIX_PROBE") == "1":
    print("foreign-prefix-probe: stopped after 1 arm")
    print("FAIL (1 assertions)" if FAILURES else "PASS (1 assertions)")
    sys.exit(1 if FAILURES else 0)

code, out = run_case({"core/a.py": "def frobnicate_index():\n    pass\n"}, BASE_CONF)
check("P1 red: an undeclared leading token reds", code != 0 and "P1 verb" in out, out)
check("P1 red names the file", "core/a.py" in out, out)
check("P1 red names the identifier", "frobnicate_index" in out, out)
check("P1 red names the offending token", "'frobnicate'" in out, out)

# ---- HOME-GRADED (TOOL-dHomeGraded-1 S2) --------------------------------------------------------
# The same offender, claimed by a receipt `engine` row at gov's bytes, is gov's to grade and leaves
# the corpus; the receipt itself sits in the deployer's state dir, whose `json` LANGS never declares.
# Then the row records other bytes than the file holds, and the offender is graded again. One line,
# no newline: the fixture writes text mode, and a line end would move the blob's bytes per platform.
import hashlib  # noqa: E402 — the blob id a receipt row records
import json  # noqa: E402

_kit_src = "def frobnicate_index(): pass"
_kit_oid = hashlib.sha1(f"blob {len(_kit_src)}\0{_kit_src}".encode()).hexdigest()
for _label, _oid, _red in (("at gov's bytes leaves the corpus", _kit_oid, False),
                           ("recording other bytes is graded", "0" * 40, True)):
    code, out = run_case({"core/a.py": _kit_src, "core/b.py": "def build_index(): pass",
                          ".governance/install.json": json.dumps({"files": [
                              {"path": "core/a.py", "role": "engine", "oid": _oid, "gov_oid": _oid}]})},
                         BASE_CONF)
    check(f"home-graded: a receipt engine row {_label}",
          (code != 0, "frobnicate_index" in out, "UNDECLARED EXTENSIONS" in out) == (_red, _red, False), out)

# ---- P2: the banned-suffix predicate ------------------------------------------------------------
code, out = run_case({"core/a.py": "def build_x():\n    pass\n\n\nclass ThingManager:\n    pass\n"}, BASE_CONF)
check("P2 red: a type DEFINITION ending in a banned suffix reds", code != 0 and "ThingManager" in out, out)

# The bare case, which used to be EXEMPT via a `name != suf` guard — the purest instance of "a type
# nobody scoped" was the one the predicate let through.
code, out = run_case({"core/a.py": "def build_x():\n    pass\n\n\nclass Manager:\n    pass\n"}, BASE_CONF)
check("P2 red: a type named EXACTLY the banned suffix reds", code != 0 and "P2 suffix" in out, out)

# The F-A3 arm: a blanket ban breaks on contact with imported names and parameters. P2 is scoped to
# DEFINITION sites only, so neither of these is an offender.
code, out = run_case(
    {"core/a.py": "from elsewhere import ThingManager\n\n\ndef build_x(widget_manager, other: ThingManager):\n"
                  "    return ThingManager\n"},
    BASE_CONF)
check("P2 green: an IMPORTED type and a parameter carrying the suffix do not red", code == 0, out)

# ---- --offenders: the SIGNATURE the merge bar grades this leg with (TOOL-dDerivedDocket-23 S3) ---
#
# ONE KEY PER OFFENDER AND NOTHING ELSE. The bar's red attribution compares two trees' offender SETS,
# so the mode is graded on the three ways a set goes wrong: a key carrying a line number, which moves
# when an unrelated definition lands above it and reads as a new offender on every branch; a cut,
# which hides a new offender behind a fixed one; and a duplicate collapsing, which hides the second
# of two identical offenders. Each arm below would fail against exactly one of those.
OFF_FILES = {
    "core/a.py": "def frobnicate_a():\n    pass\n\n\ndef frobnicate_a():\n    pass\n\n\n"
                 "class ThingManager:\n    pass\n",
    "core/b.py": "def build_b():\n    pass\n\n\ndef zap_b():\n    pass\n",
}
OFF_WANT = ["core/a.py\tsuffix\tThingManager", "core/a.py\tverb\tfrobnicate_a",
            "core/a.py\tverb\tfrobnicate_a#2", "core/b.py\tverb\tzap_b"]
code, out = run_case(OFF_FILES, BASE_CONF, args=("--offenders",))
check("--offenders prints exactly the known offender set, a repeat carrying its ordinal",
      out.splitlines() == OFF_WANT, out)
dcode, _dout = run_case(OFF_FILES, BASE_CONF)
check("--offenders exits as the default mode does over the same tree", code == dcode == 1,
      f"--offenders {code}, default {dcode}")
_shifted = dict(OFF_FILES)
_shifted["core/a.py"] = "def build_z():\n    pass\n\n\n" + OFF_FILES["core/a.py"]
_shifted["core/c.py"] = "def build_c():\n    pass\n"
code, out = run_case(_shifted, BASE_CONF, args=("--offenders",))
check("--offenders keys do not move when an unrelated definition and file land above them",
      out.splitlines() == OFF_WANT, out)
code, out = run_case({"core/m.py": "".join(f"def zap_{k}():\n    pass\n\n\n" for k in range(45))},
                     BASE_CONF, args=("--offenders",))
check("--offenders cuts nothing: 45 offenders print 45 keys, where --list cuts its re-list at 40",
      len(out.splitlines()) == 45 and "more" not in out, f"{len(out.splitlines())} line(s)")

# ---- the self-containment refusal, which replaces the deleted P3 ---------------------------------
#
# IT GRADES THE KIT'S OWN DIRECTORY, never the fixture corpus, so these arms point it at a directory
# they build rather than at a `run_case` repo. That parameterised walk root is the whole reason the
# empty-population arm below can be STAGED at all: a predicate that can only read its own installed
# directory has a liveness arm nobody can run, which is the unfalsifiable shape one level up.
#
# THE FIRST IN-PROCESS IMPORT IN THIS FILE, so the path insert lives here. Every arm above runs the
# engine as a SUBPROCESS, which needs no path at all.
sys.path.insert(0, str(KIT))
import lexicon as _lex  # noqa: E402


def build_kit_copy(dest, edits=None):
    """A copy of the INSTALLED kit under `dest`, with `edits` appended to the named modules."""
    shutil.copytree(KIT, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    for name, extra in (edits or {}).items():
        f = dest / name
        f.write_text(f.read_text(encoding="utf-8") + extra, encoding="utf-8", newline="\n")
    return dest


# GREEN, over the kit as installed. This is the control: without it every red arm below could be
# passing because the predicate reds on everything.
_probs, _mods, _imps = _lex.check_self_containment()
check("self-containment: the installed kit is silent", not _probs, str(_probs[:2]))
check("self-containment: ...over a NON-EMPTY population, or the green above means nothing",
      _mods >= 2 and _imps >= 2, f"{_mods} module(s), {_imps} import(s)")

# RED — a foreign import. `map_lib` is the real one this rule exists to forbid: `subtokens.py` is a
# PORT of a `codebase-map` function precisely so this import never has to exist.
with build_scratch_dir() as _td:
    _kit = build_kit_copy(Path(_td) / KIT_NAME, {"scaffold_lexicon.py": "\nimport map_lib\n"})
    _probs, _mods, _imps = _lex.check_self_containment(_kit)
    _hit = [x for x in _probs if "NOT SELF-CONTAINED" in x]
    check("self-containment: a foreign import REDS", len(_hit) == 1, str(_probs))
    check("self-containment: ...and the refusal names the file, the line and the target",
          bool(_hit) and "scaffold_lexicon.py" in _hit[0] and "map_lib" in _hit[0]
          and any(c.isdigit() for c in _hit[0].split("scaffold_lexicon.py:")[-1][:4]), str(_hit))

# THE DEDUPE, and it is a real shape rather than a hypothetical: `_python_defs` emits BOTH `map_lib`
# and `map_lib._STOPWORDS` for this statement, so an undeduped refusal names one import twice.
with build_scratch_dir() as _td:
    _kit = build_kit_copy(Path(_td) / KIT_NAME,
                          {"scaffold_lexicon.py": "\nfrom map_lib import _STOPWORDS\n"})
    _probs, _, _ = _lex.check_self_containment(_kit)
    check("self-containment: `from x import y` reds ONCE, not once per emitted target",
          len([x for x in _probs if "NOT SELF-CONTAINED" in x]) == 1, str(_probs))

# A RELATIVE import cannot leave the directory, so it is not judged. Without this arm the predicate
# could red every `from . import x` in an adopter's kit and no fixture would say so.
with build_scratch_dir() as _td:
    _kit = build_kit_copy(Path(_td) / KIT_NAME,
                          {"scaffold_lexicon.py": "\nfrom . import canon\nimport subprocess\n"})
    _probs, _, _ = _lex.check_self_containment(_kit)
    check("self-containment: a RELATIVE import and a stdlib import are both silent",
          not [x for x in _probs if "NOT SELF-CONTAINED" in x], str(_probs))

# THE LIVENESS ARM. Zero offenders over zero imports is exactly the clean green a broken probe
# prints, which is what the deleted `P3 NOT ARMED` refusal was bought to keep distinguishable. Both
# empty shapes are staged: no modules at all, and modules that yield no imports.
with build_scratch_dir() as _td:
    _empty = Path(_td) / "nothing"
    _empty.mkdir()
    _probs, _mods, _imps = _lex.check_self_containment(_empty)
    check("self-containment: a directory with NO modules REDS as DEAD PROBE",
          any("DEAD PROBE" in x for x in _probs) and _mods == 0 and _imps == 0, str(_probs))
    _quiet = Path(_td) / "importless"
    _quiet.mkdir()
    (_quiet / "a.py").write_text("def build_x():\n    pass\n", encoding="utf-8", newline="\n")
    _probs, _mods, _imps = _lex.check_self_containment(_quiet)
    check("self-containment: modules that yield NO imports RED too, and the refusal counts them",
          any("DEAD PROBE" in x for x in _probs) and _mods == 1 and _imps == 0, str(_probs))

# THE MODE, `--self-containment <kit-dir>` (TOOL-dFurnishedOrders-46 S19): it grades the directory it is
# HANDED, so the foreign import below sits in a scratch kit and never in this one. It runs outside any
# repository. THIS DOES NOT CHECK what `OPTIONAL_SIBLINGS` admits beside a kit that is not the lexicon's.
with build_scratch_dir() as _td:
    def run_containment(*args):
        """The mode run on `args` outside any repository, as (exit status, stdout then stderr)."""
        _p = subprocess.run([sys.executable, "-B", str(KIT / "lexicon.py"), "--self-containment", *args], cwd=_td,
                            capture_output=True, text=True, encoding="utf-8", timeout=120)
        return _p.returncode, _p.stdout + _p.stderr
    code, out = run_containment(str(KIT))
    check("self-containment mode: the kit's own directory exits 0, its last line counting what it judged",
          code == 0 and " 0 module(s)" not in out and " 0 import(s)" not in out
          and "import(s) judged" in out.splitlines()[-1], out)
    code, out = run_containment(str(build_kit_copy(Path(_td) / KIT_NAME, {"scaffold_lexicon.py": "\nimport map_lib\n"})))
    check("self-containment mode: a scratch kit's foreign import exits 1, naming its file and module",
          code == 1 and "scaffold_lexicon.py" in out and "map_lib" in out and "import(s) judged" in out.splitlines()[-1], out)
    _empty = Path(_td) / "nothing"
    _empty.mkdir()
    code, out = run_containment(str(_empty))
    check("self-containment mode: an empty directory exits 1 on a DEAD PROBE", code == 1 and "DEAD PROBE" in out, out)
    for _args in ((), (str(_empty / "absent"),)):
        code, out = run_containment(*_args)
        check("self-containment mode: no directory exits 2 on the usage, which names the mode",
              code == 2 and "usage:" in out and "--self-containment <kit-dir>" in out, out)

# END TO END, and through BOTH modes. The refusal sits above the `measure_mode` return so `--check`
# and `--measure` see the same thing; this file's own history has three refusals that landed on the
# wrong side of it, each armed and unreachable from one mode.
with build_scratch_dir() as _td:
    _r = Path(_td)
    build_kit_copy(_r / PFX / KIT_NAME, {"scaffold_lexicon.py": "\nimport map_lib\n"})
    (_r / "core").mkdir(parents=True, exist_ok=True)
    (_r / "core" / "a.py").write_text("def build_index():\n    pass\n", encoding="utf-8", newline="\n")
    (_r / ".lexicon.conf").write_text(BASE_CONF, encoding="utf-8", newline="\n")
    subprocess.run(["git", "init", "-q", "--template="], cwd=_r, check=True)
    subprocess.run(["git", "add", "--", "core/a.py", ".lexicon.conf"], cwd=_r, check=True,
                   capture_output=True)
    _both = {}
    for _mode in ("--check", "--measure"):
        _got = subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/lexicon.py", _mode], cwd=_r,
                              capture_output=True, text=True)
        _both[_mode] = (_got.returncode, _got.stdout + _got.stderr)
    for _mode, (_rc, _o) in _both.items():
        check(f"self-containment: {_mode} exits 1 on a foreign import in the installed kit",
              _rc == 1, f"rc={_rc} {_o[-300:]}")
        check(f"self-containment: ...and {_mode} names the file and the target",
              "scaffold_lexicon.py" in _o and "map_lib" in _o, _o[-300:])

# ...and the population is REPORTED on a green run, so the absence of a refusal is a measurement.
# A printed zero would still be a green, which is why the arm above reds on an empty population.
code, out = run_case({"core/a.py": "def build_index():\n    pass\n"}, BASE_CONF)
check("self-containment: a green run prints the population it judged",
      code == 0 and "self-contained — judged" in out and "module(s)" in out, out)

# THE TWO EXTRACTOR PROPERTIES THE REFUSAL RESTS ON. Both were pinned by the deleted P3 case table
# and neither is testable from the fixture side: `_python_defs` must emit the imported NAME as well
# as its package (which is what the dedupe above exists to handle) and must keep a relative import's
# leading dots (which is how the walk tells relative from bare).
_frm = _lex._python_defs("from pkg.shared_core import helper\n")[2]
check("extract: `from a.b import c` yields a target naming c, not just a.b",
      any(t.endswith("helper") for t, _ln in _frm), f"{_frm}")
_rel = _lex._python_defs("from . import helper\n")[2]
check("extract: a relative `from . import x` keeps its level as leading dots",
      any(t.startswith(".") for t, _ln in _rel), f"{_rel}")

# ---- S6 / AC4: the DEAD PROBE arm ---------------------------------------------------------------
# A declared parser/probe language whose definition population is EMPTY, against a corpus that
# CONTAINS that extension. This is HYGIENE rule 5 applied to this gate: a check must not select an
# empty population, and this is the arm the corpus-side vacuity failure trips.
code, out = run_case({"core/a.py": "X = 1\nY = 2\n"}, BASE_CONF)
check("DEAD PROBE: a declared language with no definitions reds", code != 0, out)
check("DEAD PROBE: it says DEAD PROBE", "DEAD PROBE" in out, out)

# ---- S4: the undeclared-extension refusal -------------------------------------------------------
code, out = run_case({"core/a.py": "def build_x():\n    pass\n", "notes.md": "# hi\n"}, BASE_CONF)
check("undeclared extension reds by name", code != 0 and "md" in out, out)
check("undeclared extension says UNDECLARED", "UNDECLARED EXTENSIONS" in out, out)

# ---- S8 / AC8: waivers key on matched TEXT ------------------------------------------------------
code, out = run_case({"core/a.py": "def frobnicate_index():\n    pass\n"}, BASE_CONF,
                     {"lexicon-verb-waivers.txt": "frobnicate_index  deliberate, see the spec\n"})
check("a waiver on the matched TEXT silences its offender", code == 0, out)

# The whole reason for text keying: the install-prefix gate's old waiver registry keyed on <path>:<line>, so any edit
# ABOVE a waived line unpins it and reds a merge that touched nothing the waiver guards.
code, out = run_case({"core/a.py": "# a new comment line added above\n# and another\ndef frobnicate_index():\n    pass\n"},
                     BASE_CONF, {"lexicon-verb-waivers.txt": "frobnicate_index  deliberate, see the spec\n"})
check("an edit ABOVE a waived occurrence does NOT unpin it", code == 0, out)

code, out = run_case({"core/a.py": "def build_index():\n    pass\n"}, BASE_CONF,
                     {"lexicon-verb-waivers.txt": "frobnicate_index  the offender is long gone\n"})
check("a waiver whose hit is gone reds as STALE", code != 0 and "STALE WAIVERS" in out, out)

# ---- the opt-in arm -----------------------------------------------------------------------------
code, out = run_case({"core/a.py": "def whatever_x():\n    pass\n"}, None)
check("no conf: the kit is inert and green (opt-in)", code == 0 and "NOT ADOPTED" in out, out)

# ---- AC6: the case-style arm --------------------------------------------------------------------
sys.path.insert(0, str(KIT))
from subtokens import leading_verb  # noqa: E402

for name in ("addTask", "add_task", "AddTask", "add-task"):
    check(f"case style {name} yields 'add'", leading_verb(name) == "add", leading_verb(name))
check("an identifier with no word characters is UNGRADEABLE, not an offender", leading_verb("__") == "")

# ---- AC5: a frozen SENTINEL per shipped pattern set ----------------------------------------------
# The kit-side vacuity arm. The corpus-side one (DEAD PROBE, above) is defeated by an empty corpus,
# so each shipped regex set is run against a frozen fixture that MUST yield a non-zero count. A
# pattern set that goes inert fails HERE rather than passing green over a real repo forever.
import lexicon as lex  # noqa: E402

SENTINELS = {
    "js-regex": (
        "export function buildThing(a) { return a }\n"
        "const loadThing = async (x) => x\n"
        "export class ThingManager {}\n"
        "import fs from 'node:fs'\n"
        "const p = require('node:path')\n"
    ),
}
check("every shipped pattern set has a sentinel",
      set(SENTINELS) == set(lex.PATTERN_SETS), f"{set(lex.PATTERN_SETS) ^ set(SENTINELS)}")
for pset, src in SENTINELS.items():
    funcs, types_, imports = lex._probe_defs(src, pset)
    check(f"sentinel {pset}: functions found", len(funcs) >= 2, f"{funcs}")
    check(f"sentinel {pset}: types found", len(types_) >= 1, f"{types_}")
    check(f"sentinel {pset}: imports found", len(imports) >= 2, f"{imports}")


# ---- TOOL-aSurfacedLexicon-14: the shell parser --------------------------------------------------
#
# EVERY FIXTURE IS KEYED ON THE CONSTRUCT, never on a line in a tracked file. Both live miscount
# instances this parser was built for MOVED LINE while its own spec was being audited — one from
# 1187 to 1211, the other from 287 to 291 — so an arm anchored on a file position grades that file's
# edit history rather than the parser. The constructs are reproduced here instead, which is also the
# only shape an adopter can run: a kit self-test that reads a sibling this repo happens to track is
# a test nobody else has the fixture for.

#: The frozen SHELL sentinel (S4). Same job as the `SENTINELS` above and a separate constant because
#: the shell parser is not a pattern set: a parser that goes inert must fail HERE rather than pass
#: green over a real repo forever, which is the one thing a single tree cannot tell you.
SHELL_SENTINEL = (
    "#!/usr/bin/env bash\n"
    "posix_form() {\n"
    "  echo one\n"
    "}\n"
    "function bash_form {\n"
    "  echo two\n"
    "}\n"
    "function combined_form() {\n"
    "  echo three\n"
    "}\n"
    "subshell_form() (\n"
    "  echo four\n"
    ")\n"
)


def test_shell_sentinel():
    """AC5 — the frozen fixture that tells an INERT parser from a corpus with nothing to find."""
    funcs, types_, imports = lex.parse_shell_defs(SHELL_SENTINEL)
    check("shell sentinel: the frozen fixture yields a non-zero definition count",
          len(funcs) == 4, f"{funcs}")
    check("shell sentinel: it yields no types and no imports, which shell has neither of",
          types_ == [] and imports == [], f"{types_} {imports}")


def test_shell_constructs():
    """One arm per recognised definition form, and one per construct that defeats a line regex."""
    got = lex.parse_shell_defs(SHELL_SENTINEL)[0]
    check("shell: the four recognised definition forms, each at its NAME's line",
          got == [("posix_form", 2), ("bash_form", 5), ("combined_form", 8),
                  ("subshell_form", 11)], f"{got}")

    got = lex.parse_shell_defs("later_brace()\n{\n  :\n}\nfunction later_kw\n{\n  :\n}\n")[0]
    check("shell: a body opening on a LATER line is still a definition",
          got == [("later_brace", 1), ("later_kw", 5)], f"{got}")

    # AC2 — the confirmed live OVER-count. A JavaScript function inside a quoted heredoc body is not
    # a shell definition, and the naive same-line pattern reports it as one.
    got = lex.parse_shell_defs(
        "real_one() {\n"
        "  cat <<'EOF' > /tmp/x\n"
        "function f() { return 'parallel (nope)' }\n"
        "heredoc_body_def() {\n"
        "  :\n"
        "}\n"
        "EOF\n"
        "}\n")[0]
    check("shell: a definition inside a heredoc BODY is not returned (AC2's construct)",
          got == [("real_one", 1)], f"{got}")

    # AC3 — the confirmed live UNDER-count. A heredoc-aware LINE regex reads `<< ours` inside this
    # quoted run of `<` characters as an opener whose terminator never arrives, and blanks every
    # definition below it. A tokenizer never enters that branch: the run is inside single quotes.
    src = ("grep_arm() {\n"
           "  grep -c '^<<<<<<< ours$' \"$1\"\n"
           "}\n") + "".join("below_%d() {\n  :\n}\n" % i for i in range(10))
    got = [n for n, _l in lex.parse_shell_defs(src)[0]]
    check("shell: a quoted run of `<` is not a heredoc opener, and the TEN definitions below it "
          "survive (AC3's construct)",
          got == ["grep_arm"] + ["below_%d" % i for i in range(10)], f"{got}")

    got = [n for n, _l in lex.parse_shell_defs(
        'here_string() {\n  cat <<< "$1"\n}\nafter_here_string() {\n  :\n}\n')[0]]
    check("shell: `<<<` opens no heredoc body", got == ["here_string", "after_here_string"],
          f"{got}")

    # The two `word ( )`-shaped runs this corpus carries by the dozen, neither of them a definition.
    got = lex.parse_shell_defs("names=()\ncase $1 in\n  a) echo a ;;\n  (b) echo b ;;\nesac\n")[0]
    check("shell: an array assignment and a `case` arm are not definitions", got == [], f"{got}")

    # Command substitution is CODE, including inside a double-quoted string, and its parentheses are
    # not the definition form's. BOTH spellings below cost real definitions on the tracked tree
    # before the tokenizer suspended the string state across `$(` — the first lost four, the second
    # twenty, and the two fixes are opposite, which is why this arm carries both.
    # WRAPPED, because the failure this arm guards against is a DESYNC: a string state that is
    # not restored across a command substitution swallows the rest of the file and the parser
    # raises instead of returning a wrong list. An uncaught raise here would red this suite
    # with a traceback naming a line rather than with the arm that knows what broke.
    try:
        got = [n for n, _l in lex.parse_shell_defs(
            'x=$(sed "1s/^[a-z_]*()/y()/")\n'
            'z="$(printf %s "$e" | sed -n \'s/.*FAILED (\\(.*\\))/\\1/p\')"\n'
            "after_subst() {\n  :\n}\n")[0]]
    except SyntaxError as exc:
        got = [f"RAISED {exc}"]
    check("shell: a command substitution does not desync the string state", got == ["after_subst"],
          f"{got}")

    got = [n for n, _l in lex.parse_shell_defs(
        'trim() {\n  echo "${1#x}"   # a real comment\n}\n')[0]]
    check("shell: `${x#y}` is a parameter expansion and not a comment", got == ["trim"], f"{got}")


def test_shell_refusals():
    """The three refusals of `parse_shell_defs`, each observed the only way it CAN be observed."""
    # THE LAST TWO ARE ONE CONSTRUCT AND TWO RAISES, which is why both are here. An unterminated
    # heredoc whose opener is followed by a newline is refused by the body-drain loop, which runs at
    # that newline and walks off the end of the source. An opener on the FINAL line with no newline
    # after it never reaches that loop at all — the queue is still full when the scan ends, and the
    # only thing that refuses it is the tail check after the loop. Deleting that tail check leaves
    # every other arm in this file green and launders a truncated file into a clean parse.
    # THE THIRD COLUMN IS THE POINT. Every message here starts "unterminated ", so an arm asserting
    # only that, or only that a line is named, scores a pass whenever ANY sibling refusal fires
    # first — which is how `$((` sat unarmed while five neighbours looked covered. Each row names
    # the CONSTRUCT its refusal must print, and no two of those needles are substrings of another.
    for label, src, needle in (
            ("an unterminated single quote", "f() {\n  echo 'oops\n}\n", "unterminated ' quote"),
            ("an unterminated double quote", 'f() {\n  echo "oops\n}\n', 'unterminated " quote'),
            ("an unterminated heredoc", "f() {\n  cat <<EOF\nbody\n}\n",
             "unterminated heredoc <<EOF"),
            ("a heredoc opened on the FINAL line, with no newline after it", "f() {\n  cat <<EOF",
             "unterminated heredoc <<EOF"),
            ("an unterminated ${", "f() {\n  echo ${x\n", "unterminated ${"),
            # The sixth construct, and the one with no fixture until now: `$((` is found by a plain
            # `find("))")` whose miss is the ONLY thing standing between a truncated arithmetic
            # expansion and a silently short definition list. Its whole body is swallowed into one
            # token, so nothing downstream reds — the refusal is the entire signal.
            ("an unterminated $((", "f() {\n  echo $((1 + 2\n}\n", "unterminated $((")):
        try:
            lex.parse_shell_defs(src)
        except SyntaxError as exc:
            check(f"shell refusal: {label} RAISES, names the CONSTRUCT and its line",
                  needle in str(exc) and "line" in str(exc), str(exc))
        else:
            check(f"shell refusal: {label} RAISES, names the CONSTRUCT and its line", False,
                  "returned a list instead of raising")

    got = [n for n, _l in lex.parse_shell_defs(
        '. "$HERE/lib.sh"\neval "gen_$n() { :; }"\nreal_def() {\n  :\n}\n')[0]]
    check("shell refusal: a sourced or eval-constructed definition is not found, the real one is",
          got == ["real_def"], f"{got}")

    # THE ONLY OBSERVATION THE `eval`/`source` REFUSAL GETS BEYOND THE ARM ABOVE, and it is owed:
    # that refusal has no failing runtime behaviour to stage, so without this a header naming one
    # refusal and omitting the other two would pass every arm in this file.
    doc = lex.parse_shell_defs.__doc__ or ""
    for token in ("name() { … }", "function name { … }", "function name() { … }", "name() ( … )",
                  "SyntaxError", "eval", "source", "HEREDOC BODY"):
        check(f"shell header: the docstring enumerates {token!r}", token in doc,
              "missing from the docstring")


test_shell_sentinel()
test_shell_constructs()
test_shell_refusals()

#: A declaration that arms shell and NOTHING else, for the end-to-end arms below. Separate from
#: `BASE_CONF` because that one declares `py` and `conf` and would put the fixture's own extensions
#: into a population these arms are not about.
SH_CONF = """\
BANNED_SUFFIXES="Manager"
LANGS="sh:shell-tokens:parser conf::dark"
VERB_OFFENDER_PIN="0"
SUFFIX_OFFENDER_PIN="0"
ratified="2026-09-05 node a"

VERBS:
  build   create a new value and return it — NOT `create`
"""

code, out = run_case({"core/ok.sh": "build_thing() {\n  :\n}\n"}, SH_CONF)
check("shell end to end: an armed shell corpus grades and passes", code == 0, out)
check("shell end to end: the run reports .sh=parser", ".sh=parser" in out, out)

code, out = run_case({"core/ok.sh": "build_thing() {\n  :\n}\n",
                      "core/broken.sh": "build_other() {\n  echo 'oops\n}\n"}, SH_CONF)
check("AC6: an untokenizable shell file under an armed declaration REFUSES", code != 0, out)
check("AC6: the refusal names the file", "core/broken.sh" in out, out)
check("AC6: the refusal names the position", "line 2" in out, out)
check("AC6: and does NOT report an empty definition list for it",
      "does not parse" in out and "DEAD PROBE" not in out, out)

code, out = run_case({"core/ok.sh": "build_thing() {\n  :\n}\n"},
                     SH_CONF.replace("shell-tokens", "no-such-parser"))
check("a LANGS `parser` row naming an unshipped parser REFUSES rather than silently grading Python",
      code != 0 and "does not ship" in out and "no-such-parser" in out, out)

# M7 — ONE extension catalog, asserted by IDENTITY. The two copies had already diverged on the `py`
# pattern-set id inside a single build, which is what makes an equality assertion too weak here: a
# future re-fork that happens to start equal would pass it and drift on the next edit.
import scaffold_lexicon as _scaf  # noqa: E402
import lexicon_conf as _lc  # noqa: E402
check("the scaffold and the engine share ONE extension catalog object",
      _scaf.KNOWN is lex.KNOWN_EXTS,
      f"scaffold={_scaf.KNOWN!r} engine={lex.KNOWN_EXTS!r}")
check("...and that catalog is non-empty, or the identity above holds vacuously",
      len(lex.KNOWN_EXTS) >= 2, repr(lex.KNOWN_EXTS))

# S4 (TOOL-aGradedDialect-4) — EVERY SHIPPED DECLARATION ROW RESOLVES, checked here rather than
# discovered on an adopter's first run. `scan_corpus` already refuses a row whose reader is absent,
# per file, by name; this moves that discovery to the kit's own suite, where a catalog edit is what
# reds instead of somebody else's corpus.
#
# THE RULE IS MODE-AGNOSTIC, and that is the whole care in it. The pattern-set id selects the reader
# and the mode token carries only the standing (`resolve_extractor`), so a tokenizer that honestly
# scored below `TOOL-aGradedDialect-2`'s floor ships as `probe` while still resolving through
# `PARSERS`. An arm keyed on the mode — a `probe` id looked up in `PATTERN_SETS` — would red that
# correct configuration, which is why the two catalogs are ORed here and `resolve_extractor` itself,
# whose whole job is to answer for one declared pair, is not the operand.
#
# THE WHOLE CATALOG IS GRADED, not its last row: an arm that iterated and asserted on the final
# value would pass whenever the broken row was anywhere else, so the staged break for this group
# goes on a NON-final row.
#
# AND IT SITS ABOVE THE FIXTURE WALKS ON PURPOSE, which is why the M7 arms moved up here with it.
# These arms read two dicts and no tree, so they cost nothing wherever they are — but a catalog
# break also breaks the `--scaffold` and re-scaffold blocks below, which read the seed they write
# through an UNGUARDED `load_conf`. A `SEED_CONVENTIONS` value outside the closed set therefore
# kills the interpreter on a ConfError, and the summary that would have named this arm is printed
# at the END, so a traceback swallows it. Observed while staging exactly that break: the run reds
# either way, and from up here the recorded failure at least precedes the crash rather than
# following it. Guarding those two reads is a separate change to a separate unit's arms.
_UNRESOLVED = sorted(f"{_e}:{_pset}" for _e, (_pset, _m) in lex.KNOWN_EXTS.items()
                     if _pset not in lex.PARSERS and _pset not in lex.PATTERN_SETS)
check("S4: every KNOWN_EXTS row names a pattern set some shipped reader answers",
      not _UNRESOLVED and bool(lex.KNOWN_EXTS),
      f"unresolved={_UNRESOLVED} of {len(lex.KNOWN_EXTS)} row(s): {lex.KNOWN_EXTS!r}")

# The seed table's own rows, against the two CLOSED sets its reader grades a declaration by. A typo
# here arms nothing and reports nothing: the pair simply never matches, `.get` returns `dark`, and
# the adopter reads a `dark` row where the kit believed it had a prescription.
_BAD_SEED = sorted(f"{_e}.{_s}={_c}" for (_e, _s), _c in _scaf.SEED_CONVENTIONS.items()
                   if _s not in lex.SURFACES or _c not in lex.CONVENTIONS)
check("S4: every SEED_CONVENTIONS row names a surface and a convention the reader's closed sets hold",
      not _BAD_SEED and bool(_scaf.SEED_CONVENTIONS),
      f"outside={_BAD_SEED} of {len(_scaf.SEED_CONVENTIONS)} row(s)")

# THE FOURTH ROW WAS `dark` and is now a PAIR: the parent at the helper's case and a `returns:jsx`
# selector at the component's (TOOL-aGradedDialect-10). Its old arm asserted `dark` because that
# value was indistinguishable from the `.get` default in the emitted bytes; `camel` is not, so
# the AC2 arm over the emitted file now observes it and this arm grades the selector seed, whose
# three tokens each come from a closed set the conf reader refuses a stranger to.
_BAD_SEL = sorted(
    f"{_e}.{_s}+{_sel}={_c}" for (_e, _s), (_sel, _c) in _scaf.SEED_SELECTORS.items()
    if _sel.partition(":")[0] not in _lc.SELECTOR_KINDS
    or (_sel.startswith("returns:") and _sel.partition(":")[2] not in _lc.RETURNS_LITERALS)
    or _c not in lex.CONVENTIONS or (_e, _s) not in _scaf.SEED_CONVENTIONS)
check("S4: every SEED_SELECTORS row names a known kind, a known literal, a convention and a seeded "
      "parent", not _BAD_SEL and _scaf.SEED_SELECTORS.get(("tsx", "function")) == ("returns:jsx", "pascal")
      and _scaf.SEED_CONVENTIONS.get(("tsx", "function")) == "camel",
      f"outside={_BAD_SEL} seed={_scaf.SEED_CONVENTIONS.get(('tsx', 'function'))}")

# ---- the --scaffold path, end to end -------------------------------------------------------------
# Nothing exercised this before, which is how a scaffolder that could emit a row its OWN reader
# refuses went unnoticed: `leading_verb` can return a digit run (`2fa_check` -> `2`) and the conf
# reader requires an alphabetic verb. A kit whose first command writes a file its second command
# rejects has no working adoption path at all.
with build_scratch_dir() as td:
    root = Path(td)
    shutil.copytree(KIT, root / PFX / KIT_NAME,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (root / "src").mkdir()
    (root / "src" / "a.py").write_text(
        "def build_x():\n    pass\n\n\ndef load_y():\n    pass\n\n\ndef 十_bad():\n    pass\n"
        .replace("十_bad", "_2fa_check"), encoding="utf-8")
    # THE TYPESCRIPT HALF OF THE FIXTURE (TOOL-aGradedDialect-4). This repo tracks ZERO `.ts` and
    # `.tsx` files, so nothing about the two catalog rows can be observed on a gov bar and a green
    # one says nothing about them — the green-by-absence class, answered by putting the population
    # in the fixture instead. One function and one type per extension, which is the population
    # `UNDECLARED CELL` grades and therefore the four cells the seed has to cover. The `.tsx`
    # function is deliberately a PascalCase component that RETURNS an element: it is the definition
    # the `+returns:jsx` row routes, so a fixture without one could not make that row proposable
    # and the seed would emit the bare camel parent, which is the helpers-only shape asserted below.
    (root / "src" / "a.ts").write_text(
        "export function loadThing(): string {\n  return \"x\";\n}\n\n"
        "export interface ThingProps {\n  id: string;\n}\n", encoding="utf-8")
    (root / "src" / "a.tsx").write_text(
        "export function Card(): JSX.Element {\n  return <div />;\n}\n\n"
        "export interface CardProps {\n  id: string;\n}\n", encoding="utf-8")
    subprocess.run(["git", "init", "-q", "--template="], cwd=root, check=True)
    subprocess.run(["git", "add", "--", "src"], cwd=root, check=True, capture_output=True)
    r = subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/scaffold_lexicon.py", str(root / ".lexicon.conf")],
                       cwd=root, capture_output=True, text=True)
    check("scaffold: exits 0", r.returncode == 0, r.stdout + r.stderr)
    # GUARDED, because the arm above is allowed to FAIL and this line is not allowed to crash the
    # run when it does. An unconditional read here raised FileNotFoundError the moment the
    # scaffolder exited non-zero, which killed the interpreter before the summary printed — so a
    # named arm failure came out as a traceback with no arm in it, and every arm below went
    # unexercised and unreported. Found by staging an unrelated break upstream of it.
    _cf = root / ".lexicon.conf"
    if not _cf.exists():
        _cf.write_bytes(b"")
    conf_text = _cf.read_text(encoding="utf-8")
    check("scaffold: marks the seed PROPOSED", "PROPOSED" in conf_text, conf_text[:200])
    check("scaffold: leaves ratified EMPTY", 'ratified=""' in conf_text, conf_text[:200])

    sys.path.insert(0, str(KIT))
    from lexicon_conf import ConfError, load_conf  # noqa: E402
    try:
        parsed = load_conf(root / ".lexicon.conf")
        check("scaffold: the file it wrote PARSES through its own reader", True)
        check("scaffold: every seeded verb is alphabetic, as the reader requires",
              all(v.isalpha() for v in parsed["VERBS"]), f"{sorted(parsed['VERBS'])}")
        check("scaffold: a non-alphabetic leading token is FILTERED, not emitted",
              "2" not in parsed["VERBS"], f"{sorted(parsed['VERBS'])}")
    except ConfError as e:
        check("scaffold: the file it wrote PARSES through its own reader", False, str(e))

    # ---- TOOL-aGradedDialect-4: THE TYPESCRIPT SEED, READ OUT OF THE FILE IT WROTE -------------
    #
    # THE EXPECTED MODE IS THE CATALOG'S, never a token spelled here. `TOOL-aGradedDialect-3`
    # measures its reader against a declared floor and DECLARES `parser` or `probe` from the
    # result; an arm naming either one would red this seed on a correct build that honestly earned
    # the other. So the operand is `lex.KNOWN_EXTS`, which is the constant the scaffolder READS —
    # not what it emits, which would compare the scaffolder's output against itself.
    _langs_line = next((_l for _l in conf_text.splitlines() if _l.startswith("LANGS=")), "")
    _langs_toks = set(_langs_line.split('"')[1].split()) if '"' in _langs_line else set()
    for _e in ("ts", "tsx"):
        # `.get`, NOT `[...]`, and the difference was observed rather than reasoned: a dotted `".ts"`
        # key is the exact defect the next arm exists to catch, and subscripting the catalog with the
        # bare token made THIS arm raise KeyError on it — the run died in the guard instead of
        # reporting it. A predicate taken out by the fault it grades is not a predicate.
        _row = lex.KNOWN_EXTS.get(_e)
        check(f"AC1: the emitted LANGS names `{_e}` at the catalog's own pattern set and mode",
              bool(_row) and f"{_e}:{_row[0]}:{_row[1]}" in _langs_toks,
              f"catalog={_row} line={_langs_line}")
        # THE DOTTED-KEY BREAK, which is the one that looks correct to a reader. `ext_of` returns
        # the token WITHOUT its dot, so a `".ts"` key in the catalog is never looked up and the
        # seed keeps emitting the undeclared-extension form while the dict reads fine.
        # `bool(_langs_toks)` is not decoration: an ABSENT `LANGS` line leaves this set empty, and
        # `not in` over nothing is a pass. An absence assertion needs its population asserted.
        check(f"AC1: ...and not the undeclared form `{_e}::dark`",
              bool(_langs_toks) and f"{_e}::dark" not in _langs_toks, _langs_line)

    # The CELLS rows, through the ONE reader rather than a second parse of its grammar. All five
    # rows differ from the `.get` default since TOOL-aGradedDialect-10 turned `tsx.function` from
    # `dark` into a camel parent with a `returns:jsx` selector beneath it, so every one is
    # observable in the emitted bytes. The fixture's `Card` returns an element, which is what
    # makes the selector's subset non-empty and the row proposable at all.
    try:
        _seeded = load_conf(root / ".lexicon.conf").get("CELLS") or {}
    except ConfError:
        _seeded = {}
    _seeded_flat = {_k: _v[0] for _k, _v in _seeded.items()}
    for _cell, _want in (("ts.function", "camel"), ("ts.type", "pascal"), ("tsx.type", "pascal"),
                         ("tsx.function", "camel"), ("tsx.function+returns:jsx", "pascal")):
        check(f"AC2: the emitted CELLS block carries `{_cell}` at `{_want}`",
              _seeded_flat.get(_cell) == _want, f"CELLS={_seeded_flat}")
    check("AC2: ...and a MEASURED pin row for the selector, at the count the engine computed",
          "tsx.function+returns:jsx.conv  0" in conf_text, conf_text[-600:])

    _lines = conf_text.splitlines()

    def read_note_above(pred) -> tuple[int, str]:
        """The contiguous run of comment lines directly above the first line `pred` selects.

        `(-1, "")` when nothing matches, and every arm below tests the index: an absent row makes
        an empty note, and `"%" not in ""` is a pass over a file that never carried the row.
        """
        _i = next((n for n, _l in enumerate(_lines) if pred(_l)), -1)
        _run: list[str] = []
        _j = _i - 1
        while _i >= 0 and _j >= 0 and _lines[_j].strip().startswith("#"):
            _run.insert(0, _lines[_j].strip())
            _j -= 1
        return _i, " ".join(_run)

    # AC3 — the verb pin's comment says what a large share MEANS and which door answers it. The
    # share is MEASURED: a percentage typed into the scaffolder would pin one repo's measurement
    # into every adopter's declaration, which is the defect the two scalar pins already carry a
    # paragraph about.
    _pin_i, _pin_note = read_note_above(lambda _l: _l.startswith("VERB_OFFENDER_PIN="))
    _pin_val = _lines[_pin_i].split('"')[1] if _pin_i >= 0 else ""
    check("AC3: the comment above VERB_OFFENDER_PIN states the offender share as a measured figure",
          _pin_i >= 0 and bool(re.search(r"\d+ of \d+ definition", _pin_note)) and "%" in _pin_note,
          _pin_note[:240])
    check("AC3: ...whose numerator is the pin this same walk wrote, not a figure of its own",
          _pin_i >= 0 and f"{_pin_val} of " in _pin_note, f"pin={_pin_val!r} {_pin_note[:240]}")
    check("AC3: ...and it names the CANON: overlay as the door rather than a wider VERBS table",
          _pin_i >= 0 and "CANON:" in _pin_note, _pin_note[:240])

    # AC5 — the `tsx.function` row's reason is a RULE. A figure would be somebody else's corpus,
    # and a to-do would re-arm the casing rule §8 F1 refused, at the one place an adopter is most
    # likely to act on the invitation.
    _tsx_i, _tsx_note = read_note_above(lambda _l: _l.strip().startswith("tsx.function"))
    check("AC5: the emitted `tsx.function` row carries the ROLE rule as its reason",
          _tsx_i >= 0 and "JSX" in _tsx_note and "role" in _tsx_note.lower(), _tsx_note[:240])
    check("AC5: ...stated without a percentage, which would pin another corpus's measurement here",
          _tsx_i >= 0 and "%" not in _tsx_note, _tsx_note[:240])
    check("AC5: ...naming the `+returns:jsx` row as the door and what stays behind it",
          _tsx_i >= 0 and "+returns:jsx" in _tsx_note and "null" in _tsx_note
          and "container" in _tsx_note, _tsx_note[:400])
    check("AC5: ...and it no longer calls the cell `dark`, which it is not",
          _tsx_i >= 0 and "dark" not in _tsx_note, _tsx_note[:400])

    r = subprocess.run([BASH, f"{PFX}{KIT_NAME}/adopt-lexicon.sh", "--check"], cwd=root,
                       capture_output=True, text=True)
    out = r.stdout + r.stderr
    check("scaffold: --check REDS on the unratified seed", r.returncode != 0, out)
    check("scaffold: and says the seed is unratified", "ratified" in out, out)

    # BOTH HALVES OF THE CRLF FIX, ARMED. Reverting either one used to leave every arm green, which
    # made the fix a claim rather than a behaviour. The failure it prevents is an INVERSION: an
    # anchored `s/"$//` cannot strip a quote a carriage return follows, so `ratified=""` in a CRLF
    # conf yields `"\r` — a NON-EMPTY value — and the one check that stops an uncurated table
    # reaching the merge bar passes exactly when it must fire.
    check("scaffold: the conf it wrote contains NO CR bytes",
          b"\r" not in (root / ".lexicon.conf").read_bytes(),
          repr((root / ".lexicon.conf").read_bytes()[:120]))

    crlf = (root / ".lexicon.conf").read_bytes().replace(b"\n", b"\r\n")
    (root / ".lexicon.conf").write_bytes(crlf)
    r = subprocess.run([BASH, f"{PFX}{KIT_NAME}/adopt-lexicon.sh", "--check"], cwd=root,
                       capture_output=True, text=True)
    out = r.stdout + r.stderr
    check("scaffold: --check STILL reds on an unratified seed in a CRLF conf (the reader strips CR)",
          r.returncode != 0, out)
    check("scaffold: and still names it unratified rather than passing", "ratified" in out, out)

    # TOOL-aRepatriatedFork-38 — a TRAILING COMMENT, both readers. The shell one kept `"   # note`
    # of `ratified=""   # note`, a NON-EMPTY value, so --check passed an unratified seed.
    _before38 = (root / ".lexicon.conf").read_bytes()
    noted = _before38.replace(b"\r\n", b"\n") \
        .replace(b'ratified=""', b'ratified=""   # not yet curated')
    # rev-3 (the closing review's C5): the edit must LAND, or the arm below reds for the plain empty
    # key and never reaches the trailing-comment path it exists for.
    check("scaffold: the fixture carries the trailing comment this arm is about",
          b'ratified=""   # not yet curated' in noted, repr(noted[:200]))
    (root / ".lexicon.conf").write_bytes(noted)
    r = subprocess.run(r.args, cwd=root, capture_output=True, text=True, encoding="utf-8")  # the --check above
    check("scaffold: --check reds on an unratified seed whose key carries a trailing comment",
          r.returncode != 0 and "EMPTY `ratified` key" in r.stdout + r.stderr, r.stdout + r.stderr)
    (root / "noted.conf").write_text('ratified="2026-09-10 node a"   # a note\n'
                                     "expanded=2026-09-10   # a note\n", encoding="utf-8")
    _nc = _lc.load_conf(root / "noted.conf")
    check("load_conf: a quoted value ends at its quote and an unquoted one drops its comment",
          (_nc.get("ratified"), _nc.get("expanded")) == ("2026-09-10 node a", "2026-09-10"),
          repr((_nc.get("ratified"), _nc.get("expanded"))))
    (root / "noted.conf").unlink()
    (root / ".lexicon.conf").write_bytes(_before38)
    # rev-3 (the closing review's C3, C4): both readers against BASH sourcing the same file, over
    # the spellings they split on — single quotes, a `#` opening the word, a blank value.
    (root / "spell.conf").write_text("A='a # b'\nB='a' # c\nC=#x\nD=   # note\nE=\"q\"   # n\n",
                                     encoding="utf-8", newline="\n")
    _fn = re.search(r"^read_conf_scalar\(\) \{.*?^\}",
                    (root / PFX / KIT_NAME / "adopt-lexicon.sh").read_text(encoding="utf-8"),
                    re.S | re.M)
    check("scaffold: adopt-lexicon.sh still defines the read_conf_scalar this arm lifts", _fn is not None)
    if _fn:
        (root / "spell.sh").write_text(
            _fn.group(0) + "\nCONF=spell.conf\nfor k in A B C D E; do printf '%s|' \"$(read_conf_scalar $k)\"; done\n",
            encoding="utf-8", newline="\n")
        # A FILE, not `bash -c`: on Windows the argv string is re-quoted on its way in and the
        # embedded quotes do not survive, which read every reference value as empty.
        (root / "ref.sh").write_text("set -a; . ./spell.conf; printf '%s|' \"$A\" \"$B\" \"$C\" \"$D\" \"$E\"\n",
                                     encoding="utf-8", newline="\n")
        _ref = subprocess.run([BASH, "ref.sh"], cwd=root, capture_output=True, text=True,
                              encoding="utf-8").stdout
        (root / "ref.sh").unlink()
        _got = subprocess.run([BASH, "spell.sh"], cwd=root, capture_output=True, text=True,
                              encoding="utf-8").stdout
        check("read_conf_scalar reads single quotes, `K=#x` and a blank value as bash sourcing does",
              _got == _ref == "a # b|a|#x||q|", f"sh={_got!r} bash={_ref!r}")
        _sc = _lc.load_conf(root / "spell.conf")
        check("load_conf reads the same spellings as bash sourcing does",
              "".join(f"{_sc.get(k, '<unset>')}|" for k in "ABCDE") == _ref, repr(_sc))
        (root / "spell.sh").unlink()
    (root / "spell.conf").unlink()

    # ---- B3: THE SCAFFOLDED ADOPTER'S FIRST `--suggest` HAS TO WORK ---------------------------
    #
    # The seed emitted `LANGS`, `VERBS` and both scalar pins and NO `CELLS` block, while `--as
    # <ext>.<surface>` is REQUIRED and `resolve_cell` refuses any spec no `CELLS` row names. So the
    # very command the Skill this same `--scaffold` run installs documents exited 2 with "Declared
    # cells: none", on every fresh adoption, and nothing surfaced the gap. This arm binds the
    # scaffolder to the Skill it installs, which is the actual contract.
    #
    # THE CELL IS READ OUT OF THE SEED, never spelled here: an arm naming `py.function` would pass
    # on a scaffolder that emitted that one row and nothing else, and would red on an adopter whose
    # corpus is JavaScript. What is asserted is that the seed carries an ANSWERABLE cell at all.
    _seed = load_conf(root / ".lexicon.conf") if (root / ".lexicon.conf").read_text(
        encoding="utf-8").strip() else {}
    _seed_cells = {k: v for k, v in (_seed.get("CELLS") or {}).items()
                   if v[0] != "dark" and "+" not in k}
    check("B3: --scaffold emits a CELLS block with at least one ARMED cell",
          bool(_seed_cells), f"CELLS={_seed.get('CELLS')}")
    if _seed_cells:
        _cell = sorted(_seed_cells)[0]
        _r = subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/lexicon.py",
                             "--suggest", "fetch_thing", "--as", _cell],
                            cwd=root, capture_output=True, text=True)
        _o = _r.stdout + _r.stderr
        check(f"B3: ...and the Skill's documented invocation succeeds on it (--as {_cell})",
              _r.returncode == 0 and "UNDECLARED" not in _o, f"rc={_r.returncode} {_o}")

    # ---- B1: THE DECLARATION IS GRADED ON THE UNGUARDED LEG -----------------------------------
    #
    # The only leg that computed a verdict over `.lexicon.conf` was guarded on `<prefix>/` and three
    # sibling dirs, and the conf is at the repo ROOT — so a branch whose entire diff was the
    # declaration skipped its own verifier, and the tool's own red text instructs an author to
    # produce exactly that commit ("Paste this row into .lexicon.conf"). The guard could not be
    # widened then: govkit's guard taxonomy had no class for a root-level conf, and declaring one
    # redded `govkit selfcheck`. So the grade moved into `adopt-lexicon.sh --check`, which is the
    # argv of the one leg here carrying an EMPTY guard. TOOL-dDerivedDocket-21 later gave the
    # taxonomy a `root-conf` class and the guarded leg its conf; this arm still pins the UNGUARDED
    # grade, which binds however a guard is narrowed.
    #
    # RATIFIED FIRST, because the unratified-seed refusal above would otherwise supply the red and
    # this arm would pass on the wrong refusal — the fixture-reds-for-another-reason class.
    _conf_p = root / ".lexicon.conf"
    _conf_p.write_text(_conf_p.read_text(encoding="utf-8")
                       .replace('ratified=""', 'ratified="2026-09-06 node a"'),
                       encoding="utf-8", newline="\n")
    subprocess.run(["git", "add", "--", ".lexicon.conf"], cwd=root, capture_output=True)
    subprocess.run([BASH, f"{PFX}{KIT_NAME}/adopt-lexicon.sh", "--render"], cwd=root,
                   capture_output=True, text=True)
    _r = subprocess.run([BASH, f"{PFX}{KIT_NAME}/adopt-lexicon.sh", "--check"], cwd=root,
                        capture_output=True, text=True)
    _o = _r.stdout + _r.stderr
    check("B1 control: a ratified scaffolded seed passes --check, grade included",
          _r.returncode == 0 and "declaration grades clean" in _o, _o)
    # THE CONF-ONLY EDIT, which is the whole shape of the finding: nothing under `<prefix>/` moves.
    _conf_p.write_text(_conf_p.read_text(encoding="utf-8")
                       .replace('VERB_OFFENDER_PIN="', 'VERB_OFFENDER_PIN="9'),
                       encoding="utf-8", newline="\n")
    _r = subprocess.run([BASH, f"{PFX}{KIT_NAME}/adopt-lexicon.sh", "--check"], cwd=root,
                        capture_output=True, text=True)
    _o = _r.stdout + _r.stderr
    check("B1: a CONF-ONLY pin change reds --check, which is the leg no guard scopes off a bar",
          _r.returncode != 0 and "THE DECLARATION DOES NOT GRADE" in _o, _o)
    check("B1: ...and the engine's own output rides along, naming the row to paste",
          "pin" in _o and "VERB_OFFENDER_PIN=" in _o, _o)

    # --check-render COMPARES THE RENDER AND NOTHING ELSE (TOOL-aPrimedIndex-9). run-gates' regen
    # preflight proves this kit's Skill fresh with it; with `--check` there, a naming red no render
    # can cure read as a stale output and refused every bar. The declaration above still fails its
    # grade, which is the state the mode must pass through.
    _skill = root / ".claude" / "skills" / "lexicon" / "SKILL.md"
    subprocess.run([BASH, f"{PFX}{KIT_NAME}/adopt-lexicon.sh", "--render"], cwd=root,
                   capture_output=True, text=True, encoding="utf-8")
    _kept = _skill.read_bytes()
    _r = subprocess.run([BASH, f"{PFX}{KIT_NAME}/adopt-lexicon.sh", "--check-render"], cwd=root,
                        capture_output=True, text=True, encoding="utf-8")
    check("--check-render: a fresh Skill passes while the declaration's grade is red",
          _r.returncode == 0, _r.stdout + _r.stderr)
    _skill.write_bytes(_kept + b"x")
    _r = subprocess.run([BASH, f"{PFX}{KIT_NAME}/adopt-lexicon.sh", "--check-render"], cwd=root,
                        capture_output=True, text=True, encoding="utf-8")
    check("--check-render: a Skill one byte off a fresh render reds, naming the drift",
          _r.returncode == 1 and "lexicon: DRIFTED" in _r.stdout + _r.stderr, _r.stdout + _r.stderr)
    _skill.write_bytes(_kept)

    # A FLAG IS NOT A PATH. This script guarded its argv by ARITY alone, so
    # `scaffold_lexicon.py --help` is a well-formed one-argument call and `--help` became the
    # DESTINATION: the run derived a whole seed and wrote it to a file literally named `--help`.
    # Measured on a real adopter (adopter ic's main, 2026-08-23), where that file was committed and pushed
    # and then survived every leg of a 62-leg bar — nothing there enumerates root-level filenames,
    # and this kit's own `--check` looks for `.lexicon.conf` BY NAME, so a stray sibling is invisible
    # to it. The wrapper already refuses an unknown flag; the script it calls did not, and the script
    # is the one that writes. A file whose name is a flag is also a live hazard for every unquoted
    # glob in its directory: `wc -l *` in that adopter's root printed wc's usage instead of counting.
    for flag in ("--help", "-h"):
        r = subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/scaffold_lexicon.py", flag],
                           cwd=root, capture_output=True, text=True)
        out = r.stdout + r.stderr
        check(f"scaffold: refuses {flag} as a destination rather than writing it",
              r.returncode != 0, out)
        check(f"scaffold: and NAMES the refusal rather than failing silently ({flag})",
              "usage" in out.lower(), out)
        check(f"scaffold: no file named {flag} is left behind",
              not (root / flag).exists(), f"{flag} exists in {root}")

# ---- the selector seed is CONDITIONAL on its subset (TOOL-aGradedDialect-10) -------------------
#
# A `.tsx` tree with no component in it -- a helpers-only test file -- must get the camel parent
# and NO `+returns:jsx` row: a selector matching nothing is a `DEAD CELL` refusal on the adopter's
# first `--check`, which is the exact row the scaffolder's own law forbids it to propose. The
# block above observes the row PRESENT over a fixture whose `Card` returns an element; this one
# observes it ABSENT, and an arm with only the first half passes on a seed that emits the row
# unconditionally.
with build_scratch_dir() as td:
    root = Path(td)
    shutil.copytree(KIT, root / PFX / KIT_NAME,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (root / "src").mkdir()
    (root / "src" / "a.tsx").write_text(
        "export const buildProbe = () => mount(<Probe />);\nexport const loadCount = () => 1;\n",
        encoding="utf-8")
    subprocess.run(["git", "init", "-q", "--template="], cwd=root, check=True)
    subprocess.run(["git", "add", "--", "src"], cwd=root, check=True, capture_output=True)
    r = subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/scaffold_lexicon.py", str(root / ".lexicon.conf")],
                       cwd=root, capture_output=True, text=True)
    _cf = root / ".lexicon.conf"
    _txt = _cf.read_text(encoding="utf-8") if _cf.exists() else ""
    # THE ROW, not the token: the comment above the parent names `+returns:jsx` on purpose in
    # this very case, to say why no such row follows. An arm grepping the token would red on a
    # correct seed — the closing review found it before it ever ran, which is the one order a
    # staged break cannot be observed in.
    check("scaffold: over a `.tsx` tree where nothing returns an element, the camel parent is seeded "
          "and the `+returns:jsx` ROW is NOT, while the comment says why",
          r.returncode == 0 and re.search(r"^  tsx\.function +camel$", _txt, re.M) is not None
          and re.search(r"^  tsx\.function\+returns:jsx", _txt, re.M) is None
          and ("no `tsx.function+" + _scaf.SEED_SELECTORS[("tsx", "function")][0] + "  "
               + _scaf.SEED_SELECTORS[("tsx", "function")][1] + "` row is proposed") in _txt,
          _txt[-700:] or (r.stdout + r.stderr))

# ---- RE-SCAFFOLDING MEASURES OVER THE EXISTING DECLARATION, and this arm is the gate for it -------
#
# NOTHING EXERCISED IT. Reverting `scan_corpus(root, declared, sets)` in `scaffold_lexicon.py` to the
# shipped `scan_corpus(root, KNOWN)` left every arm in this file green, so a mechanism the unit
# reports as satisfied was carried by no check at all. The failure it prevents: a repo that armed a
# language through a `PATTERNS:` row gets re-scaffolded, that language is silently outside the walk,
# and every pin the scaffolder MEASURES is derived over a corpus with it missing — a number the tool
# itself wrote, against a population the tool itself could not see.
#
# The `.ts` file carries the ONLY definition of a verb the `.py` corpus never spells, so the seeded
# table holds it exactly when the declaration was read. Both revert flavours red here: dropping
# `declared` leaves `.ts` unarmed, and dropping `sets` alone makes `scan_corpus` refuse `ts-regex` as
# an unshipped set one line earlier, which is why the NOT EXTRACTED assertion rides along.
with build_scratch_dir() as td:
    root = Path(td)
    shutil.copytree(KIT, root / PFX / KIT_NAME,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (root / "src").mkdir()
    (root / "src" / "a.py").write_text("def build_x():\n    pass\n", encoding="utf-8", newline="\n")
    (root / "web").mkdir()
    (root / "web" / "widget.ts").write_text("export function loadWidget() {}\n",
                                            encoding="utf-8", newline="\n")
    (root / ".lexicon.conf").write_text(
        'BANNED_SUFFIXES="Manager"\n'
        'LANGS="py:python-ast:parser ts:ts-regex:probe conf::dark"\n'
        'VERB_OFFENDER_PIN="0"\nSUFFIX_OFFENDER_PIN="0"\n'
        'ratified="2026-09-04 node a"\n\n'
        'VERBS:\n  build   create a new value and return it — NOT `create`\n\n'
        'PATTERNS:\n'
        r'  ts-regex.functions  ^\s*(?:export\s+)?function\s+([A-Za-z_$][\w$]*)' '\n',
        encoding="utf-8", newline="\n")
    subprocess.run(["git", "init", "-q", "--template="], cwd=root, check=True)
    subprocess.run(["git", "add", "--", "src/a.py", "web/widget.ts", ".lexicon.conf"],
                   cwd=root, check=True, capture_output=True)
    r = subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/scaffold_lexicon.py", str(root / "seed.conf")],
                       cwd=root, capture_output=True, text=True)
    check("re-scaffold: exits 0 over an existing declaration", r.returncode == 0, r.stdout + r.stderr)
    check("re-scaffold: the PATTERNS-armed language is not refused as unextractable",
          "NOT EXTRACTED" not in (r.stdout + r.stderr), r.stdout + r.stderr)
    # GUARDED for the reason the scaffold block above is: the two arms before this one are
    # allowed to FAIL, and an unconditional read here turns their failure into a traceback
    # that kills the summary and leaves every arm below unexercised and unreported.
    _seeded = (load_conf(root / "seed.conf")["VERBS"]
               if (root / "seed.conf").exists() else {})
    check("re-scaffold: a verb defined ONLY in the PATTERNS-armed language reaches the seed",
          "load" in _seeded, f"seeded={sorted(_seeded)} stderr={r.stderr!r}")
    check("re-scaffold: ...and the Python half is still seeded beside it",
          "build" in _seeded, f"seeded={sorted(_seeded)}")

# ---- verdict ------------------------------------------------------------------------------------
# ---- TOOL-dScaffoldedMirror-2: per-predicate populations, counts on green, an honest --measure ----
#
# WHAT THESE ARE NOT. None of them asserts a VERDICT change: this unit reports, and section 3 of its
# spec forbids moving an exit code except `--measure`'s. So every arm below reads OUTPUT, and the two
# that read an exit code read `--measure`'s, which is the one this unit is allowed to move.

_U2 = {"core/a.py": "def build_index():\n    pass\n"}

code, out = run_case(_U2, BASE_CONF)
check("counts on GREEN: every predicate reports graded/offenders/waived",
      code == 0 and "P1 verb" in out and "graded=" in out and "offenders=" in out and "waived=" in out,
      out)
check("counts on GREEN: the SUFFIX predicate reports its own population, not a folded one",
      "P2 suffix graded=" in out, out)

# The armed-but-empty pair. `js` declares a types extractor and this fixture has no class, which is a
# repo that writes no JavaScript classes rather than an extractor gone inert — so it is NAMED and the
# run stays GREEN. Making it red was rev-1's design and the spec's section 4 records why that is wrong.
_JS_CONF = BASE_CONF.replace('LANGS="py:python-ast:parser conf::dark"',
                             'LANGS="py:python-ast:parser js:js-regex:probe conf::dark"')
code, out = run_case({**_U2, "web/app.js": "function build_widget() {}\n"}, _JS_CONF)
check("armed but empty: the (extension, predicate) pair is NAMED", ".js suffix=0" in out, out)
check("armed but empty: ...and it is a REPORT, so the run stays green", code == 0, out)
check("armed but empty: the wording says it is not a refusal", "not a refusal" in out, out)

# ...and the count is DERIVED, not a constant: give the same fixture a class and it moves. Without
# this arm the one above passes against a hardcoded zero.
code, out = run_case({**_U2, "web/app.js": "class Widget {}\nfunction build_widget() {}\n"}, _JS_CONF)
check("the suffix population is derived: a class makes it non-zero",
      ".js suffix=0" not in out and "P2 suffix graded=1" in out, out)

# `--measure` exits on its own refusals. It printed them as `# NOTE:` under an unconditional 0, and
# three later units use it as a discharge probe.
code, out = run_case(_U2, BASE_CONF, args=("--measure",))
check("--measure on a clean tree still exits 0", code == 0 and "VERB_OFFENDER_PIN" in out, out)

code, out = run_case({**_U2, "notes.R": "x <- 1\n"}, BASE_CONF, args=("--measure",))
check("--measure exits NON-ZERO over an undeclared extension", code != 0, out)
check("--measure still prints the pins it was asked for", "VERB_OFFENDER_PIN" in out, out)
# THE EXTENSION IS ASSERTED AS A TOKEN IN THE LIST, not as a substring of the output. A bare "R" is
# satisfied by the R inside UNDECLA-R-ED, so the conjunct could not independently fail and the arm
# was half decoration -- and the first fix, `": R"`, was no better: it is satisfied by the header's
# own `): R...` whenever the value happens to start with an R. Parsing the line is what makes the
# break observable. Closing review L1.
_undec = [ln for ln in out.splitlines() if "UNDECLARED EXTENSIONS" in ln]
check("--measure names the undeclared extension",
      len(_undec) == 1 and "R" in [t.strip() for t in _undec[0].rsplit(":", 1)[-1].split(",")], out)

# ---- TOOL-dScaffoldedMirror-6: the coverage sniffer, its fraction, and its liveness --------------

_U6 = {"core/a.py": "def build_index():\n    pass\n"}

code, out = run_case(_U6, BASE_CONF)
check("coverage: the fraction prints on a GREEN run",
      code == 0 and "coverage - armed" in out.replace("\u2014", "-").replace(chr(8212), "-")
      and "definition-carrying file(s)" in out, out)

# DERIVED, not a constant: an unarmed shell file joins the denominator and the fraction falls.
_SH_CONF = BASE_CONF.replace('LANGS="py:python-ast:parser conf::dark"',
                             'LANGS="py:python-ast:parser conf::dark sh::dark"')
code, out2 = run_case({**_U6, "scripts/go.sh": "build_it() {\n  :\n}\n"}, _SH_CONF)
check("coverage: an unarmed definition-carrying file LOWERS the fraction",
      code == 0 and "armed 1 of 2" in out2, out2)

# The PROSE judgement, armed. A fenced example inside documentation is not a definition, and counting
# it made a number that moves when somebody writes a tutorial. Measured on the real tree when this
# arm landed, against an armed share that has since moved: including `.md` dragged the reported
# coverage DOWN by more than a third of its own value. Both operands are historical and neither is
# restated here, because the arm below tests the judgement rather than the figure.
_MD = "Example:\n\n```python\ndef build_thing():\n    pass\n```\n"
_MD_CONF = BASE_CONF.replace('LANGS="py:python-ast:parser conf::dark"',
                             'LANGS="py:python-ast:parser conf::dark md::dark"')
code, out3 = run_case({**_U6, "docs/guide.md": _MD}, _MD_CONF)
check("coverage: a fenced code block in PROSE does not join the denominator",
      code == 0 and "armed 1 of 1" in out3, out3)

# S6 — the liveness. What it asserts is AGREEMENT: every file an armed extractor found a definition
# in must also sniff positive. Staged by blinding the sniffer inside a fixture copy of the kit.
with build_scratch_dir() as _td:
    _r = Path(_td)
    shutil.copytree(KIT, _r / PFX / KIT_NAME, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    _eng = _r / PFX / KIT_NAME / "lexicon.py"
    _src = _eng.read_text(encoding="utf-8")
    _i = _src.index("DEFINITION_SNIFF = re.compile(")
    _j = _src.index("re.M | re.X,", _i)
    _eng.write_text(_src[:_i] + 'DEFINITION_SNIFF = re.compile(\n    "ZZZ_NO_MATCH",\n    ' + _src[_j:],
                    encoding="utf-8", newline="\n")
    for _rel, _body in _U6.items():
        _p = _r / _rel
        _p.parent.mkdir(parents=True, exist_ok=True)
        _p.write_text(_body, encoding="utf-8")
    (_r / ".lexicon.conf").write_text(BASE_CONF, encoding="utf-8")
    subprocess.run(["git", "init", "-q", "--template="], cwd=_r, check=True)
    subprocess.run(["git", "add", "--", *_U6, ".lexicon.conf"], cwd=_r, check=True, capture_output=True)
    _got = subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/lexicon.py"], cwd=_r,
                          capture_output=True, text=True)
    _all = _got.stdout + _got.stderr
    check("S6: a BLIND sniffer reds as DEAD SNIFFER rather than reporting perfect coverage",
          _got.returncode != 0 and "DEAD SNIFFER" in _all, _all[-300:])
    # The message used to say the sniffer "found no definition ... where an ARMED extractor
    # did" and then blame the denominator for undercounting. Both halves were rewritten: the
    # disagreement is SYMMETRIC, and fixing it RAISES the fraction rather than lowering it. So
    # this arm now asserts what the rewrite was for -- that both readings are named and both
    # repairs offered -- instead of a phrase that merely happened to be in the old string.
    check("S6: ...and it names BOTH readings and BOTH repairs, not just the sniffer",
          "DISAGREE" in _all and "EITHER side" in _all
          and "widen the sniffer" in _all and "narrow the extractor" in _all, _all[-400:])

# ---- TOOL-dScaffoldedMirror-8 S6: the table's own shape ------------------------------------------
#
# These two grade the DECLARATION rather than the corpus, which makes them the only checks in this
# suite whose fixture is a conf and not a tree. Both directions are armed: a table that satisfies
# them, and a table that does not.

_S6_OK = BASE_CONF   # every row in BASE_CONF already carries a NOT clause

code, out = run_case({"core/a.py": "def build_index():\n    pass\n"}, _S6_OK)
check("S6: a table whose every row carries a negative is silent",
      code == 0 and "carrying no negative" not in out, out)

# A row with no negative cannot draw a boundary, and the gate message degrades to "not in the table".
_S6_BARE = _S6_OK.replace("  load    read from a store into memory \u2014 NOT `fetch`",
                          "  load    read from a store into memory")
check("S6 fixture really differs (or the next arm proves nothing)", _S6_BARE != _S6_OK, "replace missed")
code, out = run_case({"core/a.py": "def build_index():\n    pass\n"}, _S6_BARE)
check("S6: a row with NO negative is a finding", code != 0 and "carrying no negative" in out, out)
check("S6: ...and it names the row", "load" in out.split("carrying no negative")[1][:80], out)

# A token that is both banned and declared bans and permits itself at once.
_S6_CLASH = _S6_OK.replace("NOT `fetch`", "NOT `add`")
check("S6 clash fixture really differs", _S6_CLASH != _S6_OK, "replace missed")
code, out = run_case({"core/a.py": "def build_index():\n    pass\n"}, _S6_CLASH)
check("S6: a banned token that is itself a row is a finding",
      code != 0 and "itself a row" in out, out)
check("S6: ...and it names the token", "add" in out.split("itself a row")[1][:60], out)

# ---- TOOL-dScaffoldedMirror-10: the two SUPPLY verbs ---------------------------------------------
#
# Every arm here asserts that neither verb can behave like a gate. That is S6, and it is the property
# that keeps "what the corpus does" from becoming "what the corpus should do": a report that can exit
# 1 is a gate with a softer name.

_U10 = {"core/a.py": "def build_index():\n    pass\n",
        "core/b.py": "def render_index():\n    pass\n"}

code, out = run_case(_U10, SUGGEST_CONF, args=("--suggest", "build_index", "--as", "py.function"))
check("--suggest: a declared verb answers OK and exits 0", code == 0 and out.startswith("OK"), out)

code, out = run_case(_U10, SUGGEST_CONF, args=("--suggest", "fetch_remote", "--as", "py.function"))
check("--suggest: an off-table token names the REPLACEMENT from the NOT clause",
      code == 0 and "load_remote" in out and "`load`" in out and "`fetch`" in out, out)
check("--suggest: ...and quotes the negative definition rather than only the token",
      "NOT `fetch`" in out, out)

code, out = run_case(_U10, SUGGEST_CONF, args=("--suggest", "frobnicate_thing", "--as", "py.function"))
check("--suggest: a token NO row bans says so, and still exits 0",
      code == 0 and "no row bans it by name" in out, out)

# S6 — the structural guards. A report that can exit 1, or that prints a pin, is a gate.
for _v in (("--suggest", "fetch_remote", "--as", "py.function"),):
    code, out = run_case(_U10, BASE_CONF, args=_v)
    check(f"S6: {_v[0]} never exits 1", code != 1, f"rc={code} {out}")
    check(f"S6: {_v[0]} prints no pin figure",
          "_OFFENDER_PIN" not in out and "over pin" not in out, out)

# ---- TOOL-dScaffoldedMirror-8: the canon, and the rule that makes it worth having ----------------

import canon as _canon   # noqa: E402

# The canon's own shape. A form in two clusters makes the representative depend on iteration order.
_idx = _canon.build_form_index()
_dupes = []
_seen = {}
for _rep, _g, _others in _canon.CLUSTERS:
    for _f in (_rep,) + tuple(_others):
        if _f in _seen and _seen[_f] != _rep:
            _dupes.append(_f)
        _seen[_f] = _rep
check("canon: no surface form appears in two clusters", not _dupes, str(_dupes))
check("canon: every representative maps to itself",
      all(_idx[r] == r for r, _g, _o in _canon.CLUSTERS), "a representative resolved elsewhere")
check("canon: every row can render a negative",
      all(_canon.render_negative(r) for r, _g, _o in _canon.CLUSTERS), "a cluster with no alternative")

# ARM (a) — VOLUME CANNOT PROMOTE. Five hundred sites of a token in no cluster must not enter.
_many = {"core/a%d.py" % i: "def frobnicate_thing%d():\n    pass\n" % i for i in range(60)}
_many["core/z.py"] = "def build_it():\n    pass\n"
with build_scratch_dir() as _td:
    _r = Path(_td)
    shutil.copytree(KIT, _r / PFX / KIT_NAME, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    for _rel, _b in _many.items():
        _p = _r / _rel
        _p.parent.mkdir(parents=True, exist_ok=True)
        _p.write_text(_b, encoding="utf-8")
    subprocess.run(["git", "init", "-q", "--template="], cwd=_r, check=True)
    subprocess.run(["git", "add", "--", *_many], cwd=_r, check=True, capture_output=True)
    subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/scaffold_lexicon.py", ".lexicon.conf"],
                   cwd=_r, capture_output=True, text=True)
    _conf = (_r / ".lexicon.conf").read_text(encoding="utf-8")
    check("canon: 60 sites of an off-canon token do NOT put it in the proposed table",
          "frobnicate" not in _conf, _conf[-400:])
    check("canon: ...while the one in-canon site DOES enter", "\n  build " in _conf, _conf[-400:])

# ARM (b) — THE POLARITY ARM, and the one a dominance table fails. `get` and `fetch` each have a
# live site and `load` has NONE, so a count-based rule proposes get or fetch. The first-element rule
# proposes `load`, which is in neither file.
_pol = {"core/a.py": "def get_row():\n    pass\n", "core/b.py": "def fetch_row():\n    pass\n"}
with build_scratch_dir() as _td:
    _r = Path(_td)
    shutil.copytree(KIT, _r / PFX / KIT_NAME, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    for _rel, _b in _pol.items():
        _p = _r / _rel
        _p.parent.mkdir(parents=True, exist_ok=True)
        _p.write_text(_b, encoding="utf-8")
    subprocess.run(["git", "init", "-q", "--template="], cwd=_r, check=True)
    subprocess.run(["git", "add", "--", *_pol], cwd=_r, check=True, capture_output=True)
    subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/scaffold_lexicon.py", ".lexicon.conf"],
                   cwd=_r, capture_output=True, text=True)
    _conf = (_r / ".lexicon.conf").read_text(encoding="utf-8")
    check("POLARITY: a corpus of get and fetch proposes `read` and `load`, the forms it does not use",
          "\n  read " in _conf and "\n  load " in _conf, _conf[-400:])
    check("POLARITY: ...and proposes NEITHER spelling the corpus actually wrote",
          "\n  get " not in _conf and "\n  fetch " not in _conf, _conf[-400:])

# S8 — `conf` is seeded whether or not the corpus contains one, because the scaffold runs before the
# file it writes is tracked.
with build_scratch_dir() as _td:
    _r = Path(_td)
    shutil.copytree(KIT, _r / PFX / KIT_NAME, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (_r / "core").mkdir(parents=True, exist_ok=True)
    (_r / "core" / "a.py").write_text("def build_it():\n    pass\n", encoding="utf-8")
    subprocess.run(["git", "init", "-q", "--template="], cwd=_r, check=True)
    subprocess.run(["git", "add", "--", "core/a.py"], cwd=_r, check=True, capture_output=True)
    subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/scaffold_lexicon.py", ".lexicon.conf"],
                   cwd=_r, capture_output=True, text=True)
    _conf = (_r / ".lexicon.conf").read_text(encoding="utf-8")
    check("S8: `conf::dark` is seeded even though no .conf file was tracked at scaffold time",
          "conf::dark" in _conf, [l for l in _conf.split(chr(10)) if l.startswith("LANGS=")])
    # The conf grammar forbids a comment after a value on the same line, and the first cut of the
    # canon scaffold put one there -- the reader then REFUSED the file the scaffold had just written.
    # THE EXPECTED SET IS `PIN_KEYS`, not a list retyped here. It read three when the kit declared
    # three predicates, and a literal beside a population is wrong on the commit that moves it.
    _pin_lines = [l for l in _conf.split(chr(10)) if l.startswith(tuple(lex.PIN_KEYS.values()))]
    check("S8: every declared pin is emitted, each on a line carrying no trailing comment",
          len(_pin_lines) == len(lex.PIN_KEYS) and not any("#" in l for l in _pin_lines),
          str(_pin_lines))
    check("S8: ...and a DEAD pin key is not emitted either",
          "LAYER_OFFENDER_PIN" not in _conf, _conf[:200])

# AC3's DEGENERATE CORPUS (TOOL-aGradedDialect-4). The offender share is a division, and a repo of
# nothing but prose is a real first adoption: every tracked file `dark`, zero definitions extracted,
# `total_defs == 0`. Without the guarded branch the adopter's FIRST command dies on
# ZeroDivisionError, which is the class this file already carries two scars from — a flag taken as a
# destination and a `CELLS` block nobody emitted. The branch says the share is UNDEFINED rather than
# printing a reassuring `0.0%`, because zero offenders out of zero definitions is not a clean tree.
with build_scratch_dir() as _td:
    _r = Path(_td)
    shutil.copytree(KIT, _r / PFX / KIT_NAME, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (_r / "docs").mkdir(parents=True, exist_ok=True)
    (_r / "docs" / "readme.md").write_text("# prose only\n\nNothing here defines anything.\n",
                                           encoding="utf-8")
    subprocess.run(["git", "init", "-q", "--template="], cwd=_r, check=True)
    subprocess.run(["git", "add", "--", "docs/readme.md"], cwd=_r, check=True, capture_output=True)
    _rr = subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/scaffold_lexicon.py", ".lexicon.conf"],
                         cwd=_r, capture_output=True, text=True)
    check("AC3: --scaffold survives a corpus with ZERO extracted definitions",
          _rr.returncode == 0 and "ZeroDivision" not in _rr.stdout + _rr.stderr,
          f"rc={_rr.returncode} {_rr.stdout + _rr.stderr}")
    _conf = (_r / ".lexicon.conf").read_text(encoding="utf-8") if (
        _r / ".lexicon.conf").is_file() else ""
    check("AC3: ...and calls the share UNDEFINED there rather than printing a reassuring 0%",
          "no definitions were extracted at all" in _conf and "0.0%" not in _conf, _conf[:400])

# ---- closing-review left-shifts (round 1) --------------------------------------------------------
#
# Both arms below gate a CLASS. The review's own words on why: "a single-site fix certifies coverage
# the script does not have, and the shape will recur the next time a mode is added."

# H1 — `--measure` and `--check` must AGREE, and agreement is on the REASON as well as the code.
# Round 1 asserted the exit codes alone and this comment claimed the arm "would have caught the DEAD
# SNIFFER defect as well". It would not have, twice over: DEAD SNIFFER was not one of the trees the
# loop enumerated, and it set `exit_code` directly seventy-nine lines below the measure-mode return,
# so `--measure` exited 0 with three clean pins over a tree `--check` redded by name. Measured on an
# isolated tree on 2026-08-25 — one whose ONLY problem was the blind sniffer, because every earlier
# probe reused a conf that raised two other problems and masked it. A claim of class coverage,
# written into the fix for the class of claims that are not true. Found by the round-2 review.
#
# THE DEAD SNIFFER ROW IS NOW IN THE LOOP, and each row names the text both modes must carry. A
# shared exit code of 1 for two different reasons is not agreement, and asserting the number alone
# cannot tell those apart.
ZZZ_STALE = "zzz_gone_symbol  a waiver whose target text is gone" + chr(10)
# A `def` split by a line continuation: `ast` parses it, and a line-anchored `def` sniff sees nothing
# on either line. That disagreement between extractor and sniffer IS the DEAD SNIFFER condition, and
# it is the only shape in this file that produces it.
BLIND_DEF = "def " + chr(92) + chr(10) + "build_thing():" + chr(10) + "    pass" + chr(10)
_AGREE = {"core/a.py": "def build_index():" + chr(10) + "    pass" + chr(10)}
for _label, _files, _waiv, _reason in (
        ("a clean tree", _AGREE, None, None),
        ("a STALE waiver", _AGREE, {"lexicon-verb-waivers.txt": ZZZ_STALE}, "STALE WAIVERS"),
        ("an UNDECLARED extension", {**_AGREE, "notes.R": "x <- 1" + chr(10)}, None,
         "UNDECLARED EXTENSIONS"),
        ("a DEAD SNIFFER", {**_AGREE, "core/blind.py": BLIND_DEF}, None, "DEAD SNIFFER"),
):
    _c, _co = run_case(_files, BASE_CONF, _waiv)
    _m, _mo = run_case(_files, BASE_CONF, _waiv, args=("--measure",))
    check(f"--measure and --check agree on the exit code over {_label}",
          (_c == 0) == (_m == 0), f"check={_c} measure={_m} | {_mo[:200]}")
    if _reason:
        check(f"...and both name the SAME reason over {_label}",
              _reason in _co and _reason in _mo,
              f"check={_reason in _co} measure={_reason in _mo} | {_mo[:200]}")

# ...and the agreement arms are only worth anything if the non-clean cases are NON-trivial: trees
# where both modes exit non-zero. Without this, every green row above could be the clean case. The
# fixture is `ZZZ_STALE`, the same object the loop uses — round 1 declared that constant and then
# hardcoded a DIFFERENT waiver string in the loop, so this arm certified a case the loop never ran.
_c, _ = run_case(_AGREE, BASE_CONF, {"lexicon-verb-waivers.txt": ZZZ_STALE})
_m, _ = run_case(_AGREE, BASE_CONF, {"lexicon-verb-waivers.txt": ZZZ_STALE}, args=("--measure",))
check("...and the stale-waiver case is a NON-trivial agreement (both non-zero)",
      _c != 0 and _m != 0, f"check={_c} measure={_m}")
_c, _ = run_case({**_AGREE, "core/blind.py": BLIND_DEF}, BASE_CONF)
_m, _ = run_case({**_AGREE, "core/blind.py": BLIND_DEF}, BASE_CONF, args=("--measure",))
check("...and the DEAD SNIFFER case is a NON-trivial agreement (both non-zero)",
      _c != 0 and _m != 0, f"check={_c} measure={_m}")

# ---- TOOL-aSurfacedLexicon-3 AC4: the two modes see ONE refusal set ------------------------------
#
# THE CLASS, not the three instances. `lexicon.py` confessed three separate times to a refusal
# written BELOW the `measure_mode` return: armed from `--check`, unreachable from `--measure`, so one
# mode could not fail while its sibling redded the same tree by name. Each was repaired by hoisting
# one `.append` above that return, which fixes an instance and leaves the next author one `return`
# away from re-earning it. `measure_pass` now computes every refusal before either mode branches, and
# THIS is the arm that fails if a later edit unpicks that.
#
# THE LIVE POPULATION OF THE DEFECT IS ZERO, so this arm was watched red against a STAGED break and
# not against the tree: a `problems.append` inserted into `run()`'s `--measure` branch, which made
# the two sets differ by one and redded both arms below by name.
#
# THE CHECK-SIDE REFUSAL SET IS DERIVED, never a list of refusal headers typed here — a hand-kept
# vocabulary of refusals is one fact in two places and goes stale on the next refusal added. `--check`
# prints its report lines and its refusals under ONE prefix, so its refusals are exactly what a
# CONTROL run over the same tree does not print. `--measure` prints its own under `#   `.
_CTRL = {"core/a.py": "def build_index():" + chr(10) + "    pass" + chr(10)}
_DIRTY = {**_CTRL, "notes.R": "x <- 1" + chr(10)}
_SETS = {}
_RCS = {}
for _tag, _files, _waiv in (("control", _CTRL, None),
                            ("dirty", _DIRTY, {"lexicon-verb-waivers.txt": ZZZ_STALE})):
    _cr, _cout = run_case(_files, BASE_CONF, _waiv)
    _mr, _mout = run_case(_files, BASE_CONF, _waiv, args=("--measure",))
    _RCS[_tag] = (_cr, _mr)
    _SETS[_tag] = (
        {ln[len("lexicon: "):] for ln in _cout.splitlines() if ln.startswith("lexicon: ")},
        {ln[4:] for ln in _mout.splitlines() if ln.startswith("#   ")},
    )
_check_refusals = _SETS["dirty"][0] - _SETS["control"][0]
_measure_refusals = _SETS["dirty"][1]
check("--check and --measure see ONE refusal set; a refusal only one mode can reach is the "
      "armed-but-unreachable class",
      _check_refusals == _measure_refusals,
      "only --check: " + str(sorted(_check_refusals - _measure_refusals))
      + "; only --measure: " + str(sorted(_measure_refusals - _check_refusals)))
# ...over a NON-EMPTY set naming BOTH staged refusals. Set equality over two empty sets is a fixture
# passing by finding nothing, and it is the shape this whole suite exists to refuse.
check("...over a non-empty set that names both refusals the fixture stages",
      len(_measure_refusals) == 2
      and any("STALE WAIVERS" in _r for _r in _measure_refusals)
      and any("UNDECLARED EXTENSIONS" in _r for _r in _measure_refusals),
      str(sorted(_measure_refusals)))
# ...and the CONTROL tree is clean in BOTH modes. Measured blind spot, not a hypothetical: the
# subtraction above cancels a refusal that fires on EVERY tree, so a `problems` entry appended inside
# `check_pass` alone was staged and this pair stayed green while twelve other arms redded. An exit
# code of 0 in each mode is the assertion that closes it, because `problems` non-empty forces 1 in
# both — so no refusal at all reached either mode on a tree the subtraction is about to trust.
check("...and the CONTROL tree those sets are measured against is clean in BOTH modes",
      _RCS["control"] == (0, 0), str(_RCS["control"]))

# H3 — every call of a function that can fail must be checked. `adopt-lexicon.sh` runs under `set -u`
# and NOT `-e`, so a bare call takes the next command's status: the --scaffold path printed
# "wrote .lexicon.conf" and exited 0 with no Skill on disk. Grepping the CALL SITES gates the shape
# for any mode added later, which a single-site fix does not.
# THE PREDICATE MATCHES A CALL ANYWHERE ON THE LINE, and the population it considered is asserted
# per function. Round 1 required the call at column 0 after stripping and excluded any line holding
# `$(` or `=`, which between them removed BOTH of `render_skill`'s real call sites -- they are
# `rendered="$(render_skill)"` -- and left exactly two `write_skill` lines, both already `||`-checked.
# Half the named population was structurally out of reach, and the sibling arm counted substring
# MENTIONS, which includes the definition, so it could not notice. The round-2 review reintroduced H3
# in full, as `[ -n "$CONF" ] && write_skill`, and watched the suite report 146 arms green.
_sh = (KIT / "adopt-lexicon.sh").read_text(encoding="utf-8")
_FNS = ("write_skill", "render_skill")
_seen = {_fn: 0 for _fn in _FNS}
_unchecked = []
for _i, _line in enumerate(_sh.splitlines(), 1):
    _t = _line.strip()
    if _t.startswith("#") or _t.startswith(("function ", "local ")):
        continue
    for _fn in _FNS:
        if _fn not in _t:
            continue
        # The DEFINITION is not a call. Matched by shape rather than by an exact trailing `() {`,
        # because `render_skill() { # -> stdout` carries a comment after the brace.
        if re.match(r"^(function\s+)?" + _fn + r"\s*\(\s*\)", _t):
            continue
        _seen[_fn] += 1
        # A call is STATUS-CHECKED when its own status is consumed: `||`, `&&`, an `if`/`while`
        # head, a `$(...)` capture whose assignment is checked on the next line, or an explicit
        # `return`/`exit` on the same line. `&&` BEFORE the call is the reintroduction shape the
        # review used -- it makes the call conditional and discards its status -- so a `&&` only
        # counts when it FOLLOWS the call.
        _pre, _, _post = _t.partition(_fn)
        _checked = ("||" in _post or "&&" in _post
                    or _pre.strip().startswith(("if ", "while ", "until ", "! "))
                    or "$(" in _pre)
        if not _checked:
            _unchecked.append(f"{_i}: {_t}")
check("every write_skill/render_skill CALL is status-checked (set -u, no -e)",
      not _unchecked, "; ".join(_unchecked))
# ...and the population is asserted PER FUNCTION. A zero for either name means the predicate never
# looked at it, which reads identically to a clean result and is the whole defect above.
for _fn in _FNS:
    check(f"...and the arm actually considered {_fn}'s call sites (or it proves nothing)",
          _seen[_fn] >= 2, f"{_fn}: {_seen[_fn]} line(s) considered")
# ...and the predicate must REJECT the exact reintroduction the review staged, or it is tuned to the
# current file rather than to the shape. Run over a synthetic line, not over the tracked script.
_BAD = '[ -n "$CONF" ] && write_skill'
_pre, _, _post = _BAD.partition("write_skill")
check("...and the predicate rejects a call made conditional by a PRECEDING &&",
      not ("||" in _post or "&&" in _post or "$(" in _pre), _BAD)

# ---- closing-review left-shifts (round 1, second batch) ------------------------------------------
#
# M4 + M5 — THE SUGGESTION IS GATED AS A CLASS, over a table of NAME SHAPES, not on the two names the
# review happened to try. Both defects were in the rejoin: `_fetch_conf` came back as `_load` with
# the object silently gone (the raw slice disagreed with `leading_verb` about where the verb starts),
# and `getUserData` came back as `read_UserData` (an underscore glued in front of a camelCase tail).
# Each row asserts the two properties a rename must preserve whatever the shape: every non-verb
# subtoken survives, and the separator style the caller wrote is the one they get back.
#
# EACH ROW NOW CARRIES ITS CELL, and the cell is the one whose convention the answer ALREADY
# satisfies (TOOL-aSurfacedLexicon-8). Every expected value below is byte-identical to what it was
# before `--as` existed, which is the point: a name that already satisfies its cell's convention must
# come back untouched, so these sixteen rows now gate the re-caser's do-nothing path as well as the
# swap's shape preservation. A row asked for a cell it does NOT satisfy is re-cased instead, and that
# is the table further down.
for _bad, _want, _cell in (
        ("fetch_remote", "load_remote", "py.function"),
        ("_fetch_conf", "_load_conf", "py.function"),
        ("__fetch_conf", "__load_conf", "py.function"),
        ("fetchRemoteThing", "loadRemoteThing", "js.function"),
        ("_fetchRemoteThing", "_loadRemoteThing", "js.function"),
        ("fetch", "load", "py.function"),
        ("_fetch", "_load", "py.function"),
        # The shapes the round-2 review measured, where rebuilding the tail from `subtokens()` lost
        # information the original surface carried. Each was CORRECT before round 1 touched it, or
        # correct in neither version; all are correct now because the tail is sliced, not rebuilt.
        ("fetch_v2_data", "load_v2_data", "py.function"),   # digit boundary: was `load_v_2_data`
        ("fetch_2fa", "load_2fa", "py.function"),           # digit boundary at the head of a token
        ("fetchXMLParser", "loadXMLParser", "js.function"),  # acronym run: was `loadXmlParser`
        ("fetchHTTPServerData", "loadHTTPServerData", "js.function"),
        # THESE THREE ASK A `function` CELL, and they used to ask a `type`, a `constant` and a
        # `file` one. Since closing review B2 the verb swap runs on the surface P1 grades and
        # nowhere else, which is what the GRADER does — `measure_vocab_cells` refuses a `vocab`
        # flag on any of those three surfaces by name, so the old rows were measured against a
        # declaration `--check` would have redded. The first two route through a `+prefix:`
        # selector, which buys the routing a live population here as a side effect; the third asks
        # a shell function cell, where a kebab name is legal shell and not a contrivance.
        ("FetchUserData", "LoadUserData", "py.function"),   # PascalCase: the verb inherits the case
        ("FETCH_USER_DATA", "LOAD_USER_DATA", "py.function"),   # SCREAMING_SNAKE, likewise
        ("fetch-user-data", "load-user-data", "sh.function"),   # kebab: the separator is the caller's
        ("fetch_conf_", "load_conf_", "py.function"),       # trailing underscore survives
        ("__fetch__", "__load__", "py.function"),           # ...on both ends
):
    _c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", _bad, "--as", _cell))
    # EVERY ROW MUST ACTUALLY REACH THE REJOIN. `BASE_CONF` declares three verbs and bans exactly
    # one token, so a row naming any other off-table token gets "no row bans it by name" and its
    # negative sibling below would then pass by finding nothing -- this repo's own
    # `fixture-passes-by-finding-nothing` class, inside the fix for a different one. Asserting the
    # suggestion was PRODUCED is what stops that.
    # THE SWAP IS ASSERTED EXACTLY, as the first backticked token. Round 1 asserted `` `<want>` `` was
    # somewhere in the output, and the message template ALWAYS prints "the declaration says `load`",
    # so the row `("fetch", "load")` passed on the template rather than on the suggestion -- observed
    # by replacing the whole `swap` expression with a constant and watching that one row stay green.
    # L1's own class, reproduced inside the fix for L1. Found by the round-2 review.
    _got = _o.split("`")[1] if _o.startswith("use `") else "<no suggestion>"
    check(f"--suggest preserves shape and object: {_bad} --as {_cell} -> {_want}",
          _c == 0 and _got == _want, f"got {_got!r} | {_o}")

# The two arms that used to sit here are DELETED rather than repaired. Each asserted that a specific
# wrong spelling was absent from a line the row above had already pinned exactly, so neither could
# fail while its partner passed -- and both named forms the current code cannot produce at all, since
# they were spellings of an implementation that no longer exists. The round-2 review staged three
# separate defects and watched both stay green through all of them. An exact assertion on the swap
# makes an absence assertion beside it redundant by construction.


# N1 — an unreadable KIT_LEXICON_VERSION must REFUSE, not render a version-less marker. The capture
# is a pipeline, and a pipeline takes its LAST command's status, so `head -1` succeeding on empty
# input is a zero: the emptiness has to be tested for. The round-2 review renamed the constant in a
# sandbox, watched `--render` succeed with `gov:kit lexicon@` and nothing after the `@`, and watched
# `--check` still report "Skill in sync" — because that gate re-renders and byte-compares, so both
# sides carried the same empty version. A drift gate cannot see a defect present in both operands.
# THE SANDBOX LIVES UNDER THE REPO ROOT, not under the system temp dir. This bash reaches the system
# temp dir under neither the drive-colon spelling nor the MSYS drive-prefix one -- both answer "No
# such file or directory" with exit 127 on a file python can stat -- and every one of those failures
# is NON-ZERO, so the refusal arm below would have passed on a broken invocation rather than on the
# version check. Its sibling caught that twice, which is why a refusal arm needs one. A path under
# the repo is one bash already resolves, since every other arm here runs scripts from it. Untracked,
# so no gate sees it, and `TemporaryDirectory` removes it on either outcome.
with tempfile.TemporaryDirectory(dir=str(KIT.parent.parent)) as _td:
    # A REAL REPO, because the script resolves its own kit-relative path with `git rev-parse` before
    # it reads the version and refuses with "not a git repo" otherwise -- a non-zero exit for the
    # wrong reason, which the sibling arm caught. The sandbox is shaped like an adopter: a git repo
    # with the kit under `<prefix>/lexicon/` and no declaration, which is exactly where the version is
    # read and one step before any conf check.
    subprocess.run(["git", "init", "-q", "--template=", "."], cwd=_td, capture_output=True)
    _kit = Path(_td) / PFX / KIT_NAME
    shutil.copytree(KIT, _kit, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    _lx = _kit / "lexicon.py"
    _lx.write_text(_lx.read_text(encoding="utf-8").replace("KIT_LEXICON_VERSION = ", "RENAMED_AWAY = "),
                   encoding="utf-8", newline=chr(10))
    # ...AND A VALID DECLARATION, so that removing the guard makes `--render` SUCCEED. Without one
    # the script refuses later for a missing conf, which is also non-zero -- so the refusal arm below
    # would pass with the guard deleted and could not independently fail. That is the same vacuity
    # class this round is fixing, reproduced inside the arm written to close it; observed by staging
    # the deletion and watching the arm stay green.
    (Path(_td) / ".lexicon.conf").write_text(BASE_CONF, encoding="utf-8", newline=chr(10))
    subprocess.run(["git", "add", "-A"], cwd=_td, capture_output=True)
    # THE MSYS DRIVE FORM, `/c/...`, not `C:/...`. Neither `str()` nor `.as_posix()` is enough: the
    # first gives bash `C:Users...` and the second gives it a path it answers "No such file or
    # directory" to with exit 127, even though python can stat the file. Both are NON-ZERO, so the
    # refusal arm above would have passed on a bash error rather than on the version check -- the
    # sibling arm below caught exactly that, twice, which is the whole reason a refusal arm needs one.
    _r = subprocess.run([BASH, f"{PFX}{KIT_NAME}/adopt-lexicon.sh", "--render"],
                        capture_output=True, text=True, cwd=_td)
    check("a kit whose version constant cannot be read REFUSES to render",
          _r.returncode != 0, f"exit={_r.returncode} {(_r.stdout + _r.stderr)[:200]}")
    check("...and says which file it could not read it from",
          "KIT_LEXICON_VERSION" in (_r.stdout + _r.stderr), (_r.stdout + _r.stderr)[:200])


# ---- TOOL-aSurfacedLexicon-4: the CELLS and PINS declaration grammar -----------------------------
#
# EVERY REFUSAL BELOW IS GATED AS A CLASS, over a table of row shapes, rather than on the one row
# that happened to be typed first. The reds are run through `load_conf` in-process because that is
# where the refusals live -- S5 and S10 put them at the tail of the READER, not in a verdict path,
# so all four consumers of this module inherit them and a conf-only commit reaches them on a leg
# with no guard. The two arms that go end to end through the engine are the ones whose criteria are
# written against `lexicon.py --check`.
import lexicon_conf as _lc  # noqa: E402

_CELLS_HEAD = BASE_CONF + "\nCELLS:\n"

# The GENERIC splitter, asserted directly: `<row-key> <rest>` on the first run of whitespace, with
# no alphabetic test. That missing test is the whole reason `py.function` can be written down now,
# and it is what a later PATTERNS or CANON block rides.
_rows = _lc._parse_rows([(5, "a.b  x y"), (7, "c")], Path("x"))
check("_parse_rows keeps a DOTTED row key and carries the line number",
      _rows == {"a.b": (5, "x y"), "c": (7, "")}, repr(_rows))

with build_scratch_dir() as _td:
    _cp = Path(_td) / "c.conf"

    # AC1 — the CELLS row parses, and `--print-rows CELLS` emits it.
    _cp.write_text(_CELLS_HEAD + "  py.function  snake vocab\n", encoding="utf-8", newline="\n")
    _c = _lc.load_conf(_cp)
    check("AC1: a CELLS row parses to (convention, flags)",
          _c["CELLS"] == {"py.function": ("snake", frozenset({"vocab"}))}, repr(_c.get("CELLS")))
    _r = subprocess.run([sys.executable, str(KIT / "lexicon_conf.py"), "--print-rows", "CELLS",
                         str(_cp)], capture_output=True, text=True)
    check("AC1: --print-rows CELLS prints the row",
          _r.returncode == 0 and _r.stdout.split() == ["py.function", "snake", "vocab"],
          f"rc={_r.returncode} {_r.stdout!r} {_r.stderr!r}")

    # AC9 — with NO block key it is byte-identical to what it printed before this unit, which is
    # what keeps `adopt-lexicon.sh`'s Skill render in sync.
    _r2 = subprocess.run([sys.executable, str(KIT / "lexicon_conf.py"), "--print-rows", str(_cp)],
                         capture_output=True, text=True)
    check("AC9: --print-rows with no block key still prints the VERBS rows",
          _r2.returncode == 0 and _r2.stdout.startswith("build\t") and "load\t" in _r2.stdout,
          f"rc={_r2.returncode} {_r2.stdout!r}")

    # AC3 + S3 + S4 — the row-grammar refusals, as a table.
    for _label, _body, _want in (
            ("an unknown surface", "CELLS:\n  py.frobnicate  snake\n", "unknown surface"),
            ("an unknown convention", "CELLS:\n  py.function  wiggly\n", "unknown convention"),
            ("`dot`, which is a classifier form", "CELLS:\n  py.function  dot\n",
             "not a declarable convention"),
            ("an unknown cell flag", "CELLS:\n  py.function  snake vocub\n", "unknown cell flag"),
            ("a key that is not <ext>.<surface>", "CELLS:\n  pyfunction  snake\n",
             "a CELLS row key is"),
            ("a row declaring no convention", "CELLS:\n  py.function\n", "declares no convention"),
            ("a duplicate row key", "CELLS:\n  py.function  snake\n\n  py.function  camel\n",
             "duplicate row key"),
            ("AC3: a non-integer pin count",
             "CELLS:\n  py.file  kebab\n\nPINS:\n  py.file.conv  seven\n",
             "must be a non-negative integer"),
            ("an unknown pin predicate",
             "CELLS:\n  py.file  kebab\n\nPINS:\n  py.file.frobbed  7\n",
             "unknown pin predicate"),
            ("a pin key that is not <ext>.<surface>.<predicate>",
             "CELLS:\n  py.file  kebab\n\nPINS:\n  py.file  7\n", "a PINS row key is"),
            ("AC2: a CELLS extension LANGS does not declare", "CELLS:\n  rs.function  snake\n",
             "which LANGS does not declare"),
            ("AC6: a PINS row whose cell has no CELLS row",
             "CELLS:\n  py.file  kebab\n\nPINS:\n  py.function.debt  3\n", "which has no CELLS row"),
            ("S10: two PINS rows on consecutive lines",
             "CELLS:\n  py.file  kebab\n\n  py.function  snake\n\n"
             "PINS:\n  py.file.conv  7\n  py.function.debt  3\n", "are adjacent"),
    ):
        _cp.write_text(BASE_CONF + "\n" + _body, encoding="utf-8", newline="\n")
        try:
            _lc.load_conf(_cp)
            _msg = "<NO REFUSAL>"
        except _lc.ConfError as _e:
            _msg = str(_e)
        check(f"grammar red: {_label}", _want in _msg, _msg)

    # THE CROSS-BLOCK REFUSALS NAME THE LINE, not just the file. They run after every parsed value
    # shape has dropped its line number, so these two were the only ROW-LEVEL refusals in this module
    # printing a bare filename while every other one printed a position.
    # The expected line is DERIVED from the row's real position in the text just written, so an
    # implementation that hardcodes a number, or that reports the block header instead of the row,
    # cannot pass this.
    for _label, _body, _row in (
            ("a CELLS extension LANGS does not declare",
             "CELLS:\n  rs.function  snake\n", "rs.function  snake"),
            ("a PINS row whose cell has no CELLS row",
             "CELLS:\n  py.file  kebab\n\nPINS:\n  py.function.debt  3\n", "py.function.debt  3"),
    ):
        _text = BASE_CONF + "\n" + _body
        _cp.write_text(_text, encoding="utf-8", newline="\n")
        _want_ln = [i for i, l in enumerate(_text.splitlines(), 1) if l.strip() == _row][0]
        try:
            _lc.load_conf(_cp)
            _msg = "<NO REFUSAL>"
        except _lc.ConfError as _e:
            _msg = str(_e)
        check(f"the refusal for {_label} names the ROW's line, not just the file",
              f":{_want_ln}:" in _msg, f"want line {_want_ln} in: {_msg}")

    # THE DISPATCH IS THE GUARD. `_BLOCK_PARSERS.get(key, _parse_rows)` sat under a membership test
    # against `BLOCK_KEYS` that had already raised for every key outside it, so the default could not
    # be taken by any input — dead code reading as a safety net, and one that would have parsed an
    # unvalidated block silently had it ever been reachable. Guarding on the parser table instead
    # makes the state observable: a key listed as a block with no parser written is now a named
    # refusal. Monkeypatched, because no declaration a user can write reaches it.
    _saved_keys = _lc.BLOCK_KEYS
    try:
        _lc.BLOCK_KEYS = _saved_keys + ("FROBS",)
        _cp.write_text(BASE_CONF + "\nFROBS:\n  a b\n", encoding="utf-8", newline="\n")
        try:
            _lc.load_conf(_cp)
            _msg = "<NO REFUSAL>"
        except _lc.ConfError as _e:
            _msg = str(_e)
        check("a block key with NO parser refuses by name rather than falling back to a generic one",
              "no block parser for 'FROBS'" in _msg, _msg)
    finally:
        _lc.BLOCK_KEYS = _saved_keys

    # The GREEN counterparts, so none of the reds above is passing because everything reds.
    _cp.write_text(BASE_CONF + "\nCELLS:\n  py.file  kebab\n\n  py.function  snake vocab\n\n"
                              "PINS:\n  py.file.conv  7\n\n  py.function.debt  0\n",
                   encoding="utf-8", newline="\n")
    _c = _lc.load_conf(_cp)
    check("AC3 green: a PINS count parses to the INTEGER, not the string",
          _c["PINS"] == {"py.file.conv": 7, "py.function.debt": 0}, repr(_c.get("PINS")))
    check("S10 green: blank-separated PINS rows parse", len(_c["CELLS"]) == 2, repr(_c["CELLS"]))

    # ...and a comment line separates two rows just as well, because the block scanner drops `#`
    # rows while still advancing the line counter. Without this arm the refusal would be a ban on
    # commenting a pin row rather than a merge property.
    _cp.write_text(BASE_CONF + "\nCELLS:\n  py.file  kebab\n\n  py.function  snake\n\n"
                              "PINS:\n  py.file.conv  7\n  # drained by TOOL-x-1\n"
                              "  py.function.debt  0\n", encoding="utf-8", newline="\n")
    check("S10 green: a COMMENT line separates two pin rows too",
          _lc.load_conf(_cp)["PINS"] == {"py.file.conv": 7, "py.function.debt": 0}, "")

    # AC4 — the regression arm on widening BLOCK_KEYS: an unlisted header must still refuse.
    _cp.write_text(BASE_CONF + "\nFOO:\n  bar baz\n", encoding="utf-8", newline="\n")
    try:
        _lc.load_conf(_cp)
        _msg = "<NO REFUSAL>"
    except _lc.ConfError as _e:
        _msg = str(_e)
    check("AC4: an unknown block header still refuses after BLOCK_KEYS widened",
          "'FOO:'" in _msg, _msg)

    # A declaration written BEFORE these blocks existed parses exactly as it did: an absent block
    # resolves to its empty container rather than to a refusal.
    _cp.write_text(BASE_CONF, encoding="utf-8", newline="\n")
    _c = _lc.load_conf(_cp)
    check("migration: a conf with no CELLS/PINS parses, both empty",
          _c["CELLS"] == {} and _c["PINS"] == {}, repr((_c.get("CELLS"), _c.get("PINS"))))

    # ---- the reader's remaining unarmed refusals -------------------------------------------------
    #
    # A REVERT SWEEP FOUND EACH OF THESE GREEN WITH ITS `raise` REMOVED. Every needle below names
    # the offending TOKEN as well as the rule, because this module also refuses a non-alphabetic
    # CANON representative and a non-alphabetic CANON alternative: an arm matching only
    # "alphabetic", or only "LANGS", cannot tell which refusal fired.

    # The unreadable declaration. It is the one refusal here with no line to name, so the arm asserts
    # the FILE instead — a message that dropped the path would leave the reader saying only that
    # something, somewhere, could not be read.
    _missing = Path(_td) / "no-such-declaration.conf"
    try:
        _lc.load_conf(_missing)
        _msg = "<NO REFUSAL>"
    except _lc.ConfError as _e:
        _msg = str(_e)
    check("reader red: an unreadable declaration refuses, naming the file it could not read",
          "cannot read" in _msg and "no-such-declaration.conf" in _msg, _msg)

    # A non-alphabetic VERBS key. The verb table is a CLOSED set of words the corpus is graded
    # against; a row keyed `b3ild` would enter that set and grade names by a token no gloss can
    # define. `_parse_verbs` splits its own rows, so this red is appended INSIDE the VERBS block
    # rather than added as a second one.
    _cp.write_text(BASE_CONF + "  b3ild   not a word — NOT `build`\n", encoding="utf-8",
                   newline="\n")
    try:
        _lc.load_conf(_cp)
        _msg = "<NO REFUSAL>"
    except _lc.ConfError as _e:
        _msg = str(_e)
    check("reader red: a non-alphabetic VERBS key refuses as a VERB, naming the token",
          "a verb must be alphabetic" in _msg and "'b3ild'" in _msg, _msg)
    check("reader red: ...and is NOT the CANON refusal, which says the same word",
          "CANON" not in _msg, _msg)

    # The two PATTERNS row-key halves, each refused by its own rule. Both rows are otherwise
    # well-formed — one capturing group, a compilable regex — so the only thing either arm can be
    # observing is the key check it is named for.
    # The last two rows were not on the sweep's list; they sit one and four lines from the two that
    # were, in the same parser, and were unarmed for the same reason. Each `_want` names its BLOCK,
    # because `CELLS` and `PINS` refuse a bad row key and an empty value with sentences of the same
    # shape and an arm matching only "row key is" cannot tell the three apart.
    for _label, _row, _want in (
            ("a pattern-set id outside `[A-Za-z0-9_-]+`", r"  b@d.functions  ^\s*fn\s+(\w+)",
             "pattern-set id 'b@d'"),
            ("an extractor part outside the closed set", r"  ts-regex.frobs  ^\s*fn\s+(\w+)",
             "unknown extractor part 'frobs'"),
            ("a row key that is not <pattern-set-id>.<part>", r"  functions  ^\s*fn\s+(\w+)",
             "a PATTERNS row key is"),
            ("a row declaring no regex at all", "  ts-regex.functions",
             "PATTERNS row 'ts-regex.functions' declares no regex"),
    ):
        _cp.write_text(BASE_CONF + "\nPATTERNS:\n" + _row + "\n", encoding="utf-8", newline="\n")
        try:
            _lc.load_conf(_cp)
            _msg = "<NO REFUSAL>"
        except _lc.ConfError as _e:
            _msg = str(_e)
        except Exception as _e:  # noqa: BLE001 — see the LANGS arms below for why this is caught
            _msg = f"<{type(_e).__name__} instead of ConfError: {_e}>"
        check(f"reader red: {_label} refuses, naming the offending part of the row",
              _want in _msg, _msg)

# The `LANGS` refusals, called directly. `check_declaration` only reaches `langs()` when a CELLS
# block exists, so a declaration carrying neither would carry a malformed LANGS all the way to the
# engine's dispatcher — and an unrecognised MODE arriving there is a coverage claim nobody made:
# `parser`, `probe` and `dark` mean three different things about what a green run proves, and a
# fourth word means none of them while still reporting a clean scan.
for _label, _langs, _want in (
        ("a LANGS entry that is not <ext>:<pattern-set-id>:<mode>", "py:python-ast",
         "LANGS entry must be"),
        ("a LANGS entry carrying a FOURTH field", "py:python-ast:parser:extra",
         "LANGS entry must be"),
        ("an unrecognised LANGS mode", "py:python-ast:skim", "LANGS mode must be"),
):
    # ANY exception that is not a ConfError is caught and scored as a FAILED arm rather than left to
    # propagate. Removing the first refusal below does not make `langs` permissive — it makes the
    # very next line unpack a two-element list into three names — and an unhandled ValueError would
    # red this suite with a traceback naming a line in the reader instead of the arm that knows
    # which refusal went missing.
    try:
        _lc.langs({"LANGS": _langs})
        _msg = "<NO REFUSAL>"
    except _lc.ConfError as _e:
        _msg = str(_e)
    except Exception as _e:  # noqa: BLE001
        _msg = f"<{type(_e).__name__} instead of ConfError: {_e}>"
    check(f"reader red: {_label} refuses, naming the offending entry",
          _want in _msg and repr(_langs) in _msg, _msg)

# ...and the green counterpart, so none of the three above is passing because `langs` reds on
# everything. `dark` with an empty pattern-set id is the shape the reds must not have swallowed.
check("LANGS green: a well-formed declaration still parses to its triples",
      _lc.langs({"LANGS": "py:python-ast:parser conf::dark"})
      == [("py", "python-ast", "parser"), ("conf", "", "dark")],
      repr(_lc.langs({"LANGS": "py:python-ast:parser conf::dark"})))

# AC2 + AC6 END TO END, through the engine rather than through the reader, because those two
# criteria are written against `lexicon.py --check`.
code, out = run_case({"core/a.py": "def build_index():\n    pass\n"},
                     BASE_CONF + "\nCELLS:\n  rs.function  snake\n")
check("AC2: an undeclared CELLS extension reds --check by name",
      code != 0 and "rs" in out and "LANGS does not declare" in out, out)
code, out = run_case({"core/a.py": "def build_index():\n    pass\n"},
                     BASE_CONF + "\nCELLS:\n  py.function  snake\n")
check("AC2 green: ...and it greens once LANGS declares it", code == 0, out)

code, out = run_case({"core/a.py": "def build_index():\n    pass\n"},
                     BASE_CONF + "\nCELLS:\n  py.file  kebab\n\nPINS:\n  py.function.conv  0\n")
check("AC6: a PINS row with no CELLS row reds --check by cell",
      code != 0 and "py.function" in out and "has no CELLS row" in out, out)
code, out = run_case({"core/a.py": "def build_index():\n    pass\n"},
                     BASE_CONF + "\nCELLS:\n  py.file  kebab\n\n  py.function  snake\n\n"
                                 "PINS:\n  py.function.conv  0\n")
check("AC6 green: ...and it greens once the CELLS row is added", code == 0, out)

# ---- AC10: the pin is a TWO-SIDED equality ------------------------------------------------------
# One offender in the fixture corpus. The pin is walked one step in each direction, and BOTH steps
# must red: a count that FALLS was silent before this unit, which is how a pin sits eleven moves
# above a corpus that already drained under it.
_U4 = {"core/a.py": "def frobnicate_index():\n    pass\n"}
code, out = run_case(_U4, BASE_CONF.replace('VERB_OFFENDER_PIN="0"', 'VERB_OFFENDER_PIN="1"'))
check("AC10 control: offenders == pin is green", code == 0, out)
code, out = run_case(_U4, BASE_CONF.replace('VERB_OFFENDER_PIN="0"', 'VERB_OFFENDER_PIN="0"'))
check("AC10 rise: a count ABOVE the pin reds and names the offenders",
      code != 0 and "over pin 0" in out and "frobnicate_index" in out, out)
code, out = run_case(_U4, BASE_CONF.replace('VERB_OFFENDER_PIN="0"', 'VERB_OFFENDER_PIN="2"'))
check("AC10 fall: a count BELOW the pin reds too",
      code != 0 and "UNDER pin 2" in out, out)
check("AC10 fall: ...and prints the exact replacement row to paste",
      'VERB_OFFENDER_PIN="1"' in out, out)

# ---- AC5: two branches draining DIFFERENT pin rows merge clean ----------------------------------
# The property fork F1 ratified option (c) for. It is a standing arm that performs the merge, not a
# one-time measurement -- but its INPUT is a block this arm writes, so it merges clean however dense
# the tracked declaration becomes and it can never observe a later tidying edit. That hazard is
# S10's refusal above, over the tracked file, on a leg with no guard.
with build_scratch_dir() as _td:
    _r = Path(_td)
    _base = ("CELLS:\n"
             "  py.file  kebab\n\n  py.function  snake\n\n  py.type  pascal\n\n"
             "PINS:\n"
             "  py.file.conv  7\n\n  py.function.debt  9\n\n  py.type.conv  4\n")
    _cf = _r / ".lexicon.conf"
    _cf.write_text(_base, encoding="utf-8", newline="\n")
    subprocess.run(["git", "init", "-q", "--template=", "-b", "main"], cwd=_r, check=True, capture_output=True)
    subprocess.run(["git", "add", "-A"], cwd=_r, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-qm", "base"], cwd=_r, check=True, capture_output=True)
    # ADJACENT CELLS -- the likeliest concurrent pair, because related cells sit together, and the
    # pair a dense block conflicts on.
    for _br, _old, _new in (("drainA", "py.file.conv  7", "py.file.conv  6"),
                            ("drainB", "py.function.debt  9", "py.function.debt  8")):
        subprocess.run(["git", "checkout", "-q", "-b", _br, "main"], cwd=_r, check=True,
                       capture_output=True)
        _cf.write_text(_base.replace(_old, _new), encoding="utf-8", newline="\n")
        subprocess.run(["git", "commit", "-qam", _br], cwd=_r, check=True, capture_output=True)
    subprocess.run(["git", "checkout", "-q", "drainA"], cwd=_r, check=True, capture_output=True)
    _m = subprocess.run(["git", "merge", "--no-edit", "drainB"], cwd=_r, capture_output=True,
                        text=True)
    _merged = _cf.read_text(encoding="utf-8")
    check("AC5: two branches draining ADJACENT cells merge with no conflict",
          _m.returncode == 0 and "<<<<<<<" not in _merged,
          f"rc={_m.returncode} {_m.stdout}{_m.stderr}")
    check("AC5: ...and BOTH drains survive the merge",
          "py.file.conv  6" in _merged and "py.function.debt  8" in _merged, _merged)

# ---- TOOL-aSurfacedLexicon-5: the convention predicate -------------------------------------------
#
# THE FORM TABLE IS GATED AS A TABLE, not on the one spelling that happened to be typed first, and
# every row carries a NEGATIVE. A form asserted only by what it matches cannot be told apart from a
# looser form that also matches it — `^[a-z].*$` passes every positive `snake` row in this block and
# is not snake. The negatives are the whole predicate.
from subtokens import check_convention, classify, read_core, read_stem  # noqa: E402

for _form, _yes, _no in (
        ("snake", ("build_index", "run", "x2"), ("buildIndex", "Build_Index")),
        ("screaming", ("PIN_KEYS", "RUN"), ("Pin_Keys", "pin_keys")),
        ("camel", ("buildIndex", "run"), ("BuildIndex", "build_index")),
        ("pascal", ("BuildIndex", "Run"), ("buildIndex", "Build_Index")),
        ("kebab", ("check-arms", "run"), ("checkArms", "check_arms")),
        ("dot", ("gate.legs", "run"), ("Gate.Legs", "gate_legs")),
):
    for _n in _yes:
        check(f"form {_form} matches {_n}", _form in classify(_n), repr(sorted(classify(_n))))
    for _n in _no:
        check(f"form {_form} does NOT match {_n}", _form not in classify(_n),
              repr(sorted(classify(_n))))

# AC8 — the SET contract at the seam, not only through the report. `run` satisfying four forms at
# once is the whole reason `classify` returns a set: a single-label classifier would have to pick one
# and report a violation against the other three.
check("AC8: classify('run') is set-valued and holds snake, camel and kebab",
      {"snake", "camel", "kebab"} <= classify("run"), repr(sorted(classify("run"))))
check("AC8: classify('_build_index') strips the affix and holds snake",
      "snake" in classify("_build_index"), repr(sorted(classify("_build_index"))))
check("the affix strip is why: without it __init__ would be a snake violation",
      "snake" in classify("__init__") and read_core("__init__") == "init", read_core("__init__"))

# S6 — the stem splits at the FIRST dot. The last-dot alternative is what would red every compound
# extension in the tree, so the arm asserts the property rather than one filename.
for _base, _stem in (("map_extractors.template.py", "map_extractors"),
                     ("check-arms.test.sh", "check-arms"),
                     ("plain", "plain"),
                     (".gitignore", "")):
    check(f"read_stem({_base!r}) is {_stem!r}", read_stem(_base) == _stem, read_stem(_base))

# AC10 second arm — the empty core, called directly. `def _():` is legal Python and the classifier
# has nothing to grade, which is AMBIGUOUS and not a skip. Its in-corpus population is NOT zero: nine
# tracked files in this repo have a dot-leading basename and therefore an empty first-dot stem, so
# the same verdict fires on a filename the day one of those cells is armed.
check("AC10: read_core('_') is the empty string", read_core("_") == "", repr(read_core("_")))
check("AC10: an EMPTY core is AMBIGUOUS, not a fall-through that prints nothing",
      check_convention("_", "snake")[0] == "AMBIGUOUS", repr(check_convention("_", "snake")))
check("AC5: a NON-empty core satisfying nothing is AMBIGUOUS too",
      check_convention("FAMILY_of", "snake")[0] == "AMBIGUOUS",
      repr(check_convention("FAMILY_of", "snake")))
check("AMBIGUOUS never says VIOLATION", "VIOLATION" not in check_convention("_", "snake")[1])
check("a VIOLATION names what the name DOES satisfy",
      check_convention("loadUserData", "snake") == (
          "VIOLATION", "VIOLATION  loadUserData  satisfies camel, not snake"),
      repr(check_convention("loadUserData", "snake")))
# ...and it names ALL of them, comma-joined and sorted. FOUND BY STAGING THE BREAK: with only the
# single-form `loadUserData` and `user_record` arms above, replacing the join with `sorted(forms)[0]`
# left this whole file GREEN — a message arm that cannot fail on the one input shape it exists for.
check("a VIOLATION names EVERY form the name satisfies, not just the first",
      check_convention("run", "pascal") == (
          "VIOLATION", "VIOLATION  run  satisfies camel, dot, kebab, snake, not pascal"),
      repr(check_convention("run", "pascal")))
check("SATISFIED is membership, NOT being the set's only member",
      check_convention("run", "kebab")[0] == "SATISFIED" and len(classify("run")) > 1,
      repr(sorted(classify("run"))))

# END TO END through the engine, which is where AC1, AC2, AC5 and AC10 are written.
_CELL_PY = BASE_CONF + "\nCELLS:\n  py.function  snake\n\n  py.type  pascal\n"
_CLEAN = {"core/a.py": "def build_index():\n    pass\n\n\nclass BuildIndex:\n    pass\n"}
code, out = run_case(_CLEAN, _CELL_PY)
check("cells green: a conforming corpus passes both cells", code == 0, out)
check("...and the row is printed on GREEN with its population",
      "py.function.conv 0 of 1" in out and "py.type.conv 0 of 1" in out, out)

code, out = run_case({"core/a.py": "def loadUserData():\n    pass\n"}, _CELL_PY)
check("AC1: a camelCase function reds a snake cell",
      code != 0 and "VIOLATION  loadUserData  satisfies camel, not snake" in out, out)
code, out = run_case({"core/a.py": "class user_record:\n    pass\n"}, _CELL_PY)
check("AC2: a snake_case class reds a pascal cell",
      code != 0 and "VIOLATION  user_record  satisfies snake, not pascal" in out, out)
code, out = run_case({"core/a.py": "def FAMILY_of():\n    pass\n"}, _CELL_PY)
check("AC5: a name satisfying NO form reds as AMBIGUOUS",
      code != 0 and "AMBIGUOUS  FAMILY_of" in out, out)
code, out = run_case({"core/a.py": "def _():\n    pass\n"}, _CELL_PY)
check("AC10: an EMPTY core reds as AMBIGUOUS through the engine",
      code != 0 and "AMBIGUOUS  _ " in out, out)
check("AC10: ...and NOT as a VIOLATION, and NOT by printing nothing",
      "VIOLATION" not in out and "py.function.conv 1 of 1" in out, out)

# The FILE cell, and with it the dot-leading basename. `run_case` writes `.lexicon.conf` into the
# fixture and stages it, so the fixture's own declaration IS the empty-stem instance — the same shape
# as this repo's nine tracked dotfiles, exercised rather than described.
code, out = run_case(_CLEAN, BASE_CONF + "\nCELLS:\n  conf.file  kebab\n")
check("a dot-leading basename stems to nothing and reds AMBIGUOUS on a file cell",
      code != 0 and ".lexicon.conf" in out and "AMBIGUOUS" in out, out)
code, out = run_case({**_CLEAN, "core/loadUser.py": "def build_x():\n    pass\n"},
                     BASE_CONF + "\nCELLS:\n  py.file  snake\n")
check("a file cell grades the BASENAME, not the path",
      code != 0 and "VIOLATION  loadUser  satisfies camel, not snake" in out, out)

# AC6 — the TEETH, observed as the printed line rather than as the figure behind it. A cell that
# prints a violation count and nothing else is indistinguishable from a cell that cannot fail, so
# the arm is a predicate over every `.conv` row in the output. It is staged against a copy of that
# output with the teeth clause deleted, because a predicate nobody has seen fail is an assertion
# about nothing.
_conv_rows = [ln for ln in out.splitlines() if ".conv " in ln and " of " in ln]
_teeth_ok = bool(_conv_rows) and all(" teeth " in ln for ln in _conv_rows)
check("AC6: every armed cell row carries a teeth figure beside its count", _teeth_ok,
      repr(_conv_rows))
_stripped = [ln.split(" teeth ")[0] for ln in _conv_rows]
check("AC6: ...and that same predicate REDS on a row with the teeth clause removed",
      not all(" teeth " in ln for ln in _stripped), repr(_stripped))

code, out = run_case(_CLEAN, BASE_CONF + "\nCELLS:\n  py.function  camel\n")
check("AC6: the teeth report what the OTHER conventions would fail",
      "teeth" in out and "camel=" not in out.split("teeth")[1].split("\n")[0], out)

# ---- TOOL-aSurfacedLexicon-6: the cell refusals and the per-cell population report ---------------
#
# The `constant` surface now HAS a population rule, so the arm that used to assert it announced
# itself as UNEXERCISED is retired here rather than left asserting an absence this unit filled.
_CONSTS = {"core/a.py": "PUBLIC_ONE = 1\n_private = 2\nA, B = 3, 4\n_d = {}\n_d['k'] = 5\n"
                        "TYPED: int = 6\n\n\ndef build_x():\n    LOCAL_ONLY = 7\n    return LOCAL_ONLY\n"}
code, out = run_case(_CONSTS, BASE_CONF + "\nCELLS:\n  py.constant  screaming\n  py.function  dark\n")
check("S5: a constant cell grades the PUBLIC SIMPLE targets and narrows from every bound target",
      code == 0 and "py.constant.conv 0 of 2" in out and "population 2 of 6" in out, out)
check("S5: ...and it names its population RULE beside the count",
      "(rule: public simple module-body assignments)" in out, out)

# The counting rule is the load-bearing half, so each clause of it gets an arm rather than the
# aggregate alone. `d['k'] = 5` binds nothing, `_private` and the tuple targets are excluded from
# the GRADED population but counted in the denominator, and a function-body assignment is invisible.
code, out = run_case({"core/a.py": "D = {}\nD['k'] = 1\nD.attr = 2\n"},
                     BASE_CONF + "\nCELLS:\n  py.constant  screaming\n")
check("S5: a subscript or attribute target binds no name and is not counted",
      "population 1 of 1" in out, out)
code, out = run_case({"core/a.py": "loadUser = 1\n"},
                     BASE_CONF + "\nCELLS:\n  py.constant  screaming\n")
check("AC9: a public module-body assignment that is not SCREAMING reds the constant cell",
      code != 0 and "VIOLATION  loadUser  satisfies camel, not screaming" in out, out)

# AC1 / S2 — DEAD CELL. An armed cell whose population rule selects NOTHING is a refusal now; the
# shipped tree printed that same fact as a report for the whole life of the declaration and nothing
# ever acted on it.
_NOTYPES = {"core/a.py": "def build_x():\n    pass\n"}
code, out = run_case(_NOTYPES, BASE_CONF + "\nCELLS:\n  py.type  pascal\n")
check("AC1: an armed cell with a ZERO population reds as DEAD CELL",
      code != 0 and "DEAD CELL — `py.type`" in out, out)
check("AC1: ...and the refusal names the population RULE that selected nothing",
      "every extracted type definition" in out, out)
code, out = run_case(_NOTYPES, BASE_CONF)
check("AC1 green: ...and with the row removed the same corpus exits 0", code == 0, out)

# A `dark` row is EXEMPT by construction: its population is zero because nothing extracts it, and
# redding it would make the honest declaration the failing one. Staged against the arm above, which
# reds the identical corpus one convention away.
code, out = run_case(_NOTYPES, BASE_CONF + "\nCELLS:\n  py.type  dark\n  py.function  dark\n")
check("AC1: a DARK cell at zero population is exempt from DEAD CELL",
      code == 0 and "DEAD CELL — " not in out and "py.type.conv dark" in out, out)

# The other exemption, and it is why the INERT DECLARATION report one arm over still means what it
# says: an extension the corpus carries NO file of cannot prove a cell dead. `ts` is declared and
# this fixture writes no `.ts` file at all.
_TSCONF = BASE_CONF.replace('LANGS="py:python-ast:parser conf::dark"',
                            'LANGS="py:python-ast:parser ts:ts-regex:probe conf::dark"')
code, out = run_case(_CLEAN, _TSCONF + "\nCELLS:\n  ts.function  camel\n"
                     "  py.function  dark\n  py.type  dark\n"
                     "\nPATTERNS:\n  ts-regex.functions  ^fn ([a-z]+)\n")
check("AC1: a cell on an INERT extension is exempt from DEAD CELL, like its sibling report",
      code == 0 and "DEAD CELL — " not in out and "INERT DECLARATION" in out, out)

# AC7 — DEAD PROBE is NOT subsumed. It sees an armed EXTENSION with no definitions at all, which is
# a population no CELLS row need exist for; fork F1 keeps both and this arm is what proves the newer
# refusal did not quietly replace the older one.
code, out = run_case({"core/a.py": "X = 1\n"}, BASE_CONF + "\nCELLS:\n  py.constant  screaming\n")
check("AC7: DEAD PROBE still fires beside DEAD CELL, on a population DEAD CELL cannot see",
      code != 0 and "DEAD PROBE" in out and "DEAD CELL — " not in out, out)

# AC3 / AC6 / S7 — THE REPORT'S LIVENESS. One printed row per parsed CELLS row, dark included, and
# the parity is asserted against the declaration rather than against a number typed here.
_THREE = (BASE_CONF + "\nCELLS:\n  py.function  snake\n\n  py.type  dark\n\n"
          "  py.constant  screaming\n")
code, out = run_case(_CONSTS, _THREE)
# The pin-replacement line carries `.conv ` too, so the row filter is the same discriminator the
# teeth arm above uses: a REPORT row is the one carrying a population, `N of M`.
_rows = [ln for ln in out.splitlines()
         if ln.startswith("lexicon: ") and ".conv " in ln and " of " in ln]
check("AC3: the report prints one row per CELLS row, dark rows included",
      code == 0 and len(_rows) == 3, f"{code}: {_rows}")

# AC4 — every printed row carries its rule, staged against a copy of the same output with the clause
# deleted, because a predicate nobody has seen fail is an assertion about nothing.
check("AC4: every printed cell row carries a population rule beside its count",
      bool(_rows) and all("(rule: " in ln for ln in _rows), repr(_rows))
check("AC4: ...and that same predicate REDS on a row with the rule clause removed",
      not all("(rule: " in ln.split(" (rule: ")[0] for ln in _rows),
      repr([ln.split(" (rule: ")[0] for ln in _rows]))

# AC6 — the row source emptied from INSIDE the engine. A declaration with rows whose report builds
# none is the empty table under a green line this assertion exists to make impossible.
code, out = run_case(_CONSTS, _THREE,
                     patch=('    cells = conf.get("CELLS") or {}', "    cells = {}"))
check("AC6: a report that builds NO rows against a non-empty declaration REFUSES",
      code != 0 and "DEAD CELL REPORT" in out and "carries 3 CELLS row(s)" in out, out)
code, out = run_case(_CONSTS, _THREE,
                     patch=("    for cell in order:\n", "    for cell in order[1:]:\n"))
check("AC6: ...and so does a report that drops ONE row while printing the others",
      code != 0 and "DEAD CELL REPORT" in out and "the report built 2" in out, out)

# S7's OWN BOUNDARY, stated as an arm rather than as prose: a declaration carrying no CELLS block is
# a legal inert state and must NOT red, or every tree that installed this kit before the block
# existed reds on upgrade.
code, out = run_case(_CLEAN, BASE_CONF)
check("S7: a declaration with NO CELLS block is inert, not a DEAD CELL REPORT",
      code == 0 and "DEAD CELL REPORT" not in out, out)

# A declarable surface with no population rule is a REFUSAL, not a skip. Staged by deleting the rule
# row from the copied engine, which is the only way to reach a state the closed sets forbid.
code, out = run_case(_CONSTS, BASE_CONF + "\nCELLS:\n  py.constant  screaming\n",
                     patch=('    "constant": (scan_module_constants, '
                            '"public simple module-body assignments"),\n', ""))
check("a declarable surface carrying no population rule REDS as UNRULED SURFACE",
      code != 0 and "UNRULED SURFACE" in out and "py.constant" in out, out)

# AC2 / S1 — UNDECLARED CELL. It landed REPORT-ONLY behind a default-OFF constant and
# TOOL-aSurfacedLexicon-12 ARMED it with the full matrix, so the two halves swapped which one needs
# staging: the refusal is now the shipped behaviour and runs unpatched, and the report-only half is
# reached by patching the constant back OFF. Both are still observed, which is the whole point of
# writing them as a pair — an arm that only ever saw one of them proves nothing about the other.
_JS = BASE_CONF.replace('LANGS="py:python-ast:parser conf::dark"',
                        'LANGS="py:python-ast:parser js:js-regex:probe conf::dark"')
_MATRIX = (_JS + "\nCELLS:\n  py.function  snake\n\n  py.type  pascal\n\n  js.function  camel\n")
_JSFILES = {**_CLEAN, "web/a.js": "function loadThing() {}\n"}
code, out = run_case(_JSFILES, _MATRIX)
check("AC2 green: a complete matrix over the extracted space names no undeclared cell",
      code == 0 and "UNDECLARED CELL — 0 extracted population(s)" in out, out)
code, out = run_case({**_JSFILES, "web/b.js": "class Cap {}\n"}, _MATRIX)
check("AC2: an extracted population with no CELLS row REFUSES, naming js.type",
      code != 0 and "UNDECLARED CELL (an extracted population" in out and "js.type at 1" in out,
      out)
check("AC2: ...and the report states what it does NOT check",
      "NOT CHECKED by that list — the `file` and `constant` surfaces" in out, out)
code, out = run_case({**_JSFILES, "web/b.js": "class Cap {}\n"}, _MATRIX,
                     patch=("UNDECLARED_CELL_ARMED = True", "UNDECLARED_CELL_ARMED = False"))
check("AC2: ...and with the promotion constant forced back OFF it only REPORTS",
      code == 0 and "js.type at 1" in out and "[reported, not a refusal]" in out, out)

# THE ARMED REFUSAL'S OWN BOUNDARY, and it is the same one the DEAD CELL REPORT arm above draws: a
# declaration carrying NO `CELLS` block is a legal inert state and must not red, or arming this
# promotes every adopter that installed the kit before cells existed straight to a broken bar. The
# pair is what makes it a boundary rather than a hole — the same corpus reds the moment ONE cell is
# declared, because from there the matrix is the owner's and an incomplete one is a real gap.
# TOOL-aSurfacedLexicon-12.
code, out = run_case(_JSFILES, _JS)
check("a declaration with NO CELLS block does not fire the armed UNDECLARED CELL refusal",
      code == 0 and "py.function at 1" in out and "[reported, not a refusal]" in out, out)
code, out = run_case(_JSFILES, _JS + "\nCELLS:\n  py.function  snake\n")
check("...and the SAME corpus reds once one cell is declared and js.function is not",
      code != 0 and "UNDECLARED CELL (an extracted population" in out
      and "js.function at 1" in out, out)

# AC5 — THE DECLARATION'S OWN COMMENT. It is the carrier of the three readings and the counting rule
# that produced them, and the armed row's figure is asserted against it rather than typed here, so
# the arm moves with the corpus instead of pinning it. GUARDED and the skip ANNOUNCES itself: an
# adopter's conf declares no `py.constant` row and this arm has nothing to grade there.
_ROOT_CONF = KIT.parent.parent / ".lexicon.conf"
_conf_text = _ROOT_CONF.read_text(encoding="utf-8") if _ROOT_CONF.exists() else ""
# THE GUARD READS A DECLARED ROW, NOT THE FILE TEXT. `"py.constant" in _conf_text` was true of a
# conf that only MENTIONS the cell in a comment, so these arms ran against a cell the declaration
# had turned OFF and failed on an empty report row rather than skipping. Found at the landing merge
# of TOOL-aSurfacedLexicon, where the cell was un-armed because its population had grown to include
# record artifacts (TOOL-aSurfacedLexicon-23). The skip branch below was ALREADY WRITTEN and says
# what went unexercised; only its condition was wrong, which is the whole distance between an
# announced skip and a red. A declared row is INDENTED and carries a convention; every mention in a
# comment starts with `#`, so the anchored form tells them apart without parsing the block.
if re.search(r"^[ \t]+py\.constant[ \t]+[A-Za-z]", _conf_text, re.M):
    _armed = [ln for ln in _r.stdout.splitlines() if "py.constant.conv " in ln]
    _figs = re.search(r"population (\d+) of (\d+)", _armed[0]) if _armed else None
    check("AC5: the constant cell's comment carries the counting rule that produced its numbers",
          "module BODY statements only" in _conf_text and "AnnAssign" in _conf_text
          and "Starred" in _conf_text, _ROOT_CONF.name)
    check("AC5: ...and the command that re-derives them",
          f"python {PFX}{KIT_NAME}/lexicon.py --check" in _conf_text, _ROOT_CONF.name)
    # EACH FIGURE IS READ FROM THE ROW THAT OWNS IT, never searched for in the file. A bare
    # substring over the whole comment is green on any conf that happens to carry those digits
    # anywhere, and a falsified denominator survived exactly that — some other line held the
    # number. The graded count is the ARMED row's own; the denominator is the WIDEST reading's
    # graded count, which is what the rule narrows from.
    _armed_row = re.search(r"^#.*<-- ARMED\s+(\d+) graded", _conf_text, re.M)
    _wide_row = re.search(r"^#\s+every module-body target.*?(\d+) graded", _conf_text, re.M)
    check("AC5: ...and the ARMED row states the graded figure `--check` prints",
          bool(_figs) and bool(_armed_row) and _armed_row.group(1) == _figs.group(1),
          f"{_armed} vs row {_armed_row.group(1) if _armed_row else '(no ARMED row)'}")
    check("AC5: ...and the WIDEST reading's row states the denominator it prints",
          bool(_figs) and bool(_wide_row) and _wide_row.group(1) == _figs.group(2),
          f"{_armed} vs row {_wide_row.group(1) if _wide_row else '(no widest row)'}")
    check("AC5: ...and so do the two readings it was chosen OVER",
          _conf_text.count(" graded, ") == 3, f"{_conf_text.count(' graded, ')} reading(s)")
else:
    print("lexicon selftest SKIP — AC5's conf-comment arms: the repo-root .lexicon.conf declares "
          "no `py.constant` cell, so there is no comment to grade. Four arms unexercised.")

# A `dark` cell is a declared refusal to grade, and it too prints rather than vanishing.
code, out = run_case({"core/a.py": "def loadUserData():\n    pass\n"},
                     BASE_CONF + "\nCELLS:\n  py.function  dark\n")
check("a dark cell grades nothing and says so, and does not red", code == 0 and "dark" in out, out)

# The `conv` pin is the same TWO-SIDED equality the other pins carry.
code, out = run_case({"core/a.py": "def loadUserData():\n    pass\n"},
                     BASE_CONF + "\nCELLS:\n  py.function  snake\n\nPINS:\n  py.function.conv  1\n")
check("a declared conv pin equal to the count is green", code == 0, out)
code, out = run_case(_CLEAN, BASE_CONF + "\nCELLS:\n  py.function  snake\n\n"
                                         "PINS:\n  py.function.conv  1\n")
check("a conv count BELOW its declared pin reds and prints the replacement row",
      code != 0 and "py.function.conv  0" in out, out)

# ---- TOOL-aSurfacedLexicon-9: the owner-declarable PATTERNS block --------------------------------
#
# THE FIXTURE ARMS A LANGUAGE THIS KIT DOES NOT SHIP, which is the whole capability. `ts-regex` is
# not in `PATTERN_SETS` and is not becoming one: choosing TypeScript regexes on an adopter's behalf
# is the ruling this kit defers to the owner who has that corpus. So every arm below runs through the
# DECLARATION and none of them through a second shipped set.
#
# The `ts` CELLS rows cost one line each and buy order-independence: the (extension, surface) matrix
# reds an UNDECLARED cell with a non-empty population once that arm is promoted from a report, and
# this fixture's `ts.function` population is non-empty by construction. They declare `camel` and
# `pascal` rather than `snake` — those are the conventions the fixture's own TypeScript actually
# uses, so the arming moves no verdict here and both cells sit at zero against a zero pin.
_TS_PATTERNS = (
    "\nPATTERNS:\n"
    r"  ts-regex.functions  ^\s*(?:export\s+)?function\s+([A-Za-z_$][\w$]*)" "\n"
    r"  ts-regex.types      ^\s*(?:export\s+)?(?:interface|class)\s+([A-Za-z_$][\w$]*)" "\n"
)
#: `py.function  dark` is not decoration. The fixture corpus carries `core/a.py`, so its `py.function`
#: population is non-empty, and since TOOL-aSurfacedLexicon-12 armed `UNDECLARED_CELL_ARMED` a
#: declaration that opens a `CELLS` block owes a row for every surface it extracts. `dark` is the
#: row that declares "not graded here", which is what these arms mean: they are about `ts`.
_TS_CELLS = "\nCELLS:\n  ts.function  camel\n  ts.type      pascal\n  py.function  dark\n"
_TS_BASE = BASE_CONF.replace('LANGS="py:python-ast:parser conf::dark"',
                             'LANGS="py:python-ast:parser conf::dark ts:ts-regex:probe"')
TS_CONF = _TS_BASE + _TS_PATTERNS + _TS_CELLS
TS_FILES = {
    "core/a.py": "def build_x():\n    pass\n",
    "web/widget.ts": ("export function buildWidget(a: number): number { return a }\n"
                      "export interface WidgetSpec { id: string }\n"),
}
_armed_of = lambda o: re.search(r"coverage — armed (\d+) of (\d+)", o)   # noqa: E731

# AC7, first half — the SHIPPED refusal, with the LANGS triple and NO extractor rows. This is the
# state every adopter of an unshipped language is in today, and it is the reason the block exists:
# the language is declared, no set answers it, and the walk refuses one line before any predicate.
code, out = run_case(TS_FILES, _TS_BASE)
check("PATTERNS absent: a LANGS row naming an unshipped set is still refused",
      code != 0 and "does not ship" in out and "'ts-regex'" in out, out)
_before = _armed_of(out)

# AC7, second half, and AC1 — the SAME command over the SAME files, with the two rows added and
# NOTHING else changed. The coverage numerator is what site `:726` decides, and it moves by exactly
# the one file while the denominator does not: the empty diff against the engine is a supporting
# clause, this is the observation.
code, out = run_case(TS_FILES, TS_CONF)
check("AC1: a PATTERNS-declared set grades its language and the run is green", code == 0, out)
_after = _armed_of(out)
check("AC7: the declared extension enters the ARMED coverage numerator",
      bool(_before) and bool(_after)
      and int(_after.group(1)) == int(_before.group(1)) + 1
      and _after.group(2) == _before.group(2),
      f"before={_before and _before.group(0)!r} after={_after and _after.group(0)!r}")
check("AC1: the run names the declared extractor rows",
      "PATTERNS — 2 declared extractor row(s)" in out and "ts-regex.functions" in out, out)
check("a declaration touching no SHIPPED key prints no REPLACES line", "REPLACES" not in out, out)

# AC2 — the offender. The point of arming a language at all: its definitions are graded by the same
# predicate everything else is, and the refusal names the file and the line.
_off = dict(TS_FILES)
_off["web/widget.ts"] = TS_FILES["web/widget.ts"] + "export function frobnicateWidget() {}\n"
code, out = run_case(_off, TS_CONF)
check("AC2: an undeclared leading token in the DECLARED language reds",
      code != 0 and "P1 verb" in out and "frobnicateWidget" in out, out)
check("AC2: the red names the file and the line", "web/widget.ts:3" in out, out)

# AC3 — DEAD PROBE over a DECLARED set. The arm is shipped code and this unit widens its POPULATION:
# before the merge, `scan_corpus` refused the extension one line earlier, so the arm had never
# graded a declared set at all. Which refusal fires is the whole observation.
code, out = run_case(TS_FILES, _TS_BASE + "\nPATTERNS:\n"
                     r"  ts-regex.functions  ^\s*fn\s+([A-Za-z_]\w*)" "\n" + _TS_CELLS)
check("AC3: a declared set that matches NOTHING reds as DEAD PROBE",
      code != 0 and "DEAD PROBE" in out and "ts-regex" in out, out)
check("AC3: and NOT for the unshipped-set reason", "does not ship" not in out, out)

# AC4 — the OTHER zero population, reported differently on purpose. `.ts` is declared, the corpus
# carries none of it, so DEAD PROBE's guard correctly cannot judge it — and silence there is
# indistinguishable from a language being graded.
code, out = run_case({"core/a.py": "def build_x():\n    pass\n"}, TS_CONF)
_inert = [ln for ln in out.splitlines() if "INERT DECLARATION" in ln]
check("AC4: a declaration with no file of that extension is reported INERT",
      bool(_inert) and ".ts=probe" in _inert[0], out)
check("AC4: and is NOT reported as DEAD PROBE", "DEAD PROBE" not in out, out)
check("AC4: INERT is a report, not a refusal", code == 0, out)

# AC9 — a duplicated row key REFUSES rather than taking the last one. A repeated key in a hand-edited
# declaration is a typo far more often than an intent, and last-wins silently retires the row the
# owner believes is live.
code, out = run_case(TS_FILES, _TS_BASE + _TS_PATTERNS
                     + r"  ts-regex.functions  ^\s*fn\s+([A-Za-z_]\w*)" "\n" + _TS_CELLS)
check("AC9: a duplicate PATTERNS row key refuses and names the first line",
      code != 0 and "duplicate row key" in out and "ts-regex.functions" in out, out)

# AC6 — the regex validation, at PARSE time and never as a dropped row. Zero groups raises inside the
# walk with no line number; two groups grades the wrong half of every name it matches and reports a
# clean run. Both become one refusal naming the file and the line.
for _rows, _label, _needle in (
    (r"  ts-regex.functions  ^\s*function\s+[A-Za-z_]\w*", "zero capturing groups", "0 capturing group"),
    (r"  ts-regex.functions  ^(\s*)function\s+([A-Za-z_]\w*)", "two capturing groups", "2 capturing group"),
    (r"  ts-regex.functions  ^\s*function\s+([A-Za-z_]\w*", "an uncompilable regex", "not a Python regex"),
):
    code, out = run_case(TS_FILES, _TS_BASE + "\nPATTERNS:\n" + _rows + "\n")
    check(f"AC6: {_label} refuses", code != 0 and _needle in out, out)
    check(f"AC6: the refusal for {_label} names the line", ".lexicon.conf:" in out, out)

# AC6, through the CLI the bash adopter uses. One reader, two output shapes — a refusal that only
# fired on the engine path would leave `adopt-lexicon.sh` green over a declaration the engine reds.
with build_scratch_dir() as _td:
    _conf = Path(_td) / ".lexicon.conf"
    _conf.write_text(_TS_BASE + "\nPATTERNS:\n"
                     r"  ts-regex.functions  ^\s*function\s+[A-Za-z_]\w*" "\n", encoding="utf-8")
    _r = subprocess.run([sys.executable, str(KIT / "lexicon_conf.py"), "--print-rows", "PATTERNS",
                         str(_conf)], capture_output=True, text=True)
    check("AC6: --print-rows PATTERNS raises the same ConfError, naming the file and the line",
          _r.returncode != 0 and "capturing group" in _r.stderr and ".lexicon.conf:" in _r.stderr,
          _r.stdout + _r.stderr)

# ---- the MERGE itself, which no end-to-end fixture above can distinguish -------------------------
#
# EVERY ARM ABOVE DECLARES A NEW SET, and a per-key merge and a per-set replacement behave
# identically on one of those. The risk this unit actually carries is the merge landing on a SHIPPED
# set, where a per-set replacement silently retires the two keys the owner did not name — an
# extractor grading a smaller population while reporting a clean run. These arms are the gate for
# that, and they FAIL if the merge goes wrong rather than merely exercising it.
_shipped_js = lex.PATTERN_SETS["js-regex"]
_resolved = lex.resolve_pattern_sets(
    {"PATTERNS": {"js-regex.types": re.compile(r"^\s*type\s+([A-Za-z_$][\w$]*)", re.M)}})
check("the merge REPLACES the key the row names",
      [r.pattern for r in _resolved["js-regex"]["types"]] == [r"^\s*type\s+([A-Za-z_$][\w$]*)"],
      f"{_resolved['js-regex']['types']}")
check("the merge leaves the UNNAMED keys of a shipped set standing",
      _resolved["js-regex"]["functions"] == _shipped_js["functions"]
      and _resolved["js-regex"]["imports"] == _shipped_js["imports"],
      f"functions={len(_resolved['js-regex']['functions'])} "
      f"imports={len(_resolved['js-regex']['imports'])}")
check("the merge does NOT mutate the shipped constant",
      [r.pattern for r in lex.PATTERN_SETS["js-regex"]["types"]]
      == [r"^\s*(?:export\s+)?class\s+([A-Za-z_$][\w$]*)"],
      f"{lex.PATTERN_SETS['js-regex']['types']}")

# AC5 — with nothing declared, the resolution IS the shipped mapping. An adopter who writes no block
# is on exactly the previous behaviour, asserted rather than assumed.
check("AC5: no PATTERNS declared resolves to the shipped sets exactly",
      lex.resolve_pattern_sets({}) == lex.PATTERN_SETS, f"{lex.resolve_pattern_sets({})}")

# A set reachable ONLY through the declaration still answers the three-list contract `_probe_defs`
# reads, so a row arming `functions` alone cannot raise a KeyError halfway through a walk.
_partial = lex.resolve_pattern_sets(
    {"PATTERNS": {"ts-regex.functions": re.compile(r"^fn ([a-z]+)", re.M)}})
check("a declared set arming ONE part still carries all three",
      sorted(_partial["ts-regex"]) == ["functions", "imports", "types"],
      f"{sorted(_partial['ts-regex'])}")
check("and its unnamed parts are EMPTY rather than absent",
      _partial["ts-regex"]["types"] == [] and _partial["ts-regex"]["imports"] == [],
      f"{_partial['ts-regex']}")

# ---- TOOL-aSurfacedLexicon-13: the prefix selector, and why these fixtures are SYNTHETIC ---------
#
# THE FIXTURES BELOW ARE SYNTHETIC, deliberately, and the spec says so in as many words. The
# population this mechanism was ruled in FOR has no instance in this tree at all: measured on the
# run that wrote them, zero PascalCase function definitions across all 49 tracked `.py` files and
# zero type definitions across all 8 tracked `.js` files. The 1,072 PascalCase `.tsx` bindings that
# motivated it were measured against an ADOPTER's tree by TOOL-dScaffoldedMirror-13 and are
# unverified here — that tree is outside this build's read-only scope. So four cases have no
# in-repo population to exercise them and are fixtures instead: a parent and its selector
# DISAGREEING, a name matching NO selector, a name matching TWO, and a selector whose subset is
# EMPTY. The routing half IS exercised against the real corpus, by the staged break the build record
# carries; what is synthetic is the population that makes a verdict move.
#
# AC8 is the odd one out and is not about selectors at all: it pins the ARITY of the function entry,
# because the decorator capability arrives beside that shape rather than inside it.

def read_conv_row(out: str, cell: str) -> int:
    """The DENOMINATOR off one `.conv` report row, or `-1` when that row is absent.

    `-1` rather than a raised AttributeError, because the arms below are allowed to FAIL: a regex
    read straight through `.group(1)` turns a missing row into a traceback that kills the summary,
    and every arm after it then goes unexercised and unreported. Found by staging the reverts these
    arms exist for — three of them died that way before the row was ever compared.
    """
    m = re.search(re.escape(cell) + r"\.conv \d+ of (\d+)", out)
    return int(m.group(1)) if m else -1


# AC8 — the frozen entry shape, asserted the way its two out-of-kit consumers read it.
# The drift-audit kit's `drift_report.py` runs `for nm, _ln in got[0]` at two call sites, BOTH outside
# any catch naming `ValueError`, and one of them runs on `drift-audit records` — a leg with no
# guard, so it reds every bar. Widening the pair to carry decorators would raise there uncaught.
# This arm exists so that break is caught in this kit's own selftest first.
_funcs, _types, _imports = _lex.extract_text(
    "@deco\ndef build_x():\n    pass\n\n\nclass BuildY:\n    pass\n", "parser", "python-ast")
check("AC8: every function entry unpacks as EXACTLY two elements",
      bool(_funcs) and all(len(e) == 2 for e in _funcs), repr(_funcs))
check("AC8: ...and the positional unpack drift-audit performs still works",
      [nm for nm, _ln in _funcs] == ["build_x"], repr(_funcs))
check("AC8: ...and a decorated definition is still ONE entry, not two",
      len(_funcs) == 1 and len(_types) == 1, repr((_funcs, _types)))

# The row-key grammar, as a table of shapes rather than on the one row typed first.
for _key, _want in (("py.function", ("py", "function", None, None)),
                    ("py.function+prefix:load", ("py", "function", "prefix", "load")),
                    ("js.type+decorator:route", ("js", "type", "decorator", "route"))):
    # The ConfError is CAUGHT and scored as a failed arm rather than left to propagate. A refusal
    # raised out of a `check(...)` argument kills the interpreter before the summary prints, which
    # turns a named arm failure into a bare traceback and leaves every arm below unexercised.
    try:
        _got = _lc.parse_cell_key(_key)
    except _lc.ConfError as _e:
        _got = f"REFUSED: {_e}"
    check(f"parse_cell_key({_key!r})", _got == _want, repr(_got))
for _key, _frag in (("py.function+wiggly:load", "a CELLS selector is"),
                    ("py.function+prefix", "a CELLS selector is"),
                    ("py.function+prefix:a.b", "is not `[A-Za-z0-9_]+`"),
                    ("py.function+prefix:", "is not `[A-Za-z0-9_]+`"),
                    ("pyfunction+prefix:load", "a CELLS row key is"),
                    ("py.frobnicate+prefix:load", "unknown surface")):
    try:
        _lc.parse_cell_key(_key)
        check(f"a malformed selector key {_key!r} REFUSES", False, "no ConfError raised")
    except _lc.ConfError as _e:
        check(f"a malformed selector key {_key!r} REFUSES naming why", _frag in str(_e), str(_e))

# AC6 — a decorator selector on a PROBE language is a declaration-time refusal naming the language
# AND the mode, rather than a subset that is empty because nothing could ever fill it.
_JSCONF = BASE_CONF.replace('LANGS="py:python-ast:parser conf::dark"',
                            'LANGS="py:python-ast:parser js:js-regex:probe conf::dark"')
with build_scratch_dir() as _td:
    _cp = Path(_td) / "c.conf"
    _cp.write_text(_JSCONF + "\nCELLS:\n  js.function+decorator:route  camel\n",
                   encoding="utf-8", newline="\n")
    try:
        _lc.load_conf(_cp)
        check("AC6: a decorator selector on a probe language REFUSES", False, "no ConfError")
    except _lc.ConfError as _e:
        check("AC6: a decorator selector on a probe language REFUSES", True)
        check("AC6: ...naming the language and the mode",
              "'js'" in str(_e) and "'probe'" in str(_e), str(_e))
    # ...and the SAME row on the parser language parses, which is what makes the refusal a
    # discrimination rather than a blanket ban.
    _cp.write_text(_JSCONF + "\nCELLS:\n  py.function+decorator:route  camel\n",
                   encoding="utf-8", newline="\n")
    try:
        _cells = _lc.load_conf(_cp)["CELLS"]
    except _lc.ConfError as _e:
        _cells = {f"REFUSED: {_e}": None}
    check("AC6 green: the same selector on a `parser` language parses",
          "py.function+decorator:route" in _cells, repr(list(_cells)))

    # S4 — the selector'd cell's own PINS row. The key is `<cell>.<predicate>` split on the DOT, so
    # this is what the dot-free literal buys: a pin for the subset that is not the parent's.
    _cp.write_text(BASE_CONF + "\nCELLS:\n  py.function  snake\n\n  py.function+prefix:load  pascal\n"
                               "\nPINS:\n  py.function.conv  1\n\n  py.function+prefix:load.conv  2\n",
                   encoding="utf-8", newline="\n")
    try:
        _pins = _lc.load_conf(_cp)["PINS"]
    except _lc.ConfError as _e:
        _pins = f"REFUSED: {_e}"
    check("S4: a selector'd cell carries its own PINS row, keyed on the selector'd cell string",
          _pins == {"py.function.conv": 1, "py.function+prefix:load.conv": 2}, repr(_pins))

# ---- end to end: the four cases this tree has no population for ---------------------------------
_SEL_PARENT = BASE_CONF + "\nCELLS:\n  py.function  snake\n"
_SEL_BOTH = _SEL_PARENT + "\n  py.function+prefix:load  pascal\n"
_SEL_FILES = {"core/a.py": "def build_index():\n    pass\n\n\ndef load_user():\n    pass\n"}

# 1 — the parent and its selector DISAGREE. The routed name reds against the selector's convention
# and the parent stays green, which is the whole mechanism in one run.
code, out = run_case(_SEL_FILES, _SEL_BOTH)
check("a routed name is graded against the SELECTOR's convention, not the parent's",
      code != 0 and "VIOLATION  load_user  satisfies snake, not pascal" in out, out)
check("...and the RED is attributed to the selector's own row, not the parent's",
      "py.function+prefix:load.conv 1 of 1" in out and "py.function.conv 0 of 1" in out, out)
check("...and the selector row carries its own denominator and rule, like every other row",
      "py.function+prefix:load.conv 1 of 1 against pascal" in out
      and "population 1 of 2 (rule: every extracted function definition)" in out, out)

# S5 — the selector row prints BENEATH its parent. Declaration order alone does not buy this: a
# selector declared above its parent must still print below it, which is the arm.
_ROWS = [ln for ln in out.splitlines() if ".conv " in ln and " of " in ln]
check("S5: the selector row prints directly beneath its parent",
      len(_ROWS) == 2 and "py.function.conv" in _ROWS[0]
      and "py.function+prefix:load.conv" in _ROWS[1], repr(_ROWS))
code, _revout = run_case(_SEL_FILES, BASE_CONF + "\nCELLS:\n  py.function+prefix:load  pascal\n"
                                                 "\n  py.function  snake\n")
_REVROWS = [ln for ln in _revout.splitlines() if ".conv " in ln and " of " in ln]
check("S5: ...even when the selector is DECLARED above it",
      len(_REVROWS) == 2 and "py.function.conv" in _REVROWS[0]
      and "py.function+prefix:load.conv" in _REVROWS[1], repr(_REVROWS))

# 2 — the EXCLUSION, as the identity that proves it: a routed name LEAVES the parent's population.
# Read from two runs in one session rather than against a literal, so it survives a fixture edit.
_code, _alone = run_case(_SEL_FILES, _SEL_PARENT)
_parent_alone = read_conv_row(_alone, "py.function")
_parent_split = read_conv_row(out, "py.function")
_sel_split = read_conv_row(out, "py.function+prefix:load")
check("the routed subset LEAVES the parent's population, and the two sum to the whole",
      _parent_split + _sel_split == _parent_alone,
      f"{_parent_split} + {_sel_split} != {_parent_alone}")
check("...and the graded name is graded ONCE, not once per cell",
      out.count("VIOLATION  load_user") == 1, out)

# 3 — a name matching NO selector stays with the parent. The control for case 1: without it, an
# implementation that routed EVERYTHING to the selector would pass every arm above.
check("a name matching no selector is graded by the PARENT",
      "py.function.conv 0 of 1" in out, out)
# The selector is declared at the PARENT's own convention here, so the only thing that can red is
# the unrouted name — an implementation routing everything would print nothing at all.
code, out = run_case({"core/a.py": "def buildUser():\n    pass\n\n\ndef load_user():\n    pass\n"},
                     _SEL_PARENT + "\n  py.function+prefix:load  snake\n")
check("...and it reds against the PARENT's convention when it is wrong for it",
      code != 0 and "VIOLATION  buildUser  satisfies camel, not snake" in out
      and "py.function.conv 1 of 1" in out, out)

# 4 — a name matching TWO selectors is refused, naming BOTH literals, and graded by neither.
code, out = run_case({"core/a.py": "def load_user_data():\n    pass\n"},
                     _SEL_PARENT + "\n  py.function+prefix:load  pascal\n"
                                   "\n  py.function+prefix:load_user  camel\n")
check("AC3: a name matching TWO selectors REFUSES as AMBIGUOUS SELECTOR",
      code != 0 and "AMBIGUOUS SELECTOR" in out and "load_user_data" in out, out)
# Read off the REFUSAL LINE, not the whole output: both literals appear in the cell rows above it
# whatever the refusal says, so a whole-output membership test passes on a message naming neither.
# Found by staging the revert — that weaker arm stayed green with the refusal deleted.
_amb = [ln for ln in out.splitlines() if "AMBIGUOUS SELECTOR" in ln]
check("AC3: ...naming BOTH selector literals, on the refusal line itself",
      len(_amb) == 1 and "+prefix:load " in _amb[0] and "+prefix:load_user" in _amb[0], repr(_amb))
check("AC3: ...and neither convention is applied to it",
      "VIOLATION  load_user_data" not in out, out)

# 5 — an EMPTY subset is a DEAD CELL through TOOL-aSurfacedLexicon-6's arm, not a clean zero. This
# is where a selector that matches nothing is caught, and it is the other half of case 4's argument:
# two selectors that CAN both match either do both match some name, or one of them is dead here.
code, out = run_case(_SEL_FILES, _SEL_PARENT + "\n  py.function+prefix:add  pascal\n")
check("AC4: a selector matching NOTHING reds as DEAD CELL, not as a clean zero",
      code != 0 and "DEAD CELL — `py.function+prefix:add`" in out, out)

# ---- the decorator selector -----------------------------------------------------------------
_DECO = {"core/a.py": "def build_index():\n    pass\n\n\n@load_registered\ndef build_x():\n"
                      "    pass\n\n\n@app.route('/x')\ndef build_y():\n    pass\n"}
code, out = run_case(_DECO, _SEL_PARENT + "\n  py.function+decorator:load_registered  pascal\n")
check("AC5: a decorator selector routes the DECORATED definition and nothing else",
      code != 0 and "py.function+decorator:load_registered.conv 1 of 1" in out
      and "VIOLATION  build_x  satisfies snake, not pascal" in out, out)
code, out = run_case(_DECO, _SEL_PARENT + "\n  py.function+decorator:route  pascal\n")
check("AC5: ...and a DOTTED decorator is selectable by its last segment",
      code != 0 and "VIOLATION  build_y  satisfies snake, not pascal" in out, out)

# ---- the `returns` selector (TOOL-aGradedDialect-10) ----------------------------------------------
#
# The role-derived kind TOOL-aGradedDialect-4 §8 deferred, built once an adopter armed `tsx.function`
# blind and read what that spec predicted — React components beside helpers, a third of the cell. Three
# semantics were measured on that corpus before one was kept — "body CONTAINS an element", "contains,
# declared names only", "RETURNS an element, declared names only" — and the dated figures live in
# `parse_ts_source`'s header alone. The arms below
# pin each word of the kept rule, and R14 pins the ceiling so a change to it is noticed.
_TSX_CONF = BASE_CONF.replace('LANGS="py:python-ast:parser conf::dark"',
                              'LANGS="py:python-ast:parser ts:ts-tokens:parser '
                              'tsx:tsx-tokens:parser conf::dark"')
assert _TSX_CONF != BASE_CONF, "the LANGS line the returns arms rewrite has moved"

# R1..R4 — RETURNED, in the four spellings a component takes: an expression body, a parenthesised
# multi-line body, a `return` inside a block, and a ternary or `&&` whose branches are parenthesised.
# The grouping `(` after `return`, `=>`, `?` and `&&` is the whole of R4: counted as a call, every
# prettier-formatted conditional render would fall into the parent cell.
got = lex.read_ts_jsx_defs("const A = () => <div />;\nconst buildX = () => 1;\n")
check("returns R1: an expression-bodied arrow whose value is an element is routed, its sibling not",
      got == [("A", 1)], f"{got}")
got = lex.read_ts_jsx_defs("const A = () => (\n  <div>\n    <span />\n  </div>\n);\n")
check("returns R2: ...and a parenthesised multi-line body", got == [("A", 1)], f"{got}")
got = lex.read_ts_jsx_defs("export default function Page({ a }: P) {\n  if (a) { return <A />; }\n"
                           "  return null;\n}\n")
check("returns R3: ...and a `return` inside a nested block of a block body", got == [("Page", 1)],
      f"{got}")
got = lex.read_ts_jsx_defs("function A() {\n  return loading ? (\n    <Spinner />\n  ) : (\n    <Page />\n"
                           "  );\n}\nconst B = () => open && (\n  <Modal />\n);\n")
check("returns R4: a grouping `(` after `?`, `:` or `&&` is transparent, so the conditional render "
      "is returned", got == [("A", 1), ("B", 8)], f"{got}")

# R5..R6 — HELD, NOT RETURNED. The element is an argument or an item, and the definition is a test
# helper or a factory: `html`, `host`, `mount` and `renderToStaticMarkup` are what the adopter's 40
# camel-cased element-returning names mostly are, and they stay in the parent cell.
got = lex.read_ts_jsx_defs("const html = (p = {}) =>\n  renderToStaticMarkup(<Form {...p} />);\n"
                           "function host(x) {\n  return mount(<Host x={x} />);\n}\n")
check("returns R5: an element PASSED to a call is not the value, so the helper is not routed",
      got == [], f"{got}")
got = lex.read_ts_jsx_defs("function useEl() {\n  return { el: <div /> };\n}\n"
                           "function buildRows() {\n  return [{ el: <div /> }];\n}\n"
                           "function A() {\n  const el = <div />;\n  return el;\n}\n"
                           "function B() {\n  if (x) return null;\n  const el = <div />;\n  return el;\n}\n")
check("returns R6: ...nor one held in an object or array literal, nor one bound to a local first "
      "-- even with an earlier `return` in the same body, which the back-walk must not reach past "
      "a `;` to find", got == [], f"{got}")

# R7..R8 — OWNERSHIP is the innermost function, named or not, and only a declared name routes.
got = lex.read_ts_jsx_defs("function useThing() {\n  const Row = () => <tr />;\n  return Row;\n}\n")
check("returns R7: a component defined inside a hook is the hook's inner scope, not the hook",
      got == [("Row", 2)], f"{got}")
got = lex.read_ts_jsx_defs("const withAuth = (C) => {\n  return (props) => <C {...props} />;\n};\n"
                           "function withLog(C) {\n  return (p) => { return <C {...p} />; };\n}\n"
                           "const List = () => items.map((i) => <li key={i} />);\n")
check("returns R8: an anonymous callback ABSORBS its element, so a HOC and a `.map` body do not route",
      got == [], f"{got}")
got = lex.read_ts_jsx_defs("function withAuth(C) {\n  return function Wrapped(p) { return <C {...p} />; "
                           "};\n}\nexport const Input = forwardRef<A, B>(function Input({ x }, ref) {\n"
                           "  return <input ref={ref} />;\n});\n")
check("returns R9: ...while a NAMED function expression is a declared name and routes itself",
      got == [("Wrapped", 2), ("Input", 4)], f"{got}")

# R10 — MEMBERS NEVER ROUTE, because a member's name is its container's key. The adopter corpus
# holds `render: (r) => <td />` slots spelled by the API that reads them, and the header counts
# them; a rule that routed them would pin names nobody can rename.
got = lex.read_ts_jsx_defs("const cols = { render: (r) => <td>{r}</td> };\n"
                           "class X {\n  render() { return <div />; }\n  view = () => <b />;\n}\n")
_all = lex.parse_tsx_defs("const cols = { render: (r) => <td>{r}</td> };\n"
                          "class X {\n  render() { return <div />; }\n  view = () => <b />;\n}\n")[0]
check("returns R10: an object property, a method and a class property return elements and are NOT "
      "routed", got == [] and len(_all) == 3, f"routed {got} of {_all}")

# R11..R12 — the marker is invisible to the definition arms and absent from a `.ts` read.
check("returns R11: a module-level element belongs to nobody, before or after a helper -- and the "
      "helper is READ, so this is not a reader that found nothing",
      lex.read_ts_jsx_defs("const el = <div />;\nfunction buildX() { return 1; }\n") == []
      and lex.read_ts_jsx_defs("function buildX() { return 1; }\nconst el = <div />;\n") == []
      and lex.parse_tsx_defs("function buildX() { return 1; }\nconst el = <div />;\n")[0]
      == [("buildX", 1)], "module-level")
_with = lex.parse_tsx_defs("const A = () => <div />;\nfunction B() { return <p />; }\n")
_sans = lex.parse_tsx_defs("const A = () => null;\nfunction B() { return null; }\n")
check("returns R12: the `jsx` marker token moves NO definition — the population is identical with "
      "the elements replaced by null", _with == _sans, f"{_with} vs {_sans}")
check("returns R12: ...and it is emitted at all, exactly once per element opened from code",
      [t for t in lex.scan_ts_tokens("const A = () => <div><b /></div>;", jsx=True) if t[0] == "jsx"]
      == [("jsx", "<jsx>", 1)], "marker")
check("returns R13: a `.ts` read emits no marker and marks nothing, because `<T>` is a generic there",
      not [t for t in lex.scan_ts_tokens("const A = <T,>(x: T) => x;", jsx=False) if t[0] == "jsx"]
      and lex.parse_ts_source("const A = <T,>(x: T) => x;", jsx=False)[2] == set(), "ts mode")
_calls: set = set()
_toks = lex.scan_ts_tokens("foo(1); (2); return (3); a.b(c)(d);", calls=_calls)
check("returns R13: ...and the lexer records a CALL `(` after an expression and never a grouping one",
      sorted(_calls) == [1, 16, 19] and [_toks[i - 1][1] for i in (1, 16, 19)] == ["foo", "b", ")"],
      f"calls={sorted(_calls)} toks={_toks}")

_NL = "\n"
# R14 — THE ASI RULE AND ITS CEILING, pinned so a change to either is a red and not a surprise.
# An ELEMENT opening a line continues the line before it, because the lexer opens one only after
# an operator; so does a plain operand after one of the operators the lexer does not emit, because
# the lexer records that it consumed one (`conts`, closing review round 3). So the bare multi-line
# ternary IS attributed whatever its branches hold. What remains is a `(` or `[` opening a line
# after an operand, read as a new statement — the one ASI hazard semicolon-free style guides
# tell their readers to avoid.
got = lex.read_ts_jsx_defs("const A = () => cond\n  ? <A />\n  : <B />;\nfunction buildX() { return 2; }\n"
                           "function C() {\n  return cond\n    ? <B />\n    : <D />;\n}\n")
check("returns R14: a bare multi-line ternary whose branches are elements is attributed, in both "
      "the expression-body and the block-body spelling", got == [("A", 1), ("C", 5)], f"{got}")
got = lex.read_ts_jsx_defs("const A = () => cond\n  ? a\n  : <B />;\n"
                           "function D() {\n  return ok &&\n    ready && <Foo />\n}\n")
check("returns R14: ...and one whose branch is a plain operand after the invisible `?`, and a "
      "word-ended `&&` line, are attributed too -- the lexer saw the operator",
      got == [("A", 1), ("D", 4)], f"{got}")
got = lex.read_ts_jsx_defs("const helper = () => foo\n(<A />)\n")
check("returns R14: ...and the ceiling that remains -- a `(` opening a line after an operand ends "
      "the body, stated rather than papered", got == [], f"{got}")
# An OPERAND that emits no token still ends the operator's reach: a string, a template, a regex
# after `+` is the value, and the module-level element on the next line is not the helper's.
_STR = [_v for _v in ('a + "x"', "a + " + chr(96) + "x" + chr(96), "a + /x/")
        if lex.read_ts_jsx_defs("const helper = () => " + _v + _NL + "const el = <A />" + _NL)]
check("returns R14: ...and a string, a template or a regex after an operator is an operand, so "
      "the next line's element belongs to nobody", not _STR, f"{_STR}")
# Whitespace TypeScript accepts and `" \t\r"` did not: an NBSP-indented line fell to the
# operator catch-all, set `pend`, and read as a continuation of the early return above it.
_f = lex.read_ts_jsx_defs("function useX(o) {" + _NL + "  if (!o) return noop()" + _NL
                         + chr(160) + chr(160) + "const el = <A />" + _NL + "  return el" + _NL + "}" + _NL)
check("returns R14: ...and an NBSP-indented statement after a closer-ended early return is a "
      "statement, not a continuation", _f == [], f"{_f}")
check("returns R14: ...and the other reading, the next semicolon, is refused: a helper followed by a "
      "module-level element on the next line stays a helper",
      lex.read_ts_jsx_defs("const buildX = () => 1\nconst el = <div />\n") == [], "no-ASI")

# R15..R16 — CLOSING REVIEW ROUND 1, two reader defects with a fix each and a positive half each.
# R15: in SEMICOLON-FREE source nothing but a statement keyword marks where `if (!open) return null`
# ends and `const el = <Modal />` begins, and a `return` followed by a newline returns nothing (ASI).
got = lex.read_ts_jsx_defs("function useModal(open) {\n  if (!open) return null\n  const el = <Modal />\n"
                           "  return createPortal(el, document.body)\n}\n"
                           "function useX() {\n  return\n  <A />\n}\n"
                           "function useY(open) {\n  if (!open) return null\n  el = <Modal />\n  return 1\n}\n"
                           "function useZ(open) {\n  if (!open) return noop()\n  const el = <Modal />\n  return 1\n}\n"
                           "function useCols() {\n  if (!x) return []\n  const el = <Modal />\n  return 1\n}\n"
                           "function useObj() {\n  if (!x) return {\n    a: 1,\n  }\n  const el = <Modal />\n  return 1\n}\n"
                           "function useGen(v) {\n  if (!v) return v as Foo<Bar>\n  const el = <A />\n  return el\n}\n"
                           "function A(p) {\n  const x = p.x\n  return <div>{x}</div>\n}\n")
check("returns R15: a semicolon-free hook whose element is an initializer or an assignment after "
      "an earlier `return` -- word-ended, call-ended, array-, object- and generic-close-ended -- "
      "is NOT routed, an ASI `return` returns nothing, and the semicolon-free component beside "
      "them still IS routed", got == [("A", 37)], f"{got}")
# R16: a METHOD body is a function and absorbs like an anonymous one. A HOC returning a class
# component and a factory returning `{ render() {...} }` are the two React shapes that route the
# enclosing function otherwise; the arrow spelling of the same member already absorbed.
got = lex.read_ts_jsx_defs("function withLogger(W) {\n  return class extends React.Component {\n"
                           "    render() { return <W {...this.props} />; }\n  };\n}\n"
                           "function buildColumns() {\n  return { render() { return <td />; } };\n}\n"
                           "function A() {\n  const o = { render() { return <td />; } };\n"
                           "  return <T o={o} />;\n}\n")
check("returns R16: a method's element is the method's, so a class-returning HOC and a factory are "
      "not routed, while the component that returns its own element beside a method still is",
      got == [("A", 9)], f"{got}")
# ...and EVERY key spelling TypeScript has, in one list, so the next one is added here rather
# than found by an adopter: the scope opens on the body, not on the name.
_LEAK = [_key for _key in ("render", "render<T>", "[k]", "'render'", "async render", "get el", "42")
         if lex.read_ts_jsx_defs("function buildCols() {\n  return { " + _key + "() { return <td />; } };\n}\n")]
check("returns R16: ...whatever spells the key -- a word, a generic, a computed key, a string, an "
      "accessor, a number -- the container is never routed", not _LEAK, f"leaked: {_LEAK}")
# R17: the one population change this walk makes, owned rather than denied. An anonymous
# `function` as a member's value used to reach the member arm as an identifier and graded a
# definition called `function` beside the member; the scope arm that now consumes the word is what
# removed it. The old reader is not here to compare against, so the arm pins the shape directly.
_f = lex.parse_tsx_defs("const o = { foo: function () { return 1; } };\nclass X { m = function () {} }\n")[0]
check("returns R17: an anonymous function expression as a member's value grades the MEMBER and never "
      "a definition named `function`", _f == [("foo", 1), ("m", 2)], f"{_f}")
# R18..R20: the rest of round 1. A `}` closing an object literal INSIDE the return expression is
# stepped over, not stopped at; `f<T>(` and `f?.(` are calls; and two declared functions on one line
# carry their own marks, keyed on the site with its name.
got = lex.read_ts_jsx_defs("function A() {\n  return cond ? build({ x }) : <B />;\n}\n"
                           "function C() {\n  return f(() => { a; b; }) ? <D /> : null;\n}\n")
check("returns R18: a balanced group between the `return` and the element is stepped over "
      "backward -- an object literal, and a nested block whose `;` sits above depth zero",
      got == [("A", 1), ("C", 4)], f"{got}")
got = lex.read_ts_jsx_defs("const html = () => mount<P>(<C />);\nconst also = () => render?.(<C />);\n"
                           "const A = () => (x < y) ? <B /> : null;\n")
check("returns R19: a generic call and an optional call hold their element, while a comparison `<` "
      "before a returned element is not read as a type-argument run",
      got == [("A", 3)], f"{got}")

# R21 — TWO PROPERTIES the closing review asked for, over one expression list. (1) Three
# spellings of the same value — an arrow body, a `return` with `;`, a semicolon-free `return` —
# agree, routed or not; this pins the balanced-group half of round 1's HIGH and the ceiling, and
# it can NOT red on the boundary half, because a one-statement body has no boundary to cross.
# (2) The same expression bound to a local behind a closer-ended early return, in a
# semicolon-free body, is NEVER routed — that is the boundary half, and it reds when the walk
# crosses into `return noop()`. Round 2 proposed the early return in front of the element's own
# `return`, which the walk never reaches past; the initializer is the spelling that reaches it.
# R15 pins the instances.
_EXPRS = ("<div />", "(" + _NL + "  <div />" + _NL + ")", "loading ? (" + _NL + "  <Spinner />" + _NL + ") : (" + _NL + "  <Page />" + _NL + ")",
          "open && (" + _NL + "  <Modal />" + _NL + ")", "cond ? build({ x }) : <B />", "mount(<C />)",
          "mount<P>(<C />)", "render?.(<C />)", "renderToStaticMarkup(<Form {...p} />)",
          "{ el: <div /> }", "[{ el: <div /> }]", "items.map((i) => <li key={i} />)",
          "(x < y) ? <B /> : null", "cond" + _NL + "  ? <A />" + _NL + "  : <B />",
          "a >" + _NL + "  b ? <B /> : null",
          # round 3: a closer-ended line before an operator the lexer does not emit
          "isValid(a) &&" + _NL + "  isValid(b) ? (" + _NL + "    <B />" + _NL + "  ) : null",
          "getItems(a)" + _NL + "  .length > 0 ? <B /> : null",
          "items[0] ||" + _NL + "  fallback ? <B /> : null",
          "(" + _NL + "  hasPermission(user) &&" + _NL + "  isEnabled(flag) && (" + _NL + "    <X />" + _NL + "  )" + _NL + ")",
          "a < b && c >" + _NL + "  d ? <B /> : null",
          # round 4: a silent literal ending the line, or the whole value
          "open ? 'Open' : 'Closed'", "`k-${i}`", "cond ? 'a'" + _NL + "  : <B />")
_DISAGREE = []
for _e in _EXPRS:
    _three = (lex.read_ts_jsx_defs("const A = () => " + _e + ";" + _NL),
              lex.read_ts_jsx_defs("function A() {" + _NL + "  return " + _e + ";" + _NL + "}" + _NL),
              lex.read_ts_jsx_defs("function A() {" + _NL + "  return " + _e + _NL + "}" + _NL))
    if len({bool(_t) for _t in _three}) != 1:
        _DISAGREE.append((_e, _three))
check("returns R21: every expression grades the same as an arrow body, a `return` with `;` and a "
      "semicolon-free `return` -- and the set is non-empty and split",
      not _DISAGREE and len(_EXPRS) > 10
      and {bool(lex.read_ts_jsx_defs("const A = () => " + _e + ";" + _NL)) for _e in _EXPRS} == {True, False},
      f"{_DISAGREE}")
_CROSSED = [_e for _e in _EXPRS if lex.read_ts_jsx_defs(
    "function A() {" + _NL + "  if (!x) return noop()" + _NL + "  const el = " + _e + _NL + "  return el" + _NL + "}" + _NL)]
check("returns R21: ...and the same expression bound to a local behind a closer-ended early return, "
      "semicolon-free, is NEVER routed -- the boundary half, for every expression at once",
      not _CROSSED, f"crossed: {_CROSSED}")
# (3) A comparison statement BEFORE the return, semicolon-free, changes no verdict: an unpaired
# `<` earlier in the body must not pair with a `>` ending a line of the value expression.
_PREFIXED = [(_pre, _e) for _pre in ("const small = w < h", "const n = v as Foo", "const t = 'x'",
                                     "const n = v as Foo < h")
             for _e in _EXPRS if bool(lex.read_ts_jsx_defs(
    "function A() {" + _NL + "  " + _pre + _NL + "  return " + _e + _NL + "}" + _NL))
    != bool(lex.read_ts_jsx_defs("const A = () => " + _e + ";" + _NL))]
check("returns R21: ...and a statement before the `return` -- a comparison, an `as` two lines up, a "
      "string, an `as` whose type is then compared -- moves no verdict either way",
      not _PREFIXED, f"moved: {_PREFIXED}")

# R22 — THE MARKER'S WAKE, both directions, asserted on the HEAD population. The marker occupies a
# position: an arm reading the token after `=` now sees it instead of the next statement's head
# (a 1.3 false positive in ASI-style source, gone), and the brace-kind read looks back PAST it
# (a member 1.4 first lost, restored). "Byte-identical by construction" was the claim these
# two shapes refuted; the population is pinned instead of the claim.
_f = lex.parse_tsx_defs("const el = <A />" + _NL + "function buildX() { return 1; }" + _NL)[0]
check("returns R22: an element followed by a `function` statement on the next line does NOT make "
      "the element's binding a function", _f == [("buildX", 2)], f"{_f}")
_f = lex.parse_tsx_defs("function f() { return <A /> || { render: () => 1 }; }" + _NL)[0]
check("returns R22: ...and a brace after an element is classified by the token BEFORE the element, "
      "so the member is still graded", _f == [("f", 1), ("render", 1)], f"{_f}")

# R23 — A COMPARISON IN A MEMBER VALUE opens no scope. `read_ts_body_start` used to count `<` and
# `>` as brackets and never refuse below zero, so `(x) => x > 1` in a member walked into a later
# `if (a < b) {` and took that block for a method body, absorbing the component's only element.
# Four spellings, each asserting the component routes AND no definition is fabricated at the
# call site -- the second half is the population change this fix makes, owned here.
_TAIL = _NL + "  if (items.length < 3) {" + _NL + "    return <Empty />" + _NL + "  }" + _NL + "  return null" + _NL + "}" + _NL
_LEAKED = []
for _member in ("const o = { wide: fns[k](el) > 600 }", "const o = { ok: (x) => x > 1 }",
                "class C { big = (a + b) > 1 }", "const o = { wide: measure(el) > 600 }"):
    _src = "function A() {" + _NL + "  " + _member + _TAIL
    _routed = lex.read_ts_jsx_defs(_src)
    _names = [n for n, _l in lex.parse_tsx_defs(_src)[0]]
    if _routed != [("A", 1)] or "measure" in _names:
        _LEAKED.append((_member, _routed, _names))
check("returns R23: a comparison in a member value -- object member, arrow member, class field, "
      "call-then-compare -- opens no scope over a later `if (a < b) {`, and fabricates no "
      "definition at the call site", not _LEAKED, f"{_LEAKED}")
_f = lex.read_ts_jsx_defs("const LIMITS = { fits: (w + h) < MAX };" + _NL
                         + "function List({ items }) { if (items.length > 0) { return <ul />; } return null; }" + _NL)
check("returns R23: ...and a module-level literal before the component, in the `<` direction",
      _f == [("List", 2)], f"{_f}")
# THE BELOW-ZERO HALF, alone. Every member above takes the `<`-run path or ends on the block's
# own `}`; only a `]` at depth zero reaches the refusal, and a call inside an array member is
# the shape that used to balance by accident onto a later `{` and be graded as a method `blk`
# (nine adopter sites). Round 4 found the two lines pinned by nothing.
_src = "function A() {" + _NL + "  const spec = { rail: [blk(" + chr(34) + "x" + chr(34) + ")], other: [{ a: 1 }] }" + _NL + "  return <Empty />" + _NL + "}" + _NL
_n1 = [n for n, _l in lex.parse_tsx_defs(_src)[0]]
_src2 = "const spec = { rail: [blk(" + chr(34) + "x" + chr(34) + ")], other: [{ a: 1 }] }" + _NL + "run({ a: 1 })" + _NL
_n2 = [n for n, _l in lex.parse_tsx_defs(_src2)[0]]
check("returns R23: a call inside an array member that unbalances the walk below zero is not a "
      "method -- inside a component, which still routes, and at module level",
      lex.read_ts_jsx_defs(_src) == [("A", 1)] and "blk" not in _n1 and "blk" not in _n2, f"{_n1} {_n2}")
# THE `<`-RUN HALF, alone: a method whose return type holds a type literal inside a generic
# opens its scope on the BODY brace, not on the type literal's, so its element stays its own.
_f = lex.read_ts_jsx_defs("function A() {" + _NL + "  class C { f(): Promise<{ a: string }> { return <M /> } }" + _NL
                         + "  return null" + _NL + "}" + _NL)
check("returns R23: ...and a method returning `Promise<{ a: string }>` scopes on its body brace, "
      "so a component returning null beside it is not routed", _f == [], f"{_f}")

# R24 — THE FORWARD READER takes the generic-close clause too: a brace-less helper ending in
# `as Foo<Bar>` no longer swallows the next statement, and a component whose helper does is
# routed while the helper is not -- two wrong verdicts from one line-end `>`, both pinned.
_f = lex.read_ts_jsx_defs("const useGen = (v) => v as Foo<Bar>" + _NL + "const el = <A />" + _NL)
check("returns R24: a brace-less arrow ending in a generic assertion does not own the next line's "
      "element", _f == [], f"{_f}")
_f = lex.read_ts_jsx_defs("function Panel() {" + _NL + "  const getRef = () => ref as RefObject<HTMLDivElement>" + _NL
                         + "  return <div ref={getRef()} />" + _NL + "}" + _NL)
check("returns R24: ...and the component whose helper ends so is routed, the helper not",
      _f == [("Panel", 1)], f"{_f}")
_f = lex.read_ts_jsx_defs("function useX(v) {" + _NL + "  if (!v) return new Map<string, Foo>" + _NL
                         + "  const el = <A />" + _NL + "  return el" + _NL + "}" + _NL)
check("returns R24: ...and `new Map<string, Foo>` with no call parens is a boundary, like `as`",
      _f == [], f"{_f}")
# Runs that HOLD an expression word or a `;` are still runs: bounding the helper's search on every
# expression word read these as comparisons (closing review round 5).
_TAILS = {"satisfies": "v satisfies Foo<Bar>", "as-unknown-as": "v as unknown as Foo<Bar>",
          "void": "v as Promise<void>", "typeof": "v as ReturnType<typeof f>",
          "semicolon-inside": "v as Record<string, { a: string; b: number }>",
          "arrow-inside": "new Map<string, () => void>", "typeof-head": "v as typeof makeBox<string>",
          # round 6: a statement word as a KEY, a METHOD name, or an elided-dot MEMBER inside the run
          "keyword-key": "v as Record<string, { delete: boolean }>",
          "keyword-member": "v as ReturnType<typeof api.delete>",
          "keyword-method": "v as Api<{ delete: () => void }>",
          "keyword-param-key": "v as Fn<(o: { return: number }) => void>"}
_LEAK2 = [k for k, _t in _TAILS.items() if lex.read_ts_jsx_defs(
    "function useX(v) {" + _NL + "  if (!v) return " + _t + _NL + "  const el = <A />" + _NL + "  return el" + _NL + "}" + _NL)]
check("returns R24: ...and `satisfies`, `as unknown as`, and runs holding `void`, `typeof`, a `;`, "
      "an arrow, or a statement word as a key, a method or a member, at line end are boundaries "
      "too", not _LEAK2, f"{_LEAK2}")
# THE CEILING THE KEY BUYS, pinned at its current verdict so a change is a red and not a
# surprise: a bare instantiation expression at line end has no head and reads as a comparison.
_f = lex.read_ts_jsx_defs("function useBox(v) {" + _NL + "  if (!v) return makeBox<string>" + _NL
                         + "  const el = <A />" + _NL + "  return el" + _NL + "}" + _NL)
check("returns R24: ...while a bare instantiation expression `makeBox<string>` at line end is the "
      "stated ceiling -- read as a comparison, so the hook routes", _f == [("useBox", 1)], f"{_f}")

# R25 — A SILENT LITERAL AT LINE END. A string, a template and a regex emit no token, so a reader
# deciding a line break from the last EMITTED token saw the `:` of `open ? 'Open' : 'Closed'` and
# continued into the next line; and `read_ts_arrow_body` handed back the NEXT statement's first
# token as the body of `(i) => `k-${i}``. Two wrong verdicts from one line, opposite
# directions -- the helper routed, the component not. `lits` is the lexer's record of where a
# literal ended -- the index the next token takes, mapped to the line the literal ENDED on, so a
# literal that spans the break or opens the later line is not read as the earlier line's close
# -- and both readers and `add_scope` take it.
_BAD = []
for _helper in ("const label = () => open ? 'Open' : 'Closed'", "const reset = () => state.value = ''",
                "const key = (i) => `k-${i}`", "const re = () => /x/"):
    _f = lex.read_ts_jsx_defs("function Panel() {" + _NL + "  " + _helper + _NL + "  return <div />" + _NL + "}" + _NL)
    if _f != [("Panel", 1)]:
        _BAD.append((_helper, _f))
    _f = lex.read_ts_jsx_defs(_helper + _NL + "const el = <A />" + _NL)
    if _f:
        _BAD.append((_helper + " @module", _f))
check("returns R25: a brace-less helper whose value is a silent literal owns nothing on the next "
      "line -- the component beside it routes, the helper does not, and at module level nobody "
      "does", not _BAD, f"{_BAD}")
_LEAK3 = [_r for _r in ("return 'none'", "return a ? b : 'none'") if lex.read_ts_jsx_defs(
    "function useX(o) {" + _NL + "  if (!o) " + _r + _NL + "  const el = <A />" + _NL + "  return el" + _NL + "}" + _NL)]
check("returns R25: ...and a string-ended early return is a boundary in the block reader too, "
      "whatever token the string followed", not _LEAK3, f"{_LEAK3}")
_f = lex.read_ts_jsx_defs("const A = () => 'x' +" + _NL + "  (cond && <B />)" + _NL)
check("returns R25: ...while a literal followed by an operator still continues the line",
      _f == [("A", 1)], f"{_f}")
# THE LINE, not only the index (round 5): a template spanning the break, a literal opening the
# later line before a word operator, in both readers -- each a component the index-only record
# dropped. And the arrow whose literal really does end its line still refuses (round 4's target).
_DROP = [_k for _k, _src in {
    "template spanning the break": "const A = () => " + chr(96) + _NL + "x" + chr(96) + " === y ? <B /> : null" + _NL,
    "'a' in x after `return (`": "function A() {" + _NL + "  return (" + _NL + "    'a' in x ? <A /> : null" + _NL + "  )" + _NL + "}" + _NL,
    "=> newline 'debug' in window": "const A = () =>" + _NL + "  'debug' in window ? <B /> : null" + _NL,
    "arrow `(` then a literal line": "const A = () => (" + _NL + "  'a' in x ? <B /> : null" + _NL + ")" + _NL,
    "&& then a string line, arrow": "const A = () => cond &&" + _NL + "  'a' in x ? <B /> : null" + _NL,
    "&& then a template line, arrow": "const A = () => cond &&" + _NL + "  " + chr(96) + "a" + chr(96) + " in x ? <B /> : null" + _NL,
    "&& then a string line, block": "function A() {" + _NL + "  return cond &&" + _NL + "    'a' in x ? <B /> : null" + _NL + "}" + _NL,
    "colon then a literal line, arrow": "const A = () => cond ? x :" + _NL + "  'a' in y ? <B /> : null" + _NL,
    # round 6: a literal that STARTED earlier and ended on this line is an operand on this line
    "template then `as`, arrow": "const A = () => cond ? " + chr(96) + _NL + "x" + chr(96) + " as string : <B />" + _NL,
    "template then `as`, block": "function A() {" + _NL + "  return cond ? " + chr(96) + _NL + "x" + chr(96) + " as string : <B />" + _NL + "}" + _NL,
    "&& then a regex line, arrow": "const A = () => cond &&" + _NL + "  /a/ instanceof RegExp ? <B /> : null" + _NL,
}.items() if lex.read_ts_jsx_defs(_src) != [("A", 1)]]
check("returns R25: ...and a literal that spans the break, or opens the later line before a word "
      "operator, or opens it after a silent operator, is not the earlier line's close -- the "
      "component routes", not _DROP, f"{_DROP}")
_f = lex.read_ts_jsx_defs("const f = () =>" + _NL + "  'x'" + _NL + "const el = <A />" + _NL)
check("returns R25: ...while an arrow whose value is a literal on its own line still owns nothing "
      "after it", _f == [], f"{_f}")
# ...and a statement on the line after `x +` / `'a'` is a statement, whatever operator preceded
# the literal: the literal's own record ends the line, and no continuation mark reaches past it.
_AFTER = [_lit for _lit in ("'a'", chr(96) + "a" + chr(96), "/a/") if lex.read_ts_jsx_defs(
    "const A = () => x +" + _NL + "  " + _lit + _NL + "const el = <B />" + _NL)]
check("returns R25: ...and a literal that opens a continuation line never reaches the next "
      "statement", not _AFTER, f"{_AFTER}")
# THE CEILING of the block reader's ASI-`return` test, pinned at its verdict: `return` followed on
# its own line by a template that spans lines reads as a bare `return`, because `lits` carries
# the line a literal ended on and that test asks where the value started. Prettier never emits
# it; a change here is a red and not a surprise.
_f = lex.read_ts_jsx_defs("function A() {" + _NL + "  return " + chr(96) + _NL + "x" + chr(96) + ".length > 0 ? <B /> : null" + _NL + "}" + _NL)
check("returns R25: ...while `return` then a newline then a spanning template is the stated ceiling "
      "-- read as a bare `return`", _f == [], f"{_f}")
# A `{` BODY after a return type ending in a literal TYPE is a body, not a literal-valued arrow
# (round 5): the refusal keys on the `=>` before the body token.
_BRACE = [_k for _k, _src in {
    "Allman brace after a literal type": "function A(): JSX.Element | 'x'" + _NL + "{" + _NL + "  return <A />" + _NL + "}" + _NL,
    "wrapped union ending in a literal": "function A(x: number):" + _NL + "  | 'primary'" + _NL + "  | 'secondary' {" + _NL + "  return <A />" + _NL + "}" + _NL,
}.items() if lex.read_ts_jsx_defs(_src) != [("A", 1)]]
check("returns R25: ...and a body brace after a return type ending in a literal type is a body, "
      "so the component routes", not _BRACE, f"{_BRACE}")

# D1..D5 — the declaration: one legal spelling, four named refusals at the row.
check("returns D1: `tsx.function+returns:jsx` parses to its four parts",
      lex.parse_cell_key("tsx.function+returns:jsx") == ("tsx", "function", "returns", "jsx"),
      repr(lex.parse_cell_key("tsx.function+returns:jsx")))
for _bad, _needle in (("tsx.function+returns:html", "closed set is jsx"),
                      ("tsx.type+returns:jsx", "only the `function` surface")):
    try:
        lex.parse_cell_key(_bad)
        check(f"returns D2: `{_bad}` is refused", False, "no ConfError")
    except lex.ConfError as _e:
        check(f"returns D2: `{_bad}` is refused, naming why", _needle in str(_e), str(_e))
for _ext, _pset in (("ts", "ts-tokens"), ("py", "python-ast")):
    code, out = run_case({"src/a.tsx": "const A = () => <div />;\n"},
                         _TSX_CONF + "\nCELLS:\n  tsx.function  camel\n\n  " + _ext
                         + ".function+returns:jsx  pascal\n")
    check(f"returns D3: a `returns` selector on `{_ext}` is a declaration-time refusal naming "
          f"`{_pset}` and `tsx-tokens`",
          code != 0 and f"reads with '{_pset}'" in out and "only tsx-tokens" in out, out)
check("returns D4: every pattern set the conf reader lets a `returns` selector ride resolves in "
      "PARSERS to the JSX reader",
      bool(_lc.RETURNS_PATTERN_SETS)
      and all(lex.PARSERS.get(_p) is lex.parse_tsx_defs for _p in _lc.RETURNS_PATTERN_SETS),
      repr(_lc.RETURNS_PATTERN_SETS))
check("returns D5: the kind is in the closed set and its literal set is non-empty",
      "returns" in _lc.SELECTOR_KINDS and _lc.RETURNS_LITERALS == ("jsx",),
      f"{_lc.SELECTOR_KINDS} {_lc.RETURNS_LITERALS}")

# E1..E5 — the routing, end to end through the engine.
_RET_FILES = {"src/a.tsx": "export const BuildCard = () => <div />;\n"
                           "export function loadPanel() {\n  return <p />;\n}\n"
                           "const buildRow = () => 1;\nconst LoadRow = () => 2;\n"
                           "const cols = [{ add: (r) => <td>{r}</td>, load: () => <b /> }];\n"
                           "function loadHtml() { return mount(<BuildCard />); }\n"}
_RET_CONF = _TSX_CONF + "\nCELLS:\n  tsx.function  camel\n\n  tsx.function+returns:jsx  pascal\n"
code, out = run_case(_RET_FILES, _RET_CONF)
check("returns E1: the component with a camel name reds in the SELECTOR's row, against pascal",
      code != 0 and "VIOLATION  loadPanel  satisfies camel, not pascal" in out, out)
check("returns E1: ...the helper with a pascal name reds in the PARENT's row, against camel",
      "VIOLATION  LoadRow  satisfies pascal, not camel" in out, out)
check("returns E1: ...and the partition is 2 routed of 7, so the two members and the test helper "
      "stayed in the parent",
      "tsx.function+returns:jsx.conv 1 of 2 against pascal" in out
      and "tsx.function.conv 1 of 5 against camel" in out, out)
check("returns E1: ...where the `add` and `load` members are NOT violations of either row",
      "VIOLATION  add " not in out and "VIOLATION  load " not in out, out)
code, out = run_case({"src/a.tsx": _RET_FILES["src/a.tsx"].replace("loadPanel", "LoadPanel")
                      .replace("LoadRow", "loadRow")},
                     _RET_CONF + "\nPINS:\n  tsx.function.conv  0\n\n  tsx.function+returns:jsx.conv  0\n")
check("returns E2: with both names at their role's case and both pins at 0, the run is GREEN",
      code == 0, out)
code, out = run_case(_RET_FILES, _RET_CONF, args=("--suggest", "loadPanel", "--as", "tsx.function"))
check("returns E3: `--suggest` on the parent says a `returns` selector cannot be resolved from a "
      "name, so its answer is the parent's",
      "declares a `returns` selector (`jsx`)" in out and "this answer is the parent cell's" in out,
      out)
code, out = run_case({"src/a.tsx": "const renderRow = () => <tr />;\nconst buildX = () => 1;\n"},
                     _RET_CONF + "\n  tsx.function+prefix:render  camel\n")
_amb = [ln for ln in out.splitlines() if "AMBIGUOUS SELECTOR" in ln]
check("returns E4: a render helper matching BOTH a prefix and the returns selector is refused as "
      "AMBIGUOUS, naming `+returns:jsx` on the refusal line — the composition this grammar does "
      "not offer, stated rather than resolved by row order",
      code != 0 and len(_amb) == 1 and "+returns:jsx" in _amb[0] and "+prefix:render" in _amb[0],
      repr(_amb))
code, out = run_case({"src/a.tsx": "const buildX = () => 1;\nfunction loadY() { return mount(<A />); }\n"},
                     _RET_CONF)
check("returns E5: a corpus where nothing returns an element reds the selector as a DEAD CELL",
      code != 0 and "DEAD CELL — `tsx.function+returns:jsx`" in out, out)
code, out = run_case({"src/a.tsx": "export const BuildCard = () => <div />;\n"},
                     _RET_CONF + "\nPINS:\n  tsx.function.conv  0\n\n  tsx.function+returns:jsx.conv  0\n")
check("returns E6: a PARENT whose selector routed every name is NOT a dead cell — the partition "
      "is complete, and a components-only tree is green until its first helper lands",
      code == 0 and "DEAD CELL —" not in out and "tsx.function.conv 0 of 0 against camel" in out, out)
# ONE LINE, two DECLARATIONS. Not a declarator list -- `const a = () => 1, b = () => 2` yields only
# `a` from this reader, a pre-existing gap filed as TOOL-aGradedDialect-11 -- but two statements.
code, out = run_case({"src/a.tsx": "export function BuildA() { return <a />; } function loadB() { return 1; }\n"},
                     _RET_CONF + "\nPINS:\n  tsx.function.conv  0\n\n  tsx.function+returns:jsx.conv  0\n")
check("returns E7: two declared functions on ONE line carry their own marks -- the helper stays camel "
      "in the parent and the component alone is routed, so the run is GREEN",
      code == 0 and "tsx.function.conv 0 of 1 against camel" in out
      and "tsx.function+returns:jsx.conv 0 of 1 against pascal" in out, out)

# ---- S4: the selector's pin, and what an ABSENT one means ---------------------------------------
#
# A selector'd key with NO pin row of its own reads as a pin of `0`. It never inherits the parent's
# count and its offenders are never folded back into the parent's row — folding is the one
# implementation that satisfies every criterion above while defeating the ratchet this exists to
# build, which is why it is refused by an arm rather than left to taste.
_PINNED = (_SEL_BOTH + "\nPINS:\n  py.function.conv  0\n\n  py.function+prefix:load.conv  1\n")
code, out = run_case(_SEL_FILES, _PINNED)
check("S4: with a pin row for each cell at its own count, the run is GREEN", code == 0, out)
code, out = run_case(_SEL_FILES, _SEL_BOTH + "\nPINS:\n  py.function.conv  0\n")
check("S4: with the selector's pin row DELETED it reads as 0 and reds on its OWN count",
      code != 0 and "py.function+prefix:load.conv 1 against declared pin 0" in out, out)
check("S4: ...and the parent's row stays green, so nothing was folded into it",
      "py.function.conv 0 against declared pin" not in out, out)
# The ratchet is SEPARATE in both directions: one row moving leaves the other's verdict alone.
code, out = run_case({**_SEL_FILES, "core/b.py": "def buildUser():\n    pass\n"}, _PINNED)
check("S4: a new PARENT offender reds the parent's row and leaves the selector's green",
      code != 0 and "py.function.conv 1 against declared pin 0" in out
      and "py.function+prefix:load.conv 1 against declared pin" not in out, out)
code, out = run_case({**_SEL_FILES, "core/b.py": "def load_more():\n    pass\n"}, _PINNED)
check("S4: a new SELECTOR offender reds the selector's row and leaves the parent's green",
      code != 0 and "py.function+prefix:load.conv 2 against declared pin 1" in out
      and "py.function.conv 0 against declared pin" not in out, out)

# ---- TOOL-aSurfacedLexicon-7: the P1 split into DEBT and UNRULED --------------------------------
#
# `fetch` is banned by BASE_CONF's own `load … NOT fetch` clause AND sits in the canon's `load`
# cluster, so it is DEBT under either source; `frobnicate` is in no cluster and no clause, so it is
# UNRULED. One fixture, both halves, and the two are asserted to be textually DISTINCT — a reader
# who cannot tell a rename from a scoping question has the refusal this unit exists to replace.
_SPLIT_FILES = {"core/a.py": "def fetch_user():\n    pass\n\n\ndef frobnicate_it():\n    pass\n"}
# PINNED AT THE COUNT IT PRODUCES, so `--list` prints each offender ONCE. Under a red pin the
# authoring listing and the refusal block both print the same line, and every `== 1` below would be
# asserting against the wrong number for the wrong reason.
_SPLIT_CONF = BASE_CONF.replace('VERB_OFFENDER_PIN="0"', 'VERB_OFFENDER_PIN="2"')
code, out = run_case(_SPLIT_FILES, _SPLIT_CONF, args=("--list",))
check("S1: the split's own fixture is GREEN, so every line below is read from a passing run",
      code == 0, out)
_DEBT_LINE = [ln for ln in out.splitlines() if "fetch_user" in ln]
_UNRULED_LINE = [ln for ln in out.splitlines() if "frobnicate_it" in ln]
check("AC5: a canon-clustered leading token is classified DEBT",
      len(_DEBT_LINE) == 1 and "DEBT:" in _DEBT_LINE[0], repr(_DEBT_LINE))
check("AC5: ...and the DEBT line names the REPLACEMENT IDENTIFIER, not just the verb",
      len(_DEBT_LINE) == 1 and "rename to `load_user`" in _DEBT_LINE[0], repr(_DEBT_LINE))
check("AC6: a token in NO cluster is classified UNRULED",
      len(_UNRULED_LINE) == 1 and "UNRULED:" in _UNRULED_LINE[0], repr(_UNRULED_LINE))
check("AC6: ...and the UNRULED line proposes NO replacement",
      len(_UNRULED_LINE) == 1 and "rename to" not in _UNRULED_LINE[0], repr(_UNRULED_LINE))
check("AC6: ...and the two messages are textually distinct",
      len(_DEBT_LINE) == 1 and len(_UNRULED_LINE) == 1
      and "DEBT:" not in _UNRULED_LINE[0] and "UNRULED:" not in _DEBT_LINE[0],
      repr(_DEBT_LINE + _UNRULED_LINE))
# S2 — the per-token site census, which is the figure that tells a one-off name from a house idiom.
check("S2: the UNRULED line carries its token's corpus-wide site count",
      len(_UNRULED_LINE) == 1 and "1 definition(s) corpus-wide lead with it" in _UNRULED_LINE[0],
      repr(_UNRULED_LINE))
_MANY = {"core/a.py": "def frob_a():\n    pass\n\n\ndef frob_b():\n    pass\n\n\ndef frob_c():\n"
                      "    pass\n"}
_c, _many_out = run_case(_MANY, BASE_CONF.replace('VERB_OFFENDER_PIN="0"',
                                                  'VERB_OFFENDER_PIN="3"'), args=("--list",))
check("S2: ...and the count is the TOKEN's, not a constant",
      _many_out.count("3 definition(s) corpus-wide lead with it") == 3, _many_out)

# S6 — the split on the count line, and the identity that it is a SPLIT of the offender total.
_SPLIT_ROW = [ln for ln in out.splitlines() if "P1 verb" in ln and "graded=" in ln]
check("S6: the P1 count line carries debt and unruled beside the sum they add to",
      len(_SPLIT_ROW) == 1 and "offenders=2 (debt=1 + unruled=1)" in _SPLIT_ROW[0], repr(_SPLIT_ROW))

# AC8, arm one — THE CLASSIFIER OVER THE WHOLE INDEX, not over the two tokens a fixture happens to
# carry. A classifier that collapses to one bucket satisfies every end-to-end arm above with either
# constant substituted, which is why the population is asserted rather than sampled.
import canon as _canon  # noqa: E402

_FORMS = _canon.build_form_index()
_MISCLASSED = sorted(f for f in _FORMS if not _lex.read_debt_gloss(f)[0])
check("AC8: EVERY key of canon.build_form_index() classifies as DEBT",
      not _MISCLASSED and len(_FORMS) > 0, f"{len(_FORMS)} keys, unclassified: {_MISCLASSED}")
check("AC8: ...and a token the index does not hold classifies as UNRULED",
      _lex.read_debt_gloss("frobnicate") == ("", "") and "frobnicate" not in _FORMS)
check("AC8: ...and the representative it names is the cluster's, not the token itself",
      _lex.read_debt_gloss("fetch")[0] == "load" and _lex.read_debt_gloss("get")[0] == "read",
      repr((_lex.read_debt_gloss("fetch"), _lex.read_debt_gloss("get"))))

# S3 — THE PRECEDENCE, in a fixture that MANUFACTURES the disagreement, so this arm holds in an
# adopter's tree whatever their declaration says. `install` is `init`'s cluster-mate in the canon;
# the fixture declares `add … NOT install`, and the declaration must win.
_PREC_CONF = SUGGEST_CONF.replace("add     append to an existing collection — NOT `push`",
                                  "add     append to an existing collection — NOT `install`")
_c, _prec = run_case({"core/a.py": "def build_x():\n    pass\n"}, _PREC_CONF,
                     args=("--suggest", "install_thing", "--as", "py.function"))
check("AC3: --suggest follows the DECLARATION where it and the canon disagree",
      "use `add_thing`" in _prec and "the declaration says" in _prec, _prec)
check("AC3: ...and it does NOT answer the canon's representative for that token",
      "init_thing" not in _prec, _prec)
_c, _canon_only = run_case({"core/a.py": "def build_x():\n    pass\n"}, SUGGEST_CONF,
                           args=("--suggest", "install_thing", "--as", "py.function"))
check("AC3: ...while with NO clause naming it, the canon answers instead",
      "use `init_thing`" in _canon_only and "the shipped canon says" in _canon_only, _canon_only)
# Fork F2, decided as its recommendation: the canon's representative is proposed even where the
# declaration carries no row for it, and the line SAYS the row is owed. Suppressing the advice
# leaves the author with a refusal and nothing else.
check("F2: a canon representative absent from the declaration is proposed AND flagged",
      "use `init_thing`" in _canon_only and "carries NO row for it" in _canon_only, _canon_only)
_c, _scope = run_case({"core/a.py": "def build_x():\n    pass\n"}, SUGGEST_CONF,
                      args=("--suggest", "frobnicate_thing", "--as", "py.function"))
check("AC6: --suggest names a token in neither source a SCOPING question, and proposes nothing",
      "SCOPING question" in _scope and "use `" not in _scope, _scope)

# AC8, arm two — OVER THE DECLARATION THIS KIT IS INSTALLED BESIDE, so AC3 cannot decay into a
# criterion that cannot fail without something going red first. A declaration whose every negative
# agrees with the canon adds no boundary the canon did not already supply, and the precedence rule
# is then unobservable in that tree — which is the arm-that-cannot-fail shape one level up. This leg
# is `subject = kit` and runs only under GATE_SELFTESTS=1, so it cannot red an adopter's push.
_PREC_ROOT = KIT.parent.parent
_PREC_PATH = _PREC_ROOT / ".lexicon.conf"
if _PREC_PATH.exists():
    from lexicon_conf import load_conf as _load_conf  # noqa: E402

    _rban = _lex.build_banned_index(_load_conf(_PREC_PATH))
    _DISAGREE = sorted(t for t, v in _rban.items() if t in _FORMS and _FORMS[t] != v)
    check("AC8: this tree's declaration names at least one token the canon spells differently",
          bool(_DISAGREE),
          f"{_PREC_PATH}: every NOT clause agrees with the canon, so --suggest's precedence rule "
          f"has no observable case here; declare a negative the canon does not already supply")
    if _DISAGREE:
        _tok = _DISAGREE[0]
        # THIS TREE'S DECLARATION, PLUS THE ONE CELL THAT MAKES THE VERB PATH ASKABLE. `--as` became
        # required at TOOL-aSurfacedLexicon-8 and the leading-token check runs only on a cell arming
        # `vocab`; this repo's tracked CELLS block arms none until TOOL-aSurfacedLexicon-12 writes
        # the matrix, so a run against the tracked file as it stands would observe an
        # undeclared-cell refusal rather than the precedence this arm exists to grade. The NEGATIVE
        # is still read from the tracked declaration — `_rban` above is parsed from it — so the arm
        # keeps grading the file it names and only the CELL is supplied.
        _PCONF = _load_conf(_PREC_PATH)
        _PCELLS = _PCONF.get("CELLS") or {}
        _vocab_cell = next((c for c, (_cv, _fl) in _PCELLS.items()
                            if "vocab" in _fl and "+" not in c and c.endswith(".function")), "")
        _prec_text = _PREC_PATH.read_text(encoding="utf-8")
        if not _vocab_cell:
            # The cell is SYNTHESISED from the declaration's own LANGS rather than spelled here: a
            # CELLS row naming an extension LANGS does not declare is a `load_conf` refusal, so a
            # literal `py.function` would work on this repo and refuse on an adopter declaring no
            # python. The first declared extension with no `function` row is the one that cannot
            # collide with a row already there.
            from lexicon_conf import langs as _langs  # noqa: E402

            _ext = next((e for e, _ps, _md in _langs(_PCONF)
                         if f"{e}.function" not in _PCELLS), "")
            _vocab_cell = f"{_ext}.function" if _ext else ""
            _prec_text = _prec_text.replace("\nCELLS:\n",
                                            f"\nCELLS:\n  {_vocab_cell}  snake  vocab\n\n", 1)
    if _DISAGREE and not _vocab_cell:
        check("AC8: SKIPPED — this declaration arms no `vocab` function cell and every extension it "
              "declares already carries a `function` row, so the precedence arm has no cell to ask "
              "through", True)
    elif _DISAGREE:
        with build_scratch_dir() as _ptd:
            _proot = Path(_ptd)
            subprocess.run(["git", "init", "-q", "--template="], cwd=_proot, check=True, capture_output=True)
            (_proot / ".lexicon.conf").write_text(_prec_text, encoding="utf-8", newline="\n")
            _sr = subprocess.run([sys.executable, str(KIT / "lexicon.py"), "--suggest",
                                  f"{_tok}_thing", "--as", _vocab_cell],
                                 cwd=_proot, capture_output=True, text=True)
        check("AC8: ...and --suggest answers the DECLARATION's verb for it, not the canon's",
              f"use `{_rban[_tok]}_thing`" in _sr.stdout
              and f"use `{_FORMS[_tok]}_thing`" not in _sr.stdout,
              f"token {_tok!r}: conf {_rban[_tok]!r} vs canon {_FORMS[_tok]!r} -> {_sr.stdout!r}")
else:
    check("AC8: SKIPPED — no .lexicon.conf beside the kit, so the precedence arm has no "
          "declaration to read", True)

# ---- S4/S5: the per-cell pin rows, and the emission that produces them ---------------------------
#
# THE ROWS ARE SCOPED TO DECLARED `vocab` CELLS. With none declared the emission is EMPTY and the
# scalar is the only verb ratchet — which is the state this unit LANDS in on the tracked tree, so it
# is asserted rather than assumed.
_c, _no_vocab = run_case(_SPLIT_FILES, _SPLIT_CONF, args=("--measure",))
check("S4: with no `vocab` cell declared, --measure emits NO pin rows",
      ".debt" not in _no_vocab and ".unruled" not in _no_vocab
      and 'VERB_OFFENDER_PIN="2"' in _no_vocab, _no_vocab)

_VOCAB = _SPLIT_CONF + "\nCELLS:\n  py.function  dark vocab\n"
_c, _meas = run_case(_SPLIT_FILES, _VOCAB, args=("--measure",))
check("S5: --measure emits both rows for an armed `vocab` cell",
      "  py.function.debt  1" in _meas and "  py.function.unruled  1" in _meas, _meas)
# S5 — THE BLANK LINE IS THE CONTRACT, not the formatting. `_parse_pins` refuses two rows whose line
# numbers differ by one, so a dense emission is bytes the wiring leg rejects.
#
# THE INDICES ARE SEARCHED, NEVER `.index()`d. A revert that empties the emission would make
# `.index()` raise, and a suite that CRASHES has failed no NAMED arm — which is the one outcome the
# build rule behind this file forbids. Found by running exactly that revert.
_ML = _meas.splitlines()
_di = next((i for i, ln in enumerate(_ML) if ln.startswith("  py.function.debt ")), -1)
_ui = next((i for i, ln in enumerate(_ML) if ln.startswith("  py.function.unruled ")), -1)
check("S5: ...separated by exactly one blank line, which is what its reader REQUIRES",
      _di >= 0 and _ui == _di + 2 and _ML[_di + 1] == "", repr((_di, _ui, _ML)))

# THE ROUND TRIP: the emitter's own bytes, pasted, leave the reader green. This is the arm that
# would have caught a dense emission by contradiction rather than by inspection.
_PINNED_VOCAB = _VOCAB + "\nPINS:\n  py.function.debt  1\n\n  py.function.unruled  1\n"
code, out = run_case(_SPLIT_FILES, _PINNED_VOCAB)
check("AC7: the emitted rows, pasted back, leave the declaration GREEN",
      code == 0 and "py.function.debt 1 against declared pin 1" in out
      and "py.function.unruled 1 against declared pin 1" in out, out)
code, _dense = run_case(_SPLIT_FILES,
                        _VOCAB + "\nPINS:\n  py.function.debt  1\n  py.function.unruled  1\n")
check("AC7: ...and the SAME rows written dense are a refusal naming both line numbers",
      code != 0 and "are adjacent" in _dense and "'py.function.debt'" in _dense
      and "'py.function.unruled'" in _dense, _dense)

# AC9 — THE REDISTRIBUTION. A DEBT-leading definition renamed to an UNRULED-leading token holds the
# corpus total, so the scalar greens and only the per-cell pair can see it. Both directions red,
# because the pin is a two-sided equality on each row.
_MOVED = {"core/a.py": "def demand_user():\n    pass\n\n\ndef frobnicate_it():\n    pass\n"}
code, _redis = run_case(_MOVED, _PINNED_VOCAB)
check("AC9: a DEBT->UNRULED rename reds BOTH moved rows",
      code != 0 and "py.function.debt MOVED 1 -> 0" in _redis
      and "py.function.unruled MOVED 1 -> 2" in _redis, _redis)
check("AC9: ...while the corpus offender TOTAL is unchanged, so the scalar stays green",
      "verb offenders" not in _redis and "offenders=2 (debt=0 + unruled=2)" in _redis, _redis)
_code, _scalar_only = run_case(_MOVED, _SPLIT_CONF)
check("AC9: ...and the SAME rename under the single scalar alone exits 0",
      _code == 0, _scalar_only)

# THE TWO REFUSALS `measure_vocab_cells` raises, because a `vocab` row whose pair would count a
# population it does not describe is a pin ratcheting the wrong thing.
code, out = run_case(_SPLIT_FILES, _SPLIT_CONF + "\nCELLS:\n  py.constant  dark vocab\n")
check("S4: `vocab` on a surface P1 does not grade is a NAMED refusal",
      code != 0 and "VOCAB ON THE WRONG SURFACE" in out and "py.constant" in out, out)
code, out = run_case(_SPLIT_FILES,
                     _SPLIT_CONF + "\nCELLS:\n  py.function  dark\n\n"
                                   "  py.function+prefix:fetch  dark vocab\n")
check("S4: `vocab` on a ROUTED subset is a NAMED refusal, not a parent's count under its name",
      code != 0 and "VOCAB ON A ROUTED SUBSET" in out, out)

# ---- TOOL-aSurfacedLexicon-11: the canon overlay, and the stamp that records it ------------------
#
# THE MERGE IS ASSERTED THROUGH ALL THREE ACCESSORS, never through the index alone. Two of the three
# iterate `CLUSTERS` themselves and never call `build_form_index`, so an arm checking only the index
# is the probe that missed this unit's design defect for two revisions of its own spec.

# AC5 — with NO overlay, every accessor returns exactly what the SHIPPED tuple gives it. Compared
# against the module's own constant in this process, not against a reading remembered at a sha.
_MERGED_NOOP = _canon.build_clusters({})
check("AC5: an EMPTY overlay leaves the cluster tuple identical to canon.CLUSTERS",
      _MERGED_NOOP == _canon.CLUSTERS, repr(_MERGED_NOOP[:2]))
check("AC5: ...and all three accessors answer identically with it and with no argument",
      _canon.build_form_index(_MERGED_NOOP) == _canon.build_form_index()
      and all(_canon.read_gloss(r, _MERGED_NOOP) == _canon.read_gloss(r)
              and _canon.render_negative(r, _MERGED_NOOP) == _canon.render_negative(r)
              for r, _g, _o in _canon.CLUSTERS))

# AC6 — the three row directions, each through build_form_index AND read_gloss AND render_negative.
#
# EVERY INDEX READ IS A `.get()`, NEVER A SUBSCRIPT, and that is not style. Reverting the merge was
# the staged break these arms exist to fail under, and with a subscript the revert raised `KeyError`
# instead: the suite CRASHED and failed no NAMED arm, which is the one outcome the build rule
# behind this file forbids. Found by running exactly that revert.
_REPLACED = _canon.build_clusters({"load": ("siphon",)})
check("AC6: a row naming an existing representative REPLACES that cluster's alternatives",
      _canon.build_form_index(_REPLACED).get("siphon") == "load"
      and "fetch" not in _canon.build_form_index(_REPLACED),
      repr(_canon.build_form_index(_REPLACED).get("fetch")))
check("AC6: ...and the other two accessors read the replacement, not the shipped tuple",
      _canon.render_negative("load", _REPLACED) == " — NOT `siphon`"
      and _canon.read_gloss("load", _REPLACED) == _canon.read_gloss("load"),
      repr(_canon.render_negative("load", _REPLACED)))

_ADDED = _canon.build_clusters({"frobnicate": ("frob", "fnord")})
check("AC6: a row naming a NEW representative ADDS a cluster",
      _canon.build_form_index(_ADDED).get("frob") == "frobnicate"
      and "frob" not in _canon.build_form_index(),
      repr(_canon.build_form_index(_ADDED).get("frob")))
check("AC6: ...and an ADDED cluster renders a negative but carries NO gloss, which is the "
      "limit S8 records",
      _canon.render_negative("frobnicate", _ADDED) == " — NOT `frob`"
      and _canon.read_gloss("frobnicate", _ADDED) == "",
      repr((_canon.render_negative("frobnicate", _ADDED),
            _canon.read_gloss("frobnicate", _ADDED))))

_DELETED = _canon.build_clusters({"-measure": ()})
check("AC6: a row leading with a minus DELETES a shipped cluster",
      "measure" not in _canon.build_form_index(_DELETED)
      and "count" not in _canon.build_form_index(_DELETED)
      and "measure" in _canon.build_form_index(),
      repr(_canon.build_form_index(_DELETED).get("count")))
check("AC6: ...and the other two accessors answer for a deleted cluster as for one never shipped",
      _canon.read_gloss("measure", _DELETED) == ""
      and _canon.render_negative("measure", _DELETED) == "",
      repr((_canon.read_gloss("measure", _DELETED),
            _canon.render_negative("measure", _DELETED))))


def read_canon_refusal(rows):
    """The refusal message `build_clusters` raises for `rows`, or `""` where it does not raise."""
    try:
        _canon.build_clusters(rows)
    except ValueError as exc:
        return str(exc)
    return ""


# AC7 — the FOUR refusals, each asserted to be TEXTUALLY DISTINCT from the other three. A config
# grammar with an undefined branch grows one by accident, and four refusals that read alike are
# one refusal wearing four hats.
#
# FOUR, not the three this block used to carry. `build_clusters`'s own docstring has named four
# since the door landed, and the missing one was the minus row that ALSO carries alternatives:
# deleting that branch left this whole suite green, because a `-build frobnicate` row then deletes
# the cluster and silently discards the alternatives the owner typed — an overlay row half of which
# did nothing, with no refusal and no report.
_DUPE = read_canon_refusal({"frobnicate": ("fetch",)})
_NOALT = read_canon_refusal({"frobnicate": ()})
_ABSENT = read_canon_refusal({"-frobnicate": ()})
_MINUSALT = read_canon_refusal({"-build": ("frobnicate",)})
check("AC7: an overlay row putting one form in TWO clusters raises",
      "two clusters" in _DUPE and "'fetch'" in _DUPE, _DUPE)
check("AC7: an ADD row carrying no alternative raises",
      "no alternative" in _NOALT, _NOALT)
check("AC7: a minus row naming no shipped cluster raises, rather than silently doing nothing",
      "does not carry" in _ABSENT, _ABSENT)
# THE ALTERNATIVES ARE NAMED BACK, which is the half a bare exit-code assertion would miss: an
# owner who typed a delete and a replacement on one row has to be told WHICH tokens the grammar
# will not honour, or the refusal sends them back to guess.
check("AC7: a minus row that ALSO carries alternatives raises, rather than deleting the cluster "
      "and discarding the alternatives it was handed",
      "must carry no alternatives" in _MINUSALT and "frobnicate" in _MINUSALT, _MINUSALT)
check("AC7: ...and the four messages are pairwise distinct",
      len({_DUPE, _NOALT, _ABSENT, _MINUSALT}) == 4
      and all((_DUPE, _NOALT, _ABSENT, _MINUSALT)),
      repr((_DUPE, _NOALT, _ABSENT, _MINUSALT)))

# AC7, ONE LEVEL UP: the two token-shape refusals in the DECLARATION READER, which are a different
# guard in a different module from the four above. `_parse_canon` validates the row's token shape and
# nothing else — the merge owns every rule about what a row MEANS — so these are the only refusals
# standing between a punctuation-carrying row and `build_clusters`. Both were revertible with the
# whole suite green: `if not head.isalpha()` replaced by `if False` let `bui-ld` reach the merge as a
# representative naming a cluster that cannot exist, and an empty `bad` list let `frob-nicate` land
# as an alternative no corpus token can ever equal. Each arm reads the file-and-line prefix too,
# because a refusal that cannot say WHERE sends the owner to grep their own declaration.
_CANON_STAMP = '\ncanon_unfrozen="2026-09-05 node a — the arms that grade the row shape"\n'
_c, _o = run_case({"core/a.py": "def build_x():\n    pass\n"},
                  BASE_CONF + _CANON_STAMP + "\nCANON:\n  bui-ld  frobnicate\n")
check("CANON: a row KEY carrying punctuation is refused at the line, rather than reaching the "
      "cluster builder as a representative no shipped cluster can match",
      _c != 0 and "a CANON representative is alphabetic" in _o and "'bui-ld'" in _o,
      f"rc={_c} {_o}")
# THE POSITION PREFIX, matched as a SHAPE rather than by the declaration's filename. The refusal is
# `f"{p}:{lineno}: …"` and what the owner needs from it is a file and a line to open, so the shape is
# the whole assertion; the filename is the run's own scratch path and naming it here would also put
# a root-install spelling in a kit file, which is what the install-prefix ban keeps out.
check("CANON: ...and the refusal carries the file-and-line prefix the owner has to open",
      bool(re.search(r"\S+:\d+: a CANON representative", _o)), _o)
_c, _o = run_case({"core/a.py": "def build_x():\n    pass\n"},
                  BASE_CONF + _CANON_STAMP + "\nCANON:\n  build  frob-nicate\n")
check("CANON: a row naming a non-alphabetic ALTERNATIVE is refused, naming the offending token",
      _c != 0 and "non-alphabetic alternative(s)" in _o and "frob-nicate" in _o, f"rc={_c} {_o}")
check("CANON: ...and that refusal is textually distinct from the row-key one, so an owner who "
      "typed punctuation on either half is told which half",
      "a CANON representative is alphabetic" not in _o, _o)

# THE MERGE REACHES THE PRODUCT, end to end, through the two calls `run_suggest` actually makes.
_OVERLAY_TAIL = '\ncanon_unfrozen="2026-09-05 node a — the arm that proves the door"\n' \
                "\nCANON:\n  build  frobnicate\n"
_OVERLAY_CONF = BASE_CONF + _OVERLAY_TAIL
# TWO OVERLAY CONFS, and the split is not cosmetic. `--suggest --as` needs a CELLS block; a `--check`
# run over a one-function fixture with that same block reds on DEAD CELL for every row the fixture
# has no population for, which would make the posture arms below pass or fail for the wrong reason.
_OVERLAY_SUGGEST_CONF = SUGGEST_CONF + _OVERLAY_TAIL
_c, _ov = run_case({"core/a.py": "def build_x():\n    pass\n"}, _OVERLAY_SUGGEST_CONF,
                   args=("--suggest", "frobnicate_thing", "--as", "py.function"))
check("S2: --suggest answers the OVERLAY's representative for a form the shipped canon cannot "
      "resolve", "use `build_thing`" in _ov, _ov)
# THE OFFSETS ARE SEARCHED, NEVER `.index()`d: a revert that removes either string would make
# `.index()` raise, and a suite that CRASHES has failed no NAMED arm.
_POSTURE_AT, _ANSWER_AT = _ov.find("CANON UNFROZEN"), _ov.find("use `build_thing`")
check("S4: ...with the posture line, naming the row count and the stamp, ABOVE the answer",
      _POSTURE_AT >= 0 and _ANSWER_AT >= 0 and _POSTURE_AT < _ANSWER_AT
      and "1 owner row(s)" in _ov and "the arm that proves the door" in _ov, _ov)
_c, _frozen = run_case({"core/a.py": "def build_x():\n    pass\n"}, SUGGEST_CONF,
                       args=("--suggest", "frobnicate_thing", "--as", "py.function"))
check("S4: ...and with NO block declared the posture line is ABSENT, so it reports a state rather "
      "than decorating every run", "CANON UNFROZEN" not in _frozen, _frozen)

# S4 on the GATE path too, green and red alike, and above the counts on both.
_c, _ov_check = run_case({"core/a.py": "def build_x():\n    pass\n"}, _OVERLAY_CONF)
_CHK_POSTURE, _CHK_COUNTS = _ov_check.find("CANON UNFROZEN"), _ov_check.find("P1 verb")
check("AC4: the posture line prints on a --check run that exits 0, above the P1 count line",
      _c == 0 and _CHK_POSTURE >= 0 and _CHK_COUNTS >= 0 and _CHK_POSTURE < _CHK_COUNTS,
      f"rc={_c} {_ov_check}")
_c, _ov_red = run_case({"core/a.py": "def build_x():\n    pass\n\n\ndef frobnicate_it():\n    pass\n"},
                       _OVERLAY_CONF)
check("AC4: ...and on a run that exits non-zero",
      _c != 0 and "CANON UNFROZEN" in _ov_red, f"rc={_c} {_ov_red}")
check("AC4: ...where the overlay has made the offender DEBT rather than UNRULED, which is the "
      "merge reaching the offender line and not only the index",
      "rename to `build_it`" in _ov_red, _ov_red)

# S2 — THE PAIRING ITSELF: `read_debt_gloss` resolves the representative out of the merged INDEX and
# reads the gloss out of the merged TUPLE, and both arguments have to travel together. Passing a
# merged index beside the shipped tuple was the defect two revisions of this unit's spec carried,
# and every arm above is blind to it: on a REPLACE row the gloss is the shipped one either way, and
# an ADD row carries no gloss at all in either tuple. The ONE overlay that separates them deletes a
# shipped cluster and re-adds it under the same representative — legal in this grammar, two rows —
# which drops the shipped gloss while leaving the representative standing. `measure` is the cluster
# because `BASE_CONF` declares no row for it, so the declaration cannot supply the gloss instead.
_REGLOSS_CONF = BASE_CONF \
    + '\ncanon_unfrozen="2026-09-05 node a — the arm that pairs the index with the tuple"\n' \
      "\nCANON:\n  -measure\n  measure  count\n"
_c, _regloss = run_case({"core/a.py": "def count_rows():\n    pass\n"}, _REGLOSS_CONF)
check("S2: the DEBT line resolves its representative through the MERGED index",
      _c != 0 and "rename to `measure_rows`" in _regloss, _regloss)
check("S2: ...and reads its gloss out of the MERGED tuple, not the shipped one",
      "no gloss declared" in _regloss and "count a population" not in _regloss, _regloss)

# AC13 — F2's attribution line, observed in BOTH directions. An arm that only ever sees the line
# cannot tell it from the bare mismatch the ratchet already prints.
_AC13_FILES = {"core/a.py": "def frobnicate_a():\n    pass\n\n\ndef fetch_b():\n    pass\n"}
_c, _no_cause = run_case(_AC13_FILES, _PINNED_VOCAB)
check("AC13: without an overlay this fixture is GREEN, so the movement below is the overlay's",
      _c == 0, _no_cause)
# THE PHRASE, not the word. A bare `"CAUSE" not in …` matches inside `BECAUSE` and would report on
# a string this arm does not gate — the same defect one level down as an arm searching a whole file
# for its figure.
_CAUSE_LINE = "CAUSE — the CANON overlay is unfrozen"
check("AC13: ...and no CAUSE line is printed on it", _CAUSE_LINE not in _no_cause, _no_cause)
_AC13_OVERLAY = _PINNED_VOCAB \
    + '\ncanon_unfrozen="2026-09-05 node a — the arm that proves the cause"\n' \
      "\nCANON:\n  build  frobnicate\n"
_c, _cause = run_case(_AC13_FILES, _AC13_OVERLAY)
check("AC13: a stamped overlay MOVES the P1 pins, exactly as owner ruling Q2 makes it",
      _c != 0 and "py.function.debt MOVED 1 -> 2" in _cause
      and "py.function.unruled MOVED 1 -> 0" in _cause, _cause)
check("AC13: ...and the run names the OVERLAY as the cause, not the bare mismatch alone",
      _CAUSE_LINE in _cause and "1 owner row(s)" in _cause, _cause)
# The redistribution fixture from AC9 above moves the same two rows with NO overlay declared. This
# is the arm that stops the CAUSE line from decaying into a second spelling of "MOVED".
check("AC13: ...while the SAME two rows moving with no overlay carry no CAUSE line",
      "MOVED" in _redis and _CAUSE_LINE not in _redis, _redis)

# S7 — the structural guard, and its own failing case. The scaffold derives from the corpus; an
# overlay it proposed would be the mirror arriving through the door built for a human.
_c, _guard_green = run_case(_SPLIT_FILES, _SPLIT_CONF)
check("AC8: with no `CANON:` header in the scaffold's emitted body, the run exits 0",
      _c == 0 and "SCAFFOLD EMITS" not in _guard_green, _guard_green)
_c, _guard_red = run_case(
    _SPLIT_FILES, _SPLIT_CONF,
    patch=("scaffold_lexicon.py", 'body.append("")',
           'body.append("CANON:")\n    body.append("")'))
check("AC8: ...and with one staged into it the run exits non-zero, naming the file and the line",
      _c != 0 and "SCAFFOLD EMITS A `CANON:` BLOCK HEADER" in _guard_red
      and "scaffold_lexicon.py:" in _guard_red, _guard_red)
# THE THIRD STATE, and it was a SILENT PASS. The guard's `if _scaffold.is_file()` carried no `else`,
# so deleting or renaming the file it reads turned a structural refusal into a green run that said
# nothing — a skip wearing a pass's clothes, over the one arm standing between the scaffold and the
# canon door. The kit copy is run with that file DROPPED, which is the only way this branch is
# reachable at all: the guard reads the installed kit, never a fixture corpus.
check("AC8: ...and with the file PRESENT nothing is announced, so the line below reports a state",
      "SCAFFOLD GUARD SKIPPED" not in _guard_green, _guard_green)
# THIS FILE GOES WITH IT, and the reason is worth a line: `selftest.py` imports `scaffold_lexicon`
# for the shared-catalog arm, so dropping the scaffolder alone reds the SELF-CONTAINMENT guard on a
# dangling sibling import — a real refusal, but a different one, and an arm asserting the run stays
# green would have been measuring that instead. The pair is what an adopter who took the kit without
# the scaffolder actually has.
_c, _guard_gone = run_case(_SPLIT_FILES, _SPLIT_CONF,
                           drop=("scaffold_lexicon.py", "selftest.py"))
check("AC8: an ABSENT scaffold ANNOUNCES the skip and names the file it could not read",
      "SCAFFOLD GUARD SKIPPED" in _guard_gone and "scaffold_lexicon.py" in _guard_gone,
      _guard_gone)
check("AC8: ...and says the arm went UNEXERCISED rather than letting a green row read as verified",
      "UNEXERCISED" in _guard_gone, _guard_gone)
check("AC8: ...and it is a REPORT, so an adopter who took the kit without the scaffolder is green",
      _c == 0, f"rc={_c} {_guard_gone}")
# AC9 — the NEAR-MISS the narrowed predicate deliberately does not count, pinned here so a later
# reader knows the loose form's count of 1 is by design rather than an oversight.
_SCAFFOLD_SRC = (KIT / "scaffold_lexicon.py").read_text(encoding="utf-8").splitlines()
_LOOSE = [i + 1 for i, ln in enumerate(_SCAFFOLD_SRC) if "CANON" in ln]
_NARROW = [i + 1 for i, ln in enumerate(_SCAFFOLD_SRC) if _lex._CANON_HEADER_RE.search(ln)]
check("AC9: the narrowed predicate matches nothing in the shipped scaffold", not _NARROW,
      repr(_NARROW))
# THE LOOSE HALF IS GRADED AS A CLASS, not pinned at a count, and the count is why. It asserted
# `len(_LOOSE) == 1` and that the one hit was the `PROPOSED from the SHIPPED CANON` line —
# a figure beside the population it counts, which went stale the moment a second sentence had reason
# to name the overlay: TOOL-aGradedDialect-4's verb-pin comment names `CANON:` as the door a large
# offender share is answered through, and that landing redded this arm while the narrow predicate,
# the one thing here that guards anything, stayed correctly empty. What the near-miss actually is
# is PROSE — a source comment, or a line emitting a conf COMMENT — and every hit being prose is the
# property worth asserting. A hit that is neither reds, and so does an empty population.
_LOOSE_PROSE = [_n for _n in _LOOSE if _SCAFFOLD_SRC[_n - 1].lstrip().startswith("#")
                or '"#' in _SCAFFOLD_SRC[_n - 1] or "'#" in _SCAFFOLD_SRC[_n - 1]]
check("AC9: ...while every LOOSE hit is prose — a comment the narrowing spares a rewording of, "
      "never an emitted block header", bool(_LOOSE) and _LOOSE_PROSE == _LOOSE,
      f"loose={_LOOSE} prose={_LOOSE_PROSE}")

# S5 — THE RECORDED HALF OF THE DOOR, on `adopt-lexicon.sh --check`, and it was the largest hole in
# this unit. NOTHING exercised either stamp refusal: this repo declares no `CANON:` block, so the
# row-count guard arming them is false on every real bar, and replacing that guard with a constant
# false deleted BOTH refusals with every leg in the suite still green. The mechanism that enforces
# RECORDING is the one mechanism that must not be silently removable, because a quiet unfreeze is
# the mirror defect with an extra step.
#
# EVERY CASE RUNS THE SCRIPT and asserts its MESSAGE, never its exit code: `check_skill` reds in a
# sandbox that carries no rendered Skill, so all four runs are non-zero whatever the stamp says and
# an exit-code arm here would pass on the Skill and prove nothing about the door.
_STAMP: dict = {}
for _label, _tail in (
        ("empty", "\nCANON:\n  build  frobnicate\n  load  hydrate\n"),
        ("noreason", '\ncanon_unfrozen="2026-09-05 node a"\n\nCANON:\n  build  frobnicate\n'),
        ("stamped", '\ncanon_unfrozen="2026-09-05 node a — our stores are `hydrate`"\n'
                    "\nCANON:\n  load  hydrate\n"),
        ("frozen", "\n")):
    with build_scratch_dir() as _td:
        _sroot = Path(_td)
        shutil.copytree(KIT, _sroot / PFX / KIT_NAME,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        (_sroot / ".lexicon.conf").write_text(BASE_CONF + _tail, encoding="utf-8", newline="\n")
        subprocess.run(["git", "init", "-q", "--template="], cwd=_sroot, check=True)
        _sr = subprocess.run([BASH, f"{PFX}{KIT_NAME}/adopt-lexicon.sh", "--check"], cwd=_sroot,
                             capture_output=True, text=True)
        _STAMP[_label] = _sr.stdout + _sr.stderr
_EMPTY_STAMP_MSG = "declares a CANON: overlay"
_NO_REASON_MSG = "stamp carries no REASON"
check("S5: a `CANON:` block with an EMPTY `canon_unfrozen` is REFUSED by the wiring leg",
      _EMPTY_STAMP_MSG in _STAMP["empty"], _STAMP["empty"])
# THE COUNT IS THE GUARD. A refusal that fires is not evidence the ROWS were read — the two-row
# fixture is what separates a derived count from a constant, and the derivation is the half a
# `if false` revert removes.
check("S5: ...and the refusal reports the row count it read through the declaration reader",
      "(2 row(s))" in _STAMP["empty"], _STAMP["empty"])
check("S5: a stamp carrying a date and a node but NO reason is refused, under its own wording",
      _NO_REASON_MSG in _STAMP["noreason"] and _EMPTY_STAMP_MSG not in _STAMP["noreason"],
      _STAMP["noreason"])
check("S5: ...so the two refusals are distinguishable rather than one refusal wearing two hats",
      _EMPTY_STAMP_MSG in _STAMP["empty"] and _EMPTY_STAMP_MSG not in _STAMP["noreason"]
      and _NO_REASON_MSG in _STAMP["noreason"] and _NO_REASON_MSG not in _STAMP["empty"],
      repr((_STAMP["empty"][:80], _STAMP["noreason"][:80])))
check("S5: a reason-bearing stamp draws NEITHER refusal, so the two above are not a wall",
      _EMPTY_STAMP_MSG not in _STAMP["stamped"] and _NO_REASON_MSG not in _STAMP["stamped"],
      _STAMP["stamped"])
check("S5: ...and a declaration with no block draws neither either, which is the FROZEN state "
      "every adopter who is not the author sits in",
      _EMPTY_STAMP_MSG not in _STAMP["frozen"] and _NO_REASON_MSG not in _STAMP["frozen"],
      _STAMP["frozen"])

# AC12 gets NO arm here, and that is deliberate rather than missed: it is a `grep` over two
# documents, one of which is an adopter's own curated declaration. An arm asserting a sentence in
# that file would red every adopter whose conf predates this kit version — a gate on prose nobody
# but this repo can satisfy. §7 of the spec files it as a landing observation for the same reason.

# ---- TOOL-aSurfacedLexicon-8: `--suggest` becomes surface-aware -----------------------------------
#
# EVERY ARM BELOW NAMES THE DECLARATION IT IS MEASURED AGAINST, which is `SUGGEST_CONF` and never the
# tracked one: the tracked declaration arms two cells, so a criterion phrased against any other cell
# would observe this unit's OWN undeclared-cell refusal instead of the behaviour it asserts.


def read_suggestion(out: str) -> str:
    """The name `--suggest` proposed, as the FIRST backticked token of a `use ...` line, or `""`.

    Asserting the answer by VALUE rather than by substring, for the reason the round-2 review found
    one level up: the message template always prints the verb it wants, so a substring assertion
    passes on the template rather than on the suggestion.
    """
    for line in out.splitlines():
        if line.startswith("use `"):
            return line.split("`")[1]
    return ""


# AC1 — the banned TAIL, named in the answer. `FooManager` leads with `foo`, which is neither
# declared nor banned, so before this unit it exited on the "not in the declared table" branch
# answering about the wrong end of the name entirely.
#
# THE ARMING IS THE SURFACE, NOT A FLAG, since closing review B2: P2 grades every extracted type
# whatever any `CELLS` row says, so `--suggest` runs the tail check on any `type` cell and the
# `notail` flag — whose only reader was the branch that made the two surfaces disagree — is gone from
# the grammar. This row now declares `py.type  pascal` and nothing else, and the arm reads the
# message the surface arming prints.
_c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", "FooManager", "--as", "py.type"))
check("AC1: a `type` cell answers about the banned SUFFIX, naming it",
      _c == 0 and "`Manager`" in _o and "P2 bans on the `type` surface" in _o, _o)
check("AC1: ...and does not answer about the leading token instead",
      "not in the declared table" not in _o, _o)

# AC2 — the everyday defect this unit exists to remove: the swap answered in the CALLER's case on a
# cell that declares another one.
_c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", "fetchUserData", "--as", "py.function"))
check("AC2: a camel name on a snake cell comes back re-cased, verb swapped",
      _c == 0 and read_suggestion(_o) == "load_user_data", f"got {read_suggestion(_o)!r} | {_o}")

# AC3 — `--as` is REQUIRED. Asserted on the exit code AND on the REQUIRED-flag wording, because the
# obvious form was satisfied by the wrong refusal: with the guard in `main` deleted, `cell_spec` is
# the empty string, `resolve_cell` refuses it as a malformed cell key, and that message spells
# `--as` too — so an arm greping for the bare flag scored a pass on a run that had no guard at all.
# A message that passes for the wrong reason is the fixture-passes-by-finding-nothing class, so
# both halves are asserted: the wording only the guard prints, and the ABSENCE of the refusal that
# stands in for it.
_c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", "fetchUserData"))
check("AC3: --suggest with no --as exits 2 under the REQUIRED-flag refusal",
      _c == 2 and "--as is REQUIRED" in _o, f"rc={_c} {_o}")
check("AC3: ...and not under the malformed-cell refusal, which names the same flag",
      "MALFORMED" not in _o and "BARE SURFACE" not in _o, _o)

# AC4 — THE ROUND-2 REGRESSION CORPUS, asserted by value on a camel cell.
#
# WHICH ARM PROVES WHAT, corrected: `getUserURLs` NEVER REACHES THE SPAN LOOP. The swap answers
# `readUserURLs`, `classify` already calls that camel, and `render_convention` returns it untouched
# on its own first line — so that row grades `render_swapped_name` and says nothing whatever about
# the re-caser's span rebuild. It is kept, because the splice is exactly what round 1 broke; the
# fourth row below is the one that carries the CASE claim, and it was missing.
_AC4 = (("getUserURLs", "readUserURLs"),     # the SWAP; the re-caser returns this one unchanged
        ("fetch_v2_data", "loadV2Data"),     # separators: re-supplied, so dropped rather than refused
        # THE SPAN PATH, with case to lose. The swap gives `load_userURLs`, which satisfies no
        # convention at all, so the loop runs — and the acronym run is a NON-LEADING span whose
        # interior case only survives because the renderer re-cases the first character and passes
        # the rest of the caller's own surface through. Rebuilding the span instead answers
        # `loadUserUrLs`, which is still legal camel, so no self-check and no classifier can catch
        # it: this row is the only thing standing between that spelling and the product.
        ("fetch_userURLs", "loadUserURLs"),
        # LAST ON PURPOSE — the arm below this loop reads the FINAL iteration's output.
        ("create$data", "build$data"))       # `$`: NOT re-supplied, so refused rather than re-spelled
for _bad, _want in _AC4:
    _c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", _bad, "--as", "js.function"))
    check(f"AC4: {_bad} --as js.function -> {_want}",
          _c == 0 and read_suggestion(_o) == _want, f"got {read_suggestion(_o)!r} | {_o}")
check("AC4: ...and the refused one SAYS it was not re-cased, rather than answering silently",
      "NOT re-cased" in _o, _o)

# AC4a — THE RENDERER'S OWN FINAL GUARD, which nothing reached. `create$data` above is refused one
# test EARLIER, at the unseen-character check, so `return out if convention in classify(out) else ""`
# could be cut to `return out` and every arm in this file stayed green. `2fa_check` is the input that
# lands on it: every character outside a span is an underscore, so the character test passes and the
# loop builds `2FaCheck` — which no camel name may be, because camel opens with a lower-case letter
# and this opens with a digit. Called DIRECTLY, because both refusals print the one `NOT re-cased`
# line and only the return value tells them apart.
check("AC4a: a render the convention does not accept is REFUSED rather than printed",
      _lex.render_convention("2fa_check", "camel") == "",
      repr(_lex.render_convention("2fa_check", "camel")))
check("AC4a: ...and it is the CLASSIFIER refusing the renderer's OWN output, which is the guard",
      "camel" not in _lex.classify("2FaCheck") and not _lex.classify("2fa_check"),
      repr((sorted(_lex.classify("2FaCheck")), sorted(_lex.classify("2fa_check")))))

# AC5 — a `file` cell takes a BASENAME and grades `read_stem`'s stem: the basename up to its FIRST
# dot. `map_extractors.template.py` is the input that makes the rule visible — a last-dot rule would
# grade `map_extractors.template` and answer differently.
_c, _o = run_case(_U10, SUGGEST_CONF,
                  args=("--suggest", "checkKitPlaceholders.py", "--as", "py.file"))
check("AC5: a file cell re-cases the STEM of the basename",
      _c == 0 and read_suggestion(_o) == "check_kit_placeholders",
      f"got {read_suggestion(_o)!r} | {_o}")
_c, _o = run_case(_U10, SUGGEST_CONF,
                  args=("--suggest", "map_extractors.template.py", "--as", "py.file"))
check("AC5: ...stemming at the FIRST dot, so a compound extension answers unchanged",
      _c == 0 and "map_extractors" in _o and "map_extractors.template" not in _o, _o)
check("AC5: ...and a cell arming neither flag runs no verb check at all",
      "not in the declared table" not in _o and "NOT `" not in _o, _o)

# AC6 — the `dark` refusal. Distinct from the undeclared one, which AC9 compares it against.
_c, _DARK = run_case(_U10, SUGGEST_CONF, args=("--suggest", "fetchUserData", "--as", "sh.file"))
check("AC6: a dark cell refuses rather than answering, and exits non-zero",
      _c != 0 and "dark" in _DARK, f"rc={_c} {_DARK}")

# AC7 — `leading_verb`'s contract, preserved. Its population is the underscore-only and the
# non-ASCII names; a DIGIT-leading name is graded rather than refused.
for _u in ("__", "_", "é"):
    _c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", _u, "--as", "py.function"))
    check(f"AC7: {_u!r} is UNGRADEABLE and nothing is re-spelled for it",
          _c == 0 and "ungradeable" in _o and read_suggestion(_o) == "", _o)

# AC9 — the UNDECLARED refusal, and its second half: with the cell's row gone, the same run refuses.
_c, _UNDECL = run_case(_U10, SUGGEST_CONF, args=("--suggest", "FooBar", "--as", "ts.type"))
check("AC9: an undeclared cell refuses, exits non-zero, names the cell and says UNDECLARED",
      _c != 0 and "ts.type" in _UNDECL and "UNDECLARED" in _UNDECL, f"rc={_c} {_UNDECL}")
_c, _o = run_case(_U10, BASE_CONF, args=("--suggest", "FooBar", "--as", "py.type"))
check("AC9: ...and a declaration carrying NO CELLS block refuses every cell the same way",
      _c != 0 and "UNDECLARED" in _o, f"rc={_c} {_o}")
check("AC9: ...and that refusal is TEXTUALLY DISTINCT from the dark one",
      _UNDECL != _DARK and _UNDECL and _DARK, f"{_UNDECL!r} vs {_DARK!r}")

# AC10 — MALFORMED, over a table of shapes rather than the one that was typed first. The selector'd
# key is the S9 boundary: `--as` addresses the parent cell and the selector is applied from the name.
_MALFORMED = []
for _spec in ("py..function", "pyfunction", "py.function.extra", "py.function+prefix:cmd_"):
    _c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", "fetchUserData", "--as", _spec))
    _MALFORMED.append(_o)
    check(f"AC10: `--as {_spec}` refuses as MALFORMED and exits non-zero",
          _c != 0 and "MALFORMED" in _o, f"rc={_c} {_o}")
check("AC10: ...and the malformed refusal differs from the undeclared one",
      all(_m != _UNDECL for _m in _MALFORMED), _MALFORMED[0])

# AC11 — the BARE SURFACE refusal is a MENU. The cell list is the clause that makes it one, so the
# arm reads the list rather than only the exit code.
_c, _BARE = run_case(_U10, SUGGEST_CONF, args=("--suggest", "fetchUserData", "--as", "function"))
check("AC11: a bare surface refuses, exits non-zero, and LISTS the declared cells carrying it",
      _c != 0 and "BARE SURFACE" in _BARE and "py.function" in _BARE and "js.function" in _BARE,
      f"rc={_c} {_BARE}")
check("AC11: ...and does not list a cell on another surface",
      "py.type" not in _BARE and "md.file" not in _BARE, _BARE)
check("AC11: ...and its message differs from the malformed one",
      all(_m != _BARE for _m in _MALFORMED), _BARE)

# AC12 — THE CONVENTION-ONLY PATH. Nothing is wrong with this name but its case, and the leading
# token IS declared, so before this unit it returned an `OK` line before any convention check ran.
_c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", "buildUserIndex", "--as", "py.function"))
check("AC12: a declared verb in the wrong case still gets an answer",
      _c == 0 and read_suggestion(_o) == "build_user_index", f"got {read_suggestion(_o)!r} | {_o}")
check("AC12: ...and the answer names the convention the input currently satisfies",
      "camel" in _o and "snake" in _o, _o)

# S9 — a `prefix` selector is applied FROM THE NAME, the way the grader applies it, so a cell can
# answer differently for `cmd_*` than for its complement. A `decorator` selector cannot be resolved
# from an identifier, so the parent answers and SAYS SO.
_c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", "cmd_fetch_thing", "--as", "py.function"))
check("S9: a name matching a prefix selector is answered in the SELECTOR's convention",
      _c == 0 and read_suggestion(_o) == "cmdFetchThing", f"got {read_suggestion(_o)!r} | {_o}")
_c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", "fetch_thing", "--as", "py.function"))
check("S9: ...while its complement is answered in the parent's",
      _c == 0 and read_suggestion(_o) == "load_thing", f"got {read_suggestion(_o)!r} | {_o}")
check("S9: a decorator selector on the cell is DISCLOSED rather than silently ignored",
      "decorator" in _o and "cannot be resolved from an identifier" in _o, _o)

# THE AFFIX THE RE-CASER PUTS BACK. `render_convention` splits the name into a leading run of
# underscores, a core and a trailing run, re-cases the core alone, and re-attaches both runs. Every
# arm above passes a name with no affix at all, so dropping either re-attachment left the whole
# suite green while the tool answered `_load_user_data` as `load_user_data` — a suggestion that
# renames a module-private function into a public one, in a re-caser whose own docstring calls
# itself the one place in the kit that WRITES a name instead of grading one.
#
# TWO ARMS, ONE PER RUN, because one name carrying both affixes cannot tell the two re-attachments
# apart: it reds whichever is dropped and names neither.
_c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", "_fetchUserData", "--as", "py.function"))
check("affix: a LEADING underscore survives the re-case, so a private name stays private",
      _c == 0 and read_suggestion(_o) == "_load_user_data", f"got {read_suggestion(_o)!r} | {_o}")
_c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", "fetchUserData_", "--as", "py.function"))
check("affix: a TRAILING underscore survives the re-case, so a keyword-avoiding name keeps the "
      "character that avoids the keyword",
      _c == 0 and read_suggestion(_o) == "load_user_data_", f"got {read_suggestion(_o)!r} | {_o}")

# ---- the three STAGED BREAKS, each redding a NAMED arm ------------------------------------------
#
# A mechanism is not landed until reverting it reds an arm by name. Each break below is applied to a
# copy of the kit in a throwaway repo and the arm it is supposed to red is re-run there.

# BREAK 1 — the re-caser rebuilds from `subtokens()` instead of from the spans. This is the round-1
# body, verbatim in its behaviour: no already-satisfies early return, no unseen-character refusal,
# and every token lowercased.
_SPAN_BODY = """    if convention in classify(name):
        return name
    lead, core, trail = _AFFIX.match(name).group(1, 2, 3)
    spans = list(_SUBTOKEN_RE.finditer(core))
    if not spans:
        return ""
    covered = {i for m in spans for i in range(*m.span())}
    if any(c not in _SEPARATORS for i, c in enumerate(core) if i not in covered):
        return ""
    toks = []
    for i, m in enumerate(spans):
        t = m.group(0)"""
_REBUILD_BODY = """    lead, core, trail = _AFFIX.match(name).group(1, 2, 3)
    spans = list(_SUBTOKEN_RE.finditer(core))
    if not spans:
        return ""
    toks = []
    for i, t in enumerate(subtokens(core)):
        t = t"""
for _bad, _want in (_AC4[0], _AC4[2]):
    _c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", _bad, "--as", "js.function"),
                      patch=("subtokens.py", _SPAN_BODY, _REBUILD_BODY))
    check(f"STAGED: a subtokens-rebuild re-caser REDS the AC4 arm for {_bad}",
          read_suggestion(_o) != _want, f"stayed green with {read_suggestion(_o)!r} | {_o}")
# `fetch_v2_data` is deliberately NOT in that loop and the omission is measured rather than assumed:
# its expected answer is byte-identical under a slice and under a lowercased rebuild, because every
# character it carries is already lowercase. It is redded by BREAK 2 instead, and an arm that cannot
# fail under a break is worth naming rather than counting.

# BREAK 2 — the refusal predicate WIDENED to every unseen character, which is the form fork F1
# rejected. It refuses every separator-bearing name asked for in a camel cell and hands back the
# caller's own snake spelling, which the camel predicate then reds.
for _bad, _want in (("fetch_v2_data", "loadV2Data"), ("fetch_remote", "loadRemote")):
    _c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", _bad, "--as", "js.function"),
                      patch=("subtokens.py", '_SEPARATORS = "_-"', '_SEPARATORS = ""'))
    check(f"STAGED: the WIDE unseen-character refusal REDS the camel answer for {_bad}",
          read_suggestion(_o) != _want, f"stayed green with {read_suggestion(_o)!r} | {_o}")

# BREAK 3 — the renderer wired ONLY into the banned-verb branch, which is what a reader of the old
# Inventory would have built. Every other arm here greens through it; AC12's `:806`-equivalent exit
# is the one that reds.
_c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", "buildUserIndex", "--as", "py.function"),
                  patch=("lexicon.py", "    recased = render_convention(answer, conv)",
                         "    recased = render_convention(answer, conv) if want else answer"))
check("STAGED: a renderer reached only from the banned-verb branch REDS AC12",
      read_suggestion(_o) != "build_user_index", f"stayed green | {_o}")
_c, _o = run_case(_U10, SUGGEST_CONF, args=("--suggest", "fetchUserData", "--as", "py.function"),
                  patch=("lexicon.py", "    recased = render_convention(answer, conv)",
                         "    recased = render_convention(answer, conv) if want else answer"))
check("STAGED: ...while AC2's banned-verb arm stays GREEN through that same break, which is why "
      "AC12 had to exist",
      read_suggestion(_o) == "load_user_data", f"got {read_suggestion(_o)!r} | {_o}")

# ---- closing-review left-shifts (the CODE review, round 1) --------------------------------------
#
# One arm per finding, each with its own staged break where a break is stageable. The grouping is
# the review's, not this file's, so a reader holding the report can find the row.

# M3 — `--suggest` used to RESOLVE an overlap the grader REFUSES. `read_routed_cell` returned the
# first prefix selector in dict order while `scan_routes` calls that resolution disqualifying in its
# own docstring and grades the name by NEITHER cell. Two verdicts, one name, and the confident one
# came from the verb an author reads BEFORE writing.
_AMBIG_CONF = ('BANNED_SUFFIXES="Manager"\n'
               'LANGS="py:python-ast:parser conf::dark"\n'
               'VERB_OFFENDER_PIN="1"\nSUFFIX_OFFENDER_PIN="0"\n'
               'ratified="2026-09-06 node a"\n\n'
               'CELLS:\n'
               '  py.function  snake\n\n'
               '  py.function+prefix:Test  pascal\n\n'
               '  py.function+prefix:Te  camel\n\n'
               'VERBS:\n'
               '  build   create a new value and return it - NOT `create`\n')
_AMBIG_FILES = {"core/a.py": "def TestThing():\n    pass\n"}
_c, _o = run_case(_AMBIG_FILES, _AMBIG_CONF)
check("M3: --check refuses an overlapping-selector name as AMBIGUOUS SELECTOR",
      _c != 0 and "AMBIGUOUS SELECTOR" in _o and "graded by NEITHER" in _o, _o)
_c, _o = run_case(_AMBIG_FILES, _AMBIG_CONF, args=("--suggest", "TestThing", "--as", "py.function"))
check("M3: ...and --suggest refuses the SAME name with the SAME wording rather than picking a row",
      _c == 2 and "AMBIGUOUS SELECTOR" in _o and "+prefix:Test" in _o and "+prefix:Te" in _o, _o)
_c, _o = run_case(_AMBIG_FILES, _AMBIG_CONF, args=("--suggest", "TestThing", "--as", "py.function"),
                  patch=("lexicon.py", "    if len(hits) > 1:", "    if False:"))
check("STAGED: collapsing the overlap check to the FIRST hit makes --suggest answer confidently "
      "where --check refuses",
      _c == 0 and "AMBIGUOUS" not in _o, f"rc={_c} {_o}")

# M2 — three `PINS` shapes that parsed, passed `check_declaration`, and were graded by nothing. The
# refusal is DERIVED (declared keys minus consumed keys), so each shape below is an instance of one
# arm rather than three hand-written cases.
_M2_FILES = {"core/a.py": "def build_x():\n    pass\n\n\nclass Widget:\n    pass\n"}
_M2_BASE = ('BANNED_SUFFIXES="Manager"\n'
            'LANGS="py:python-ast:parser conf::dark"\n'
            'VERB_OFFENDER_PIN="0"\nSUFFIX_OFFENDER_PIN="0"\n'
            'ratified="2026-09-06 node a"\n\n'
            'VERBS:\n  build   create a new value and return it - NOT `create`\n\n')
_c, _o = run_case(_M2_FILES, _M2_BASE + "CELLS:\n  py.function  snake\n\n  py.type  dark\n\n"
                                        "PINS:\n  py.type.conv  777\n")
check("M2: a `.conv` pin on a `dark` cell is refused as an UNREAD PIN",
      _c != 0 and "UNREAD PIN" in _o and "py.type.conv" in _o, _o)
_c, _o = run_case(_M2_FILES, _M2_BASE + "CELLS:\n  py.function  snake\n\n  py.type  pascal\n\n"
                                        "PINS:\n  py.function.debt  9999\n\n"
                                        "  py.function.unruled  4242\n")
check("M2: a `.debt`/`.unruled` pair on a cell with no `vocab` flag is refused the same way",
      _c != 0 and "UNREAD PIN" in _o
      and "py.function.debt" in _o and "py.function.unruled" in _o, _o)
# THE CONTROL, and it is the half that stops this arm redding every honest declaration: the SAME
# rows on a cell that DOES arm `vocab` are consumed, so they must not appear in the refusal.
_c, _o = run_case(_M2_FILES, _M2_BASE + "CELLS:\n  py.function  snake  vocab\n\n  py.type  pascal\n\n"
                                        "PINS:\n  py.function.debt  0\n\n"
                                        "  py.function.unruled  0\n")
check("M2 control: the same pair on a `vocab` cell is consumed and NOT reported unread",
      "UNREAD PIN" not in _o, _o)
check("M2: and the third shape cannot be declared at all — `suffix` left PIN_PREDICATES",
      "suffix" not in _lc.PIN_PREDICATES, str(_lc.PIN_PREDICATES))

# H4 — the `PATTERNS REPLACES` report had exactly one arm and it asserted ABSENCE, so it passed
# precisely when the mechanism was deleted. This is the positive twin, over a SHIPPED key.
_JS_REPLACE = (BASE_CONF.replace('LANGS="py:python-ast:parser conf::dark"',
                                 'LANGS="py:python-ast:parser conf::dark js:js-regex:probe"')
               + "\nPATTERNS:\n"
                 r"  js-regex.types  ^\s*class\s+([A-Za-z_$][\w$]*)" "\n"
               + "\nCELLS:\n  py.function  dark\n  js.function  dark\n  js.type  dark\n")
_c, _o = run_case({"core/a.py": "def build_x():\n    pass\n",
                   "web/w.js": "class Widget {}\n"}, _JS_REPLACE)
check("H4: a PATTERNS row landing on a SHIPPED extractor key PRINTS the REPLACES line, naming it",
      "PATTERNS REPLACES a SHIPPED extractor key" in _o and "js-regex.types" in _o, _o)
_c, _o = run_case({"core/a.py": "def build_x():\n    pass\n",
                   "web/w.js": "class Widget {}\n"}, _JS_REPLACE,
                  patch=("lexicon.py",
                         "        over = [k for k in patterns if k.split(\".\")[0] in PATTERN_SETS]",
                         "        over = []"))
check("STAGED: deleting the REPLACES computation reds that arm rather than passing green",
      "PATTERNS REPLACES a SHIPPED extractor key" not in _o, _o)

# M4 — `render_swapped_name`'s case-inheritance branches. Replacing the three-branch block with
# `cased = want` left the whole suite green and both CLI modes byte-identical, because every AC
# input is lowercase-leading and `--suggest` re-cases the answer afterwards, masking the difference.
# The one unmasked consumer is the P1 DEBT detail line, so the arm reads THAT.
_M4_FILES = {"core/a.py": "def FetchThing():\n    pass\n\n\ndef GETData():\n    pass\n"}
_M4_CONF = ('BANNED_SUFFIXES="Manager"\n'
            'LANGS="py:python-ast:parser conf::dark"\n'
            'VERB_OFFENDER_PIN="2"\nSUFFIX_OFFENDER_PIN="0"\n'
            'ratified="2026-09-06 node a"\n\n'
            'CELLS:\n  py.function  dark\n\n'
            'VERBS:\n  build   create a new value and return it - NOT `create`\n')
_c, _o = run_case(_M4_FILES, _M4_CONF, args=("--list",))
check("M4: the DEBT rename inherits a PASCAL-led caller's case", "`LoadThing`" in _o, _o)
check("M4: ...and a SCREAMING-led caller's", "`READData`" in _o, _o)
_c, _o = run_case(_M4_FILES, _M4_CONF, args=("--list",),
                  patch=("lexicon.py", "    return lead + cased + rest",
                         "    return lead + want + rest"))
check("STAGED: dropping the case-inheritance branches reds BOTH M4 arms",
      "`LoadThing`" not in _o and "`READData`" not in _o, _o)

# L1 — the `<<-` tab-stripping terminator match. `git grep -l -- '<<-' -- '*.sh'` returns nothing in
# this repo, so the branch was correct code with zero coverage; reverted, the tokenizer runs past the
# heredoc into the next definition and raises `unterminated heredoc`, which the walk turns into a
# `declared 'parser' but does not parse` refusal — a red gate for any adopter whose shell uses `<<-`.
_L1_SH = ("run_it() {\n"
          "\tcat <<-EOF\n"
          "\tbody line\n"
          "\tEOF\n"
          "}\n"
          "\n"
          "build_after() {\n"
          "\t:\n"
          "}\n")
_L1_CONF = ('BANNED_SUFFIXES="Manager"\n'
            'LANGS="sh:shell-tokens:parser conf::dark"\n'
            'VERB_OFFENDER_PIN="1"\nSUFFIX_OFFENDER_PIN="0"\n'
            'ratified="2026-09-06 node a"\n\n'
            'CELLS:\n  sh.function  snake\n\n'
            'VERBS:\n  build   create a new value and return it - NOT `create`\n')
_c, _o = run_case({"bin/x.sh": _L1_SH}, _L1_CONF)
check("L1: a `<<-` heredoc with a TAB-indented terminator parses, and the definition after it is "
      "reached", _c == 0 and "does not parse" not in _o, _o)
_c, _o = run_case({"bin/x.sh": _L1_SH}, _L1_CONF,
                  patch=("extract_code.py", r'(raw.lstrip("\t") if strip else raw) == delim',
                         "raw == delim"))
check("STAGED: dropping the tab strip turns that file into an unterminated heredoc refusal",
      _c != 0 and "does not parse" in _o, _o)

# L3 — `check_self_containment`'s UNJUDGED branch. Every SIBLING branch is staged; this one reads as
# covered by association and its failing case had never been observed. It decides whether a broken
# sibling module degrades the walk silently or reds.
with build_scratch_dir() as _td:
    _kit = build_kit_copy(Path(_td) / "kitL3")
    _victim = _kit / "subtokens.py"
    _victim.write_text(_victim.read_text(encoding="utf-8") + "\ndef (:\n",
                       encoding="utf-8", newline="\n")
    _problems, _mods, _imports = lex.check_self_containment(_kit)
    check("L3: a sibling module that will not parse is reported UNJUDGED, naming the file",
          any("UNJUDGED" in p and "subtokens.py" in p for p in _problems), str(_problems))

# L4 — the `cannot be read as source` refusal, split from the SyntaxError one precisely because the
# two say different things. Nothing exercised the distinction, so a future edit re-merging them reds
# nothing. Reachable in the wild: `tracked_files` does not filter for existence.
with build_scratch_dir() as _td:
    _rr = Path(_td)
    shutil.copytree(KIT, _rr / PFX / KIT_NAME,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (_rr / "core").mkdir()
    (_rr / "core" / "a.py").write_text("def build_x():\n    pass\n", encoding="utf-8", newline="\n")
    (_rr / "core" / "gone.py").write_text("def build_y():\n    pass\n", encoding="utf-8",
                                          newline="\n")
    (_rr / ".lexicon.conf").write_text(_L4_CONF := _M2_BASE + "CELLS:\n  py.function  snake\n",
                                       encoding="utf-8", newline="\n")
    subprocess.run(["git", "init", "-q", "--template="], cwd=_rr, check=True)
    subprocess.run(["git", "add", "--", "core", ".lexicon.conf"], cwd=_rr, check=True,
                   capture_output=True)
    (_rr / "core" / "gone.py").unlink()          # TRACKED, and no longer on disk
    _r = subprocess.run([sys.executable, f"{PFX}{KIT_NAME}/lexicon.py"], cwd=_rr,
                        capture_output=True, text=True)
    _o = _r.stdout + _r.stderr
    check("L4: a tracked file missing from the worktree is refused as `cannot be read as source`",
          _r.returncode != 0 and "cannot be read as source" in _o and "gone.py" in _o, _o)
    check("L4: ...and NOT as `does not parse`, which is the distinction the split bought",
          "gone.py: declared `parser` but does not parse" not in _o, _o)

# H3 — THE IDIOM IS BANNED, not the instance. `cell.split(".")[1]` reads a cell key by position and
# is wrong for every selector'd row: on `py.file+prefix:test` it answers `file+prefix:test`. That
# defect was live in `run_suggest` (a false refusal on a stem the gate SATISFIES) and mis-labelling
# in two `check_pass` messages, which is three instances of one habit — so the arm gates the habit.
# `parse_cell_key` is the one reader of a cell key in this kit.
_ENGINE_LINES = (KIT / "lexicon.py").read_text(encoding="utf-8").splitlines()
_SPLIT_HITS = [f"{_i}: {_ln.strip()}" for _i, _ln in enumerate(_ENGINE_LINES, 1)
               if not _ln.lstrip().startswith("#") and "cell.split(" in _ln]
check("H3: `cell.split(` appears in no CODE line of lexicon.py — parse_cell_key is the one reader",
      not _SPLIT_HITS, "; ".join(_SPLIT_HITS))
# ...and the predicate is shown to MATCH, over a synthetic line rather than over the tracked file.
# A ban asserted only by its own silence is the arm-that-cannot-fail shape one level up: a typo in
# the needle would read exactly like a clean tree.
check("H3: ...and the predicate actually matches that idiom when it is present",
      "cell.split(" in '    ext = cell.split(".")[0]'
      and not '    ext = cell.split(".")[0]'.lstrip().startswith("#"))
check("H3: ...and does not fire on a COMMENT naming it, which this file and the engine both do",
      '    # the surface test was cell.split(".")[1]'.lstrip().startswith("#"))

# H2 — the rendered Skill described the pin as one-sided long after every pin became a two-sided
# equality, and `--check` byte-compares a render against a render, so the sentence was GATED AS
# CORRECT and could not drift into notice. The template is the source; this arm reads it.
_TPL = (KIT / "SKILL.template.md").read_text(encoding="utf-8")
check("H2: the Skill template describes no pin as one-sided",
      "exceeds the declared pin" not in _TPL and "over the declared pin" not in _TPL, _TPL[:400])
check("H2: ...and says TWO-SIDED, in the section that grades",
      "TWO-SIDED EQUALITY" in _TPL, _TPL[:400])


# ---- the cross-surface arm's call sites, and the breaks that red it -----------------------------
#
# THE REAL TREE IS THE FIRST CALL SITE and it is the point of the whole arm: the supply half was
# only ever measured against scratch declarations, so it answered `OK` for names this repo's own bar
# reds on. Asked here against THIS declaration and THIS corpus.


def read_agreement(root, patch=None):
    """`(rc, output)` from the cross-surface arm over `root`, optionally against a PATCHED kit copy.

    `patch` is `(kit-file, old, new)` and is applied to a COPY, never to this tree. The replacement
    is ASSERTED, like `run_case`'s: a patch whose `old` has moved would leave the arm grading an
    unmodified engine and scoring a pass, which is the arm-that-cannot-fail class the break exists
    to disprove.
    """
    if patch is None:
        _r = subprocess.run([sys.executable, str(KIT / "selftest.py"), "--agree", str(root)],
                            capture_output=True, text=True)
        return _r.returncode, _r.stdout + _r.stderr
    _rel, _old, _new = patch
    _f = Path(root) / PFX / KIT_NAME / _rel
    _src = _f.read_text(encoding="utf-8")
    if _old not in _src:
        raise SystemExit(f"selftest: agreement patch target not found in {_rel}: {_old!r}")
    _f.write_text(_src.replace(_old, _new), encoding="utf-8", newline="\n")
    _r = subprocess.run([sys.executable, str(Path(root) / PFX / KIT_NAME / "selftest.py"),
                         "--agree", str(root)], capture_output=True, text=True)
    _f.write_text(_src, encoding="utf-8", newline="\n")
    return _r.returncode, _r.stdout + _r.stderr


def read_agree_field(out, key):
    """One `key=<int>` field out of the arm's summary line, or -1 if the line never printed."""
    _m = re.search(rf"\b{key}=(\d+)\b", out)
    return int(_m.group(1)) if _m else -1


_GOV_ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                           cwd=str(KIT))
_GOV_ROOT = Path(_GOV_ROOT.stdout.strip()) if _GOV_ROOT.returncode == 0 else None
if _GOV_ROOT is not None and (_GOV_ROOT / ".lexicon.conf").is_file():
    _rc, _out = read_agreement(_GOV_ROOT)
    check("AGREE: --check and --suggest agree on THIS repo's own corpus, verdict and cell",
          _rc == 0, _out)
    # A LIVENESS ASSERTION ON BOTH COUNTERS, because an arm reporting zero disagreements over zero
    # names is indistinguishable from a clean run and is the whole class this file exists against.
    check("AGREE: ...and the arm actually asked this repo something",
          read_agree_field(_out, "asked") > 0, _out)
    check("AGREE: ...and made at least one CELL assertion, not verdicts alone",
          read_agree_field(_out, "cell_assertions") > 0, _out)
else:
    # THE SKIP ANNOUNCES ITSELF rather than passing. An adopter running this suite in a tree with no
    # declaration has not exercised the arm, and a green row there would say otherwise.
    check("AGREE: SKIPPED over the host repo — no .lexicon.conf at its root, so the arm's real-tree "
          "half went UNEXERCISED on this run (reported, not a pass)", True)


# THE SECOND CALL SITE IS A FIXTURE WITH A ROUTED `file` CELL, and it exists because this repo's own
# declaration carries no selector at all — H3, M1 and M3 are three defects on a code path with zero
# in-corpus population. `core/check_arms.py` stems to `check_arms`, which the `+prefix:check` row
# claims and `kebab` reds, while the parent row would call it clean: one file, two cells, and the
# only fixture shape in which the two surfaces can be caught disagreeing.
_ROUTED_CONF = ('BANNED_SUFFIXES="Manager"\n'
                'LANGS="py:python-ast:parser conf::dark"\n'
                'VERB_OFFENDER_PIN="0"\nSUFFIX_OFFENDER_PIN="0"\n'
                'ratified="2026-09-06 node a"\n\n'
                'CELLS:\n'
                '  py.function  snake\n\n'
                '  py.file  snake\n\n'
                '  py.file+prefix:check  kebab\n\n'
                'VERBS:\n'
                '  build   create a new value and return it - NOT `create`\n')
with build_scratch_dir() as _td:
    _rr = Path(_td)
    shutil.copytree(KIT, _rr / PFX / KIT_NAME,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (_rr / "core").mkdir()
    (_rr / "core" / "check_arms.py").write_text("def build_thing():\n    pass\n",
                                                encoding="utf-8", newline="\n")
    # `fetch_thing` IS THIS FIXTURE'S P1 OFFENDER, and it is here because BREAK B needs one. Without
    # it every function in the corpus leads with a declared verb, so gating P1 on a flag nothing arms
    # changes no answer and the break scores a pass. Measured rather than assumed: the first cut of
    # this fixture carried only `build_*` names and BREAK B came back GREEN.
    (_rr / "core" / "plain_mod.py").write_text(
        "def build_other():\n    pass\n\n\ndef fetch_thing():\n    pass\n",
        encoding="utf-8", newline="\n")
    (_rr / ".lexicon.conf").write_text(_ROUTED_CONF, encoding="utf-8", newline="\n")
    subprocess.run(["git", "init", "-q", "--template="], cwd=_rr, check=True)
    subprocess.run(["git", "add", "--", "core", ".lexicon.conf"], cwd=_rr, check=True,
                   capture_output=True)

    _rc, _out = read_agreement(_rr)
    check("AGREE: the two surfaces agree over a corpus with a ROUTED file cell", _rc == 0, _out)
    check("AGREE: ...and the routed fixture made cell assertions of its own",
          read_agree_field(_out, "cell_assertions") > 0, _out)

    # BREAK A — M1, restored as the one line it was: route on the caller's RAW argument instead of
    # on the graded stem. The grader's `scan_routes` matches on the stem, so a `file` cell asked
    # with a path misses the `+prefix:` row here and hits it there. Both halves of the arm red, and
    # they red for different reasons — the verdict half because the parent's `snake` calls
    # `check_arms` clean, the cell half because the answer names the parent rather than the routed
    # row. The sibling defect H3 (the surface tested with `cell.split(".")[1]` AFTER routing) is not
    # separately stageable: once the stemming precedes the routing there is no ordering left for it
    # to occupy. It was staged by hand at the fix and is recorded in the closing-review fold.
    _rc, _out = read_agreement(_rr, patch=(
        "lexicon.py",
        'read_routed_cell(conf.get("CELLS") or {}, cell, graded)',
        'read_routed_cell(conf.get("CELLS") or {}, cell, name)'))
    check("STAGED: routing on the caller's RAW argument rather than the graded stem REDS the arm",
          _rc != 0, _out)
    check("STAGED: ...on the VERDICT half", read_agree_field(_out, "verdict_bad") > 0, _out)
    check("STAGED: ...and on the CELL half, which is the one no verdict could show",
          read_agree_field(_out, "cell_bad") > 0, _out)

    # BREAK B — the B2 defect itself: P1 gated on the cell's `vocab` flag, which the grader does not
    # read. The routed fixture declares no flag on any row, so every function in it becomes a name
    # the grader calls an offender and the advisor calls OK.
    _rc, _out = read_agreement(_rr, patch=(
        "lexicon.py",
        '    graded_by_p1 = surface == PREDICATE_SURFACES["verb"] and bool(verbs)',
        '    graded_by_p1 = "vocab" in flags'))
    check("STAGED: gating P1 on the `vocab` flag the grader never reads REDS the arm",
          _rc != 0 and read_agree_field(_out, "verdict_bad") > 0, _out)


# ---- TOOL-aSurfacedLexicon-10 — `--expand`, the one-time widening --------------------------------
#
# EVERY ARM HERE IS FIXTURE-ONLY EXCEPT AC6, and that is a property of this tree rather than a
# preference. `.lexicon.conf` carries no `expanded=` key, so the once-refusal has an EMPTY population
# here and cannot be observed without a fixture conf; and all twenty clusters with a live site are
# already declared, so the candidate set on this repo is EMPTY and a subset assertion over it would
# be vacuously true. Both were measured before the criteria were written, which is why they moved
# onto a synthetic fixture instead of asserting over this corpus.

import canon as _canon  # noqa: E402

#: A deliberately SHORT table — two rows against twenty clusters — so `live - declared` is non-empty
#: and the subset assertion has something to be true OF. `fetch_w` is the load-bearing definition:
#: `fetch` is an ALTERNATIVE spelling of `load`, so a proposal naming `load` proves the closure
#: resolved a form to its representative rather than echoing the corpus's own word back at it.
EXPAND_CONF = """\
BANNED_SUFFIXES="Manager Helper Util"
LANGS="py:python-ast:parser conf::dark"
VERB_OFFENDER_PIN="0"
SUFFIX_OFFENDER_PIN="0"
ratified="2026-09-06 node a"

VERBS:
  build   create a new value and return it — NOT `create`
  read    pull bytes from a named source — NOT `get`
"""
EXPAND_FILES = {"src/a.py": ("def build_x():\n    pass\n\n\n"
                             "def read_y():\n    pass\n\n\n"
                             "def write_z():\n    pass\n\n\n"
                             "def parse_q():\n    pass\n\n\n"
                             "def fetch_w():\n    pass\n\n\n"
                             "def frobnicate_v():\n    pass\n\n\n"
                             "def demand_u():\n    pass\n")}
_REPS = {_rep for _rep, _g, _o in _canon.CLUSTERS}


def read_expand_rows(out: str) -> list:
    """The PROPOSED representatives, read out of the block the verb printed.

    Read rather than re-derived: an arm that recomputes the candidate set and compares it against
    itself grades nothing. The tail's rows are indented too, so this stops at the tail header rather
    than collecting every indented line in the output.
    """
    rows, inside = [], False
    for line in out.splitlines():
        if line.startswith("EXPAND —"):
            inside = True
            continue
        if line.startswith("NOT PROPOSALS"):
            break
        if inside and line.startswith("  ") and line.strip():
            rows.append(line.split()[0])
    return rows


def run_expand_wrapper(root, *args):
    """`adopt-lexicon.sh --expand` in a fixture repo — the SHELL surface, where the guard lives."""
    r = subprocess.run([BASH, f"{PFX}{KIT_NAME}/adopt-lexicon.sh", "--expand", *args],
                       cwd=root, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


_c, _ex = run_case(EXPAND_FILES, EXPAND_CONF, args=("--expand",))
_props = read_expand_rows(_ex)
check("AC3: --expand exits 0 against a short declared table", _c == 0, _ex)
check("AC3: ...over a NON-EMPTY proposal set, or the subset arm below is vacuously true",
      len(_props) > 0, _ex)
check("AC3: ...and every proposal is a canon cluster representative",
      set(_props) <= _REPS, f"{_props} not within {sorted(_REPS)}")
check("AC3: ...including one reached through an ALTERNATIVE spelling, so the closure resolved a "
      "form to its representative rather than proposing the corpus's own word",
      "load" in _props and "fetch" not in _props, f"{_props}")
check("AC3: ...and a row the table already declares is not re-proposed",
      "build" not in _props and "read" not in _props, f"{_props}")
check("AC3: ...and each row carries its NEGATIVE, so what is pasted is what the reader accepts",
      _ex.count("— NOT `") >= len(_props), _ex)

_tail = [ln.split()[0] for ln in _ex.split("NOT PROPOSALS", 1)[-1].splitlines()
         if ln.startswith("  ") and ln.strip()]
check("AC4: the unruled tail is NON-EMPTY on this fixture", len(_tail) > 0, _ex)
check("AC4: ...and NO token in it appears in the proposal list",
      not (set(_tail) & set(_props)), f"tail={_tail} props={_props}")
check("AC4: ...and the fixture's own off-canon tokens are the ones in it",
      "frobnicate" in _tail and "demand" in _tail, f"{_tail}")
check("AC4: ...and the header above it says in words that these are not proposals and never will be",
      "NOT PROPOSALS" in _ex and "WILL NEVER OFFER THEM" in _ex, _ex)

# AC5 — THE ONE STAGED BREAK, and it is the only proof the subset arm grades the closure rather than
# the fixture. Deleting `if v in forms` instead would raise `KeyError` on the first off-canon token,
# so the arm would red BY EXCEPTION and certify nothing about the predicate; `forms.get(v, v)` keeps
# the comprehension total and admits exactly the tokens the closure exists to exclude.
_c, _broken = run_case(EXPAND_FILES, EXPAND_CONF, args=("--expand",), patch=(
    "scaffold_lexicon.py",
    "live = {forms[v] for v in counts if v in forms}",
    "live = {forms.get(v, v) for v in counts}"))
_bp = read_expand_rows(_broken)
check("AC5: STAGED — admitting a token in no cluster into `live` BREAKS the subset assertion",
      not (set(_bp) <= _REPS), f"{_bp}")
check("AC5: ...and the proposal list then names the fixture's off-canon token itself",
      "frobnicate" in _bp, f"{_bp}")

# F2 — THE REASSURING ZERO. `live` is empty for two OPPOSITE reasons and the harmless one used to be
# asserted over the other: every live cluster declared, or nothing measured at all. The arm below
# grades a corpus that CAN be empty, which is why it is a fixture — AC6 runs against this repo, which
# never can be, so it could not have caught this.
_DARK_CONF = EXPAND_CONF.replace('LANGS="py:python-ast:parser conf::dark"', 'LANGS="py::dark conf::dark"')
_c, _o = run_case(EXPAND_FILES, _DARK_CONF, args=("--expand",))
check("F2: --expand over a corpus no armed extractor read REFUSES", _c != 0, _o)
check("F2: ...saying NOTHING MEASURED rather than calling the empty proposal normal",
      "NOTHING MEASURED" in _o and "NORMAL result" not in _o, _o)
check("F2: ...and names it as the symptom, so it cannot be read as a satisfied table",
      "SYMPTOM" in _o, _o)

# F3 — A PROPOSAL ITS OWN READER REFUSES. `live` holds representatives; a `VERBS` table may declare a
# cluster under an ALTERNATIVE. Subtracting raw keys from representatives crosses two spaces, so a
# table carrying `fetch` never subtracts `load` and the mode proposes ``load … NOT `fetch```, a row
# the declaration reader then rejects — with the one-shot stamp possibly already spent on it.
_ALT_CONF = EXPAND_CONF.replace(
    "  read    pull bytes from a named source — NOT `get`\n",
    "  read    pull bytes from a named source — NOT `get`\n"
    "  fetch   pull a store into memory — NOT `grab`\n")
_c, _o = run_case(EXPAND_FILES, _ALT_CONF, args=("--expand",))
_alt = read_expand_rows(_o)
check("F3: a table declaring a canon ALTERNATIVE exits 0", _c == 0, _o)
check("F3: ...over a NON-EMPTY proposal set, or the assertion below is vacuous", len(_alt) > 0, _o)
check("F3: ...and the cluster it already declares under that spelling is NOT re-proposed",
      "load" not in _alt, f"{_alt}")

# F5 — WHICH POPULATION THE TAIL MEANS. `--check` splits the UNWAIVED offenders and the pins ratchet
# them; the tail read every offender, so a repo with one verb waiver got its already-accounted-for
# exception handed back as an unresolved house idiom. This repo's waiver registry has no rows, so no
# corpus here can observe the divergence and only a fixture can pin it.
_c, _o = run_case(EXPAND_FILES, EXPAND_CONF, args=("--expand",),
                  waivers={"lexicon-verb-waivers.txt": "frobnicate_v  deliberate, this fixture's own\n"})
_wt = [ln.split()[0] for ln in _o.split("NOT PROPOSALS", 1)[-1].splitlines()
       if ln.startswith("  ") and ln.strip()]
check("F5: a WAIVED offender is absent from the unruled tail, as it is from --check's split",
      "frobnicate" not in _wt, f"{_wt}")
check("F5: ...while an unwaived one is still there, so the arm is not passing on an empty tail",
      "demand" in _wt, f"{_wt}")

# B1 — THE HALF OF F2's FIX THAT DID NOT LAND. Gating on definitions EXTRACTED is a different
# population from `live`: a walk can read plenty and put nothing in `live`, because no leading token
# is in any cluster. That corpus sailed past the refusal into the benign sentence with exit 0 — and
# the exit code is the harm, since the wrapper's `|| exit 1` is what stops `--stamp` spending the one
# supported widening on a corpus in which nothing is live.
_NOLIVE_FILES = {"src/a.py": "def frobnicate_v():\n    pass\n\n\ndef demand_u():\n    pass\n"}
_c, _o = run_case(_NOLIVE_FILES, EXPAND_CONF, args=("--expand",))
check("B1: a corpus whose walk read definitions but voted NO cluster live REFUSES", _c != 0, _o)
check("B1: ...saying NOTHING LIVE rather than the benign sentence",
      "NOTHING LIVE" in _o and "NORMAL result" not in _o, _o)
check("B1: ...and the evidence line reports the definitions it DID read, not a zero",
      "2 function definition(s)" in _o, _o)

# M1 — THE PREDICATE READS VERBS; THE WORDS USED TO SPEAK FOR THE WHOLE EXTRACTION. A corpus of
# nothing but type definitions was told no extractor produced a definition, and sent to `--check`,
# which prints `graded=2` and `lexicon OK` on that same tree.
_TYPES_FILES = {"src/a.py": "class Alpha:\n    pass\n\n\nclass Beta:\n    pass\n"}
_c, _o = run_case(_TYPES_FILES, EXPAND_CONF, args=("--expand",))
check("M1: a corpus with type definitions and no function definitions REFUSES", _c != 0, _o)
check("M1: ...naming FUNCTION definitions, since that is the population the predicate read",
      "FUNCTION definition" in _o, _o)
check("M1: ...and the evidence line reports the type definitions it DID extract, so the diagnosis "
      "cannot be contradicted by --check on the same tree", "2 type definition(s)" in _o, _o)

# M2 — `armed` MEANS ARMED. The evidence line printed every DECLARED extension, `dark` ones included,
# directly under a sentence offering "every language may be declared `dark`" as the first cause — so
# the one diagnostic block whose purpose is to stop a misleading zero appeared to rule out its own
# leading explanation.
_c, _o = run_case(EXPAND_FILES, _DARK_CONF, args=("--expand",))
check("M2: with every language `dark`, the evidence line says none is armed",
      "(none armed)" in _o, _o)
# THE SECOND HALF IS READ OFF THE LINE, not grepped for a prefix. Its first cut asserted
# `"armed extension(s): py" not in _o`, which is TRUE of the broken output too — that prints
# `armed extension(s): conf py`, so the substring never matched and the arm passed on the defect it
# was written to catch. Found by staging all four round-3 mechanisms at once and reading which arms
# redded: this one did not, and an arm that survives its own break is the class this suite exists to
# refuse. It now reads the line's VALUE and asserts no extension is named in it.
_armed_line = [ln.split(":", 1)[1].strip() for ln in _o.splitlines()
               if ln.strip().startswith("armed extension(s):")]
check("M2: ...over an armed line the arm actually found, or the assertion below is vacuous",
      len(_armed_line) == 1, f"{_armed_line}")
check("M2: ...and that line names NO extension, dark ones included",
      _armed_line == ["(none armed)"], f"{_armed_line}")

# L1 — WHICH POPULATION THE TAIL'S COUNTS MEAN. Moving to the unwaived set aligned the rows with the
# offender scalar and misaligned them with the corpus-wide site census `--list` attaches to every
# unruled offender: two numbers for one question, from one tool. The header now states the waived
# total, the way `--check` prints `waived=N`, so the two surfaces reconcile by subtraction.
_WAIVE_FILES = {"src/a.py": ("def build_x():\n    pass\n\n\ndef demand_one():\n    pass\n\n\n"
                             "def demand_two():\n    pass\n\n\ndef demand_three():\n    pass\n")}
_c, _o = run_case(_WAIVE_FILES, EXPAND_CONF, args=("--expand",),
                  waivers={"lexicon-verb-waivers.txt": "demand_one  deliberate, this fixture's own\n"})
check("L1: the tail row counts the UNWAIVED sites of a token, not all of them",
      "demand         2 definition(s)" in _o, _o)
check("L1: ...and the header states the waived total, so the two surfaces reconcile",
      "1 further definition(s) waived" in _o, _o)
check("L1: ...over a population that is actually waiver-split, or the two arms above are vacuous",
      "3 UNWAIVED" not in _o and "2 UNWAIVED" in _o, _o)

# THE SCAFFOLDER IS AN OPTIONAL INSTALL, and a landed arm asserts `--check` is green without it. The
# widening verb cannot be, since it reads that file's closure — so it REPORTS, and says nothing was
# measured, because an absent proposal read as an empty one is the worst answer this verb can give.
_c, _o = run_case(EXPAND_FILES, EXPAND_CONF, args=("--expand",), drop=("scaffold_lexicon.py",))
check("--expand without the scaffolder installed reports rather than raising",
      _c == 2 and "SCAFFOLDER ABSENT" in _o, _o)
check("...and says nothing was measured, so the absence cannot read as an empty proposal",
      "not an empty proposal" in _o, _o)
# ...while `--check` STAYS GREEN for that same adopter, which is the property `OPTIONAL_SIBLINGS`
# exists to keep. THAT ARM IS NOT REPEATED HERE — the AC8 block above already runs `--check` against a
# kit copy with the scaffolder dropped and requires zero, over a fixture whose pin actually matches.
# The short-table fixture below cannot stand in for it: it declares two verbs against a corpus with
# five off-table leading tokens, so its `--check` reds on the PIN and would prove nothing about
# imports. What is armed here is the half no landed arm covers — that the allowance is LOAD-BEARING.
# Emptying the tuple puts the engine's own import back outside the rule, and the refusal is asserted
# by NAME so a red for the pin cannot be mistaken for a red for the dependency.
_c, _o = run_case(EXPAND_FILES, EXPAND_CONF, drop=("scaffold_lexicon.py",), patch=(
    "lexicon.py", 'OPTIONAL_SIBLINGS = ("scaffold_lexicon",)', "OPTIONAL_SIBLINGS = ()"))
check("STAGED: emptying OPTIONAL_SIBLINGS reds that adopter's run with the self-containment refusal",
      _c != 0 and "NOT SELF-CONTAINED" in _o and "scaffold_lexicon" in _o, _o)

_c, _o = run_case(EXPAND_FILES, EXPAND_CONF, args=("--expand", "--stamp"))
check("--expand REFUSES a trailing argument rather than ignoring it as every other mode does",
      _c == 2, _o)
check("...and points at the wrapper, which is where --stamp actually lives",
      "adopt-lexicon.sh" in _o, _o)

# ---- the SHELL surface: the guard, the stamp, and the CRLF inversion -----------------------------
with build_scratch_dir() as td:
    _root = Path(td)
    shutil.copytree(KIT, _root / PFX / KIT_NAME,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (_root / "src").mkdir()
    (_root / "src" / "a.py").write_text(EXPAND_FILES["src/a.py"], encoding="utf-8", newline="\n")
    (_root / ".lexicon.conf").write_text(EXPAND_CONF, encoding="utf-8", newline="\n")
    subprocess.run(["git", "init", "-q", "--template="], cwd=_root, check=True)
    # NOT `-A`. The kit is copied in UNTRACKED on purpose, and staging it would put its own
    # identifiers into the corpus these arms grade — and would also defeat the whole point of the
    # dirty-predicate arm below.
    subprocess.run(["git", "add", "--", "src/a.py", ".lexicon.conf"], cwd=_root, check=True,
                   capture_output=True)
    # AN IDENTITY, EXPLICITLY, from the environment set at this file's top. The commit is what gives
    # `--stamp` a sha to write; a fixture relying on the machine's global git identity is green on
    # this node and fails on any runner without one, which is a green that proves nothing about an
    # adopter.
    subprocess.run(["git", "commit", "-q", "-m", "fixture"], cwd=_root, check=True, capture_output=True)

    # THE DIRTY REFUSAL, staged before the stamp because the once-guard would otherwise fire first.
    (_root / "src" / "a.py").write_text(EXPAND_FILES["src/a.py"] + "\n\ndef scan_more():\n    pass\n",
                                        encoding="utf-8", newline="\n")
    _c, _o = run_expand_wrapper(_root, "--stamp")
    check("F2: --stamp REFUSES on a tracked working-tree change", _c != 0 and "DIRTY TREE" in _o, _o)
    check("F2: ...and says why a dirty tree has no sha to name", "was measured against" in _o, _o)
    (_root / "src" / "a.py").write_text(EXPAND_FILES["src/a.py"], encoding="utf-8", newline="\n")

    # AND THE PREDICATE IS THE TRACKED-ONLY TWO-SIDED DIFF, which this arm exists to pin. `git
    # status --porcelain` is non-empty in EVERY fixture of this kit — <prefix>/lexicon/ is copied in
    # untracked by design — so a refusal built on porcelain could never be exercised at all, and
    # AC7 would be unobservable for the life of the kit. Asserted rather than argued.
    _porc = subprocess.run(["git", "status", "--porcelain"], cwd=_root,
                           capture_output=True, text=True).stdout
    check("AC7: `git status --porcelain` is NON-EMPTY on a clean fixture, which is why the dirty "
          "test is the tracked two-sided diff and not porcelain", _porc.strip() != "", repr(_porc[:200]))

    _c, _o = run_expand_wrapper(_root, "--stamp")
    check("AC7: --expand --stamp exits 0 on that same tree", _c == 0, _o)
    _conf_bytes = (_root / ".lexicon.conf").read_bytes()
    check("AC7: ...and the conf it rewrote carries NO CR bytes",
          b"\r" not in _conf_bytes, repr(_conf_bytes[:120]))
    _stamped = [ln for ln in _conf_bytes.decode("utf-8").splitlines() if ln.startswith("expanded=")]
    check("AC7: ...as EXACTLY ONE `expanded=` line, since the reader takes the last of a repeated "
          "scalar while the guard reads the first", len(_stamped) == 1, f"{_stamped}")
    check("AC7: ...carrying a date and a full sha",
          bool(re.match(r'^expanded="\d{4}-\d{2}-\d{2} [0-9a-f]{40}"$', _stamped[0] if _stamped else "")),
          f"{_stamped}")

    _c, _o = run_expand_wrapper(_root)
    check("AC1: a second --expand REFUSES", _c != 0, _o)
    check("AC1: ...naming the stamp it read",
          "ALREADY EXPANDED" in _o and (_stamped[0].split('"')[1] if _stamped else "\0") in _o, _o)

    # AC2 — the refusal survives a CRLF conf. The VERDICT is asserted and not just the exit code,
    # because a non-zero for another reason would satisfy the weaker arm.
    #
    # IT IS NOT THE INVERSION PROOF, and its header used to claim it was. For a NON-EMPTY `expanded=`
    # the CR residue makes the value MORE non-empty, never less, so this arm is green with or without
    # the `tr -d '\r'` on either platform — four combinations, four passes. What the residue actually
    # inverts is the opposite direction, and that is the arm below. Round-2 review F6.
    (_root / ".lexicon.conf").write_bytes(_conf_bytes.replace(b"\n", b"\r\n"))
    _c, _o = run_expand_wrapper(_root)
    check("AC2: the refusal STILL fires through a CRLF conf", _c != 0, _o)
    check("AC2: ...and it is the ALREADY EXPANDED verdict, not an incidental non-zero",
          "ALREADY EXPANDED" in _o, _o)

    # F6 — THE DIRECTION THE RESIDUE ACTUALLY INVERTS: an EMPTY `expanded=""` in a CRLF conf yields
    # the residue `"\r`, which is non-empty and reads as ALREADY EXPANDED — permanently refusing the
    # one supported widening to an adopter who cleared the stamp on a CRLF checkout. Green means the
    # read stripped the CR before the anchored quote-strip ever ran.
    #
    # HALF OF THIS IS UNEXERCISABLE ON A GIT-BASH NODE and the skip is announced rather than left in
    # a comment: MSYS `grep` reads in text mode and drops the CR before `sed` sees it, so removing the
    # `tr` changes nothing here and this arm cannot distinguish the two implementations on node `a`.
    # On a GNU-coreutils node the CR survives and the `tr` is the whole mechanism. A prose comment
    # claiming coverage is how the arm above got its label.
    _cleared = "\n".join([("expanded=\"\"" if ln.startswith("expanded=") else ln)
                          for ln in _conf_bytes.decode("utf-8").splitlines()]) + "\n"
    (_root / ".lexicon.conf").write_bytes(_cleared.encode("utf-8").replace(b"\n", b"\r\n"))
    _c, _o = run_expand_wrapper(_root)
    check("F6: an EMPTY `expanded=` in a CRLF conf PROCEEDS rather than reading as already expanded",
          "ALREADY EXPANDED" not in _o, _o)
    check("F6: ...and the run actually reached the widening report", "NOT PROPOSALS" in _o, _o)
    # THE SKIP IS PROBED, NOT ASSERTED, and it is a `print` rather than a `check`. The first cut was
    # `check(<label>, True)`: unconditional, unfailable, and INVISIBLE — `check` prints labels only
    # for failures, so a passing skip claim reaches no output on a green run or a red one. A comment
    # wearing a check's clothes, in a file whose subject is checks that cannot fail, while the build
    # record claimed the skip was "announced rather than left in a comment". The working idiom is the
    # bare `print` this file already uses for its other skip, which does reach the reader.
    #
    # AND THE PREMISE IS MEASURED rather than trusted: `text=False`, because universal-newline
    # decoding would translate the CR away and the probe would answer its own question wrong. Round-3
    # review H1.
    _probe = _root / "crlf-probe.txt"
    _probe.write_bytes(b'expanded="x"\r\n')
    _pr = subprocess.run([BASH, "-c", "grep -E '^expanded=' \"$1\"", "_", str(_probe)],
                         capture_output=True)
    if b"\r" not in _pr.stdout:
        print("lexicon selftest SKIP — F6's CR-residue half: this platform's `grep` drops the CR "
              "before `sed` sees it, so `read_conf_scalar`'s `tr -d '\\r'` is UNEXERCISED here and "
              "the two F6 arms above pass on either implementation. Two arms unexercised.")
    else:
        check("F6: ...and the CR SURVIVES grep on this platform, so the two arms above grade the "
              "CR-hardened read rather than the shell's own text mode",
              b"\r" in _pr.stdout, repr(_pr.stdout[:80]))

# F4 — A STAMP NAMING A TREE WITH NO DECLARATION IN IT. The dirty test is tracked-only by design, and
# that exemption swallowed `.lexicon.conf` itself: with the conf untracked the two-sided diff reads
# clean, so the stamp wrote a sha naming a tree that does not contain the file being stamped, and the
# once-refusal's promise of "a visible edit in a tracked file" was false. It is the natural first
# adoption path — scaffold, curate, expand — and no existing fixture could see it, because every one
# of them stages the conf.
with build_scratch_dir() as td:
    _u = Path(td)
    shutil.copytree(KIT, _u / PFX / KIT_NAME,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (_u / "src").mkdir()
    (_u / "src" / "a.py").write_text(EXPAND_FILES["src/a.py"], encoding="utf-8", newline="\n")
    (_u / ".lexicon.conf").write_text(EXPAND_CONF, encoding="utf-8", newline="\n")
    subprocess.run(["git", "init", "-q", "--template="], cwd=_u, check=True)
    # THE CONF IS DELIBERATELY NOT STAGED. Everything else is, so the tree is clean by the tracked
    # two-sided diff and the old guard would have stamped.
    subprocess.run(["git", "add", "--", "src/a.py"], cwd=_u, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-q", "-m", "fixture"], cwd=_u, check=True, capture_output=True)
    _clean = subprocess.run(["git", "diff", "--quiet"], cwd=_u).returncode == 0 and \
        subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=_u).returncode == 0
    check("F4: the fixture reads CLEAN by the tracked two-sided diff, or the arm below proves nothing",
          _clean, "the tracked diff was dirty, so the refusal under test was not the one reached")
    _c, _o = run_expand_wrapper(_u, "--stamp")
    check("F4: --stamp REFUSES when the declaration itself is untracked", _c != 0, _o)
    check("F4: ...naming it, rather than refusing for the dirty-tree reason",
          "UNTRACKED DECLARATION" in _o and "DIRTY TREE" not in _o, _o)
    check("F4: ...and nothing was written to the conf",
          "expanded=" not in (_u / ".lexicon.conf").read_text(encoding="utf-8"),
          (_u / ".lexicon.conf").read_text(encoding="utf-8")[:200])

# AC6 — THE ONE ARM OVER THIS REPO, and it is asserted as a MESSAGE. A run that proposed nothing and
# printed nothing would pass an assertion on silence, and an empty proposal is the normal state of an
# adopted tree rather than a failure — so the sentence has to exist and has to name a non-zero count.
# It reds if a later commit un-declares a live cluster, which is the correct behaviour for an
# inventory claim and is the reason it is not written as prose in a document instead.
_r = subprocess.run([sys.executable, str(KIT / "lexicon.py"), "--expand"],
                    cwd=str(KIT.parent.parent), capture_output=True, text=True)
_ac6 = _r.stdout + _r.stderr
check("AC6: --expand over THIS repo exits 0", _r.returncode == 0, _ac6[:400])
check("AC6: ...and says in words that it proposes nothing, rather than printing silence",
      "nothing to propose" in _ac6 and "already carry a row" in _ac6, _ac6[:400])
check("AC6: ...naming a NON-ZERO live-cluster count, or the sentence is true of an empty corpus too",
      bool(re.search(r"All [1-9][0-9]* cluster\(s\)", _ac6)), _ac6[:400])

# =================================================================================================
# TOOL-aGradedDialect-3 — THE TYPESCRIPT READER: the tokenizer, the locator, and the refusals.
#
# EVERY FIXTURE IS KEYED ON THE CONSTRUCT, never on a line in a tracked file — the discipline the
# shell parser's arms already follow, and doubly so here: this repo tracks ZERO TypeScript files, so
# a fixture is the only route to any of these arms and always will be.
#
# WHAT THESE ARMS DO NOT CHECK. They do not score the reader against the frozen corpus — that is the
# conformance arm at the foot of this file, and it is the only thing that decides which coverage
# MODE the reader has earned. These arms grade shape: that each recognised form comes back once at
# its NAME's line, that the constructs which defeat a same-line regex yield nothing, and that every
# refusal raises with a needle no sibling refusal's message contains.
# =================================================================================================

#: The frozen `.ts` SENTINEL. Same job as `SHELL_SENTINEL`: a parser that goes inert must fail HERE
#: rather than pass green over a real repo forever. It carries one instance of every definition form
#: `parse_ts_defs`'s header names, INCLUDING the four the conformance corpus does not carry at all —
#: a getter, a setter, a `constructor` and an `enum` — plus the overload signature its refusal 3
#: names, which unit 1 measured at 0.0% of that adopter tree and which therefore can never be a
#: corpus read.
TS_SENTINEL = """\
export interface Shape {
  area: (n: number) => number;
}
export type Id = string | number;
export enum Tone {
  Info = "info",
  Warn = "warn",
}
export default function buildApp(): void {}
export async function loadRows(x: Id): Promise<Id[]> {
  return [x];
}
function* scanIds(): Generator<Id> {}
const renderTag = (cls?: string): string => `<b class="${cls}">x</b>`;
let checkTone: (t: Tone) => boolean = function (t) {
  return t === Tone.Info;
};
export const table = {
  addRow(id: Id) {
    return id;
  },
  readRow: (id: Id) => id,
  nested: { writeRow: async (id: Id) => id },
};
export class Widget extends Base<{ a: string }, { b: number }> {
  private seen = 0;
  constructor(private id: Id) {
    super();
  }
  get label(): string {
    return "x";
  }
  set label(v: string) {
    this.seen += 1;
  }
  static readTone(t: Tone) {
    return t;
  }
  renderSelf = (): string => "x";
}
declare function parseLegacy(a: string): Id;
declare function parseLegacy(a: number): Id;
"""

#: The frozen `.tsx` SENTINEL, and it is a separate constant because it grades a separate LEXER.
#: Every arrow inside a JSX expression container here is a definition the oracle counts and this
#: reader refuses by design (§8 F2), so this fixture is also where that refusal is observed.
TSX_SENTINEL = """\
interface Props {
  onPick: (v: string) => void;
}
export type Id = string;
export const Card: React.FC<Props> = ({ onPick }) => (
  <div className="card" onClick={() => onPick("x")}>
    {`function notADefinition() { return 1 }`}
    <span>a =&gt; b is text, and so is {"{"} this</span>
  </div>
);
const pick = <T,>(x: T) => x;
export default function App() {
  return (
    <>
      <Card onPick={(v) => v} />
      {[1, 2].map((n) => (
        <b key={n}>{n}</b>
      ))}
    </>
  );
}
"""


def test_ts_sentinel():
    """AC2 — every recognised form, once, at the line its NAME sits on."""
    funcs, types_, imports = lex.parse_ts_defs(TS_SENTINEL)
    check("ts sentinel: the frozen fixture yields a non-zero definition count",
          len(funcs) >= 10 and len(types_) >= 4, f"{len(funcs)} func(s), {len(types_)} type(s)")
    check("AC2: every recognised FUNCTION form comes back once, at its NAME's line",
          funcs == [("buildApp", 9), ("loadRows", 10), ("scanIds", 13), ("renderTag", 14),
                    ("checkTone", 15), ("addRow", 19), ("readRow", 22), ("writeRow", 23),
                    ("constructor", 27), ("label", 30), ("label", 33), ("readTone", 36),
                    ("renderSelf", 39)], f"{funcs}")
    check("AC2: ...and the types carry the interface, the type alias, the enum and the class",
          types_ == [("Shape", 1), ("Id", 4), ("Tone", 5), ("Widget", 25)], f"{types_}")
    check("ts sentinel: imports are an empty list, which is refusal 6 rather than an omission",
          imports == [], f"{imports}")

    funcs, types_, _imports = lex.parse_tsx_defs(TSX_SENTINEL)
    check("AC2: the tsx sentinel locates the typed const arrow, the generic arrow and the default "
          "export", funcs == [("Card", 5), ("pick", 11), ("App", 12)], f"{funcs}")
    check("AC2: ...and its interface and type alias", types_ == [("Props", 1), ("Id", 4)],
          f"{types_}")


def test_ts_constructs():
    """AC1 — one arm per construct that defeats a same-line regex, and one per suppressed span."""
    # A `function` keyword inside a template literal is DATA. The conformance corpus carries the
    # live instance: a Facebook pixel snippet embedded in a `.tsx` template literal, whose body
    # holds three of them.
    got = lex.parse_ts_defs(
        "const src = `!function(f){ function inner() {} }`;\nfunction realOne() {}\n")[0]
    check("ts: a `function` keyword inside a template literal is not a definition",
          got == [("realOne", 2)], f"{got}")

    # A regex literal carrying a brace. The `{` inside it would open a block for any reader that
    # does not decide `/` by the previously lexed token.
    got = lex.parse_ts_defs(
        "const re = /^\\{a\\}$/;\nconst rest = { readIt: () => 1 };\nfunction after() {}\n")[0]
    check("ts: a regex literal carrying a brace does not open a block",
          got == [("readIt", 2), ("after", 3)], f"{got}")

    # A nested template expression — measured in 43.6% of that adopter tree's files, and the reason
    # the tokenizer carries a STACK rather than a pair of flags.
    got = lex.parse_ts_defs(
        "const deep = `a${`b${`c`}`}d`;\nfunction afterNesting() {}\n")[0]
    check("ts: a nested template expression closes at the right backtick",
          got == [("afterNesting", 2)], f"{got}")

    # JSX TEXT carrying a fat arrow, and a JSX expression container holding a real arrow. The first
    # is text; the second is §8 F2's declared refusal.
    got = lex.parse_tsx_defs(
        "function Row() {\n  return <p onDone={() => 1}>a =&gt; b</p>;\n}\n")[0]
    check("ts: JSX text and a JSX expression container yield no definition (F2's refusal)",
          got == [("Row", 1)], f"{got}")

    # THE REFUSAL'S OTHER HALF, and it is asserted rather than assumed: a definition written inside
    # a template substitution is one the oracle counts and this reader deliberately does not.
    #
    # A POSITIVE SITS BESIDE THE NEGATIVE, and the first cut of this arm did not have one: it
    # asserted an EMPTY list, which a tokenizer that had stopped emitting anything at all would
    # satisfy exactly as well as a correct suppression does. The definition after the substitution
    # is what makes the empty half evidence. `fixture-passes-by-finding-nothing`, found by the
    # bug-class checklist on this unit's own commit.
    got = lex.parse_ts_defs(
        "const s = `${(() => { const readIt = () => 1; return readIt; })()}`;\n"
        "function afterSuppression() {}\n")[0]
    check("ts: a definition inside a template ${} substitution is suppressed while the one AFTER it "
          "is located (F2's refusal, with a positive beside it)",
          got == [("afterSuppression", 2)], f"{got}")

    # THE SEPARATOR A REGEX CANNOT SEE. `render: (el) => string` is a property SIGNATURE in an
    # interface and a property ASSIGNMENT in an object literal, spelled identically. The conformance
    # corpus carries the live instance in `declare global { interface Window { … } }`.
    src = ("interface Api {\n  render: (el: string) => string;\n}\n"
           "const api = {\n  render: (el: string) => el,\n};\n")
    funcs, types_, _ = lex.parse_ts_defs(src)
    check("ts: an interface property signature is a TYPE and the identical object property is a "
          "DEFINITION", funcs == [("render", 5)] and types_ == [("Api", 1)], f"{funcs} {types_}")

    # An OVERLOAD SIGNATURE has no body, and TypeScript reports the implementation. Refusal 3.
    got = lex.parse_ts_defs(
        "function pick(a: string): string;\nfunction pick(a: number): string;\n"
        "function pick(a: unknown): string {\n  return String(a);\n}\n")[0]
    check("ts: an overload SIGNATURE is not a definition; only the implementation is (refusal 3)",
          got == [("pick", 3)], f"{got}")

    # A return type that is itself a type literal, whose `{` is not the body's and whose `;` is not
    # the overload terminator.
    got = lex.parse_ts_defs(
        "function runTsc(): { status: number; output: string } {\n  return { status: 0 };\n}\n")[0]
    check("ts: a type-literal return annotation does not hide the body", got == [("runTsc", 1)],
          f"{got}")

    # `.ts` and `.tsx` read one source two ways, which is why two `PARSERS` ids ship rather than one
    # reader plus a path. This is that divergence, staged: the `.ts` lexer reads a generic arrow.
    got = lex.parse_ts_defs("const identity = <T>(x: T) => x;\n")[0]
    check("ts: `<T>(x) => x` is a GENERIC ARROW under the .ts lexer", got == [("identity", 1)],
          f"{got}")


def test_ts_refusals():
    """AC3 and AC4 — every refusal, each observed the only way it CAN be observed."""
    # THE THIRD COLUMN IS THE POINT, exactly as it is for the shell parser: every message here
    # starts "unterminated ", so an arm asserting only that scores a pass whenever ANY sibling
    # refusal fires first. Each row names the CONSTRUCT its refusal must print.
    rows = (
        ("an unterminated single quote", "const a = 'oops\n", "unterminated ' string", False),
        ("an unterminated double quote", 'const a = "oops\n', 'unterminated " string', False),
        ("an unterminated template literal", "const a = `oops\n", "unterminated template literal",
         False),
        ("an unterminated ${ substitution", "const a = `x${ y\n", "unterminated ${ substitution",
         False),
        ("an unterminated /* comment", "/* oops\nconst a = 1;\n", "unterminated /* comment", False),
        ("an unterminated regex literal", "const a = /oops\n", "unterminated regex literal", False),
        ("an unterminated { block", "function f() {\n  const a = 1;\n", "unterminated { block",
         False),
        ("an unterminated JSX element", "const el = <div>\n", "unterminated JSX element", True),
    )
    for label, src, needle, jsx in rows:
        reader = lex.parse_tsx_defs if jsx else lex.parse_ts_defs
        try:
            reader(src)
        except SyntaxError as exc:
            check(f"ts refusal: {label} RAISES, names the CONSTRUCT and its line",
                  needle in str(exc) and "line" in str(exc), str(exc))
        else:
            check(f"ts refusal: {label} RAISES, names the CONSTRUCT and its line", False,
                  "returned a list instead of raising")

    # ---- The four defects the aGradedDialect closing diff review confirmed, each staged RED --------
    #
    # Every case below was observed RAISING, or returning the wrong list, against the reader as it
    # stood at 8e39c2e0 and before the fix that follows it. The frozen corpus could not substitute
    # for any of them: it scored 115/115 while the reader carried all four, because none of its 115
    # records asks these questions. Four of the five triggers appear in ZERO records.

    # D1a -- a LEFT SHIFT is not a JSX element. `check_ts_generic` answers False for anything that
    # is not an identifier, which sent every shift form down the JSX branch and refused the WHOLE
    # file: `a << 3`, `flags | (1 << bit)`, and the textbook string hash below.
    got = lex.parse_tsx_defs("const x = 1 << 3;\nfunction afterShift() {}\n")[0]
    check("ts: a left shift in .tsx does not open a JSX element",
          got == [("afterShift", 2)], f"{got}")
    got = lex.parse_tsx_defs("const h2 = (h << 5) - h;\nfunction afterHash() {}\n")[0]
    check("ts: the string-hash shift form does not open a JSX element",
          got == [("afterHash", 2)], f"{got}")

    # D1b -- a generic FUNCTION TYPE is type syntax, and JSX cannot appear in a type position. The
    # comma/extends tie-break `check_ts_generic` implements exists only in EXPRESSION position, so
    # both of these refused the whole `.tsx` file while parsing correctly as `.ts`.
    got = lex.parse_tsx_defs("type Mapper = <T>(x: T) => T;\nfunction afterAlias() {}\n")[0]
    check("ts: a generic function type in a `type` alias is not a JSX element",
          got == [("afterAlias", 2)], f"{got}")
    got = lex.parse_tsx_defs("const f: <T>(x: T) => T = (x) => x;\nfunction afterAnnot() {}\n")[0]
    check("ts: a generic function type in a declarator ANNOTATION is not a JSX element",
          got == [("f", 1), ("afterAnnot", 2)], f"{got}")
    # ...and the annotation rule must NOT reach an object literal, where a `<` after a `:` really is
    # an element. 39 of the frozen corpus's records carry JSX, so a rule keyed on the colon alone
    # would have traded four false reds for dozens.
    got = lex.parse_tsx_defs("function Row() {\n  return <Menu icon={{ a: 1 }} />;\n}\n")[0]
    check("ts: ...and a JSX element still opens where one legally may",
          got == [("Row", 1)], f"{got}")

    # D2 -- `/` after `++`, `--` or a non-null `!`. The tokenizer's catch-all cleared `expr_end` for
    # every character it did not dispatch on, so after a postfix bump or an assertion the lexer
    # believed it was NOT after an expression and sent the following `/` to `read_regex`. TWO shapes
    # from one defect, and the second is the worse one.
    got = lex.parse_ts_defs("const q = i++ / 2;\nfunction afterBump() {}\n")[0]
    check("ts: a division after a postfix `++` is not a regex literal",
          got == [("afterBump", 2)], f"{got}")
    got = lex.parse_ts_defs("const half = count! / 2;\nfunction afterBang() {}\n")[0]
    check("ts: a division after a non-null assertion is not a regex literal",
          got == [("afterBang", 2)], f"{got}")
    # THE SILENT HALF. With a second `/` on the same line the regex read SUCCEEDS and swallows the
    # span between, so there is no error to assert on and the definition after it still extracts.
    # The only observation that separates the two readings is the TOKEN STREAM: ` total ` was
    # consumed as a regex body and vanished. An arm asserting only the definition list passes on
    # either reading, which is why this one reads tokens.
    toks = [t[1] for t in lex.scan_ts_tokens("const pct = done++ / total / 2;\n") if t[0] == "word"]
    check("ts: ...and the SILENT mis-lex, where two slashes on one line swallowed the span between",
          "total" in toks, f"{toks}")
    # The negative beside the positives: a PREFIX `!` must still leave a real regex readable.
    got = lex.parse_ts_defs("const bad = !/^a$/.test(s);\nfunction afterPrefix() {}\n")[0]
    check("ts: ...while a prefix `!` still lets a real regex literal lex",
          got == [("afterPrefix", 2)], f"{got}")

    # D3 -- a class property's ANNOTATION graded as the function name. BOTH directions are asserted:
    # an arm that only looked for `onChange` would have passed against the broken reader, which
    # appended `void` and never appended the property's real name at all.
    got = lex.parse_ts_defs(
        "class Store {\n  private onChange: (e: Event) => void = (e) => {};\n}\n")[0]
    check("ts: a class property's NAME is graded, and its annotation's last word is not",
          got == [("onChange", 2)], f"{got}")
    got = lex.parse_ts_defs(
        "class Btn {\n  handleClick: React.MouseEventHandler = () => {};\n}\n")[0]
    check("ts: ...and a dotted annotation does not leave its last segment behind either",
          got == [("handleClick", 2)], f"{got}")

    # D4 -- DEAD SNIFFER on an object literal of arrow properties. The extractor read them and the
    # sniffer did not, which is exactly the contradiction that refusal exists to report -- and it
    # exits 1 with NO waiver registry, so an adopter meeting it cannot proceed except by disarming
    # the language. The CLASS is wider than the filed instance: the two corpus records carrying it
    # are `vi.mock` factories with no `const ... =` anywhere, so widening that one row left both red.
    check("ts: an object literal of arrow properties sniffs as a definition carrier",
          bool(lex.DEFINITION_SNIFF.search("export const handlers = { readRow: () => 1 };\n")),
          "the const-bound form")
    check("ts: ...and so does one with no declaration in front of it at all",
          bool(lex.DEFINITION_SNIFF.search(
              'vi.mock("m", () => ({\n  notFound: () => 1,\n}));\n')),
          "the factory-returned form, which is the shape the frozen corpus carries twice")

    # ---- Round 2 of the closing review: four entries, three of them regressions from round 1 ------
    #
    # 56f1f135 fixed four reader defects and introduced three new ones, all invisible to the frozen
    # corpus for the same reason the first four were: measured over the 115 records, ZERO are
    # semicolon-free, ZERO carry a class ASI property pair, and the two carrying `.type ===` both
    # carry it at a stack depth that cannot arm the predicate. A 115/115 green looked like coverage
    # and was not, twice running. These arms are the instances; the corpus-wide arm below is the class.

    # R1 -- a semicolon-free type alias must not suppress JSX for the rest of the file. The first cut
    # of the type-position rule was a FLAG cleared only at a depth-0 `;`, so one ASI alias refused
    # every later `<` in the file. The flag is gone; the reading is decided from the token tail.
    got = lex.parse_tsx_defs("type Props = { a: string }\nfunction Row() { return <p>x</p>; }\n")[0]
    check("ts: a semicolon-free `type` alias does not suppress JSX after it",
          got == [("Row", 2)], f"{got}")
    got = lex.parse_tsx_defs("export type X = 1 | 2\nconst B = () => <>hi</>;\n")[0]
    check("ts: ...nor before a fragment", got == [("B", 2)], f"{got}")

    # R2 -- the same flag armed on ANY depth-0 word `type`, with the alias name optional and `=`
    # indistinguishable from `===`, so a discriminated-union ternary at module scope refused the
    # whole file. All three shapes below carry their semicolons and still refused, so R1's fix alone
    # would not have reached them.
    got = lex.parse_tsx_defs(
        'const label = item.type === 1 ? <b>on</b> : "off";\nfunction after() {}\n')[0]
    check("ts: `item.type === 1 ? <b>on</b>` is a ternary, not a type alias",
          got == [("after", 2)], f"{got}")
    got = lex.parse_tsx_defs("const type = 'button';\nconst Bar = () => <i>x</i>;\n")[0]
    check("ts: ...and `const type =` is a binding whose name happens to be `type`",
          got == [("Bar", 2)], f"{got}")
    got = lex.parse_tsx_defs("type<Foo>(1);\nconst B = () => <i>x</i>;\n")[0]
    check("ts: ...and `type<Foo>(1)` is a call", got == [("B", 2)], f"{got}")

    # R3 -- the class-property annotation walk ran past the member boundary. `read_ts_type_end` stops
    # at a depth-0 `;` or `,` and ASI supplies neither between members, so the walk found the NEXT
    # member's `=`, graded the first member's annotation word, and skipped the real name. BOTH
    # directions are asserted: the arrow property appears AND the fabricated name does not. This is
    # D3's own defect reintroduced by D3's own fix, and it was SILENT -- green bar, wrong population.
    got = lex.parse_ts_defs("class A {\n  label: string\n  onClick = () => {}\n}\n")[0]
    check("ts: an ASI class member pair grades the arrow property, not the annotation word",
          got == [("onClick", 3)], f"{got}")
    got = lex.parse_ts_defs("class A {\n  x = cond ? aVal : bVal\n  onClick = () => {}\n}\n")[0]
    check("ts: ...and a value-position ternary colon does not fire the annotation arm at all",
          got == [("onClick", 3)], f"{got}")

    # R5 -- `check_ts_tag_start` skipped only space and tab where `check_ts_generic` skips all
    # whitespace, so a newline between `<` and its tag name became a fresh, undeclared refusal.
    got = lex.parse_tsx_defs("export const A = () => (\n  <\n    div>hi</div>\n);\n")[0]
    check("ts: a newline between `<` and its tag name is still a tag start",
          got == [("A", 1)], f"{got}")

    # THE REGRESSION GUARDS. Every round-1 case these fixes could have undone, asserted here rather
    # than trusted: the alias that ends in a semicolon, the declarator annotation, the object
    # literal whose colon precedes a REAL element, and the annotation D3 was written for.
    got = lex.parse_tsx_defs("type Mapper = <T>(x: T) => T;\nfunction ok() {}\n")[0]
    check("ts guard: the semicolon-terminated alias still parses", got == [("ok", 2)], f"{got}")
    got = lex.parse_tsx_defs("const f: <T>(x: T) => T = (x) => x;\nfunction ok() {}\n")[0]
    check("ts guard: the declarator annotation still parses",
          got == [("f", 1), ("ok", 2)], f"{got}")
    got = lex.parse_tsx_defs("function Row() {\n  return <Menu icon={{ a: 1 }} />;\n}\n")[0]
    check("ts guard: an object literal's colon still precedes a real JSX element",
          got == [("Row", 1)], f"{got}")
    got = lex.parse_ts_defs(
        "class Store {\n  private onChange: (e: Event) => void = (e) => {};\n}\n")[0]
    check("ts guard: the class annotation D3 was written for still grades the property name",
          got == [("onChange", 2)], f"{got}")

    # ---- The LIVE-CORPUS defects, reported by an adopter and found to be four classes ------------
    #
    # The 115 frozen records are 60-line EXCERPTS with a MEDIAN of 13 lines, and a cascading lexer
    # state error in a 700-to-2200-line file has nowhere to manifest in one. Measured: six reader
    # variants spanning 45 raising adopter files down to 0 all score an identical 115/115 with zero
    # per-record diffs. A fixture set whose verdict does not move when the reader does is not
    # measuring the reader, so these arms are WHOLE FILES, small enough to author and complete
    # enough to lex.

    # L1 -- the `jsxtag` frame had NO comment handling, so everything inside a comment in an opening
    # tag was lexed as tag content: an apostrophe opened a string, a `>` closed the tag. 24 of 45.
    got = lex.parse_tsx_defs("const A = () => <em\n  // it\'s fine\n  id=\"a\"\n/>;\n")[0]
    check("ts live: a line comment inside an opening tag, carrying an apostrophe",
          got == [("A", 1)], f"{got}")
    got = lex.parse_tsx_defs("const A = () => <em /* it\'s fine */ id=\"a\" />;\n")[0]
    check("ts live: ...and the block-comment spelling", got == [("A", 1)], f"{got}")
    got = lex.parse_tsx_defs(
        "const A = () => <em // a > b\n  id=\"a\"\n/>;\nfunction f() { return 1; }\n")[0]
    check("ts live: ...and a comment whose text contains a `>`",
          got == [("A", 1), ("f", 4)], f"{got}")

    # L2 -- a JSX element may carry an explicit TYPE ARGUMENT. The frame had no case for `<`, so the
    # type argument's own `>` ended the opening tag and the element's real `/>` became text. 21 of 45.
    # This edit may not land before L1: unrestricted, it consumed a `<noscript>` written inside an
    # in-tag comment and turned a green file red, which is what the guard below pins.
    got = lex.parse_tsx_defs("const A = () => <Tabs<Tab> value={1} />;\n")[0]
    check("ts live: an explicit type argument on a self-closing JSX element",
          got == [("A", 1)], f"{got}")
    got = lex.parse_tsx_defs(
        "const A = () => (\n  <Tag\n    // a <noscript> tag, SSR\'d\n  >{c}</Tag>\n);\n")[0]
    check("ts live: ...and a comment naming a tag, inside a tag, stays green (L2 needs L1)",
          got == [("A", 1)], f"{got}")

    # L3 -- `read_string` broke at a newline. Right for a code string, wrong for a JSX ATTRIBUTE
    # value, which may legally wrap. 5 files, and the only fix that reaches one of them.
    got = lex.parse_tsx_defs("const A = () => <Card desc=\"a long\n  wrapped string\" />;\n")[0]
    check("ts live: a JSX attribute string that wraps across a line",
          got == [("A", 1)], f"{got}")

    # L4 -- an interface or type-literal MEMBER SIGNATURE is a type position. Closes
    # TOOL-aGradedDialect-8, filed on a hypothesis and supplied an instance by the live corpus.
    # A POSITIVE SITS BESIDE THE NEGATIVE. Asserting only that `funcs` is empty is satisfied by
    # a reader that extracts nothing at all, which is the shape that hid four defects behind a
    # 115/115 corpus. The interface must be graded as a TYPE and the function after it found.
    _f, _t, _ = lex.extract_text(
        "interface A {\n  run: <T>(x: T) => T;\n}\nfunction after() {}\n", "parser",
        "tsx-tokens")
    check("ts live: an interface member whose type is a generic function is not JSX, and the "
          "interface IS still graded as a type",
          _f == [("after", 4)] and _t == [("A", 1)], f"funcs {_f} types {_t}")
    _f, _t, _ = lex.extract_text(
        "type A = { run: <T>(x: T) => T };\nfunction after() {}\n", "parser", "tsx-tokens")
    check("ts live: ...and the type-literal spelling, with the alias still graded",
          _f == [("after", 2)] and _t == [("A", 1)], f"funcs {_f} types {_t}")
    # THE GUARD THAT MATTERS MOST HERE. Keying the member rule on the separator ALONE broke this:
    # an object-literal property presents the identical `, name :` tail, so a green file went red.
    # The discriminator is the angle run's TAIL -- `(` for a signature, children for an element.
    got = lex.parse_tsx_defs(
        "const p = [];\np.push({ key: \"k\", node: <span>{t}</span> });\nfunction f() {}\n")[0]
    check("ts live: ...while an object-literal property's `<` is still a JSX element",
          got == [("f", 3)], f"{got}")

    # L5 -- the two shapes the SNIFFER could not see, which is what the adopter's DEAD SNIFFER was.
    # Both are definitions by the oracle's reading and by `parse_ts_defs`; only the sniffer disagreed.
    check("ts live: an arrow property MID-LINE sniffs as a definition carrier",
          bool(lex.DEFINITION_SNIFF.search(
              "expect(f(new Error(\"x\"), { errorMessage: () => \"\" })).toEqual({});\n")),
          "the inline arrow property")
    check("ts live: ...and a named function EXPRESSION passed as an argument",
          bool(lex.DEFINITION_SNIFF.search(
              "export const Input = forwardRef<A, B>(function Input({ x }, ref) {\n")),
          "the named function expression")
    # ...and the bound that keeps the function row off prose. A bare `function` keyword in a sentence
    # or a string is not a definition, and an unbounded row read 13 to 15 of this repo's own lines.
    check("ts live: ...while prose and a string mentioning `function` do not",
          not lex.DEFINITION_SNIFF.search("A pure function of the memory tree, and nothing else.\n")
          and not lex.DEFINITION_SNIFF.search("if (typeof x === \"function\") return x;\n"),
          "the bounded prefix admits too much")

    needles = [n for _l, _s, n, _j in rows]
    shared = sorted({(a, b) for a in needles for b in needles if a != b and a in b})
    check("AC3: no refusal's needle is a substring of another's, or one firing first scores a pass "
          "for a sibling that is unarmed", not shared, f"{shared}")

    # AC4 — THE ONLY OBSERVATION THE THREE BEHAVIOURLESS REFUSALS GET. Without this a header naming
    # one refusal and omitting the rest would pass every arm in this file.
    doc = lex.parse_ts_defs.__doc__ or ""
    for token in ("SyntaxError", "unterminated string", "`${…}` substitution",
                  "JSX `{…}` expression", "OVERLOAD SIGNATURE", "eval", "import",
                  "COMPUTED or string-literal property key", "IMPORTS ARE AN EMPTY LIST",
                  "NOT AN INTERPRETER"):
        check(f"AC4: parse_ts_defs' docstring enumerates {token!r}", token in doc,
              "missing from the docstring")
    check("AC4: parse_tsx_defs carries a header of its own rather than a partial's None",
          bool((lex.parse_tsx_defs.__doc__ or "").strip()), f"{lex.parse_tsx_defs.__doc__!r}")


test_ts_sentinel()
test_ts_constructs()
test_ts_refusals()

# ---- AC7: the `probe` dispatch, end to end -------------------------------------------------------
#
# A `probe` row whose pattern-set id names a PARSER is what §8 F1 exists to make reachable: the id
# selects the reader and the mode token carries only the STANDING, so a reader that missed its
# conformance floor has somewhere to run. Before F1 the run refused such a row one line before the
# extension could be graded at all.

#: The declaration for those arms. Separate from `BASE_CONF` because that one declares `py` and
#: would put this suite's own extensions into a population these arms are not about.
TS_CONF = """\
BANNED_SUFFIXES="Manager"
LANGS="ts:ts-tokens:probe tsx:tsx-tokens:probe conf::dark"
VERB_OFFENDER_PIN="0"
SUFFIX_OFFENDER_PIN="0"
ratified="2026-09-10 node a"

VERBS:
  read    pull bytes or records from a named source — NOT `get`
  render  turn structure into text — NOT `format`
"""

TS_FILES = {"core/a.ts": "export function readRows(): string[] {\n  return [];\n}\n",
            "core/b.tsx": "export function RenderTile() {\n  return <b>x</b>;\n}\n"}

code, out = run_case(TS_FILES, TS_CONF)
check("AC7: a `probe` row naming a PARSER is graded rather than refused as an unshipped set",
      code == 0 and "does not ship" not in out, out)
check("AC7: ...and the run reports the extension's declared mode", ".ts=probe" in out, out)
check("AC7: ...and the printed coverage line COUNTS the fixture's .ts and .tsx files, which is the "
      "REPORTING half of F1's four sites",
      "coverage — armed 2 of 2" in out, out)

# THE FAILING CASE, OBSERVED, for each half of F1 separately — a gate whose red has never been seen
# is an assertion about nothing.
code, out = run_case(
    TS_FILES, TS_CONF,
    patch=("extract_code.py", "    if pset in PARSERS:\n        return PARSERS[pset]\n",
           '    if pset in PARSERS and mode == "parser":\n        return PARSERS[pset]\n'))
check("AC7 red: with the DISPATCH half of F1 reverted, the run refuses the row by name",
      code != 0 and "does not ship" in out, out)

code, out = run_case(
    TS_FILES, TS_CONF,
    patch=('    armed_exts = {e for e, (ps, m) in declared.items()\n'
           '                  if resolve_extractor(m, ps, measured["sets"]) is not None}',
           '    armed_exts = {e for e, (ps, m) in declared.items()\n'
           '                  if m == "parser" or (m == "probe" and ps in measured["sets"])}'))
check("AC7 red: with the REPORTING half reverted, the extension extracts and the coverage line "
      "calls it unarmed — the two halves of one run disagreeing about one file",
      "coverage — armed 0 of 2" in out, out)

# ---- AC9: the coverage sniffer agrees with the TypeScript extractor ------------------------------
#
# `DEAD SNIFFER` REDS when an ARMED extractor finds a definition in a file the sniffer reads as
# empty, and six of this reader's definition forms sniffed NEGATIVE against the rows shipped before
# TOOL-aGradedDialect-3 S8. A `types.ts` carrying only an alias and an enum is a near-universal
# shape in a real TypeScript tree, so the first adopter file arming this feature would have redded
# their gate on the run right after `--scaffold`.
#
# WRITTEN PER ARMED LANGUAGE rather than per file: the fixture table below is the whole declaration,
# and the LANGS row, the CELLS rows and the assertions are all derived from it, so the next language
# added here inherits the check instead of rediscovering the refusal.
SNIFF_FIXTURES = {
    "tsx": ("core/tile.tsx", "tsx-tokens",
            "export interface TileProps {\n  onPick: (v: string) => void;\n}\n"
            "export const RenderTile: React.FC<TileProps> = () => null;\n",
            ("tsx.function", "tsx.type")),
    "ts": ("core/tone.ts", "ts-tokens",
           "export type TileId = string;\n"
           'export enum TileTone {\n  Info = "info",\n}\n',
           ("ts.type",)),
}

_sniff_files = {row[0]: row[2] for row in SNIFF_FIXTURES.values()}
_sniff_cells = sorted({c for row in SNIFF_FIXTURES.values() for c in row[3]})
_sniff_conf = (TS_CONF.replace(
    'LANGS="ts:ts-tokens:probe tsx:tsx-tokens:probe conf::dark"',
    'LANGS="' + " ".join(f"{ext}:{row[1]}:probe" for ext, row in sorted(SNIFF_FIXTURES.items()))
    + ' conf::dark"')
    + "\nCELLS:\n" + "\n".join(f"  {c}  pascal\n" for c in _sniff_cells))

code, out = run_case(_sniff_files, _sniff_conf)
# THE POSITIVE FIRST. An empty `blind` set over an unarmed fixture proves exactly nothing — it is
# the same empty set a widened sniffer produces — so every declared cell has to report a NON-ZERO
# graded population before the absence of a refusal means anything.
for _cell in _sniff_cells:
    _pop = re.search(rf"{re.escape(_cell)}\.conv \d+ of (\d+)", out)
    check(f"AC9: the fixture's `{_cell}` population is NON-ZERO, so the empty `blind` set below is "
          f"evidence rather than an unarmed corpus",
          bool(_pop) and int(_pop.group(1)) > 0, out)
check("AC9: ...over every armed language's fixture file, all of them definition-carrying",
      f"coverage — armed {len(_sniff_files)} of {len(_sniff_files)}" in out, out)
check("AC9: a types-only TypeScript module does not land in `blind`, so no DEAD SNIFFER is printed",
      code == 0 and "DEAD SNIFFER" not in out, out)

#: The TypeScript rows in `DEFINITION_SNIFF`, and the single row they were widened FROM. The set
#: grew again when the aGradedDialect closing review found DEAD SNIFFER reading an object literal
#: of arrow properties as empty: the const row now accepts `{`, and an arrow-valued PROPERTY row
#: joined it, because the two corpus records carrying that shape are `vi.mock` factories with no
#: declaration in front of them at all. Held here as bytes so the arm below can narrow the sniffer BACK inside a kit copy; an edit
#: to either spelling makes `run_case` refuse the patch by name rather than scoring a silent pass.
_SNIFF_WIDE = '(?:export[ \\t]+)?(?:declare[ \\t]+)?(?:interface|enum)[ \\t]+\\w  # ts, java, kotlin, c#\n        | (?:export[ \\t]+)?type[ \\t]+\\w[\\w$]*[ \\t]*[<=]   # ts type alias\n        | (?:export[ \\t]+)?(?:const|let|var)[ \\t]+\\w[\\w$]*(?:[ \\t]*:[^=\\n]+)?[ \\t]*=[ \\t]*(?:async[ \\t]*)?[(<{]\n        | [^\\n]*?\\w[\\w$]*[ \\t]*:[ \\t]*(?:async[ \\t]*)?\\([^)]*\\)[ \\t]*(?::[^=\\n]+)?=>  # arrow property, ANYWHERE on the line\n        | [^\\n]*?[(,=\\\\[:>][ \\t]*(?:async[ \\t]+)?function[ \\t]*\\*?[ \\t]*\\w[\\w$]*[ \\t]*[(<]  # named function EXPRESSION'

_SNIFF_NARROW = (r"(?:export[ \t]+)?(?:const|let|var)[ \t]+\w[\w$]*[ \t]*=[ \t]*"
                 r"(?:async[ \t]*)?\(  # js arrow")

code, out = run_case(_sniff_files, _sniff_conf, patch=(_SNIFF_WIDE, _SNIFF_NARROW))
check("AC9 red: narrowed BACK to the rows shipped before S8, the sniffer reads both fixture files "
      "as empty and the run REDS with DEAD SNIFFER",
      code != 0 and "DEAD SNIFFER" in out, out)
check("AC9 red: ...naming the count of files the extractor read and the sniffer did not",
      f"in {len(_sniff_files)} file(s) that the coverage sniffer" in out, out)
check("AC9 red: ...and stating the direction the fraction moves, which the old wording had "
      "backwards", "RAISES the reported coverage" in out, out)

#: TOOL-aNamedLanding-4 — PHP's modifiers. `_PHP_WIDE` is the class row and the method row as they stand
#: in `DEFINITION_SNIFF`, `_PHP_NARROW` the class row alone as it stood before them. Each shape is a file
#: of its own, so the count names how many the sniffer sees; the prose file holds no definition.
_PHP_WIDE = r"""(?:export[ \t]+)?(?:(?:abstract|final|readonly)[ \t]+)*class[ \t]+\w   # js, ts, php, java, kotlin
        | (?:(?:abstract|final|public|protected|private|static)[ \t]+)+function[ \t]+&?[ \t]*\w+[ \t]*\(  # php method"""
_PHP_NARROW = r"(?:export[ \t]+)?(?:abstract[ \t]+)?class[ \t]+\w   # js, ts, php, java, kotlin"
_PHP_SHAPES = (
    "final class Mark {}", "readonly class Point {}", "final readonly class Money {}",
    "abstract readonly class Shape {}", "    public static function for(string $key): self",
    "    static public function make(): self", "    final public function run(): void",
    "    abstract protected function name(): string;", "    private function &rows(): array",
    "    static function boot(): void")
_PHP_PROSE = ("a public function of time\npublic function of time\nThe final class of the day\n"
              "static functions are listed (below)\n    static function ($x) { return $x; }\n")
_php_files = {**_U6, "core/prose.php": "<?php\n" + _PHP_PROSE,
              **{f"core/shape{i}.php": f"<?php\n{s}\n" for i, s in enumerate(_PHP_SHAPES)}}
_php_conf = BASE_CONF.replace("conf::dark", "conf::dark php::dark")
code, out = run_case(_php_files, _php_conf)
check("sniffer: a PHP class or method behind any modifier is a definition carrier, and prose is not",
      code == 0 and f"armed 1 of {1 + len(_PHP_SHAPES)} " in out,
      f"unseen: {[s for s in _PHP_SHAPES if not lex.DEFINITION_SNIFF.search(s)]} {out}")
code, out = run_case(_php_files, _php_conf, patch=(_PHP_WIDE, _PHP_NARROW))
check("sniffer red: with the rows of before put back, every one of those PHP files reads as empty",
      code == 0 and "armed 1 of 1 " in out, out)

# =================================================================================================
# TOOL-aGradedDialect-2 — THE TYPESCRIPT CONFORMANCE CORPUS, and the floor a reader has to clear
# before it may call itself `parser`.
#
# WHAT THE CORPUS IS. `ts-conformance-fixtures.json` holds excerpts drawn mechanically from a real
# adopter tree, each carrying the reading `typescript@5.9.3` produced for the COMMITTED bytes. The
# compiler is independent of everything this kit ships, so a reader graded against it is graded by
# something it did not write. That is the answer to TOOL-dScaffoldedMirror-13's tautology objection,
# and the MECHANISM is the ORDER: the corpus is committed in a pass that precedes the first commit
# touching a TypeScript extractor. Spec §4, TOOL-aGradedDialect-2.
#
# WHAT THESE ARMS DO NOT CHECK, stated here because a structural check reads as a semantic one to
# everyone who did not write it:
#
#   - NOTHING HERE PROVES THAT ORDERING. This file runs the kit inside a throwaway git repo and has
#     no history to read. The proof is a DOCUMENTED CHECK — two git queries in the spec's §4 — run at
#     the closing review, with both shas written into the review record. Its two traps live there
#     too: the extractor half is a `-S` pickaxe over `lexicon.py` and not a `--diff-filter=A` over a
#     file already tracked at this build's base, and the two shas must DIFFER, because
#     `--is-ancestor` is reflexive and one commit carrying both halves would pass it.
#   - NOTHING HERE STOPS A LATER SESSION editing an expectation to make a failing reader pass. Git
#     shows the edit on this path; the rule is that an expectation changes only by re-running the
#     oracle; no arm enforces it, because any digest a session can recompute it can recompute after
#     editing both halves.
#   - THE CORPUS GRADES FUNCTIONS AND TYPES. Imports are ungraded and the records carry none — spec
#     §8 F2, and the predicate that read them went with `P3 layer`.
#   - THE FLOOR IS UNEXERCISED UNTIL A READER EXISTS. While the kit declares none, the conformance
#     arm SKIPS and says so; TOOL-aGradedDialect-3 is what removes the skip. Everything else below —
#     the corpus's own shape, its composition, and the `js-regex` liveness case — is graded today.
# =================================================================================================

import json  # noqa: E402
from collections import Counter  # noqa: E402

TS_FIXTURES_FILE = KIT / "ts-conformance-fixtures.json"

#: The nine declared fields of a record. Spec §4's data model, in its order.
TS_FIELDS = ("id", "kind", "src", "funcs", "types", "constructs", "from", "oracle", "extracted")

#: §4's record band: a corpus smaller than this grades too little, larger than this vendors too much
#: of somebody else's tree.
TS_CORPUS_BAND = (100, 150)

#: §4's composition table. The five construct rows are counted from a record's own `constructs`
#: tags; `tsx` and `types` are counted by PREDICATE, because neither is a construct — `tsx` is the
#: record's `kind` and `types` is "carries at least one type definition".
#:
#: THESE ARE PINNED POLICY AND NOT MEASUREMENTS, and the reason is in the spec: unit 1's construct
#: shares were measured per FILE over a whole tree, and a 60-line excerpt is far less likely to
#: carry a construct than a whole file is, so demanding the shares would select construct-heavy code
#: and distort the sample toward one reading. What unit 1's shares decide is the ORDER of these
#: rows, never their values. The `types` floor is the one row that is not about a construct: the
#: shipped `js-regex` set reads 8 of 1369 TYPES in that tree, and a corpus with a handful of type
#: sites could not observe that — F1's type half would be exact agreement over a population small
#: enough to clear by accident.
TS_FIXTURE_MINIMA = {"template": 30, "jsx": 25, "generic": 20, "nested": 15, "regex": 10,
                     "tsx": 40, "types": 20}

#: F2's refusal budget: the share of the corpus's oracle definition sites that a reader's declared
#: refusals may cover. PINNED policy, not a measurement — unit 1 measured the constructs a locator
#: genuinely cannot name at a fraction of one percent, and the oracle drops computed method keys
#: before they ever reach a record, so this is an order of magnitude of headroom rather than a
#: licence. Without a budget, F1's exact agreement is reachable by REFUSING enough, which is the
#: fixture-passes-by-finding-nothing class one level up.
TS_FLOOR_REFUSAL_SHARE = 0.02


def read_ts_fixtures(path=TS_FIXTURES_FILE):
    """The frozen corpus as a list of records, or a REFUSAL naming the file.

    An unreadable, unparseable or EMPTY corpus raises rather than returning `[]`. A grader handed an
    empty population reports agreement with everything, so the one failure mode this loader must
    never have is the quiet one: spec §5's error row says a missing corpus is a refusal naming the
    file and never a skipped arm.
    """
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise SystemExit(f"lexicon selftest: the TypeScript conformance corpus is unreadable at "
                         f"{path}: {exc}")
    try:
        records = json.loads(raw)
    except ValueError as exc:
        raise SystemExit(f"lexicon selftest: the TypeScript conformance corpus at {path} is not "
                         f"JSON: {exc}")
    if not isinstance(records, list) or not records:
        raise SystemExit(f"lexicon selftest: the TypeScript conformance corpus at {path} is empty, "
                         f"and a grader over an empty corpus agrees with every reader")
    # THE FIVE FIELDS EVERY ARM DEREFERENCES, refused HERE and by record id. AC1 grades the full
    # nine, which is the criterion; these five are the subset an arm cannot report a defect WITHOUT,
    # so a record short of one has to be named before any arm reads it rather than surfacing as a
    # KeyError traceback from whichever line got there first.
    thin = [i for i, r in enumerate(records)
            if not isinstance(r, dict) or any(f not in r for f in ("id", "kind", "src", "funcs",
                                                                   "types"))]
    if thin:
        raise SystemExit(f"lexicon selftest: {len(thin)} record(s) in {path} are missing a field "
                         f"every arm dereferences (id, kind, src, funcs, types); first at index "
                         f"{thin[0]}: {str(records[thin[0]])[:120]}")
    return records


def check_ts_reading(records, reader, refusals=()):
    """Score one reading of the corpus against the oracle. Returns a verdict; decides nothing.

    `reader` is called as `reader(src, kind)` and returns `(functions, types)`, each a sequence of
    `(name, line)` with `line` 1-based within `src` — or it RAISES `SyntaxError`, the way
    `parse_shell_defs` raises, on a construct it refuses to guess at. A raise is a REFUSAL: the
    record leaves F1's population and its definition sites are charged to F2's budget.

    `refusals` is the reader's own header refusal list, supplied by the CALLER rather than parsed
    out of `__doc__` here. The header's grammar belongs to the reader, and a second parser for it
    living in the grader is a second answer waiting to disagree. What this function does enforce is
    the BINDING between the two, in both directions: every name in `refusals` must appear in the
    reader's docstring, so a list cannot grant itself budget the header never declared; and every
    name must be NAMED BY AN ACTUAL RAISE over this corpus, so a refusal nobody demonstrated cannot
    be spent. The second is why a refusal message has to name its construct — the discipline
    `parse_shell_defs` already follows, and the only handle a grader has on what was refused.
    """
    sites = sum(len(r["funcs"]) + len(r["types"]) for r in records)
    doc = getattr(reader, "__doc__", None) or ""
    v = {"records": len(records), "sites": sites, "exact": 0, "disagreements": [], "raised": {},
         "func_missing": 0, "func_spurious": 0, "type_missing": 0, "type_spurious": 0,
         "refusal_sites": 0,
         "undeclared_refusals": [n for n in refusals if n not in doc]}
    named_by_a_raise = set()
    for r in records:
        try:
            got_funcs, got_types = reader(r["src"], r["kind"])
        except SyntaxError as exc:
            v["raised"][r["id"]] = str(exc)
            v["refusal_sites"] += len(r["funcs"]) + len(r["types"])
            named_by_a_raise.update(n for n in refusals if n in str(exc))
            continue
        agrees = True
        for key, want, got in (("func", r["funcs"], got_funcs), ("type", r["types"], got_types)):
            wanted = Counter(tuple(x) for x in want)
            found = Counter(tuple(x) for x in got)
            missing, spurious = wanted - found, found - wanted
            v[key + "_missing"] += sum(missing.values())
            v[key + "_spurious"] += sum(spurious.values())
            if missing or spurious:
                agrees = False
                v["disagreements"].append((r["id"], key, sorted(missing.elements()),
                                           sorted(spurious.elements())))
        if agrees:
            v["exact"] += 1
    # A corpus with no sites would divide by zero AND hand every reader a free pass; the loader
    # refuses an empty corpus, and this is the same refusal expressed as a number.
    v["refusal_share"] = v["refusal_sites"] / sites if sites else 1.0
    v["unexercised_refusals"] = [n for n in refusals if n not in named_by_a_raise]
    v["clears_f1"] = not v["disagreements"]
    v["clears_f2"] = (v["refusal_share"] <= TS_FLOOR_REFUSAL_SHARE
                      and not v["unexercised_refusals"] and not v["undeclared_refusals"])
    v["clears_floor"] = v["clears_f1"] and v["clears_f2"]
    return v


#: The `PARSERS` id each TypeScript extension's reader is registered under. TOOL-aGradedDialect-3
#: S2 CHOSE these two names, so they are spelled here rather than guessed at: an earlier revision
#: read `KNOWN_EXTS` because the id did not exist yet, and a grader scanning `PARSERS` for a
#: TypeScript-looking id would arm on the wrong name or on none.
TS_PARSER_IDS = {"ts": "ts-tokens", "tsx": "tsx-tokens"}


def read_ts_readers():
    """`{kind: (pattern-set id, mode)}` for every TypeScript extension the kit SHIPS a reader for.

    Empty on a kit that ships neither, which is the state the conformance arm's SKIP announces and
    the state every kit predating TOOL-aGradedDialect-3 is in. It reads `PARSERS` rather than
    `KNOWN_EXTS` because those two answer different questions: `KNOWN_EXTS` is the DECLARATION and
    belongs to TOOL-aGradedDialect-4, and a floor that could only be measured after the declaration
    landed would be measured by the unit that spends the verdict rather than the one that earns it.

    THE MODE TOKEN IS `probe` AND THAT IS DELIBERATE. It cannot change the reading — the pattern-set
    id selects the reader, which is §8 F1's whole resolution — so scoring under the WEAKER token
    costs nothing and buys one thing: the conformance run cannot pass over a dispatch that only
    works for `parser`. Which token the reader has EARNED is `read_ts_mode`'s answer, below, and it
    is derived from the score rather than assumed by the call that produces it.
    """
    return {ext: (pid, "probe") for ext, pid in TS_PARSER_IDS.items() if pid in lex.PARSERS}


def read_ts_mode(verdict):
    """The coverage mode a reading of this corpus EARNS: `parser` at or above the floor, `probe`
    below it. TOOL-aGradedDialect-3 S5 and AC6.

    It reads the verdict and decides nothing else. The floor is TOOL-aGradedDialect-2's and lives in
    `check_ts_reading`; this is the one place the two-way mapping from a SCORE to a LABEL is
    written, so a `parser` label over a probe-grade reading is one function to falsify rather than a
    sentence somebody typed beside a number.
    """
    return "parser" if verdict["clears_floor"] else "probe"


def build_ts_reader(readers, sets=None):
    """A `reader(src, kind)` over `extract_text`, which is the call every graded reading goes
    through — so what this corpus scores is the same dispatch a real run of the kit takes.

    A `kind` with no declared reader is a REFUSAL naming it, never a KeyError. The caller filters
    the corpus to the declared kinds before scoring, so reaching this line means the two disagree,
    and a grader that dies on a traceback tells a reader a line number where it owed a verdict.
    """
    def read_defs(src, kind):
        if kind not in readers:
            raise SystemExit(f"lexicon selftest: asked to score a `{kind}` fixture, but the kit "
                             f"declares a reader only for {sorted(readers)}")
        pset, mode = readers[kind]
        funcs, types_, _imports = lex.extract_text(src, mode, pset, sets=sets)
        return funcs, types_
    return read_defs


TS_RECORDS = read_ts_fixtures()
TS_BY_SRC = {r["src"]: r for r in TS_RECORDS}

# ---- AC1: the corpus's own shape ----------------------------------------------------------------
# THE SHAPE ARMS RUN BEFORE THE SUMMARY LINE, and that ordering is a staged finding rather than
# taste: the summary reads `oracle` off every record, so a record short of one field killed the
# whole suite with a KeyError traceback naming a line — before the arm whose entire job is to say
# WHICH record is short of WHICH field had run. A suite that dies on the defect it exists to name
# reports a line number to a reader who needed a record id. The summary below also stops trusting
# the fields it summarises, for the same reason.
_lo, _hi = TS_CORPUS_BAND
check(f"AC1: the corpus holds {_lo}-{_hi} records", _lo <= len(TS_RECORDS) <= _hi,
      f"{len(TS_RECORDS)}")
check("AC1: every record carries all nine declared fields",
      not [r.get("id", "<no id>") for r in TS_RECORDS if any(f not in r for f in TS_FIELDS)],
      str([r.get("id", "<no id>") for r in TS_RECORDS if any(f not in r for f in TS_FIELDS)][:5]))
check("AC1: every `kind` is ts or tsx",
      not [r["id"] for r in TS_RECORDS if r["kind"] not in ("ts", "tsx")],
      str([r["id"] for r in TS_RECORDS if r["kind"] not in ("ts", "tsx")][:5]))
check("AC1: record ids are unique", len({r["id"] for r in TS_RECORDS}) == len(TS_RECORDS),
      str([i for i, n in Counter(r["id"] for r in TS_RECORDS).items() if n > 1][:5]))

# AND SO ARE THE EXCERPTS, which is a stronger claim than unique ids and a confirmed finding rather
# than a precaution. The type top-up drew `type Props = Record<string, unknown>;` from six separate
# test files, and those six copies filled six of the twenty type sites: a floor that exists to make
# F1's type half able to fail, three-tenths satisfied by one line any regex reads. Distinct ids do
# not catch it, because the ids differ. It is also what makes keying a reader on `src` sound, which
# the staged readers below do.
check("AC1: no two records carry the SAME excerpt, so the corpus grades what it says it grades",
      len({r["src"] for r in TS_RECORDS}) == len(TS_RECORDS),
      str([s[:60] for s, n in Counter(r["src"] for r in TS_RECORDS).items() if n > 1][:3]))
check("AC1: every record's provenance triple is complete, with a 40-hex blob",
      not [r["id"] for r in TS_RECORDS
           if not re.fullmatch(r"[0-9a-f]{40}", str(r.get("from", {}).get("blob", "")))
           or not r.get("from", {}).get("path") or not r.get("from", {}).get("lines")],
      str([r["id"] for r in TS_RECORDS
           if not re.fullmatch(r"[0-9a-f]{40}", str(r.get("from", {}).get("blob", "")))][:5]))

_ts_funcs = sum(len(r["funcs"]) for r in TS_RECORDS)
_ts_types = sum(len(r["types"]) for r in TS_RECORDS)
print(f"lexicon selftest — TypeScript conformance corpus: {len(TS_RECORDS)} record(s), "
      f"{_ts_funcs} function and {_ts_types} type definition(s), oracle "
      f"{sorted({r.get('oracle', '<missing>') for r in TS_RECORDS})}")

# THE HAND-EDITED-EXPECTATION ARM. A line an excerpt does not have is the shape an expectation takes
# when it is written rather than read off the oracle, and it is the cheapest of these to check.
_ts_overflow = [(r["id"], name, line) for r in TS_RECORDS
                for name, line in list(r["funcs"]) + list(r["types"])
                if not 1 <= line <= r["src"].count("\n")]
check("AC1: no expectation names a line its own excerpt does not have", not _ts_overflow,
      str(_ts_overflow[:5]))
# ...over a NON-EMPTY population of lines, or the arm above is true of a corpus with no expectations
# in it at all — which is the exact corpus this whole unit exists to refuse.
check("AC1: ...over a corpus that actually carries expectations", _ts_funcs + _ts_types > 0,
      f"{_ts_funcs} funcs, {_ts_types} types")
check("AC1: every record carries at least one definition, so no record grades nothing",
      not [r["id"] for r in TS_RECORDS if not r["funcs"] and not r["types"]],
      str([r["id"] for r in TS_RECORDS if not r["funcs"] and not r["types"]][:5]))

# ---- AC2: composition, derived from the records' own tags ---------------------------------------
_ts_census = Counter(c for r in TS_RECORDS for c in r["constructs"])
_ts_census["tsx"] = sum(1 for r in TS_RECORDS if r["kind"] == "tsx")
_ts_census["types"] = sum(1 for r in TS_RECORDS if r["types"])
print("lexicon selftest — corpus census: " +
      " · ".join(f"{k} {_ts_census[k]}/{TS_FIXTURE_MINIMA[k]}" for k in sorted(TS_FIXTURE_MINIMA)))
for _key, _floor in sorted(TS_FIXTURE_MINIMA.items()):
    check(f"AC2: the corpus carries at least {_floor} record(s) tagged {_key}",
          _ts_census[_key] >= _floor, f"{_ts_census[_key]}")

# ---- AC4: the floor constants are DECLARED, and well-formed --------------------------------------
check("AC4: the refusal budget is a share strictly between 0 and 1",
      isinstance(TS_FLOOR_REFUSAL_SHARE, float) and 0 < TS_FLOOR_REFUSAL_SHARE < 1,
      f"{TS_FLOOR_REFUSAL_SHARE!r}")
check("AC4: every composition floor is a positive integer",
      TS_FIXTURE_MINIMA and all(isinstance(v, int) and v > 0 for v in TS_FIXTURE_MINIMA.values()),
      f"{TS_FIXTURE_MINIMA}")

# ---- the runner's GREEN control, without which every red arm below proves nothing -----------------
# A perfect reader is the oracle's own answer keyed on the excerpt. Without it, "js-regex misses the
# floor" is satisfied by a runner that reds on everything, which is the arm-that-cannot-fail class
# the corpus exists one level down to refuse.
def read_oracle_answer(src, _kind):
    """The oracle's recorded reading of this excerpt. Refuses nothing."""
    r = TS_BY_SRC[src]
    return [tuple(x) for x in r["funcs"]], [tuple(x) for x in r["types"]]


_ts_perfect = check_ts_reading(TS_RECORDS, read_oracle_answer)
check("the runner is capable of GREEN: a reader returning the oracle's own answer clears the floor",
      _ts_perfect["clears_floor"], f"{_ts_perfect['disagreements'][:3]}")
check("...over every record, not a subset", _ts_perfect["exact"] == len(TS_RECORDS),
      f"{_ts_perfect['exact']} of {len(TS_RECORDS)}")

# ---- AC5: the failing case, observed on the day this lands ----------------------------------------
# The shipped `js-regex` set, pointed at the TypeScript corpus. This is the best an adopter can do
# today with no code change at all, and unit 1 measured it at 0.6% type recall over the whole tree.
_ts_js = check_ts_reading(TS_RECORDS, build_ts_reader({"ts": ("js-regex", "probe"),
                                                       "tsx": ("js-regex", "probe")}))
print(f"lexicon selftest — js-regex against the TypeScript corpus: {_ts_js['exact']} of "
      f"{_ts_js['records']} record(s) in exact agreement; functions short by "
      f"{_ts_js['func_missing']} of {_ts_funcs} (spurious {_ts_js['func_spurious']}); types short "
      f"by {_ts_js['type_missing']} of {_ts_types} (spurious {_ts_js['type_spurious']})")
check("AC5: the shipped js-regex set MISSES the floor over this corpus, so the runner can red",
      not _ts_js["clears_floor"], f"{_ts_js['exact']} of {_ts_js['records']} exact")
check("AC5: ...and it misses on TYPES, which is unit 1's sharpest measurement",
      _ts_js["type_missing"] > 0, f"{_ts_js['type_missing']}")
check("AC5: ...and on FUNCTIONS too, so the miss is not one predicate's",
      _ts_js["func_missing"] > 0, f"{_ts_js['func_missing']}")
for _id, _side, _missing, _spurious in _ts_js["disagreements"][:3]:
    print(f"    js-regex {_id} {_side}: missed {_missing} · spurious {_spurious}")

# ---- AC6: the refusal budget is COMPUTED and COMPARED, not merely readable -------------------------
# Four staged readers, because a declared ceiling nothing reads is a number rather than a budget —
# which is what F2 was until the spec's round-3 audit. Each stages one way a reader could spend
# budget it has not earned, and the green control above is what stops all four passing vacuously.
_ts_cheapest = min(TS_RECORDS, key=lambda r: len(r["funcs"]) + len(r["types"]))
_ts_cheapest_share = (len(_ts_cheapest["funcs"]) + len(_ts_cheapest["types"])) / _ts_perfect["sites"]
check("AC6: one refusal on the corpus's smallest record fits inside the budget, or the within-budget "
      "arm below could not be staged at all",
      _ts_cheapest_share <= TS_FLOOR_REFUSAL_SHARE,
      f"{_ts_cheapest_share:.4f} > {TS_FLOOR_REFUSAL_SHARE}")


def read_with_one_refusal(src, kind):
    """Perfect, except it refuses the computed key construct."""
    if src == _ts_cheapest["src"]:
        raise SyntaxError("computed key: refused, line 1")
    return read_oracle_answer(src, kind)


def read_with_total_refusal(src, _kind):
    """Refuses the computed key construct, everywhere."""
    raise SyntaxError("computed key: refused, line 1")


def read_with_undeclared_refusal(src, kind):
    """Perfect, except on one record, and its header declares no refusal at all."""
    if src == _ts_cheapest["src"]:
        raise SyntaxError("decorator: refused, line 1")
    return read_oracle_answer(src, kind)


def read_with_unexercised_refusal(src, kind):
    """Perfect, and its header declares a refusal for the overload signature construct."""
    return read_oracle_answer(src, kind)


_ts_one = check_ts_reading(TS_RECORDS, read_with_one_refusal, refusals=("computed key",))
print(f"lexicon selftest — refusal budget: one refusal costs "
      f"{_ts_one['refusal_share']:.4f} of {_ts_perfect['sites']} oracle definition site(s), "
      f"ceiling {TS_FLOOR_REFUSAL_SHARE}")
check("AC6 green: a declared refusal, demonstrated by a raise and inside the budget, clears the floor",
      _ts_one["clears_floor"], f"{_ts_one['refusal_share']} {_ts_one['unexercised_refusals']} "
                               f"{_ts_one['undeclared_refusals']}")

_ts_all = check_ts_reading(TS_RECORDS, read_with_total_refusal, refusals=("computed key",))
check("AC6 red: refusing the whole corpus BLOWS the budget rather than clearing F1 by refusing",
      not _ts_all["clears_floor"] and not _ts_all["clears_f2"],
      f"share {_ts_all['refusal_share']}")
check("AC6 red: ...and F1 alone would have been satisfied by it, which is why F2 exists",
      _ts_all["clears_f1"], f"{_ts_all['disagreements'][:2]}")

_ts_undecl = check_ts_reading(TS_RECORDS, read_with_undeclared_refusal, refusals=("decorator",))
check("AC6 red: a refusal the reader's own header does not name is refused",
      not _ts_undecl["clears_f2"] and _ts_undecl["undeclared_refusals"] == ["decorator"],
      f"{_ts_undecl['undeclared_refusals']}")

_ts_unex = check_ts_reading(TS_RECORDS, read_with_unexercised_refusal,
                            refusals=("overload signature",))
check("AC6 red: a refusal named in the header that NO fixture makes it raise on is refused",
      not _ts_unex["clears_f2"] and _ts_unex["unexercised_refusals"] == ["overload signature"],
      f"{_ts_unex['unexercised_refusals']}")

# THE ARM THAT PROVES THE CEILING IS READ, and it is here because staging the other two showed it was
# not. `nothing refused` against `everything refused` is separated just as well by a hard-coded
# comparison against zero as by the declared share: raising TS_FLOOR_REFUSAL_SHARE to 0.999 moved no
# verdict, because a total refusal is 1.0 and clears no ceiling under 1. A refusal JUST OVER the
# declared share is the only shape whose verdict depends on the number. Its population is derived
# from the corpus rather than picked, so it stays just-over as the corpus changes.
_ts_over = []
_ts_over_sites = 0
for _r in sorted(TS_RECORDS, key=lambda r: len(r["funcs"]) + len(r["types"])):
    if _ts_over_sites > TS_FLOOR_REFUSAL_SHARE * _ts_perfect["sites"]:
        break
    _ts_over.append(_r["src"])
    _ts_over_sites += len(_r["funcs"]) + len(_r["types"])
_ts_over = set(_ts_over)


def read_with_over_budget_refusal(src, kind):
    """Perfect, except it refuses the computed key construct on a few of the cheapest records."""
    if src in _ts_over:
        raise SyntaxError("computed key: refused, line 1")
    return read_oracle_answer(src, kind)


_ts_overv = check_ts_reading(TS_RECORDS, read_with_over_budget_refusal, refusals=("computed key",))
check("AC6 red: a declared, demonstrated refusal JUST OVER the budget is still refused — which is "
      "the arm whose verdict depends on TS_FLOOR_REFUSAL_SHARE's value",
      not _ts_overv["clears_floor"] and not _ts_overv["clears_f2"],
      f"share {_ts_overv['refusal_share']:.4f} ceiling {TS_FLOOR_REFUSAL_SHARE}")
check("AC6 red: ...and it is genuinely a NEAR-MISS rather than a total refusal in disguise",
      TS_FLOOR_REFUSAL_SHARE < _ts_overv["refusal_share"] < 4 * TS_FLOOR_REFUSAL_SHARE,
      f"{_ts_overv['refusal_share']:.4f}")
check("AC6 red: ...with F1 itself still clean, so the budget is the only thing refusing it",
      _ts_overv["clears_f1"], f"{_ts_overv['disagreements'][:2]}")

# ---- AC4: the conformance arm itself ---------------------------------------------------------------
_ts_readers = read_ts_readers()
if not _ts_readers:
    # A BARE `print`, and deliberately: `check` prints labels only for FAILURES, so a skip written as
    # `check(<label>, True)` reaches no output on a green run and is a comment wearing a check's
    # clothes. This file's other skip uses the same idiom for the same reason.
    print("lexicon selftest SKIPPED — the TypeScript conformance arm: this kit ships no TypeScript "
          "reader. `PARSERS` carries neither of `TS_PARSER_IDS`, so there is nothing to score and "
          "the FLOOR itself goes unexercised. One arm unexercised.")
else:
    # A PARTLY ARMED KIT IS A LEGAL OUTCOME, not an error and not a full run. `ts` and `tsx` take
    # two `PARSERS` ids and two lexer modes, so shipping one and not the other is a state this arm
    # has to survive rather than assume away. So the arm scores the
    # records it has a reader FOR and says out loud how many it did not — a floor cleared over half
    # the corpus is not a floor cleared, and the half has to be visible for anyone to know which it
    # was. Staged before this existed, the arm died on `KeyError: 'tsx'` instead.
    _ts_scored = [r for r in TS_RECORDS if r["kind"] in _ts_readers]
    _ts_dark = sorted({r["kind"] for r in TS_RECORDS} - set(_ts_readers))
    if _ts_dark:
        print(f"lexicon selftest — the TypeScript conformance arm is PARTLY armed: "
              f"{' '.join(_ts_dark)} declares no reader, so {len(TS_RECORDS) - len(_ts_scored)} of "
              f"{len(TS_RECORDS)} record(s) go UNSCORED and the floor below covers only the rest.")
    check("AC4: the declared TypeScript reader has a non-empty population to be graded on",
          bool(_ts_scored), f"declared {_ts_readers}, corpus kinds "
                            f"{sorted({r['kind'] for r in TS_RECORDS})}")
    if _ts_scored:
        _ts_verdict = check_ts_reading(_ts_scored, build_ts_reader(_ts_readers))
        print(f"lexicon selftest — declared TypeScript reader {_ts_readers}: "
              f"{_ts_verdict['exact']} of {_ts_verdict['records']} record(s) in exact agreement, "
              f"refusal share {_ts_verdict['refusal_share']:.4f}")
        for _id, _side, _missing, _spurious in _ts_verdict["disagreements"][:10]:
            print(f"    {_id} {_side}: missed {_missing} · spurious {_spurious}")
        check("AC4: the declared TypeScript reader clears the floor, or it may not call itself "
              "`parser`", _ts_verdict["clears_floor"],
              f"F1 {_ts_verdict['clears_f1']} F2 {_ts_verdict['clears_f2']} "
              f"share {_ts_verdict['refusal_share']:.4f}")

        # ---- TOOL-aGradedDialect-3 AC5: RECALL and PRECISION, per side, against the floor -------
        #
        # NO SCORE IS WRITTEN INTO THIS FILE. Both figures are DERIVED at observation time from the
        # records actually scored, and the floor they are compared against is F1 — EXACT agreement,
        # which is recall 1 and precision 1 on both sides. A percentage would need a threshold, and
        # any threshold under exact agreement cannot tell a complete reader from an incomplete one.
        # THE POPULATION IS THE RECORDS ACTUALLY COMPARED, never every record handed in. A record
        # the reader RAISED on was never compared, so its sites are in no `_missing` tally -- summing
        # over `_ts_scored` credited them as HITS. A reader refusing the whole corpus therefore
        # printed recall 1.0000 and precision 1.0000, which is F1 satisfied by finding nothing: the
        # `fixture-passes-by-finding-nothing` class inside the arm that prints the verdict. The
        # refusal budget is what grades the raised half, and it is F2's job, not this line's.
        _ts_compared = [r for r in _ts_scored if r["id"] not in _ts_verdict["raised"]]
        _ts_sides = {"func": sum(len(r["funcs"]) for r in _ts_compared),
                     "type": sum(len(r["types"]) for r in _ts_compared)}
        for _side, _want in sorted(_ts_sides.items()):
            _hit = _want - _ts_verdict[_side + "_missing"]
            _found = _hit + _ts_verdict[_side + "_spurious"]
            _recall = (_hit / _want) if _want else 0.0
            _precision = (_hit / _found) if _found else 0.0
            print(f"lexicon selftest — TypeScript {_side} recall {_hit}/{_want} "
                  f"({_recall:.4f}) · precision {_hit}/{_found} ({_precision:.4f}) · floor: EXACT "
                  f"agreement, so both are 1.0000 or the reading is below it")
            check(f"AC5: the {_side} side agrees EXACTLY with the oracle over a non-empty population",
                  _want > 0 and _hit == _want and _found == _want,
                  f"want {_want} hit {_hit} found {_found}")

        # A ZERO REFUSAL SHARE IS ONLY EVIDENCE IF SOMETHING ASSERTS IT. The corpus is CLEAN source
        # by construction, so the shipped reader should raise on none of it, and the five construct
        # refusals its header declares are silent scope limits that never raise at all -- they are
        # demonstrated by `test_ts_refusals`' own fixtures, which is where a raise can be staged.
        # So the honest corpus-side check is this one rather than a caller-supplied refusal list:
        # handing the six declared names to `check_ts_reading` would mark all six UNEXERCISED over a
        # clean population and demote a CORRECT reader from `parser` to `probe`.
        check("AC5: the shipped reader raises on NO record of the clean corpus, so its refusal "
              "share of zero is an observation rather than an assumption",
              not _ts_verdict["raised"],
              f"raised on {sorted(_ts_verdict['raised'])[:5]}")

        # THE DURABLE GATE FOR THE ANNOTATION-AS-NAME CLASS, not just its one instance. A class
        # property's type annotation used to be graded as the function name, so `void` and
        # `MouseEventHandler` entered the population as fabricated identifiers. A fixture catches
        # that instance; this catches anything that ever puts a type keyword in the graded set.
        _ts_kw = {"void", "string", "number", "boolean", "any", "unknown", "never", "object",
                  "symbol", "bigint", "undefined", "null", "this", "readonly", "public", "private",
                  "protected", "static", "abstract", "declare", "type", "interface", "enum"}
        _ts_phantoms = sorted({n for r in _ts_compared
                               for n, _ln in lex.extract_text(
                                   r["src"], "parser",
                                   "tsx-tokens" if r["kind"] == "tsx" else "ts-tokens")[0]
                               if n in _ts_kw})
        check("AC5: no extracted identifier is a TypeScript keyword or primitive type name, which "
              "is what an annotation graded as a name looks like from the grader's side",
              not _ts_phantoms, f"{_ts_phantoms}")


        # ---- THE SEMICOLON-FREE CLASS, gated over the whole corpus rather than per instance --------------
        #
        # Three of round 2's four entries needed semicolon-free source, and the frozen corpus carries NONE:
        # measured, 0 of 115 records lack a semicolon. So the corpus certified a reader that refused whole
        # files of ordinary `semi: false` TypeScript, twice. This arm strips every statement-terminating
        # semicolon from each record and asserts the reader does not RAISE on the result. It gates the CLASS
        # -- any future edit that makes the reader depend on a semicolon reds here -- and it costs one pass
        # over a corpus the suite has already loaded. The reviewer named it the highest-value left-shift of
        # the round and it is the reason these three did not need three separate structural gates.
        _TS_SEMI = re.compile(r";\s*$", re.M)
        _ts_asi_raised = []
        for _r in TS_RECORDS:
            _mode = TS_PARSER_IDS.get(_r["kind"])
            if _mode is None or _mode not in lex.PARSERS:
                continue
            try:
                lex.extract_text(_TS_SEMI.sub("", _r["src"]), "parser", _mode)
            except SyntaxError as _exc:
                _ts_asi_raised.append((_r["id"], str(_exc)))
        check("AC5: with every statement-terminating semicolon stripped, the reader RAISES on no record -- "
              "the semicolon-free class the corpus itself cannot exercise",
              not _ts_asi_raised, f"{_ts_asi_raised[:5]}")

        # ---- TOOL-aGradedDialect-3 AC6: the mode verdict, beside the number that decided it -----
        _ts_mode = read_ts_mode(_ts_verdict)
        print(f"lexicon selftest — TypeScript coverage mode EARNED: {_ts_mode} — "
              f"{_ts_verdict['exact']} of {_ts_verdict['records']} record(s) in exact agreement, "
              f"refusal share {_ts_verdict['refusal_share']:.4f} against the declared ceiling "
              f"{TS_FLOOR_REFUSAL_SHARE}. TOOL-aGradedDialect-4 spends this verdict; nothing here "
              f"declares it.")
        check("AC6: the printed mode is the one the SCORE earns, not the one the reader hopes for",
              _ts_mode == ("parser" if _ts_verdict["clears_floor"] else "probe"), _ts_mode)

# AC6's STAGED BREAK, and it sits outside the arm above because it must run whether or not a reader
# ships: the defect this whole build was framed around is a `parser` label over a probe-grade
# reading, and an arm that can only be exercised by a reader which already clears the floor could
# never observe it. `_ts_js` is the shipped `js-regex` set scored against this corpus — a genuinely
# below-floor reading — and `_ts_perfect` is the oracle's own answer.
check("AC6 red: a reading BELOW the floor earns `probe`, never `parser`",
      read_ts_mode(_ts_js) == "probe", f"{read_ts_mode(_ts_js)} over {_ts_js['exact']} exact")
check("AC6 green: ...and a reading at or above it earns `parser`, so the two are distinguishable",
      read_ts_mode(_ts_perfect) == "parser", f"{read_ts_mode(_ts_perfect)}")
check("AC6: ...and a refusal-blown reading earns `probe` too, so F2 reaches the label and not "
      "only F1", read_ts_mode(_ts_all) == "probe" and _ts_all["clears_f1"],
      f"{read_ts_mode(_ts_all)} clears_f1={_ts_all['clears_f1']}")


# ---- TOOL-dTotalRecall-13 S2: `read_defs_at`, the shared block's state reader --------------------
#
# ONE scratch repository whose `a.py` defines `f` at HEAD, `g` in the staged index and `h` in the
# working tree, so each state must read its OWN text, under its own blob id, the worktree's being
# git's own as `git hash-object` computes it. Then the two failure cases: a revision that does not
# exist answers `None`, never an empty tree, and a blob holding a syntax error maps its path to the
# EMPTY triple rather than dropping it, beside the same path parsing at HEAD so the empty triple is
# the parse error's and not the reader's. The staged break is the index read through the worktree
# branch, which reds the first arm with `h` where `g` stood.
with build_scratch_dir() as _td:
    _r = Path(_td)
    _git = lambda *a: subprocess.run(["git", "-c", "core.autocrlf=false", *a], cwd=_r,  # noqa: E731
                                     capture_output=True, text=True, encoding="utf-8")
    _git("init", "-q", "--template=")
    _git("config", "user.email", "selftest@example.invalid")
    _git("config", "user.name", "selftest")
    (_r / "a.py").write_text("def f():\n    return 1\n", encoding="utf-8", newline="\n")
    (_r / "bad.py").write_text("def ok():\n    pass\n", encoding="utf-8", newline="\n")
    _git("add", "-A")
    _git("commit", "-qm", "head")
    (_r / "a.py").write_text("def g():\n    return 2\n", encoding="utf-8", newline="\n")
    _git("add", "a.py")
    (_r / "a.py").write_text("def h():\n    return 3\n", encoding="utf-8", newline="\n")
    (_r / "bad.py").write_text("def (:\n", encoding="utf-8", newline="\n")
    _rd = {_st: lex.read_defs_at(_r, _st) for _st in ("HEAD", "index", "worktree")}
    _rd_names = {_st: [_n for _n, _ln in _got["a.py"][1][0]] if _got and "a.py" in _got else None
                 for _st, _got in _rd.items()}
    _rd_blobs = {_st: _got["a.py"][0] if _got and "a.py" in _got else None for _st, _got in _rd.items()}
    _rd_hash = _git("hash-object", "a.py").stdout.strip()
    _rd_missing = lex.read_defs_at(_r, "no-such-revision")
check("read_defs_at: HEAD, the staged index and the worktree each read their own text — f, g and h",
      _rd_names == {"HEAD": ["f"], "index": ["g"], "worktree": ["h"]}, str(_rd_names))
check("read_defs_at: ...each under its own blob id, the worktree's equal to `git hash-object`'s",
      len(set(_rd_blobs.values())) == 3 and _rd_blobs["worktree"] == _rd_hash, f"{_rd_blobs} {_rd_hash}")
check("read_defs_at: a revision that does not exist answers None, which is not an empty tree",
      _rd_missing is None, repr(_rd_missing))
check("read_defs_at: a blob holding a syntax error maps its path to the EMPTY triple, never a drop, "
      "where the same path parses at HEAD",
      bool(_rd["worktree"]) and _rd["worktree"].get("bad.py", (None, None))[1] == ([], [], [])
      and bool(_rd["HEAD"]) and [_n for _n, _ln in _rd["HEAD"]["bad.py"][1][0]] == ["ok"],
      f"{(_rd['worktree'] or {}).get('bad.py')} {(_rd['HEAD'] or {}).get('bad.py')}")


# ---- TOOL-dTotalRecall-43 S15, S36: the armed set's parity and the worktree's ids -----------------
#
# S15: the shared block's `BUILTIN_ARMED` mirrors `KNOWN_EXTS`, `js` the `js-regex` probe; the staged
# break arms `js` under `ts-tokens`. S36: under `core.autocrlf=true` with a CRLF checkout, each worktree
# id is `git hash-object <path>`'s, not the raw bytes' sha1; a tracked path deleted on disk is counted
# `missing`; a mode-120000 entry, checked out as its link text, is that text's blob.
_armed = sys.modules["extract_code"].BUILTIN_ARMED   # the block lexicon.py imports its reader from
check("BUILTIN_ARMED mirrors KNOWN_EXTS, js armed as the js-regex probe (dTR-43 S15)",
      _armed == lex.KNOWN_EXTS and _armed.get("js") == ("js-regex", "probe"), f"{_armed} {lex.KNOWN_EXTS}")
with build_scratch_dir() as _td:
    _r = Path(_td)
    _git = lambda *a, **k: subprocess.run(["git", *a], cwd=_r, capture_output=True, **k)  # noqa: E731
    _git("init", "-q", "--template=")
    for _k, _v in (("core.autocrlf", "true"), ("user.email", "selftest@example.invalid"), ("user.name", "selftest")):
        _git("config", _k, _v)
    (_r / "a.py").write_bytes(b"def f():\r\n    return 1\r\n")
    (_r / "gone.py").write_bytes(b"def g():\r\n    return 2\r\n")
    _git("add", "-A")
    _link = _git("hash-object", "-w", "--stdin", input=b"a.py").stdout.decode().strip()
    _git("update-index", "--add", "--cacheinfo", f"120000,{_link},link.py")
    _git("commit", "-qm", "head")
    (_r / "link.py").write_bytes(b"a.py")
    (_r / "gone.py").unlink()
    _missing = []
    _wt = lex.read_defs_at(_r, "worktree", missing=_missing) or {}
    _wt_hash = _git("hash-object", "a.py").stdout.decode().strip()
check("read_defs_at: under core.autocrlf=true a CRLF worktree file's id is `git hash-object`'s (dTR-43 S36)",
      _wt.get("a.py", (None,))[0] == _wt_hash and [_n for _n, _ln in _wt["a.py"][1][0]] == ["f"], f"{_wt} {_wt_hash}")
check("read_defs_at: a tracked path deleted on disk is counted missing, and a symlink reads as its link text's blob",
      _missing == ["gone.py"] and _wt.get("link.py", (None,))[0] == _link, f"{_missing} {_wt.get('link.py')} {_link}")


# ---- TOOL-aMendedFleet-3: `--merge-losses`, a merge that LOSES a definition a parent carried ------
#
# ONE fixture history, several resolutions of the same conflicting merge. The base defines `fa`,
# `fk` and `fz`; side A rewrites `fa`; side B rewrites `fa` too (the conflict), adds `fb` beside a
# same-named STUB in `t.sh`, and takes `fz` out. Each case checks side A out, merges B without
# committing, WRITES the resolution, and commits — so the resolution is the case, not git's choice.
# The stub is the rev-4 class: merge `01c22e155` lost `write_ask_views` while a suite stub of the
# same name stood in another file, and a check clearing by bare name passed it.
# TOOL-dSteadyBar-11: the `keep` merge carries two histories more. `later` takes `fb` out in a commit
# on top of it, and `again` then merges side B's branch once more, that branch still carrying `fb`. A
# definition taken out on purpose is no loss in either.
with build_scratch_dir() as _td:
    _r = Path(_td)
    _git = lambda *a: subprocess.run(["git", *a], cwd=_r, capture_output=True, text=True, encoding="utf-8")  # noqa: E731
    _git("init", "-q", "--template=", "-b", "main")
    _ml_conf = 'LANGS="sh:shell-tokens:parser conf::dark"\n'
    (_r / ".lexicon.conf").write_text(_ml_conf, encoding="utf-8", newline="\n")
    (_r / "a.sh").write_text("fa() { :; }\nfk() { :; }\nfz() { :; }\n", encoding="utf-8", newline="\n")
    _git("add", "-A")
    _git("commit", "-qm", "base")
    _git("checkout", "-q", "-b", "sideB")
    (_r / "a.sh").write_text("fa() { echo B; }\nfb() { :; }\nfk() { :; }\n", encoding="utf-8", newline="\n")
    (_r / "t.sh").write_text("fb() { echo stub; }\n", encoding="utf-8", newline="\n")
    _git("add", "-A")
    _git("commit", "-qm", "side B")
    _git("checkout", "-q", "-b", "sideA", "main")
    (_r / "a.sh").write_text("fa() { echo A; }\nfk() { :; }\nfz() { :; }\n", encoding="utf-8", newline="\n")
    _git("commit", "-qam", "side A")
    _ml_a = _git("rev-parse", "HEAD").stdout.strip()
    _ml_runs = {}
    for _case, _files, _msg in (
            ("lose", {"a.sh": "fa() { echo A; }\nfk() { :; }\n"}, "merge B, taking side A"),
            ("keep", {"a.sh": "fa() { echo A; }\nfb() { :; }\nfk() { :; }\n"}, "merge B, keeping both"),
            ("sup", {"a.sh": "fa() { echo A; }\nfk() { :; }\n"}, "merge B\n\nsuperseded: fb -> fa\n"),
            ("badsup", {"a.sh": "fa() { echo A; }\nfk() { :; }\n"}, "merge B\n\nsuperseded: fb -> nothere\n"),
            ("move", {"a.sh": "fb() { :; }\nfk() { :; }\n", "b.sh": "fa() { echo A; }\n"}, "merge B, moving fa"),
            ("both", {"a.sh": "fa() { echo A; }\nfb() { :; }\n"}, "merge B, taking out fk")):
        _git("checkout", "-q", "--detach", _ml_a)
        _git("merge", "--no-commit", "--no-ff", "sideB")
        for _rel, _body in _files.items():
            (_r / _rel).write_text(_body, encoding="utf-8", newline="\n")
        _git("add", "-A")
        _git("commit", "-qm", _msg)
        _ml_m = _git("rev-parse", "HEAD").stdout.strip()
        if _case == "lose":
            _ml_lose = _ml_m
            # The RESTORE: one commit on top of the losing merge, re-adding `fb` where it was.
            (_r / "a.sh").write_text("fa() { echo A; }\nfb() { :; }\nfk() { :; }\n", encoding="utf-8",
                                     newline="\n")
            _git("commit", "-qam", "restore fb")
            _ml_runs["restore"] = subprocess.run(
                [sys.executable, str(KIT / "lexicon.py"), "--merge-losses", f"{_ml_a}..HEAD"],
                cwd=_r, capture_output=True, text=True, encoding="utf-8")
        if _case == "keep":
            # `sideB2` leaves `sideB` where it is, because the later cases merge it.
            (_r / "a.sh").write_text("fa() { echo A; }\nfk() { :; }\n", encoding="utf-8", newline="\n")
            _git("commit", "-qam", "take fb out, on purpose")
            _ml_later = _git("rev-parse", "HEAD").stdout.strip()
            _git("checkout", "-q", "-b", "sideB2", "sideB")
            (_r / "c.sh").write_text("fc() { :; }\n", encoding="utf-8", newline="\n")
            _git("add", "-A")
            _git("commit", "-qm", "side B, one commit on")
            _git("checkout", "-q", "--detach", _ml_later)
            _git("merge", "-q", "--no-ff", "-m", "merge B again", "sideB2")
            _ml_moved = _ml_later != _ml_m   # a removal that did not commit would pass `later` for nothing
            for _ml_tag, _ml_tip in (("later", _ml_later), ("again", _git("rev-parse", "HEAD").stdout.strip())):
                _ml_runs[_ml_tag] = subprocess.run(
                    [sys.executable, str(KIT / "lexicon.py"), "--merge-losses", f"{_ml_a}..{_ml_tip}"],
                    cwd=_r, capture_output=True, text=True, encoding="utf-8")
        _ml_runs[_case] = subprocess.run(
            [sys.executable, str(KIT / "lexicon.py"), "--merge-losses", f"{_ml_a}..{_ml_m}"],
            cwd=_r, capture_output=True, text=True, encoding="utf-8")
    _o = {k: (v.returncode, v.stdout + v.stderr) for k, v in _ml_runs.items()}
    check("AMF3 AC3: a merge resolving to side A and losing side B's `fb` exits 1 naming the merge, the "
          "parent, the file and the name, though a same-named stub stands in another file",
          _o["lose"][0] == 1
          and f"merge-losses: LOSS {_ml_lose[:8]} parent 2: a.sh: fb" in _o["lose"][1].splitlines(),
          f"{_ml_lose} {_o['lose']}")
    check("AMF3 AC3/AC4: the same merge keeping both exits 0, and lacking `fz`, which side B took out "
          "since the base, is no loss", _o["keep"][0] == 0 and "losses=0" in _o["keep"][1], f"{_o['keep']}")
    check("dSteadyBar-11 AC2: `fb`, kept by the merge and taken out by a later commit, is no loss",
          _o["later"][0] == 0 and _ml_moved and "graded=1 " in _o["later"][1]
          and "losses=0 masked=0 restored=0" in _o["later"][1], f"{_ml_moved} {_o['later']}")
    check("dSteadyBar-11 AC3: side B's branch merged again after that commit, still carrying `fb`, is no loss",
          _o["again"][0] == 0 and "graded=2 " in _o["again"][1]
          and "losses=0 masked=0 restored=0" in _o["again"][1], f"{_o['again']}")
    check("AMF3 AC3: `superseded: fb -> fa` clears it and is counted",
          _o["sup"][0] == 0 and "superseded=1" in _o["sup"][1], f"{_o['sup']}")
    check("AMF3 AC3: `superseded: fb -> nothere` refuses, naming the successor",
          _o["badsup"][0] == 1 and "nothere" in _o["badsup"][1], f"{_o['badsup']}")
    check("AMF3 AC4: a commit re-adding `fb` after the losing merge clears it at the range tip, counted",
          _o["restore"][0] == 0 and "restored=1" in _o["restore"][1], f"{_o['restore']}")
    check("AMF3 AC4: a merge moving `fa` to a second file exits 0, counted as masked",
          _o["move"][0] == 0 and "masked=1" in _o["move"][1], f"{_o['move']}")
    check("AMF3 AC4: a merge taking out `fk`, which both parents carried from the base, exits 1",
          _o["both"][0] == 1 and "a.sh: fk" in _o["both"][1] and "parents 1 and 2" in _o["both"][1],
          f"{_o['both']}")
    check("AMF3 AC10: every run prints its summary line with its seconds",
          all("seconds=" in v[1] for v in _o.values()), f"{_o}")
    # AC5 — the reassuring zero of a reader that reads nothing is a DEAD PROBE, never a pass.
    (_r / ".lexicon.conf").write_text('LANGS="sh::dark conf::dark"\n', encoding="utf-8", newline="\n")
    _ml_dark = subprocess.run([sys.executable, str(KIT / "lexicon.py"), "--merge-losses", f"{_ml_a}..sideB"],
                              cwd=_r, capture_output=True, text=True, encoding="utf-8")
    _ml_dark2 = subprocess.run(
        [sys.executable, str(KIT / "lexicon.py"), "--merge-losses",
         f"{_ml_a}..{_git('rev-parse', 'HEAD').stdout.strip()}"],
        cwd=_r, capture_output=True, text=True, encoding="utf-8")
    check("AMF3 AC5: a declaration arming no language exits 2 and prints DEAD PROBE",
          _ml_dark2.returncode == 2 and "DEAD PROBE" in _ml_dark2.stdout,
          f"rc={_ml_dark2.returncode} {_ml_dark2.stdout}{_ml_dark2.stderr}")
    check("AMF3: a range holding no merge grades nothing and exits 0 without reading the declaration",
          _ml_dark.returncode == 0 and "graded=0" in _ml_dark.stdout,
          f"rc={_ml_dark.returncode} {_ml_dark.stdout}{_ml_dark.stderr}")


# ---- TOOL-dEarlyVerdict-6: `--staged`, the definitions a staged instrument ADDS over HEAD ----------
#
# One scratch history under BASE_CONF. An unborn HEAD first: a staged instrument holding an offender
# verb and a banned-suffix type is refused naming both, with their lines. Restaged with a declared
# verb it passes, one definition added. Then a committed instrument holding an offender: an edit to it
# adds nothing, and `git mv` of it adds nothing either, because a rename is graded against its source.
# Red on the base, where `--staged` is no mode and every run is the usage refusal, exit 2.
with build_scratch_dir() as _td:
    _r = Path(_td)
    _git = lambda *a: subprocess.run(["git", *a], cwd=_r, capture_output=True, text=True, encoding="utf-8")  # noqa: E731
    _git("init", "-q", "--template=", "-b", "main")
    (_r / ".lexicon.conf").write_text(BASE_CONF, encoding="utf-8", newline="\n")
    _sd = _r / "memory" / "builds" / "tX" / "build"
    _sd.mkdir(parents=True)
    _sp = "memory/builds/tX/build/zz-probe.py"

    def run_staged(*paths):
        got = subprocess.run([sys.executable, str(KIT / "lexicon.py"), "--staged", "--", *paths],
                             cwd=_r, capture_output=True, text=True, encoding="utf-8")
        return got.returncode, got.stdout + got.stderr

    (_r / _sp).write_text("x = 1\n\ndef frobnicate_rows(): pass\n\nclass RowManager: pass\n",
                          encoding="utf-8", newline="\n")
    _git("add", "-A")
    _st_new = run_staged(_sp)
    (_r / _sp).write_text("def load_rows(): pass\n", encoding="utf-8", newline="\n")
    _git("add", _sp)
    _st_ok = run_staged(_sp)
    _git("commit", "-qm", "base")
    _so = "memory/builds/tX/build/old.py"
    # Long enough that one appended comment keeps git's rename score far above its 50% floor.
    (_r / _so).write_text('"""an instrument kept at the bytes that ran"""\n\n\ndef frobnicate_a(rows):\n'
                          + "".join(f"    rows.append({_n})\n" for _n in range(12)) + "    return rows\n",
                          encoding="utf-8", newline="\n")
    _git("add", _so)
    _git("commit", "-qm", "an instrument as it ran")
    with open(_r / _so, "a", encoding="utf-8", newline="\n") as _fh:
        _fh.write("# an unrelated comment\n")
    _git("add", _so)
    _st_edit = run_staged(_so)
    _sm = "memory/builds/tX/build/moved.py"
    _git("mv", _so, _sm)
    _st_move = run_staged(_sm)
check("dEV6 AC1: a staged new instrument's offender verb and banned-suffix type are refused, each "
      "named with its line, over an unborn HEAD",
      _st_new[0] == 1 and f"{_sp}:3 · frobnicate_rows ·" in _st_new[1]
      and f"{_sp}:5 · RowManager ·" in _st_new[1] and "2 offender(s)" in _st_new[1], f"{_st_new}")
check("dEV6 AC2: restaged with a declared verb it exits 0, one definition added",
      _st_ok[0] == 0 and "1 definition(s) added · 0 offender(s)" in _st_ok[1], f"{_st_ok}")
# A ZERO THAT READ SOMETHING: a path the index read missed prints its own line beside the same zero
# summary, so each AC3 check also requires that no such line printed. The index read reaching the file
# is what makes the HEAD read live: had HEAD's `frobnicate_a` gone unread, it would read as added.
check("dEV6 AC3: an edit to a committed instrument holding an offender adds nothing and exits 0",
      _st_edit[0] == 0 and "0 definition(s) added · 0 offender(s)" in _st_edit[1]
      and "not in the index" not in _st_edit[1] and "not armed" not in _st_edit[1], f"{_st_edit}")
check("dEV6 AC3: the same instrument moved by `git mv` is graded against its source and exits 0",
      _st_move[0] == 0 and "0 definition(s) added · 0 offender(s)" in _st_move[1]
      and "not in the index" not in _st_move[1] and "not armed" not in _st_move[1], f"{_st_move}")


# ---- TOOL-aMendedFleet-6: the conf reader writes UTF-8 whatever the host's code page -----------
#
# `adopt-lexicon.sh` reads the glosses from `--print-rows` through a pipe. Outside Python's UTF-8
# mode a Windows pipe is the ANSI code page, so the em dash arrived as 0x97 and `lexicon wiring`
# redded on the hosted runner while passing on a node exporting PYTHONUTF8=1. The child runs with
# that mode OFF and PYTHONIOENCODING gone, and the arm reads BYTES: a text decode would hide the
# codec it grades. Where the redirected stdout is UTF-8 anyway, nothing here can red, so it says so.
_cx_env = {k: v for k, v in os.environ.items() if k != "PYTHONIOENCODING"}
_cx_env["PYTHONUTF8"] = "0"
_cx_probe = subprocess.run([sys.executable, "-c", "import sys; print(sys.stdout.encoding)"],
                           env=_cx_env, capture_output=True)
if _cx_probe.stdout.strip().lower().replace(b"-", b"") in (b"utf8", b"utf_8"):
    print("lexicon selftest SKIP — AMF6's codec arm: a redirected stdout with PYTHONUTF8=0 is "
          f"already {_cx_probe.stdout.strip().decode('ascii', 'replace')} on this host, so "
          "`lexicon_conf.py`'s UTF-8 reconfigure is UNEXERCISED here. One arm unexercised.")
else:
    with build_scratch_dir() as _td:
        _cx_conf = Path(_td) / ".lexicon.conf"
        _cx_conf.write_text(BASE_CONF, encoding="utf-8", newline="\n")
        _cx = subprocess.run([sys.executable, str(KIT / "lexicon_conf.py"), "--print-rows", str(_cx_conf)],
                             env=_cx_env, capture_output=True)
    _cx_97 = b"\x97" in _cx.stdout
    check("AMF6 AC3: `--print-rows` under the host code page writes the gloss's em dash as UTF-8, "
          "never the byte 0x97",
          _cx.returncode == 0 and b"\xe2\x80\x94" in _cx.stdout and not _cx_97,
          f"codec={_cx_probe.stdout.strip()!r} rc={_cx.returncode} has_0x97={_cx_97} "
          f"{_cx.stdout[:120]!r} {_cx.stderr[:200]!r}")


# ---- PLAY-dOrderedCharter-10 S7: `--tags` READS THE NAMESPACE WORDS FROM THE REGISTRY ---------------
# A kit copy beside a FIXTURE registry whose words are not the live one's: `kit` is no word here, so
# `layer.kit.x` passing and `practice.repo.x` refusing show the words came from the fixture, and the
# malformed `a.b` row reaching no word shows it was validated before use.
with build_scratch_dir() as _td:
    _tr = Path(_td)
    (_tr / ".git").mkdir()
    shutil.copytree(KIT, _tr / PFX / KIT_NAME, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (_tr / PFX / lex.PLAYBOOK_HOME).mkdir(parents=True, exist_ok=True)
    (_tr / PFX / lex.PLAYBOOK_HOME / "namespaces.toml").write_text(
        "".join(f'[[namespace]]\nns = "{w}"\n\n' for w in ("practice", "repo", "layer", "a.b")),
        encoding="utf-8", newline="\n")
    _tg = subprocess.run([sys.executable, str(_tr / PFX / KIT_NAME / "lexicon.py"), "--tags"],
                         input="practice.repo.x\nlayer.memory\nlayer.kit.x\nlayer.a.b\n",
                         capture_output=True, text=True, encoding="utf-8")
    _tgo = _tg.stdout + _tg.stderr
check("--tags refuses `practice.repo.x` by the namespace-word rule, passes `layer.memory`, and reads "
      "its words from the registry it resolves, a malformed row dropped",
      _tg.returncode == 1
      and "lexicon: tag practice.repo.x · first segment 'repo' is a namespace word" in _tgo
      and "4 graded, 1 refused" in _tgo and "tag layer.memory" not in _tgo and "tag layer.a.b" not in _tgo
      and f"{PFX}{lex.PLAYBOOK_HOME}/namespaces.toml" in _tgo, _tgo)


if FAILURES:
    print(f"lexicon selftest FAILED — {len(FAILURES)} of {PASSES + len(FAILURES)} arm(s):")
    for f in FAILURES:
        print(f"  - {f}")
    raise SystemExit(1)
print(f"lexicon selftest OK — {PASSES} arm(s)")
