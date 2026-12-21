#!/usr/bin/env python3
"""wait_graph.py — the wait graph across builds (TOOL-dWellOiledMachine-50): built when a wait passes half its
deadline, one owner item per cycle, and the dependents of a parent that ended incomplete released.

    python wait_graph.py show      # the graph built now and printed, nothing acted on

THE TRIGGER is `waits.py sweep`'s last step: each `open` wait it neither woke nor raised is asked `check_deadline_passed
<wait ref> <declaration commit> <deadline-seconds / 2>`, and where any answers rc 0 the sweep runs `run_wait_graph`
once. It prints `graph — <n> build(s) · <m> edge(s) · <k> cycle(s)`, ` · unread <source>, ...` appended where a
source did not read, then one `edge — <waiter> → <awaited> · <source>` line per edge. No wait past half builds nothing.

THE EDGES, a waiter build to the build it waits on, over every build folder holding a README:
- `parent hold`: the README's `parents:` front matter names a parent whose `state`, the field `position.py <parent>
  --json` prints from its transition record, answers no `terminal`; `position.py` is the loop kit's, run as a
  subprocess found by `resolve_kit_dir`, and an exit other than 0 reads that parent `unread`.
- `wait <wait ref>`: an `open` wait whose `on` ref names another build, the segment after the namespace in
  `refs/gov/{leases,mail,life,waits,builds}/<slug>`.
- `mail question <id>`: an `open` `question` row of `--mail read <build> --sent`, one read per build, the first
  fetching and the rest `--local`, addressed to `build:<other>` or to a `unit:` id of another build.
A build no folder holds is no node, so `refs/gov/leases/run/...` makes no edge.

THE CYCLES are `scan_cycles` over the edges, the `needs_graph_py` block carried inline: each cycle once, rotated to
its smallest member. Each raises one owner item `cycle` for that member, offering `replan:<member>` per member and
recommending `replan:<newest>`, the newest by its README's `opened:`, ties to the greater slug; it is keyed by the
members joined by `+`, so a cycle met again posts nothing new, and its body carries `cycle: <a> → <b> → <a>`.

THE RELEASE: a parent whose `state` reads `incomplete` or `withdrawn` is no edge; each dependent of it whose own
state is read and is not already `planning`, the state the release moves it to, runs `loop_parents.py route --build
<dependent> --state <its state>`. A `move` answer is recorded by `loop_transition.py record --build <dependent> --from
<its state> --item item.deploy.parents --outcome withdrawn --witness <HEAD>`; an `owner-item` answer raises one owner
item `owner-write` for the dependent offering `withdraw` and `keep`, keyed by the parent, so it is posted once; a
`held` or `none` answer is printed and nothing moves. `--dry-run` acts on nothing.

WHAT IT DOES NOT CHECK: that a mailbox question is still meant, so a stale one can close a false cycle, which the
item's edges name; a cycle inside one build, which `scan_consumes_cycles` walks; and a dependent's state between its
read and the record, which `loop_transition.py` re-reads.
"""
from __future__ import annotations

import argparse
import contextlib
import json
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lifecycle  # noqa: E402  read_memory_root
import owner_items  # noqa: E402  raise_owner_item and the kit verbs
import waits  # noqa: E402  the wait records and the sourced driver

SAY = "graph"
#: The `refs/gov/<namespace>/<slug>` namespaces whose segment after the namespace names a build.
BUILD_NAMESPACES = ("leases", "mail", "life", "waits", "builds")
#: A parent state that releases its dependents, and the state the release moves a dependent to.
ENDED = ("incomplete", "withdrawn")
RELEASED = "planning"
PARENT_ITEM = "item.deploy.parents"
#: The bound on one loop kit verb: position.py runs the driver's --plan and reads every witness.
LOOP_TIMEOUT_S = 300
SLUG_RE = re.compile(r"[A-Za-z0-9_][A-Za-z0-9._-]*")
UNIT_RE = re.compile(r"[A-Z][A-Z0-9]*-([A-Za-z0-9_]+)-[0-9]+")


# >>> needs_graph_py -- canonical copy: needs_graph.py in the gov lib dir (byte-identical; gated)
class NeedsCycle(ValueError):
    """No order exists. `stuck` holds the nodes left unplaced, sorted: every node on a cycle and every
    node that needs one, so `scan_cycles` is what names the cycles themselves."""

    def __init__(self, stuck):
        super().__init__("a needs cycle among %s" % ", ".join(stuck))
        self.stuck = stuck


def derive_needs_order(nodes, needs):
    """`nodes` in an order where each follows every node `needs[node]` names: Kahn, each ready tier
    sorted, so the order is sorted order wherever no edge applies. A need outside `nodes` constrains
    nothing, and a node needing itself is a cycle. NeedsCycle where no order exists."""
    want = set(nodes)
    deps = {n: {d for d in needs.get(n, ()) if d in want} for n in nodes}
    out, placed = [], set()
    while len(out) < len(nodes):
        ready = sorted(n for n in nodes if n not in placed and deps[n] <= placed)
        if not ready:
            raise NeedsCycle(sorted(n for n in nodes if n not in placed))
        out.extend(ready)
        placed.update(ready)
    return out


def scan_cycles(edges, live=None):
    """Every cycle of `edges`, `{node: the nodes it points at}`, each reported ONCE and rotated to its
    smallest member, in sorted order; a node pointing at itself is a cycle of one. `live`, a predicate
    over a node, leaves out each node it answers False for, as a start and as a step; None keeps all.
    Once and rotated, because a cycle found from each of its members is one finding."""
    keep = live if live is not None else (lambda node: True)
    found = {}
    for start in [a for a in sorted(edges) if keep(a)]:
        stack = [(start, (start,))]
        while stack:
            node, path = stack.pop()
            for nxt in sorted(edges.get(node, ())):
                if not keep(nxt):
                    continue
                if nxt == start:
                    low = path.index(min(path))
                    key = path[low:] + path[:low]
                    found.setdefault(key, key)
                elif nxt not in path:
                    stack.append((nxt, path + (nxt,)))
    return [found[k] for k in sorted(found)]
# <<< needs_graph_py


def read_front_matter(path):
    """The `key: value` lines of the README's leading `---` block, or {} where it has none."""
    try:
        lines = pathlib.Path(path).read_text(encoding="utf-8", errors="replace").replace("\r", "").split("\n")
    except OSError:
        return {}
    if not lines or lines[0] != "---":
        return {}
    out = {}
    for ln in lines[1:]:
        if ln == "---":
            return out
        k, sep, v = ln.partition(":")
        if sep and k.strip() and k.strip() not in out:
            out[k.strip()] = v.strip()
    return {}


def read_builds(repo):
    """{slug: its README's front matter} for each build folder holding a README."""
    root = pathlib.Path(repo) / lifecycle.read_memory_root(repo) / "builds"
    return {p.name: read_front_matter(p / "README.md") for p in sorted(root.iterdir() if root.is_dir() else [])
            if (p / "README.md").is_file()}


def run_loop_verb(repo, anchor, argv):
    """(exit, stdout) of the loop kit's `anchor` in `repo`; a kit that does not resolve is exit 2 naming why."""
    try:
        rc, out, err = owner_items.run_kit_verb("loop", anchor, argv, repo, timeout=LOOP_TIMEOUT_S)
    except owner_items.Refused as exc:
        return 2, str(exc)
    return rc, out + err


def read_position(repo, slug, cache):
    """(state, answer) of `position.py <slug> --json`, read once per graph; None where it does not exit 0."""
    if slug not in cache:
        rc, out = run_loop_verb(repo, "position.py", [slug, "--json"])
        try:
            pos = json.loads(out.strip().split("\n")[0]) if rc == 0 else None
            cache[slug] = (pos["state"], pos["answer"]) if pos else None
        except (ValueError, KeyError, TypeError):
            cache[slug] = None
    return cache[slug]


def read_parent_edges(repo, builds, cache):
    """(edges, ends, unread): a `parent hold` edge per parent not terminal; `(dependent, parent, state)` per parent
    whose state is in ENDED; `parent <slug>` per parent whose position did not read."""
    edges, ends, unread = [], [], []
    for slug, fm in builds.items():
        for parent in SLUG_RE.findall(fm.get("parents", "")):
            if parent not in builds or parent == slug:
                continue
            pos = read_position(repo, parent, cache)
            if pos is None:
                unread.append(f"parent {parent}")
            elif pos[0] in ENDED:
                ends.append((slug, parent, pos[0]))
            elif pos[1] != "terminal":
                edges.append((slug, parent, "parent hold"))
    return edges, ends, unread


def resolve_named_build(ref):
    """The build a `refs/gov/<namespace>/<slug>...` ref names, or None."""
    parts = ref.split("/")
    return parts[3] if len(parts) >= 4 and parts[:2] == ["refs", "gov"] and parts[2] in BUILD_NAMESPACES else None


def read_wait_edges(open_waits, builds):
    """A `wait <ref>` edge per open wait whose `on` ref names another build."""
    edges = []
    for w in open_waits:
        other = resolve_named_build(w["on"])
        if other in builds and other != w["build"]:
            edges.append((w["build"], other, f"wait {w['ref']}"))
    return edges


def read_mail_edges(repo, builds):
    """(edges, unread): a `mail question <id>` edge per open question a build sent to another build or its unit."""
    edges, unread = [], []
    for n, slug in enumerate(builds):
        try:
            rc, out = owner_items.run_driver(repo, "--mail", "read", slug, "--sent", *(["--local"] if n else []))
        except owner_items.Refused:
            rc, out = 2, ""
        if rc != 0:
            unread.append(f"mail {slug}")
            continue
        for row in (ln.split("\t") for ln in out.split("\n") if ln.count("\t") >= 5):
            if row[1] != "question" or row[3] != "open":
                continue
            to = row[2]
            unit = UNIT_RE.fullmatch(to[len("unit:"):]) if to.startswith("unit:") else None
            other = to[len("build:"):] if to.startswith("build:") else (unit[1] if unit else None)
            if other in builds and other != slug:
                edges.append((slug, other, f"mail question {row[0]}"))
    return edges, unread


def derive_wait_graph(repo, open_waits=None):
    """The graph across builds: `builds`, `edges` [(waiter, awaited, source)], `cycles`, `ends` and `unread`.
    `open_waits` are the sweep's open waits; None reads every wait the cache holds."""
    builds = read_builds(repo)
    if open_waits is None:
        open_waits = [w for w in waits.read_waits(repo) if w["state"] == "open"]
    cache = {}
    edges, ends, unread = read_parent_edges(repo, builds, cache)
    edges += read_wait_edges(open_waits, builds)
    mail, mail_unread = read_mail_edges(repo, builds)
    edges = list(dict.fromkeys(edges + mail))
    adjacency = {}
    for a, b, _source in edges:
        adjacency.setdefault(a, set()).add(b)
    return {"builds": builds, "edges": edges, "cycles": scan_cycles(adjacency), "ends": ends,
            "unread": list(dict.fromkeys(unread + mail_unread)), "positions": cache}


def print_wait_graph(graph, say=""):
    unread = f" · unread {', '.join(graph['unread'])}" if graph["unread"] else ""
    print(f"{SAY} — {len(graph['builds'])} build(s) · {len(graph['edges'])} edge(s) · {len(graph['cycles'])} "
          f"cycle(s){unread}{say}")
    for a, b, source in graph["edges"]:
        print(f"edge — {a} → {b} · {source}")


def run_cycle_items(repo, graph, dry_run=False):
    """One owner item `cycle` per cycle, keyed by its members (S4)."""
    for cycle in graph["cycles"]:
        newest = max(cycle, key=lambda m: (graph["builds"].get(m, {}).get("opened", ""), m))
        line = "cycle: " + " → ".join(cycle + (cycle[0],))
        if dry_run:
            print(f"{line} (dry-run)")
            continue
        try:
            with contextlib.chdir(repo):
                owner_items.raise_owner_item("cycle", cycle[0], [f"replan:{m}" for m in cycle], f"replan:{newest}",
                                             key="+".join(cycle), note=line)
        except owner_items.Refused as exc:
            print(f"{owner_items.SAY} — refused · {exc}")


def check_release_due(state):
    """A dependent not already moved off its parent's interface: its state read, and not RELEASED."""
    return state is not None and state[0] != RELEASED and state[1] != "terminal"


def run_parent_releases(repo, graph, dry_run=False):
    """S5: each dependent of a parent that ended incomplete or withdrawn, routed by `deps.on-parent-withdrawn`."""
    for dep, parent, parent_state in graph["ends"]:
        state = read_position(repo, dep, graph["positions"])
        if not check_release_due(state):
            print(f"release — {dep} · parent {parent} {parent_state} · skipped: "
                  f"{'its position did not read' if state is None else 'state ' + state[0]}")
            continue
        rc, out = run_loop_verb(repo, "loop_parents.py", ["route", "--build", dep, "--state", state[0],
                                                          "--root", str(repo)])
        route = next((ln for ln in out.split("\n") if ln.startswith("route ")), owner_items.read_last_line(out))
        print(f"release — {dep} · parent {parent} {parent_state} · {route}{' (dry-run)' if dry_run else ''}")
        if rc != 0 or dry_run:
            continue
        if " · move " in route:
            head = waits.run_git(repo, "rev-parse", "HEAD").strip()
            argv = ["record", "--build", dep, "--from", state[0], "--item", PARENT_ITEM, "--outcome", "withdrawn",
                    "--witness", head]
            rc, said = run_loop_verb(repo, "loop_transition.py", argv)
            print(next((ln for ln in said.split("\n") if ln.startswith("loop: recorded")),
                       owner_items.read_last_line(said, f"loop_transition.py record exited {rc}")))
        elif " · owner-item · " in route:
            try:
                with contextlib.chdir(repo):
                    owner_items.raise_owner_item("owner-write", dep, ["withdraw", "keep"], "keep", key=parent)
            except owner_items.Refused as exc:
                print(f"{owner_items.SAY} — refused · {exc}")


def run_wait_graph(repo, open_waits=None, dry_run=False):
    """S1: the graph built, printed, each cycle's item raised and each ended parent's dependents released."""
    graph = derive_wait_graph(repo, open_waits)
    print_wait_graph(graph, " (dry-run)" if dry_run else "")
    run_cycle_items(repo, graph, dry_run)
    run_parent_releases(repo, graph, dry_run)
    return graph


def main(argv) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", newline="\n")
    ap = argparse.ArgumentParser(prog="wait_graph.py")
    ap.add_argument("verb", choices=["show"])
    try:
        ap.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code else 0
    repo = os.getcwd()
    try:
        waits.read_node(repo, [f"+{waits.WAIT_NS}/*:{waits.CACHE_NS}waits/*"])
    except waits.Refused as exc:
        print(f"{SAY} — refused · {exc}")
        return 2
    print_wait_graph(derive_wait_graph(repo))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
