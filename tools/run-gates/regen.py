#!/usr/bin/env python3
"""regen.py — regenerate every generated output the kits declare, or prove each one fresh.

    python <prefix>/run-gates/regen.py --list    # the resolved items, in the order --write runs them
    python <prefix>/run-gates/regen.py --check   # run every check; writes nothing
    python <prefix>/run-gates/regen.py --write   # run every write, stage by stage
    python <prefix>/run-gates/regen.py --fresh <rev> < <paths>   # which of the paths, one per line, are fresh at <rev>
    python <prefix>/run-gates/regen.py --expected <base> <tree> <folder> < <paths>   # which hold the render over <base>
    bash <prefix>/run-gates/run-gates.sh --regen | --regen-check | --regen-list   # the same three

TOOL-aPrimedIndex-2. A merge bar graded these outputs at the END of a run, so a session learned an
index was stale an hour in, regenerated it, and ran the whole bar again. This verb is the one command
that regenerates them all, and the runner calls `--check` before its first leg (TOOL-aPrimedIndex-3).

WHAT IT READS. Every TRACKED `kit.toml` one directory below the tool root, the population the
unattended kit's `resolve_generated_indexes` reads, with tomllib. The tree is the current directory's
git toplevel; the tool root is where this kit sits below its own repository, applied to that tree. A
descriptor marked `installable = false` is read whole like any other: its rows run where it is tracked,
which is gov's own tree (DEPL-dShippedRelease-21 S5). Two tables declare an item:
  - a `[[generated]]` row carrying `write`, `check` (argv arrays) and `stage` (an integer, 0 up),
    all three or none — an index over the records or the code; its optional `when`, either
    `<conf>:<KEY>=<value>` or `exists:<path>`, skips it where it does not hold, and `--list` says so;
  - a `[[regenerate]]` row carrying `stage` — a render from a kit template. Its check is the row's
    own `check` argv, else its kit's `[check]` argv; a staged row with neither is refused.
Rows sharing one write and one check are ONE item. Stage 0 writes the shared primitives' inline copies, some of
which sit in a kit template and in its render (DEPL-dShippedRelease-21), stage 1 renders from kit templates, stage 2 the
indexes over the records, stage 3 the codebase map, which reads the output of both; `--write` runs
the stages in order and the items of one stage concurrently, because one stage's outputs are disjoint.

THE FRESH QUESTION (TOOL-aLapsedWaiver-1). `--fresh <rev>` reads repository-relative paths on standard
input and says which are generated files that equal their render in that commit. A path is fresh when the
commit's FIRST PARENT declares it as a `[[generated]]` output, the commit leaves the declaring `kit.toml`
alone, and the check the parent declares, the row's own or its kit's `[check]` argv, passes in a checkout of
the commit. Every other declared path is counted, with the reason; an undeclared one gets no line. The rows
are never read at the commit itself, which could declare its own hand edit as generated. The checkout is a
scratch repository in an owned temporary folder that borrows the caller's objects, made only where a check
has to run, so the caller's repository gains no ref, config value, worktree entry or file, whatever git
variables it was started with. It has no remote and its `main` is the commit, so a check reads the settings
in the commit itself. Exit 0 the question was answered, whatever the answer; 2 refused, a git call that
fails, no such commit and no usable bash included. WHAT IT DOES NOT CHECK: that the declared check compares
the whole file, or that the commit's own generator is honest, since the checkout runs the commit's programs.

THE EXPECTED QUESTION (TOOL-aProppedDoor-1). `--expected <base> <tree> <folder>` says of each path on
standard input whether <tree> holds the bytes <base>'s own renderers give once one build's <folder> is laid
over <base>. The checkout is `--fresh`'s kind of scratch repository, its `main` at <base>; the folder is
committed there on a second branch, and the declared writes that cover an asked path run in stage order. The
descriptors, the programs and the hook fragments are <base>'s, never <tree>'s, which could declare its own
hand edit as generated. An asked path under `<memory root>/builds/` that no row covers selects the write of
`<memory root>/LIVE.md`, whose generator also writes the build READMEs. The two hook files are rendered last,
by `settings-merge.py` over the fragments <tree>'s pack table names and <base> tracks. Blobs and modes are
compared, after git staged the render, so no line ending makes a difference. One line per asked path,
`expected` or `differs`, then a summary, exit 0; 2 refused. WHAT IT DOES NOT CHECK: that <base>'s renderers
are honest. A generated file the opening should have moved and did not is `differs` only when it is asked.

EXIT 0 every item fresh, or written · 1 an item stale, failed or timed out · 2 REFUSED: a descriptor
that does not parse, a malformed row, an unresolved token, or no repository above this kit.

WHAT IT DOES NOT CHECK. That a declared write writes what its row names, or that a check grades it:
the descriptor states both and nothing here compares them. A check red for a reason a regeneration
cannot fix reads as stale; its output tail is printed so a reader can tell. A command that outlives
`GATE_REGEN_BOUND` is killed with its process tree (`taskkill /T` on Windows, its process group on
POSIX); an MSYS fork can escape Windows parentage and outlive it, and the verb still returns at the
bound, because a child's output goes to a file and never through a pipe the orphan could hold open.
A write that exits non-zero is followed by its own check, and a fresh check makes it `declined`: a
kit's adopter may decline to render in a state it declares legal (TOOL-aPrimedIndex-7).
"""
import contextlib
import importlib.util
import io
import json
import ntpath
import os
import posixpath
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

TOKENS = ("kit", "prefix", "memory_root", "map_root")
#: The two files `settings-merge.py` renders, which no descriptor row declares; the pack table is the first.
HOOK_FILES = (".claude/hook-packs.json", ".claude/settings.json")
#: What a command run in a scratch checkout must not inherit: another remote, settings file or manifest.
FRESH_ENV_DROPS = ("GOV_REMOTE", "GOV_SETTINGS_JSON", "GATE_LEGS")
TAIL_LINES = 8
DEFAULT_JOBS = 4
DEFAULT_BOUND = 900
INTERPRETERS = ("python", "python3", "bash")
BASH = ""

# >>> git_env_leaks_py -- canonical copy: git_env_leaks.py in the gov lib dir (byte-identical; gated)
# The eight location variables git EXPORTS to a hook, which reach any subprocess the hook starts and
# name another tree than the one a reader was pointed at; and the four pathspec-mode variables a
# caller can carry, which turn a `:(glob)` pathspec into a literal name that matches nothing.
GIT_ENV_LEAKS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_COMMON_DIR",
    "GIT_NAMESPACE",
    "GIT_PREFIX",
    "GIT_LITERAL_PATHSPECS",
    "GIT_GLOB_PATHSPECS",
    "GIT_NOGLOB_PATHSPECS",
    "GIT_ICASE_PATHSPECS",
)
# <<< git_env_leaks_py


class Refusal(Exception):
    """A declaration this verb cannot read as written."""


def derive_repo_root(start):
    """The directory holding `.git` at or above `start`, by walking, never by asking git: inside a git
    hook an inherited GIT_DIR pins git's answer to the current directory (the unattended kit's
    `derive_self_rel` makes the same walk for the same reason)."""
    here = Path(start)
    for d in (here, *here.parents):
        if (d / ".git").exists():
            return d
    raise Refusal(f"no repository at or above {here}, so this kit's place in its tree is unknown")


def read_toplevel():
    """The tree to regenerate: the current directory's git toplevel, the one the runner has already
    moved into. Not this kit's own repository: a suite driving the runner from a scratch repository
    grades that repository, as the runner's legs do."""
    r = subprocess.run(["git", "rev-parse", "--show-toplevel"], stdout=subprocess.PIPE,
                       stderr=subprocess.DEVNULL, encoding="utf-8", errors="replace")
    if r.returncode != 0 or not r.stdout.strip():
        raise Refusal("the current directory is not inside a git repository, so there is no tree to "
                      "regenerate")
    return Path(r.stdout.strip())


def read_conf_value(path, key):
    """`key`'s value in a sourced `KEY=value` conf, read as bash reads the restricted grammar these
    confs document, or None when the file or the key is absent. The last assignment wins."""
    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except OSError:
        return None
    out = None
    for raw in lines:
        s = raw.strip()
        if s.startswith("export "):
            s = s[len("export "):].lstrip()
        if not s.startswith(key + "="):
            continue
        v = s[len(key) + 1:]
        if v[:1].isspace() or v == "":
            out = ""
        elif v[:1] in {'"', "'"}:
            close = v.find(v[0], 1)
            out = v[1:close] if close >= 0 else v[1:]
        else:
            out = v.split()[0]
    return out


def read_descriptors(root, tool_rel):
    """`(kit dir, parsed descriptor)` for every tracked `kit.toml` one directory below the tool root."""
    pattern = f":(glob){tool_rel + '/' if tool_rel else ''}*/kit.toml"
    r = subprocess.run(["git", "-c", "core.quotepath=off", "ls-files", "-z", "--", pattern], cwd=root,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise Refusal(f"git ls-files could not list the kit descriptors: {r.stderr.strip()}")
    out = []
    for rel in sorted(p for p in r.stdout.split("\0") if p):
        try:
            with open(root / rel, "rb") as fh:
                out.append((str(Path(rel).parent.as_posix()), tomllib.load(fh)))
        except (OSError, tomllib.TOMLDecodeError) as e:
            raise Refusal(f"{rel} does not parse as TOML, so its declarations cannot be read: {e}")
    return out


def resolve_argv(argv, ctx, where):
    """`argv` with the four descriptor tokens resolved, or a Refusal naming `where`."""
    if not isinstance(argv, list) or not argv or not all(isinstance(a, str) and a for a in argv):
        raise Refusal(f"{where}: an argv must be a non-empty list of non-empty strings, got {argv!r}")
    out = []
    for a in argv:
        for t in TOKENS:
            a = a.replace("{" + t + "}", ctx[t])
        if "{" in a or "}" in a:
            raise Refusal(f"{where}: '{a}' carries a token this verb does not resolve "
                          f"(it resolves {', '.join('{' + t + '}' for t in TOKENS)})")
        out.append(a)
    return out


def check_when(root, when, ctx, where):
    """True when a row's `when` holds at the repo root: `<conf>:<KEY>=<value>` when the conf's key reads
    that value, `exists:<path>` when the path, its tokens resolved as an argv's are, exists in the tree
    (TOOL-dWitnessedBar-45 S1). Neither form runs a command; any other spelling is a Refusal, and so is
    an `exists:` path that, resolved, leaves the tree by govkit's `derive_contained_rel` rule, applied
    inline since this copy-installed kit cannot import govkit (TOOL-dWitnessedBar-63 S11): with every
    `\\` folded to `/` it normalises to `.`, `..` or a `../` climb or is absolute, `ntpath` reads it as
    absolute, it holds a colon, or the folded path holds a `..` segment (TOOL-dWitnessedBar-62 S22)."""
    shape = f"{where}: a when must read <conf file>:<KEY>=<value> or exists:<path>, got {when!r}"
    w = str(when)
    if w.startswith("exists:"):
        if not w[len("exists:"):]:
            raise Refusal(shape)
        rel = resolve_argv([w[len("exists:"):]], ctx, where)[0]
        folded = rel.replace("\\", "/")
        norm = posixpath.normpath(folded)
        if norm in (".", "..") or norm.startswith("../") or posixpath.isabs(norm) or ntpath.isabs(rel) \
                or ":" in rel or ".." in folded.split("/"):
            raise Refusal(f"{where}: an exists: path must be repo-relative inside the tree, with no '..' "
                          f"segment, got {when!r}")
        return (root / rel).exists()
    conf, _, kv = w.partition(":")
    key, eq, want = kv.partition("=")
    if not conf or not key or not eq:
        raise Refusal(shape)
    return read_conf_value(root / conf, key) == want


def check_stage(stage, where):
    """An integer of 0 or more, or a Refusal."""
    if isinstance(stage, bool) or not isinstance(stage, int) or stage < 0:
        raise Refusal(f"{where}: stage must be an integer, 0 or more, got {stage!r}")
    return stage


def check_operand(argv, root, where):
    """`argv`, or a Refusal when the script an interpreter would run is not in the tree (review M10): a
    missing script cannot be regenerated away, so naming it as stale would print a remedy that fails."""
    if len(argv) > 1 and argv[0] in INTERPRETERS and not argv[1].startswith("-") \
            and not (root / argv[1]).is_file():
        raise Refusal(f"{where}: names `{argv[1]}`, which is not in this tree, so the item can neither "
                      f"run nor be fixed by regenerating")
    return argv


def read_token_values(root, tool_rel):
    """The descriptor tokens' values in the tree at `root`, all but `kit`, which each descriptor sets."""
    mapr = read_conf_value(root / ".codebase-map.conf", "MAP_ROOT")
    return {"prefix": tool_rel or ".", "map_root": "memory/map" if mapr is None else mapr,
            "memory_root": read_conf_value(root / ".memory-tree.conf", "MEMORY_ROOT") or "memory"}


def build_items(root, tool_rel, descriptors, skipped=None):
    """Every declared item, joined by its (write, check) pair, sorted into run order. A `[[regenerate]]`
    row carrying no `stage`, and a `[[generated]]` row whose `when` does not hold, is not an item; when
    `skipped` is a list, each such row is added to it with its own reason."""
    tokens = read_token_values(root, tool_rel)
    items = {}
    for kit_rel, d in descriptors:
        kit = str(d.get("id") or Path(kit_rel).name)
        ctx = {"kit": kit_rel, **tokens}
        here = f"{kit_rel}/kit.toml"
        for row in d.get("generated") or []:
            keys = [k for k in ("write", "check", "stage") if k in row]
            if not keys:
                continue
            where = f"{here} [[generated]] {row.get('path', '(no path)')}"
            if len(keys) != 3:
                raise Refusal(f"{where}: carries {', '.join(keys)} of write, check and stage, and a row "
                              f"carries all three or none")
            if "when" in row and not check_when(root, row["when"], ctx, where):
                if skipped is not None:
                    skipped.append(f"{kit} · [[generated]] {row.get('path', '(no path)')} · its when "
                                   f"{row['when']} does not hold")
                continue
            path = resolve_argv([str(row.get("path") or "")], ctx, where)[0] if row.get("path") else ""
            add = (check_operand(resolve_argv(row["write"], ctx, where), root, where),
                   check_operand(resolve_argv(row["check"], ctx, where), root, where),
                   check_stage(row["stage"], where), kit, path, where)
            add_item(items, *add)
        kit_check = (d.get("check") or {}).get("argv")
        for row in d.get("regenerate") or []:
            where = f"{here} [[regenerate]] {' '.join(map(str, row.get('argv') or []))}"
            if "stage" not in row:
                if "check" in row:
                    raise Refusal(f"{where}: carries a check and no stage, so it joins no stage")
                if skipped is not None:
                    skipped.append(f"{kit} · [[regenerate]] {render_argv(resolve_argv(row.get('argv'), ctx, where))}"
                                   f" · carries no stage, so no bar regenerates it")
                continue
            chk = row.get("check") or kit_check
            if not chk:
                raise Refusal(f"{where}: is staged, carries no check, and its kit's [check] declares no "
                              f"argv, so nothing can prove it fresh")
            outputs = ", ".join(str(w) for w in row.get("writes") or []) or f"the {kit} render"
            add_item(items, check_operand(resolve_argv(row.get("argv"), ctx, where), root, where),
                     check_operand(resolve_argv(chk, ctx, where), root, where),
                     check_stage(row["stage"], where), kit, outputs, where)
    return sorted(items.values(), key=lambda i: (i["stage"], i["kit"], i["outputs"][0]))


def add_item(items, write, check, stage, kit, output, where):
    """Join one row into `items` under its (write, check) pair."""
    key = (tuple(write), tuple(check))
    item = items.setdefault(key, {"write": write, "check": check, "stage": stage, "kit": kit,
                                  "outputs": [], "where": where})
    if item["stage"] != stage:
        raise Refusal(f"{where}: declares stage {stage} for the item {item['where']} declares stage "
                      f"{item['stage']}, and one item runs in one stage")
    if output and output not in item["outputs"]:
        item["outputs"].append(output)
    if not item["outputs"]:
        item["outputs"].append(f"the {kit} outputs")


def render_argv(argv):
    """The argv as a reader would type it."""
    return " ".join(a if a and not any(c.isspace() for c in a) else repr(a) for a in argv)


def resolve_bash(probe):
    """A bash that can see `probe`, a tracked file of this tree, from the kit's own
    `profile_bar.resolve_bash`, which RUNS each candidate rather than trusting `PATH` order (review M5):
    the default Windows `PATH` lists the system directory, and WSL's `bash` there, before Git's. ''
    when the resolver cannot be loaded or no candidate answers."""
    spec = importlib.util.spec_from_file_location("profile_bar", Path(__file__).with_name("profile_bar.py"))
    if spec is None or spec.loader is None:
        return ""
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
        found, _tried = mod.resolve_bash(str(probe))
    except Exception:  # noqa: BLE001 - any failure to load or run the resolver is main's refusal
        return ""
    return found


# >>> run_tree_kill_py -- canonical copy: run_tree_kill.py in the gov lib dir (byte-identical; gated)
def run_tree_kill(proc):
    """Kill a timed-out child and what it started, then reap it: `taskkill /T` on Windows, the child's
    own process group on POSIX. Each step is best-effort, because the child may already be gone."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=30)
        else:
            os.killpg(proc.pid, signal.SIGKILL)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        proc.kill()
    except OSError:
        pass
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        pass
# <<< run_tree_kill_py


# >>> run_bounded_py -- canonical copy: run_bounded.py in the gov lib dir (byte-identical; gated)
def run_bounded(argv, cwd, bound, env=None, merge=False, stdin=None, text=True):
    """`(status, out, err)` of `argv` run in `cwd` for at most `bound` seconds: status the exit code, or
    'TIMEOUT' for a run cut off, its tree killed. Output goes to files, so a descendant holding it never
    holds the call. `merge` puts stderr in `out`, `stdin` is a text to hand over, `text=False` gives bytes.
    A start that fails raises OSError."""
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err, tempfile.TemporaryFile() as sent:
        if stdin is not None:
            sent.write(stdin.encode("utf-8", "replace"))
            sent.seek(0)
        proc = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL if stdin is None else sent,
                                stdout=out, stderr=subprocess.STDOUT if merge else err,
                                **({} if os.name == "nt" else {"start_new_session": True}))
        try:
            status = proc.wait(timeout=bound)
        except subprocess.TimeoutExpired:
            run_tree_kill(proc)
            status = "TIMEOUT"
        except BaseException:   # an interrupt or any other exit: no child outlives the caller
            run_tree_kill(proc)
            raise
        said = []
        for sink in (out, err):
            sink.seek(0)
            data = sink.read()
            said.append(data.decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n") if text else data)
    return status, said[0], said[1]
# <<< run_bounded_py


def run_command(argv, root, bound):
    """`(status, output, seconds)`: status is the exit code, or 'TIMEOUT', or 127 when it cannot start."""
    run = list(argv)
    if run[0] in ("python", "python3"):
        run[0] = sys.executable
    elif run[0] == "bash":
        # THE RESOLVED BASH ALONE, never a PATH lookup of the name (TOOL-dWitnessedBar-26): `main`
        # refuses before any row runs where none resolved, so an empty `BASH` never reaches here.
        run[0] = BASH
    else:
        # ON PATH, FIRST. Windows' process creation searches its system directory BEFORE `PATH`, and on
        # a node with WSL installed `bash` there is WSL's, which cannot read a linked worktree's `.git`
        # file and reported every Git-Bash check "not a git repo" (measured 2026-10-11, node `a`).
        run[0] = shutil.which(run[0]) or run[0]
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
    # NO INHERITED PWD. bash keeps an inherited PWD that names its working directory by another
    # spelling, and node `a`'s TEMP is an 8.3 short name git spells long: an adopter comparing the two
    # rendered `../../../../../DAILY-~1/...` paths into a Skill (measured 2026-10-11 in a clone there).
    env.pop("PWD", None)
    t0 = time.monotonic()
    # OUTPUT THROUGH A FILE, NEVER A PIPE (review M1), `run_bounded`'s shape. On Windows `subprocess.run`'s
    # timeout handler kills the child and then reads the pipe to EOF with no bound, so a grandchild holding it
    # kept the verb waiting past GATE_REGEN_BOUND: measured 6.5 s for `sleep 6 & wait` under a 1 s bound.
    try:
        status, out, _err = run_bounded(run, root, bound, env=env, merge=True)
    except OSError as e:
        return 127, f"cannot start {run[0]}: {e}", round(time.monotonic() - t0)
    return status, out, round(time.monotonic() - t0)


def print_tail(out):
    """The last lines of a command's output, indented under its verdict line."""
    for line in [ln for ln in out.splitlines() if ln.strip()][-TAIL_LINES:]:
        print(f"regen:     | {line}")


def print_items(items, skipped=()):
    """`--list`: every item in run order, each row skipped with the reason it carries, then a derived
    count line, so a row the verb does not run is never silent (review L3)."""
    for i in items:
        print(f"regen: stage {i['stage']} · {i['kit']} · {', '.join(i['outputs'])}")
        print(f"regen:   write  {render_argv(i['write'])}")
        print(f"regen:   check  {render_argv(i['check'])}")
    for s in skipped:
        print(f"regen: skipped · {s}")
    stages = sorted({i['stage'] for i in items})
    print(f"regen: {len(items)} declared across {len({i['kit'] for i in items})} kit(s), "
          f"in {len(stages)} stage(s)")


def run_checks(items, root, jobs, bound):
    """`--check`: every check concurrently, one verdict line each in run order; 0 fresh, 1 otherwise."""
    t0 = time.monotonic()
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        results = list(pool.map(lambda i: run_command(i["check"], root, bound), items))
    stale = 0
    for i, (status, out, secs) in zip(items, results):
        head = f"stage {i['stage']} · {i['kit']} · {', '.join(i['outputs'])}"
        if status == 0:
            print(f"regen: fresh · {head} ({secs}s)")
            continue
        stale += 1
        why = "timed out" if status == "TIMEOUT" else f"exit {status}"
        print(f"regen: STALE · {head} · check: {render_argv(i['check'])} ({why}, {secs}s)")
        print_tail(out)
    print(f"regen: {len(items)} declared · {len(items) - stale} fresh · {stale} stale · "
          f"{round(time.monotonic() - t0)}s")
    return 1 if stale else 0


def read_dirty_paths(root):
    """`{path: content hash}` for every path git reports changed or untracked; a deleted path maps to ''."""
    r = subprocess.run(["git", "-c", "core.quotepath=off", "status", "--porcelain", "-z",
                        "--untracked-files=all"], cwd=root, stdout=subprocess.PIPE,
                       stderr=subprocess.DEVNULL, encoding="utf-8", errors="replace",
                       env=dict(os.environ, GIT_OPTIONAL_LOCKS="0"))
    paths, entries = [], r.stdout.split("\0")
    k = 0
    while k < len(entries):
        e = entries[k]
        k += 1
        if len(e) < 4:
            continue
        paths.append(e[3:])
        if e[0] in "RC":
            k += 1
    present = [p for p in paths if (root / p).is_file()]
    hashes = {}
    if present:
        h = subprocess.run(["git", "hash-object", "--stdin-paths"], cwd=root, input="\n".join(present),
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, encoding="utf-8",
                           errors="replace")
        hashes = dict(zip(present, h.stdout.split()))
    return {p: hashes.get(p, "") for p in paths}


def run_writes(items, root, jobs, bound):
    """`--write`: stage by stage, the items of one stage concurrently; stops after a failed stage."""
    t0 = time.monotonic()
    r = subprocess.run(["git", "-c", "core.quotepath=off", "ls-files", "--others", "--exclude-standard",
                        "-z"], cwd=root, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                       encoding="utf-8", errors="replace")
    untracked = [p for p in r.stdout.split("\0") if p]
    if untracked:
        shown = ", ".join(untracked[:5]) + (", …" if len(untracked) > 5 else "")
        print(f"regen: NOTE — {len(untracked)} untracked file(s); a generator that enumerates tracked "
              f"files does not see one until it is added: {shown}")
    moved_all = []
    for stage in sorted({i["stage"] for i in items}):
        group = [i for i in items if i["stage"] == stage]
        before = read_dirty_paths(root)
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            results = list(pool.map(lambda i: run_command(i["write"], root, bound), group))
        after = read_dirty_paths(root)
        moved = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
        moved_all += [p for p in moved if p not in moved_all]
        failed = 0
        for i, (status, out, secs) in zip(group, results):
            if status == 0:
                continue
            why = "timed out" if status == "TIMEOUT" else f"exit {status}"
            # A WRITE MAY DECLINE IN A LEGAL STATE (review M2): an adopter that renders nothing where its
            # kit declares that legal exits non-zero while its check passes. Its own check decides.
            if status != "TIMEOUT" and run_command(i["check"], root, bound)[0] == 0:
                print(f"regen: declined · stage {stage} · {i['kit']} · {', '.join(i['outputs'])} · write: "
                      f"{render_argv(i['write'])} ({why}, {secs}s) · its check reads fresh")
                continue
            failed += 1
            print(f"regen: FAILED · stage {stage} · {i['kit']} · {', '.join(i['outputs'])} · write: "
                  f"{render_argv(i['write'])} ({why}, {secs}s)")
            print_tail(out)
        print(f"regen: stage {stage} · {len(group)} item(s) · {'failed' if failed else 'written'} · "
              f"moved: {', '.join(moved) if moved else 'none'}")
        if failed:
            print(f"regen: stopped after stage {stage} — a later stage reads what this one writes")
            return 1
    print(f"regen: {len(items)} declared · {len(items)} written · {len(moved_all)} file(s) moved · "
          f"{round(time.monotonic() - t0)}s")
    return 0


def run_git(cwd, *args, stdin=None):
    """One git call in `cwd`, its stdout as text, or a Refusal holding git's own words."""
    r = subprocess.run(["git", "--no-replace-objects", *args], cwd=cwd, input=stdin, capture_output=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise Refusal(f"`git {' '.join(args)}` failed: {r.stderr.strip()}")
    return r.stdout


def build_scratch_tree(top, store, parent, sha, tool_rel):
    """A scratch repository in the empty folder `top`: its objects borrowed from `store`, its `main` at `sha`,
    its index that of `parent`, and on disk only the parent's kit descriptors and the two confs their tokens
    read. No remote, no template and no hook, so nothing of the caller's repository is written or run."""
    run_git(top, "init", "-q", "--template=", "-b", "main")
    info = top / ".git" / "objects" / "info"
    info.mkdir(parents=True, exist_ok=True)
    (info / "alternates").write_text(f"{store}\n", encoding="utf-8", newline="\n")
    run_git(top, "config", "core.longpaths", "true")    # the clone's own setting does not reach here
    run_git(top, "update-ref", "refs/heads/main", sha)
    run_git(top, "read-tree", parent)
    wanted = run_git(top, "ls-files", "-z", "--", f":(glob){tool_rel + '/' if tool_rel else ''}*/kit.toml",
                     ".memory-tree.conf", ".codebase-map.conf")
    run_git(top, "checkout-index", "-f", "-q", "-z", "--stdin", stdin=wanted)


def read_asked_paths():
    """The paths on standard input, one per line, in order and each once."""
    return list(dict.fromkeys(p for ln in sys.stdin.buffer.read().decode("utf-8", "replace").split("\n")
                              if (p := ln.rstrip("\r"))))


def resolve_object(root, flag, rev, kind):
    """The sha of the `kind` (commit or tree) that `rev` names in the clone at `root`, or a Refusal."""
    try:
        return run_git(root, "rev-parse", "--verify", "--quiet", "--end-of-options", f"{rev}^{{{kind}}}").strip()
    except Refusal:
        raise Refusal(f"{flag} {rev} names no {kind} in this clone") from None


def resolve_store(root):
    """The object store of the clone at `root`, for a scratch repository to borrow."""
    return run_git(root, "rev-parse", "--path-format=absolute", "--git-path", "objects").strip()


def init_scratch_env():
    """The `build_scratch_dir` of `held_halves.py`, once this process owns its scratch folder and no longer
    holds a variable that would point git, or a command run in a scratch checkout, at the caller's repository."""
    sys.dont_write_bytecode = True  # before the import: no cache folder in the caller's repository
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    try:
        from held_halves import build_scratch_dir, init_owned_tempdir
    except Exception as e:  # noqa: BLE001 - whatever stops the sibling loading is one refusal
        raise Refusal(f"held_halves.py beside this kit does not load, so there is no owned scratch folder: {e}") from None
    # OWNED FIRST, THEN CLEAN: the owner line names the caller's repository, which git's variables may name.
    init_owned_tempdir()
    for name in (*GIT_ENV_LEAKS, *FRESH_ENV_DROPS):
        os.environ.pop(name, None)
    os.environ["GOV_DEFAULT_BRANCH"] = "main"
    return build_scratch_dir


def run_fresh(rev, tool_rel):
    """`--fresh <rev>`: one line per asked path the first parent of `rev` declares as generated, fresh or
    counted, then the summary. 0 when the question was answered; a Refusal is `main`'s exit 2."""
    global BASH
    asked = read_asked_paths()
    root = read_toplevel()
    sha = resolve_object(root, "--fresh", rev, "commit")
    parents = run_git(root, "rev-list", "--parents", "-n", "1", sha).split()[1:]
    store = resolve_store(root)
    jobs = read_knob("GATE_REGEN_JOBS", DEFAULT_JOBS)
    bound = read_knob("GATE_REGEN_BOUND", DEFAULT_BOUND)

    said = {}       # path: its verdict line's tail, '' for a fresh one

    def print_answer():
        """The verdict lines in the order asked, then the summary; 0."""
        for p in asked:
            if p in said:
                print(f"regen: counted · {p} · {said[p]}" if said[p] else f"regen: fresh · {p}")
        print(f"regen: --fresh {sha[:8]} · {len(asked)} asked · {len(said)} declared · "
              f"{sum(1 for why in said.values() if not why)} fresh")
        return 0

    if not parents or not asked:
        return print_answer()       # a commit with no parent declares nothing

    build_scratch_dir = init_scratch_env()
    with build_scratch_dir("regen-fresh-") as made:
        top = Path(made).resolve()  # the long spelling: a check compares git's with its own
        build_scratch_tree(top, store, parents[0], sha, tool_rel)
        changed = set(run_git(top, "diff-tree", "-r", "-z", "--no-renames", "--name-only", parents[0], sha).split("\0"))
        tokens, covers = read_token_values(top, tool_rel), {}
        for kit_rel, d in read_descriptors(top, tool_rel):
            ctx, toml = {"kit": kit_rel, **tokens}, f"{kit_rel}/kit.toml"
            rows, kit_check = d.get("generated") or [], d.get("check") or {}
            if not isinstance(kit_check, dict) or not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
                raise Refusal(f"{toml}: [check] must be a table and [[generated]] a list of tables")
            for row in rows:
                if not row.get("path"):
                    continue
                where = f"{toml} [[generated]] {row['path']}"
                output = posixpath.normpath(resolve_argv([row["path"]], ctx, where)[0])
                hit = [p for p in asked if p == output or p.startswith(output + "/")]
                if hit:
                    argv = row.get("check") or kit_check.get("argv")
                    rule = {"toml": toml, "when": row.get("when"), "ctx": ctx, "where": where,
                            "check": resolve_argv(argv, ctx, where) if argv else None}
                    for p in hit:
                        covers.setdefault(p, []).append(rule)
        for p, rules in covers.items():
            moved = sorted({r["toml"] for r in rules if r["toml"] in changed})
            bare = [r["toml"] for r in rules if not r["check"]]
            if moved:
                said[p] = f"the commit changes {', '.join(moved)}"
            elif bare:
                said[p] = f"{bare[0]} declares no check for it"
        if len(said) == len(covers):
            return print_answer()   # nothing left to check, so no checkout is made

        run_git(top, "-c", "core.hooksPath=/dev/null", "checkout", "-f", "-q", "main")
        owed = {}                   # path: the checks that must all pass
        for p, rules in covers.items():
            if p not in said:
                held = [r["check"] for r in rules if r["when"] is None or check_when(top, r["when"], r["ctx"], r["where"])]
                if held:            # a row whose `when` does not hold covers nothing
                    owed[p] = held
        checks = list(dict.fromkeys(tuple(argv) for held in owed.values() for argv in held))
        if any(argv[0] == "bash" for argv in checks):
            BASH = resolve_bash(top / covers[next(iter(owed))][0]["toml"])
            if not BASH:
                raise Refusal("a declared check runs bash and no bash resolved that can see the checkout; "
                              "set GOV_BASH to Git's bash")
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            results = dict(zip(checks, pool.map(lambda argv: run_command(argv, top, bound), checks)))
        for p, held in owed.items():
            failed = [(argv, *results[tuple(argv)]) for argv in held if results[tuple(argv)][0] != 0]
            said[p] = ""
            if failed:
                argv, status, _out, secs = failed[0]
                why = "timed out" if status == "TIMEOUT" else f"exit {status}"
                said[p] = f"check: {render_argv(argv)} ({why}, {secs}s)"
    return print_answer()


def scan_hook_fragments(top, base, tree, folder):
    """The `fragment` of every row of `tree`'s pack table that names a file `base` tracks outside `folder`, in
    the table's order. A table that is absent or does not read names none, and the base's own bytes stand."""
    try:
        events = json.loads(run_git(top, "cat-file", "blob", f"{tree}:{HOOK_FILES[0]}"))["events"]
        named = [row.get("fragment") for rows in events.values() for row in rows]
    except (Refusal, ValueError, KeyError, TypeError, AttributeError):
        return []
    held = set(run_git(top, "ls-tree", "-r", "-z", "--name-only", base).split("\0"))
    return [f for f in dict.fromkeys(f for f in named if isinstance(f, str))
            if f in held and not f.startswith(folder + "/")]


def run_expected(base, tree, folder, tool_rel):
    """`--expected <base> <tree> <folder>`: one line per asked path, `expected` where `tree` holds the bytes
    `base`'s renderers give over `base` with `folder` laid in, else `differs`, then the summary; 0. A Refusal
    is `main`'s exit 2, a write that fails while its own check does not read fresh included."""
    global BASH
    asked = read_asked_paths()
    root = read_toplevel()
    base_sha = resolve_object(root, "--expected", base, "commit")
    tree_sha = resolve_object(root, "--expected", tree, "tree")
    folder = folder.rstrip("/")
    if ntpath.isabs(folder) or posixpath.isabs(folder) or ":" in folder or ".." in folder.replace("\\", "/").split("/"):
        raise Refusal(f"--expected: the folder must be repo-relative with no '..' segment, got {folder!r}")
    placed = run_git(root, "ls-tree", "--full-tree", "-d", "-z", tree_sha, "--", folder).split("\0")[0].split("\t")
    if placed[-1] != folder or not folder:
        raise Refusal(f"--expected: {tree} holds no folder {folder!r}")
    store = resolve_store(root)
    jobs = read_knob("GATE_REGEN_JOBS", DEFAULT_JOBS)
    bound = read_knob("GATE_REGEN_BOUND", DEFAULT_BOUND)
    written, moved = 0, {}
    if asked:
        build_scratch_dir = init_scratch_env()
        with build_scratch_dir("regen-expected-") as made:
            top = Path(made).resolve()
            build_scratch_tree(top, store, base_sha, base_sha, tool_rel)
            builds = read_token_values(top, tool_rel)["memory_root"].strip("/") + "/builds"
            # ONE BUILD'S FOLDER AND NO WIDER: whatever this names is taken from `tree` as it stands, so a
            # folder above the builds would carry the very files the question is about.
            if posixpath.dirname(folder) != builds:
                raise Refusal(f"--expected: the folder must be one build's, directly under {builds}/, got {folder!r}")
            run_git(top, "-c", "core.hooksPath=/dev/null", "checkout", "-f", "-q", "main")
            run_git(top, "--literal-pathspecs", "rm", "-r", "-q", "-f", "--ignore-unmatch", "--", folder)
            run_git(top, "read-tree", f"--prefix={folder}/", "-u", placed[0].split()[2])
            opening = run_git(top, "-c", "user.name=regen", "-c", "user.email=regen@localhost", "commit-tree",
                              run_git(top, "write-tree").strip(), "-p", base_sha, "-m", f"{folder} as the tree holds it")
            run_git(top, "update-ref", "refs/heads/opening", opening.strip())
            run_git(top, "symbolic-ref", "HEAD", "refs/heads/opening")

            descriptors = read_descriptors(top, tool_rel)
            live = posixpath.dirname(builds) + "/LIVE.md"
            items, wanted = build_items(top, tool_rel, descriptors), []
            covers = {id(i): [posixpath.normpath(o) for o in i["outputs"]] for i in items}
            for p in (p for p in asked if p not in HOOK_FILES):
                hit = [i for i in items if any(p == o or p.startswith(o + "/") for o in covers[id(i)])]
                if not hit and p.startswith(builds + "/"):
                    hit = [i for i in items if live in covers[id(i)]]
                wanted += [i for i in hit if i not in wanted]
            wanted = [i for i in items if i in wanted]      # run order is `items`' order
            if any(a == "bash" for i in wanted for a in (i["write"][0], i["check"][0])):
                BASH = resolve_bash(top / f"{descriptors[0][0]}/kit.toml")
                if not BASH:
                    raise Refusal("a declared write runs bash and no bash resolved that can see the checkout; "
                                  "set GOV_BASH to Git's bash")
            if wanted:
                with contextlib.redirect_stdout(io.StringIO()) as said:
                    failed = run_writes(wanted, top, jobs, bound)
                if failed:
                    print(said.getvalue(), end="")
                    raise Refusal("--expected: a write failed, so there is no render to compare with; its lines are above")
                written += len(wanted)
            frags = scan_hook_fragments(top, base_sha, tree_sha, folder) if set(asked) & set(HOOK_FILES) else []
            if frags:
                argv = ["python", f"{tool_rel + '/' if tool_rel else ''}settings-merge.py", HOOK_FILES[1]]
                check_operand(argv, top, "--expected: the render of the hook files")
                status, out, secs = run_command(argv + [a for f in frags for a in ("--fragment", f)], top, bound)
                if status != 0:
                    print_tail(out)
                    raise Refusal(f"--expected: {render_argv(argv)} gave no hook files (exit {status}, {secs}s)")
                written += 1
            # GIT STAGES THE RENDER, so its own end-of-line rules apply before two blobs are compared.
            run_git(top, "-c", "core.safecrlf=false", "add", "-A")
            raw = run_git(top, "diff-tree", "-r", "-z", "--no-renames", run_git(top, "write-tree").strip(), tree_sha).split("\0")
            moved = {p: head.lstrip(":").split() for head, p in zip(raw[::2], raw[1::2])}
    for p in asked:
        if p not in moved:
            print(f"regen: expected · {p}")
            continue
        was, now, gives, holds = moved[p][:4]
        cells = [("no file" if not int(mode, 8) else sha[:8] + (f" at mode {mode}" if gives == holds else ""))
                 for mode, sha in ((was, gives), (now, holds))]
        print(f"regen: differs · {p} · the render gives {cells[0]} and the tree holds {cells[1]}")
    print(f"regen: --expected {base_sha[:8]} + {folder} · {len(asked)} asked · "
          f"{sum(1 for p in asked if p not in moved)} expected · {written} item(s) written")
    return 0


def read_knob(name, default):
    """A positive integer from the environment, or a Refusal naming the knob."""
    raw = os.environ.get(name, "")
    if raw == "":
        return default
    if not raw.isdigit() or int(raw) < 1:
        raise Refusal(f"{name} must be a positive integer, got {raw!r}")
    return int(raw)


def main(argv):
    global BASH
    # UTF-8 OUT, whatever the locale (review M4): outside Python's UTF-8 mode a Windows stdout uses the
    # code page, and every line here carries `·` or `—`, as `gen_map.py` found before this file.
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    modes = ("--list", "--check", "--write")
    fresh = len(argv) == 3 and argv[1] == "--fresh"
    expected = len(argv) == 5 and argv[1] == "--expected"
    if not fresh and not expected and (len(argv) != 2 or argv[1] not in modes):
        print(f"usage: {Path(argv[0]).name} {' | '.join(modes)} | --fresh <rev> < <paths> | "
              f"--expected <base> <tree> <folder> < <paths>", file=sys.stderr)
        return 2
    try:
        kit_dir = Path(os.path.abspath(os.path.dirname(__file__)))
        tool_rel = Path(os.path.relpath(kit_dir.parent, derive_repo_root(kit_dir))).as_posix()  # gov:one-root — a walk up from the kit directory
        tool_rel = "" if tool_rel == "." else tool_rel
        if fresh or expected:
            try:
                return run_fresh(argv[2], tool_rel) if fresh else run_expected(*argv[2:], tool_rel)
            except OSError as e:
                raise Refusal(f"{argv[1]} {argv[2]} could not run: {e}") from None
        root = read_toplevel()
        descriptors = read_descriptors(root, tool_rel)
        skipped = []
        items = build_items(root, tool_rel, descriptors, skipped)
        jobs = read_knob("GATE_REGEN_JOBS", DEFAULT_JOBS)
        bound = read_knob("GATE_REGEN_BOUND", DEFAULT_BOUND)
    except Refusal as e:
        print(f"regen: REFUSED — {e}")
        return 2
    if argv[1] == "--list":
        print_items(items, skipped)
        return 0
    if not items:
        print("regen: 0 declared — no kit descriptor carries a staged row, so nothing was checked or written")
        return 0
    if any(a == "bash" for i in items for a in (i["write"][0], i["check"][0])):
        BASH = resolve_bash(root / f"{descriptors[0][0]}/kit.toml")
        if not BASH:
            print("regen: REFUSED — a staged row runs bash and no bash resolved that can see this tree; "
                  "set GOV_BASH to Git's bash")
            return 2
    if argv[1] == "--check":
        return run_checks(items, root, jobs, bound)
    return run_writes(items, root, jobs, bound)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
