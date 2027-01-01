#!/usr/bin/env python3
"""prove — grade one commit against its parent: is it a proven improvement, and which kind?

    python <this kit>/prove.py <commit> [--repo <dir>] [--work <dir>] [--limit <seconds>] [--time] [--json]

It runs the commands that exercise the changed files, once with the parent's code and once with the commit's, over the
same trees: the tree as it is, and copies of it with one read file altered. Exit code, output, error output and what a
run left behind, by name and by contents, have to be equal, and every changed line has to have run. A printed duration
is left out only where the old code's own runs printed different ones there. Only then do the counts, the time and the
size decide which verdict it gets. The kit's README holds the verdicts, the output and the names other tools import.

Exit 0 proven, 1 any other verdict, 2 nothing was graded, with a `prove: REFUSING` line.

The caller's repository is read and never written. The runs happen in two copies under a fresh work directory, which is
removed on every exit but a kill. The commit's code runs as you: prove only commits you would run.

What it does NOT see:
- a child that is not Python is neither counted nor followed, nor is a Python child that ignores PYTHONPATH or is killed;
  the output says how many starts it could not follow, at least;
- a command that counts its own source reads as changed;
- a time holds for this node only;
- a lambda, a comprehension and a one-line compound statement count as reached when their statement is;
- a changed line of a shell or JavaScript file is never reached, because only Python lines are recorded;
- a file left outside the copy, the run's temp directory included, which is emptied and not compared;
- `.git/objects`, and the contents of the files git keeps for itself under `.git`: its logs, `FETCH_HEAD`, the stat data
  of the index;
- a file's time or mode, an empty folder, and what stands inside a repository the command made;
- a tracked file rewritten at the same size with its old time put back, which git does not list;
- the figure of a clock itself, at a place where the old side's runs printed different ones;
- a gate that runs its changed lines and then refuses with exit 1 and other words, or whose finding on that altered tree
  is another rule's: either counts as a planted red;
- in a gate file's constants. That check is a filter in front of the graded runs, which are the proof, and it lets through:
  - a text, a truth value or a pattern in a function or outside any assignment, unless an expression compared whole holds it;
  - an expression or a use that only goes, and a 0 or a 1 that alone comes or goes outside such an expression;
  - another function called in place of one, a name of Python's own such as an exception in place of another, and an
    operation that holds only calls and plain local names;
  - a local name exchanged for another where no number, outer name or attribute stands in the same expression, and with it
    the local name, the parameter or the place among a call's arguments that a number is given to;
  - the statements around an expression: a branch turned round, a return that comes earlier;
  - what a star import binds, and a limit that is read when the gate runs;
- a gate file that is named in parts, by `python -m`, by `require` without its ending, or only by a data file, and one
  that a self-test alone runs: it is graded as ordinary code;
- the legs that reach a gate file and that `owed` counts: they were not run, or showed too little and stand in `passed_over`;
- behind a removed definition that nothing names: a name composed in another language or by a lookup that is not in
  LOOKUPS, a lookup on a module that is itself found by a composed name, and a definition that a framework or a base class
  finds by itself.

Some changes of a gate file are refused although nothing may be loosened. These read as a changed constant: a number or a use
that moves to another function, a comparison with a renamed or an inlined variable beside a limit, and a fresh name with a
value of its own. Dead code taken out of a gate file reads `unproven`: a definition that goes is refused where the rest of the
file does not name it. So does a commit that changes both the branch where a gate passes and the one where it finds something,
since no one tree runs both: split it.

Two cases read as changed, or as not repeating, although behaviour may be the same: a clock whose line first appears on
an altered tree, or that printed one figure in all three old runs; and a command that commits, whose ids hold the time.
"""
import argparse
import ast
import builtins
import collections
import contextlib
import io
import itertools
import json
import math
import os
import pathlib
import platform
import posixpath
import random
import re
import shutil
import signal
import statistics
import subprocess
import sys
import tempfile
import time
import tokenize

KIT_IMPROVE_VERSION = "1.2"

PARAMS = {
    "seed": 20261226,
    "limit_seconds": 300,     # what an old run may take for its command to qualify
    "later_runs": 3,          # every later run may take this many times the limit
    "git_seconds": 300,
    "work_runs": 3,
    "trees": 3,
    "trees_moved": 2,
    "tries": 12,
    "pairs": 5,
    "resamples": 10000,
    "interval": 0.95,
    "reaching_legs": 2,       # how many of the legs that reach a gate file become its commands
    "legs_asked": 12,         # how many are run once to see which lines of it they run
    "code": r"\.(py|js|mjs|cjs|ts|sh|ps1)$|^\.githooks/",
    # a code file that judges a change by its name: a test, a fixture. A file that is no code judges unless JUDGE_NOTHING
    # names it, and what else this pattern holds keeps a file that has always judged from being let off by that table
    "judges": r"selftest|fixture|waiver|baseline|\.test\.|(^|/)test_|_test\.|(^|/)tests?/|(^|/)conftest\.py$"
              r"|^\.governance/|(^|/)\.[\w-]+\.conf$"
              r"|(budget|limit|ceiling|cutoff|threshold|floor|pins?|pending|debt|legacy|exempt)[^/]*"
              r"\.(txt|tsv|toml|json|conf)$",
    # <root> is the tool root with its slash
    "gate": r"^(<root>gate-legs\.json$|<root>run-gates/|\.githooks/|\.github/)|(^|/)check[-_][^/]*$",
}
# a file that is no code and judges nothing: its pattern, where <memory> is the memory root, and the reason
JUDGE_NOTHING = (
    (r"^<memory>/map/generated/", "a gate compares it with a fresh render, so an edit of it loosens nothing"),
    (r"^<memory>/builds/[^/]+/build/[^/]+\.(tsv|txt|jsonl?|log|out|patch)$",
     "the measured evidence of a build, which holds no rule of a gate"),
)
# a script's name in a text, and an import, which is read by line and so inside a function too
NAMED = r"[\w.${}*/-]*[\w-]\.(?:py|[mc]?js|ts|sh|ps1)\b"
IMPORTED = r"(?m)^[ \t]*(?:from[ \t]+([.\w]+)[ \t]+import[ \t]+(\([^)]*\)|[^\n]*)|import[ \t]+([^\n]+))"
# the words by which a module looks a name up that it composes
LOOKUPS = ("globals", "vars", "locals", "dir", "getmembers", "__dict__")
# a printed duration; only one that `derive_clocks` finds to vary is taken out of a comparison
DURATION = r"\b(?:(?:\d+h)?\d+m\d+s|\d+(?:\.\d+)? ?(?:ms|s|secs?|seconds?))\b"
# the files git keeps for itself, with stat data or times in them: their contents are not compared
GIT_OWN = r"^\.git/((worktrees/[^/]+|modules/.+)/)?(index|sharedindex\.\w+|FETCH_HEAD|logs/.*)$"
OPERATIONS = ("deleted", "cut to half", "a line doubled", "two lines swapped", "a digit changed")
COUNTS = ("spawn", "open")
PROVEN = ("proven-faster", "proven-less-work", "proven-smaller")
# the methodology's classes that owe timing beside the comparison
TIMED_CLASSES = r"(?i)process spawn|repeated read|algorithmic cost"
KIT = pathlib.Path(__file__).resolve().parent

OBSERVER = '''\
"""Loaded by each Python process of an observed run: counts starts, and opens per path, and lists the lines run."""
import atexit, os, sys, time
out, root = os.environ.get("IMPROVE_OUT"), os.environ.get("IMPROVE_ROOT")
if out and root:
    root = os.path.normcase(os.path.abspath(root)) + os.sep
    start = os.getcwd()
    starts = {"_winapi.CreateProcess" if sys.platform == "win32" else "subprocess" + ".Popen", "os.system", "os.spawn",
              "os.exec", "os.posix_spawn", "os.startfile"}
    state = {"on": True, "spawn": 0, "open": 0}
    opens, lines = {}, {}

    def locate(path, at=None):
        full = os.path.abspath(path if at is None else os.path.join(at, path))
        return full[len(root):].replace(os.sep, "/") if os.path.normcase(full).startswith(root) else None

    def watch(event, args):
        if not state["on"]:
            return
        if event in starts:
            state["spawn"] += 1
        elif event == "open":
            state["open"] += 1
            if isinstance(args[0], (str, bytes)):
                try:
                    path = locate(os.fsdecode(args[0]))
                except (OSError, ValueError):
                    path = None
                if path:
                    opens[path] = opens.get(path, 0) + 1

    def write():
        state["on"] = False
        name = "%d-%d.txt" % (os.getpid(), time.time_ns())
        with open(os.path.join(out, name), "w", encoding="utf-8", errors="surrogateescape", newline="\\n") as handle:
            handle.write("count\\t%d\\t%d\\n" % (state["spawn"], state["open"]))
            for path, times in sorted(opens.items()):
                handle.write("file\\t%d\\t%s\\n" % (times, path))
            for path, seen in sorted(lines.items()):
                handle.write("line\\t%s\\t%s\\n" % (path, ",".join(map(str, sorted(seen)))))

    if hasattr(sys, "monitoring"):
        names, tool = {}, 4

        def reach(code, line):
            name = code.co_filename
            if name not in names:
                names[name] = None if name.startswith("<") else locate(name, start)
            if names[name]:
                lines.setdefault(names[name], set()).add(line)
            return sys.monitoring.DISABLE

        sys.monitoring.use_tool_id(tool, "improve")
        sys.monitoring.register_callback(tool, sys.monitoring.events.LINE, reach)
        sys.monitoring.set_events(tool, sys.monitoring.events.LINE)
    atexit.register(write)
    sys.addaudithook(watch)
'''


# --- blocks carried inline ----------------------------------------------------------------------------------------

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


# >>> hold_predicate -- canonical copy: held_halves.py in the gov run-gates kit (byte-identical; gated)
def test_held(leg):
    """The runner's kit hold, one statement of it: a manifest row whose `subject` is `kit` or whose
    `chunk` is `selftests`, the `kit` source of `run-gates.sh#derive_hold_source`. A `quarantine` or
    `level` hold is a selection row, never a manifest key, so no reader of one row can see it. The
    drift-audit kit carries this block inline, and `resolve-python.test.sh`'s parity table reds a copy
    that drifts (TOOL-dWitnessedBar-51 S21)."""
    return leg.get("subject") == "kit" or leg.get("chunk") == "selftests"
# <<< hold_predicate


# >>> resolve_prefix_token -- canonical copy: resolve_prefix_token.py in the gov lib dir (byte-identical; gated)
def resolve_prefix_token(spelled, troot):
    """<spelled> with its {prefix} token resolved against the tool root <troot>.

    An empty or "." root is a root install: the token drops with its slash, and a bare token
    becomes ".". Any other root replaces the token. Text with no token passes unchanged.
    """
    spelled = str(spelled)
    if not troot or troot == ".":
        return spelled.replace("{prefix}/", "").replace("{prefix}", ".")
    return spelled.replace("{prefix}", troot)
# <<< resolve_prefix_token


# >>> remote_ladder_py -- canonical copy: resolve_remote.py in the gov lib dir (byte-identical; gated)
def read_landing(root, rev):
    """-> (branch, refusal): the branch .governance/landing-branch names at <rev>, a commit or a ref. Both
    are empty where <rev> holds no file. A failed read is a refusal, never "no file", and no refusal prints
    the content. Bytes are read: text mode would accept a leading space or a lone CR.
    """
    import subprocess

    def read(*args):
        try:
            p = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
        except OSError:
            return None
        return p.stdout if p.returncode == 0 else None

    at = ".governance/landing-branch at " + rev
    unread = at + " cannot be read in this clone. Fetch that commit first."
    # --full-tree: without it the path is taken from <root>, and a subdirectory reads "no file".
    row = read("ls-tree", "--full-tree", rev, "--", ".governance/landing-branch")
    if row is None:
        return "", unread
    if not row:
        return "", ""
    data = b""
    if row.startswith(b"100"):
        data = read("cat-file", "blob", row.split()[2].decode("ascii"))
        if data is None:
            return "", unread
    try:
        name = data.rstrip(b"\r\n").decode("utf-8")
        # The comparison matters: check-ref-format expands @{-1} to another branch and exits 0.
        said = read("check-ref-format", "--branch", name) if name else None
    except ValueError:  # no UTF-8, or a NUL no argument can carry
        said = None
    if said is None or said.rstrip(b"\r\n") != name.encode("utf-8"):
        return "", (at + " does not hold one line naming one branch. A person corrects it on the remote, "
                    "then this clone fetches.")
    return name, ""


def resolve_remote(root):
    """-> (remote, branch, observed, refusal) for the repository at <root>. Fetches nothing.

    remote    GOV_REMOTE, else branch.<current>.remote unless it is ".", else the ONLY remote.
              Several remotes and none chosen, or a chosen name that is not a remote here, is a
              REFUSAL naming GOV_REMOTE. No remote at all is remote "" and NO refusal: the caller
              keeps its own no-remote fallback.
    observed  the branch refs/remotes/<remote>/HEAD names, or "", then the branch .governance/landing-branch
              names there: one hop, read at the tracking ref. A caller whose GOV_DEFAULT_BRANCH only
              CROSS-CHECKS the observation reads this one.
    branch    GOV_DEFAULT_BRANCH, else observed, else "".
    A refusal empties the other three, so no caller can pick a remote the ladder refused.
    """
    import os
    import subprocess

    def read(*args):
        try:
            p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
        except OSError:
            return ""
        return p.stdout.strip() if p.returncode == 0 else ""

    names = read("remote").split()
    listed = " ".join(names) or "none"
    # FULL refs, never `--short`: a tag or branch sharing the name makes the short form ambiguous
    # (`heads/x`, `remotes/r/x`), and the prefix is stripped exactly instead.
    cur = read("symbolic-ref", "--quiet", "HEAD")
    cur = cur[len("refs/heads/"):] if cur.startswith("refs/heads/") else ""
    remote, how = os.environ.get("GOV_REMOTE") or "", "GOV_REMOTE"
    if not remote and cur:
        remote, how = read("config", "branch." + cur + ".remote"), "branch." + cur + ".remote"
        if remote == ".":
            remote = ""
    if not remote and len(names) == 1:
        remote = names[0]
    if not remote and len(names) > 1:
        where = "branch " + cur if cur else "a detached HEAD"
        return "", "", "", ("cannot choose a remote: GOV_REMOTE is unset, %s has no configured remote, "
                            "and this repository has %d remotes (%s). Name it: export GOV_REMOTE=<remote>."
                            % (where, len(names), listed))
    if remote and remote not in names:
        return "", "", "", ("%s names %s, which is no remote of this repository (%s). Name one that is: "
                            "export GOV_REMOTE=<remote>." % (how, remote, listed))
    observed = ""
    if remote:
        pre = "refs/remotes/" + remote + "/"
        head = read("symbolic-ref", "--quiet", pre + "HEAD")
        if head.startswith(pre) and len(head) > len(pre):
            observed = head[len(pre):]
            landing, why = read_landing(root, head)
            # A default branch this clone never fetched declares nothing here, and its readers say the ref is missing.
            if why and read("rev-parse", "--verify", "--quiet", head + "^{commit}"):
                return "", "", "", why
            if landing and not read("rev-parse", "--verify", "--quiet", pre + landing + "^{commit}"):
                return "", "", "", (".governance/landing-branch at %s names %s, and this clone holds no %s. Fetch it: "
                                    "git fetch %s +refs/heads/%s:%s."
                                    % (head, landing, pre + landing, remote, landing, pre + landing))
            observed = landing or observed
    return remote, os.environ.get("GOV_DEFAULT_BRANCH") or observed, observed, ""
# <<< remote_ladder_py


class Refused(Exception):
    """Nothing can be graded; the text says why."""


class Changed(Exception):
    """A timed run did not do the work of the kept old run; the text holds the difference."""


# --- the repository -----------------------------------------------------------------------------------------------

def run_git(repo, *args, check=True, stdin=None):
    """Return (exit code, output bytes) of one bounded git command, or refuse with its error; `stdin` is a text for it."""
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1")  # one history for both copies, and no fetch into the caller's
    status, out, err = run_bounded(["git", "-C", str(repo), "--no-optional-locks", "-c", "core.quotepath=off",
                                    "-c", "core.hooksPath=", *args], None, PARAMS["git_seconds"], env=env, stdin=stdin,
                                   text=False)
    verb = args[2] if args[0] == "-c" else args[0]
    if status == "TIMEOUT":
        raise Refused(f"git {verb} ran past {PARAMS['git_seconds']} s in {repo}")
    if check and status:
        raise Refused(f"git {verb} failed in {repo}: {err.decode('utf-8', 'replace').strip()[:300]}")
    return status, out


def read_git(repo, *args):
    """The stripped text a git command prints."""
    return run_git(repo, *args)[1].decode("utf-8", "replace").strip()


def read_git_paths(repo, *args, errors="replace"):
    """The paths a git command prints under -z, which quotes no name."""
    return [path for path in run_git(repo, *args)[1].decode("utf-8", errors).split("\0") if path]


def read_texts(repo, names):
    """Return the text of each named blob, in order, by one git process; None where a name is no blob git holds."""
    out, found, at = run_git(repo, "cat-file", "--batch", stdin="".join(f"{name}\n" for name in names))[1], [], 0
    for _ in names:
        end = out.index(b"\n", at)
        _, kind, *size = out[at:end].split()  # `<id> <kind> <size>`, or `<name> missing`
        size, at = int(size[0]) if size else 0, end + 1
        found.append(out[at:at + size].decode("utf-8", "replace") if kind == b"blob" else None)
        at += size + 1 if kind != b"missing" else 0
    return found


def read_memory_root(read):
    """The folder of the memory tree, as the two conf files name it; `read(name)` gives the text of one, or None."""
    root = "memory"
    for name in (".memory-tree.conf", ".unattended.conf"):
        hit = re.search(r"(?m)^MEMORY_ROOT=[\"']?([^\"'\s#]+)", read(name) or "")
        root = hit[1].strip("/") if hit else root
    return root


def read_commit(repo, name):
    """Return (sha, parent sha, touched paths, Class trailer, Claims trailer) of a commit with exactly one parent."""
    sha = read_git(repo, "rev-parse", "--verify", f"{name}^{{commit}}")
    parents = read_git(repo, "rev-list", "--parents", "-n1", sha).split()[1:]
    if len(parents) != 1:
        raise Refused(f"{sha[:10]} is a {'merge' if parents else 'root'} commit; one with exactly one parent can be graded")
    files = read_git_paths(repo, "diff-tree", "-r", "-z", "--no-renames", "--ignore-submodules=none", "--name-only",
                           parents[0], sha)
    trailers = [f"%(trailers:key={key},valueonly,separator=%x2C)" for key in ("Class", "Claims")]
    kind, claims = read_git(repo, "-c", "log.showSignature=false", "log", "-1", "--encoding=UTF-8",
                            f"--format={trailers[0]}%x00{trailers[1]}", sha).split("\0")
    return sha, parents[0], files, kind.strip(), claims.strip()


def check_work(repo, work):
    """Refuse a work directory inside the repository: in one of its worktrees or in its git directory."""
    listed = run_git(repo, "worktree", "list", "--porcelain")[1].decode("utf-8", "replace").splitlines()
    places = [line[len("worktree "):] for line in listed if line.startswith("worktree ")]
    places.append(read_git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    for place in (pathlib.Path(place).resolve() for place in places):
        if work == place or place in work.parents:
            raise Refused(f"--work lies inside the repository: {place}")


# --- what the paths and the manifest say --------------------------------------------------------------------------

def resolve_tool_root():
    """The directory above this kit's own, relative to its repository; its bare name where no repository holds it."""
    home = next((folder for folder in KIT.parents if (folder / ".git").exists()), None)
    return KIT.parent.relative_to(home).as_posix() if home else KIT.parent.name


TOOL_ROOT = resolve_tool_root()
ROOT_SLASH = "" if TOOL_ROOT == "." else TOOL_ROOT + "/"
MANIFEST = ROOT_SLASH + "gate-legs.json"


def check_judging_file(path, memory="memory"):
    """Whether a path judges the change: a test, a fixture, the manifest, this kit, or any file that is no code.

    A row of JUDGE_NOTHING lets a file that is no code off; `memory` is the memory root.
    """
    if path == MANIFEST or path.startswith(f"{ROOT_SLASH}{KIT.name}/") or re.search(PARAMS["judges"], path):
        return True
    return not re.search(PARAMS["code"], path) and not any(
        re.search(pattern.replace("<memory>", re.escape(memory)), path) for pattern, _ in JUDGE_NOTHING)


def read_manifest(bench):
    """Return the legs of the parent's manifest with their prefix resolved, or None where it has no manifest."""
    text = read_side_text(bench["old"], MANIFEST)
    if text is None:
        return None
    try:
        return [{**leg, "argv": [resolve_prefix_token(word, TOOL_ROOT) for word in leg["argv"]],
                 "guard": [resolve_prefix_token(cell, TOOL_ROOT) for cell in leg.get("guard") or []]}
                for leg in json.loads(text)]
    except (ValueError, TypeError, KeyError, AttributeError) as err:
        raise Refused(f"the manifest {MANIFEST} does not parse: {type(err).__name__} {err}") from None


def check_gate_file(path, legs):
    """Whether a path is a gate file: its name says so, or a leg of the parent's manifest names it."""
    pattern = PARAMS["gate"].replace("<root>", re.escape(ROOT_SLASH))
    return bool(re.search(pattern, path)) or any(path in leg["argv"] for leg in legs or ())


def derive_tails(paths):
    """Return {each end of a path that starts at a folder or at the name: the paths that end so}."""
    found = {}
    for path in paths:
        parts = path.split("/")
        for n in range(len(parts)):
            found.setdefault("/".join(parts[n:]), []).append(path)
    return found


def scan_named(path, text, tails):
    """Return the tracked code files that the text of `path` names or imports; `tails` is derive_tails of the code files.

    A name counts from its last variable, glob or `..` on, and a comment counts as well. It is sought as a tracked path,
    then beside `path`, then as the end of any tracked path, where all matches count.
    """
    found = {}

    def add_files(name, anywhere=True):
        """Add what one name means."""
        name = posixpath.normpath(name.lstrip("/") or ".")
        beside = posixpath.normpath(posixpath.join(posixpath.dirname(path), name))
        exact = next(([place] for place in (name, beside) if place in tails.get(place, ())), None)
        found.update(dict.fromkeys(exact or (tails.get(name, ()) if anywhere else ())))

    for name in dict.fromkeys(re.findall(NAMED, text)):
        add_files(re.sub(r"^.*(?:\$\w+|[${}*]|\.\.)", "", name))
    for source, names, modules in re.findall(IMPORTED, text):
        listed = re.findall(r"(?:^|,)\s*([.\w]+)", re.sub(r"#[^\n]*", "", names or modules).strip("( \t"))
        for module in [source, *(f"{source}.{name}" for name in listed)] if source else listed:
            module = module.strip(".")
            place, own = module.replace(".", "/"), module.split(".")[0] not in sys.stdlib_module_names
            for form in (f"{place}.py", f"{place}/__init__.py") if module else ():
                add_files(form, own)
    found.pop(path, None)
    return tuple(found)


def read_gates(repo, revision, legs):
    """Return ({gate file: the paths from it to a file check_gate_file marks}, {file read: the code files it names}).

    The gate files are a closure at one revision: what check_gate_file marks, then each tracked code file that the text of
    a gate file names or imports, nearest first. A judging code file that no unheld leg runs names nothing, or a self-test
    would make a gate of all it tests.
    """
    rows = (row.split("\t", 1) for row in read_git_paths(repo, "ls-tree", "-r", "-z", "--full-tree", revision))
    tracked = {path: cells.split() for cells, path in rows}
    read = [path for path, (mode, kind, _) in tracked.items() if kind == "blob" and mode != "120000"
            and (re.search(PARAMS["code"], path) or path.startswith(".github/"))]
    texts = dict(zip(read, read_texts(repo, [tracked[path][2] for path in read])))
    if lost := next((path for path, text in texts.items() if text is None), None):
        raise Refused(f"git cannot read {lost} at {revision[:10]} in {repo}")
    tails = derive_tails(path for path in tracked if re.search(PARAMS["code"], path))
    run = {word for leg in legs or () if not test_held(leg) for word in leg["argv"]}
    chains, names = {path: (path,) for path in tracked if check_gate_file(path, legs)}, {}
    queue = list(chains)
    for path in queue:
        if path not in texts or path not in run and not path.startswith(".github/") and check_judging_file(path):
            continue
        names[path] = scan_named(path, texts[path], tails)
        for named in names[path]:
            if named not in chains:
                chains[named] = (named, *chains[path])
                queue.append(named)
    return chains, names


def derive_reaching_legs(names, legs, path):
    """Return the unheld legs whose words lead to a gate file by `names`, the shortest way first, then by the manifest."""
    away, queue = {path: 0}, [path]
    for near in queue:
        for file in (file for file, named in names.items() if near in named and file not in away):
            away[file] = away[near] + 1
            queue.append(file)
    ways = [(min(away[word] for word in leg["argv"] if word in away), n) for n, leg in enumerate(legs or ())
            if not test_held(leg) and any(word in away for word in leg["argv"])]
    return [legs[n] for _, n in sorted(ways)]


def scan_constant(old, new):
    """Return (old line, new line) of the first constant whose value or place differs in a gate file, or None.

    A line is None on a side that has nothing there. Outside any function each target has the values bound to it, in source
    order. Each function, the module body and each class body has one sequence: the numbers in it, the names it uses that
    come from outside it, and in front of those each outermost expression of `whole` that holds one, whole. What only goes
    passes, a number other than 0 and 1 apart, and so does a 0 or a 1 that only comes.
    """
    small = ("number", "0"), ("number", "1")
    functions, many = (ast.FunctionDef, ast.AsyncFunctionDef), (ast.List, ast.Tuple, ast.Set, ast.Dict)
    whole = (ast.Compare, ast.BoolOp, ast.BinOp, ast.UnaryOp, ast.IfExp, ast.AugAssign, ast.Slice, ast.keyword)

    def read_sources(node):
        """Return {alias: where it comes from} for an import, and nothing for another node."""
        if isinstance(node, ast.ImportFrom):
            home = "." * node.level + (f"{node.module}." if node.module else "")
            return {alias.asname or alias.name: home + alias.name for alias in node.names}
        if isinstance(node, ast.Import):
            return {alias.asname or alias.name.split(".")[0]: alias.name if alias.asname else alias.name.split(".")[0]
                    for alias in node.names}
        return {}

    def read_names(top):
        """Return {name one function, class or module body binds: where an import takes it from, else None}."""
        found, sources, free, queue = {}, {}, set(), [top]
        for node in queue:
            if node is not top and isinstance(node, (*functions, ast.ClassDef, ast.Lambda)):
                found[getattr(node, "name", "")] = None  # what stands inside is bound there
                continue
            if isinstance(node, ast.arg):
                found[node.arg] = None
            elif isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Load):
                found[node.id] = None
            elif isinstance(node, (ast.ExceptHandler, ast.MatchAs, ast.MatchStar)):
                found[node.name] = None
            elif isinstance(node, ast.MatchMapping):
                found[node.rest] = None
            elif isinstance(node, (ast.Global, ast.Nonlocal)):
                free.update(node.names)
            for alias, source in read_sources(node).items():
                sources.setdefault(alias, []).append((node.lineno, source))
            queue += ast.iter_child_nodes(node)
        for alias, rows in sources.items():  # several sources of one alias are one key, by their depth and then by their line
            names = [source for _, source in rows]
            found[alias] = names[0] if len(set(names)) == 1 else " or ".join([*names, *(source for _, source in sorted(rows))])
        return {name: source for name, source in found.items() if name not in free}

    def check_compared(value):
        """Whether a value is compared with its target: it holds a literal or a collection, or is a name or an attribute."""
        return isinstance(value, (ast.Name, ast.Attribute)) or any(isinstance(part, (ast.Constant, *many)) for part in ast.walk(value))

    def read_side(text):
        """Return the targets of one text with their rows of (value, line, node), and its scopes with rows of (entry, line)."""
        tree = ast.parse(text)
        nodes, bound, scopes = list(ast.walk(tree)), {}, {}
        builtin = set(dir(builtins)) - read_names(tree).keys()
        modules = {".".join(parts[:n]) for node in nodes if isinstance(node, ast.Import) for alias in node.names
                   for parts in [alias.name.split(".")] for n in range(1, len(parts) + 1)}
        nested = set()
        for node in nodes:  # an outer expression comes first
            if isinstance(node, whole) and id(node) not in nested:
                nested.update(id(part) for part in ast.walk(node) if part is not node)

        def add_use(root, parts, line, scope, env, called):
            """Take one name with its attributes; `env` gives None for a local, `^name` for an outer function's, or its source."""
            source = env.get(root, f"={root}")
            key = ".".join([source or root, *parts])
            if source is None:
                if parts:
                    scopes[scope].append((("class value", ".".join(parts)), line))
            elif root in env:
                if not called or key not in modules and key.split(".")[0] not in sys.stdlib_module_names:
                    scopes[scope].append((("use", key), line))
            elif root not in builtin:
                scopes[scope].append((("use", key), line))

        def add_node(node, scope, env, called=False):
            """Take one node; a scope with a `(` in its name lies in a function, and `called` marks what a call is made on."""
            rows, children = scopes.setdefault(scope, []), ast.iter_child_nodes(node)
            start, loop = len(rows), isinstance(node, (ast.For, ast.AsyncFor))
            value = node.iter if loop else getattr(node, "value", None)
            targets = node.targets if isinstance(node, ast.Assign) else [node.target] if value and isinstance(
                node, (ast.AnnAssign, ast.AugAssign, ast.NamedExpr, ast.For, ast.AsyncFor)) else ()
            if "(" not in scope:
                for alias, source in read_sources(node).items():
                    bound.setdefault((scope, alias), []).append((f"import {source}", node.lineno, None))
                sign = type(node.op).__name__ if isinstance(node, ast.AugAssign) else ""
                for target in targets:
                    bound.setdefault((scope, ast.unparse(target)), []).append((sign + ast.dump(value), value.lineno, value))
                if targets and check_compared(value) and isinstance(node, ast.stmt):
                    children = [child for child in children if child is not value]
            if isinstance(node, ast.Constant) and type(node.value) in (int, float, complex):
                rows.append((("number", repr(node.value)), node.lineno))
            elif isinstance(node, ast.Attribute) or isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
                root, parts = node, []
                while isinstance(root, ast.Attribute):
                    parts.insert(0, root.attr)
                    root = root.value
                if isinstance(root, ast.Name):
                    add_use(root.id, parts, node.lineno, scope, env, called)
                    return
            elif isinstance(node, ast.Call):  # the function called is no use, and what it is called on is one
                if isinstance(node.func, ast.Attribute):
                    add_node(node.func.value, scope, env, True)
                elif not isinstance(node.func, ast.Name):
                    add_node(node.func, scope, env)
                children = [*node.args, *node.keywords]
            elif isinstance(node, (*functions, ast.Lambda)):  # a default and a decorator see the names around it
                lone = isinstance(node, ast.Lambda)
                outer = env if lone else {name: source or f"^{name}" for name, source in env.items()}
                inside, body = {**outer, **read_names(node)}, [node.body] if lone else node.body
                scope += "" if lone else f"{node.name}()."
                scopes.setdefault(scope, [])
                for child in children:
                    add_node(child, scope, inside if any(child is part for part in body) else env)
                return
            elif isinstance(node, ast.ClassDef):
                scope += f"{node.name}."
                env = {**env, **{name: source for name, source in read_names(node).items() if source}}
            for child in children:
                add_node(child, scope, env)
            if isinstance(node, whole) and id(node) not in nested and len(rows) > start:
                rows.insert(start, (("whole", ast.dump(node)), node.lineno))
        add_node(tree, "", {name: source for name, source in read_names(tree).items() if source})
        return bound, scopes
    try:
        (was_bound, was_scopes), (now_bound, now_scopes) = map(read_side, (old, new))
    except (SyntaxError, ValueError):
        return None

    def scan_rows(was, now):
        """The lines of the first two rows that differ, or None."""
        pairs = itertools.zip_longest(was, now, fillvalue=(None, None))
        return next(((a[1], b[1]) for a, b in pairs if a[0] != b[0]), None)

    def scan_rest(short, long):
        """The rows of `long` beside those of `short`, or None where it does not hold them all in their order."""
        rest, left = [], iter(long)
        for row in short:
            for other in left:
                if other[0] == row[0]:
                    break
                rest.append(other)
            else:
                return None
        return rest + list(left)
    for key in dict.fromkeys([*was_bound, *now_bound]):
        was, now = was_bound.get(key, []), now_bound.get(key, [])
        # an import that only comes or only goes is no change, but a star that comes may bind any name
        if not (was and now) and not (now and key[1] == "*"):
            was, now = ([row for row in side if row[2]] for side in (was, now))
        values = [value for *_, value in was + now]
        if (lines := scan_rows(was, now)) and (not all(values) or any(map(check_compared, values))):
            return lines
    lone = {}
    for scope in dict.fromkeys([*was_scopes, *now_scopes]):
        was, now = (side.get(scope, []) for side in (was_scopes, now_scopes))
        if not (lines := scan_rows(was, now)):
            continue
        gone, come = scan_rest(now, was), scan_rest(was, now)
        if not (gone is not None and all(row[0][0] != "number" or row[0] in small for row in gone)
                or come is not None and all(row[0] in small for row in come)):
            return lines
        lone.update({side: row[1] for side, rest in (("old", gone), ("new", come)) for row in rest or () if row[0] in small})
        if len(lone) == 2:  # a 0 or a 1 that goes here and one that comes there are one that changed
            return lone["old"], lone["new"]
    return None


def read_commands(bench, paths):
    """Return {path: its candidate commands}: the file's repo legs, then its own --check, both read at the parent."""
    legs, found = read_manifest(bench) or [], {}
    for path in paths:
        own = found[path] = []
        if not path.endswith(".py"):
            continue
        for leg in legs:
            argv = leg["argv"]
            if (leg.get("subject") == "repo" and not test_held(leg) and len(argv) > 1 and argv[0].startswith("python")
                    and argv[1] == path and argv[1:] not in own):
                own.append(argv[1:])
        if re.search(r"--check(?![\w-])", read_side_text(bench["old"], path) or "") and [path, "--check"] not in own:
            own.append([path, "--check"])
    return found


def derive_owed_suites(files, legs):
    """The held legs whose guard covers a touched file. This tool never runs one."""
    return [f"suite {leg.get('name')}" for leg in legs or () if test_held(leg) and any(
        path == cell or (cell.endswith("/") and path.startswith(cell)) for cell in leg["guard"] for path in files)]


# --- copies and runs ----------------------------------------------------------------------------------------------

def read_defaults(repo):
    """Return (remote HEAD, a branch), both in full, for each remote whose default branch is known here.

    Where `.governance/landing-branch` on that branch names another one, the pair of the named branch follows, so the
    last pair of a remote names the branch builds land on. A declaration nobody can follow is refused.
    """
    remotes, found = read_git(repo, "remote").split(), []
    for head, ref in re.findall(r"^(\S+) (refs/remotes/\S+)$", read_git(
            repo, "for-each-ref", "--format=%(refname) %(symref)", "refs/remotes/*/HEAD"), re.M):
        remote = head.split("/")[2]
        if remote not in remotes:
            # what set_defaults wrote into a clone: the pointer was followed there, and each branch lies at one commit
            beside = read_git(repo, "for-each-ref", "--format=%(refname)", f"--points-at={ref}", f"refs/remotes/{remote}/").split()
            found += [(head, name) for name in beside if name not in (head, ref)] + [(head, ref)]
            continue
        kept = os.environ.get("GOV_REMOTE")
        os.environ["GOV_REMOTE"] = remote  # the ladder's own way to be told the remote, for this one call
        try:
            _, _, observed, refusal = resolve_remote(repo)
        finally:
            if kept is None:
                del os.environ["GOV_REMOTE"]
            else:
                os.environ["GOV_REMOTE"] = kept
        if refusal:
            raise Refused(refusal)
        # a pointer into another remote's branches observes nothing, and stands as it is
        found += dict.fromkeys([(head, ref), (head, f"refs/remotes/{remote}/{observed}" if observed else ref)])
    return found


def set_defaults(copy, defaults, commit):
    """Give a copy those remote branches at `commit`, with no remote behind them; each HEAD names the last of its own."""
    for head, ref in defaults:
        run_git(copy, "update-ref", ref, commit)
        run_git(copy, "symbolic-ref", head, ref)


def build_bench(repo, work, old, new, limit=None):
    """Return the two copies under `work`, HEAD and each default branch at `old` in both, and `new`'s tree in the second."""
    if not hasattr(sys, "monitoring"):
        raise Refused("this Python has no sys.monitoring; the proof needs 3.12 or newer")
    repo, work = pathlib.Path(repo).resolve(), pathlib.Path(work).resolve()
    check_work(repo, work)
    sha = {side: read_git(repo, "rev-parse", "--verify", f"{name}^{{commit}}") for side, name in (("old", old), ("new", new))}
    bench = {"repo": repo, "work": work, "sha": sha, "runs": 0, "kept": {}, "limit": limit or PARAMS["limit_seconds"],
             "observer": work / "observer"}
    objects = read_git(repo, "rev-parse", "--path-format=absolute", "--git-path", "objects")
    defaults = read_defaults(repo)
    # the branch each remote HEAD ends at comes first, so HEAD stands on it
    refs = (*dict(defaults).values(), *(ref for _, ref in defaults))
    branches = list(dict.fromkeys(ref.split("/", 3)[3] for ref in refs)) or ["main"]
    for side in ("old", "new"):
        copy = bench[side] = work / side
        copy.mkdir(parents=True)
        run_git(copy, "init", "-q", "-b", branches[0], "--template=")
        (copy / ".git/objects/info").mkdir(exist_ok=True)
        (copy / ".git/objects/info/alternates").write_text(objects + "\n", encoding="utf-8", newline="\n")
        with open(copy / ".git/config", "a", encoding="utf-8", newline="\n") as handle:
            handle.write("[core]\n\tfsmonitor = false\n\tlongpaths = true\n")  # a monitor would outlive the run
        for branch in branches:
            run_git(copy, "update-ref", f"refs/heads/{branch}", sha["old"])
        set_defaults(copy, defaults, sha["old"])
        remove_changes(bench, side)
    bench["observer"].mkdir()
    (bench["observer"] / "sitecustomize.py").write_text(OBSERVER, encoding="utf-8", newline="\n")
    return bench


def remove_changes(bench, side):
    """Put one copy back at its side's tree with nothing beside it; HEAD stays at the parent."""
    # eight writers: with one, a checkout of 24031 files took 116 s on a busy Windows node, and with eight 12 s
    run_git(bench[side], "-c", "checkout.workers=8", "read-tree", "--reset", "-u", bench["sha"][side])
    run_git(bench[side], "clean", "-ffdxq")


def read_content(path):
    """The bytes of a file, the target of a link, nothing for a folder, and None where nothing stands."""
    if path.is_symlink() or path.is_junction():
        return os.fsencode(os.readlink(path))
    if path.is_dir():
        return b""
    try:
        return path.read_bytes()
    except (FileNotFoundError, NotADirectoryError):
        return None


def scan_copy(copy):
    """Return what a run can leave behind: {path git lists: bytes or None}, {file of .git: (bytes, time)}, folders of .git.

    .git/objects is not read.
    """
    listed = {row[3:]: read_content(copy / row[3:]) for row in read_git_paths(
        copy, "status", "--porcelain", "-z", "--no-renames", "-uall", "--ignored", errors="surrogateescape")}
    inside, folders = {}, set()
    for folder, names, files in os.walk(copy / ".git"):
        folders.add(folder)
        if pathlib.Path(folder) == copy / ".git":
            names.remove("objects")
        # a link to a folder counts as a file; os.walk enters a junction, and what lies behind one is not the copy's
        links = [name for name in names if (at := pathlib.Path(folder, name)).is_symlink() or at.is_junction()]
        names[:] = [name for name in names if name not in links]
        for path in (pathlib.Path(folder, name) for name in files + links):
            inside[path.relative_to(copy).as_posix()] = read_content(path), path.lstat().st_mtime_ns
    return listed, inside, folders


def derive_text(raw, copy, temp):
    """Decode one stream or file with no byte lost, and name the copy and the temp directory by a mark."""
    text = raw.decode("utf-8", "backslashreplace")
    for path, mark in ((temp, "<TEMP>"), (copy, "<COPY>")):
        plain = path.as_posix()
        drive = re.match(r"([A-Za-z]):(/.*)", plain)
        forms = {plain, str(path), str(path).replace("\\", "\\\\")} | ({f"/{drive[1]}{drive[2]}"} if drive else set())
        for form in sorted(forms, key=len, reverse=True):
            text = re.sub(re.escape(form), mark, text, flags=re.I)
    return text


def derive_left(copy, temp, before, after):
    """Return what a run left behind, from the scans around it, as sorted pairs of a name and its text.

    A path counts unless it was listed before the run and holds the same bytes now, so a rewrite and a repair of the
    altered file count too. The caller adds the entries of the index.
    """
    found = []
    for path in before[0].keys() | after[0].keys():
        now = after[0][path] if path in after[0] else read_content(copy / path)
        if path not in before[0] or before[0][path] != now:
            found.append((path, now))
    for path in before[1].keys() | after[1].keys():
        was, now = (scan[1].get(path, (None,))[0] for scan in (before, after))
        own = re.search(GIT_OWN, path)
        if was != now and (not own or None in (was, now)):
            found.append((re.sub(r"[0-9a-f]{8,}|\d+", "#", path), b"" if own and now is not None else now))
    printed = ((name.encode("utf-8", "backslashreplace").decode("utf-8"), data) for name, data in found)
    return sorted((f"{name}, removed", "") if data is None else (name, derive_text(data, copy, temp)) for name, data in printed)


def run_command(bench, side, argv, observed=True, limit=None):
    """Run one Python command in one copy with an empty temp directory, and return its reading.

    `limit` defaults to the later runs' bound. An unobserved run holds no counts, opens or lines.
    """
    copy = bench[side]
    bench["runs"] += 1
    folder = bench["work"] / f"r{bench['runs']}"
    temp, out = folder / "t", folder / "o"
    temp.mkdir(parents=True)
    out.mkdir()
    env = {key: value for key, value in os.environ.items() if not key.startswith(("GIT_", "IMPROVE_"))}
    env.pop("PYTHONPATH", None)
    env.update(TMP=str(temp), TEMP=str(temp), TMPDIR=str(temp), PYTHONDONTWRITEBYTECODE="1")
    if observed:
        env.update(PYTHONPATH=str(bench["observer"]), IMPROVE_OUT=str(out), IMPROVE_ROOT=str(copy))
    before = scan_copy(copy)
    start = time.perf_counter()
    code, stdout, stderr = run_bounded([sys.executable, *argv], copy, limit or bench["limit"] * PARAMS["later_runs"],
                                       env=env, text=False)
    seconds = time.perf_counter() - start
    after = scan_copy(copy)
    left, index = derive_left(copy, temp, before, after), ".git/index"
    # stat data moves the bytes of the index with no entry changed, so its entries are read, before and after it goes back
    staged = index in after[1] and before[1][index][0] != after[1][index][0]
    entries = [set(read_git_paths(copy, "ls-files", "-s", "-z", errors="backslashreplace"))] if staged else []
    # whatever stays in .git would serve the next run, or show in its listing of .git
    for name in after[1].keys() - before[1].keys():
        (copy / name).unlink(missing_ok=True)
    for name in sorted(after[2] - before[2]):
        if not remove_tree(name):
            raise Refused(f"a folder the run made cannot be removed: {pathlib.Path(name).relative_to(copy).as_posix()}")
    for name in before[2] - after[2]:
        os.makedirs(name, exist_ok=True)
    for name, (data, moment) in before[1].items():
        if after[1].get(name, (None,))[0] != data:
            (copy / name).unlink(missing_ok=True)  # first, so nothing is written through a link
            (copy / name).write_bytes(data)
            os.utime(copy / name, ns=(moment, moment))
    if staged:
        entries.append(set(read_git_paths(copy, "ls-files", "-s", "-z", errors="backslashreplace")))
        now, was = entries
        if was != now:
            lines = [f"- {row}" for row in sorted(was - now)] + [f"+ {row}" for row in sorted(now - was)]
            left = sorted([*left, (index, "\n".join(lines))])
    reading = {"exit": code, "stdout": derive_text(stdout, copy, temp), "stderr": derive_text(stderr, copy, temp),
               "left": left, "seconds": round(seconds, 3)}
    if observed:
        reading.update(spawn=0, open=0, opens={}, lines={})
        processes = 0
        for name in sorted(out.iterdir()):
            for line in name.read_text(encoding="utf-8", errors="surrogateescape").splitlines():
                kind, first, second = line.split("\t", 2)
                if kind == "count":
                    processes += 1
                    reading["spawn"] += int(first)
                    reading["open"] += int(second)
                elif kind == "file":
                    reading["opens"][second] = reading["opens"].get(second, 0) + int(first)
                else:
                    reading["lines"].setdefault(first, set()).update(map(int, second.split(",")))
        if code != "TIMEOUT" and not processes:
            raise Refused(f"the observer wrote nothing for: {' '.join(argv)}")
        reading["not_counted"] = max(0, reading["spawn"] - max(0, processes - 1))
    remove_tree(folder)
    return reading


def scan_durations(line):
    """Yield each printed duration of a line with its place: the line with every figure blanked, and its number in it."""
    if hits := list(re.finditer(DURATION, line)):
        shape = re.sub(r"\d+", "#", re.sub(DURATION, "<TIME>", line))
        yield from ((hit, (shape, n)) for n, hit in enumerate(hits))


def derive_clocks(runs):
    """The places at which runs of one side on one tree printed different durations."""
    seen = []
    for run in runs:
        found = {}
        for text in (run["stdout"], run["stderr"], *(text for _, text in run["left"])):
            for line in text.split("\n"):
                for hit, place in scan_durations(line):
                    found.setdefault(place, []).append(hit[0])
        seen.append(found)
    return frozenset(place for found in seen for place in found if any(other.get(place) != found[place] for other in seen))


def remove_clocks(text, clocks):
    """The text with each duration that stands at a place of `clocks` as a mark; every other one stays as printed."""
    lines = text.split("\n")
    for n, line in enumerate(lines if clocks else ()):
        for hit, place in reversed(list(scan_durations(line))):
            if place in clocks:
                lines[n] = lines[n][:hit.start()] + "<TIME>" + lines[n][hit.end():]
    return "\n".join(lines)


def scan_difference(old, new, clocks=frozenset()):
    """Return the first thing in which two readings differ, or None; the durations at the places in `clocks` do not count."""
    if old["exit"] != new["exit"]:
        return f"exit code: old {old['exit']}, new {new['exit']}"

    def scan_texts(was, now):
        """The first difference of two lists of (name, text) whose names are equal, or None."""
        for (name, a), (_, b) in zip(was, now):
            if a != b:
                a, b = a.split("\n"), b.split("\n")
                at = next((n for n, pair in enumerate(zip(a, b)) if pair[0] != pair[1]), min(len(a), len(b)))
                old_line, new_line = (rows[at][:300] if at < len(rows) else "(no line)" for rows in (a, b))
                return f"{name} line {at + 1}: old `{old_line}`, new `{new_line}`"
        return None
    streams = ([(name, remove_clocks(side[name], clocks)) for name in ("stdout", "stderr")] for side in (old, new))
    if found := scan_texts(*streams):
        return found
    # sorted without the clocks, since two files may share a name
    was, now = (sorted((name, remove_clocks(text, clocks)) for name, text in side["left"]) for side in (old, new))
    names = [collections.Counter(name for name, _ in side) for side in (was, now)]
    if extra := sorted(names[1] - names[0]):
        return f"left behind: {extra[0]}"
    if extra := sorted(names[0] - names[1]):
        return f"left behind by the old side alone: {extra[0]}"
    return scan_texts(was, now)


def derive_unfit(bench, run):
    """Why one run shows that its command does not qualify, or None."""
    status = [name for name, _ in run["left"] if not name.startswith(".git/")]
    if run["exit"] == "TIMEOUT":
        return f"it ran past {bench['limit']} s"
    if run["exit"]:
        return f"exit code {run['exit']}"
    return f"it leaves the copy changed: {status[0]}" if status else None


def measure_command(bench, side, argv):
    """Take three observed runs on the unaltered tree; return (readings, None) or (readings, why it does not qualify)."""
    remove_changes(bench, side)
    runs, reason = [], None
    while len(runs) < PARAMS["work_runs"] and not reason:
        print(f"prove: {side} · {' '.join(argv)} · run {len(runs) + 1}", file=sys.stderr, flush=True)
        run = run_command(bench, side, argv, limit=bench["limit"])
        runs.append(run)
        reason = derive_unfit(bench, run)
        if not reason and (difference := scan_difference(runs[0], run, derive_clocks([runs[0], run]))):
            reason = f"it does not repeat itself: {difference}"
    if reason:
        remove_changes(bench, side)
    return runs, reason


def read_run_files(bench, argv):
    """Return ({file: the lines of it that one leg ran on the unaltered old copy}, why the leg does not qualify or None).

    The leg runs once for a bench.
    """
    ran = bench.setdefault("ran", {})
    if tuple(argv) not in ran:
        print(f"prove: old · {' '.join(argv)} · which files does it run?", file=sys.stderr, flush=True)
        remove_changes(bench, "old")
        run = run_command(bench, "old", argv, limit=bench["limit"])
        ran[tuple(argv)] = run["lines"], derive_unfit(bench, run)
        if ran[tuple(argv)][1]:
            remove_changes(bench, "old")
    return ran[tuple(argv)]


def scan_legs(bench, path, legs, lines, add_passed):
    """Yield the words of each leg to grade for one gate file, and ask the next leg only when the next one is wanted.

    `lines` are its changed old code lines that count. A leg that ran a line in the body of a function that holds one comes
    at once, and so does each leg that ran the file where none stands in a function. The others come after the last leg was
    asked. `add_passed(path, argv, reason, qualifies)` takes a leg that is not graded.
    """
    text, body, asked, later = read_side_text(bench["old"], path) or "", set(), [], []
    functions = [node for node in ast.walk(ast.parse(text)) if isinstance(
        node, (ast.FunctionDef, ast.AsyncFunctionDef))] if lines else ()  # the outer one comes first
    for line in lines:
        held = [node for node in functions if min([node.lineno, *(mark.lineno for mark in node.decorator_list)]) <= line
                <= node.end_lineno]
        body.update(range(held[-1].body[0].lineno, held[-1].end_lineno + 1) if held else ())
    for leg in legs:
        argv = leg["argv"][1:]
        if leg.get("subject") != "repo" or not leg["argv"][0].startswith("python") or not argv or argv in asked:
            continue
        if len(asked) == PARAMS["legs_asked"]:
            break
        asked.append(argv)
        ran, reason = read_run_files(bench, argv)
        if reason or path not in ran:
            add_passed(path, argv, reason or f"it runs no line of {path}", not reason)
        elif body and body.isdisjoint(ran[path]):
            later.append(argv)
        else:
            yield argv
    yield from later


# --- the altered trees --------------------------------------------------------------------------------------------

def build_perturbations(copy, opened, argv):
    """Yield up to the bound of tries: (path, operation, new bytes or None), always the same for one command.

    A folder is drawn first and then a file in it, so a few settings files are not lost among thousands of records. No
    file is changed twice before each has been changed once.
    """
    tracked = set(read_git_paths(copy, "ls-files", "-z"))
    paths = sorted(p for p in opened if p in tracked and not re.search(PARAMS["code"], p)
                   and not (copy / p).is_symlink() and (copy / p).stat().st_size)
    chance, tried = random.Random(f"{PARAMS['seed']} {' '.join(argv)}"), set()
    for n in range(PARAMS["tries"] * 20 if paths else 0):
        if len(tried) == PARAMS["tries"]:
            return
        used, folders = {path for path, _ in tried}, {}
        for path in [path for path in paths if path not in used] or paths:
            folders.setdefault(tuple(path.split("/")[:-1][:2]), []).append(path)
        path, operation = chance.choice(folders[chance.choice(sorted(folders))]), OPERATIONS[(len(tried) + n) % len(OPERATIONS)]
        data = (copy / path).read_bytes()
        lines = data.splitlines(keepends=True)
        if operation == "deleted":
            made = None
        elif operation == "cut to half":
            made = data[:len(data) // 2]
        elif operation == "a line doubled":
            at = chance.randrange(len(lines))
            made = b"".join(lines[:at + 1] + lines[at:])
        elif operation == "two lines swapped":
            a, b = chance.randrange(len(lines)), chance.randrange(len(lines))
            lines[a], lines[b] = lines[b], lines[a]
            made = b"".join(lines)
        else:
            digits = [m.start() for m in re.finditer(rb"\d", data)]
            at = chance.choice(digits) if digits else 0
            made = data[:at] + str((int(data[at:at + 1]) + 1) % 10).encode() + data[at + 1:] if digits else data
        if made != data and (path, made) not in tried:
            tried.add((path, made))
            yield path, operation, made


def run_altered(bench, side, argv, path, made):
    """Return the reading of one command over a copy with one file altered, and put the copy back."""
    file = bench[side] / path
    file.unlink(missing_ok=True)  # first, so a link is replaced and nothing is written through it
    if made is not None:
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(made)
    run = run_command(bench, side, argv)
    remove_changes(bench, side)
    return run


def derive_red_fault(tree, path, lines, statements, read_deleted):
    """Return None where an altered tree made the old gate find something, or else the first condition it lacks.

    `lines` are the changed old code lines of the gate file at `path`, `statements` those of its old text, and `read_deleted`
    gives the gate's reading with an altered file deleted. Exit 1 alone is no finding: some gates refuse with it too.
    """
    run = tree["run"]
    if run["exit"] != 1:
        return "the old gate passes" if run["exit"] == 0 else "it refuses"
    if tree["operation"] in OPERATIONS[:2]:
        return "the file is gone or halved"
    ran = run["lines"].get(path, ())
    if not lines or not all(check_reached(line, statements, ran) for line in lines):
        return "a changed line did not run"
    found, gone = ([re.sub(DURATION, "<TIME>", side[name]) for name in ("stdout", "stderr")]
                   for side in (run, read_deleted(tree["path"])))
    return "it prints what it prints without the file" if found == gone else None


def read_old_side(bench, argv, changed=None):
    """Return the old command's readings on the unaltered tree and on the altered ones.

    `changed` is (path, changed old lines, statements) for a gate file. The walk stops at two moved trees, three in all and,
    for a gate file with a changed line, a planted red, which joins the three where it is not among them. The bench keeps
    each reading and never what a commit made of it, so a verdict does not depend on the commits graded before.
    """
    if tuple(argv) not in bench["kept"]:
        runs, reason = measure_command(bench, "old", argv)
        bench["kept"][tuple(argv)] = {"runs": runs, "clocks": derive_clocks(runs), "reason": reason, "tried": [], "deleted": {}}
    kept = bench["kept"][tuple(argv)]
    side = {**{key: kept[key] for key in ("runs", "clocks", "reason")}, "tried": 0, "unfit": 0, "moved": 0, "trees": [],
            "red": False if changed else None, "lacked": collections.Counter()}
    if kept["reason"]:
        return side

    def scan_trees():
        """Yield the trees already tried, then new ones; the perturbations are the same each time, so a count skips them."""
        yield from list(kept["tried"])
        for path, operation, made in itertools.islice(build_perturbations(bench["old"], kept["runs"][0]["opens"], argv),
                                                      len(kept["tried"]), None):
            tree = {"path": path, "operation": operation, "made": made, "run": run_altered(bench, "old", argv, path, made)}
            kept["tried"].append(tree)
            print(f"prove: old · {' '.join(argv)} · altered tree {len(kept['tried'])} · {path}, {operation}", file=sys.stderr,
                  flush=True)
            yield tree

    def read_deleted(path):
        """The kept reading with one file deleted, from a tried tree or from one run more."""
        if path not in kept["deleted"]:
            tried = (tree["run"] for tree in kept["tried"] if (tree["path"], tree["operation"]) == (path, OPERATIONS[0]))
            kept["deleted"][path] = next(tried, None) or run_altered(bench, "old", argv, path, None)
        return kept["deleted"][path]
    moved, still, red, wanted = [], [], None, bool(changed and changed[1])
    for tree in scan_trees():
        side["tried"] += 1
        run = tree["run"]
        if run["exit"] == "TIMEOUT" or "Traceback (most recent call last)" in run["stderr"]:
            side["unfit"] += 1  # a traceback prints line numbers, so an unchanged behaviour would read as changed
            side["lacked"]["it refuses"] += wanted
            continue
        (moved if scan_difference(kept["runs"][0], run, side["clocks"]) else still).append(tree)
        if wanted and red is None:
            if fault := derive_red_fault(tree, *changed, read_deleted):
                side["lacked"][fault] += 1
            else:
                red = tree
        if len(moved) >= PARAMS["trees_moved"] and len(moved + still) >= PARAMS["trees"] and (red or not wanted):
            break
    side["moved"] = len(moved)
    side["trees"] = (moved + still)[:PARAMS["trees"]]
    if red:
        side["red"] = True
        if not any(tree is red for tree in side["trees"]):
            side["trees"].append(red)
    return side


def run_new_side(bench, argv, old):
    """Return (the new readings over the old side's trees, the first difference or None), stopping at that difference."""
    runs, name = [], " ".join(argv)
    for n in range(PARAMS["work_runs"]):
        print(f"prove: new · {name} · run {n + 1}", file=sys.stderr, flush=True)
        runs.append(run_command(bench, "new", argv))
        if difference := scan_difference(old["runs"][0], runs[-1], old["clocks"]):
            return runs, f"{name} · the unaltered tree · {difference}"
    for tree in old["trees"]:
        print(f"prove: new · {name} · {tree['path']}, {tree['operation']}", file=sys.stderr, flush=True)
        runs.append(run_altered(bench, "new", argv, tree["path"], tree["made"]))
        if difference := scan_difference(tree["run"], runs[-1], old["clocks"]):
            return runs, f"{name} · {tree['path']}, {tree['operation']} · {difference}"
    return runs, None


# --- the measures -------------------------------------------------------------------------------------------------

def read_code_lines(text):
    """Return the numbers of the lines that hold code: no comment, no blank and no docstring."""
    skip, found = set(), set()
    for node in ast.walk(ast.parse(text)):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                skip.add((first.lineno, first.col_offset))
    idle = (tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER,
            tokenize.ENCODING)
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        if token.type not in idle and not (token.type == tokenize.STRING and token.start in skip):
            found.update(range(token.start[0], token.end[0] + 1))
    return found


def read_statements(text):
    """Return {line: (statement, enclosing definition names)}, each line under its innermost statement."""
    found = {}

    def add_statement(node, names):
        """Give a statement its lines, then let its children take theirs."""
        if isinstance(node, (ast.stmt, ast.excepthandler, ast.match_case)):
            first = min([node.pattern.lineno if isinstance(node, ast.match_case) else node.lineno]
                        + [d.lineno for d in getattr(node, "decorator_list", [])])
            last = node.body[-1].end_lineno if isinstance(node, ast.match_case) else node.end_lineno
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names = names + (node.name,)
            found.update(dict.fromkeys(range(first, last + 1), (node, names)))
        for child in ast.iter_child_nodes(node):
            add_statement(child, names)
    add_statement(ast.parse(text), ())
    return found


def check_reached(line, statements, ran):
    """Whether a run executed the statement that holds a line; a function's header needs its body to run."""
    node, _ = statements[line]
    if isinstance(node, (ast.Global, ast.Nonlocal)):
        return True
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return any(node.body[0].lineno <= n <= node.end_lineno for n in ran)
    return any(own in ran for own, (holder, _) in statements.items() if holder is node)


def read_hunks(bench, files):
    """Return {path: [(old start, old count, new start, new count)]} for each touched path, empty where none is shown.

    The options pin what the graded commit's attributes and the user's settings could change in the diff.
    """
    found, path = {file: [] for file in files}, None
    text = run_git(bench["new"], "diff-tree", "-r", "-p", "-U0", "--inter-hunk-context=0", "--text", "--no-textconv",
                   "--no-ext-diff", "--ignore-submodules=none", "--diff-algorithm=myers", "--indent-heuristic",
                   "--no-renames", "--no-color", "--src-prefix=a/", "--dst-prefix=b/", bench["sha"]["old"],
                   bench["sha"]["new"])[1].decode("utf-8", "replace")
    for line in text.split("\n"):
        if line.startswith("diff --git "):  # a quoted name matches no touched path, so that path keeps no hunk
            path = line[len("diff --git a/"):][:(len(line) - len("diff --git a/") - len(" b/")) // 2]
        elif (hit := re.match(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", line)) and path in found:
            found[path].append(tuple(1 if cell is None else int(cell) for cell in hit.groups()))
    return found


def read_side_text(copy, path):
    """The text of one file in a copy, or None where it is not there."""
    try:
        return (copy / path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def check_composed_lookup(text):
    """Whether a module may look a name up that it composes, or does not parse; a `getattr` with a literal name is none."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return True
    literal = {id(node.func) for node in ast.walk(tree) if isinstance(node, ast.Call) and len(node.args) > 1
               and isinstance(node.args[1], ast.Constant)}
    for node in ast.walk(tree):
        # `args.dir` is no use of `dir`, and `builtins.dir` is one
        plain = isinstance(node, ast.Attribute) and node.attr not in ("getmembers", "__dict__") and not (
            isinstance(node.value, ast.Name) and node.value.id == "builtins")
        name = "" if plain else getattr(node, "id", None) or getattr(node, "attr", None) or (
            node.name if isinstance(node, ast.alias) else "")
        if name in LOOKUPS or name == "getattr" and id(node) not in literal:
            return True
    return False


def check_unnamed(bench, path, names, old, standing):
    """Whether a removed definition that no run reached may go: nothing names it and nothing can compose its name, or could.

    `names` are the definitions around the line, `old` the parsed old module and `standing` the definitions of the new
    file. It is asked of the outermost definition, which has to be an undecorated one in the module's own body.
    """
    held = [node for node in old.body if names and getattr(node, "name", None) == names[0]]
    if not held or names[:1] in standing or any(node.decorator_list for node in held):
        return False
    if run_git(bench["new"], "grep", "-qwF", "-e", names[0], check=False)[0] != 1:
        return False
    words = [part for word in (*LOOKUPS, "getattr") for part in ("-e", word)]
    for copy in (bench["old"], bench["new"]):  # a commit can take the lookup out with what it found
        listed = read_git_paths(copy, "ls-files", "-z")
        tails = derive_tails({path, *(file for file in listed if re.search(PARAMS["code"], file))})
        # git picks the files to parse, and exits 1 where it finds none
        status, out = run_git(copy, "grep", "-lzwF", *words, "--", "*.py", check=False)
        if status > 1:
            raise Refused(f"git grep failed in {copy}")
        for file in filter(None, out.decode("utf-8", "replace").split("\0")):
            text = read_side_text(copy, file)
            if text is None or (file == path or path in scan_named(file, text, tails)) and check_composed_lookup(text):
                return False
    return True


def scan_unnamed(old, new):
    """Return the first definition of a module's own body that goes and that the rest of its old text does not name, or None."""
    try:
        was, now = ({n: names[0] for n, (_, names) in read_statements(text).items() if names} for text in (old, new))
    except (SyntaxError, ValueError):
        return None
    for name in dict.fromkeys(was.values()):
        rest = "\n".join(line for n, line in enumerate(old.split("\n"), 1) if was.get(n) != name)
        if name not in now.values() and not re.search(rf"\b{name}\b", rest):
            return name
    return None


def measure_reach(bench, hunks, old_runs, new_runs):
    """Return how many changed lines a run reached, and those it did not.

    A changed or removed old code line needs an old run, or a removed definition that check_unnamed excuses. Every added
    code line needs a new run. A file that is no Python counts as one line, reached when a run opened it.
    """
    changed, missed = 0, []
    for path, spans in hunks.items():
        if not spans:
            changed += 1
            missed.append(f"{path}, whose diff shows no line")
            continue
        if not path.endswith(".py"):
            changed += 1
            if re.search(PARAMS["code"], path) or not any(path in run["opens"] for run in old_runs + new_runs):
                missed.append(path)
            continue
        sides = []
        for side, runs in (("old", old_runs), ("new", new_runs)):
            text = read_side_text(bench[side], path) or ""
            try:
                sides.append((read_code_lines(text), read_statements(text),
                              set().union(*(run["lines"].get(path, ()) for run in runs))))
            except (SyntaxError, tokenize.TokenError):
                return {"changed": 1, "reached": 0, "missed": [f"{path}, which does not parse"]}
        (old_code, old_nodes, old_ran), (new_code, new_nodes, new_ran) = sides
        standing, module = {names for _, names in new_nodes.values()}, ast.parse(read_side_text(bench["old"], path) or "")
        excused = {}  # per outermost definition
        for old_at, old_count, new_at, new_count in spans:
            before = [n for n in range(old_at, old_at + old_count) if n in old_code]
            after = [n for n in range(new_at, new_at + new_count) if n in new_code]
            changed += len(before) + len(after)
            for line in before:
                if check_reached(line, old_nodes, old_ran):
                    continue
                names = old_nodes[line][1]
                if names[:1] not in excused:
                    excused[names[:1]] = check_unnamed(bench, path, names, module, standing)
                if not excused[names[:1]]:
                    missed.append(f"{path} old line {line}")
            missed += [f"{path} new line {line}" for line in after if not check_reached(line, new_nodes, new_ran)]
    return {"changed": changed, "reached": changed - len(missed), "missed": missed}


def measure_work(old_runs, new_runs, counts=COUNTS):
    """Return each count's readings and whether it is lower or higher by more than the old side's own spread."""
    found = {}
    for count in counts:
        old, new = [run[count] for run in old_runs], [run[count] for run in new_runs]
        spread = max(old) - min(old)
        found[count] = {"old": old, "new": new, "reading": "lower" if min(old) - max(new) > spread else
                        "higher" if min(new) - max(old) > spread else "same"}
    return found


def measure_pairs(run_side):
    """Time old and new in alternating pairs; `run_side` runs one side and returns its seconds."""
    pairs = []
    for n in range(PARAMS["pairs"]):
        order = ("old", "new") if n % 2 == 0 else ("new", "old")
        taken = {side: run_side(side) for side in order}
        pairs.append({"first": order[0], **taken, "difference": round(taken["new"] - taken["old"], 3)})
        if {pair["difference"] < 0 for pair in pairs} == {True, False}:
            break  # one pair has gone each way, so no interval over these pairs can clear zero
    differences = [pair["difference"] for pair in pairs]
    chance = random.Random(PARAMS["seed"])
    medians = sorted(statistics.median(chance.choices(differences, k=len(differences))) for _ in range(PARAMS["resamples"]))
    tail = (1 - PARAMS["interval"]) / 2
    interval = [medians[int(tail * len(medians))], medians[math.ceil((1 - tail) * len(medians)) - 1]]
    faster = len(pairs) == PARAMS["pairs"] and interval[1] < 0
    return {"pairs": pairs, "median": statistics.median(differences), "interval": interval,
            "reading": "faster" if faster else "not-shown"}


def measure_speed(bench, argv):
    """Time one command on both sides; each timed run has to do the work of the kept old one."""
    remove_changes(bench, "old")
    remove_changes(bench, "new")
    kept = bench["kept"][tuple(argv)]

    def run_side(side):
        """One timed, unobserved run of a side."""
        print(f"prove: {side} · {' '.join(argv)} · timed", file=sys.stderr, flush=True)
        run = run_command(bench, side, argv, observed=False)
        if difference := scan_difference(kept["runs"][0], run, kept["clocks"]):
            raise Changed(f"{' '.join(argv)} · a timed run of the {side} side · {difference}")
        return bench["clock"](side) if "clock" in bench else run["seconds"]
    return {"command": " ".join(argv), **measure_pairs(run_side)}


def measure_size(texts):
    """Return code lines removed less added over (old, new) texts of Python files, the other lines apart."""
    code = other = 0
    for old, new in texts:
        for text, sign in ((old, 1), (new, -1)):
            if text:
                try:
                    lines = len(read_code_lines(text))
                except (SyntaxError, tokenize.TokenError):  # reach has already refused the commit
                    lines = len(text.splitlines())
                code += sign * lines
                other += sign * (len(text.splitlines()) - lines)
    return {"code_lines": code, "other_lines": other}


def derive_verdict(found, settled):
    """Return (verdicts, reason): the first verdict that applies, the proven ones combined.

    `settled` maps does-not-apply, behaviour-changed and unproven to the reason met for it, where one was met.
    """
    for verdict in ("does-not-apply", "behaviour-changed", "unproven"):
        if verdict in settled:
            return [verdict], settled[verdict]
    work = [(" ".join(row["argv"]), count, cell["reading"]) for row in found["commands"] for count, cell in row["work"].items()]
    higher = [f"{count} is higher for {command}" for command, count, reading in work if reading == "higher"]
    if higher:
        return ["no-gain"], higher[0]
    held = [(found["speed"] or {}).get("reading") == "faster", any(reading == "lower" for *_, reading in work),
            found["size"]["code_lines"] > 0]
    verdicts = [name for name, holds in zip(PROVEN, held) if holds]
    return (verdicts, "each part of the proof holds") if verdicts else (["no-gain"], "no speed, count or size is better")


# --- the verb -----------------------------------------------------------------------------------------------------

def measure_commit(repo, commit, work=None, limit=None, timed=False, bench=None):
    """Grade one commit against its parent and return the object `--json` prints.

    `bench` is one a caller built at the same parent; it is used again, with its old readings, and stays.
    """
    sha, parent, files, kind, claims = read_commit(repo, commit)
    memory = read_memory_root(lambda name: read_texts(repo, [f"{parent}:{name}"])[0])
    limit = bench["limit"] if bench else limit or PARAMS["limit_seconds"]
    found = {"commit": sha, "parent": parent, "class": kind, "claims": claims, "verdicts": [], "proven": False, "reason": "",
             "files": files, "gate": [], "chains": {}, "manifest": None, "commands": [], "passed_over": [], "reach": None,
             "size": None, "speed": None, "owed": [], "not_counted": 0, "node": platform.node(), "python": platform.python_version(),
             "params": {**PARAMS, "limit_seconds": limit}}
    settled, reaching = {}, {}

    def run_steps(bench):
        """Fill `found` step by step; a changed behaviour or a file with no command stops it."""
        legs = read_manifest(bench)
        found["manifest"] = MANIFEST if legs is not None else None
        if legs is None:
            print(f"prove: the parent has no {MANIFEST} · commands by --check alone, gate files by name alone",
                  file=sys.stderr, flush=True)
        if "gates" not in bench:
            bench["gates"] = read_gates(bench["repo"], bench["sha"]["old"], legs)
        chains, names = bench["gates"]
        gates = found["gate"] = [path for path in files if path in chains]
        found["chains"] = {path: list(chains[path]) for path in gates}
        found["owed"] = derive_owed_suites(files, legs)
        candidates = read_commands(bench, files)
        scripts = [path for path in gates if path.endswith(".py")]
        for path in scripts:
            old, new = (read_side_text(bench[side], path) or "" for side in ("old", "new"))
            if constant := scan_constant(old, new):
                at = ", ".join(f"{side} line {line}" for side, line in zip(("old", "new"), constant) if line)
                settled.setdefault("does-not-apply", f"it changes a constant of a gate file: {path} {at}")
            if name := scan_unnamed(old, new):
                settled.setdefault("unproven", f"no planted red for {path}: {name} goes, and the rest of "
                                    "the file does not name it")
        if settled:
            return
        hunks, changed_lines, lacked = read_hunks(bench, files), {}, collections.defaultdict(collections.Counter)
        for path in gates:
            text = read_side_text(bench["old"], path) or ""
            try:
                code, statements = read_code_lines(text), read_statements(text)
            except (SyntaxError, tokenize.TokenError):  # the reach step refuses the commit
                code, statements = (), {}
            lines = [n for at, count, *_ in hunks[path] for n in range(at, at + count) if n in code]
            changed_lines[path] = path, lines, statements
        lost, walks, nearest = {}, {}, {}

        def add_passed(path, argv, reason, qualifies=False):
            """List a command that is no grading command; the first leg of a file that does not qualify is told in the reason."""
            found["passed_over"].append({"path": path, "argv": argv, "reason": reason})
            if not qualifies and argv not in candidates[path]:
                lost.setdefault(path, f" · {' '.join(argv)}: {reason}")
        for path in scripts:
            reaching[path] = derive_reaching_legs(names, legs, path)
            walks[path] = scan_legs(bench, path, [leg for leg in reaching[path] if leg["argv"][1:] not in candidates[path]],
                                    changed_lines[path][1], add_passed)
            if not candidates[path] and (argv := next(walks[path], None)):
                nearest[path] = argv
        bare = [path for path in files if re.search(PARAMS["code"], path) and not candidates[path] and path not in nearest]
        if bare or not nearest and not any(candidates.values()):
            settled["unproven"] = f"no command exercises {', '.join(bare) or f'the change to {files[0]}'}" + next(
                (lost[path] for path in bare if path in lost), "")
            return
        old_runs, new_runs = [], []
        for path in files:
            enough, taken, weak = False, 0, []
            legs_left = itertools.chain([nearest[path]] if path in nearest else (), walks.get(path, ()))
            for argv, near in itertools.chain(((argv, False) for argv in candidates[path]), ((argv, True) for argv in legs_left)):
                old = read_old_side(bench, argv, changed_lines.get(path))
                if old["reason"]:
                    add_passed(path, argv, old["reason"])
                    continue
                shown = f"{old['moved']} of {old['tried']} altered trees changed the old output, {PARAMS['trees_moved']} are needed"
                meets = old["moved"] >= PARAMS["trees_moved"] and len(old["trees"]) >= PARAMS["trees"]
                # a leg that shows too little is compared like the others, and takes no proof away
                row = None if near and not meets else {
                    "path": path, "argv": argv, "seconds": max(run["seconds"] for run in old["runs"]),
                    "trees": {"tried": old["tried"], "unfit": old["unfit"], "moved": old["moved"],
                              "used": [{"path": tree["path"], "operation": tree["operation"], "exit": tree["run"]["exit"]}
                                       for tree in old["trees"]]},
                    "red": old["red"], "work": {}}
                if row:
                    lacked[path] += old["lacked"]
                    found["commands"].append(row)
                else:
                    add_passed(path, argv, shown, True)
                    weak.append(f"{' '.join(argv)} · {shown}")
                runs, difference = run_new_side(bench, argv, old)
                if row:
                    found["not_counted"] = max([found["not_counted"], *(run["not_counted"] for run in runs)])
                if difference:
                    settled["behaviour-changed"] = difference
                    return
                if row:
                    row["work"] = measure_work(old["runs"], runs[:PARAMS["work_runs"]])
                    old_runs += old["runs"] + [tree["run"] for tree in old["trees"]]
                    new_runs += runs
                    enough, taken = enough or meets, taken + near
                    if not meets:
                        settled.setdefault("unproven", f"{' '.join(argv)} · {shown}")
                # beside a complete proof as many legs that show too little are compared as there are places
                if near and (taken == PARAMS["reaching_legs"] or enough and len(weak) >= PARAMS["reaching_legs"]):
                    break
            if (candidates[path] or path in nearest) and not any(row["path"] == path for row in found["commands"]):
                why = next((f": {row['reason']}" for row in found["passed_over"]
                            if row["path"] == path and row["argv"] in candidates[path]), "")
                settled.setdefault("unproven", (weak[0] if weak else f"no command of {path} qualifies{why}") + lost.get(path, ""))
        reach = found["reach"] = measure_reach(bench, hunks, old_runs, new_runs)
        if reach["missed"]:
            settled.setdefault("unproven", f"no run reached {reach['missed'][0]}")
        for path in gates:
            if not any(row["path"] == path and row["red"] for row in found["commands"]):
                why = ", ".join(f"{count} {words}" for words, count in lacked[path].most_common())
                settled.setdefault("unproven", f"no planted red for {path}: " + (
                    "the commit changes no old line of it" if not changed_lines[path][1] else why or "no tree could be altered"))
        found["size"] = measure_size([(read_side_text(bench["old"], path), read_side_text(bench["new"], path))
                                      for path in files if path.endswith(".py")])
        higher = any(cell["reading"] == "higher" for row in found["commands"] for cell in row["work"].values())
        if (timed or "speed" in re.split(r"[,\s]+", claims)) and "unproven" not in settled and not higher:
            try:
                found["speed"] = measure_speed(bench, max(found["commands"], key=lambda row: row["seconds"])["argv"])
            except Changed as err:
                settled["behaviour-changed"] = str(err)

    judging = [path for path in files if check_judging_file(path, memory)]
    if judging or not files:
        settled["does-not-apply"] = f"it edits a file that judges it: {judging[0]}" if judging else "the commit changes nothing"
    elif bench:
        if bench["sha"]["old"] != parent:
            raise Refused(f"the bench is not at the parent {parent[:10]}")
        bench["sha"]["new"] = sha
        remove_changes(bench, "new")
        run_steps(bench)
    else:
        base = pathlib.Path(work or tempfile.gettempdir()).resolve()
        check_work(repo, base)  # before the directory is made, since that would write into the repository
        base.mkdir(parents=True, exist_ok=True)
        with build_scratch_dir(str(base / "p")) as made:
            run_steps(build_bench(repo, made, parent, sha, limit))
        if os.path.lexists(made):
            print(f"prove: the work directory could not be removed: {made}", file=sys.stderr, flush=True)
    found["verdicts"], found["reason"] = derive_verdict(found, settled)
    found["proven"] = found["verdicts"][0] in PROVEN
    for path, legs in reaching.items():
        graded = [row["argv"] for row in found["commands"] if row["path"] == path]
        if left := sum(leg["argv"][1:] not in graded for leg in legs):
            found["owed"].append(f"legs: {left} more reach {path}")
    if "does-not-apply" not in settled and not found["speed"] and (
            re.search(TIMED_CLASSES, kind) or "proven-less-work" in found["verdicts"]):
        found["owed"].append("timing")
    return found


def render_plain(text):
    """One line of text with each run of control characters as one space."""
    return re.sub(r"[\x00-\x1f\x7f-\x9f\u2028\u2029]+", " ", text)


def render_line(found):
    """The one line a person reads, with no control character in it; it says what made each gate file one."""
    gates = "; ".join(" <- ".join(found["chains"][path]) for path in found["gate"])
    return render_plain(f"prove: {found['commit'][:10]} · {' + '.join(found['verdicts'])}{gates and f' · gate: {gates}'} · "
                        f"{found['reason']} · owed: {', '.join(found['owed']) or 'none'} · "
                        f"not counted: {found['not_counted']} child(ren) not Python")


def main():
    """Grade the commit the arguments name and return the exit status."""
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace", newline="\n")
    parser = argparse.ArgumentParser(description="grade one commit against its parent")
    parser.add_argument("commit", help="a revision that names one commit with exactly one parent")
    parser.add_argument("--repo", default=".", help="the repository that holds the commit (default: here)")
    parser.add_argument("--work", help="where the run's own directory is made (default: the system temp directory)")
    parser.add_argument("--limit", type=int, default=PARAMS["limit_seconds"],
                        help="seconds an old run may take for its command to qualify (default: %(default)s)")
    parser.add_argument("--time", action="store_true", help="time the change even where the commit claims no speed")
    parser.add_argument("--json", action="store_true", help="print one JSON object")
    args = parser.parse_args()
    try:
        if args.limit < 1:
            raise Refused("--limit has to be at least 1")
        found = measure_commit(args.repo, args.commit, args.work, args.limit, args.time)
    except (Refused, OSError) as err:
        # under --json stdout holds the object or nothing
        print(f"prove: REFUSING · {err}", file=sys.stderr if args.json else sys.stdout)
        return 2
    print(json.dumps(found, indent=1, ensure_ascii=False) if args.json else render_line(found))
    return 0 if found["proven"] else 1


if __name__ == "__main__":
    sys.exit(main())
