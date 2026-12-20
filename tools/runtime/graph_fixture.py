#!/usr/bin/env python3
"""graph_fixture.py — the wait graph's fixture (TOOL-dWellOiledMachine-50 S7, the §7 arm).

    python graph_fixture.py [--case <name>] [--plant <break>]   # every case, or one; exit 0 held, 1 a check failed
    python graph_fixture.py --list                              # the case names

Each case but `backlog-parity` builds its world with `lifecycle_fixture.LifeWorld`, the world builder
`limits_fixture.py` extends: a bare remote and the clones `a` and `b` under %TEMP% with short names, the unattended
conf with `RUN_CLAIMS` on, the case's builds committed with their READMEs, one spec and a running run-state file,
their build leases held by fleet tag `a` as session `o48-s1`, and `run.owner-deadline` planted at one hour.
`parent-incomplete` also copies the kits the position engine reads into the clone, plants `deps.on-parent-withdrawn`
at each of its three values, one world per value, and commits the parent's and the dependent's moves as
`Gov-Transition` trailers. The waits are declared and swept in this process, in clone `a`, through `waits.py`'s
own functions; the unattended driver and the loop kit's `position.py`, `loop_parents.py` and `loop_transition.py`
run as processes found by `resolve_kit_dir`. Every verb's last line and exit is printed as `graph-fixture: <case> ·
<verb> · exit <n> · <line>`, the graph's lines as they print, the owner items and transitions read back as `-> `
lines, every check as `graph-fixture: ok|FAIL · <case> · <check>`, each case's wall clock as `graph-fixture: <case>
· <n> s`, and the run ends `graph-fixture: PASS|FAIL — <n> failed`. A case past CASE_BOUND_S fails, named; each
driver verb is bounded by the driver's own bound and each loop verb by `wait_graph.LOOP_TIMEOUT_S`.

THE PLANTS, each a break the cases it names must catch, red: `every-sweep`, the half-deadline check answering yes
for every wait, so the graph is built at every sweep (AC1); `cycle-key-by-time`, a cycle's owner item keyed by the
sweep's time and not by its members, so a cycle met again posts again (AC3); `release-twice`, the release's once
check removed and its `owner-write` item keyed by the sweep's time (AC4, under `withdraw-too`); `unrotated`, the
walk reporting a cycle once per member it is entered from (AC2, AC5).

The builds are `fxHalf`, `fyHalf`, `fxCyc`, `fyCyc`, `fxPar` and `fzDep`, not the spec's `fx`, `fy` and `fz`: the
slug grammar refuses a two-letter slug.

WHAT IT DOES NOT CHECK: a second node's clock, since both clones share this one; a parent ending through the real
transition writer, whose moves are planted as trailers the reader reads; and a parent read `withdrawn` from its
run-state file, which `loop_parents.py --selftest` covers.
"""
from __future__ import annotations

import argparse
import contextlib
import io
import os
import pathlib
import sys
import time

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import launch  # noqa: E402  the kit's inline resolve_kit_dir
import lifecycle_fixture  # noqa: E402  the world builder this fixture extends
import owner_fixture  # noqa: E402  the policy renderer
import owner_items  # noqa: E402  the item raiser the plants wrap
import wait_graph  # noqa: E402  the graph under test
import waits  # noqa: E402  the sweep that triggers it

SAY = "graph-fixture"
#: AC1's deadline: the first sweep starts at 40% of it and the second past half (PINNED 2026-12-15).
HALF_DEADLINE_S = 120
#: AC2's lease wait: past half before the first of three sweeps, and still open at the third (PINNED 2026-12-15).
CYCLE_DEADLINE_S = 300
#: AC4's trigger waits, timed, one declared before each sweep: past half at the sweep's sighting and not yet past the
#: whole, which a sweep's own fetch reaches some seconds after it starts (PINNED 2026-12-15).
TRIGGER_S = 60
#: How long a case waits past a half it planted: the deadline is judged strictly after, in whole seconds.
PAST_S = 3
#: The wall clock one case may take; `parent-incomplete` builds three worlds (PINNED 2026-12-15).
CASE_BOUND_S = 3600
VALUES = ("replan", "adopt-parent-work", "withdraw-too")
KEPT = "branch/fxPar-run"


class GraphWorld(lifecycle_fixture.LifeWorld):
    """The lifecycle world with the case's builds, parents and `deps.on-parent-withdrawn` value."""

    def __init__(self, case, plant, builds, parents=None, kits=False, value=None):   # noqa: PLR0913
        keys = {"run.owner-deadline": 1}
        if value:
            keys["deps.on-parent-withdrawn"] = value
        self.bound = time.monotonic() + CASE_BOUND_S
        super().__init__(case, plant, policy=owner_fixture.render_policy(**keys), builds=builds, parents=parents,
                         kits=kits)

    def print_verb(self, verb, rc, out):
        print(f"{SAY}: {self.case} · {verb} · exit {rc} · {owner_items.read_last_line(out)}", flush=True)

    def check_bound(self):
        if time.monotonic() > self.bound:
            raise TimeoutError(f"the case ran past its {CASE_BOUND_S} s bound")

    def run_in(self, verb, fn, *args):
        """(the result, its output) of `fn(*args)` in this process, in clone `a`; the output is echoed."""
        self.check_bound()
        out = io.StringIO()
        with contextlib.chdir(self.clone), contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            got = fn(*args)
        text = out.getvalue()
        for ln in text.splitlines():
            if ln.startswith(("graph — ", "edge — ", "release — ", "loop: recorded", "owner item — ", "cycle: ")):
                print(f"{SAY}: {self.case} · {ln}", flush=True)
        self.print_verb(verb, got, text)
        return got, text

    def run_declare(self, record, build, on, seconds):
        """One `pause` wait declared with the outcome `default`, so passing its deadline raises no item."""
        return self.run_in(f"waits.py declare {record}", waits.declare_wait, "pause", record, build, on, seconds,
                           "default", self.clone)

    def run_sweep(self):
        return self.run_in("waits.py sweep", waits.sweep_waits, self.clone)

    def read_items(self, prefix):
        rows = [r for r in self.read_rows().values() if r[6].startswith(prefix)]
        print(f"{SAY}: {self.case} · -> owner items {prefix} · {len(rows)} · {' | '.join(r[6] for r in rows)}",
              flush=True)
        return rows

    def read_moves(self, slug):
        lines = [s for s in self.run_git(self.clone, "log", "--format=%s").split("\n")
                 if s.startswith(f"loop transition({slug}): ")]
        print(f"{SAY}: {self.case} · -> transitions {slug} · {len(lines)} · {' | '.join(lines)}", flush=True)
        return lines

    def write_move(self, slug, frm, to, item):
        """One move committed as the transition writer's trailer, its witness HEAD."""
        head = self.run_git(self.clone, "rev-parse", "HEAD")[:8]
        self.run_git(self.clone, "commit", "-q", "--allow-empty", "--no-verify", "-m",
                     f"loop transition({slug}): {frm} -> {to}\n\n"
                     f"Gov-Transition: {frm} -> {to} · build={slug} · item={item} · sha={head}")


@contextlib.contextmanager
def build_graph_world(case, plant, builds, **kw):
    w = GraphWorld(case, plant, builds, **kw)
    try:
        yield w
    finally:
        w.remove()


def run_case_half(plant):
    """AC1: a wait on another build's lease: at 40% of its deadline the sweep builds no graph; past half it prints
    `graph —` with the planted edge."""
    with build_graph_world("half", plant, ("fxHalf", "fyHalf")) as w:
        t0 = time.monotonic()
        w.run_declare("h1", "fxHalf", "refs/gov/leases/fyHalf/build", HALF_DEADLINE_S)
        t1 = time.monotonic()
        time.sleep(max(0.0, t0 + HALF_DEADLINE_S * 0.4 - time.monotonic()))
        early = time.monotonic() - t0
        _rc, before = w.run_sweep()
        time.sleep(max(0.0, t1 + HALF_DEADLINE_S / 2 + PAST_S - time.monotonic()))
        late = time.monotonic() - t0
        _rc, after = w.run_sweep()
    print(f"{SAY}: half · swept at {int(early)} s and {int(late)} s of a {HALF_DEADLINE_S} s deadline", flush=True)
    return [("AC1 at 40% of the deadline the sweep prints no graph line", "graph — " not in before, before[-600:]),
            ("AC1 past half the sweep prints the graph with the planted edge",
             "graph — 2 build(s) · 1 edge(s) · 0 cycle(s)" in after
             and "edge — fxHalf → fyHalf · wait refs/gov/waits/fxHalf/" in after, after[-800:])]


def run_case_two_builds(plant):
    """AC2, AC3: fxCyc asks fyCyc an open question while fyCyc waits on fxCyc's lease, past half: one cycle, one owner
    item naming both; three sweeps post exactly one."""
    with build_graph_world("two-builds", plant, ("fxCyc", "fyCyc")) as w:
        body = w.top / "q1.txt"
        body.write_bytes(b"the fixture's question to fyCyc\n")
        w.run_driver_on("a", "--mail", "post", "fxCyc", "--to", "build:fyCyc", "--kind", "question", "--subject",
                        "q1", "--default", "ok", str(body))
        w.run_declare("c1", "fyCyc", "refs/gov/leases/fxCyc/build", CYCLE_DEADLINE_S)
        t1 = time.monotonic()
        time.sleep(max(0.0, t1 + CYCLE_DEADLINE_S / 2 + PAST_S - time.monotonic()))
        sweeps = [w.run_sweep()[1]]
        first = w.read_items("owner item cycle ")
        sweeps += [w.run_sweep()[1] for _n in range(2)]
        last = time.monotonic() - t1
        items = w.read_items("owner item cycle ")
        text = w.run_git(w.clone, "log", "-1", "--format=%B", first[0][9]) if len(first) == 1 else ""
    print(f"{SAY}: two-builds · the third sweep ended {int(last)} s into a {CYCLE_DEADLINE_S} s deadline", flush=True)
    one = sweeps[0]
    return [("AC2 the sweep prints both edges and 1 cycle(s)",
             "· 2 edge(s) · 1 cycle(s)" in one and "edge — fxCyc → fyCyc · mail question " in one
             and "edge — fyCyc → fxCyc · wait refs/gov/waits/fyCyc/" in one, one[-800:]),
            ("AC2 one owner item cycle is posted, its body naming fxCyc and fyCyc",
             len(first) == 1 and "cycle: fxCyc → fyCyc → fxCyc" in text and first[0][6] == "owner item cycle fxCyc "
             "fxCyc+fyCyc", ([r[6] for r in first], text[-400:])),
            ("AC3 every one of three sweeps met the cycle", all("· 1 cycle(s)" in s for s in sweeps),
             [s.count("· 1 cycle(s)") for s in sweeps]),
            ("AC3 exactly one owner item cycle exists after three sweeps", len(items) == 1, [r[6] for r in items])]


def write_parent_plant(w):
    """fxPar's run-state file names its kept branch; fzDep moved into designing, fxPar into designing then ended
    incomplete, each a planted trailer."""
    run = w.clone / "memory" / "builds" / "fxPar" / "RUN.md"
    run.write_bytes(run.read_bytes().replace(b"phase: RUNNING\n", f"phase: RUNNING\nrun-branch: refs/heads/{KEPT}\n"
                                             .encode("utf-8"), 1))
    w.run_git(w.clone, "add", "-A")
    w.run_git(w.clone, "commit", "-q", "--no-verify", "-m", "fxPar's kept branch")
    w.run_git(w.clone, "branch", KEPT)
    w.write_move("fzDep", "none", "designing", "item.entry.claim")
    w.write_move("fxPar", "none", "designing", "item.entry.claim")
    w.write_move("fxPar", "designing", "incomplete", "@any")


def run_case_parent_incomplete(plant):
    """AC4: fzDep's parent fxPar last moved to incomplete; replan and adopt-parent-work record fzDep's move to
    planning, withdraw-too posts one owner-write item for fzDep; a second sweep adds nothing."""
    results = []
    for value in VALUES:
        with build_graph_world("parent-incomplete", plant, ("fxPar", "fzDep"), parents={"fzDep": "fxPar"}, kits=True,
                               value=value) as w:
            write_parent_plant(w)
            counts = []
            for n in (1, 2):
                w.run_declare(f"p{n}", "fzDep", "-", TRIGGER_S)
                time.sleep(TRIGGER_S / 2 + PAST_S)
                _rc, out = w.run_sweep()
                counts.append((len(w.read_moves("fzDep")) - 1,
                               len(w.read_items("owner item owner-write fzDep fxPar")), out))
        moved = value != "withdraw-too"
        want = (1, 0) if moved else (0, 1)
        results += [(f"AC4 {value}: the first sweep {'records the move to planning' if moved else 'posts one item'}",
                     counts[0][:2] == want and ("loop: recorded · designing -> planning" in counts[0][2]) == moved,
                     (counts[0][:2], counts[0][2][-800:])),
                    (f"AC4 {value}: a second sweep builds the graph again and adds nothing",
                     counts[1][:2] == want and "graph — " in counts[1][2], (counts[1][:2], counts[1][2][-800:]))]
    return results


def run_case_backlog_parity(_plant):
    """AC5: backlog.py's walk and the inline one over a three-member hold cycle entered from each member."""
    sys.path.insert(0, str(launch.resolve_kit_dir("memory-tree", "backlog.py", HERE)))
    import backlog  # noqa: PLC0415  the memory-tree kit's grader, read in place as owner_fixture reads its renderer
    ring = [("fxPar", "fyCyc"), ("fyCyc", "fzDep"), ("fzDep", "fxPar")]
    results = []
    for start in range(3):
        edges = {}
        for a, b in ring[start:] + ring[:start] + [("fzDep", "dead"), ("dead", "fzDep")]:
            edges.setdefault(a, []).append(b)
        live = (lambda node: node != "dead")
        ours, theirs = wait_graph.scan_cycles(edges, live), backlog.scan_cycles(edges, live)
        print(f"{SAY}: backlog-parity · -> entered at {ring[start][0]} · inline {ours} · backlog {theirs}", flush=True)
        results.append((f"AC5 entered at {ring[start][0]}: both walks return the one cycle rotated to fxPar",
                        ours == theirs == [("fxPar", "fyCyc", "fzDep")], (ours, theirs)))
    return results


CASES = {"half": run_case_half, "two-builds": run_case_two_builds, "parent-incomplete": run_case_parent_incomplete,
         "backlog-parity": run_case_backlog_parity}
PLANTS = ("every-sweep", "cycle-key-by-time", "release-twice", "unrotated")


def scan_unrotated(edges, live=None):
    """The `unrotated` break: each cycle reported as the path it was found along, so once per member."""
    keep = live if live is not None else (lambda node: True)
    found = []
    for start in [a for a in sorted(edges) if keep(a)]:
        stack = [(start, (start,))]
        while stack:
            node, path = stack.pop()
            for nxt in sorted(edges.get(node, ())):
                if keep(nxt) and nxt == start:
                    found.append(path)
                elif keep(nxt) and nxt not in path:
                    stack.append((nxt, path + (nxt,)))
    return found


def set_plant(plant):
    """The break `plant` applied to this process's modules."""
    if plant == "every-sweep":
        waits.check_half_passed = lambda passed, wait: True
    elif plant == "unrotated":
        wait_graph.scan_cycles = scan_unrotated
    elif plant in ("cycle-key-by-time", "release-twice"):
        kind = "cycle" if plant == "cycle-key-by-time" else "owner-write"
        raise_item = owner_items.raise_owner_item

        def run_keyed_by_time(k, *args, **kw):
            if k == kind:
                kw["key"] = f"{kw.get('key', '')}@{time.time_ns()}"
            return raise_item(k, *args, **kw)
        owner_items.raise_owner_item = run_keyed_by_time
        if plant == "release-twice":
            wait_graph.check_release_due = lambda state: state is not None


def run_fixture(name=None, plant=None) -> int:
    set_plant(plant)
    bad = 0
    for case in [name] if name else list(CASES):
        t0 = time.monotonic()
        try:
            results = CASES[case](plant)
        except Exception as exc:  # noqa: BLE001 — a case that raised is a failed case, named
            results = [(f"{case} ran", False, f"{type(exc).__name__}: {exc}")]
        for check, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {case} · {check}{'' if ok else ' · %s' % (got,)}", flush=True)
        print(f"{SAY}: {case} · {int(time.monotonic() - t0)} s", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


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


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    ap = argparse.ArgumentParser(prog="graph_fixture.py")
    ap.add_argument("--case", choices=sorted(CASES))
    ap.add_argument("--plant", choices=PLANTS)
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args(argv)
    if args.list:
        print("\n".join(CASES))
        return 0
    if not (args.case or args.plant):
        check_suite_grant(os.path.basename(sys.argv[0]), "the runtime graph fixtures leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
    return run_fixture(args.case, args.plant)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
