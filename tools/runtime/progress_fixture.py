#!/usr/bin/env python3
"""progress_fixture.py — the progress ledger's fixture (TOOL-dWellOiledMachine-46 S10, the §7 arm).

    python progress_fixture.py [--case <name>] [--plant <break>]   # every case, or one; exit 0 held, 1 a check failed
    python progress_fixture.py --list                              # the case names

Each case but `replay` builds its world with `lifecycle_fixture.LifeWorld`, the world builder `limits_fixture.py`
extends: a bare remote and the clones `a` and `b` under %TEMP% with short names, the unattended conf with
`RUN_CLAIMS` on, the build `fxProg` committed with its README, one spec and a running run-state file, its build
lease held by fleet tag `a` as session `o48-s1`. This fixture adds a `bin` first on PATH holding a stub `claude`,
which writes a transcript entry every turn and ends at `--max-turns`, with or without a commit, a findings list or a
refusal as the case's plan says, and plants the case's `runtime.no-progress`, `leases.expiry-hours` and
`runtime.act-ceiling`. The run-state file names no host and `RESUME_STALE_BOUND` is 40 s, so the supervisor's
`--beat` writes its lease records inside a case. `transcript-loop`, `reaped-twice` and `journal-only` copy the kits
the loop kit's writers read into the clone and plant the build at `building`, two moves committed as
`Gov-Transition` trailers. The supervisor runs in this process, one `run_beat` at a time, its position answering
the one instance `KEY` and its launch stood in by `run_launch_reserved` starting the stub, so every count, route
and renewal is the supervisor's own; the unattended driver, the loop kit and the policy kit run as processes.
`replay` plants two run records in a scratch repository. Every verb's last line is printed as `progress-fixture:
<case> · <verb> · exit <n> · <line>`, every check as `progress-fixture: ok|FAIL · <case> · <check>`, each case's
wall clock as `progress-fixture: <case> · <n> s`, and the run ends `progress-fixture: PASS|FAIL — <n> failed`. A
case past CASE_BOUND_S fails, named; each act is waited on at most ACT_BOUND_S.

THE PLANTS, each a break the cases it names must catch, red: `activity-counts`, an act read as progress where its
transcript moved and its unwitnessed commit counted as a unit commit, so a transcript entry resets the counts and
the lease renews on activity (AC1, AC2, AC3, AC5, AC6); `relaunch-reaped`, the reaped-twice check removed, so a
reaped instance is relaunched (AC4); `wait-counted`, the wait exemption removed (AC7); `detectors-route`,
`DETECTORS_ROUTE` set (AC8); `closed-ignored`, the replay reading no spec's status (AC9). A fence beat that renews is
a break of the unattended driver's `write_fence_beat`, staged there by whoever observes this arm (AC6).

The build is `fxProg` and its unit `TOOL-fxProg-1`: the slug grammar refuses a two-letter slug.

WHAT IT DOES NOT CHECK: a real act session, which the stub stands for, nor its workspace, which is clone `a`; a
second node's ledger; and a supervisor beating on its own, since each beat is called.
"""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import act  # noqa: E402  the act id
from bindings import FX_REMOTE  # noqa: E402  the fixtures' one remote name
import lifecycle_fixture  # noqa: E402  the world builder limits_fixture.py extends
import owner_fixture  # noqa: E402  the policy renderer and the session id
import owner_items  # noqa: E402  the driver's verbs and the mailbox rows
import progress  # noqa: E402  the ledger under test
import slots  # noqa: E402  the reservation an act holds
import supervise  # noqa: E402  the supervisor under test
import waits  # noqa: E402  the wait AC7 plants

SAY = "progress-fixture"
FX = "fxProg"
UNIT = f"TOOL-{FX}-1"
KEY = f"item.build.unit@{UNIT}#0a1b2c3d"
TURNS = 3
SMALL_HOURS = 0.0003
EXPIRY_HOURS = 0.0005
#: The wall clock one case may take, one act, and how long a case waits past a ceiling it planted (PINNED 2026-12-15).
CASE_BOUND_S = 1200
ACT_BOUND_S = 120
PAST_S = 3
#: AC7: the wait's deadline and the renewal interval planted for it (PINNED 2026-12-15).
WAIT_DEADLINE_S = 240
WAIT_INTERVAL_S = 45
STUB = r'''import json, os, pathlib, subprocess, sys, time
top = pathlib.Path(__file__).parent
plan = json.loads((top / "stub.plan.json").read_text(encoding="utf-8"))
with open(top / "stub.log", "a", encoding="utf-8") as fh:
    fh.write(json.dumps({"pid": os.getpid(), "argv": sys.argv[1:]}) + "\n")
argv = sys.argv[1:]
turns = int(argv[argv.index("--max-turns") + 1]) if "--max-turns" in argv else 1
for n in range(turns):   # a transcript entry every turn: activity
    with open(top / ("transcript-%d.jsonl" % os.getpid()), "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"turn": n}) + "\n")
    time.sleep(0.1)
if plan.get("commit"):   # a commit no commit-msg hook witnessed: activity too
    p = pathlib.Path("act-%d.txt" % os.getpid())
    p.write_text("act\n")
    subprocess.run(["git", "add", p.name], capture_output=True)
    subprocess.run(["git", "commit", "-q", "--no-verify", "-m", "the act's commit"], capture_output=True)
time.sleep(plan.get("sleep", 0))
out = {"outcome": "refused", "rule": plan["rule"]} if plan.get("rule") else (
    {"findings": plan["findings"]} if "findings" in plan else {})
done = plan.get("finish", False)
print(json.dumps({"type": "result", "subtype": "success" if done else "error_max_turns", "is_error": not done,
                  "structured_output": out}), flush=True)
'''


class ProgressWorld(lifecycle_fixture.LifeWorld):
    """The lifecycle world with the build `fxProg`, the case's policy, the stub `bin` first on PATH, a run-state
    file naming no host and a stale bound of 40 s, so the beat writes inside a case."""

    def __init__(self, case, plant, keys, kits=False):
        self.started = time.monotonic()
        policy = owner_fixture.render_policy(**{"runtime.agents-in-flight": 6, "run.owner-deadline": 1, **keys})
        super().__init__(case, plant, policy=policy, builds=(FX,), kits=kits)
        self.bin, self.stub, self.launches = self.top / "bin", self.top / "stub.py", 0
        self.bin.mkdir()
        files = {self.stub: STUB}
        if os.name == "nt":
            files[self.bin / "claude.cmd"] = f'@"{sys.executable}" "{self.stub}" %*\r\n'
        else:
            files[self.bin / "claude"] = f'#!/bin/sh\nexec "{sys.executable}" "{self.stub}" "$@"\n'
        for path, text in files.items():
            path.write_bytes(text.encode("utf-8"))
            path.chmod(0o755)
        os.environ["PATH"] = str(self.bin) + os.pathsep + os.environ.get("PATH", "")
        self.set_plan()
        run_md = self.clone / "memory" / "builds" / FX / "RUN.md"
        run_md.write_bytes(run_md.read_bytes().replace(b"\nhost: none\n", b"\nhost: absent\n"))
        conf = self.clone / ".unattended.conf"
        conf.write_bytes(conf.read_bytes().replace(b'RESUME_STALE_BOUND="5400"', b'RESUME_STALE_BOUND="40"'))
        if kits:   # the build at `building`, its moves the transition writer's trailers
            self.write_move("none", "designing", "item.entry.claim")
            self.write_move("designing", "building", "item.design.exit")
        self.run_git(self.clone, "add", "-A")
        self.run_git(self.clone, "commit", "-q", "--no-verify", "-m", "the progress fixture's run state")
        self.run_git(self.clone, "push", "-q", FX_REMOTE, "main")
        _rc, out = owner_items.run_driver(self.clone, "--lease", "status", "build", FX)
        cells = (out.strip().splitlines() or [""])[0].split("\t")
        self.epoch = int(cells[5]) if len(cells) > 5 and cells[5].isdigit() else 0
        self.since = int(time.time())

    def write_move(self, frm, to, item):
        head = self.run_git(self.clone, "rev-parse", "HEAD")[:8]
        self.run_git(self.clone, "commit", "-q", "--allow-empty", "--no-verify", "-m",
                     f"loop transition({FX}): {frm} -> {to}\n\n"
                     f"Gov-Transition: {frm} -> {to} · build={FX} · item={item} · sha={head}")

    def set_plan(self, **plan):
        (self.top / "stub.plan.json").write_text(json.dumps(plan), encoding="utf-8")

    def print_verb(self, verb, rc, out):
        print(f"{SAY}: {self.case} · {verb} · exit {rc} · {owner_items.read_last_line(out)}", flush=True)

    def check_bound(self):
        if time.monotonic() - self.started > CASE_BOUND_S:
            raise TimeoutError(f"the case ran past its {CASE_BOUND_S} s bound")

    def run_in(self, verb, fn, *args):
        """(the result, its output) of `fn(*args)` in this process, in clone `a`; the ledger's and the route's lines
        echoed."""
        self.check_bound()
        out = io.StringIO()
        with contextlib.chdir(self.clone), contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            got = fn(*args)
        text = out.getvalue()
        for ln in text.splitlines():
            if ln.startswith((f"{progress.SAY} — ", f"{supervise.SAY} — {FX} · renew", "replay — ")):
                print(f"{SAY}: {self.case} · {ln}", flush=True)
        self.print_verb(verb, got, text)
        return got, text

    def build_supervisor(self, attempts=None):
        """A supervisor of `fxProg` at the lease's epoch, `--max-turns` TURNS, its position answering KEY and its
        launch the stub's."""
        sup = supervise.Supervisor(self.clone, FX, self.epoch)
        sup.turns = TURNS
        if attempts is not None:
            sup.attempts = attempts
        nxt = {"item": "item.build.unit", "unit": UNIT, "actor": "role:gov-builder", "key": KEY}
        sup.run_position = lambda skip=(): None if KEY in skip else sup.run_launch(nxt)
        sup.run_launch_reserved = lambda n, _resume, _kept, size, res: self.run_stub_launch(sup, n, size, res)
        return sup

    def run_stub_launch(self, sup, nxt, size, res):
        """`run_launch_reserved`'s stand-in: the stub started in clone `a`, its process-ledger row, its slots and its
        `act-launch` line written as the supervisor writes them -> the act id."""
        self.launches += 1
        utc = supervise.read_utc_now()
        act_id = act.derive_act_id("a", nxt["key"], f"{utc}#{self.launches}")
        out = self.top / f"{act_id}.out"
        _rc, head = supervise.run_git(self.clone, "rev-parse", "HEAD")
        proc = supervise.build_act_process(["claude", "-p", f"act on {nxt['key']}", "--max-turns", str(sup.turns)],
                                           dict(os.environ), self.clone, out)
        sup.write_ledger_row(proc.pid, act_id)
        slots.set_reservation_act(sup.ledger, res, act_id, proc.pid)
        sup.acts[act_id] = {"key": nxt["key"], "item": nxt.get("item"), "unit": nxt.get("unit"),
                            "actor": nxt.get("actor"), "pid": proc.pid, "proc": proc, "out": str(out), "head": head,
                            "ws": self.clone, "epoch": sup.epoch, "rkey": None, "backend": None, "script": None,
                            "workflow": None, "res": res}
        sup.write_line("act-launch", act=act_id, key=nxt["key"], epoch=sup.epoch, pid=proc.pid, image="python",
                       utc=utc, item=nxt.get("item"), unit=nxt.get("unit"), workspace=self.clone.as_posix(),
                       out=out.as_posix(), slots=size, res=res)
        return act_id

    def run_beat(self, sup):
        return self.run_in("supervise beat", sup.run_beat)

    def run_act_wait(self, sup):
        """Until no act the supervisor holds is alive, at most ACT_BOUND_S."""
        end = time.monotonic() + ACT_BOUND_S
        while any(sup.check_live(a) for a in sup.acts.values()) and time.monotonic() < end:
            time.sleep(0.3)

    def run_acts(self, sup, n):
        """Beats until `n` act exits of KEY are in the ledger, each act waited on; at most 3n + 3 beats."""
        for _ in range(3 * n + 3):
            if len(self.read_ledger("exit")) >= n:
                break
            self.run_beat(sup)
            self.run_act_wait(sup)
        if len(self.read_ledger("exit")) < n:   # the last act's exit is read at the next beat
            self.run_beat(sup)
        return self.read_ledger("exit")

    def read_ledger(self, kind=None):
        return [r for r in progress.read_progress(FX, self.clone) if r["key"] == KEY and kind in (None, r["kind"])]

    def read_mail_rows(self):
        """The rows of `--mail read project`, the owner items among them."""
        return list(self.read_rows().values())

    def read_journal(self, cls):
        return [f for f in supervise.read_journal_fields(self.clone, FX, cls) if f.get("key") in (KEY, None)]

    def read_lease_records(self):
        """(commit time, renews, witness, subject-less body) of each build lease commit on the remote since the case
        started, oldest first."""
        out = self.run_git(self.origin, "log", "--first-parent", "--format=%ct%x1f%B%x1e", f"refs/gov/leases/{FX}/build")
        recs = []
        for entry in out.split("\x1e"):
            when, _sep, body = entry.strip().partition("\x1f")
            if when.isdigit() and int(when) >= self.since:
                kv = dict(ln.split(": ", 1) for ln in body.splitlines() if ": " in ln)
                recs.append((int(when), kv.get("renews", "-"), kv.get("witness", "-")))
        recs.reverse()
        print(f"{SAY}: {self.case} · -> lease records · {len(recs)} · "
              f"{' '.join(f'{r[1]}@{r[0] - self.since}s' for r in recs)}", flush=True)
        return recs

    def read_verdict(self):
        """The build lease's verdict, the fifth field of its `--claims` row."""
        _rc, out = owner_items.run_driver(self.clone, "--claims")
        row = next((ln.split("\t") for ln in out.splitlines() if ln.split("\t")[0] == FX), [])
        verdict = row[4] if len(row) > 4 else "unread"
        print(f"{SAY}: {self.case} · -> --claims {FX} · {verdict}", flush=True)
        return verdict

    def read_moves(self):
        """Each backward move's message and patch: the draw is a line the move adds to the run-state file."""
        lines = [b for b in self.run_git(self.clone, "log", "-p", "--format=%x1e%B").split("\x1e")
                 if f"loop transition({FX}): " in b and "building -> designing" in b]
        print(f"{SAY}: {self.case} · -> back moves · {len(lines)}", flush=True)
        return lines

    def remove(self):
        try:
            rows = [json.loads(ln) for ln in (self.top / "stub.log").read_text(encoding="utf-8").splitlines() if ln]
        except OSError:
            rows = []
        for row in rows:
            supervise.run_tree_kill(row["pid"])
        time.sleep(1)
        super().remove()


@contextlib.contextmanager
def build_progress_world(case, plant, keys, kits=False):
    w = ProgressWorld(case, plant, keys, kits)
    try:
        yield w
    finally:
        w.remove()


def run_case_transcript_loop(plant):
    """AC1: an act writing its transcript every turn and never finishing or witnessing: its relaunches stop at
    RESUME_ATTEMPTS counted over its life, a routed row, the B8 move with its route-back draw, no park and no item."""
    attempts = 3
    with build_progress_world("transcript-loop", plant, {}, kits=True) as w:
        sup = w.build_supervisor(attempts)
        for _ in range(3 * (attempts + 1) + 3):
            if w.read_ledger("routed"):
                break
            w.run_beat(sup)
            w.run_act_wait(sup)
        w.run_beat(sup)
        launches = [f for f in w.read_journal("act-launch")]
        capped = [f for f in w.read_journal("relaunch") if f.get("outcome") == "cap reached"]
        moves = w.read_moves()
        run_md = (w.clone / "memory" / "builds" / FX / "RUN.md").read_text(encoding="utf-8")
        items = [r for r in w.read_mail_rows() if r[6].startswith(f"{owner_items.SAY} ")]
        return [("AC1 the relaunches stop at RESUME_ATTEMPTS over the instance's life",
                 len(launches) == attempts + 1 and len(capped) == 1 and len(w.read_ledger("relaunch")) == attempts,
                 (len(launches), len(capped), len(w.read_ledger("relaunch")))),
                ("AC1 a routed row is written", len(w.read_ledger("routed")) == 1, w.read_ledger("routed")),
                ("AC1 the transition records B8, building -> designing on item.build.unit-pass, with a route-back draw",
                 len(moves) == 1 and "item=item.build.unit-pass" in moves[0] and "route-back" in moves[0],
                 moves[:1]),
                ("AC1 no park and no owner item", "held-at:" not in run_md and " park " not in run_md and not items,
                 ([r[6] for r in items], "held-at:" in run_md))]


def run_case_repeat_raised(plant):
    """AC2: five acts repeating one findings digest under runtime.no-progress 5: four repeat lines, and one
    no-progress line, at the fifth."""
    with build_progress_world("repeat-raised", plant, {"runtime.no-progress": 5}) as w:
        w.set_plan(finish=True, findings=["red: the same finding"])
        sup = w.build_supervisor()
        w.run_acts(sup, 4)
        early = w.read_journal("no-progress")
        w.run_acts(sup, 5)
        repeats = [f for f in w.read_journal("repeat") if f.get("of") == "digest"]
        stuck = w.read_journal("no-progress")
        return [("AC2 four repeat lines of=digest", len(repeats) == 4, repeats),
                ("AC2 no no-progress line before the fifth act", not early, early),
                ("AC2 one no-progress line at the fifth, count=5, route=none",
                 len(stuck) == 1 and stuck[0].get("count") == "5" and stuck[0].get("route") == "none", stuck)]


def run_case_exact_count(plant):
    """AC3: three acts with no new witness under the default 3: the second journals none, the third count=3."""
    with build_progress_world("exact-count", plant, {}) as w:
        w.set_plan(finish=True)
        sup = w.build_supervisor()
        w.run_acts(sup, 2)
        second = w.read_journal("no-progress")
        w.run_acts(sup, 3)
        third = w.read_journal("no-progress")
        return [("AC3 the second act journals no no-progress line", not second, second),
                ("AC3 the third journals no-progress · count=3", len(third) == 1 and third[0].get("count") == "3",
                 third)]


def run_case_reaped_twice(plant):
    """AC4: one instance reaped twice at runtime.act-ceiling with no new witness: a routed row follows the second
    reap and no third act-launch line is written for its key."""
    with build_progress_world("reaped-twice", plant, {"runtime.act-ceiling": SMALL_HOURS}, kits=True) as w:
        w.set_plan(sleep=600)
        sup = w.build_supervisor()
        for _ in range(10):
            if len(w.read_ledger("reap")) >= 2 and w.read_ledger("routed"):
                break
            w.run_beat(sup)
            time.sleep(PAST_S)
        for _ in range(2):
            w.run_beat(sup)
            time.sleep(PAST_S)
        rows = w.read_ledger()
        kinds = [r["kind"] for r in rows]
        second = [i for i, k in enumerate(kinds) if k == "reap"][1:2]
        launches = w.read_journal("act-launch")
        return [("AC4 two reaps of the instance, each at the act ceiling",
                 kinds.count("reap") == 2 and len([f for f in w.read_journal("act-killed")
                                                   if f.get("reason") == "act-ceiling"]) == 2, kinds),
                ("AC4 a routed row follows the second reap", bool(second) and "routed" in kinds[second[0]:], kinds),
                ("AC4 no third act-launch line for the key", len(launches) == 2, len(launches))]


def run_case_active_loop(plant):
    """AC5: a holder whose acts commit and write transcripts and never witness, under leases.expiry-hours 0.0005 and
    the supervisor beating: every lease record carries renews: no, and --claims reads the lease stale."""
    with build_progress_world("active-loop", plant, {"leases.expiry-hours": EXPIRY_HOURS}) as w:
        w.set_plan(finish=True, commit=True)
        sup = w.build_supervisor()
        for _ in range(4):
            w.run_acts(sup, len(w.read_ledger("exit")) + 1)
            time.sleep(10)   # a quarter of the 40 s stale bound, so the next beat is due
        recs = w.read_lease_records()
        time.sleep(PAST_S)
        verdict = w.read_verdict()
        return [("AC5 the supervisor's beats wrote lease records, every one renews: no",
                 bool(recs) and all(r[1] == "no" for r in recs), recs),
                ("AC5 --claims reads the build lease stale past leases.expiry-hours", verdict == "stale", verdict)]


def run_case_red_pushes(plant):
    """AC6: fix passes pushing one red verdict through the fence: each push's lease record renews: no, the repeats
    journaled, and the lease reads stale past leases.expiry-hours."""
    with build_progress_world("red-pushes", plant, {"leases.expiry-hours": EXPIRY_HOURS}) as w:
        w.set_plan(finish=True, commit=True, findings=["red: run-gates leg x"])
        sup = w.build_supervisor()
        fenced = []
        for n in range(1, 4):
            w.run_acts(sup, n)
            rc, out = owner_items.run_driver(w.clone, "--lease", "fence", "build", FX)
            w.print_verb("unattended.sh --lease fence", rc, out)
            m = re.search(r"^fence — (\S+) ([0-9a-f]{40}) ([0-9a-f]{40})$", out, re.M)
            if m:
                w.run_git(w.clone, "push", "-q", "--atomic", f"--force-with-lease={m[1]}:{m[2]}", FX_REMOTE,
                          f"{m[3]}:{m[1]}", "HEAD:refs/heads/main")
                fenced.append(m[3])
        recs = w.read_lease_records()
        beats = [w.run_git(w.clone, "log", "-1", "--format=%B", sha) for sha in fenced]
        time.sleep(PAST_S)
        verdict = w.read_verdict()
        repeats = [f for f in w.read_journal("repeat") if f.get("of") == "digest"]
        return [("AC6 three fenced pushes, each lease record renews: no",
                 len(fenced) == 3 and all("\nrenews: no" in f"\n{b}" for b in beats)
                 and all(r[1] == "no" for r in recs), (len(fenced), recs)),
                ("AC6 the one red verdict journals a repeat at each push after the first", len(repeats) == 2, repeats),
                ("AC6 the lease reads stale past leases.expiry-hours", verdict == "stale", verdict)]


def run_case_wait_exempt(plant):
    """AC7: an open wait inside its deadline: its acts add no count and the lease renews once per planted interval;
    past its deadline the next act counts and no further renewal is written."""
    with build_progress_world("wait-exempt", plant, {"leases.expiry-hours": EXPIRY_HOURS,
                                                     "runtime.no-progress": 2}) as w:
        progress.WAIT_RENEW_SECONDS = WAIT_INTERVAL_S
        declared = time.time()
        w.run_in("waits.py declare", waits.declare_wait, "pause", "fx-poll", FX, "-", WAIT_DEADLINE_S, "default",
                 w.clone)
        with contextlib.chdir(w.clone):   # fetched into the cache, so the supervisor's cached read finds it
            tip = (progress.read_open_wait(FX, w.clone) or {}).get("tip", "-")
        print(f"{SAY}: {w.case} · -> the open wait's tip · {tip[:12]}", flush=True)
        w.set_plan(finish=True)
        sup = w.build_supervisor()
        while time.time() - declared < WAIT_DEADLINE_S - WAIT_INTERVAL_S:
            w.run_acts(sup, len(w.read_ledger("exit")) + 1)
        renewals = [r for r in w.read_lease_records() if r[1] == "yes" and r[2] == tip]
        while time.time() - declared < WAIT_DEADLINE_S + PAST_S:
            time.sleep(1)
        w.run_acts(sup, len(w.read_ledger("exit")) + 2)
        rows = w.read_ledger("exit")   # a row's time places it inside the deadline or past it, whatever the load
        inside = [r for r in rows if int(r["t"]) < declared + WAIT_DEADLINE_S - PAST_S]
        after = [r for r in rows if int(r["t"]) > declared + WAIT_DEADLINE_S + PAST_S]
        stuck_inside = [f for f in w.read_journal("no-progress") if f.get("act") in {r["act"] for r in inside}]
        late = [r for r in w.read_lease_records() if r[1] == "yes" and r[2] == tip
                and r[0] > declared + WAIT_DEADLINE_S + PAST_S]
        gaps = [b[0] - a[0] for a, b in zip(renewals, renewals[1:])]
        progress.WAIT_RENEW_SECONDS = 3600
        return [("AC7 the acts inside the deadline name the wait and add no count",
                 bool(inside) and all(r["wait"] != "-" for r in inside) and not stuck_inside,
                 ([r["wait"] for r in inside], stuck_inside)),
                (f"AC7 the lease renews on the wait once per {WAIT_INTERVAL_S} s",
                 len(renewals) >= 2 and all(g >= WAIT_INTERVAL_S for g in gaps), (len(renewals), gaps)),
                ("AC7 past the deadline the next act counts and no renewal is written",
                 bool(after) and after[0]["wait"] == "-" and progress.measure_stalled_acts(w.read_ledger(), KEY) >= 1
                 and not late, ([r["wait"] for r in after], len(late)))]


def run_case_journal_only(plant):
    """AC8: the no-progress count reached: its line carries route=none and no transition is written."""
    with build_progress_world("journal-only", plant, {}, kits=True) as w:
        w.set_plan(finish=True)
        sup = w.build_supervisor()
        w.run_acts(sup, 3)
        stuck = w.read_journal("no-progress")
        moves = w.read_moves()
        return [("AC8 the no-progress line carries route=none", len(stuck) == 1 and stuck[0].get("route") == "none",
                 stuck),
                ("AC8 no transition and no routed row", not moves and not w.read_ledger("routed"), len(moves))]


REPLAY_RECORD = """# fxRe run log

## Timeline

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
{rows}
"""


def run_case_replay(_plant):
    """AC9: two planted run records, one whose unit reran three times and then reached CLOSED: one would-be
    no-progress instance, marked a false positive."""
    top = pathlib.Path(tempfile.mkdtemp(prefix="p46-", dir=os.environ.get("TEMP") or None)).absolute()
    started = time.monotonic()
    try:
        def run_scratch_git(*args, when=None):
            env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            if when:
                env.update(GIT_AUTHOR_DATE=f"@{when} +0000", GIT_COMMITTER_DATE=f"@{when} +0000")
            subprocess.run(["git", *args], cwd=str(top), env=env, capture_output=True, check=True, timeout=120)

        run_scratch_git("init", "-q", "-b", "main")
        run_scratch_git("config", "user.email", "fx@progress.test")
        run_scratch_git("config", "user.name", "progress fixture")
        base = 1765000000
        stamp = lambda t: time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))  # noqa: E731
        folder = top / "memory" / "builds" / "fxRe"
        (folder / "build").mkdir(parents=True)
        (folder / "spec").mkdir()
        rec_a = folder / "build" / "2026-12-01-build-TOOL-fxRe-1-runlog-aaaa1111.md"
        rec_b = folder / "build" / "2026-12-02-build-TOOL-fxRe-2-runlog-bbbb2222.md"
        row = "| {} | run-state | dispatch | {} | - | - | - |"
        rec_a.write_text(REPLAY_RECORD.format(rows="\n".join(row.format(stamp(base + 600 * i), "TOOL-fxRe-1")
                                                             for i in range(4))), encoding="utf-8")
        rec_b.write_text(REPLAY_RECORD.format(rows="\n".join(row.format(stamp(base + 600 * i), "TOOL-fxRe-2")
                                                             for i in range(2))), encoding="utf-8")
        for n in (1, 2):
            (folder / "spec" / f"2026-12-01-spec-TOOL-fxRe-{n}.md").write_text(
                f"# TOOL-fxRe-{n} — a planted unit\n\n**Status:** CLOSED · rev-1 · 2026-12-02 · node a · Tier-1\n",
                encoding="utf-8")
        run_scratch_git("add", "-A")
        run_scratch_git("commit", "-q", "-m", "the planted records", when=base - 60)
        run_scratch_git("commit", "-q", "--allow-empty", "-m", "build(fxRe): TOOL-fxRe-1 the fourth act's pass", when=base + 1900)
        for i in range(2):
            run_scratch_git("commit", "-q", "--allow-empty", "-m", f"build(fxRe): TOOL-fxRe-2 pass {i}", when=base + 600 * i + 60)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = progress.run_replay([rec_a.relative_to(top).as_posix(), rec_b.relative_to(top).as_posix()],
                                     repo=top)
        text = out.getvalue()
        for ln in text.splitlines():
            print(f"{SAY}: replay · {ln}", flush=True)
        marks = re.findall(r"^replay — \S+ · (TOOL-fxRe-\d) · no-progress at count (\d+) .* · (false positive|a true stop)",
                           text, re.M)
        if time.monotonic() - started > CASE_BOUND_S:
            raise TimeoutError(f"the case ran past its {CASE_BOUND_S} s bound")
        return [("AC9 one would-be no-progress instance, TOOL-fxRe-1 at count 3, marked a false positive",
                 rc == 0 and marks == [("TOOL-fxRe-1", "3", "false positive")]
                 and "1 instance(s) marked · 1 false positive(s)" in text, marks)]
    finally:
        def remove_readonly(func, path, _exc):   # git writes its objects read-only on Windows
            with contextlib.suppress(OSError):
                os.chmod(path, 0o700)
                func(path)
        shutil.rmtree(top, onexc=remove_readonly)


CASES = {"transcript-loop": run_case_transcript_loop, "repeat-raised": run_case_repeat_raised,
         "exact-count": run_case_exact_count, "reaped-twice": run_case_reaped_twice,
         "active-loop": run_case_active_loop, "red-pushes": run_case_red_pushes, "wait-exempt": run_case_wait_exempt,
         "journal-only": run_case_journal_only, "replay": run_case_replay}
PLANTS = ("activity-counts", "relaunch-reaped", "wait-counted", "detectors-route", "closed-ignored")


def set_plant(plant):
    """The break `plant` applied to this process's modules."""
    if plant == "activity-counts":
        outcome = supervise.Supervisor.derive_progress_outcome
        supervise.Supervisor.derive_progress_outcome = lambda self, a, result, _w: outcome(self, a, result, "ok")
        progress.derive_new = lambda prior, row: row["kind"] in progress.ACT_KINDS
    elif plant == "relaunch-reaped":
        progress.check_reaped_twice = lambda rows, key: False
    elif plant == "wait-counted":
        progress.measure_stalled_acts = lambda rows, key: sum(
            1 for r in progress.read_since_progress(rows, key) if r["kind"] in progress.ACT_KINDS)
    elif plant == "detectors-route":
        progress.DETECTORS_ROUTE = True
    elif plant == "closed-ignored":
        progress.check_unit_closed = lambda *a: False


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
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {case} · {check}{'' if ok else ' · %s' % (got,)}"[:2000],
                  flush=True)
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
    ap = argparse.ArgumentParser(prog="progress_fixture.py")
    ap.add_argument("--case", choices=sorted(CASES))
    ap.add_argument("--plant", choices=PLANTS)
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args(argv)
    if args.list:
        print("\n".join(CASES))
        return 0
    if not (args.case or args.plant):
        check_suite_grant(os.path.basename(sys.argv[0]), "the runtime progress fixtures leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
    return run_fixture(args.case, args.plant)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
