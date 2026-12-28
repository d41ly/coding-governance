#!/usr/bin/env python3
"""measure — read the code files a range changed, with commands only, and print one ranked pick for a closing look.

    python <this kit>/measure.py <base>..<head> [--order plain|aimed] [--repo <dir>] [--work <dir>] [--budget <seconds>] [--json]

The `plain` order, the default, ranks by touches alone: it takes no reading and starts no command. The `aimed` order reads
each file from git, from its source and from runs of its own commands at both ends of the range, and puts the files over a
limit of LIMITS first. The kit's README holds the output and the name other tools import.

Exit 0 is an answer, an empty pick included, and 2 a refusal, with a `measure: REFUSING` line.

The repository is read and never written. Under `aimed` the range's code runs as you, in copies under a fresh work
directory that is removed at the end: ask for that order only over a range you would run.

What it does NOT see:
- whether a command of a file `plain` picks fails or does not repeat itself, since that order runs none;
- a file with no command of its own is listed and never picked, and only a Python file can have one. A gate file among
  them may still be provable, by a leg that reaches it;
- a definition whose name stands anywhere else as a word, in a string or a comment too, counts as used;
- a definition called only by a name composed at run time is listed as unused;
- what prove.py's counts miss: a child that is not Python is counted and not followed;
- a file changed by a merge of the default branch inside the range counts as the range's: name the base after it.
"""
import argparse
import ast
import collections
import io
import json
import os
import pathlib
import re
import sys
import tempfile
import time

import prove

# key: (figure, source). The first six are limits, each passed at or above its figure
LIMITS = {
    "net_lines": (50, "signal_net_lines of the replay script of build aKeenWhetstone"),
    "launches": (1, "the replay's second signal: any net new launch"),
    "unused": (1, "any unused definition"),
    "spawn": (1, "any increase over the range's own base"),
    "open": (1, "any increase over the range's own base"),
    "repeat": (1, "any increase over the range's own base"),
    "files": (4, "the number of files each arm of the trial was given"),
    # PINNED on 2026-12-26, from the `seconds` of the trial's pick file
    "budget_seconds": (1800, "the trial's four files: 255.3 s for one run of each command, six runs of each, rounded up"),
    "touch_days": (30, "the brief of build aHonedEdge"),
}
SOURCE_READINGS = ("net_lines", "launches", "unused")
RUN_COUNTS = prove.COUNTS + ("repeat",)
ORDERS = ("aimed", "plain")
# the replay script's pattern of a process launch in a Python file
LAUNCH = r"\bsubprocess\.(?:run|Popen|call|check_call|check_output)\(|\bos\.(?:system|popen|spawn\w+|exec\w+)\("
NO_COMMAND = "no leg of subject repo runs it and it has no --check"
NO_PYTHON = "it is no Python file, so no command can prove a change to it"
PLAIN = "the plain order takes no reading"


def read_range(repo, base, head):
    """Return (top directory, base sha, head sha), or refuse a repository or a range that would give a wrong answer."""
    bare, shallow = prove.read_git(repo, "rev-parse", "--is-bare-repository", "--is-shallow-repository").split()
    if "true" in (bare, shallow):
        raise prove.Refused(f"the repository is {'bare' if bare == 'true' else 'shallow, so its touches would be undercounted'}")
    top = prove.read_git(repo, "rev-parse", "--show-toplevel")
    ends = [prove.read_git(top, "rev-parse", "--verify", f"{name}^{{commit}}") for name in (base, head)]
    status, _ = prove.run_git(top, "merge-base", "--is-ancestor", *ends, check=False)
    if status:
        raise prove.Refused(f"{base} is no ancestor of {head}" if status == 1 else f"git merge-base failed in {top}")
    return top, *ends


def read_population(repo, base, head, memory):
    """Return ({path: net lines} of the changed code files outside the memory root, the paths the range added)."""
    shape, nets = ("diff-tree", "-r", "-z", "--no-renames", "--ignore-submodules=all"), {}
    for row in prove.read_git_paths(repo, *shape, "--numstat", "--text", "--diff-filter=d", base, head):
        added, removed, path = row.split("\t", 2)
        if (re.search(prove.PARAMS["code"], path) and not prove.check_judging_file(path, memory)
                and not path.startswith(f"{memory}/")):
            nets[path] = int(added) - int(removed)
    return nets, set(prove.read_git_paths(repo, *shape, "--name-only", "--diff-filter=A", base, head))


def read_touches(repo, head):
    """Return {path: commits that are no merge and changed it} over the days before the head's own commit time."""
    until = int(prove.read_git(repo, "log", "-1", "--no-show-signature", "--format=%ct", head))
    since = max(0, until - LIMITS["touch_days"][0] * 86400)
    return collections.Counter(prove.read_git_paths(
        repo, "log", "--no-merges", f"--since-as-filter=@{since} +0000", "--root", "--no-renames", "--no-show-signature",
        "--format=", "--name-only", "-z", head, "--"))


def read_sources(repo, sha, paths):
    """Return {path: its text} at one revision."""
    return {path: prove.run_git(repo, "cat-file", "blob", f"{sha}:{path}")[1].decode("utf-8-sig", "replace")
            for path in paths}


def scan_unused(repo, head, texts, memory="memory"):
    """Return {path: the module-level names whose word stands once in the tracked text outside the memory root}.

    A text that does not parse gives None. The options pin what the user's grep settings would add to a line.
    """
    if not texts:
        return {}
    status, out = prove.run_git(repo, "grep", "-h", "-o", "-I", "-E", "--no-line-number", "--no-column", "--no-color",
                                "[A-Za-z_][A-Za-z0-9_]*", head, "--", f":(top,exclude){memory}/", check=False)
    if status > 1:
        raise prove.Refused(f"git grep failed in {repo}")
    words, found = collections.Counter(io.BytesIO(out)), {}  # line by line, since a large tree gives millions of words
    for path, text in texts.items():
        try:
            body = ast.parse(text).body
        except (SyntaxError, ValueError):
            found[path] = None
            continue
        found[path] = [node.name for node in body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
                       and words[f"{node.name}\n".encode()] == 1]
    return found


def measure_files(bench, files, fresh, budget):
    """Fill in the counts of each file's commands, in the order given.

    Return (whether the budget left a side unread, {path: reason} of the files none of whose commands qualified). With
    no bench there is no budget, and each side is left unread.
    """
    start, cut, unfit = time.monotonic(), False, {}
    for row in files:
        failed = []
        for command in row["commands"]:
            taken, left = {}, {}
            for side, name in (("new", "head"), ("old", "base")):
                if side == "old" and row["path"] in fresh:
                    left[name] = "the file is not in the base"
                    continue
                if bench is None or time.monotonic() - start >= budget:
                    left[name], cut = f"the budget of {budget} s was spent", True
                    continue
                try:
                    runs, reason = prove.measure_command(bench, side, command["argv"])
                except (prove.Refused, OSError) as err:  # one command's failure leaves the other readings standing
                    print(f"measure: not read · {name} · {' '.join(command['argv'])} · {err}", file=sys.stderr, flush=True)
                    left[name] = "prove.py refused the run"
                    break
                if reason:
                    left[name] = reason.split(":")[0]  # what follows can quote output that differs from run to run
                    failed += [left[name]] if side == "new" else []
                    break
                for run in runs:
                    run["repeat"] = sum(times - 1 for times in run["opens"].values())
                taken[side] = runs
            command["not_read"] = left or None
            if "new" in taken:
                graded = prove.measure_work(taken.get("old", taken["new"]), taken["new"], counts=RUN_COUNTS)
                for count, cell in graded.items():
                    command[count] = {"old": min(cell["old"]), "new": min(cell["new"]), "reading": cell["reading"]} \
                        if "old" in taken else {"old": None, "new": min(cell["new"]), "reading": None}
                often = sorted((-times, path) for path, times in taken["new"][0]["opens"].items() if times > 1)[:3]
                command["repeated"] = [{"path": path, "opens": -times} for times, path in often]
                command["not_counted"] = max(run["not_counted"] for runs in taken.values() for run in runs)
        if len(failed) == len(row["commands"]):
            unfit[row["path"]] = failed[0]
    return cut, unfit


def derive_order(files, order):
    """Return the files ranked: by limits passed first under `aimed`, then by touches, then by path."""
    return sorted(files, key=lambda row: (-len(row["over"]) if order == "aimed" else 0, -row["touches"], row["path"]))


def derive_over(row):
    """Return the limits one file passes; a reading that was not taken passes none."""
    figures = {"net_lines": row["net_lines"], "launches": row["launches"], "unused": len(row["unused"] or ())}
    figures.update({count: sum(command[count]["reading"] == "higher" for command in row["commands"]) for count in RUN_COUNTS})
    return [key for key, figure in figures.items() if figure is not None and figure >= LIMITS[key][0]]


def measure_range(repo, base, head, order="plain", work=None, budget=None):
    """Read and rank the code files between two revisions, and return the object `--json` prints."""
    limits = {key: {"figure": figure, "source": source} for key, (figure, source) in LIMITS.items()}
    if budget is not None:
        limits["budget_seconds"] = {"figure": budget, "source": "the caller"}
    budget, aimed = limits["budget_seconds"]["figure"], order == "aimed"
    if order not in ORDERS:
        raise prove.Refused(f"no order is named {order}")
    if budget < 0:
        raise prove.Refused("--budget has to be 0 or more")
    repo, base, head = read_range(repo, base, head)
    memory = prove.read_memory_root(lambda name: prove.read_texts(repo, [f"{head}:{name}"])[0])
    nets, fresh = read_population(repo, base, head, memory)
    touches = read_touches(repo, head)
    place = pathlib.Path(work or tempfile.gettempdir()).resolve()
    prove.check_work(repo, place)  # before the directory is made, since that would write into the repository
    place.mkdir(parents=True, exist_ok=True)
    cut, unfit = False, {}
    with prove.build_scratch_dir(str(place / "m")) as made:
        folder = pathlib.Path(made) / "head"
        manifest = prove.read_git_paths(repo, "ls-tree", "-z", "--name-only", head, "--", prove.MANIFEST)
        texts = read_sources(repo, head, [*manifest, *(path for path in nets if path.endswith(".py"))])
        for path, text in texts.items():
            (folder / path).parent.mkdir(parents=True, exist_ok=True)
            (folder / path).write_text(text, encoding="utf-8", newline="")
        legs, commands = prove.read_manifest({"old": folder}), prove.read_commands({"old": folder}, nets)
        gates = prove.read_gates(repo, head, legs)[0] if nets else {}
        files = derive_order([{
            "path": path, "gate": path in gates, "touches": touches[path], "over": [],
            "net_lines": net if aimed else None, "launches": None, "unused": None,
            "commands": [{"argv": argv, **{count: {"old": None, "new": None, "reading": None} for count in RUN_COUNTS},
                          "repeated": None, "not_counted": None, "not_read": None if aimed else {"head": PLAIN, "base": PLAIN}}
                         for argv in commands[path]],
            "not_read": {} if aimed else dict.fromkeys(SOURCE_READINGS, PLAIN),
        } for path, net in nets.items() if commands[path]], "plain")
        if aimed:
            paths = [row["path"] for row in files]
            before = read_sources(repo, base, [path for path in paths if path not in fresh])
            unused = scan_unused(repo, head, {path: texts[path] for path in paths}, memory)
            for row in files:
                old, new = (len(re.findall(LAUNCH, side.get(row["path"], ""))) for side in (before, texts))
                row.update(launches=new - old, unused=unused[row["path"]])
                if row["unused"] is None:
                    row["not_read"]["unused"] = "it does not parse"
            bench = prove.build_bench(repo, made, base, head) if budget and files else None
            cut, unfit = measure_files(bench, files, fresh, budget)
            for row in files:
                row["over"] = derive_over(row)
    if os.path.lexists(made):
        print(f"measure: the work directory could not be removed: {made}", file=sys.stderr, flush=True)
    files = derive_order([row for row in files if row["path"] not in unfit], order)
    bare = [{"path": path, "touches": touches[path], "net_lines": net if aimed else None,
             "reason": unfit.get(path) or (NO_COMMAND if path.endswith(".py") else NO_PYTHON)}
            for path, net in nets.items() if path in unfit or not commands[path]]
    return {"base": base, "head": head, "order": order, "limits": limits, "files": files,
            "pick": [row["path"] for row in files[:LIMITS["files"][0]]],
            "no_command": sorted(bare, key=lambda row: (-row["touches"], row["path"])), "budget_reached": cut,
            "empty": None if files else "no changed code file has a command that can prove a change" if nets else
                     "the range changed no code file"}


def render_table(found):
    """Return the text a person reads: the pick on the first line, then the table and one line for each other fact."""
    def render_figure(figure):
        """A reading as a cell; one that was not taken never looks like a zero."""
        return "not read" if figure is None else str(figure) if isinstance(figure, int) else ", ".join(figure) or "none"
    files, bare = found["files"], found["no_command"]
    pick = ", ".join(found["pick"]) or f"none: {found['empty']}"
    lines = [f"measure: {found['base'][:10]}..{found['head'][:10]} · {found['order']} · {len(files) + len(bare)} code files, "
             f"{len(files)} with a command · pick: {pick}"]
    if files:
        lines += ["", "| Rank | File | Gate | Limits passed | Touches | Net lines | Launches | Unused names |", "|" + "---|" * 8]
    for rank, row in enumerate(files, 1):
        cells = (f"{rank} · pick" if row["path"] in found["pick"] else str(rank), row["path"], "gate" if row["gate"] else "",
                 render_figure(row["over"] if found["order"] == "aimed" else None), str(row["touches"]),
                 *(render_figure(row[key]) for key in SOURCE_READINGS))
        lines.append("| " + " | ".join(cell.replace("|", "\\|") for cell in cells) + " |")
    lines += [""] if files or bare else []
    missing = []
    for row in files if found["order"] == "aimed" else ():
        missing += [f"not read · {row['path']} · {key} · {why}" for key, why in row["not_read"].items()]
        for command in row["commands"]:
            name = " ".join(command["argv"])
            missing += [f"not read · {name} · {side} · {why}" for side, why in (command["not_read"] or {}).items()]
            counts = [f"{count} {render_figure(cell['old'])} -> {render_figure(cell['new'])}"
                      + (f" {cell['reading']}" if cell["reading"] else "")
                      for count, cell in ((count, command[count]) for count in RUN_COUNTS)]
            often = None if command["repeated"] is None else [f"{item['path']} {item['opens']}" for item in command["repeated"]]
            lines.append(f"command · {name} · {' · '.join(counts)} · repeated: {render_figure(often)} · "
                         f"not counted: {render_figure(command['not_counted'])} child(ren) not Python")
    lines += [f"no command · {row['path']} · touches {row['touches']} · net lines {render_figure(row['net_lines'])} · {row['reason']}"
              for row in bare] + missing
    if files and found["order"] == "plain":
        lines.append(f"not read · {PLAIN}")
    if found["budget_reached"]:
        lines.append(f"the budget of {found['limits']['budget_seconds']['figure']} s was reached: a file it left unread is "
                     f"ranked without its counts")
    return "\n".join(map(prove.render_plain, lines))


def main():
    """Measure the range the arguments name and return the exit status."""
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace", newline="\n")
    parser = argparse.ArgumentParser(description="rank the code files a range changed for a closing look")
    parser.add_argument("range", metavar="<base>..<head>", help="two revisions, the first an ancestor of the second")
    parser.add_argument("--order", choices=ORDERS, default="plain",
                        help="plain ranks by touches alone, aimed by the limits (default: %(default)s)")
    parser.add_argument("--repo", default=".", help="the repository that holds the range (default: here)")
    parser.add_argument("--work", help="where the run's own directory is made (default: the system temp directory)")
    parser.add_argument("--budget", type=int, help="seconds the runs of --order aimed may take together; 0 starts none "
                                                   f"(default: {LIMITS['budget_seconds'][0]})")
    parser.add_argument("--json", action="store_true", help="print one JSON object")
    args = parser.parse_args()
    try:
        ends = args.range.split("..")
        if len(ends) != 2 or not all(ends) or ends[1].startswith("."):
            raise prove.Refused(f"{args.range} is not two revisions joined by two dots")
        found = measure_range(args.repo, *ends, args.order, args.work, args.budget)
    except (prove.Refused, OSError) as err:
        # under --json stdout holds the object or nothing
        print(f"measure: REFUSING · {err}", file=sys.stderr if args.json else sys.stdout)
        return 2
    print(json.dumps(found, indent=1, ensure_ascii=False) if args.json else render_table(found))
    return 0


if __name__ == "__main__":
    sys.exit(main())
