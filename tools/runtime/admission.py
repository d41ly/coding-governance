#!/usr/bin/env python3
"""admission.py — the admission queue (I24, TOOL-dWellOiledMachine-45): every agent spawn and Workflow call a
driver, an executor or an attended session makes takes a FIFO ticket and starts, in order, when the agents in
flight and the reservations outstanding leave room for it under `runtime.agents-in-flight`.

    python admission.py wait <ticket>     block until this session's executor writes the handed call's return:
                                          print it, exit 0; or `admission — <ticket> · failed · <reason>`, exit 1
    python admission.py status            I24's notice, then `ticket <t> · <owner> · <kind> · size <r>` per waiting
                                          ticket, head first
    python admission.py fixture --case <name> [--plant <break>] [--pause-held]
                                          AC1 to AC7 over a scratch repository; exit 1 a FAIL

ADMIT (S1). `admit(call, reservation, wait_s=None, ticket=None)` takes a ticket at the queue's tail, the slot
ledger's tickets (`slots.add_slot_ticket`), or resumes the `ticket` it is handed, then polls every ADMIT_POLL_SECONDS.
Each poll sweeps the tickets of exited waiters, and only the head asks for room: for a `session:` owner the
in-flight ledger's own step first, `inflight.remove_saved_runs`, then under `split` `inflight.check_split_held`
over the call's hook payload, which keeps it waiting while it names a reason; then `slots.add_reservation` for
the clamped size, `SlotsShort` keeping it waiting. The mode is `inflight.read_inflight_mode` and the limit
`slots.read_slot_limit`, both re-read at each attempt. -> `("admitted", <reservation id>)`, its ticket given up;
`("held", <ticket>)` at `wait_s`, its ticket kept; `("gone", <ticket>)` where the ticket left the queue, a dead
waiter's sweep. Before the slots, the node ledgers (TOOL-dWellOiledMachine-53, `ledgers.py`) are asked:
`ledgers.check_ledgers_admission` runs the checks `runtime.admission-scope` names, and a refused read or a check
that fails keeps the call waiting, its line printed once on standard error; an admitted reservation is charged to
both ledgers under its id by `ledgers.write_admitted_charge`, under every scope, and while a call waits its project holds
a `waiting` row. It never refuses for want of a slot, and nobody overtakes. `call` is a dict: `kind` (`agent` or
`workflow`), `owner` (`session:<id>` or `act:pending`), `run`, `ttl`, `origin` (`hook`, `driver` or
`executor`), `payload` (the hook payload, from a hook), and the ledger's `repo`, the kit directory `here` the
limit and the mode are read from, and the `pid` its ticket and slots carry.

THE NESTED BRANCH (TOOL-dWellOiledMachine-47 S6), `admit`'s first: a hook's call whose environment carries
`GOV_ACT=<act>`, made inside an act session, takes no ticket. `add_nested_charge` charges one reserved slot of that
act's reservation, owned `act:<act>`, and admits it at once; a spawn past the reservation is `("refused", <act>)`,
its line naming the act and its declared fan, the slots the reservation holds: a declaration error, never a wait,
so a nested spawn never queues behind the room its own parent holds.

THE CLAMP (S3), `derive_reservation`: an `Agent` call reserves 1; a `Workflow` call its declared cap, the largest
stage `cap`, cut to the largest share it can ever hold: the limit under `ledger`, `L - ceil(L / 2)` under `split`.
A driver's act reserves the size the supervisor read (TOOL-dWellOiledMachine-9's, this unit's non-goal), and the
supervisor launches no act whose size passes the limit.

THE HAND-OFF (S4, S5). A hook's call held past its hold is written, its hook payload and the slot fields the pack
writes, as `<git-common-dir>/gov/admission/handed/<ticket>.json`; the session's executor (`supervise.py serve
--session <id>`) resumes the ticket, launches the call as one act session at admission, and writes its return as
`<ticket>.return.json` beside it, which `wait` prints.

WHAT IT DOES NOT CHECK: a hook whose harness pid was not found, whose ticket carries the hook's own pid and is
swept once the hook exits, so its handed call fails `ticket cleared`; a running hook's standard error shown inside
the harness, the harness's own (UNVERIFIED); a clamped Workflow run's agents, throttled by the harness's per-run
setting, not by this queue; a nested charge's slot past its agent's end, which stays charged until the act's
reservation is released at its exit, so a fan counts the spawns an act made, not the agents it still runs; and the
in-flight ledger's start of a nested agent, which claims its own slot beside the charge (TOOL-dWellOiledMachine-43's).
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import threading
import time
import types

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bindings import remove_tree  # noqa: E402  the kit's read-only-safe tree removal
import inflight  # noqa: E402
import ledgers  # noqa: E402
import slots  # noqa: E402

SAY = "admission"
ADMIT_POLL_SECONDS = 1
TICKET_RE = re.compile(r"^[0-9]{20}-[0-9a-f]{8}$")


# ------------------------------------------------------------------------------------------ the queue
def derive_reservation(call, cap, limit, mode) -> int:
    """S3: 1 for an `Agent` call; a `Workflow` call's cap cut to the share it can ever hold under `mode`."""
    if call.get("kind") != "workflow":
        return 1
    if call.get("origin") == "driver":   # the supervisor's act size is TOOL-dWellOiledMachine-9's
        return int(cap)
    share = limit if mode == "ledger" else limit - -(-limit // 2)
    return min(int(cap), share)


def admit(call, reservation, wait_s=None, ticket=None):
    """S1: the one admission call -> ("admitted", res) | ("held", ticket) | ("gone", ticket) | ("refused", act)."""
    repo, here = call.get("repo") or os.getcwd(), call.get("here") or HERE
    ledger = slots.resolve_ledger(repo)
    owner, run, pid = call["owner"], call["run"], int(call.get("pid") or os.getpid())
    act = os.environ.get("GOV_ACT", "")
    if act and call.get("origin") == "hook" and ticket is None:   # TOOL-dWellOiledMachine-47 S6: nested, no ticket
        return add_nested_charge(ledger, act, run)
    payload = call.get("payload") or {}
    t = ticket or slots.add_slot_ticket(ledger, owner, run, reservation, pid, call.get("kind", "agent"))
    t0, seen, waiting = time.monotonic(), set(), False
    while True:
        slots.remove_stale_tickets(ledger)
        queue = [q["ticket"] for q in slots.read_queue(ledger)]
        if t not in queue:
            remove_project_waiting(ledger, repo)
            return "gone", t
        if queue[0] == t:
            mode = inflight.read_inflight_mode(here)
            limit = slots.read_slot_limit(repo, here)
            why = None
            if owner.startswith("session:"):
                inflight.remove_saved_runs(ledger, inflight.read_payload_id(payload, "session_id"),
                                           inflight.read_payload_transcript(payload), repo)
                why = inflight.check_split_held(ledger, payload, limit, repo) if mode == "split" else None
            if why is None:   # TOOL-dWellOiledMachine-53 S4-S6: the node ledgers' checks, then the charge
                size = derive_reservation(call, reservation, limit, mode)
                draft, why = ledgers.check_ledgers_admission(call, size, ledger, seen)
            if why is None:
                try:
                    res = slots.add_reservation(ledger, owner, run, size, pid, call.get("ttl") or slots.SESSION_SLOT_TTL,
                                                repo=repo, here=here)
                except slots.SlotsShort:
                    res = None
                if res is not None and ledgers.write_admitted_charge(draft, res, call, ledger, seen) is None:
                    slots.remove_ticket(ledger, t)
                    remove_project_waiting(ledger, repo)
                    return "admitted", res
                if res is not None:   # the charge failed: nothing launched holds the slots
                    slots.remove_reservation(ledger, res)
        if not waiting:   # S6: this project contends while a call of it waits
            waiting = True
            with contextlib.suppress(ledgers.Refused, TimeoutError, OSError):
                ledgers.write_waiting_row(repo)
        left = None if wait_s is None else wait_s - (time.monotonic() - t0)
        if left is not None and left <= 0:
            return "held", t
        time.sleep(ADMIT_POLL_SECONDS if left is None else min(ADMIT_POLL_SECONDS, left))


def add_nested_charge(ledger, act, run):
    """TOOL-dWellOiledMachine-47 S6: a spawn made inside the act session `act` charges one reserved slot of that
    act's reservation, its `claim` taken by an exclusive create and its `agent` the call's `run` -> ("admitted",
    the act's reservation id); with none left, ("refused", act), its line on stderr naming the act and its declared
    fan, the slots its reservation holds. Never a ticket and never a wait: the act's room is its own."""
    mine = [d for _k, d in slots.read_slot_dirs(ledger) if slots.read_slot_file(d, "owner") == f"act:{act}"]
    for d in mine:
        if slots.read_slot_file(d, "agent") != slots.RESERVED or not slots.read_slot_file(d, "nonce"):
            continue
        try:
            os.close(os.open(d / "claim", os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except OSError:   # another spawn of the act charged it first, or it was removed under us
            continue
        slots.write_slot_file(d, "agent", run)
        return "admitted", slots.read_slot_file(d, "res")
    print(f"{SAY} — refused · {act} · a nested spawn past its declared fan of {len(mine)}: a declaration error, "
          f"never a wait", file=sys.stderr, flush=True)
    return "refused", act


def remove_project_waiting(ledger, repo) -> None:
    """S6: this project's `waiting` row taken out once no ticket of this clone waits."""
    if not slots.read_queue(ledger):
        with contextlib.suppress(ledgers.Refused, TimeoutError, OSError):
            ledgers.remove_waiting_row(repo)


# ------------------------------------------------------------------------------------------ the hand-off
def resolve_handed_dir(ledger) -> pathlib.Path:
    return pathlib.Path(ledger).parent / "admission" / "handed"


def write_handed_file(ledger, name, doc) -> pathlib.Path:
    home = resolve_handed_dir(ledger)
    home.mkdir(parents=True, exist_ok=True)
    tmp = home / f".{name}.tmp"
    tmp.write_text(json.dumps(doc) + "\n", encoding="utf-8", newline="\n")
    os.replace(tmp, home / name)
    return home / name


def write_handed_call(ledger, ticket, payload, fields) -> pathlib.Path:
    """S4: the held call's hook payload, its tool input with it, and the slot fields its pack writes."""
    return write_handed_file(ledger, f"{ticket}.json", {"payload": payload, "fields": fields})


def write_handed_return(ledger, ticket, doc) -> pathlib.Path:
    """S5: `{"outcome": "return", "return": <value>}` or `{"outcome": "failed", "reason": <line>}`."""
    return write_handed_file(ledger, f"{ticket}.return.json", doc)


def read_handed_file(ledger, name):
    try:
        doc = json.loads((resolve_handed_dir(ledger) / name).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return doc if isinstance(doc, dict) else None


# ------------------------------------------------------------------------------------------ the CLI
def run_wait(ledger, ticket) -> int:
    """S5: block until the ticket's return is written -> 0 printing it, 1 printing its failure."""
    if read_handed_file(ledger, f"{ticket}.json") is None:
        print(f"{SAY} — {ticket} · failed · no call was handed as this ticket")
        return 1
    while (doc := read_handed_file(ledger, f"{ticket}.return.json")) is None:
        time.sleep(ADMIT_POLL_SECONDS)
    if doc.get("outcome") == "return":
        value = doc.get("return")
        print(value if isinstance(value, str) else json.dumps(value))
        return 0
    print(f"{SAY} — {ticket} · failed · {doc.get('reason') or 'no reason written'}")
    return 1


def print_status(ledger, repo=None) -> int:
    """S7: the notice, then one line per waiting ticket, head first."""
    limit, mode = slots.read_slot_limit(repo, HERE), inflight.read_inflight_mode()
    print(inflight.render_admission_notice(ledger, limit))
    for q in slots.read_queue(ledger):
        r = derive_reservation({"kind": q.get("kind")}, q.get("size") or 1, limit, mode)
        print(f"ticket {q['ticket']} · {q.get('owner')} · {q.get('kind')} · size {r}")
    return 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["fixture"]:
        rest, pause = [a for a in argv[1:] if a != "--pause-held"], "--pause-held" in argv
        opts = dict(zip(rest[::2], rest[1::2]))
        if len(rest) % 2 == 0 and set(opts) <= {"--case", "--plant"} and opts.get("--case", "") in CASES | {""} \
                and opts.get("--plant") in (None, *PLANTS):
            return run_fixture(opts.get("--case"), opts.get("--plant"), pause)
    elif argv == ["status"] or (argv[:1] == ["wait"] and len(argv) == 2 and TICKET_RE.match(argv[1])):
        try:
            ledger = slots.resolve_ledger()
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 2
        return print_status(ledger) if argv == ["status"] else run_wait(ledger, argv[1])
    print("usage: python admission.py wait <ticket> | status"
          " | fixture [--case <name>] [--plant <break>] [--pause-held]", file=sys.stderr)
    return 2


# ------------------------------------------------------------------------------------------ the fixture
FX_TYPE = "fx-role"
FX_BOUND = 40   # seconds a case waits for a start it expects


def run_until(check, bound=FX_BOUND) -> bool:
    end = time.monotonic() + bound
    while not check():
        if time.monotonic() > end:
            return False
        time.sleep(0.2)
    return True


class Case:
    """One case over inflight.py's scratch repository: this kit and the policy kit copied, the limit committed, the
    mode planted beside the copy."""

    def __init__(self, name, limit, mode, hold=13):
        self.name, self.limit, self.mode = name, limit, mode
        self.fx = inflight.Fixture(limit=limit, mode=mode, hold=hold)
        self.ledger, self.lines, self.callers, self.peak = self.fx.ledger, [], [], 0

    def print_line(self, line):
        self.lines.append(line)
        print(f"{SAY}: {self.name} · {line}", flush=True)

    def measure_peak(self):
        self.peak = max(self.peak, slots.measure_ledger(self.ledger)[0])

    def remove(self):
        for q in slots.read_queue(self.ledger):   # a resuming caller reads its ticket gone and returns
            slots.remove_ticket(self.ledger, q["ticket"])
        for c in self.callers:
            if c.thread is not None:
                c.thread.join(10)
        self.fx.remove()


class Caller:
    """One call as a session's hook makes it: a first ask with no wait, then, held, a thread resuming its ticket
    with no bound."""

    def __init__(self, case, name, kind, cap, owner=None):
        self.case, self.name, self.kind, self.cap = case, name, kind, cap
        self.res = self.started = self.thread = self.ticket = None
        self.agents = []
        sid = inflight.FX_SESSION
        self.call = {"kind": kind, "owner": owner or f"session:{sid}", "run": f"call:{name}",
                     "ttl": slots.SESSION_SLOT_TTL, "origin": "hook", "repo": case.fx.top, "here": case.fx.kit,
                     "pid": os.getpid(), "payload": {"session_id": sid, "tool_use_id": name,
                                                     "tool_name": "Agent" if kind == "agent" else "Workflow"}}
        case.callers.append(self)

    def run_call(self):
        outcome, got = admit(self.call, self.cap, wait_s=0)
        if outcome == "admitted":
            return self.set_started(got)
        self.ticket = got
        self.case.print_line(f"{self.name} · held")
        self.thread = threading.Thread(target=self.run_resume, daemon=True)
        self.thread.start()

    def run_resume(self):
        outcome, got = admit(self.call, self.cap, ticket=self.ticket)
        if outcome == "admitted":
            self.set_started(got)

    def set_started(self, res):
        fields = {"agent": inflight.SPLIT_AGENT} if self.case.mode == "split" else {}
        if self.kind == "agent":
            fields["type"] = FX_TYPE
        inflight.write_reservation_fields(self.case.ledger, res, fields)
        n = sum(1 for _k, d in slots.read_slot_dirs(self.case.ledger) if slots.read_slot_file(d, "res") == res)
        self.res, self.started = res, time.monotonic()
        self.case.measure_peak()
        self.case.print_line(f"{self.name} · started · size {n}" + (f" · clamped from {self.cap}" if n < self.cap else ""))

    def add_agent(self, agent):
        """SubagentStart, through the ledger's own claim."""
        owner = self.call["owner"]
        if self.kind == "workflow" and not self.agents:
            slots.set_reservation_run(self.case.ledger, self.res, f"run:{self.name}")
        run, match = (f"run:{self.name}", None) if self.kind == "workflow" else (None, {"owner": owner, "type": FX_TYPE})
        slots.add_agent_slot(self.case.ledger, owner, run, agent, os.getpid(), slots.SESSION_SLOT_TTL, match)
        self.agents.append(agent)

    def run_harness(self):
        """The `no-queue` plant: the call passed straight to the simulated harness, whose direct limit counts its
        own direct spawns and whose Workflow setting counts its own run alone."""
        if self.kind == "agent" and slots.measure_ledger(self.case.ledger)[0] >= self.case.limit:
            return self.case.print_line(f"{self.name} · refused · direct spawn over {self.case.limit}")
        for i in range(self.cap):
            slots.add_agent_slot(self.case.ledger, self.call["owner"], f"run:{self.name}", f"{self.name}-{i}",
                                 os.getpid(), slots.SESSION_SLOT_TTL)
        self.started = time.monotonic()
        self.case.measure_peak()
        self.case.print_line(f"{self.name} · started · size {self.cap}")


def remove_agent(case, agent) -> float:
    """SubagentStop, through the ledger's own release -> the instant it freed the slot."""
    slots.remove_agent_slot(case.ledger, agent)
    return time.monotonic()


def run_case_seventh(case, plant, pause):
    """AC1, AC7: six agents in flight at a limit of 6, three direct and a three-agent Workflow run; a seventh direct
    call and a seventh Workflow call are each held, and start only after a SubagentStop frees a slot."""
    for i in (1, 2, 3):
        d = Caller(case, f"d{i}", "agent", 1)
        d.run_call()
        d.add_agent(f"ad{i}")
    w = Caller(case, "w1", "workflow", 3)
    w.run_call()
    for i in (1, 2, 3):
        w.add_agent(f"a{i}")
    d7, w7 = Caller(case, "d7", "agent", 1), Caller(case, "w7", "workflow", 1)
    for c in (d7, w7):
        c.run_harness() if plant == "no-queue" else c.run_call()
    time.sleep(2)
    early = (d7.started, w7.started)
    status = None
    if pause:
        p = subprocess.run([sys.executable, str(HERE / "admission.py"), "status"], cwd=str(case.fx.top),
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        status = p.stdout
        print(status, end="", flush=True)
    t1 = remove_agent(case, "ad1")
    run_until(lambda: d7.started)
    t2 = remove_agent(case, "ad2")
    run_until(lambda: w7.started)
    out = [("AC1 the seventh direct and Workflow calls each print held, never refused",
            f"d7 · held" in case.lines and "w7 · held" in case.lines and not any("refused" in ln for ln in case.lines),
            case.lines),
           ("AC1 each starts only after a SubagentStop frees a slot, the total never past 6",
            early == (None, None) and d7.started is not None and d7.started >= t1 and w7.started is not None
            and w7.started >= t2 and case.peak <= 6, (early, case.peak))]
    if pause:
        tickets = [ln for ln in (status or "").splitlines() if ln.startswith("ticket ")]
        out.append(("AC7 status prints the notice and one ticket line per held call",
                    "admission — waiting · 6 in flight · 0 reserved · limit 6" in (status or "") and len(tickets) == 2
                    and f"session:{inflight.FX_SESSION} · agent · size 1" in tickets[0], status))
    return out


def run_case_two_cap_four(case, _plant, _pause):
    """AC2: two cap-four Workflow calls under a limit of 6; the second waits for the first run's four slots."""
    w1, w2 = Caller(case, "w1", "workflow", 4), Caller(case, "w2", "workflow", 4)
    w1.run_call()
    w2.run_call()
    time.sleep(3)
    early = w2.started
    t = time.monotonic()
    if w1.res:
        slots.remove_reservation(case.ledger, w1.res)
    run_until(lambda: w2.started)
    return [("AC2 the first starts with 4 and the second is held",
             "w1 · started · size 4" in case.lines and "w2 · held" in case.lines, case.lines),
            ("AC2 the second starts only after the first run's four slots free, never eight against six",
             early is None and w2.started is not None and w2.started >= t and case.peak <= 6, (early, case.peak))]


def run_case_clamp(case, _plant, _pause):
    """AC3: a cap-four call under a limit of 3 with three agents in flight, a cap-one call behind it."""
    for i in (1, 2, 3):
        d = Caller(case, f"d{i}", "agent", 1)
        d.run_call()
        d.add_agent(f"ad{i}")
    c4, c1 = Caller(case, "c4", "workflow", 4), Caller(case, "c1", "workflow", 1)
    c4.run_call()
    c1.run_call()
    time.sleep(2)
    t = max(remove_agent(case, f"ad{i}") for i in (1, 2, 3))
    run_until(lambda: c4.started)
    time.sleep(2)
    early = c1.started
    if c4.res:
        slots.remove_reservation(case.ledger, c4.res)
    run_until(lambda: c1.started)
    return [("AC3 the cap-four call starts at size 3, clamped from 4, once the three free",
             "c4 · started · size 3 · clamped from 4" in case.lines and c4.started is not None and c4.started >= t,
             case.lines),
            ("AC3 the cap-one call starts after it", early is None and c1.started is not None and c4.started is not None
             and c1.started > c4.started, (early, c1.started, c4.started))]


def run_case_outlives_hold(case, _plant, _pause):
    """AC4: `hook-hold-seconds` 12 and a first agent that outlives the hold at a limit of 1; the held call's deny
    names its ticket, the notice and `admission.py wait`; the executor stub starts it once a slot frees; `wait`
    prints its return."""
    import supervise
    d = Caller(case, "d1", "agent", 1)
    d.run_call()
    d.add_agent("ad1")
    seen, threads = {}, []

    def build_stub_act(_repo, _payload, _size, ticket):
        seen["at"], seen["in-flight"] = time.monotonic(), slots.measure_ledger(case.ledger)[0]
        out = case.fx.top / f"{ticket}.out"
        out.write_text(json.dumps({"type": "result", "is_error": False, "structured_output": {"answer": "fx"}}) + "\n",
                       encoding="utf-8")
        return types.SimpleNamespace(poll=lambda: 0, returncode=0), out

    def add_executor_stub(repo, sid, _here=None):
        t = threading.Thread(target=supervise.run_serve, args=(repo, sid), kwargs={"here": case.fx.kit,
                                                                                 "start": build_stub_act}, daemon=True)
        t.start()
        threads.append(t)
        return 0
    saved = (supervise.add_session_executor, supervise.EXECUTOR_IDLE_SECONDS, os.environ.get("GOV_HARNESS_TABLES"))
    supervise.add_session_executor, supervise.EXECUTOR_IDLE_SECONDS = add_executor_stub, 2
    os.environ["GOV_HARNESS_TABLES"] = str(case.fx.tables)
    payload = {"session_id": inflight.FX_SESSION, "tool_name": "Agent", "tool_use_id": "toolu_h1",
               "tool_input": {"subagent_type": FX_TYPE, "prompt": "x"}}
    err = io.StringIO()
    try:
        with contextlib.redirect_stderr(err):
            rc = inflight.run_spawn_hold(case.ledger, payload, 1, {"type": FX_TYPE}, os.getpid(), case.fx.top)
        deny = err.getvalue()
        got = re.search(r"as ticket (\S+);", deny)
        ticket = got.group(1) if got else ""
        time.sleep(3)
        early = seen.get("at")
        t = remove_agent(case, "ad1")
        run_until(lambda: "at" in seen)
        wait = subprocess.run([sys.executable, str(HERE / "admission.py"), "wait", ticket or "0" * 20 + "-00000000"],
                              cwd=str(case.fx.top), capture_output=True, text=True, encoding="utf-8", errors="replace",
                              timeout=120) if ticket else None
        for th in threads:
            th.join(30)
    finally:
        supervise.add_session_executor, supervise.EXECUTOR_IDLE_SECONDS = saved[:2]
        if saved[2] is None:
            os.environ.pop("GOV_HARNESS_TABLES", None)
        else:
            os.environ["GOV_HARNESS_TABLES"] = saved[2]
    last = (deny.strip().splitlines() or [""])[-1]
    return [("AC4 the held call is denied, exit 2, naming its ticket, the notice and admission.py wait, the rule last",
             rc == 2 and bool(ticket) and "admission — waiting · " in deny and f"admission.py wait {ticket}" in deny
             and last == inflight.RULE_LINE % inflight.HOLD_RULE, (rc, deny)),
            ("AC4 the executor starts it only once a slot frees, never over the limit",
             early is None and seen.get("at") is not None and seen["at"] >= t and seen.get("in-flight", 9) <= 1, seen),
            ("AC4 wait prints its return", wait is not None and wait.returncode == 0 and '"answer": "fx"' in wait.stdout,
             wait and (wait.returncode, wait.stdout, wait.stderr[-300:]))]


def run_case_split(case, _plant, _pause):
    """AC5: `split` at a limit of 6: a cap-five Workflow call reserves 3, and with the Workflow share free a fourth
    direct spawn is held."""
    w5 = Caller(case, "w5", "workflow", 5)
    w5.run_call()
    if w5.res:
        slots.remove_reservation(case.ledger, w5.res)   # the Workflow share stands free
    for i in (1, 2, 3):
        Caller(case, f"d{i}", "agent", 1).run_call()
    d4 = Caller(case, "d4", "agent", 1)
    d4.run_call()
    time.sleep(3)
    return [("AC5 the cap-five Workflow call prints size 3, clamped from 5", "w5 · started · size 3 · clamped from 5"
             in case.lines, case.lines),
            ("AC5 the fourth direct spawn is held while the Workflow share stands free",
             "d4 · held" in case.lines and d4.started is None, case.lines)]


def run_case_driver(case, plant, _pause):
    """AC6: a second fan-two act under a limit of 3 with a fan-two act in flight: the first beat prints the notice
    and keeps the act's ticket; the beat after the first act's exit launches it ahead of a later call."""
    import supervise
    first = slots.add_reservation(case.ledger, "act:act-0a1b2c3d4e5f", "act:act-0a1b2c3d4e5f", 2, os.getpid(), 600,
                                  repo=case.fx.top, here=case.fx.kit)
    sup = supervise.Supervisor(case.fx.top, "fx", 1, here=case.fx.kit)
    launched = []
    sup.read_act_cap = lambda nxt: 2
    sup.run_launch_reserved = lambda nxt, resume, kept, size, res: (launched.append(time.monotonic()), "act-fx")[1]
    nxt = {"key": "item.fx@TOOL-fx-2#0a1b2c3d", "item": "item.fx", "unit": "TOOL-fx-2", "actor": "role:fx-role",
           "script": "fx-harness.js"}
    beat = io.StringIO()
    with contextlib.redirect_stdout(beat):
        one = sup.run_launch(nxt)
    kept = sup.tickets.get(nxt["key"])
    queued = kept in [q["ticket"] for q in slots.read_queue(case.ledger)]
    if plant == "drop-ticket":   # a supervisor that drops its kept ticket between beats
        slots.remove_ticket(case.ledger, sup.tickets.pop(nxt["key"], ""))
    later = Caller(case, "later", "agent", 1, owner="act:pending")
    later.run_call()
    slots.remove_reservation(case.ledger, first)   # the first act's exit
    time.sleep(3)
    with contextlib.redirect_stdout(io.StringIO()):
        two = sup.run_launch(nxt)
    run_until(lambda: later.started)
    return [("AC6 the first beat prints I24's notice and keeps the act's ticket",
             one is None and "admission — waiting · " in beat.getvalue() and queued, (one, beat.getvalue(), queued)),
            ("AC6 the beat after the first act's exit launches it ahead of the later call",
             two == "act-fx" and bool(launched) and later.started is not None and later.started > launched[0],
             (two, launched, later.started))]


CASE_RUNS = {"seventh": (run_case_seventh, 6, "ledger", 13), "two-cap-four": (run_case_two_cap_four, 6, "ledger", 13),
             "clamp": (run_case_clamp, 3, "ledger", 13), "outlives-hold": (run_case_outlives_hold, 1, "ledger", 12),
             "split": (run_case_split, 6, "split", 13), "driver": (run_case_driver, 3, "ledger", 13)}
CASES = set(CASE_RUNS)
# Each case's planted break, the arm's red: the queue passed through, a second call started early, an unclamped
# size, a held call started with no room, the split read as `ledger`, a ticket dropped across beats.
PLANTS = {"no-queue": "seventh", "no-limit": ("two-cap-four", "outlives-hold"), "unclamped": "clamp",
          "as-ledger": "split", "drop-ticket": "driver"}


@contextlib.contextmanager
def set_plant(plant):
    """The module-level breaks; `no-queue` and `drop-ticket` are the cases' own."""
    saved = (slots.read_slot_limit, inflight.read_inflight_mode, globals()["derive_reservation"])
    if plant == "no-limit":
        slots.read_slot_limit = lambda repo=None, here=slots.HERE: 99
    elif plant == "as-ledger":
        inflight.read_inflight_mode = lambda here=inflight.HERE: "ledger"
    elif plant == "unclamped":
        globals()["derive_reservation"] = lambda call, cap, limit, mode: 1 if call.get("kind") != "workflow" else cap
    try:
        yield
    finally:
        slots.read_slot_limit, inflight.read_inflight_mode, globals()["derive_reservation"] = saved


def run_fixture(name=None, plant=None, pause=False) -> int:
    """Each case over a fresh scratch repository: one `admission: ok|FAIL · <case> · <check>` line per check. The
    node home is a scratch one, so no case charges this node's ledgers."""
    saved_home, home = os.environ.get("GOV_NODE_HOME"), tempfile.mkdtemp(prefix="ah-")
    os.environ["GOV_NODE_HOME"] = home
    try:
        return run_fixture_cases(name, plant, pause)
    finally:
        if saved_home is None:
            os.environ.pop("GOV_NODE_HOME", None)
        else:
            os.environ["GOV_NODE_HOME"] = saved_home
        remove_tree(home)


def run_fixture_cases(name, plant, pause) -> int:
    bad = 0
    for case_name in [name] if name else list(CASE_RUNS):
        run, limit, mode, hold = CASE_RUNS[case_name]
        case = None
        try:
            case = Case(case_name, limit, mode, hold)
            with set_plant(plant):
                results = run(case, plant, pause or case_name == "seventh" and not name)
        except Exception as exc:  # noqa: BLE001 — a case that raised is a failed case, named
            results = [(f"{case_name} ran", False, f"{type(exc).__name__}: {exc}")]
        finally:
            if case is not None:
                case.remove()
        for check, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {case_name} · {check}{'' if ok else ' · %s' % (got,)}", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
