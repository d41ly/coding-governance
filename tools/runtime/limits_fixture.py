#!/usr/bin/env python3
"""limits_fixture.py — the supervisor's waits' fixture (TOOL-dWellOiledMachine-47 S10, the §7 arm).

    python limits_fixture.py [--case <name>] [--plant <break>]   # every case, or one; exit 0 held, 1 a check failed
    python limits_fixture.py --list                              # the case names

Each case builds its world with `lifecycle_fixture.LifeWorld`, the lifecycle requests' world builder over the owner
items' one: a bare remote and the clones `a` and `b` under %TEMP% with short names, on fleet tags `a` and `b`, the
unattended conf with `RUN_CLAIMS` on, the build `fxLimit` committed with a running run-state file and its build lease
held by tag `a` as session `o48-s1`. The policy plants `runtime.hold-ceiling` and `runtime.act-ceiling` at 0.0003
hours, `runtime.restarts` at 3 and `runtime.agents-in-flight` at 6. This fixture adds a `bin` first on PATH holding a
stub `claude`, which plants a limit by writing a transcript whose API-error record resets a week ahead on a weekly
limit, and handing a StopFailure payload naming it as `transcript_path` to the unattended kit's stall recorder, whose `stall` journal line the supervisor's limit hold reads
(`supervise.run_stall_recorder`, TOOL-dWellOiledMachine-65 S3), or sleeps, and stub `schtasks` and `crontab`
reading the node tick registered. The supervisor runs in this process as node `a`, one `run_beat` at a time, with its
relaunches capped at 0 and, in every case but `invalid-input`, its position answered by nothing; the wait sweep runs
in this process too, and the node tick and the unattended driver as processes. Every verb's last line and exit is
printed as `limits-fixture: <case> · <verb> · exit <n> · <line>`, every check as `limits-fixture: ok|FAIL · <case> ·
<check>`, each case's wall clock as `limits-fixture: <case> · <n> s`, and the run ends `limits-fixture: PASS|FAIL —
<n> failed`. A case past CASE_BOUND_S fails, named; each verb is bounded by VERB_BOUND_S and each nested act by
NESTED_BOUND_S.

THE PLANTS, each a break the cases it names must catch, red: `no-hand-over`, the `hand-over` outcome removed, so the
sweep raises the wait and runs nothing (AC1 to AC4); `no-ceiling-reap`, the supervisor's act ceiling removed (AC5);
`reap-every-holder`, a reap judging every slot holder by its slots' age with no ledger row read (AC6);
`no-nested-branch`, an `admit` with no nested branch, each nested act's call taking a ticket (AC7, red by its acts'
bound); `invalid-input-journals`, an `invalid-input` answer journaled and raising nothing (AC9); `stall-every-beat`,
a stall line written at every beat (AC10). A tick with no restart count is a break of `resume-tick.sh`, staged there
by whoever observes this arm (AC8).

The build is `fxLimit` and its unit `TOOL-fxLimit-1`, not the spec's `fx` and `TOOL-fx-1`: the slug grammar refuses a
two-letter slug. AC8's crash loop is three starts planted in the build's `.starts` list within the hour and a fourth
started by the tick and killed, so the next tick's start is the fourth restart.

WHAT IT DOES NOT CHECK: a real StopFailure payload or transcript from a harness, which the stub writes in the shape
its `extractResetUtc` reads; a second
node's clock, since both clones share this one; and a supervisor beating on its own, since each beat is called.
"""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import time

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import act  # noqa: E402  the act id
import admission  # noqa: E402  the nested branch under test
import hosts  # noqa: E402  the kit's bash rule
import launch  # noqa: E402  the kit's inline resolve_kit_dir
import lifecycle_fixture  # noqa: E402  the world builder this fixture extends
import owner_fixture  # noqa: E402  the policy renderer
import owner_items  # noqa: E402  the driver's verbs and the mailbox rows
import slots  # noqa: E402  the slot ledger the plants fill
import supervise  # noqa: E402  the supervisor under test
import waits  # noqa: E402  the sweep that raises the limit hold

SAY = "limits-fixture"
FX = "fxLimit"
UNIT = f"TOOL-{FX}-1"
SMALL_HOURS = 0.0003
#: How long a case waits past a ceiling it planted: the deadline is judged strictly after, in whole seconds.
PAST_S = 3
#: The wakes AC1 replays: the weekly-limit stall that woke one session 115 times (layer-runtime.md:401-411).
FIRINGS = 115
LIMIT = 6
#: The wall clock one case may take, one verb in it, and one nested act (PINNED 2026-12-15).
CASE_BOUND_S = 1800
VERB_BOUND_S = 600
NESTED_BOUND_S = 60
STUB = r'''import json, os, pathlib, sys, time
top = pathlib.Path(__file__).parent
with open(top / "stub.log", "a", encoding="utf-8") as fh:
    fh.write(json.dumps({"pid": os.getpid(), "argv": sys.argv[1:]}) + "\n")
mode = sys.argv[1] if sys.argv[1:2] in (["limit"], ["sleep"]) else "exit"
if mode == "limit":   # `limit <kit dir> <session>`: a weekly limit a week ahead, through the stall recorder
    sys.dont_write_bytecode = True
    sys.path.insert(0, sys.argv[2])
    import supervise
    # TOOL-dWellOiledMachine-94 S25: the run-state record binding <session> binds the stall fixture transcript's
    # session while the recorder runs, the session its copy's record carries, and is restored after.
    bound = {p: p.read_bytes() for p in pathlib.Path("memory", "builds").glob("*/RUN.md")
             if f"session: {sys.argv[3]}\n".encode() in p.read_bytes()}
    try:
        for p, text in bound.items():
            p.write_bytes(text.replace(f"session: {sys.argv[3]}\n".encode(),
                                       f"session: {supervise.read_limit_session()}\n".encode()))
        supervise.run_stall_recorder(os.getcwd(), time.time() + 7 * 86400, "seven_day")
    finally:
        for p, text in bound.items():
            p.write_bytes(text)
elif mode == "sleep":
    time.sleep(600)
'''


def render_limit_policy():
    return owner_fixture.render_policy(**{"runtime.hold-ceiling": SMALL_HOURS, "runtime.act-ceiling": SMALL_HOURS,
                                          "runtime.restarts": 3, "runtime.agents-in-flight": LIMIT,
                                          "run.owner-deadline": 1})


class LimitWorld(lifecycle_fixture.LifeWorld):
    """The lifecycle world with the build `fxLimit`, its small ceilings, and the stub `bin` first on PATH."""

    def __init__(self, case, plant=None):
        super().__init__(case, plant, policy=render_limit_policy(), builds=(FX,))
        self.started = time.monotonic()
        self.bin, self.stub = self.top / "bin", self.top / "stub.py"
        self.bin.mkdir()
        files = {self.stub: STUB, self.bin / "schtasks": "#!/bin/sh\nexit 0\n",
                 self.bin / "crontab": "#!/bin/sh\necho resume-tick\n"}
        if os.name == "nt":
            files[self.bin / "claude.cmd"] = f'@"{sys.executable}" "{self.stub}" %*\r\n'
        else:
            files[self.bin / "claude"] = f'#!/bin/sh\nexec "{sys.executable}" "{self.stub}" "$@"\n'
        for path, text in files.items():
            path.write_bytes(text.encode("utf-8"))
            path.chmod(0o755)
        os.environ["PATH"] = str(self.bin) + os.pathsep + os.environ.get("PATH", "")
        self.ledger = slots.resolve_ledger(self.clone)
        self.epoch = self.read_epoch()

    def print_verb(self, verb, rc, out):
        print(f"{SAY}: {self.case} · {verb} · exit {rc} · {owner_items.read_last_line(out)}", flush=True)

    def check_bound(self):
        if time.monotonic() - self.started > CASE_BOUND_S:
            raise TimeoutError(f"the case ran past its {CASE_BOUND_S} s bound")

    def run_in(self, verb, fn, *args):
        """(the result, its output) of `fn(*args)` in this process, in clone `a`, its stdout and stderr captured."""
        self.check_bound()
        out, cwd = io.StringIO(), os.getcwd()
        os.chdir(self.clone)
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                got = fn(*args)
        finally:
            os.chdir(cwd)
        self.print_verb(verb, got, out.getvalue())
        return got, out.getvalue()

    def read_epoch(self):
        _rc, out = owner_items.run_driver(self.clone, "--lease", "status", "build", FX)
        cells = (out.strip().splitlines() or [""])[0].split("\t")
        return int(cells[5]) if len(cells) > 5 and cells[5].isdigit() else 0

    def read_lease_cells(self, *name):
        _rc, out = owner_items.run_driver(self.clone, "--lease", "status", *name)
        cells = (out.strip().splitlines() or [""])[0].split("\t")
        print(f"{SAY}: {self.case} · -> lease {' '.join(name)} · {' '.join(cells[:6])}", flush=True)
        return cells + [""] * (6 - len(cells))

    def read_items(self, kind):
        subject = f"{owner_items.SAY} {kind} {FX}"
        rows = [r for r in self.read_rows().values() if r[6].startswith(subject)]
        print(f"{SAY}: {self.case} · -> owner items {subject} · {len(rows)} · {' | '.join(r[6] for r in rows)}",
              flush=True)
        return rows

    def read_journal(self, cls):
        return supervise.read_journal_fields(self.clone, FX, cls)

    def build_supervisor(self, adopt=(), position=False):
        """A supervisor of `fxLimit` at the lease's epoch, its relaunches capped at 0 and, unless `position`, its
        position answered by nothing."""
        sup = supervise.Supervisor(self.clone, FX, self.epoch, adopt)
        sup.attempts = 0
        if not position:
            sup.run_position = lambda skip=(): None
        return sup

    def run_beat(self, sup):
        return self.run_in("supervise beat", sup.run_beat)

    def run_sweep(self):
        return self.run_in("waits.py sweep", waits.sweep_waits, self.clone)

    def run_stub(self, mode, *argv):
        """The stub run in clone `a`: `limit` to completion; `sleep` detached, its process returned."""
        cmd = [sys.executable, str(self.stub), mode, *argv]
        if mode != "sleep":
            subprocess.run(cmd, cwd=str(self.clone), stdin=subprocess.DEVNULL, capture_output=True, timeout=VERB_BOUND_S)
            return None
        flags = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0) if os.name == "nt" else 0
        return subprocess.Popen(cmd, cwd=str(self.clone), stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL, creationflags=flags, start_new_session=os.name != "nt")

    def run_hold_past_ceiling(self):
        """The limit planted by the stub, one beat holding it as a declared wait, then a sweep past its ceiling ->
        (the beat's output, the sweep's output)."""
        self.run_stub("limit", str(HERE), owner_fixture.SID)
        _rc, beat = self.run_beat(self.build_supervisor())
        time.sleep(PAST_S)
        _rc, sweep = self.run_sweep()
        return beat, sweep

    def run_tick(self):
        """`resume-tick.sh` over clone `a`, as node `a`, writing."""
        self.check_bound()
        tick = launch.resolve_kit_dir("unattended", "resume-tick.sh", HERE) / "resume-tick.sh"
        p = subprocess.run([hosts.resolve_bash(tick.as_posix()), tick.as_posix(), "--repo", self.clone.as_posix()],
                           cwd=str(self.clone), env=self.read_env("a"), stdin=subprocess.DEVNULL, capture_output=True,
                           encoding="utf-8", errors="replace", timeout=VERB_BOUND_S)
        out = (p.stdout + p.stderr).replace("\r", "")
        self.print_verb("a resume-tick.sh", p.returncode, out)
        return p.returncode, out

    def resolve_starts(self):
        return supervise.resolve_pid_path(self.clone, FX).with_suffix(".starts")

    def read_supervisor_pid(self):
        try:
            return int(supervise.resolve_pid_path(self.clone, FX).read_text(encoding="utf-8").split()[0])
        except (OSError, ValueError, IndexError):
            return None

    def remove(self):
        pid = self.read_supervisor_pid()
        if pid:
            supervise.run_tree_kill(pid)
        try:
            rows = [json.loads(ln) for ln in (self.top / "stub.log").read_text(encoding="utf-8").splitlines() if ln]
        except OSError:
            rows = []
        for row in rows:
            supervise.run_tree_kill(row["pid"])
        time.sleep(1)
        super().remove()


@contextlib.contextmanager
def build_limit_world(case, plant):
    w = LimitWorld(case, plant)
    try:
        yield w
    finally:
        w.remove()


def run_case_wake_loop(w):
    """AC1: the hold past its ceiling hands the lease over; 115 firings of --resume and the node tick on clone `a`
    print `handed over` and launch, hold and schedule nothing."""
    beat, sweep = w.run_hold_past_ceiling()
    _rc, gone = w.run_beat(w.build_supervisor())
    status = w.read_lease_cells("build", FX)[3]
    driver = launch.resolve_kit_dir("unattended", "unattended.sh", HERE) / "unattended.sh"
    said = []
    for _n in range(FIRINGS):
        w.check_bound()
        p = subprocess.run([hosts.resolve_bash(driver.as_posix()), driver.as_posix(), "--resume", FX],
                           cwd=str(w.clone), env=w.read_env("a"), stdin=subprocess.DEVNULL, capture_output=True,
                           encoding="utf-8", errors="replace", timeout=VERB_BOUND_S)
        said.append(p.stdout + p.stderr)
    handed = [s for s in said if f"resume — {FX} · handed over at runtime.hold-ceiling" in s]
    w.print_verb(f"a unattended.sh --resume x{FIRINGS}", len(handed), said[-1] if said else "")
    _trc, tick = w.run_tick()
    run_md = (w.clone / "memory" / "builds" / FX / "RUN.md").read_text(encoding="utf-8")
    return [("AC1 the beat declares the limit hold as a wait",
             f"wait — limit-hold · none · {FX} · deadline" in beat, beat[-600:]),
            ("AC1 the sweep past the ceiling hands the build over",
             f"hand-over — {FX} · 1 lease(s) released" in sweep, sweep[-600:]),
            ("AC1 the build lease reads released and the supervisor's fence read exits",
             status == "released" and f"{supervise.SAY} — {FX} · lease ended · exit" in gone, (status, gone[-300:])),
            (f"AC1 every one of {FIRINGS} firings prints handed over", len(handed) == FIRINGS,
             (len(handed), said[-1][-400:] if said else "")),
            ("AC1 the tick starts no supervisor, no act-launch line and no new hold is written",
             f"supervisor — {FX} · started" not in tick and not w.read_journal("act-launch")
             and "held-at:" not in run_md and "phase: RUNNING" in run_md, tick[-600:])]


def run_case_mid_unit(w):
    """AC2: the limit planted while clone `a` holds the unit lease: the hand-over releases it too, and clone `b`
    acquires it."""
    acq = w.run_driver("--lease", "acquire", "unit", FX, UNIT)
    _beat, sweep = w.run_hold_past_ceiling()
    unit = w.read_lease_cells("unit", FX, UNIT)[3]
    taken = w.run_driver_on("b", "--lease", "acquire", "unit", FX, UNIT)
    return [("AC2 clone a held the unit lease", acq[0] == 0, acq),
            ("AC2 the hand-over writes the unit lease released too",
             f"hand-over — {FX} · 2 lease(s) released" in sweep and unit == "released", (unit, sweep[-600:])),
            ("AC2 --lease acquire unit on clone b succeeds", taken[0] == 0, taken)]


def run_case_take_over(w):
    """AC3: after the hand-over, clone `b` acquires the build lease at the next epoch."""
    before = w.epoch
    _beat, _sweep = w.run_hold_past_ceiling()
    taken = w.run_driver_on("b", "--lease", "acquire", "build", FX)
    cells = w.read_lease_cells("build", FX)
    epoch = int(cells[5]) if cells[5].isdigit() else 0
    return [("AC3 clone b holds the build lease at the next epoch",
             taken[0] == 0 and cells[1] == "b" and cells[3] == "live" and epoch > before, (taken, cells, before))]


def run_case_ceiling_item(w):
    """AC4: past the ceiling exactly one owner item hold-ceiling is posted; a second sweep posts none."""
    _beat, sweep = w.run_hold_past_ceiling()
    first = len(w.read_items("hold-ceiling"))
    _rc, again = w.run_sweep()
    second = w.read_items("hold-ceiling")
    return [("AC4 one owner item hold-ceiling fxLimit none is posted",
             first == 1 and len(second) == 1 and second[0][6] == f"{owner_items.SAY} hold-ceiling {FX} none",
             (first, [r[6] for r in second], sweep[-400:])),
            ("AC4 the second sweep raises nothing", "wait — raised" not in again, again[-400:])]


def write_launched_act(w, proc, size, key):
    """`proc` journaled `act-launch` as the supervisor launched it, `size` slots reserved under it and its process
    ledger row written -> the act id."""
    utc = supervise.read_utc_now()
    act_id = act.derive_act_id("a", key, utc)
    res = slots.add_reservation(w.ledger, "act:pending", "act:pending", size, proc.pid, 3600, repo=w.clone)
    slots.set_reservation_act(w.ledger, res, act_id, proc.pid)
    sup = w.build_supervisor()
    sup.write_ledger_row(proc.pid, act_id)
    sup.write_line("act-launch", act=act_id, key=key, epoch=w.epoch, pid=proc.pid, utc=utc, image="python",
                   workspace=w.clone.as_posix(), out=(w.top / f"{act_id}.out").as_posix(), slots=size, res=res)
    return act_id


def measure_owned(w, owner):
    return sum(1 for _k, d in slots.read_slot_dirs(w.ledger) if slots.read_slot_file(d, "owner") == owner)


def run_case_leaked_slot(w):
    """AC5: a launched act sleeping past the act ceiling while holding two slots: one beat kills it, journals
    act-killed reason=act-ceiling, and its slots count 0."""
    proc = w.run_stub("sleep")
    act_id = write_launched_act(w, proc, 2, "item.build.unit@TOOL-fxLimit-1#0a1b2c3d")
    held = measure_owned(w, f"act:{act_id}")
    sup = w.build_supervisor(adopt=[act_id])
    time.sleep(PAST_S)
    _rc, beat = w.run_beat(sup)
    end = time.monotonic() + 30   # a tree kill settles after taskkill returns
    while act.check_alive(proc.pid) and time.monotonic() < end:
        time.sleep(0.5)
    killed = [f for f in w.read_journal("act-killed") if f.get("act") == act_id]
    return [("AC5 the act held two slots", held == 2, held),
            ("AC5 one beat kills it and journals act-killed reason=act-ceiling",
             not act.check_alive(proc.pid) and len(killed) == 1 and killed[0].get("reason") == "act-ceiling",
             (killed, beat[-600:])),
            ("AC5 the slot ledger counts 0 for it", measure_owned(w, f"act:{act_id}") == 0,
             measure_owned(w, f"act:{act_id}"))]


def run_case_attended_workflow(w):
    """AC6: an attended session's Workflow holding three slots past the act ceiling, with no process-ledger row: the
    beat leaves its slots counted and its process alive."""
    proc = w.run_stub("sleep")
    slots.add_reservation(w.ledger, "session:att-1", "run:wf-att", 3, proc.pid, slots.SESSION_SLOT_TTL, repo=w.clone)
    time.sleep(PAST_S)
    _rc, beat = w.run_beat(w.build_supervisor())
    time.sleep(1)
    return [("AC6 the attended Workflow keeps its three slots and its process",
             act.check_alive(proc.pid) and measure_owned(w, "session:att-1") == 3,
             (act.check_alive(proc.pid), measure_owned(w, "session:att-1"), beat[-400:]))]


def run_case_nested_fan(w):
    """AC7: six acts under a limit of six, each with a declared fan of two: twelve nested spawns admitted with no
    ticket, every act exiting 0; a third to seventh spawn in one act refused naming its fan."""
    acts = [act.derive_act_id("a", f"item.build.unit@{UNIT}#{n:08x}", supervise.read_utc_now()) for n in range(6)]
    with contextlib.redirect_stdout(io.StringIO()):   # each act's fan reserved as an adopted act's is, past the limit
        for a in acts:
            slots.set_adopted_slots(w.ledger, a, 2, os.getpid(), repo=w.clone)
    procs = []
    for n, a in enumerate(acts):
        env = dict(w.read_env("a"), GOV_ACT=a)
        procs.append(subprocess.Popen([sys.executable, str(HERE / "limits_fixture.py"), "--child", w.plant or "-",
                                       "nested", "7" if n == 0 else "2"], cwd=str(w.clone), env=env,
                                      stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                      encoding="utf-8", errors="replace"))
    outs, end = [], time.monotonic() + NESTED_BOUND_S   # one bound over the six acts, which run at once
    for p in procs:
        try:
            out, _ = p.communicate(timeout=max(1.0, end - time.monotonic()))
        except subprocess.TimeoutExpired:
            p.kill()
            out = f"the nested act printed nothing within {NESTED_BOUND_S} s: it queued"
        outs.append((p.returncode, out.replace("\r", "")))
        w.print_verb("nested act", p.returncode, out)
    admitted = sum(len(re.findall(r"^nested — [12] · admitted ", o, re.M)) for _rc, o in outs)
    first = outs[0][1]
    refused = re.findall(r"^nested — ([3-7]) · refused ", first, re.M)
    return [("AC7 all twelve nested spawns are admitted and every act exits 0",
             admitted == 12 and all(rc == 0 for rc, _o in outs), (admitted, [rc for rc, _o in outs])),
            ("AC7 no nested spawn took a ticket", not slots.read_queue(w.ledger), slots.read_queue(w.ledger)),
            ("AC7 the third to seventh spawn in one act are refused, the seventh naming its fan",
             refused == ["3", "4", "5", "6", "7"] and "past its declared fan of 2" in first, first[-600:])]


def run_case_crash_loop(w):
    """AC8: three starts planted within the hour and a fourth killed: the next tick prints stopped: 4 restart(s) in an
    hour, starts nothing and posts one owner item restarts; a further tick posts none."""
    starts = w.resolve_starts()
    starts.parent.mkdir(parents=True, exist_ok=True)
    now = int(time.time())
    starts.write_text("".join(f"{now - s}\n" for s in (900, 600, 300)), encoding="utf-8", newline="\n")
    _rc, one = w.run_tick()
    pid = w.read_supervisor_pid()
    if pid:
        supervise.run_tree_kill(pid)
        end = time.monotonic() + 30
        while act.check_alive(pid) and time.monotonic() < end:
            time.sleep(0.5)
    _rc, two = w.run_tick()
    items = len(w.read_items("restarts"))
    _rc, three = w.run_tick()
    again = w.read_items("restarts")
    return [("AC8 the planted loop's fourth start runs", f"supervisor — {FX} · started" in one and pid is not None,
             one[-600:]),
            ("AC8 the fourth restart prints stopped: 4 restart(s) in an hour and starts nothing",
             f"supervisor — {FX} · stopped: 4 restart(s) in an hour" in two and f"supervisor — {FX} · started" not in two,
             two[-600:]),
            ("AC8 one owner item restarts is posted, and a further tick posts none",
             items == 1 and len(again) == 1 and f"supervisor — {FX} · started" not in three, (items, len(again)))]


def run_case_invalid_input(w):
    """AC9: a README whose status header does not parse: the beat posts one owner item invalid-input at once and
    launches nothing; a second beat posts none."""
    readme = w.clone / "memory" / "builds" / FX / "README.md"
    readme.write_bytes(b"---\nslug: fxLimit\nopened: 2026-12-15\nids: TOOL-fxLimit-1\n\n# fxLimit, its header unclosed\n")
    sup = w.build_supervisor(position=True)
    _rc, one = w.run_beat(sup)
    first = len(w.read_items("invalid-input"))
    _rc, two = w.run_beat(sup)
    items = w.read_items("invalid-input")
    return [("AC9 the beat posts one owner item invalid-input naming a path and launches nothing",
             first == 1 and len(items) == 1
             and items[0][6] == f"{owner_items.SAY} invalid-input {FX} memory/builds/{FX}/README.md"
             and not w.read_journal("act-launch")
             and f"{supervise.SAY} — {FX} · invalid-input · " in one, (first, [r[6] for r in items], one[-600:])),
            ("AC9 a second beat posts none", len(items) == 1, two[-400:])]


def run_case_admission_stall(w):
    """AC10: a ticket waiting past the act ceiling behind two holding acts: one stall line names
    holders=<act>+<act>; a second beat writes none."""
    acts = sorted(act.derive_act_id("a", f"item.build.unit@{UNIT}#{n:08x}", supervise.read_utc_now()) for n in (1, 2))
    for a in acts:
        slots.add_reservation(w.ledger, f"act:{a}", f"act:{a}", LIMIT // 2, os.getpid(), 3600, repo=w.clone)
    ticket = slots.add_slot_ticket(w.ledger, "session:stall-s", "call:stall", 1, os.getpid(), "agent")
    time.sleep(PAST_S)
    sup = w.build_supervisor()
    _rc, one = w.run_beat(sup)
    _rc, two = w.run_beat(sup)
    lines = [f for f in w.read_journal("stall") if f.get("ticket") == ticket]
    return [("AC10 one stall line names holders=<act>+<act>",
             len(lines) >= 1 and lines[0].get("holders") == "+".join(acts) and "admission — stalled" in one,
             (lines, one[-400:])),
            ("AC10 a second beat writes none", len(lines) == 1, (len(lines), two[-400:]))]


CASES = {"wake-loop": run_case_wake_loop, "mid-unit": run_case_mid_unit, "take-over": run_case_take_over,
         "ceiling-item": run_case_ceiling_item, "leaked-slot": run_case_leaked_slot,
         "attended-workflow": run_case_attended_workflow, "nested-fan": run_case_nested_fan,
         "crash-loop": run_case_crash_loop, "invalid-input": run_case_invalid_input,
         "admission-stall": run_case_admission_stall}
PLANTS = ("no-hand-over", "no-ceiling-reap", "reap-every-holder", "no-nested-branch", "invalid-input-journals",
          "stall-every-beat")


def remove_every_holder(sup):
    """The `reap-every-holder` break: every slot holder whose slots are older than the act ceiling killed and its
    reservation released, no process-ledger row read."""
    killed = []
    for _k, d in slots.read_slot_dirs(sup.ledger):
        res, pid = slots.read_slot_file(d, "res"), slots.read_slot_file(d, "pid")
        try:
            old = time.time() - (d / "res").stat().st_mtime > sup.read_act_ceiling()
        except OSError:
            continue
        if pid.isdigit() and int(pid) != os.getpid() and old and res not in killed:
            sup.run_act_kill(int(pid))
            slots.remove_reservation(sup.ledger, res)
            killed.append(res)
    return killed


def set_plant(plant):
    """The break `plant` applied to this process's modules; `no-nested-branch` is the nested acts' own."""
    if plant == "no-hand-over":
        waits.WAIT_OUTCOMES["hand-over"]["run"] = None
    elif plant == "no-ceiling-reap":
        supervise.Supervisor.reap_past_ceiling = lambda self: []
    elif plant == "reap-every-holder":
        supervise.Supervisor.reap_past_ceiling = remove_every_holder
    elif plant == "invalid-input-journals":
        supervise.Supervisor.write_invalid_input = lambda self, reason: self.write_line(
            "refusal", reason=f"invalid-input · {reason}"[:400])
    elif plant == "stall-every-beat":
        read = supervise.Supervisor.read_journal_fields
        supervise.Supervisor.read_journal_fields = lambda self, cls: [] if cls == "stall" else read(self, cls)


def run_nested(plant, n) -> int:
    """`--child <plant> nested <n>`: `n` Agent calls admitted from this act session, its GOV_ACT the act; under
    `no-nested-branch` the act's environment loses GOV_ACT, so `admit` takes the queue's path -> 0 where the first
    two are admitted."""
    if plant == "no-nested-branch":
        os.environ.pop("GOV_ACT", None)
    ok = 0
    for i in range(1, n + 1):
        call = {"kind": "agent", "owner": "session:nested", "run": f"call:n{i}-{os.getpid()}",
                "ttl": slots.SESSION_SLOT_TTL, "origin": "hook", "repo": os.getcwd(), "here": HERE, "pid": os.getpid()}
        outcome, got = admission.admit(call, 1)
        print(f"nested — {i} · {outcome} · {got}", flush=True)
        ok += i <= 2 and outcome == "admitted"
    return 0 if ok == min(n, 2) else 1


def run_fixture(name=None, plant=None) -> int:
    set_plant(plant)
    bad = 0
    for case in [name] if name else list(CASES):
        t0 = time.monotonic()
        try:
            with build_limit_world(case, plant) as w:
                results = CASES[case](w)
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
    if argv[:1] == ["--child"] and len(argv) == 4 and argv[2] == "nested" and argv[3].isdigit():
        return run_nested(argv[1], int(argv[3]))
    ap = argparse.ArgumentParser(prog="limits_fixture.py")
    ap.add_argument("--case", choices=sorted(CASES))
    ap.add_argument("--plant", choices=PLANTS)
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args(argv)
    if args.list:
        print("\n".join(CASES))
        return 0
    if not (args.case or args.plant):
        check_suite_grant(os.path.basename(sys.argv[0]), "the runtime limits fixtures leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
    return run_fixture(args.case, args.plant)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
