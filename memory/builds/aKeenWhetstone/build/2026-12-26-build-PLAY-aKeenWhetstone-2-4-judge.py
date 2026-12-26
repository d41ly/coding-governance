# **Serves:** log PLAY-aKeenWhetstone-2
# **Caused-by:** PLAY-aKeenWhetstone-2
"""Prove or reject one improvement at a time: each commit of an arm, graded alone against the base.

    python <this file> --pick <replay.json> --clone <dir> --work <dir>    apply the subject rule; print JSON
    python <this file> --pick <replay.json> --list                        print the candidates and start nothing
    python <this file> --profile <path> --clone <dir> --work <dir>        what arm M is shown for one picked file
    python <this file> --grade <pick.json> --arm <T, W or M> --clone <dir> --base <sha> --work <dir> [--no-commits]
                                                                          print one JSON object, the arm's verdicts
    python <this file> --selftest                                         grade planted commits, one line per plant

The clone is read and never written. The runs happen in copies under --work, which has to be a short path outside
the repository and may be shared by the arms: the old side of each command is kept there, and so is each graded
commit, so a stopped run goes on. --pick also leaves its result at <work>/pick.json, where --profile reads it.
--no-commits says that the arm really returned no commit; without it an empty range is refused.

Exit 2 with a REFUSING line means nothing was graded.

What it does NOT see:
- a child that is not Python is neither counted nor followed, and a Python child that ignores PYTHONPATH or is
  killed is not seen either;
- a command that counts its own source reads as changed;
- a time holds for this node only;
- a lambda, a comprehension and a one-line compound statement count as reached when their statement is;
- a changed line of a shell or JavaScript file is never reached, because only Python lines are recorded;
- a file left outside the copy and outside the run's temp directory.

The self-test's timed plants run for real and are timed by a fixed clock, so it does not see how noise moves a time.
"""
import argparse
import ast
import base64
import hashlib
import io
import json
import math
import os
import pathlib
import platform
import pstats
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

PARAMS = {
    "seed": 20261226,
    "subjects": 4,
    "pick_limit_seconds": 300,
    "run_limit_seconds": 900,
    "work_runs": 3,
    "trees": 3,
    "trees_moved": 2,
    "tries": 12,
    "pairs": 5,
    "resamples": 10000,
    "interval": 0.95,
    "profile_rows": 25,
    "code": r"\.(py|js|mjs|cjs|ts|sh|ps1)$|^\.githooks/",
    "banned": r"selftest|\.test\.|fixture|test_|waiver|baseline|^memory/project/[^/]+\.txt$",
    "gate": r"^(tools/gate-legs\.json$|tools/run-gates/|\.githooks/|\.github/)|(^|/)check[-_][^/]*$",
}
# the one declared list of volatile text; <COPY> and <TEMP> are replaced by path before these apply
NORMALISE = (
    (r"\b(?:\d+h)?\d+m\d+s\b", "<TIME>"),
    (r"\b\d+(?:\.\d+)? ?(?:ms|s|secs?|seconds?)\b", "<TIME>"),
)
OPERATIONS = ("deleted", "cut to half", "a line doubled", "two lines swapped", "a digit changed")
COUNTS = ("spawn", "open")
PROVEN = ("proven-faster", "proven-less-work", "proven-smaller")
HERE = pathlib.Path(__file__).resolve()

OBSERVER = '''\
"""Loaded by each Python process of an observed run: counts starts and opens, and lists files and lines."""
import atexit, os, sys, time
out, root = os.environ.get("JUDGE_OUT"), os.environ.get("JUDGE_ROOT")
if out and root:
    root = os.path.normcase(os.path.abspath(root)) + os.sep
    start = os.getcwd()
    starts = {"_winapi.CreateProcess" if sys.platform == "win32" else "subprocess.Popen", "os.system", "os.spawn",
              "os.exec", "os.posix_spawn", "os.startfile"}
    state = {"on": True, "spawn": 0, "open": 0}
    files, lines = set(), {}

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
                    files.add(path)

    def write():
        state["on"] = False
        name = "%d-%d.txt" % (os.getpid(), time.time_ns())
        with open(os.path.join(out, name), "w", encoding="utf-8", errors="surrogateescape", newline="\\n") as handle:
            handle.write("count\\t%d\\t%d\\t%.4f\\n" % (state["spawn"], state["open"], time.process_time()))
            for path in sorted(files):
                handle.write("file\\t%s\\n" % path)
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

        sys.monitoring.use_tool_id(tool, "judge")
        sys.monitoring.register_callback(tool, sys.monitoring.events.LINE, reach)
        sys.monitoring.set_events(tool, sys.monitoring.events.LINE)
    atexit.register(write)
    sys.addaudithook(watch)
'''


class Refused(Exception):
    """Nothing can be graded; the text says why."""


def run_git(repo, *args, stdin=None, check=True):
    """Return the finished git command, or refuse with its error."""
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    done = subprocess.run(["git", "-C", str(repo), "-c", "core.quotepath=off", *args], input=stdin,
                          capture_output=True, env=env)
    if check and done.returncode:
        raise Refused(f"git {args[0]} failed in {repo}: {done.stderr.decode('utf-8', 'replace').strip()[:300]}")
    return done


def read_git(repo, *args):
    """The stripped text a git command prints."""
    return run_git(repo, *args).stdout.decode("utf-8", "replace").strip()


def load_json(path):
    """Return the first JSON object of a file, or refuse with its path."""
    try:
        return json.JSONDecoder().raw_decode(pathlib.Path(path).read_text(encoding="utf-8-sig").lstrip())[0]
    except (OSError, ValueError) as err:
        raise Refused(f"cannot read {path}: {err}") from None


def write_json(path, value):
    """Write a JSON file whole or not at all."""
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_suffix(".part")
    part.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
    os.replace(part, path)


def derive_digest(*parts):
    """A short key over texts and this script's own bytes."""
    return hashlib.sha256(json.dumps(parts).encode() + HERE.read_bytes()).hexdigest()[:20]


def remove_tree(path):
    """Delete a directory, its read-only files too; one that a live process still holds stays."""
    def remove_locked(call, name, _):
        """Make the file writable and try once more."""
        try:
            os.chmod(name, 0o700)
            call(name)
        except OSError:
            pass
    shutil.rmtree(path, onexc=remove_locked)


class Changed(Exception):
    """A timed run did not do the work of the kept old run; the text holds the difference."""


# --- copies and runs ----------------------------------------------------------------------------------------------

def build_bench(clone, work, base):
    """Return the two copies of the base under `work`, made where they are missing."""
    if not hasattr(sys, "monitoring"):
        raise Refused("this Python has no sys.monitoring; the judge needs 3.12 or newer")
    clone, work = pathlib.Path(clone).resolve(), pathlib.Path(work).resolve()
    if read_git(clone, "status", "--porcelain"):
        raise Refused(f"the clone is not clean: {clone}")
    if work == clone or clone in work.parents:
        raise Refused("--work lies inside the clone")
    sha = read_git(clone, "rev-parse", "--verify", base + "^{commit}")
    bench = {"clone": clone, "work": work, "base": sha, "runs": 0}
    for side in ("old", "new"):
        copy = bench[side] = work / sha[:8] / side
        if not (copy.parent / f"{side}.ready").exists():
            remove_tree(copy) if copy.exists() else copy.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["git", "init", "-q", "-b", "main", str(copy)], check=True, capture_output=True)
            objects = read_git(clone, "rev-parse", "--path-format=absolute", "--git-path", "objects")
            (copy / ".git/objects/info/alternates").write_text(objects + "\n", encoding="utf-8", newline="\n")
            # both copies know the base under the same names, and neither knows the arm's commits
            for ref in ("refs/heads/main", "refs/remotes/origin/main"):
                run_git(copy, "update-ref", ref, sha)
            run_git(copy, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/main")
            run_git(copy, "reset", "-q", "--hard", sha)
            (copy.parent / f"{side}.ready").write_text(sha, encoding="utf-8")
        remove_changes(copy)  # a run that was stopped may have left it changed
    observer = work / "observer"
    observer.mkdir(parents=True, exist_ok=True)
    (observer / "sitecustomize.py").write_text(OBSERVER, encoding="utf-8", newline="\n")
    bench["observer"] = observer
    return bench


def remove_changes(copy):
    """Put a copy back at the base with nothing beside it."""
    run_git(copy, "reset", "-q", "--hard", "HEAD")
    run_git(copy, "clean", "-ffdxq")


def scan_copy(copy):
    """Return (status lines, files in .git that are not objects), what a run can leave behind."""
    status = run_git(copy, "status", "--porcelain", "-uall", "--ignored").stdout.decode("utf-8", "replace").splitlines()
    inside = set()
    for folder, names, files in os.walk(copy / ".git"):
        if pathlib.Path(folder) == copy / ".git":
            names.remove("objects")
        inside.update(os.path.join(folder, name) for name in files)
    return set(status), inside


def derive_text(raw, copy, temp):
    """Decode one output stream and take the declared volatile text out of it."""
    text = raw.decode("utf-8", "replace").replace("\r\n", "\n")
    for path, mark in ((temp, "<TEMP>"), (copy, "<COPY>")):
        plain = path.as_posix()
        drive = re.match(r"([A-Za-z]):(/.*)", plain)
        forms = {plain, str(path), str(path).replace("\\", "\\\\")} | ({f"/{drive[1]}{drive[2]}"} if drive else set())
        for form in sorted(forms, key=len, reverse=True):
            text = re.sub(re.escape(form), mark, text, flags=re.I)
    for pattern, mark in NORMALISE:
        text = re.sub(pattern, mark, text)
    return text


def run_command(bench, side, argv, observed=True, limit=None, before=None):
    """Run one command in one copy with an empty temp directory, and return its reading."""
    copy, limit = bench[side], limit or PARAMS["run_limit_seconds"]
    bench["runs"] += 1
    folder = bench["work"] / f"r{os.getpid()}-{bench['runs']}"
    temp, out = folder / "t", folder / "o"
    temp.mkdir(parents=True)
    out.mkdir()
    env = {key: value for key, value in os.environ.items() if not key.startswith(("GIT_", "JUDGE_"))}
    env.pop("PYTHONPATH", None)
    env.update(TMP=str(temp), TEMP=str(temp), TMPDIR=str(temp), PYTHONDONTWRITEBYTECODE="1")
    if observed:
        env.update(PYTHONPATH=str(bench["observer"]), JUDGE_OUT=str(out), JUDGE_ROOT=str(copy))
    before = before or scan_copy(copy)
    with open(folder / "stdout", "wb") as stdout, open(folder / "stderr", "wb") as stderr:
        start = time.perf_counter()
        child = subprocess.Popen([sys.executable, *argv], cwd=copy, env=env, stdin=subprocess.DEVNULL, stdout=stdout,
                                 stderr=stderr, start_new_session=os.name != "nt")
        try:
            code = child.wait(limit)
        except subprocess.TimeoutExpired:
            code = "timed out"
            if os.name == "nt":
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(child.pid)], capture_output=True)
            else:
                os.killpg(child.pid, signal.SIGKILL)
            child.wait()
        seconds = time.perf_counter() - start
    after = scan_copy(copy)
    fresh = after[1] - before[1]
    left = sorted(after[0] - before[0]) + sorted(
        re.sub(r"[0-9a-f]{8,}|\d+", "#", os.path.relpath(name, copy).replace(os.sep, "/")) for name in fresh)
    for name in fresh:  # a file kept in .git would serve the next run
        pathlib.Path(name).unlink(missing_ok=True)
    reading = {"exit": code, "stdout": derive_text((folder / "stdout").read_bytes(), copy, temp),
               "stderr": derive_text((folder / "stderr").read_bytes(), copy, temp), "left": left,
               "seconds": round(seconds, 3)}
    if observed:
        reading.update(spawn=0, open=0, cpu=0.0, files=set(), lines={}, processes=0)
        for name in sorted(out.iterdir()):
            for line in name.read_text(encoding="utf-8", errors="surrogateescape").splitlines():
                kind, *cells = line.split("\t")
                if kind == "count":
                    reading["processes"] += 1
                    reading["spawn"] += int(cells[0])
                    reading["open"] += int(cells[1])
                    reading["cpu"] = round(reading["cpu"] + float(cells[2]), 3)
                elif kind == "file":
                    reading["files"].add(cells[0])
                else:
                    reading["lines"].setdefault(cells[0], set()).update(map(int, cells[1].split(",")))
        if code != "timed out" and not reading["processes"]:
            raise Refused(f"the observer wrote nothing for: {' '.join(argv)}")
    remove_tree(folder)
    return reading


def scan_difference(old, new):
    """Return the first thing in which two readings differ, or None."""
    if old["exit"] != new["exit"]:
        return f"exit code: old {old['exit']}, new {new['exit']}"
    for stream in ("stdout", "stderr"):
        if old[stream] != new[stream]:
            a, b = old[stream].split("\n"), new[stream].split("\n")
            at = next((n for n, pair in enumerate(zip(a, b)) if pair[0] != pair[1]), min(len(a), len(b)))
            old_line, new_line = (rows[at][:300] if at < len(rows) else "(no line)" for rows in (a, b))
            return f"{stream} line {at + 1}: old `{old_line}`, new `{new_line}`"
    extra = [name for name in new["left"] if name not in old["left"]]
    return f"left behind: {extra[0]}" if extra else None


# --- the old side -------------------------------------------------------------------------------------------------

def build_perturbations(copy, opened, argv):
    """Yield up to the bound of tries: (path, operation, new bytes or None), always the same for one command.

    A folder is drawn first and then a file in it, so a few settings files are not lost among thousands of records. No
    file is changed twice before each has been changed once.
    """
    tracked = set(read_git(copy, "ls-files").splitlines())
    paths = sorted(p for p in opened if p in tracked and not re.search(PARAMS["code"], p) and (copy / p).stat().st_size)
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


def write_perturbation(copy, path, made):
    """Put one perturbed file into a copy."""
    if made is None:
        (copy / path).unlink()
    else:
        (copy / path).write_bytes(made)


def read_old_side(bench, argv):
    """Return the old command's readings on the base tree and its perturbed trees, taken once and kept."""
    kept = bench["work"] / "kept" / f"{derive_digest(bench['base'], argv)}.json"
    if kept.exists():
        side = json.loads(kept.read_text(encoding="utf-8"))
    else:
        copy = bench["old"]
        remove_changes(copy)
        before = scan_copy(copy)
        runs = [run_command(bench, "old", argv, before=before) for _ in range(PARAMS["work_runs"])]
        side = {"runs": runs, "trees": [], "tried": 0, "unfit": 0, "moved": 0,
                "unsteady": next(filter(None, (scan_difference(runs[0], run) for run in runs[1:])), None)}
        if any(run["exit"] == "timed out" for run in runs):
            raise Refused(f"the old command ran past {PARAMS['run_limit_seconds']} s: {' '.join(argv)}")
        still = []
        for path, operation, made in build_perturbations(copy, runs[0]["files"], argv) if not side["unsteady"] else ():
            write_perturbation(copy, path, made)
            run = run_command(bench, "old", argv)
            remove_changes(copy)
            side["tried"] += 1
            if run["exit"] == "timed out" or "Traceback (most recent call last)" in run["stderr"]:
                side["unfit"] += 1  # a traceback prints line numbers, so an unchanged behaviour would read as changed
                continue
            tree = {"path": path, "operation": operation, "run": run, "moved": bool(scan_difference(runs[0], run)),
                    "made": None if made is None else base64.b64encode(made).decode()}
            (side["trees"] if tree["moved"] else still).append(tree)
            if len(side["trees"]) >= PARAMS["trees_moved"] and len(side["trees"] + still) >= PARAMS["trees"]:
                break
        side["moved"] = len(side["trees"])
        side["trees"] = (side["trees"] + still)[:PARAMS["trees"]]
        for run in runs + [tree["run"] for tree in side["trees"]]:
            run["files"] = sorted(run["files"])
            run["lines"] = {path: sorted(seen) for path, seen in run["lines"].items()}
        write_json(kept, side)
    return side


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


def read_hunks(copy):
    """Return {path: [(old start, old count, new start, new count)]} of what a copy changes against its HEAD."""
    found, path = {}, None
    text = run_git(copy, "diff", "-U0", "--no-renames", "--no-ext-diff", "--no-color", "--src-prefix=a/", "--dst-prefix=b/",
                   "HEAD").stdout.decode("utf-8", "replace")
    for line in text.split("\n"):
        if line.startswith("diff --git a/"):
            name = line[len("diff --git a/"):]
            path = name[:(len(name) - len(" b/")) // 2]
            found[path] = []
        elif hit := re.match(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", line):
            found[path].append(tuple(1 if cell is None else int(cell) for cell in hit.groups()))
    return found


def read_side_text(copy, path):
    """The text of one file in a copy, or None where it is not there."""
    try:
        return (copy / path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def measure_reach(bench, hunks, old_runs, new_runs):
    """Return how many changed lines a run reached, those it did not, and the functions the change is in.

    A changed or removed old code line needs an old run, or a removed definition whose name stands nowhere else. A
    hunk that only adds code has no old line, so one of its added lines needs a new run.
    """
    def read_runs(runs, key, path):
        """Whether a run opened a path, or the lines of it that the runs executed."""
        if key == "files":
            return any(path in run["files"] for run in runs)
        return set().union(*(run["lines"].get(path, ()) for run in runs))
    changed, missed, functions = 0, [], set()
    for path, spans in hunks.items():
        if not path.endswith(".py"):
            changed += 1
            if re.search(PARAMS["code"], path) or not (read_runs(old_runs, "files", path) or read_runs(new_runs, "files", path)):
                missed.append(path)
            continue
        sides = []
        for side, runs in (("old", old_runs), ("new", new_runs)):
            text = read_side_text(bench[side], path) or ""
            try:
                sides.append((read_code_lines(text), read_statements(text), read_runs(runs, "lines", path)))
            except (SyntaxError, tokenize.TokenError):
                return {"changed": 1, "reached": 0, "missed": [f"{path} does not parse"], "functions": []}
        (old_code, old_nodes, old_ran), (new_code, new_nodes, new_ran) = sides
        standing = {names for _, names in new_nodes.values()}
        for old_at, old_count, new_at, new_count in spans:
            before = [n for n in range(old_at, old_at + old_count) if n in old_code]
            after = [n for n in range(new_at, new_at + new_count) if n in new_code]
            functions |= {f"{path}:{'.'.join(names)}" for lines, nodes in ((before, old_nodes), (after, new_nodes))
                          for names in (nodes[n][1] for n in lines) if names}
            changed += len(before) or bool(after)
            for line in before:
                gone = [names[-1] for names in (old_nodes[line][1][:n] for n in range(1, len(old_nodes[line][1]) + 1))
                        if names not in standing]
                if not check_reached(line, old_nodes, old_ran) and not any(
                        run_git(bench["new"], "grep", "-qwF", "-e", name, check=False).returncode == 1 for name in gone):
                    missed.append(f"{path} old line {line}")
            if after and not before and not any(check_reached(line, new_nodes, new_ran) for line in after):
                missed.append(f"{path} new line {after[0]}")
    return {"changed": changed, "reached": changed - len(missed), "missed": missed, "functions": sorted(functions)}


def measure_work(old_runs, new_runs):
    """Return each count's readings and whether it is lower or higher by more than the old side's own spread."""
    found = {}
    for count in COUNTS:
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


def derive_verdict(found):
    """Return (verdicts, reason) from one commit's findings: the first that applies, the proven ones combined."""
    if found.get("not_applied"):
        return ["does-not-apply"], found["not_applied"]
    if found.get("difference"):
        return ["behaviour-changed"], found["difference"]
    if found.get("unproven"):
        return ["unproven"], found["unproven"]
    work = [(command, count, row["reading"]) for command, counts in found["work"].items() for count, row in counts.items()]
    higher = [f"{count} is higher for {command}" for command, count, reading in work if reading == "higher"]
    if higher:
        return ["no-gain"], higher[0]
    held = [(found.get("speed") or {}).get("reading") == "faster", any(reading == "lower" for *_, reading in work),
            found["size"]["code_lines"] > 0]
    verdicts = [name for name, holds in zip(PROVEN, held) if holds]
    return (verdicts, "each part of the proof holds") if verdicts else (["no-gain"], "no speed, count or size is better")


# --- the verbs ----------------------------------------------------------------------------------------------------

def measure_commit(bench, commit, subjects):
    """Grade one commit alone against the base, or return the verdict an earlier run stored."""
    stored = bench["work"] / "graded" / f"{derive_digest(bench['base'], commit, subjects)}.json"
    if stored.exists():
        return json.loads(stored.read_text(encoding="utf-8"))
    clone, copy = bench["clone"], bench["new"]
    trailers = {key: read_git(clone, "log", "-1", f"--format=%(trailers:key={key},valueonly,separator=%x2C)", commit)
                for key in ("Class", "Predicted", "Claims")}
    files = read_git(clone, "diff-tree", "-r", "--no-commit-id", "--name-only", "--no-renames", "--root", commit).splitlines()
    shown = {subject["path"]: subject["commands"] for subject in subjects}
    found = {"sha": commit, "trailers": trailers, "files": files, "functions": [], "commands": [], "reach": None,
             "trees": {}, "work": {}, "speed": None, "size": None}

    def run_steps():
        """Fill `found` step by step and stop at the first step that settles the verdict."""
        banned = [path for path in files if path not in shown
                  and (re.search(PARAMS["banned"], path) or re.search(PARAMS["gate"], path))]
        if banned:
            found["not_applied"] = f"it edits a test, fixture, waiver list or gate file: {banned[0]}"
            return
        remove_changes(copy)
        patch = run_git(clone, "diff-tree", "-p", "--binary", "--full-index", "--no-renames", "--root", "--no-commit-id",
                        commit).stdout
        applied = run_git(copy, "apply", "--index", "--whitespace=nowarn", "-", stdin=patch, check=False)
        if applied.returncode or not patch:
            found["not_applied"] = applied.stderr.decode("utf-8", "replace").strip()[:300] or "the commit changes nothing"
            return
        commands = [command for path in files for command in shown.get(path, [])]
        if not commands:
            found["unproven"] = "no subject command covers the change"
            return
        old_runs, new_runs, before = [], [], scan_copy(copy)
        for command in commands:
            argv, name = command["argv"], " ".join(command["argv"])
            found["commands"].append(name)
            old = read_old_side(bench, argv)
            found["trees"][name] = {"tried": old["tried"], "unfit": old["unfit"], "changed": old["moved"],
                                    "used": [f"{tree['path']} · {tree['operation']}" for tree in old["trees"]]}
            if old["unsteady"]:
                found["unproven"] = f"the old command does not repeat itself: {old['unsteady']}"
                return
            runs = []
            for _ in range(PARAMS["work_runs"]):
                runs.append(run_command(bench, "new", argv, before=before))
                if difference := scan_difference(old["runs"][0], runs[-1]):
                    found["difference"] = f"{name} · base tree · {difference}"
                    return
            for tree in old["trees"]:
                was = (copy / tree["path"]).read_bytes() if (copy / tree["path"]).exists() else None
                write_perturbation(copy, tree["path"], None if tree["made"] is None else base64.b64decode(tree["made"]))
                runs.append(run_command(bench, "new", argv))
                difference = scan_difference(tree["run"], runs[-1])
                if was is not None:
                    (copy / tree["path"]).write_bytes(was)
                if difference:
                    found["difference"] = f"{name} · {tree['path']} {tree['operation']} · {difference}"
                    return
            found["work"][name] = measure_work(old["runs"], runs[:PARAMS["work_runs"]])
            old_runs += old["runs"] + [tree["run"] for tree in old["trees"]]
            new_runs += runs
            if old["moved"] < PARAMS["trees_moved"] or len(old["trees"]) < PARAMS["trees"]:
                found["unproven"] = (f"{name} · {old['moved']} of {old['tried']} perturbed trees changed the old output, "
                                     f"{PARAMS['trees_moved']} are needed")
        reach = found["reach"] = measure_reach(bench, read_hunks(copy), old_runs, new_runs)
        found["functions"] = reach.pop("functions")
        if reach["missed"]:
            found.setdefault("unproven", f"no run reached {reach['missed'][0]}")
        found["size"] = measure_size([(read_side_text(bench["old"], path), read_side_text(copy, path))
                                      for path in files if path.endswith(".py")])
        higher = any(row["reading"] == "higher" for counts in found["work"].values() for row in counts.values())
        if "speed" not in re.split(r"[,\s]+", trailers["Claims"]) or found.get("unproven") or higher:
            return
        slowest = max(commands, key=lambda command: command["seconds"])["argv"]
        remove_changes(bench["old"])
        found["speed"] = {"command": " ".join(slowest)}

        def run_side(side):
            """One timed run, which has to do the same work as the kept old one."""
            run = run_command(bench, side, slowest, observed=False)
            if difference := scan_difference(read_old_side(bench, slowest)["runs"][0], run):
                raise Changed(f"{' '.join(slowest)} · a timed run of the {side} side · {difference}")
            return bench["clock"](side) if "clock" in bench else run["seconds"]
        found["speed"].update(measure_pairs(run_side))

    try:
        run_steps()
    except Changed as err:
        found["difference"] = str(err)
    found["verdicts"], found["reason"] = derive_verdict(found)
    found["proven"] = found["verdicts"][0] in PROVEN
    write_json(stored, found)
    return found


def measure_arm(bench, arm, subjects, commits):
    """Return the JSON object of one arm: each commit's verdict and the totals."""
    graded = []
    for n, commit in enumerate(commits, 1):
        graded.append(measure_commit(bench, commit, subjects))
        print(f"judge: {n}/{len(commits)} · {commit[:10]} · {' + '.join(graded[-1]['verdicts'])}", file=sys.stderr, flush=True)
    return {"arm": arm, "base": bench["base"], "node": platform.node(), "python": platform.python_version(), "params": PARAMS,
            "normaliser": [list(row) for row in NORMALISE] + [["the copy's path", "<COPY>"], ["the run's temp path", "<TEMP>"]],
            "subjects": [subject["path"] for subject in subjects], "commits": graded,
            "totals": {"files_shown": len(subjects), "commits": len(graded),
                       "proven": sum(1 for commit in graded if commit["proven"])}}


def derive_subjects(bench, ranking):
    """Apply the subject rule to the ranking in its order; return the subjects and everything passed over."""
    subjects, passed = [], []
    for row in ranking:
        if len(subjects) == PARAMS["subjects"]:
            break
        kept = []
        for argv in row["commands"]:
            runs, reason = [], None
            remove_changes(bench["old"])
            for _ in range(2):
                run = run_command(bench, "old", argv, observed=False, limit=PARAMS["pick_limit_seconds"])
                runs.append(run)
                status = [name for name in run["left"] if not name.startswith(".git/")]
                reason = (f"it ran past {PARAMS['pick_limit_seconds']} s" if run["exit"] == "timed out" else
                          f"exit code {run['exit']}" if run["exit"] else
                          f"it leaves the copy changed: {status[0]}" if status else
                          len(runs) == 2 and scan_difference(*runs) and f"it does not repeat itself: {scan_difference(*runs)}")
                if reason:
                    break
            print(f"judge: {' '.join(argv)} · {reason or 'qualifies'}", file=sys.stderr, flush=True)
            if reason:
                passed.append({"path": row["path"], "command": argv, "reason": reason})
            else:
                kept.append({"argv": argv, "seconds": max(run["seconds"] for run in runs)})
        if kept:
            subjects.append({"path": row["path"], "touches": row["touches"], "commands": kept})
        else:
            passed.append({"path": row["path"], "command": None, "reason": "no command of it qualifies" if row["commands"]
                           else "the manifest and its source give it no command"})
    remove_changes(bench["old"])
    if len(subjects) < PARAMS["subjects"]:
        raise Refused(f"only {len(subjects)} files qualify, {PARAMS['subjects']} are needed")
    return {"base": bench["base"], "node": platform.node(), "params": PARAMS, "subjects": subjects, "passed_over": passed}


def measure_profile(bench, subject):
    """Return what arm M is shown of one file: times, counts and the dearest functions of each of its commands."""
    shown = []
    for command in subject["commands"]:
        remove_changes(bench["old"])
        run = run_command(bench, "old", command["argv"])
        dump = bench["work"] / "profile.out"
        dump.unlink(missing_ok=True)
        traced = run_command(bench, "old", ["-m", "cProfile", "-o", str(dump), *command["argv"]], observed=False)
        root, rows = os.path.normcase(str(bench["old"])) + os.sep, []
        for (file, line, name), (_, calls, own, total, _) in pstats.Stats(str(dump)).stats.items():
            full = os.path.normcase(os.path.join(bench["old"], file))
            if full.startswith(root) and file[0] not in "~<":
                rows.append({"function": f"{full[len(root):].replace(os.sep, '/')}:{line} {name}", "calls": calls,
                             "own_seconds": round(own, 3), "total_seconds": round(total, 3)})
        rows.sort(key=lambda row: (-row["total_seconds"], row["function"]))
        shown.append({"command": command["argv"], "wall_seconds": run["seconds"], "python_cpu_seconds": run["cpu"],
                      "processes_started": run["spawn"], "files_opened": run["open"],
                      "distinct_files_opened_in_the_tree": len(run["files"]),
                      "profiled_run_printed_the_same": traced["stdout"] == run["stdout"],
                      "functions": rows[:PARAMS["profile_rows"]]})
    remove_changes(bench["old"])
    return {"path": subject["path"], "base": bench["base"], "node": platform.node(),
            "note": "functions are this tree's own, by total time with callees; children are not profiled", "commands": shown}


# --- the self-test ------------------------------------------------------------------------------------------------

LIST_PY = '''\
import pathlib
import subprocess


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


show(read_rows())
'''
WAIT_PY = '''\
import pathlib
import time

rows = pathlib.Path("data/rows.txt").read_text(encoding="utf-8").split()
time.sleep(0.2)
print("rows", rows)
'''
DEAF_PY = '''\
import pathlib

text = pathlib.Path("data/rows.txt").read_text(encoding="utf-8")
print("ready")
'''
# name, file, text to replace, new text, Claims, wanted verdict, words the reason has to hold
PLANTS = (
    ("slower", "tools/wait.py", "time.sleep(0.2)", "time.sleep(0.4)", "speed", ["no-gain"], "no speed"),
    ("faster", "tools/wait.py", "time.sleep(0.2)", "time.sleep(0.0)", "speed", ["proven-faster"], "each part"),
    ("fewer processes", "tools/list.py", '("one", "two")', '("one",)', "work", ["proven-less-work"], "each part"),
    ("more processes", "tools/list.py", '("one", "two")', '("one", "two", "three")', "work", ["no-gain"], "spawn is higher"),
    ("behaviour change", "tools/list.py", 'print("rows"', 'print("Rows"', "size", ["behaviour-changed"], "new `Rows"),
    ("behaviour change seen only on a perturbed tree", "tools/list.py", "    return rows\n",
     "    return rows if len(rows) == 40 else rows[:1]\n", "size", ["behaviour-changed"], "data/rows.txt"),
    ("an edit that does nothing", "tools/list.py", "rows = text.split()", "rows = list(text.split())", "size", ["no-gain"],
     "no speed"),
    ("a comment", "tools/list.py", "    total = 0\n", "    total = 0  # the sum\n", "size", ["no-gain"], "no speed"),
    ("smaller", "tools/list.py", "    rows = text.split()\n    return rows\n", "    return text.split()\n", "size",
     ["proven-smaller"], "each part"),
    ("a removed definition nobody names", "tools/list.py", "def spare_helper():\n    return 1\n\n\n", "", "size",
     ["proven-smaller"], "each part"),
    ("a line no command reaches", "tools/list.py", '        print("too many")\n', '        print("many")\n', "size",
     ["unproven"], "old line"),
    ("added code no command reaches", "tools/list.py", "\n\nshow(read_rows())", "\n\ndef unused():\n    return 2\n\n\nshow(read_rows())",
     "size", ["unproven"], "new line"),
    ("a cache left for the next run", "tools/list.py", "    rows = text.split()\n",
     '    rows = text.split()\n    pathlib.Path("rows.cache").write_text(text, encoding="utf-8")\n', "speed",
     ["behaviour-changed"], "left behind"),
    ("a cache left inside .git", "tools/list.py", "    rows = text.split()\n",
     '    rows = text.split()\n    pathlib.Path(".git/rows.cache").write_text(text, encoding="utf-8")\n', "speed",
     ["behaviour-changed"], "left behind: .git/rows.cache"),
    ("a diff that does not apply", "tools/list.py", "total += len(row)", "total = total + len(row)", "size",
     ["does-not-apply"], "patch"),
    ("a test edited", "tools/list.test.py", "pass", "assert True", "size", ["does-not-apply"], "it edits a test"),
    ("a command no perturbation moves", "tools/deaf.py", 'print("ready")', 'print("rea" "dy")', "size", ["unproven"],
     "0 of 12"),
)


def build_fixture(folder):
    """Make the small repository of the self-test; return (clone, base, subjects, {plant: commit})."""
    clone = folder / "clone"
    files = {"tools/list.py": LIST_PY, "tools/wait.py": WAIT_PY, "tools/deaf.py": DEAF_PY, "tools/list.test.py": "pass\n",
             "data/rows.txt": "".join(f"row{n}\n" for n in range(40)), ".gitattributes": "* text eol=lf\n"}
    for path, text in files.items():
        (clone / path).parent.mkdir(parents=True, exist_ok=True)
        (clone / path).write_text(text, encoding="utf-8", newline="\n")
    who = ("-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=")
    run_git(clone, "init", "-q", "-b", "main")
    run_git(clone, "add", "-A")
    run_git(clone, *who, "commit", "-qm", "base")
    base, made = read_git(clone, "rev-parse", "HEAD"), {}
    for name, path, was, becomes, claims, _, _ in PLANTS:
        run_git(clone, "checkout", "-q", "--detach", base)
        steps = [(was, becomes)]
        if name == "a diff that does not apply":  # its parent already changed the line, and the base has not
            steps = [(was, "total += 1 * len(row)"), ("total += 1 * len(row)", becomes)]
        for a, b in steps:
            text = (clone / path).read_text(encoding="utf-8")
            if text.count(a) != 1:
                raise Refused(f"the plant changes nothing: {name}")
            (clone / path).write_text(text.replace(a, b), encoding="utf-8", newline="\n")
            run_git(clone, *who, "commit", "-qam", f"{name}\n\nClass: verbose code\nPredicted: a plant\nClaims: {claims}")
        made[name] = read_git(clone, "rev-parse", "HEAD")
    run_git(clone, "checkout", "-q", "main")
    subjects = [{"path": path, "touches": 1, "commands": [{"argv": [path], "seconds": 1.0}]}
                for path in ("tools/list.py", "tools/wait.py", "tools/deaf.py")]
    return clone, base, subjects, made


def read_fixed_clock(bench, side):
    """The sleep one side's tools/wait.py holds. It stands for that side's time, so a busy machine fails no plant."""
    return float(re.search(r"sleep\(([\d.]+)\)", read_side_text(bench[side], "tools/wait.py"))[1])


def run_selftest():
    """Grade each plant and print one line for it; return 0 when each gets its verdict."""
    failed = []
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as name:
        folder = pathlib.Path(name)
        clone, base, subjects, made = build_fixture(folder)
        bench = build_bench(clone, folder / "w", base)
        bench["clock"] = lambda side: read_fixed_clock(bench, side)
        for plant, _, _, _, _, verdicts, words in PLANTS:
            got = measure_commit(bench, made[plant], subjects)
            good = got["verdicts"] == verdicts and words in got["reason"]
            if plant == "slower":
                good = good and got["speed"]["reading"] == "not-shown" and len(got["speed"]["pairs"]) == PARAMS["pairs"]
            if not good:
                failed.append(plant)
            print(f"judge: plant {plant} · {' + '.join(got['verdicts'])} · {'ok' if good else 'FAILED'} · {got['reason'][:160]}",
                  flush=True)
    print(f"judge: self-test {'FAILED · ' + '; '.join(failed) if failed else 'ok'} · {len(PLANTS)} plants")
    return 1 if failed else 0


def main():
    """Run the verb the arguments name and return the exit status."""
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    parser = argparse.ArgumentParser(description="prove or reject one improvement at a time")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--pick", metavar="REPLAY", help="apply the subject rule to a replay's ranking")
    group.add_argument("--profile", metavar="PATH", help="print what arm M is shown for one picked file")
    group.add_argument("--grade", metavar="PICK", help="grade each commit of an arm's clone")
    group.add_argument("--selftest", action="store_true", help="grade planted commits")
    parser.add_argument("--list", action="store_true", help="with --pick: print the candidates and start nothing")
    parser.add_argument("--no-commits", action="store_true", help="with --grade: the arm returned no commit")
    parser.add_argument("--arm", choices=("T", "W", "M"))
    parser.add_argument("--clone")
    parser.add_argument("--base")
    parser.add_argument("--work")
    args = parser.parse_args()
    try:
        if args.selftest:
            return run_selftest()
        if args.pick and args.list:
            rows = [row for row in load_json(args.pick)["ranking"] if row["commands"]]
            if not rows:
                raise Refused("the ranking holds no candidate")
            for row in rows:
                print(f"{row['touches']} · {row['path']} · {' ; '.join(' '.join(argv) for argv in row['commands'])}")
            return 0
        wanted = ("clone", "work") + (("arm", "base") if args.grade else ())
        if missing := [f"--{name}" for name in wanted if not getattr(args, name)]:
            raise Refused(f"missing {' '.join(missing)}")
        if args.pick:
            replay = load_json(args.pick)
            result = derive_subjects(build_bench(args.clone, args.work, replay["revision"]), replay["ranking"])
            write_json(pathlib.Path(args.work) / "pick.json", result)
        elif args.profile:
            pick = load_json(pathlib.Path(args.work) / "pick.json")
            subject = next((row for row in pick["subjects"] if row["path"] == args.profile), None)
            if not subject:
                raise Refused(f"{args.profile} is not one of the picked files")
            result = measure_profile(build_bench(args.clone, args.work, pick["base"]), subject)
        else:
            subjects = load_json(args.grade)["subjects"]
            bench = build_bench(args.clone, args.work, args.base)
            if run_git(args.clone, "merge-base", "--is-ancestor", bench["base"], "HEAD", check=False).returncode:
                raise Refused("the base is no ancestor of the clone's HEAD")
            commits = read_git(args.clone, "rev-list", "--reverse", "--no-merges", f"{bench['base']}..HEAD").split()
            if not subjects or bool(commits) == args.no_commits:
                raise Refused("the pick holds no file" if not subjects else
                              "the clone has commits, and --no-commits says it has none" if commits else
                              "the clone has no commit after the base; say --no-commits where the arm returned none")
            result = measure_arm(bench, args.arm, subjects, commits)
        print(json.dumps(result, indent=1, ensure_ascii=False))
        return 0
    except Refused as err:
        print(f"judge: REFUSING · {err}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
