#!/usr/bin/env python3
"""py_reads.py - what the bar otherwise never reads in a Python file (PLAY-dOrderedCharter-67).

    python <this kit>/py_reads.py                  # both arms: exit 0 green, 1 red, 2 refused
    python <this kit>/py_reads.py --names <file>   # the name arm over one file, `-` being stdin
    python <this kit>/py_reads.py --guards <leg>   # one leg's import closure and its gaps
    python <this kit>/py_reads.py --list-params    # the params arm's measured keys and counts, the seed
    python <this kit>/py_reads.py --prove-paths <leg>  # trace one unguarded leg and write its proof row
    python <this kit>/py_reads.py --paths-check    # which declared `reads.paths` sets are proven now
    python <this kit>/py_reads.py --selftest       # the plants, each arm's failing case included

THE PATH PROOF (TOOL-aLoweredFloor-7). An unguarded leg may declare `reads = { paths = [...] }`, and
the runner keys its verdict on those paths, in place of the whole tree, only while `paths-proof.txt`
beside this file carries the digest `derive_paths_digest` computes now. `--prove-paths` runs the leg
once under an audit hook and writes the row only when every read, listing and spawn falls inside the
declared set. WHAT THE TRACE DOES NOT SEE: a branch that run did not take, `os.stat` and
`os.path.exists`, a child that is not Python, an extension module's own reads, and a read set a
declared file's content selects.

THREE ARMS, one AST read each:

  guard  every leg of gate-legs.json with a non-empty `guard` whose argv runs a Python file: the
         entry's import closure, sibling kits reached through a literal `resolve_kit_dir` call
         included, reds a walked module its guard does not cover. A scoped bar skips such a leg, or
         reuses its green, after an edit to that module alone.
  name   every tracked `*.py` outside the memory root: reds a name loaded and bound nowhere in its
         module, which raises only when that line runs.
  params every tracked `*.py` outside the memory root: reds a parameter of a `def` that no name load
         in its body reads, nested bodies included, unless the shrink-only `unread-params` ledger keeps
         its `(path, function, parameter)` key, and reds a kept row no hit carries. `self`, `cls` and a
         parameter opening `_` are never hits (TOOL-dWitnessedBar-108 S7).

WHAT IT DOES NOT READ, printed on every run because a zero here reads as coverage to everyone who
did not write it. The guard arm: a leg whose head is not Python, a module reached through a
subprocess, a `python -c` body, a data file a suite reads, a kit named by a computed string, and a
`dynamic` row of the import walk. The name arm binds per MODULE, so a name bound in one function and
read in another passes, and so do a read before its binding, an attribute, a name in a string or an
`eval`, a Python script with no `.py` suffix, and every name of a file with a star import, which is
skipped and counted. The params arm: a lambda's parameter, and a parameter read only through
`locals()` or a string.

An unparsable file, an absent manifest, an empty population, and an absent `unread-params` home or
registration each exit 2 naming what could not be read, so a zero is never a reading of nothing. GOV-ONLY: this kit's descriptor withholds the file
from `govkit apply`, which is why it may import the memory-tree kit's walk and conf reader.
"""
import ast
import builtins
import contextlib
import datetime
import hashlib
import inspect
import io
import json
import os
import pathlib
import posixpath
import re
import shlex
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(os.path.abspath(__file__)).parent
# The declarative keys a row hash leaves out, the sibling's one tuple; with no sibling the whole row
# is hashed, the stricter reading, as the runner's manifest program reads it.
try:
    from held_halves import DECLARATIVE_LEG_KEYS
except ImportError:
    DECLARATIVE_LEG_KEYS = ()

# The sibling-kit resolver, INLINED byte-identically from the canonical copy named on its marker
# line and gated by the resolve-python self-test.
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


GUARDS_NOT_READ = ("py-reads: guards, not read · a module reached through a subprocess, a python -c body, "
                   "a data file a suite reads, a kit named by a computed string, a dynamic import")
NAMES_NOT_READ = ("py-reads: names, not read · a name bound in one function and read in another, a read "
                  "before its binding, an attribute, a name in a string or an eval, a Python script with "
                  "no .py suffix")
NAMES_LINE = "py-reads: names · {} files read, {} star imports skipped"
PARAMS_NOT_READ = "py-reads: params, not read · a lambda, a parameter read only through locals() or a string"
PARAMS_LINE = "py-reads: params · {} hits, {} kept rows, {} unlisted, {} stale"
PARAMS_POPULATION = "unread-params"  # the ledger population that keeps the params arm's tolerated hits
UNUSED_SLOTS = ("self", "cls")  # never a hit, with any parameter opening `_`: the corpus's unused-slot spelling


class Refused(Exception):
    """A refusal: one line, exit 2."""


def load_readers():
    """The memory-tree kit's import walk and conf reader, found from this install."""
    mt = resolve_kit_dir("memory-tree", "import_walk.py", HERE)
    if str(mt) not in sys.path:
        sys.path.insert(0, str(mt))
    import id_grammar  # noqa: PLC0415
    import import_walk  # noqa: PLC0415
    return id_grammar, import_walk


def scan_unbound_names(source):
    """-> the sorted names `source` loads and binds nowhere, or None for a star import, whose names
    cannot be known. Raises what `ast.parse` raises."""
    tree = ast.parse(source)
    bound = set()
    for x in ast.walk(tree):
        if isinstance(x, ast.ImportFrom) and any(al.name == "*" for al in x.names):
            return None
        if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            bound.add(x.name)
        if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            a = x.args
            bound.update(y.arg for y in a.posonlyargs + a.args + a.kwonlyargs + [z for z in (a.vararg, a.kwarg) if z])
        if isinstance(x, ast.Name) and isinstance(x.ctx, (ast.Store, ast.Del)):
            bound.add(x.id)
        if isinstance(x, (ast.Import, ast.ImportFrom)):
            bound.update((al.asname or al.name).split(".")[0] for al in x.names)
        if isinstance(x, ast.ExceptHandler) and x.name:
            bound.add(x.name)
        if isinstance(x, (ast.Global, ast.Nonlocal)):
            bound.update(x.names)
        if isinstance(x, (ast.MatchAs, ast.MatchStar)) and x.name:
            bound.add(x.name)
        if isinstance(x, ast.MatchMapping) and x.rest:
            bound.add(x.rest)
    known = bound | set(dir(builtins)) | {"__file__", "__name__", "__doc__"}
    return sorted({x.id for x in ast.walk(tree) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load)} - known)


def scan_unread_params(source):
    """-> `(function name, parameter)` for each positional, keyword-only, `*` or `**` parameter of each
    `def` that no `ast.Name` load in the function's body reads, nested bodies included, in walk order.
    `self`, `cls` and a parameter opening `_` are never hits. Raises what `ast.parse` raises."""
    hits = []
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        a = node.args
        params = [y.arg for y in a.posonlyargs + a.args + a.kwonlyargs + [z for z in (a.vararg, a.kwarg) if z]]
        loads = {x.id for stmt in node.body for x in ast.walk(stmt)
                 if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load)}
        hits += [(node.name, y) for y in params if y not in loads and y not in UNUSED_SLOTS and not y.startswith("_")]
    return hits


def scan_kit_homes(path):
    """-> every literal first argument of a `resolve_kit_dir` call in one parsed file."""
    tree = ast.parse(path.read_bytes().decode("utf-8"), filename=str(path))
    homes = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and node.args and isinstance(node.args[0], ast.Constant) \
                and isinstance(node.args[0].value, str):
            f = node.func
            if (f.id if isinstance(f, ast.Name) else getattr(f, "attr", "")) == "resolve_kit_dir":
                homes.add(node.args[0].value)
    return homes


def derive_closure(entry, tool_root, read):
    """-> the sorted files `entry` imports, itself included, by the search of one process: the
    importer's directory, then the entry's, then each kit a walked file resolves, since `sys.path`
    is one per process and a kit found late serves a file walked early. The walk repeats until no
    directory is added, and takes each file's names in sorted order, so one tree has one closure
    whatever the hash seed. `read` caches each file's scan across legs. A package directory is no
    `<name>.py`, so it is not walked either."""
    _, import_walk = load_readers()
    dirs = [entry.parent]
    while True:
        known, queue = len(dirs), [entry]
        seen = {entry}
        for path in queue:
            if path not in read:
                try:
                    rows = import_walk.scan_imports(str(path))
                    read[path] = ({n.split(".")[0] for n, _line, kind in rows if kind != "dynamic"},
                                  scan_kit_homes(path))
                except (OSError, UnicodeDecodeError, SyntaxError, ValueError) as e:
                    raise Refused(f"{path.as_posix()} does not parse, so its imports were not read: {e}") from e
            names, homes = read[path]
            dirs += [d for d in sorted(tool_root / h for h in homes) if d.is_dir() and d not in dirs]
            for name in sorted(names):
                hit = next((d / f"{name}.py" for d in (path.parent, *dirs) if (d / f"{name}.py").is_file()), None)
                if hit and hit not in seen:
                    seen.add(hit)
                    queue.append(hit)
        if len(dirs) == known:
            return sorted(seen)


def derive_guard_gaps(legs, tool_root):
    """-> `[(leg, closure, gaps)]`, root-relative, for each row with a non-empty `guard`, a Python
    `argv[0]` and a `.py` word in its argv. A guard path is covered exactly, or under a guard ending
    `/`, with `{prefix}` expanded. An entry no file holds is a refusal, never a closure of nothing."""
    from measure_legs import resolve_prefix_token  # noqa: PLC0415 - as `--prove-paths` reads it
    root, prefix = tool_root.parent, tool_root.name
    rows, read = [], {}
    for leg in legs:
        argv, guard = leg.get("argv") or [], [resolve_prefix_token(g, prefix) for g in leg.get("guard") or []]
        word = next((w for w in argv if w.endswith(".py")), None)
        if not (guard and word and argv[0].startswith("python")):
            continue
        entry = root / resolve_prefix_token(word, prefix)
        if not entry.is_file():
            raise Refused(f"leg {leg['name']!r} runs {entry.as_posix()}, which no file holds")
        closure = [p.relative_to(root).as_posix() for p in derive_closure(entry, tool_root, read)]
        gaps = [m for m in closure if not any(m == g or (g.endswith("/") and m.startswith(g)) for g in guard)]
        rows.append((leg["name"], closure, gaps))
    return rows


def read_tracked_sources(root, id_grammar):
    """-> `[(path, bytes)]` of the tracked `*.py` outside the memory root, sorted: the population the name
    arm and the params arm both read. An empty one is a refusal."""
    memory_root = id_grammar.load_conf(root).get("MEMORY_ROOT", "").strip().strip("/")
    if not memory_root:
        raise Refused(f"{id_grammar.CONF_NAME} declares no MEMORY_ROOT, so the population has no boundary")
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    p = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", "*.py"], capture_output=True,
                       text=True, encoding="utf-8", env=env, stdin=subprocess.DEVNULL)
    if p.returncode:
        raise Refused(f"git ls-files exited {p.returncode}, so the population is unknown: {p.stderr.strip()}")
    sources = [(rel, (root / rel).read_bytes()) for rel in sorted(
        r for r in p.stdout.split("\0") if r and not r.startswith(memory_root + "/")) if (root / rel).is_file()]
    if not sources:
        raise Refused(f"no tracked *.py outside {memory_root}/ under {root.as_posix()}: an empty population is not a pass")
    return sources


def scan_tracked_names(root, id_grammar):
    """-> `(hits, files read, star imports)` over the tracked `*.py` outside the memory root."""
    hits, read, stars = [], 0, 0
    for rel, data in read_tracked_sources(root, id_grammar):
        missing = read_unbound_names(rel, data)
        read += 1
        stars += missing is None
        hits += [(rel, name) for name in missing or []]
    return hits, read, stars


def measure_unread_params(root, id_grammar):
    """-> `{(path, function, parameter): hits}` of `scan_unread_params` over the name arm's population."""
    measured = {}
    for rel, data in read_tracked_sources(root, id_grammar):
        try:
            found = scan_unread_params(data.decode("utf-8"))
        except (SyntaxError, UnicodeDecodeError, ValueError) as e:
            raise Refused(f"{rel} does not parse, so its parameters were not read: {e}") from e
        for function, param in found:
            measured[(rel, function, param)] = measured.get((rel, function, param), 0) + 1
    return measured


def check_unread_params(root, measured):
    """-> `(findings, kept)`: `compare_counts` of `measured` against the `unread-params` ledger under its
    registration's direction, each finding `(finding, key, measured, kept)`, and the kept rows' counts by
    key. The registration is read through the ledger factory's `read_registrations` and the home through
    `read_ledger`; no registration, an absent home, a home whose first line is not its header and a
    malformed row are each a refusal."""
    import legacy_ledger  # noqa: PLC0415 - the ledger factory, on sys.path once load_readers ran
    try:
        regs = [r for r in legacy_ledger.read_registrations(root) if r.population == PARAMS_POPULATION]
    except ValueError as e:
        raise Refused(f"the [[ledger]] registrations do not read, so the params arm has no ledger: {e}") from e
    if len(regs) != 1:
        raise Refused(f"{len(regs)} [[ledger]] tables register {PARAMS_POPULATION}, not one, so the params arm has no ledger")
    reg = regs[0]
    if not (root / reg.home).is_file():
        raise Refused(f"{reg.home} is absent, so nothing is kept; seed it: python <memory-tree kit>/legacy_ledger.py "
                      f"seed --population {PARAMS_POPULATION}")
    bad = legacy_ledger.check_home_readable(root / reg.home, legacy_ledger.render_header(reg))
    if bad:
        raise Refused(f"{reg.home}: {bad}")
    rows, malformed = legacy_ledger.read_ledger(root, reg)
    if malformed:
        raise Refused(f"{reg.home}: {legacy_ledger.render_malformed(malformed[0])}")
    kept = {key: row[0] for key, row in rows.items()}
    return legacy_ledger.compare_counts(measured, kept, reg.direction), kept


def read_unbound_names(label, data):
    """`scan_unbound_names` over a file's bytes, a file it cannot read being a refusal."""
    try:
        return scan_unbound_names(data.decode("utf-8"))
    except (SyntaxError, UnicodeDecodeError, ValueError) as e:
        raise Refused(f"{label} does not parse, so its names were not read: {e}") from e


def read_legs(tool_root):
    """-> the manifest's rows; an absent or unreadable manifest is a refusal."""
    path = tool_root / "gate-legs.json"
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise Refused(f"{path.as_posix()} could not be read: {e}") from e


def print_gaps(rows):
    for leg, _closure, gaps in rows:
        for module in gaps:
            print(f"py-reads: RED guard · {leg} · {module} is imported and outside its guard")


def print_name_hits(hits):
    for path, name in hits:
        print(f"py-reads: RED name · {path} · {name} is read and never bound")


def run_both(tool_root):
    """The three arms over this tree, the closing lines last; the params arm runs after the name arm."""
    id_grammar, _ = load_readers()
    legs = read_legs(tool_root)
    rows = derive_guard_gaps(legs, tool_root)
    if not rows:
        raise Refused("no guarded leg runs a Python file: an empty population is not a pass")
    hits, read, stars = scan_tracked_names(tool_root.parent, id_grammar)
    measured = measure_unread_params(tool_root.parent, id_grammar)
    findings, kept = check_unread_params(tool_root.parent, measured)
    print_gaps(rows)
    print_name_hits(hits)
    for finding, (path, function, param), have, want in findings:
        print(f"py-reads: RED params · {path} · {function} · {param} · {finding} ({have or 0} measured, {want or 0} kept)")
    print(GUARDS_NOT_READ)
    print(NAMES_NOT_READ)
    print(PARAMS_NOT_READ)
    unread = sum(1 for leg in legs if leg.get("guard")) - len(rows)
    print(f"py-reads: guards · {len(rows)} suites walked, {unread} guarded legs of another head not read")
    print(NAMES_LINE.format(read, stars))
    print(PARAMS_LINE.format(sum(measured.values()), len(kept), sum(f[0] == "undeclared site" for f in findings),
                             sum(f[0] == "unmeasured row" for f in findings)))
    return 1 if hits or findings or any(gaps for _leg, _closure, gaps in rows) else 0


def run_list_params(tool_root):
    """`--list-params`: each measured key's fields and its count, TAB-joined, the `unread-params` seed."""
    id_grammar, _ = load_readers()
    for (path, function, param), count in sorted(measure_unread_params(tool_root.parent, id_grammar).items()):
        print(f"{path}\t{function}\t{param}\t{count}")
    return 0


def run_names(target):
    """`--names`: the name arm over one file, `-` being stdin."""
    data = sys.stdin.buffer.read() if target == "-" else pathlib.Path(target).read_bytes()
    missing = read_unbound_names(target, data)
    print_name_hits((target, name) for name in missing or [])
    print(NAMES_NOT_READ)
    print(NAMES_LINE.format(1, int(missing is None)))
    return 1 if missing else 0


def run_guards(leg, tool_root):
    """`--guards`: one leg's closure and its gaps; a leg the arm does not walk is a refusal."""
    rows = derive_guard_gaps([r for r in read_legs(tool_root) if r.get("name") == leg], tool_root)
    if not rows:
        raise Refused(f"{leg!r} is no guarded leg running a Python file, so nothing was walked")
    for module in rows[0][1]:
        print(f"py-reads: closure · {leg} · {module}")
    print_gaps(rows)
    return 1 if rows[0][2] else 0


# ---- THE PATH PROOF (TOOL-aLoweredFloor-7) ----------------------------------------------------------
PATHS_PROOF = "paths-proof.txt"
# Why a declared set is not used. Closed: the runner prints the word and a reader may match on it. The
# last three are the runner's own, which `read_path_proofs` never returns: an absent or raising
# module, a proven set holding a non-plain path, and a row carrying a guard. The selftest holds the
# runner's literals to this tuple.
PATHS_REASONS = ("no proof row", "proof stale", "no proof reader", "not plain", "guarded")
TRACE_ENV = "PY_READS_TRACE"
# The flags of `git rev-parse` that print a location and read no tracked content.
GIT_LOCATION_FLAGS = ("--show-toplevel", "--git-dir", "--git-common-dir", "--absolute-git-dir", "--show-prefix",
                      "--show-cdup", "--path-format=absolute", "--path-format=relative")
PYTHON_HEAD = re.compile(r"(python[0-9.]*|py)(\.exe)?")
# The `sitecustomize.py` a traced leg loads. One JSON line per process, appended at exit:
# {"pid": n, "rows": [[kind, value], ...]}. It does nothing when its output variable is unset.
TRACE_HOOK = r'''import atexit, json, os, sys
_OUT = os.environ.get("PY_READS_TRACE")
if _OUT:
    _CWD = os.getcwd()
    _ROWS = {}
    _OFF = []
    _LISTS = ("os.listdir", "os.scandir", "os.walk", "pathlib.Path.glob", "pathlib.Path.rglob")
    _ARGV_AT = {"subprocess.Popen": 1, "os.exec": 1, "os.posix_spawn": 1, "os.spawn": 2}

    def _path(p, base=None):
        if p is None:
            p = "."
        if isinstance(p, int):
            return os.getcwd()  # a listing through a descriptor: the directory is unknown, so the cwd
        return os.path.abspath(os.path.join(base or os.getcwd(), os.fsdecode(p)))

    def _write():
        _OFF.append(1)
        rows = list(_ROWS)
        _ROWS.clear()
        for m in list(sys.modules.values()):
            # The entry script has lost its `__file__` by the time an exit handler runs; its loader keeps the path.
            f = getattr(m, "__file__", None) or getattr(getattr(m, "__loader__", None), "path", None)
            if isinstance(f, str):
                rows.append(("module", os.path.abspath(os.path.join(_CWD, f))))
        with open(_OUT, "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"pid": os.getpid(), "rows": rows}) + "\n")
        _OFF.pop()

    def _hook(event, args):
        if _OFF:
            return
        if event == "open":
            path, mode, flags = (tuple(args) + (None, None, None))[:3]
            reads = ("r" in mode or "+" in mode) if isinstance(mode, str) else (int(flags or 0) & 3) != os.O_WRONLY
            if reads and not isinstance(path, int):
                _ROWS[("read", _path(path))] = 1
        elif event in _LISTS:
            _ROWS[("list", _path(args[0] if args else None))] = 1
        elif event == "glob.glob/2":
            pat = os.fsdecode(args[0])
            cut = min([pat.index(c) for c in "*?[" if c in pat] or [len(pat)])
            _ROWS[("list", _path(os.path.dirname(pat[:cut]) or ".", args[2] and os.fsdecode(args[2])))] = 1
        elif event in _ARGV_AT:
            argv = args[_ARGV_AT[event]]
            argv = argv if isinstance(argv, str) else [os.fsdecode(a) for a in argv]
            exe = args[0] if event == "subprocess.Popen" else None
            cwd = args[2] if event == "subprocess.Popen" else None
            _ROWS[("spawn", json.dumps({"argv": argv, "exe": exe and os.fsdecode(exe), "cwd": _path(cwd)}))] = 1
            if event == "os.exec":
                _write()  # the image is replaced, so no exit handler of this process runs
        elif event in ("os.fork", "os.forkpty"):
            # The parent raised it and writes the row, so a child leaving through os._exit cannot lose it.
            _ROWS[("spawn", json.dumps({"argv": [event], "exe": None, "cwd": os.getcwd()}))] = 1
        elif event in ("os.system", "os.startfile"):
            _ROWS[("spawn", json.dumps({"argv": [event, os.fsdecode(args[0])], "exe": None, "cwd": os.getcwd()}))] = 1

    sys.addaudithook(_hook)
    atexit.register(_write)
'''


def render_trace_hook():
    """-> the text of the `sitecustomize.py` a traced leg loads: an audit hook recording each read,
    listing and spawn, and an exit handler appending the process's rows and its loaded modules to the
    file `PY_READS_TRACE` names. A Python child inherits the environment, so it writes its own block."""
    return TRACE_HOOK


def derive_spawn_words(argv):
    """-> a recorded spawn's words. Windows hands the hook one command line, split here on its quotes."""
    if isinstance(argv, str):
        try:
            argv = [w[1:-1] if len(w) > 1 and w[0] == w[-1] == '"' else w for w in shlex.split(argv, posix=False)]
        except ValueError:
            argv = [argv]
    return [str(w) for w in argv]


def derive_rel(path, base):
    """-> `path` relative to `base` after `os.path.realpath` of both, `.` being `base` itself, or None
    outside it or on another drive."""
    try:
        rel = os.path.relpath(os.path.realpath(path), os.path.realpath(base)).replace(os.sep, "/")
    except ValueError:  # another drive
        return None
    return None if rel == ".." or rel.startswith("../") else rel


def derive_trace_rows(blocks, root, git_dirs, admitted):
    """-> `(rows, code, gaps)` from the trace blocks (TOOL-aLoweredFloor-9): `rows` in the shape
    `scan_trace_gaps` reads, `code` the root-relative modules loaded inside the root, and `gaps` the
    `read` gaps of what no key can see. A `read` or `list` row takes the first rule that holds:

      under an entry of `git_dirs`, in order   gap `read`, the path relative to that entry
      inside `root`                            a row, root-relative
      under or equal to an entry of `admitted` dropped
      otherwise                                gap `read`, the absolute real path

    The git-dir rule comes first because a main checkout's git dir is inside the root and a fixture's
    is under the temp directory, so a linked worktree and the main checkout print the same gap."""
    rows, code, gaps = [], set(), []
    for kind, value in (r for b in blocks for r in b.get("rows") or []):
        if kind == "spawn":
            said = json.loads(value)
            words = derive_spawn_words(said["argv"])
            if said.get("exe") and words:
                words[0] = said["exe"]
            # A word naming a path inside the root reads root-relative, so `git -C <the root>` is `-C .`.
            words = [derive_rel(w, root) or w if os.path.isabs(w) else w for w in words]
            rows.append((kind, (words, derive_rel(said["cwd"], root))))
            continue
        rel = derive_rel(value, root)
        if kind == "module":
            if rel is not None:
                code.add(rel)
            continue
        in_git = next((r for r in (derive_rel(value, d) for d in git_dirs) if r is not None), None)
        if in_git is not None:
            gaps.append(("read", in_git))
        elif rel is not None:
            rows.append((kind, rel))
        elif not any(derive_rel(value, a) is not None for a in admitted):
            gaps.append(("read", os.path.realpath(value)))
    return rows, code, list(dict.fromkeys(gaps))


def check_git_admitted(words, where, declared):
    """True where a `git` spawn is one of the two admitted forms, the set being closed: `rev-parse`
    carrying only flags that print a location, or `ls-files` carrying `--` and only plain pathspecs
    the declared set covers. `where` is the root-relative directory it runs in, None outside the root;
    a leading `-C <dir>` moves it and a `-c <key=value>` is passed over."""
    at, i = where, 1
    while i + 1 < len(words) and words[i] in ("-C", "-c"):
        if words[i] == "-C" and at is not None:
            at = posixpath.normpath(posixpath.join(at, words[i + 1].replace("\\", "/")))
        i += 2
    sub, rest = (words[i], words[i + 1:]) if i < len(words) else ("", [])
    if sub == "rev-parse":
        return bool(rest) and all(w in GIT_LOCATION_FLAGS for w in rest)
    if sub != "ls-files" or "--" not in rest or at is None or at.startswith(("..", "/")):
        return False
    cut = rest.index("--")
    specs = [posixpath.normpath(posixpath.join(at, s.replace("\\", "/"))) for s in rest[cut + 1:]]
    plain = all(s and not s.startswith(":") and not any(c in s for c in "*?[") for s in rest[cut + 1:])
    return (all(w.startswith("-") for w in rest[:cut]) and bool(specs) and plain
            and all(s in declared or any((s + "/").startswith(d) for d in declared if d.endswith("/")) for s in specs))


def scan_trace_gaps(rows, declared, blocks, tracked):
    """-> `[(kind, detail)]`, one gap per traced row outside the declared set, the kinds closed:

      read            a `read` path that is no declared file and under no declared directory
      list            a `list` directory that is no declared directory and under none
      spawn           a `spawn` that is neither a Python interpreter nor an admitted git form
      untraced child  more Python spawns than child blocks
      dead path       a declared path no `read` or `list` row falls under, or no tracked file matches

    `rows` are `(kind, value)`: a root-relative path for `read` and `list`, and `(words, where)` for
    `spawn`. `declared` holds files and directories ending `/`, `blocks` is the count of trace blocks,
    the leg's own included, and `tracked` the tracked files the declared set matches."""
    dirs = [d for d in declared if d.endswith("/")]
    gaps, pythons, live = [], 0, set()
    for kind, value in rows:
        if kind == "read":
            hit = value if value in declared else next((d for d in dirs if value.startswith(d)), None)
        elif kind == "list":
            hit = next((d for d in dirs if (value + "/").startswith(d)), None)
        elif kind == "spawn":
            words, where = value
            head = posixpath.basename((words[0] if words else "").replace("\\", "/")).lower()
            if PYTHON_HEAD.fullmatch(head):
                pythons += 1
            elif not (head in ("git", "git.exe") and check_git_admitted(words, where, declared)):
                gaps.append(("spawn", " ".join(words)))
            continue
        else:
            continue
        if hit is None:
            gaps.append((kind, value))
        else:
            live.add(hit)
    if pythons > blocks - 1:
        gaps.append(("untraced child", f"{pythons} Python spawns and {blocks - 1} child blocks"))
    for d in declared:
        if d not in live:
            gaps.append(("dead path", f"{d} · no read or listing falls under it"))
        elif not any(t == d or (d.endswith("/") and t.startswith(d)) for t in tracked):
            gaps.append(("dead path", f"{d} · no tracked file matches it"))
    return gaps


def derive_paths_digest(row, code, root):
    """-> the digest a proof row must carry for `row`'s set to read proven, or None when a code file
    does not read. SHA-1 of a JSON object with sorted keys: `row`, the manifest row less
    DECLARATIVE_LEG_KEYS, and `code`, each root-relative code file beside the SHA-1 of its bytes with
    every CRLF folded to LF. So a moved argv, `reads` or traced module stales the proof, and a
    reworded `purpose` does not."""
    files = []
    for rel in code:
        try:
            data = pathlib.Path(root, rel).read_bytes()
        except OSError:
            return None
        files.append([rel, hashlib.sha1(data.replace(b"\r\n", b"\n")).hexdigest()])
    body = {"row": {k: v for k, v in row.items() if k not in DECLARATIVE_LEG_KEYS}, "code": files}
    return hashlib.sha1(json.dumps(body, sort_keys=True).encode()).hexdigest()


def read_paths_record(home=HERE):
    """-> the proof record, `{leg: its TAB fields}`; `{}` when the file is absent or unreadable. A
    line of fewer than three fields is no row."""
    try:
        text = (pathlib.Path(home) / PATHS_PROOF).read_bytes().decode("utf-8")
    except (OSError, ValueError):
        return {}
    rows = (line.split("\t") for line in text.splitlines() if line.strip() and not line.startswith("#"))
    return {f[0]: f for f in rows if len(f) >= 3}


def write_paths_record(rows, home=HERE):
    """The proof record, rewritten whole: its header, then one TAB row per proven leg, sorted by leg."""
    lines = ["# paths-proof.txt — the `reads.paths` sets a traced run has proven. TOOL-aLoweredFloor-7.",
             "#",
             "# GENERATED by `GOV_NODE=<tag> python <prefix>/run-gates/py_reads.py --prove-paths <leg>`.",
             "# Do not hand-edit: a row is fresh only while its digest is the one `derive_paths_digest`",
             "# computes now, and the runner keys a leg on its declared paths only while its row is fresh.",
             "#",
             "# leg TAB digest TAB code files TAB reads counted TAB node TAB date"]
    lines += ["\t".join(rows[k]) for k in sorted(rows)]
    (pathlib.Path(home) / PATHS_PROOF).write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def read_path_proofs(legs, root, home=HERE):
    """-> `{leg: (True, "") | (False, a word of PATHS_REASONS)}` for every row carrying a `paths` list
    under `reads`: the ONE reading of which declared sets are proven now. A set is proven when its row
    of the proof record carries the digest `derive_paths_digest` computes over `root` now. Raises
    nothing on a missing or malformed record: every leg then reads `no proof row`."""
    record = read_paths_record(home)
    out = {}
    for leg in legs:
        rd = leg.get("reads") if isinstance(leg, dict) else None
        if not (isinstance(rd, dict) and isinstance(rd.get("paths"), list)):
            continue
        fields = record.get(leg.get("name"))
        if fields is None:
            out[leg.get("name")] = (False, "no proof row")
        elif derive_paths_digest(leg, [c for c in fields[2].split(",") if c], root) != fields[1]:
            out[leg.get("name")] = (False, "proof stale")
        else:
            out[leg.get("name")] = (True, "")
    return out


def check_path_rows(tool_root):
    """`--paths-check`: one line per row carrying a `paths` list, proven or unproven and why. It reads
    the working tree's bytes, so an uncommitted edit to a traced module reads stale."""
    legs = read_legs(tool_root)
    if not isinstance(legs, list):
        raise Refused(f"{(tool_root / 'gate-legs.json').as_posix()} is not a list of rows")
    for leg, (proven, why) in read_path_proofs(legs, tool_root.parent).items():
        print(f"paths: {leg} · proven" if proven else f"paths: {leg} · unproven · {why}")
    return 0


def run_prove_paths(leg, tool_root):
    """`--prove-paths <leg>`: the leg run once under the trace hook, from the repository root and
    bounded by its row's `ceiling`, and its proof row written only when it exited 0 and
    `scan_trace_gaps` found nothing outside the declared set; any gap removes the row, exit 1.

    A Refusal, nothing written, when the row is absent, carries a `guard`, has a first argv word
    that is not `python` or `python3`, when `GOV_NODE` is unset, when the manifest differs from HEAD,
    when git cannot name the git dir and the common git dir, or when the run wrote no trace block. A
    leg with no `paths` yet runs against an empty set, so every read is a gap and the `observed` lines
    are the set an author declares from. The leg and the git calls run with every `GATE_*` and `GIT_*`
    name dropped, and `derive_trace_rows` grades a read outside the root or under a git dir."""
    from measure_legs import derive_leg_argv, resolve_prefix_token  # noqa: PLC0415 - the runner's argv rule
    root, prefix = tool_root.parent, tool_root.name
    manifest = tool_root / "gate-legs.json"
    row = next((r for r in read_legs(tool_root) if isinstance(r, dict) and r.get("name") == leg), None)
    if row is None:
        raise Refused(f"{leg!r} is no row of {manifest.as_posix()}")
    if row.get("guard"):
        raise Refused(f"{leg!r} carries a guard, and a guarded leg is keyed on its guard")
    argv = row.get("argv")
    if not (isinstance(argv, list) and argv and argv[0] in ("python", "python3")):
        raise Refused(f"{leg!r} does not start a Python interpreter, and the trace reads Python processes only")
    node = os.environ.get("GOV_NODE")
    if not node:
        raise Refused("--prove-paths needs GOV_NODE set to the node the proof runs on; it is unset")
    # ONE environment no `GATE_*` or `GIT_*` name retargets, for the git calls and the traced leg alike.
    clean = {k: v for k, v in os.environ.items() if not k.startswith(("GATE_", "GIT_"))}

    def read_git(*args):
        return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, encoding="utf-8",
                              env=clean, stdin=subprocess.DEVNULL)

    dirty, known = read_git("status", "--porcelain", "--", str(manifest)), read_git(
        "ls-files", "--error-unmatch", "--", str(manifest))
    if dirty.returncode or dirty.stdout.strip() or known.returncode:
        raise Refused(f"{manifest.as_posix()} differs from HEAD, and a proof pins the committed row: commit first")
    where = read_git("rev-parse", "--git-dir", "--git-common-dir")
    lines = where.stdout.splitlines()
    if where.returncode or len(lines) != 2:
        raise Refused(f"git rev-parse --git-dir --git-common-dir exited {where.returncode} with {len(lines)} lines, "
                      "so a read of the git dir could not be seen")
    git_dirs = [os.path.join(root, x) for x in lines]  # the git dir first; an absolute line stays itself
    rd = row.get("reads")
    paths = rd.get("paths") if isinstance(rd, dict) else None
    declared = [resolve_prefix_token(p, prefix) for p in paths] if isinstance(paths, list) else []
    bound = row.get("ceiling")
    bound = bound if isinstance(bound, int) and not isinstance(bound, bool) and bound > 0 else None
    tmp = tempfile.mkdtemp(prefix="ppx")
    try:
        pathlib.Path(tmp, "sitecustomize.py").write_bytes(render_trace_hook().encode("utf-8"))
        trace = os.path.join(tmp, "trace")
        env = dict(clean, PYTHONDONTWRITEBYTECODE="1", **{TRACE_ENV: trace})
        env["PYTHONPATH"] = os.pathsep.join(x for x in (tmp, clean.get("PYTHONPATH")) if x)
        try:
            rc = subprocess.run(derive_leg_argv(row, prefix, sys.executable), cwd=str(root), env=env,
                                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                timeout=bound).returncode
        except subprocess.TimeoutExpired:
            rc = 124
        try:
            blocks = [json.loads(ln) for ln in pathlib.Path(trace).read_bytes().decode("utf-8").splitlines() if ln]
        except (OSError, ValueError):
            blocks = []
    finally:
        remove_tree(tmp)
    if not blocks:
        raise Refused(f"{leg!r} wrote no trace block (exit {rc}), so nothing it read was seen")
    # The null device holds no bytes, and a `subprocess` call with DEVNULL opens it.
    admitted = (sys.prefix, sys.base_prefix, tempfile.gettempdir(), os.devnull)
    rows, code, unseen = derive_trace_rows(blocks, root, git_dirs, admitted)
    tracked = read_git("--literal-pathspecs", "ls-files", "-z", "--", *declared).stdout.split("\0") if declared else []
    gaps = unseen + scan_trace_gaps(rows, declared, len(blocks), tracked)
    record = read_paths_record()
    reads = sorted({v for k, v in rows if k == "read"})
    lists = sorted({v.rstrip("/") + "/" for k, v in rows if k == "list"})
    digest = derive_paths_digest(row, sorted(code), root)
    if not gaps and rc == 0 and digest is not None:
        today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
        record[leg] = [leg, digest, ",".join(sorted(code)), str(len(reads)), node, today]
        write_paths_record(record)
        print(f"prove-paths: PROVEN {leg} · {len(reads)} reads, {len(declared)} paths")
        return 0
    if record.pop(leg, None) is not None:
        write_paths_record(record)
    why = f"the leg exited {rc}" if rc else f"{len(gaps)} gap(s)" if gaps else "a traced module does not read"
    print(f"prove-paths: UNPROVEN {leg} · {why}")
    for kind, detail in gaps:
        print(f"prove-paths: gap · {kind} · {detail}")
    for path in reads + lists:
        print(f"prove-paths: observed · {path}")
    return 1


def run_selftest():
    """The plants, each in a scratch tool root: every arm's failing case beside its passing one."""
    failed, ran = [], []

    def check(label, got, want):
        ran.append(label)
        if got != want:
            failed.append(f"{label}: got {got!r}, want {want!r}")

    def run_quietly(*argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            return main(list(argv)), out.getvalue()

    check("an undefined name reds", scan_unbound_names("print(planted)\n"), ["planted"])
    check("the same name defined is green", scan_unbound_names("planted = 1\nprint(planted)\n"), [])
    check("an unread parameter is a hit", scan_unread_params("def f(planted):\n    return 1\n"), [("f", "planted")])
    check("the same parameter read is none", scan_unread_params("def f(planted):\n    return planted\n"), [])
    check("a parameter opening _ is none", scan_unread_params("def f(_planted):\n    return 1\n"), [])
    check("a parameter read only in a nested function is none",
          scan_unread_params("def f(planted):\n    def g():\n        return planted\n    return g\n"), [])
    # TOOL-aLoweredFloor-7 AC2: one plant per gap kind of `scan_trace_gaps`, beside a traced run with none.
    held = [("read", "fx/reader.py"), ("read", "gp/f"), ("list", "gp"), ("spawn", (["python3", "fx/child.py"], ".")),
            ("spawn", (["git", "rev-parse", "--show-toplevel"], ".")),
            ("spawn", (["git", "-C", ".", "ls-files", "-z", "--", "gp/"], "."))]
    declared, tracked = ["fx/", "gp/"], ["fx/reader.py", "gp/f"]

    def scan_kinds(*more, paths=declared, blocks=2):
        return sorted({kind for kind, _detail in scan_trace_gaps(held + list(more), paths, blocks, tracked)})

    check("a traced run inside its declared set has no gap", scan_kinds(), [])
    check("a read outside the declared set is a gap", scan_kinds(("read", "other/b")), ["read"])
    check("a listing of the root is a gap", scan_kinds(("list", ".")), ["list"])
    check("a spawn of bash is a gap", scan_kinds(("spawn", (["bash", "x.sh"], "."))), ["spawn"])
    check("git ls-files with no pathspec is a gap", scan_kinds(("spawn", (["git", "ls-files"], "."))), ["spawn"])
    check("git ls-files over a wildcard pathspec is a gap",
          scan_kinds(("spawn", (["git", "ls-files", "--", "*.py"], "."))), ["spawn"])
    check("git rev-parse of a revision is a gap", scan_kinds(("spawn", (["git", "rev-parse", "HEAD"], "."))), ["spawn"])
    check("a Python spawn with no block of its own is an untraced child", scan_kinds(blocks=1), ["untraced child"])
    check("a declared path nothing reads is a dead path", scan_kinds(paths=declared + ["unused/"]), ["dead path"])
    check("a declared path no tracked file matches is a dead path",
          scan_kinds(("read", "new/x"), paths=declared + ["new/"]), ["dead path"])
    check("a Windows command line splits on its quotes",
          derive_spawn_words('"C:\\Program Files\\Git\\git.exe" ls-files -- "a b"'),
          ["C:\\Program Files\\Git\\git.exe", "ls-files", "--", "a b"])
    with tempfile.TemporaryDirectory() as tmp:
        tools = pathlib.Path(tmp) / HERE.parent.name  # the scratch tool root carries this install's name
        for rel, text in (("kit-a/suite.py", "import helper\n"), ("kit-a/helper.py", "x = 1\n"),
                          ("kit-a/reach.py", 'resolve_kit_dir("kit-b", "mod.py", ".")\nimport mod\n'),
                          ("kit-b/mod.py", "x = 1\n"), ("star.py", "from helper import *\nprint(planted)\n"),
                          ("broken.py", "def (\n")):
            (tools / rel).parent.mkdir(parents=True, exist_ok=True)
            (tools / rel).write_text(text, encoding="utf-8")

        def derive_gaps(entry, *guard):
            leg = {"name": "fx", "argv": ["python", "{prefix}/" + entry], "guard": list(guard)}
            return derive_guard_gaps([leg], tools)[0][2]

        rc, out = run_quietly("--names", str(tools / "star.py"))
        check("a star import reds nothing", rc, 0)
        check("a star import counts", "1 star imports skipped" in out, True)
        check("a suite import outside its guard reds", derive_gaps("kit-a/suite.py", "{prefix}/kit-a/suite.py"),
              [f"{HERE.parent.name}/kit-a/helper.py"])
        check("the same path in its guard is green",
              derive_gaps("kit-a/suite.py", "{prefix}/kit-a/suite.py", "{prefix}/kit-a/helper.py"), [])
        check("a sibling kit reached by a literal resolve reds", derive_gaps("kit-a/reach.py", "{prefix}/kit-a/"),
              [f"{HERE.parent.name}/kit-b/mod.py"])
        check("a file that does not parse refuses", run_quietly("--names", str(tools / "broken.py"))[0], 2)
        # TOOL-aLoweredFloor-9 S5: the row translation's rules over a scratch root, with the admitted
        # list each plant passes, so the temp directory holding the scratch admits nothing here.
        scratch = pathlib.Path(tmp)
        proot, inner, outer, shelf = scratch / "r", scratch / "r" / ".git", scratch / "g", scratch / "shelf"
        for d in (inner, outer, shelf):
            d.mkdir(parents=True)

        def derive_read_gaps(path, admitted=(str(shelf),)):
            rows, _code, gaps = derive_trace_rows([{"rows": [["read", str(path)]]}], str(proot),
                                                  [str(inner), str(outer)], admitted)
            return rows, gaps

        check("a read outside the root and every admitted place is a read gap", derive_read_gaps(scratch / "x"),
              ([], [("read", os.path.realpath(scratch / "x"))]))
        check("a read inside the root is a row", derive_read_gaps(proot / "f"), ([("read", "f")], []))
        check("a read under an admitted place is dropped", derive_read_gaps(shelf / "x"), ([], []))
        check("a read of the traced null device, admitted, is dropped",
              derive_read_gaps(os.path.abspath(os.devnull), (os.devnull,)), ([], []))
        check("a read under a git dir inside the root is a gap relative to it", derive_read_gaps(inner / "HEAD"),
              ([], [("read", "HEAD")]))
        check("a read under a git dir outside the root is the same gap", derive_read_gaps(outer / "HEAD"),
              ([], [("read", "HEAD")]))
        # S4: a child loaded with the hook raises both fork events.
        (scratch / "hook").mkdir()
        (scratch / "hook" / "sitecustomize.py").write_text(render_trace_hook(), encoding="utf-8")
        trace = scratch / "trace"
        env = dict(os.environ, PYTHONPATH=str(scratch / "hook"), PYTHONDONTWRITEBYTECODE="1",
                   **{TRACE_ENV: str(trace)})
        with contextlib.suppress(subprocess.TimeoutExpired):
            subprocess.run([sys.executable, "-c", "import sys; sys.audit('os.fork'); sys.audit('os.forkpty')"],
                           cwd=str(proot), env=env, stdin=subprocess.DEVNULL, capture_output=True, timeout=60)
        blocks = [json.loads(ln) for ln in trace.read_text(encoding="utf-8").splitlines() if ln] \
            if trace.is_file() else []
        rows = derive_trace_rows(blocks, str(proot), [], ())[0]
        check("a forked child is a spawn gap naming its event",
              sorted(g for g in scan_trace_gaps(rows, [], len(blocks), []) if g[0] == "spawn"),
              [("spawn", "os.fork"), ("spawn", "os.forkpty")])
        # TOOL-dWellOiledMachine-998 S7: eight sibling kits each holding a `shared.py`, so the module walked
        # first picks the one the closure holds; only a child has a hash seed of its own.
        seeded = {"kit-s/suite.py": "".join(f"import m{i}\n" for i in range(8)) + "import shared\n"}
        for i in range(8):
            seeded[f"kit-s/m{i}.py"] = f'resolve_kit_dir("kit-s{i}", "shared.py", ".")\n'
            seeded[f"kit-s{i}/shared.py"] = "x = 1\n"
        for rel, text in seeded.items():
            (tools / rel).parent.mkdir(parents=True, exist_ok=True)
            (tools / rel).write_text(text, encoding="utf-8")
        walk = ("import pathlib, sys; sys.path.insert(0, sys.argv[1]); import py_reads; "
                "root = pathlib.Path(sys.argv[2]); print(*(p.relative_to(root).as_posix() "
                "for p in py_reads.derive_closure(root / 'kit-s' / 'suite.py', root, {})))")
        walks = []
        for seed in "0123":
            with contextlib.suppress(subprocess.TimeoutExpired):
                p = subprocess.run([sys.executable, "-c", walk, str(HERE), str(tools)], capture_output=True,
                                   text=True, encoding="utf-8", stdin=subprocess.DEVNULL, timeout=60,
                                   env=dict(os.environ, PYTHONHASHSEED=seed, PYTHONDONTWRITEBYTECODE="1"))
                walks.append((p.returncode, p.stdout))
        check("four hash seeds walk one closure", len({out for _rc, out in walks}), 1)
        check("each seeded walk exits 0 and reaches a shared.py",
              [rc == 0 and "/shared.py" in out for rc, out in walks], [True] * 4)
    # TOOL-aLoweredFloor-10 S5: every reason literal the sibling runner prints is a word of its tuple, and
    # so is every one of `derive_key_fields`, which writes the words that moved out of it (TOOL-aLoweredFloor-12 S6).
    from pass_legs import SCOPE_REASONS, derive_key_fields  # noqa: PLC0415 - the scope words' one owner

    def scan_reason_literals(text):
        """-> the words of `text`'s `!`-opening and `(False, "<word>")` literals outside their tuple, a
        line naming `scope` read against SCOPE_REASONS and any other against PATHS_REASONS; a text
        holding no such literal is the miss `no reason literal`, so a runner whose literals moved
        elsewhere reds rather than passing on nothing."""
        found = [(m.group(1) or m.group(2), "scope" in line) for line in text.splitlines()
                 for m in re.finditer(r"""["']!([a-z][a-z ]*)["']|\(False, "([a-z][a-z ]*)"\)""", line)]
        if not found:
            return ["no reason literal"]
        return [w for w, scoped in found if w not in (SCOPE_REASONS if scoped else PATHS_REASONS)]

    check("every reason literal of run-gates.sh and derive_key_fields is a word of its tuple",
          scan_reason_literals((HERE / "run-gates.sh").read_bytes().decode("utf-8"))
          + scan_reason_literals(inspect.getsource(derive_key_fields)), [])
    check("a reason literal outside both tuples is a miss",
          scan_reason_literals('a = 1\nkpaths[x] = "!planted"\nb = 2\n'), ["planted"])
    check("a text holding no reason literal is a miss", scan_reason_literals("a = 1\n"), ["no reason literal"])
    for line in failed:
        print(f"py-reads: selftest FAILED · {line}")
    print(f"py-reads: selftest · {len(ran) - len(failed)} of {len(ran)} plants held")
    return 1 if failed else 0


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # a `·` through a pipe on a cp125x node
    tool_root = HERE.parent
    try:
        if argv == ["--selftest"]:
            return run_selftest()
        if len(argv) == 2 and argv[0] == "--names":
            return run_names(argv[1])
        if len(argv) == 2 and argv[0] == "--guards":
            return run_guards(argv[1], tool_root)
        if argv == ["--list-params"]:
            return run_list_params(tool_root)
        if len(argv) == 2 and argv[0] == "--prove-paths":
            return run_prove_paths(argv[1], tool_root)
        if argv == ["--paths-check"]:
            return check_path_rows(tool_root)
        if argv:
            raise Refused("usage: py_reads.py [--names <file>|--guards <leg>|--list-params|--prove-paths <leg>|"
                          "--paths-check|--selftest]")
        return run_both(tool_root)
    except (Refused, OSError) as e:
        print(f"py-reads: REFUSED · {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
