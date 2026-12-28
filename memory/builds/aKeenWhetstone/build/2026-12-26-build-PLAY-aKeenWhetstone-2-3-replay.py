# **Serves:** log PLAY-aKeenWhetstone-2
# **Caused-by:** PLAY-aKeenWhetstone-2
"""Replay one month of gov's history under each of the five plans, and score the plans by the fixed rule.

    python <this file>                      print the JSON object, a line `---`, and one table row per plan
    python <this file> --json               print the JSON object alone
    python <this file> --conditions         print the four losing conditions
    python <this file> --score <replay.json> <trial-T.json> <trial-W.json> <trial-M.json> [--arm-tokens <file>]
                                            print each condition's verdict per plan, then the ranking
    python <this file> --selftest           build small repositories, move each measure, print one line per plant

Everything is read from git objects at PARAMS["revision"], never from the worktree, and no clock is read, so two
runs print the same bytes. <replay.json> may be the output of either printing form. --arm-tokens names a JSON file
{"T": n, "W": n, "M": n} of the tokens the arms really used; it is printed beside the score and changes nothing.

Exit 2 with a REFUSING line means nothing was measured: a population is empty, a file is missing, or two inputs
belong to different revisions.

What it does NOT see: how long any command takes, whether an improvement would have been found, a suite with no
guard in the manifest, and a process launch that goes through a repository helper. A landing is found from the
parent links in one pass, which gives each commit the landing `git rev-list <m> --not <m>^1` gives it.
"""
import argparse
import collections
import copy
import datetime
import json
import os
import pathlib
import re
import statistics
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
PLANS_RECORD = HERE / "2026-12-26-build-PLAY-aKeenWhetstone-2-1-plans.md"
DAY = 86400
PLANS = ("A", "B", "C", "D", "E")
NAMES = {"A": "Touch", "B": "Closing pass", "C": "Sweep", "D": "Detector", "E": "Two-speed"}
PARAMS = {
    "revision": "04dc1950eb",
    "since": "2026-11-26T00:00:00Z",
    "until": "2026-12-26T00:00:00Z",
    "code": r"^(tools|skills|\.githooks)/.*\.(py|js|sh)$",
    "not_code": r"selftest|\.test\.|fixture|test_",
    "unit": r"[A-Z]+-([a-z]\w+)-\d+",
    "manifest": "tools/gate-legs.json",
    "prefix": "tools",
    "held_marker": "check_suite_grant",
    "ledger": r"^memory/builds/([^/]+)/build/[^/]*agent-ledger\.md$",
    "bytes_per_token": 4,
    "role": {"A": "gov-reviewer", "B": "gov-builder", "C": "gov-builder", "D": "gov-builder", "E": "gov-builder"},
    "arm": {"A": "T", "B": "W", "C": "M", "D": "M", "E": "M"},
    "look_hour_utc": 3,
    "sweep_files": 5,
    "sweep_days": 14,
    "signal_net_lines": 50,
    "launch": {
        ".py": r"\bsubprocess\.(?:run|Popen|call|check_call|check_output)\(|\bos\.(?:system|popen|spawn\w+|exec\w+)\(",
        ".js": r"\b(?:spawn|spawnSync|exec|execSync|execFile|execFileSync|fork)\(",
        ".sh": r"\$\((?!\()|\bpython3?\s|\bnode\s",
    },
    "close_files": 3,
    "queue_files": 5,
    "coverage_days": 1,
    "collision_max": 0.10,
    "late_proof_max": 0.5,
    "agent_time_max": 0.25,
    "own_turn_max": 0.5,
}
CONDITIONS = (
    f"L1 · a plan loses when more than {PARAMS['collision_max']:.0%} of its improvements add a collision with a "
    "build in flight",
    "L2 · a plan loses when, for more than half its changes, the proof cannot run before other code is built on top",
    f"L3 · a plan loses when it adds more than {PARAMS['agent_time_max']:.0%} to the median build's agent time",
    "L4 · a plan loses when more than half of all passes take an agent turn of their own and its arm proves nothing "
    "on some file",
)
RETURNED = re.compile(r"^- returned — (\S+) · .+ · ([0-9hms]+) · ([0-9.]+)(k?) out\b", re.M)
WALL = re.compile(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?")

Pass = collections.namedtuple("Pass", "commit time build bit")
Touch = collections.namedtuple("Touch", "commit time build path blob net launches")
# order: the topological place of the reading; holds: the commit whose content is read; lands: when it lands;
# carrier: the landing that carries the improvement, or None where it lands alone
Look = collections.namedtuple("Look", "time order path blob bytes holds turn build flight lands carrier")


class Refused(Exception):
    """Nothing can be measured; the text says why."""


def run_git(repo, *args, stdin=None):
    """Return one git command's stdout as bytes, or refuse with its error."""
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    done = subprocess.run(["git", "-C", str(repo), "--no-replace-objects", "-c", "core.quotepath=off", *args],
                          input=stdin, capture_output=True, env=env)
    if done.returncode:
        raise Refused(f"git {args[0]} failed: {done.stderr.decode('utf-8', 'replace').strip()[:300]}")
    return done.stdout


def check_population(name, found):
    """Return `found`, or refuse where it is empty."""
    if not found:
        raise Refused(f"the population is empty: {name}")
    return found


def derive_epoch(text):
    """The epoch second of one ISO instant that ends in Z."""
    return int(datetime.datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp())


def check_code(path, params):
    """Whether a path is a code file of the population."""
    return bool(re.search(params["code"], path)) and not re.search(params["not_code"], path)


def read_history(repo, params):
    """Return the commit graph at the revision: its tip, topological order, times, parents and first-parent chain."""
    if run_git(repo, "rev-parse", "--is-shallow-repository").strip() == b"true":
        raise Refused("the repository is shallow, so its history is cut short")
    tip = run_git(repo, "rev-parse", "--verify", params["revision"] + "^{commit}").decode().strip()
    order, times, parents = {}, {}, {}
    for line in run_git(repo, "rev-list", "--topo-order", "--reverse", "--timestamp", "--parents", tip).decode().split("\n"):
        if line:
            time, commit, *above = line.split()
            order[commit], times[commit], parents[commit] = len(order), int(time), above
    chain = [tip]
    while parents[chain[-1]]:
        chain.append(parents[chain[-1]][0])
    chain.reverse()
    landing = {}
    for commit in chain:
        todo = [commit]
        while todo:
            at = todo.pop()
            if at not in landing:
                landing[at] = commit
                todo += parents[at]
    return {"tip": tip, "order": order, "times": times, "parents": parents, "chain": chain, "landing": landing}


def read_passes(repo, params, history):
    """Return (passes, touches) from the sweep's lookback up to the window's end, in topological order."""
    start = derive_epoch(params["since"]) - params["sweep_days"] * DAY
    end = derive_epoch(params["until"])
    asked = [c for c, t in history["times"].items() if start <= t < end and len(history["parents"][c]) < 2]
    check_population("commits in the window", asked)
    wanted = "\n".join(asked).encode()
    shape = "--format=%x01%H%x00%(trailers:key=Pass,valueonly,separator=%x2C)"
    fixed = ("--no-renames", "--no-ext-diff", "--no-textconv", "--no-color", "--diff-algorithm=myers")
    listed = run_git(repo, "--attr-source=" + history["tip"], "log", "--no-walk=unsorted", "--stdin", "--raw",
                     "--numstat", "--no-abbrev", *fixed, shape, stdin=wanted).decode("utf-8", "replace")
    passes, found = [], {}
    for part in listed.split("\x01")[1:]:
        head, _, body = part.partition("\n")
        commit, _, trailer = head.partition("\x00")
        unit = re.search(params["unit"], trailer)
        files = {}
        for line in body.split("\n"):
            cells = line.split("\t")
            if line.startswith(":") and check_code(cells[1], params):
                blob = cells[0].split()[3]
                files[cells[1]] = [None if set(blob) == {"0"} else blob, 0]
            elif len(cells) == 3 and cells[2] in files and cells[0] != "-":
                files[cells[2]][1] = int(cells[0]) - int(cells[1])
        if unit and files:
            passes.append((commit, unit.group(1)))
            found[commit] = files
    passes.sort(key=lambda item: history["order"][item[0]])
    passes = [Pass(commit, history["times"][commit], build, 1 << n) for n, (commit, build) in enumerate(passes)]
    check_population("passes with a Pass trailer that names a unit", passes)

    # the function-context diff of every pass, for plan A's bytes and plan D's process launches
    sections = collections.defaultdict(bytes)
    text = run_git(repo, "--attr-source=" + history["tip"], "log", "--no-walk=unsorted", "--stdin", "-p", "-W", *fixed,
                   "--src-prefix=a/", "--dst-prefix=b/", "--format=%x01%H",
                   stdin="\n".join(p.commit for p in passes).encode())
    for part in re.split(rb"^\x01", text, flags=re.M)[1:]:
        commit, _, body = part.partition(b"\n")
        for section in re.split(rb"^(?=diff --git )", body, flags=re.M)[1:]:
            name = section.split(b"\n", 1)[0][len(b"diff --git a/"):]
            sections[commit.decode(), name[:(len(name) - len(b" b/")) // 2].decode("utf-8", "replace")] = section
    touches = []
    for p in passes:
        for path, (blob, net) in sorted(found[p.commit].items()):
            launch = re.compile(params["launch"][os.path.splitext(path)[1]].encode())
            launches = sum(len(launch.findall(line)) * (1 if line[:1] == b"+" else -1)
                           for line in sections[p.commit, path].split(b"\n")
                           if line[:1] in (b"+", b"-") and line[:4] not in (b"+++ ", b"--- "))
            touches.append((Touch(p.commit, p.time, p.build, path, blob, net, launches),
                            len(sections[p.commit, path])))
    return passes, touches


def derive_flights(passes, touches, history):
    """Return one dict per build and landing: its span, its files and what its passes did to each file."""
    grouped = {}
    for p in passes:
        landing = history["landing"][p.commit]
        flight = grouped.setdefault((p.build, landing), {
            "build": p.build, "landing": landing, "start": p.time, "end": history["times"][landing],
            "last": 0, "files": {}})
        flight["start"] = min(flight["start"], p.time)
        flight["last"] = max(flight["last"], history["order"][p.commit])
    for touch, _ in touches:
        files = grouped[touch.build, history["landing"][touch.commit]]["files"]
        item = files.setdefault(touch.path, {"touches": 0, "net": 0, "launches": 0})
        item["touches"] += 1
        item["net"] += touch.net
        item["launches"] += touch.launches
        item["blob"], item["commit"] = touch.blob, touch.commit  # touches come in topological order
    return sorted(grouped.values(), key=lambda f: (f["end"], history["order"][f["landing"]], f["build"]))


def read_trees(repo, history, instants):
    """Return {instant: (commit, {path: (blob, size)})}, the default branch as each instant finds it."""
    found, trees = {}, {}
    for instant in instants:
        commit = next((c for c in reversed(history["chain"]) if history["times"][c] <= instant), None)
        if commit is None:
            raise Refused("the default branch has no commit before the window's first look")
        if commit not in trees:
            trees[commit] = {}
            for line in run_git(repo, "ls-tree", "-r", "-l", "--full-tree", commit).decode("utf-8", "replace").split("\n"):
                cells, _, path = line.partition("\t")
                if path and cells.split()[1] == "blob":
                    trees[commit][path] = (cells.split()[2], int(cells.split()[3]))
        found[instant] = (commit, trees[commit])
    return found


def read_blobs(repo, names):
    """Return {name: bytes} for git object names, all read by one process."""
    names = list(names)
    raw = run_git(repo, "cat-file", "--batch", stdin="".join(n + "\n" for n in names).encode()) if names else b""
    found, at = {}, 0
    for name in names:
        head, _, _ = raw[at:].partition(b"\n") if len(raw) - at < 4096 else raw[at:at + 4096].partition(b"\n")
        if head.endswith(b" missing"):
            raise Refused(f"git has no object {name}")
        size = int(head.split()[2])
        at += len(head) + 1
        found[name] = raw[at:at + size]
        at += size + 1
    return found


def read_ledgers(repo, params, tip_tree):
    """Return (median seconds and output tokens by role, total agent seconds by build) from the committed ledgers."""
    paths = {path: blob for path, (blob, _) in tip_tree.items() if re.search(params["ledger"], path)}
    texts = read_blobs(repo, sorted(set(check_population("agent ledgers", paths).values())))
    roles, builds = collections.defaultdict(list), collections.Counter()
    for path, blob in sorted(paths.items()):
        for role, wall, count, kilo in RETURNED.findall(texts[blob].decode("utf-8")):
            parts = WALL.fullmatch(wall)
            if parts and any(parts.groups()):
                seconds = sum(int(part or 0) * unit for part, unit in zip(parts.groups(), (3600, 60, 1)))
                roles[role].append((seconds, float(count) * (1000 if kilo else 1)))
                builds[re.search(params["ledger"], path).group(1)] += seconds
    medians = {}
    for role in sorted(set(params["role"].values())):
        rows = check_population(f"ledger returns of {role}", roles.get(role))
        medians[role] = {"seconds": statistics.median(s for s, _ in rows),
                         "output_tokens": statistics.median(t for _, t in rows), "returns": len(rows)}
    return medians, builds


def read_manifest(repo, params, tip_tree):
    """Return (the guards of the held suites, {path: the commands of its repo legs}) from the gate manifest."""
    if params["manifest"] not in tip_tree:
        raise Refused(f"the revision has no {params['manifest']}")
    blob = tip_tree[params["manifest"]][0]
    legs = json.loads(read_blobs(repo, [blob])[blob].decode("utf-8"))
    held, commands = [], collections.defaultdict(list)
    for leg in legs:
        argv = [cell.replace("{prefix}", params["prefix"]) for cell in leg["argv"]]
        if leg.get("chunk") == "selftests":
            guard = [cell.replace("{prefix}", params["prefix"]) for cell in leg.get("guard") or []]
            scripts = [tip_tree[cell][0] for cell in argv[1:] if cell in tip_tree]
            if guard and any(params["held_marker"].encode() in text for text in read_blobs(repo, scripts).values()):
                held.append(guard)
        elif leg.get("subject") == "repo" and argv[0].startswith("python") and len(argv) > 1:
            if argv[1:] not in commands[argv[1]]:
                commands[argv[1]].append(argv[1:])
    return check_population("held suites with a guard", held), commands


def check_held(path, held):
    """Whether the guard of one held suite covers a path."""
    return any(path == cell or (cell.endswith("/") and path.startswith(cell)) for guard in held for cell in guard)


def derive_looks(plan, params, data):
    """Return the looks one plan takes over the window, in time order. C, D and E skip a version seen before."""
    history, trees, sizes = data["history"], data["trees"], data["sizes"]
    looks, seen, queue = [], set(), {}

    def add_look(path, blob, size, holds, turn, flight=None, time=None, order=None):
        """Record one look; one that belongs to a flight lands with it, any other lands when it is taken."""
        looks.append(Look(flight["end"] if time is None else time, order, path, blob, size, holds, turn,
                          flight and flight["build"], flight, flight["end"] if flight else time,
                          flight and flight["landing"]))
        seen.add((path, blob))

    by_landing = {(f["build"], f["landing"]): f for f in data["flights"]}
    if plan == "A":
        for touch, size in data["touches"]:
            if touch.blob:
                add_look(touch.path, touch.blob, size, touch.commit, ("pass", touch.commit),
                         by_landing[touch.build, history["landing"][touch.commit]], touch.time,
                         history["order"][touch.commit])
        return looks

    events = [(f["end"], 0, n) for n, f in enumerate(data["flights"])] if plan != "C" else []
    if plan in "CE":
        events += [(instant, 1, 0) for instant in trees]
    for time, kind, n in sorted(events):
        if kind == 0:
            flight = data["flights"][n]
            order = history["order"][flight["landing"]]
            files = [(path, item) for path, item in sorted(flight["files"].items()) if item["blob"]]
            if plan in "DE":
                files = [(path, item) for path, item in files if (path, item["blob"]) not in seen]
            if plan == "D":
                files = [(path, item) for path, item in files
                         if item["net"] >= params["signal_net_lines"] or item["launches"] > 0]
            if plan == "E":
                files.sort(key=lambda pair: (-pair[1]["touches"] * sizes[pair[1]["blob"]], pair[0]))
                for path, item in files[params["close_files"]:]:
                    queue[path] = max(queue.get(path, 0), item["touches"] * sizes[item["blob"]])
                files = files[:params["close_files"]]
            for path, item in files:
                add_look(path, item["blob"], sizes[item["blob"]], item["commit"], ("flight", n), flight, order=order)
            continue
        commit, tree = trees[time]
        if plan == "C":
            held, since = data["holds"][commit], time - params["sweep_days"] * DAY
            counts = collections.Counter(touch.path for touch, _ in data["earlier"] + data["touches"]
                                         if since < touch.time and data["bits"][touch.commit] & held)
            wanted = {path: count * tree[path][1] for path, count in counts.items() if path in tree}
        else:
            wanted = {path: score for path, score in queue.items() if path in tree}
        limit = params["sweep_files" if plan == "C" else "queue_files"]
        fresh = [path for path in sorted(wanted, key=lambda p: (-wanted[p], p)) if (path, tree[path][0]) not in seen]
        for path in fresh[:limit]:
            add_look(path, *tree[path], commit, ("day", time), None, time, history["order"][commit])
        if plan == "E":
            queue = {path: queue[path] for path in fresh[limit:]}
    return looks


def derive_share(count, of):
    """A count, its population and their ratio; the ratio is None over an empty population."""
    return {"count": count, "of": of, "share": round(count / of, 4) if of else None}


def measure_plan(plan, looks, params, data):
    """Return every measure of one plan's looks."""
    price = data["medians"][params["role"][plan]]
    turns = {look.turn: look for look in looks}
    size = sum(look.bytes for look in looks)
    versions = collections.Counter((look.path, look.blob) for look in looks)

    gross = [look for look in looks
             if any(flight["build"] != look.build and flight["start"] < look.lands < flight["end"]
                    and look.path in flight["files"] for flight in data["flights"])]
    added = [look for look in gross if look.carrier is None or look.path not in data["landed"][look.carrier]]

    by_path = collections.defaultdict(list)
    for look in looks:
        by_path[look.path].append(look)
    covered, delays = 0, []
    for touch, _ in data["touches"]:
        waits = [max(0, look.time - touch.time) for look in by_path.get(touch.path, ())
                 if touch.blob and data["bits"][touch.commit] & data["holds"][look.holds]]
        if waits:
            delays.append(min(waits))
            covered += min(waits) <= params["coverage_days"] * DAY

    held = [look for look in looks if check_held(look.path, data["held"])]
    late = [look for look in held if look.flight and look.order < look.flight["last"]]
    own_turns = collections.Counter(look.build for look in turns.values() if look.build)
    return {
        "agent_turns": len(turns),
        "looks": len(looks),
        "paths": len(by_path),
        "bytes_read": size,
        "input_tokens": round(size / params["bytes_per_token"]),
        "output_tokens": round(len(turns) * price["output_tokens"]),
        "agent_seconds": round(len(turns) * price["seconds"]),
        "repeat": derive_share(len(looks) - len(versions), len(looks)),
        "new_versions": len(versions),
        "coverage": derive_share(covered, sum(1 for touch, _ in data["touches"] if touch.blob)),
        "collision_gross": derive_share(len(gross), len(looks)),
        "collision_added": derive_share(len(added), len(looks)),
        "added_agent_time": {
            "median_share": round(statistics.median(own_turns[b] * price["seconds"] / data["ledger_builds"][b]
                                                    for b in data["priced_builds"]), 4),
            "builds": len(data["priced_builds"]),
            "turns_in_no_build": sum(1 for look in turns.values() if not look.build)},
        "delay_seconds": {"median": statistics.median(delays) if delays else None, "touches": len(delays)},
        "landings_added": len({look.turn for look in looks if look.carrier is None}),
        "late_proof": {**derive_share(len(late), len(looks)), "held": len(held)},
        "own_turn": derive_share(sum(1 for kind, _ in turns if kind == "pass"), len(data["passes"])),
    }


def build_replay(repo, params):
    """Read the revision once and return the whole result as one JSON-ready object."""
    history = read_history(repo, params)
    since, until = derive_epoch(params["since"]), derive_epoch(params["until"])
    all_passes, all_touches = read_passes(repo, params, history)
    passes = check_population("passes in the window", [p for p in all_passes if p.time >= since])
    touches = [pair for pair in all_touches if pair[0].time >= since]
    flights = check_population("flights", derive_flights(passes, touches, history))
    holds, bits = {}, {p.commit: p.bit for p in all_passes}
    for commit in history["order"]:  # oldest first, so each parent is there already
        holds[commit] = bits.get(commit, 0)
        for parent in history["parents"][commit]:
            holds[commit] |= holds[parent]
    ticks = [t for t in range(since + params["look_hour_utc"] * 3600, until, DAY)]
    trees = read_trees(repo, history, check_population("days in the window", ticks))
    (_, tip_tree), = read_trees(repo, history, [history["times"][history["tip"]]]).values()
    medians, ledger_builds = read_ledgers(repo, params, tip_tree)
    held, commands = read_manifest(repo, params, tip_tree)
    blobs = sorted({touch.blob for touch, _ in touches if touch.blob})
    listed = run_git(repo, "cat-file", "--batch-check", stdin="".join(b + "\n" for b in blobs).encode()).decode()
    sizes = {line.split()[0]: int(line.split()[2]) for line in listed.splitlines()}
    builds = sorted({p.build for p in passes})
    landed = collections.defaultdict(set)
    for flight in flights:
        landed[flight["landing"]] |= set(flight["files"])
    data = {"history": history, "passes": passes, "touches": touches, "flights": flights, "holds": holds, "bits": bits,
            "earlier": [pair for pair in all_touches if pair[0].time < since], "trees": trees, "sizes": sizes,
            "medians": medians, "ledger_builds": ledger_builds, "held": held, "landed": landed,
            "priced_builds": check_population("builds of the window with a ledger",
                                              [b for b in builds if ledger_builds.get(b)])}

    counts = collections.Counter(touch.path for touch, _ in touches)
    ranked = [path for path in sorted(counts, key=lambda p: (-counts[p], p)) if path.endswith(".py") and path in tip_tree]
    sources = read_blobs(repo, sorted({tip_tree[path][0] for path in ranked}))
    ranking = []
    for path in ranked:
        found = list(commands.get(path, []))
        if re.search(rb"--check(?![\w-])", sources[tip_tree[path][0]]) and [path, "--check"] not in found:
            found.append([path, "--check"])
        ranking.append({"path": path, "touches": counts[path], "commands": found})
    check_population("ranked files with a command", [row for row in ranking if row["commands"]])
    return {
        "revision": history["tip"],
        "params": params,
        "populations": {
            "passes": len(passes), "touches": len(touches), "files": len(counts), "builds": len(builds),
            "flights": len(flights), "landings": len(landed), "deleting_touches": sum(not t.blob for t, _ in touches),
            "held_suites": len(held), "touches_with_held_suite": sum(check_held(t.path, held) for t, _ in touches),
            "ledger_builds": len(ledger_builds), "builds_with_ledger": len(data["priced_builds"])},
        "medians": medians,
        "plans": {plan: measure_plan(plan, derive_looks(plan, params, data), params, data) for plan in PLANS},
        "ranking": ranking,
    }


def render_share(share):
    """One share with its count and its population."""
    return "none of 0" if share["share"] is None else f"{share['share']:.1%} ({share['count']}/{share['of']})"


def render_table(replay):
    """Return the measures as one Markdown table, a row per plan."""
    head = ("Plan", "Agent turns", "Looks", "Paths", "MB read", "Input tokens", "Output tokens", "Agent hours", "Repeat",
            "Coverage", "Collision gross", "Collision added", "Added time, median build", "Median delay, h",
            "Landings added", "Late proof", "Own turn")
    rows = [head, ("---",) * len(head)]
    for plan, m in replay["plans"].items():
        delay = m["delay_seconds"]["median"]
        rows.append((f"{plan} {NAMES[plan]}", m["agent_turns"], m["looks"], m["paths"], f"{m['bytes_read'] / 1e6:.2f}",
                     m["input_tokens"], m["output_tokens"], f"{m['agent_seconds'] / 3600:.1f}",
                     render_share(m["repeat"]), render_share(m["coverage"]), render_share(m["collision_gross"]),
                     render_share(m["collision_added"]),
                     f"{m['added_agent_time']['median_share']:.1%} (of {m['added_agent_time']['builds']} builds)",
                     "none" if delay is None else f"{delay / 3600:.1f} ({m['delay_seconds']['touches']} touches)",
                     m["landings_added"], render_share(m["late_proof"]), render_share(m["own_turn"])))
    return "\n".join("| " + " | ".join(str(cell) for cell in row) + " |" for row in rows)


def check_conditions(plan, replay, trial):
    """Return {condition: (met, reading)} of one plan under its arm's trial; a condition that is met rejects it."""
    params, m = replay["params"], replay["plans"][plan]
    if m["looks"] == 0:
        raise Refused(f"plan {plan} takes no look, so it has no share to judge")
    at_landing = replay["plans"]["B"]["collision_gross"]
    proven = [commit for commit in trial["commits"] if commit["proven"]]
    added, text = m["collision_added"]["share"], render_share(m["collision_added"])
    if plan in "BDE" and proven:
        outside = [commit for commit in proven if set(commit["files"]) - set(trial["subjects"])]
        added += len(outside) / len(proven) * at_landing["share"]
        text += f" + {len(outside)}/{len(proven)} proven commits outside x {render_share(at_landing)} = {added:.1%}"
    bare = [path for path in trial["subjects"] if not any(path in commit["files"] for commit in proven)]
    return {
        "L1": (added > params["collision_max"], text),
        "L2": (m["late_proof"]["share"] > params["late_proof_max"], render_share(m["late_proof"])),
        "L3": (m["added_agent_time"]["median_share"] > params["agent_time_max"],
               f"{m['added_agent_time']['median_share']:.1%} (median of {m['added_agent_time']['builds']} builds)"),
        "L4": (m["own_turn"]["share"] > params["own_turn_max"] and bool(bare),
               f"{render_share(m['own_turn'])}, arm {params['arm'][plan]} proves nothing on {len(bare)} of "
               f"{len(trial['subjects'])} files"),
    }


def load_json(path):
    """Return the first JSON object of a file, or refuse with its path."""
    try:
        return json.JSONDecoder().raw_decode(pathlib.Path(path).read_text(encoding="utf-8-sig").lstrip())[0]
    except (OSError, ValueError) as err:
        raise Refused(f"cannot read {path}: {err}") from None


def read_decisions(path):
    """Return {plan: how many decisions its `Owner decides first` cell holds}, counted by `;`."""
    try:
        text = pathlib.Path(path).read_text(encoding="utf-8")
    except OSError as err:
        raise Refused(f"cannot read the plans record: {err}") from None
    found = {}
    for part in re.split(r"^## Plan ", text, flags=re.M)[1:]:
        cell = re.search(r"^\| Owner decides first \|(.*)\|\s*$", part, re.M)
        if cell:
            found[part[0]] = 0 if cell.group(1).strip() == "none" else len(cell.group(1).split(";"))
    if sorted(found) != list(PLANS):
        raise Refused(f"the plans record gives owner decisions for {sorted(found)}, not {list(PLANS)}")
    return found


def render_scores(replay, trials, decisions, arm_tokens=None):
    """Return the text of the verdicts and the ranking."""
    for arm, trial in trials.items():
        if trial.get("arm") != arm:
            raise Refused(f"the trial file for arm {arm} says it is arm {trial.get('arm')}")
        if trial["base"] != replay["revision"]:
            raise Refused(f"arm {arm} was graded at {trial['base']}, the replay read {replay['revision']}")
        if check_population("subject files", trial["subjects"]) != trials["T"]["subjects"]:
            raise Refused(f"arm {arm} was shown other files than arm T")
    out, standing = list(CONDITIONS), []
    for plan, m in replay["plans"].items():
        trial = trials[replay["params"]["arm"][plan]]
        conditions = check_conditions(plan, replay, trial)
        lost = [name for name, (met, _) in conditions.items() if met]
        out.append(f"\nplan {plan} {NAMES[plan]} · {'LOSES on ' + ' '.join(lost) if lost else 'stands'}")
        out += [f"  {name} · {'met' if met else 'not met'} · {reading}" for name, (met, reading) in conditions.items()]
        if lost:
            continue
        proven = sum(1 for commit in trial["commits"] if commit["proven"])
        rate = proven / len(trial["subjects"])
        tokens = (m["input_tokens"] + m["output_tokens"]) / 1e6
        standing.append({"plan": plan, "yield": f"{proven}/{len(trial['subjects'])}", "versions": rate * m["new_versions"],
                         "paths": rate * m["paths"], "tokens": tokens, "coverage": m["coverage"]["share"],
                         "decisions": decisions[plan]})
    if not standing:
        return "\n".join(out + ["", "ranking · no plan stands"])

    def derive_order(key):
        """The standing plans, best first, by one improvement figure for each token and then the tie keys."""
        return sorted(standing, key=lambda s: (-s[key] / s["tokens"], -s["coverage"], s["decisions"], s["plan"]))
    order = derive_order("versions")
    out += ["", "| Rank | Plan | Yield | Improvements, by version | Improvements, by path | Million tokens | Score, by "
            "version | Score, by path | Coverage | Owner decisions |", "|---" * 10 + "|"]
    for n, s in enumerate(order, 1):
        out.append(f"| {n} | {s['plan']} {NAMES[s['plan']]} | {s['yield']} | {s['versions']:.1f} | {s['paths']:.1f} | "
                   f"{s['tokens']:.2f} | {s['versions'] / s['tokens']:.2f} | {s['paths'] / s['tokens']:.2f} | "
                   f"{s['coverage']:.1%} | {s['decisions']} |")
    by_path = [s["plan"] for s in derive_order("paths")]
    settled = by_path == [s["plan"] for s in order]
    out.append("\nranking · the two improvement figures give the same order" if settled else
               f"\nranking · THE ORDER IS NOT SETTLED: counting each path once it is {' '.join(by_path)}")
    out.append("tokens the arms really used · " + (" · ".join(f"{arm} {arm_tokens[arm]}" for arm in trials)
                                                   if arm_tokens else "not supplied"))
    return "\n".join(out)


# --- the self-test -------------------------------------------------------------------------------------------------

LEDGER = "memory/builds/alpha/build/1-agent-ledger.md"


def build_base_commits():
    """The unplanted history: two builds that share no file, each with one flight. Times are (day, hour)."""
    legs = [{"name": "x", "argv": ["python", "{prefix}/x.py", "--gate"], "chunk": "declarations", "subject": "repo"},
            {"name": "x suite", "argv": ["bash", "{prefix}/x.test.sh"], "chunk": "selftests", "subject": "kit",
             "guard": ["{prefix}/x.py"]}]
    ledger = ("- returned — gov-builder · wrote 1 file · 10m00s · 10.0k out · run a/1\n"
              "- returned — gov-reviewer · wrote 0 files · 1m00s · 900 out · run a/2\n"
              "- returned — Plan · wrote 0 files · 1h00m · 1.0k out · run a/3\n")
    root = {"tools/gate-legs.json": json.dumps(legs), "tools/x.test.sh": "check_suite_grant x\n", LEDGER: ledger,
            "tools/x.py": "x = 0\n", "tools/y.py": "y = 0\n", "tools/z.py": "z = 0\n"}
    return {
        "root": {"at": (-1, 0), "from": [], "files": root},
        "a1": {"at": (1, 10), "from": ["root"], "unit": "TOOL-alpha-1",
               "files": {"tools/x.py": "x = 1\n", "tools/y.py": "y = 1\n"}},
        "a2": {"at": (1, 12), "from": ["a1"], "unit": "TOOL-alpha-2",
               "files": {"tools/x.py": "x = 2  # --check\n"}},
        "ma": {"at": (1, 14), "from": ["root", "a2"], "files": {}},
        "b1": {"at": (1, 11), "from": ["root"], "unit": "TOOL-beta-1", "files": {"tools/z.py": "z = 1\n"}},
        "mb": {"at": (1, 20), "from": ["ma", "b1"], "files": {}},
    }


def measure_fixture(commits, tip="mb", **changed):
    """Write the commits into a new repository by one fast-import and return its replay."""
    start = derive_epoch(PARAMS["since"])
    marks, trees, stream = {}, {}, []
    for name, commit in commits.items():
        marks[name] = len(marks) + 1
        tree = {}
        for parent in commit["from"]:  # a merge takes what the later parent changed since the root
            tree.update(trees[parent] if not tree else
                        {p: t for p, t in trees[parent].items() if t != trees["root"].get(p)})
        tree.update(commit["files"])
        trees[name] = tree = {path: text for path, text in tree.items() if text is not None}
        message = f"{name}\n\nPass: {commit.get('unit', 'none')}\n"
        at = start + commit["at"][0] * DAY + commit["at"][1] * 3600
        stream += [f"commit refs/heads/{name}\nmark :{marks[name]}\ncommitter t <t@example.invalid> {at} +0000\n"
                   f"data {len(message)}\n{message}"]
        stream += [f"{'merge' if n else 'from'} :{marks[parent]}\n" for n, parent in enumerate(commit["from"])]
        stream += ["deleteall\n"] + [f"M 100644 inline {path}\ndata {len(text.encode())}\n{text}\n"
                                     for path, text in sorted(tree.items())]
    params = {**PARAMS, "revision": "refs/heads/" + tip, "until": "2026-12-01T00:00:00Z", **changed}
    with tempfile.TemporaryDirectory() as folder:
        run_git(folder, "init", "-q")
        run_git(folder, "fast-import", "--quiet", stdin="".join(stream).encode())
        return build_replay(folder, params)


def build_trial(arm, replay, proven):
    """A trial object over two subjects, one proven commit for each list of files."""
    return {"arm": arm, "base": replay["revision"], "subjects": ["tools/x.py", "tools/y.py"],
            "commits": [{"files": files, "proven": True} for files in proven]}


def run_selftest():
    """Print one line per plant; return 0 when each moved exactly what it names to the value it names."""
    failed = []

    def check(name, got, want):
        """Report one plant."""
        if got != want:
            failed.append(name)
        print(f"replay: plant {name} · " + ("ok" if got == want else f"FAILED, got {got}, want {want}"))

    def build_plant(edit, **changed):
        """The replay of the base history after one edit."""
        commits = copy.deepcopy(build_base_commits())
        tip = edit(commits) or "mb"
        return measure_fixture(commits, tip, **changed)

    def read(replay, plan, *keys):
        """One measure of one plan."""
        value = replay["plans"][plan]
        for key in keys:
            value = value[key]
        return value

    def read_moves(replay, *paths):
        """[(base value, planted value)] of measures named `plan.key.key`."""
        return [(read(base, *p.split(".")), read(replay, *p.split("."))) for p in paths]

    base = build_plant(lambda c: None)
    check("base populations", [base["populations"][k] for k in ("passes", "touches", "files", "builds", "flights", "landings")],
          [3, 4, 3, 2, 2, 2])
    check("ranking joins the manifest and the literal", base["ranking"][0],
          {"path": "tools/x.py", "touches": 2, "commands": [["tools/x.py", "--gate"], ["tools/x.py", "--check"]]})
    check("a build's own landing is no collision", [read(base, p, "collision_gross", "count") for p in PLANS], [0] * 5)

    def add_pass(c):
        c["b2"] = {"at": (1, 13), "from": ["b1"], "unit": "TOOL-beta-2", "files": {"tools/z.py": "z = 2\n"}}
        c["mb"]["from"] = ["ma", "b2"]
        c["mb"] = c.pop("mb")
    more = build_plant(add_pass)
    check("one more pass moves A's turns and leaves B's", read_moves(more, "A.agent_turns", "B.agent_turns"), [(3, 4), (2, 2)])
    check("its time and output follow the ledger's median", read_moves(more, "A.agent_seconds", "A.output_tokens"),
          [(180, 240), (2700, 3600)])

    def set_long_file(c):
        c["b1"]["files"]["tools/z.py"] += "#" * 400
    check("a longer file moves the bytes and tokens B reads", read_moves(build_plant(set_long_file), "B.bytes_read", "B.input_tokens", "B.looks"),
          [(29, 429), (7, 107), (3, 3)])

    def add_revert(c):
        c["a3"] = {"at": (1, 13), "from": ["a2"], "unit": "TOOL-alpha-3", "files": {"tools/x.py": "x = 1\n"}}
        c["ma"]["from"] = ["root", "a3"]
        for name in ("ma", "b1", "mb"):
            c[name] = c.pop(name)
    check("a version that comes back is a repeat for A alone", read_moves(build_plant(add_revert), "A.repeat.count", "B.repeat.count"),
          [(0, 1), (0, 0)])

    def set_late_landing(c):
        c["mb"]["at"] = (3, 12)
    late = build_plant(set_late_landing)
    check("a landing after two days moves B's coverage and not A's",
          read_moves(late, "B.coverage.count", "A.coverage.count"), [(4, 3), (4, 4)])

    def set_soon_landing(c):
        c["ma"]["at"] = (1, 16)
    check("a landing two hours later moves B's delay and not its coverage",
          read_moves(build_plant(set_soon_landing), "B.delay_seconds.median", "B.coverage.count"), [(4 * 3600, 6 * 3600), (4, 4)])

    def add_overlap(c):
        c["b1"]["files"]["tools/x.py"] = "x = 3\n"
    check("another build's open flight is a gross collision and no added one for B",
          read_moves(build_plant(add_overlap), "B.collision_gross.count", "B.collision_added.count"), [(0, 1), (0, 0)])

    def add_default_merge(c):
        add_overlap(c)
        c["bm"] = {"at": (1, 15), "from": ["b1", "ma"], "files": {}}
        c["mb"]["from"] = ["ma", "bm"]
        c["mb"] = c.pop("mb")
    check("a flight that merged the default branch before landing still collides",
          read_moves(build_plant(add_default_merge), "B.collision_gross.count"), [(0, 1)])

    def add_day_overlap(c):
        add_overlap(c)
        c["mb"]["at"] = (3, 12)
    sweep = build_plant(add_day_overlap)
    check("a sweep that lands alone adds the collision it meets",
          read_moves(sweep, "C.collision_gross.count", "C.collision_added.count"), [(0, 1), (0, 1)])
    check("each day a sweep reads something adds one landing",
          read_moves(sweep, "C.landings_added", "B.landings_added"), [(1, 2), (0, 0)])

    def remove_second(c):
        c["ma"]["from"] = ["root", "a1"]
        del c["a2"]
    check("with no later pass on top A's proof is not late", read_moves(build_plant(remove_second), "A.late_proof.count"), [(1, 0)])

    def set_deletion(c):
        c["b1"]["files"] = {"tools/z.py": None}
    check("a pass that only deletes takes no turn of its own", read_moves(build_plant(set_deletion), "A.own_turn.count", "B.own_turn.count"),
          [(3, 2), (0, 0)])

    def add_lines(c):
        c["b1"]["files"]["tools/z.py"] = "z = 1\n" * 51
    check("fifty net lines fire D", read_moves(build_plant(add_lines), "D.agent_turns", "B.agent_turns"), [(0, 1), (2, 2)])

    def add_launch(c):
        c["b1"]["files"]["tools/z.py"] = "subprocess.run(z)\n"
    check("a new process launch fires D", read_moves(build_plant(add_launch), "D.agent_turns"), [(0, 1)])

    def add_files(c):
        c["b1"]["files"].update({f"tools/w{n}.py": "w = 1\n" + "#" * n for n in range(4)})
    wide = build_plant(add_files)
    check("E leaves the fourth and fifth file to the next day",
          [read(wide, "E", "looks"), read(wide, "E", "agent_turns"), read(wide, "E", "landings_added")], [7, 3, 1])

    def set_small_ledger(c):
        c["root"]["files"][LEDGER] = c["root"]["files"][LEDGER].replace("1h00m", "1m00s")
    cheap = build_plant(set_small_ledger)
    check("a smaller ledger moves the added time and not the turns",
          read_moves(cheap, "A.added_agent_time.median_share", "A.agent_turns"), [(round(120 / 4260, 4), round(120 / 720, 4)), (3, 3)])

    def add_stack(c):
        add_revert(c)
        add_pass(c)
        c["a1"]["files"] = {"tools/x.py": "x = 1\n"}
        c["b1"]["files"] = {"tools/x.py": "x = 5\n"}
        c["b2"]["files"] = {"tools/x.py": "x = 6\n"}
    stacked = build_plant(add_stack)

    both = [["tools/x.py"], ["tools/y.py"]]

    def check_met(replay, proven, plan, name):
        """Whether one condition is met for one plan when each arm proves the same commits."""
        return check_conditions(plan, replay, build_trial(PARAMS["arm"][plan], replay, proven))[name][0]
    check("L1 met by the sweep that collides, missed by the base", [check_met(sweep, both, "C", "L1"), check_met(base, both, "C", "L1")],
          [True, False])
    outside = build_plant(add_overlap)
    check("L1 met through a proven commit outside the subjects, missed inside them",
          [check_met(outside, [["tools/x.py", "tools/q.py"]], "B", "L1"), check_met(outside, both, "B", "L1")], [True, False])
    check("L2 met where later code stands on three looks of five, missed by the base",
          [read(stacked, "A", "late_proof", "count"), read(stacked, "A", "late_proof", "of"),
           check_met(stacked, both, "A", "L2"), check_met(base, both, "A", "L2")], [3, 5, True, False])
    check("L3 met when the ledger is small, missed by the base",
          [check_met(build_plant(lambda c: (set_small_ledger(c), c["root"]["files"].update(
              {LEDGER: c["root"]["files"][LEDGER].replace("10m00s", "2m00s")}))[0]), both, "A", "L3"),
           check_met(base, both, "A", "L3")], [True, False])
    check("L4 met when the arm leaves a file bare, missed when it does not and for a plan with no turn of its own",
          [check_met(base, both[:1], "A", "L4"), check_met(base, both, "A", "L4"), check_met(base, both[:1], "B", "L4")],
          [True, False, False])

    trials = {arm: build_trial(arm, wide, both) for arm in "TWM"}
    check("a plan with no look is refused by the score and not scored as zero",
          run_refusal(lambda: render_scores(wide, trials, dict.fromkeys(PLANS, 1))),
          "plan D takes no look, so it has no share to judge")
    scored = build_plant(add_launch)
    trials = {arm: build_trial(arm, scored, both) for arm in "TWM"}
    lines = render_scores(scored, trials, dict.fromkeys(PLANS, 1)).splitlines()
    tokens = scored["plans"]["B"]["input_tokens"] + scored["plans"]["B"]["output_tokens"]
    check("the score is improvements for each million tokens",
          [f"{3 / (tokens / 1e6):.2f}" in line for line in lines if re.match(r"\| \d \| B ", line)], [True])
    check("an emptied window is refused", run_refusal(lambda: build_plant(lambda c: None, since="2026-11-28T00:00:00Z")),
          "the population is empty: passes in the window")
    check("a renamed trailer is refused", run_refusal(lambda: build_plant(
        lambda c: [commit.pop("unit", None) for commit in c.values()] and None)),
          "the population is empty: passes with a Pass trailer that names a unit")
    print(f"replay: self-test {'FAILED · ' + '; '.join(failed) if failed else 'ok'}")
    return 1 if failed else 0


def run_refusal(call):
    """The text a call refuses with, or None where it does not."""
    try:
        call()
    except Refused as err:
        return str(err)
    return None


def main():
    """Print what the arguments ask for and return the exit status."""
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    parser = argparse.ArgumentParser(description="replay the history under the five plans, and score them")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--json", action="store_true", help="print the JSON object alone")
    group.add_argument("--conditions", action="store_true", help="print the losing conditions")
    group.add_argument("--score", nargs=4, metavar=("REPLAY", "T", "W", "M"), help="score a replay and three trials")
    group.add_argument("--selftest", action="store_true", help="prove that each measure can move")
    parser.add_argument("--arm-tokens", help="a JSON file of the tokens each arm used, for --score")
    args = parser.parse_args()
    try:
        if args.selftest:
            return run_selftest()
        if args.conditions:
            print("\n".join(CONDITIONS))
            return 0
        if args.score:
            replay, *trials = [load_json(path) for path in args.score]
            tokens = load_json(args.arm_tokens) if args.arm_tokens else None
            print(render_scores(replay, dict(zip("TWM", trials)), read_decisions(PLANS_RECORD), tokens))
            return 0
        replay = build_replay(HERE, PARAMS)
        print(json.dumps(replay, indent=1, ensure_ascii=False))
        if not args.json:
            print("---")
            print(render_table(replay))
        return 0
    except Refused as err:
        print(f"replay: REFUSING · {err}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
