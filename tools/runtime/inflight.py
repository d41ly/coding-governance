#!/usr/bin/env python3
"""inflight.py — the in-flight ledger (TOOL-dWellOiledMachine-43): one session's direct and Workflow spawns bounded
together under `runtime.agents-in-flight`, over the slot ledger `slots.py` keeps (TOOL-dWellOiledMachine-9).

    python inflight.py admit | launched | start | stop   the four packs, each reading its hook payload on stdin
    python inflight.py mode [--write | --check]          the arming: `ledger` or `split`
    python inflight.py status                            `inflight — <mode> · <i> in flight · <r> reserved ·
                                                         limit <k>`, then one line per owner
    python inflight.py --fixture [--plant <case>]        AC1 to AC7 over scratch repositories

THE ARMING (S1). `derive_inflight_mode` reads the harness adapter's four rows `subagent-stop`,
`subagent-stop-owner-stopped`, `subagent-stop-stalled` and `subagent-stop-killed` through `harness.read_capability`:
all four `yes` is `ledger`, anything else, an unreadable row included, `split`. `mode --write` writes the answer as
the one line of `inflight.mode` beside this file, `mode --check` exits 1 when that file and a fresh derivation
differ, and every pack reads the file, `split` where it holds neither word.

ADMISSION (S2, S3), the `inflight-admit` pack at PreToolUse on `Agent|Workflow`. An `Agent` call reserves one slot,
its `type` the call's `subagent_type`; a `Workflow` call reserves its harness's cap, the largest stage `cap` the
roles kit's `handoff.py stage-rows <script stem>` prints, 1 where the verb refuses or names none (its agents past
that claim fresh slots at their start, so the total is never undercounted). Each slot is owned
`session:<session id>` and keyed `call:<tool use id>`. In an act session (GOV_ACT) whose act holds the supervisor's
reservation still keyed to the act, a `Workflow` call re-keys that reservation to the call instead of reserving
twice. Under `split` the limit `L` divides: direct slots are admitted while the session's direct slots stay
under `ceil(L / 2)`, a `Workflow` call only while no other run of the session lacks its saved result, and each
slot is written in flight at once, `agent` reading `split`, since no start converts it. A call that does not fit
is HELD: `run_spawn_hold` waits its turn through the admission queue (`admission.admit`, TOOL-dWellOiledMachine-45)
for at most the adapter's `hook-hold-seconds` less 10 s, then hands the call to this session's executor and denies,
exit 2, its stderr the notice `admission — waiting · <i> in flight · <r> reserved · limit <k>`, the hold it
outlived, the ticket it was handed as with its `admission.py wait` remedy, and the rule line, which the dispatcher
swaps for the pack's declared `refusal —` line.

THE RUN JOINED (S4), the `inflight-launched` pack at PostToolUse on `Workflow`: the call's slots re-keyed from
`call:<tool use id>` to `run:<run id>`, the `runId` of the tool's response.

THE CLAIM AND THE RELEASE (S5, S6), the `inflight-start` and `inflight-stop` packs. Under `ledger` a start converts
one reserved slot of its run (the directory its transcript sits in under `subagents/workflows/`, else the run
whose journal names it, read through `handoff.py run-state` and `agents --json`), or its direct call's slot,
matched by type, else claims a fresh slot; a stop returns a run's slot to its reservation and clears any other.
Under `split` a start does nothing and a direct agent's stop clears one direct slot of its type.

SAVED RESULTS AND THE SWEEP (S7, S8), run by every pack. A run whose `Workflow` call's task notification reached
the session's transcript has its result saved: `handoff.py run-state --session <transcript> --from <cursor>` is read
from a byte cursor kept per session under the ledger's `sessions/`, and every slot keyed to a saved run or call is
cleared, nonce-guarded. Once per session `derive_harness_pid` walks the hook's ancestors through process-monitor's
`scope.py --self-chain` to the first harness binary and caches its pid and image there; `remove_dead_session_slots`,
at most once a minute, clears every slot of a session whose cached pid no longer runs that image. Slots this file
writes carry `slots.SESSION_SLOT_TTL`, so the heartbeat reaper leaves them to that sweep.

The roles and process-monitor verbs run as bounded processes through `supervise.run_kit_tool`, since a kit imports
no sibling kit; with either kit absent its read answers nothing and the pack carries on.

WHAT IT DOES NOT CHECK: an agent mis-matched to another run's reservation or to another direct call of its type;
a start whose run's journal line has not landed yet, counted as a direct agent; a harness launched through an
interpreter, whose first token is not the harness binary, so its session is never swept and its slots age out by
their ttl; a session whose ancestry names no harness, likewise.
"""
from __future__ import annotations

import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import harness  # noqa: E402
import launch  # noqa: E402
import slots  # noqa: E402

SAY = "inflight"
MODE_FILE = "inflight.mode"
MODES = ("ledger", "split")
HARNESS = "claude-code"
STOP_ROWS = ("subagent-stop", "subagent-stop-owner-stopped", "subagent-stop-stalled", "subagent-stop-killed")
HOLD_ROW = "hook-hold-seconds"
HOLD_MARGIN = 10         # seconds the hold leaves inside the hook's own
SWEEP_SECONDS = 60       # the liveness sweep runs at most once in this many
SPLIT_AGENT = "split"    # the `agent` of a slot written in flight at admission under `split`
HOLD_RULE = "held-past-hold"
RULE_LINE = "rule — %s"
SESSIONS = "sessions"    # the per-session cursor and harness cache, under the ledger
ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,64}$")   # a session, call, run or agent id, before it reaches a path or a slot


# ------------------------------------------------------------------------------------------ the arming
def derive_inflight_mode() -> str:
    """S1: `ledger` where the four SubagentStop rows all read `yes`, `split` otherwise or where one is unreadable."""
    try:
        rows = [harness.read_capability(HARNESS, name) for name in STOP_ROWS]
    except ValueError:
        return "split"
    return "ledger" if all(r is not None and r.get("value") == "yes" for r in rows) else "split"


def read_inflight_mode(here=HERE) -> str:
    try:
        mode = (pathlib.Path(here) / MODE_FILE).read_text(encoding="utf-8").strip()
    except OSError:
        mode = ""
    return mode if mode in MODES else "split"


def print_mode(argv) -> int:
    derived, path = derive_inflight_mode(), HERE / MODE_FILE
    try:
        held = path.read_text(encoding="utf-8").strip()
    except OSError:
        held = "absent"
    if argv == []:
        print(derived)
        return 0
    if argv == ["--check"]:
        if held != derived:
            print(f"{SAY} — {MODE_FILE} reads {held}, the four subagent-stop rows derive {derived}; "
                  f"run python inflight.py mode --write")
            return 1
        print(f"{SAY} — {MODE_FILE} fresh · {derived}")
        return 0
    if argv == ["--write"]:
        if held != derived:
            path.write_text(derived + "\n", encoding="utf-8", newline="\n")
        print(f"{SAY} — {MODE_FILE} {'written' if held != derived else 'fresh'} · {derived}")
        return 0
    print("usage: python inflight.py mode [--write | --check]", file=sys.stderr)
    return 2


# ------------------------------------------------------------------------------------------ reads
def read_payload() -> dict:
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        payload = {}
    return payload if isinstance(payload, dict) else {}


def read_payload_id(payload, key) -> str:
    value = payload.get(key)
    return value if isinstance(value, str) and ID_RE.match(value) else ""


def read_session_file(ledger, sid, name) -> str:
    return slots.read_slot_file(pathlib.Path(ledger) / SESSIONS, f"{sid}.{name}")


def write_session_file(ledger, sid, name, value):
    home = pathlib.Path(ledger) / SESSIONS
    home.mkdir(parents=True, exist_ok=True)
    slots.write_slot_file(home, f"{sid}.{name}", value)


def measure_inflight(ledger):
    """-> (agents in flight, slots reserved): the reserved slots are those no agent claimed yet."""
    total, reserved = slots.measure_ledger(ledger)
    return total - reserved, reserved


def read_hold_seconds() -> int | None:
    """S3: the adapter's `hook-hold-seconds` less HOLD_MARGIN; None where the row is unmeasured, absent or
    unreadable, which the caller holds as 0, a deny at once (TOOL-dWellOiledMachine-79 S49)."""
    try:
        row = harness.read_capability(HARNESS, HOLD_ROW)
        return max(int(row["value"]) - HOLD_MARGIN, 0) if row else None
    except (ValueError, TypeError, KeyError, OSError):
        return None


def run_kit_verb(home, anchor, args, repo):
    import supervise   # here, not at the top: a pack that reaches no sibling kit pays no import
    return supervise.run_kit_tool(HERE, home, anchor, args, repo)


def read_stage_cap(script, repo) -> int:
    """S2: the largest stage `cap` `handoff.py stage-rows <stem>` prints for `script`, a stage with none counted
    as one agent, as the supervisor sizes an act; 1 where the verb refuses or prints no workflow."""
    stem = pathlib.PurePosixPath(str(script).replace("\\", "/")).stem
    rc, out, _err = run_kit_verb("roles", "handoff.py", ["stage-rows", stem], repo)
    try:
        rows = json.loads(out) if rc == 0 else {}
    except ValueError:
        rows = {}
    caps = [row.get("cap") for entry in (rows.values() if isinstance(rows, dict) else ()) if isinstance(entry, dict)
            for row in (entry.get("keys") or {}).values() if isinstance(row, dict)]
    return max([c if isinstance(c, int) and not isinstance(c, bool) and c >= 1 else 1 for c in caps] or [1])


def read_saved_result(transcript, start, repo):
    """S7: `handoff.py run-state --session <transcript> --from <start>` -> (rows, offset): one
    `{"id", "notified", "run", "status"}` per `Workflow` call it prints, and the cursor its last line names. A start
    the verb refuses as no line start, a transcript cut or replaced, is read again from 0; any other refusal reads
    as no rows and the same cursor."""
    rc, out, _err = run_kit_verb("roles", "handoff.py", ["run-state", "--session", str(transcript), "--from",
                                                          str(start)], repo)
    if rc == 1 and start:
        return read_saved_result(transcript, 0, repo)
    rows, offset = [], start
    for line in out.splitlines() if rc == 0 else ():
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if isinstance(obj, dict) and isinstance(obj.get("offset"), int):
            offset = obj["offset"]
        elif isinstance(obj, dict):
            rows.append(obj)
    return rows, offset


def read_run_agents(transcript, run, repo) -> set:
    """S5: the ids `handoff.py agents --run <run> --session <transcript> --json` prints; empty where it refuses."""
    rc, out, _err = run_kit_verb("roles", "handoff.py", ["agents", "--run", run, "--session", str(transcript),
                                                          "--json"], repo)
    ids = set()
    for line in out.splitlines() if rc == 0 else ():
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if isinstance(obj, dict) and isinstance(obj.get("id"), str):
            ids.add(obj["id"])
    return ids


def derive_agent_run(payload, transcript, repo):
    """S5: the run an agent belongs to, None for a direct agent: the directory its transcript sits in under
    `subagents/workflows/` where the payload names that path, else the live run of the session whose journal
    names the agent."""
    path = payload.get("agent_transcript_path")
    if isinstance(path, str) and path:
        p = pathlib.PurePosixPath(path.replace("\\", "/"))
        if p.parent.parent.name == "workflows" and ID_RE.match(p.parent.name):
            return p.parent.name
        if p.parent.name == "subagents":
            return None
    agent = read_payload_id(payload, "agent_id")
    if not agent or not transcript:
        return None
    for row in read_saved_result(transcript, 0, repo)[0]:
        run = row.get("run")
        if isinstance(run, str) and ID_RE.match(run) and not row.get("notified") \
                and agent in read_run_agents(transcript, run, repo):
            return run
    return None


def derive_harness_pid(repo):
    """S8: (pid, image) of the first harness binary among the hook's ancestors, read through process-monitor's
    `scope.py --self-chain`, the binary's name the adapter table's `[binary]`; None where none is found."""
    rc, out, _err = run_kit_verb("process-monitor", "scope.py", ["--self-chain"], repo)
    try:
        name = str((harness.read_adapter_table(HARNESS).get("binary") or {}).get("name") or "").lower()
    except ValueError:
        return None
    for line in out.splitlines() if rc == 0 and name else ():
        pid, _sep, command = line.partition("\t")
        command = command.strip()
        first = command[1:].split('"', 1)[0] if command.startswith('"') else command.split(" ", 1)[0]
        if pid.isdigit() and pathlib.PureWindowsPath(first).stem.lower() == name:
            import supervise
            return int(pid), supervise.read_pid_image(int(pid)) or ""
    return None


# ------------------------------------------------------------------------------------------ writes
def write_reservation_fields(ledger, res, fields):
    for _k, d in slots.read_slot_dirs(ledger):
        if slots.read_slot_file(d, "res") == res:
            for name, value in fields.items():
                slots.write_slot_file(d, name, value)


def remove_saved_runs(ledger, sid, transcript, repo) -> int:
    """S7: clear, nonce-guarded, every slot keyed to a run or call of the session whose result is saved, reading
    the transcript from the session's cursor and moving the cursor on -> the slots cleared."""
    if not sid or not transcript:
        return 0
    cursor = read_session_file(ledger, sid, "cursor")
    rows, offset = read_saved_result(transcript, int(cursor) if cursor.isdigit() else 0, repo)
    done = {f"run:{r['run']}" for r in rows if r.get("notified") and isinstance(r.get("run"), str)} \
        | {f"call:{r['id']}" for r in rows if r.get("notified") and isinstance(r.get("id"), str)}
    n = sum(slots.remove_guarded(d, lambda s: slots.read_slot_file(s, "run") in done)
            for _k, d in slots.read_slot_dirs(ledger)) if done else 0
    write_session_file(ledger, sid, "cursor", offset)
    return n


def remove_dead_session_slots(ledger, now=None) -> int:
    """S8: at most once in SWEEP_SECONDS, clear every slot of each session whose cached harness pid no longer runs
    the cached image, and that session's files -> the slots cleared. A pid reader that cannot read this process's
    own image sweeps nothing, since every session would read dead."""
    import supervise
    home = pathlib.Path(ledger) / SESSIONS
    stamp = home / ".swept"
    now = time.time() if now is None else now
    try:
        if now - stamp.stat().st_mtime < SWEEP_SECONDS:
            return 0
    except OSError:
        pass
    home.mkdir(parents=True, exist_ok=True)
    stamp.write_text(f"{int(now)}\n", encoding="utf-8")
    if not supervise.read_pid_image(os.getpid()):
        return 0
    n = 0
    for f in sorted(home.glob("*.harness")):
        sid = f.name[:-len(".harness")]
        pid, _sep, image = slots.read_slot_file(home, f.name).partition("\t")
        if not ID_RE.match(sid) or not pid.isdigit() or pid == "0" or supervise.read_pid_image(int(pid)) == image:
            continue
        owner = f"session:{sid}"
        n += sum(slots.remove_guarded(d, lambda s: slots.read_slot_file(s, "owner") == owner)
                 for _k, d in slots.read_slot_dirs(ledger))
        for name in ("harness", "cursor"):
            (home / f"{sid}.{name}").unlink(missing_ok=True)
    return n


def run_housekeeping(ledger, payload, repo) -> int:
    """S7, S8, run by every pack: the session's harness cached once, its saved runs released, the sweep -> the
    harness pid this session's slots carry."""
    sid, transcript = read_payload_id(payload, "session_id"), read_payload_transcript(payload)
    pid = os.getpid()
    if sid:
        cached = read_session_file(ledger, sid, "harness")
        if not cached:
            found = derive_harness_pid(repo) or (0, "-")
            cached = f"{found[0]}\t{found[1]}"
            write_session_file(ledger, sid, "harness", cached)
        head = cached.split("\t", 1)[0]
        pid = int(head) if head.isdigit() and head != "0" else pid
        remove_saved_runs(ledger, sid, transcript, repo)
    remove_dead_session_slots(ledger)
    return pid


def read_payload_transcript(payload) -> str:
    path = payload.get("transcript_path")
    return path if isinstance(path, str) and path and os.path.isfile(path) else ""


# ------------------------------------------------------------------------------------------ the packs
def render_admission_notice(ledger, limit) -> str:
    agents, reserved = measure_inflight(ledger)
    return f"admission — waiting · {agents} in flight · {reserved} reserved · limit {limit}"


def check_split_held(ledger, payload, limit, repo):
    """S2, S9: why a `split` call waits -> the reason, or None where it may reserve."""
    owner = f"session:{read_payload_id(payload, 'session_id') or 'unknown'}"
    if payload.get("tool_name") == "Agent":
        share = -(-limit // 2)
        direct = sum(1 for _k, d in slots.read_slot_dirs(ledger)
                     if slots.read_slot_file(d, "owner") == owner and slots.read_slot_file(d, "type"))
        return None if direct + 1 <= share else f"{direct} direct slot(s) hold the direct share of {share}"
    transcript = read_payload_transcript(payload)
    if not transcript:
        return None
    call = read_payload_id(payload, "tool_use_id")
    live = [r["run"] for r in read_saved_result(transcript, 0, repo)[0]
            if r.get("id") != call and isinstance(r.get("run"), str) and not r.get("notified")]
    return f"run {live[-1]} has no saved result" if live else None


def run_spawn_hold(ledger, payload, size, fields, pid, repo) -> int:
    """S3, TOOL-dWellOiledMachine-45 S4: wait for the call's turn through `admission.admit` for at most
    `read_hold_seconds`; -> 0 admitted, its slot fields written, or 2 with the deny on stderr past the hold, the
    call handed to this session's executor first, the rule line last."""
    import admission   # here, not at the top: admission imports this module
    import supervise
    hold, sid, tool = read_hold_seconds(), read_payload_id(payload, "session_id"), payload.get("tool_name")
    unmeasured = hold is None
    hold = hold or 0
    call = {"kind": "agent" if tool == "Agent" else "workflow", "owner": f"session:{sid or 'unknown'}",
            "run": f"call:{read_payload_id(payload, 'tool_use_id')}", "ttl": slots.SESSION_SLOT_TTL, "origin": "hook",
            "payload": payload, "repo": repo, "here": HERE, "pid": pid}
    outcome, got = admission.admit(call, size, wait_s=hold)
    if outcome == "admitted":
        write_reservation_fields(ledger, got, fields)
        return 0
    lines = [render_admission_notice(ledger, slots.read_slot_limit(repo, HERE)),
             f"{SAY} — held {hold}s, {HOLD_ROW} " + ("unmeasured, so no hold" if unmeasured else f"less {HOLD_MARGIN}s")
             + f", and the {tool} call still waits its turn"]
    if unmeasured:   # 79 S49: the deny-at-once case is journaled, so a missing row is seen, never a silent pass
        import journal
        try:
            journal.write_journal_line("limit-hold", {"session": sid or "unknown", "tool": str(tool),
                                                      "why": f"{HOLD_ROW}-unmeasured"}, root=repo)
        except (OSError, ValueError) as exc:
            lines.append(f"{SAY} — the unmeasured hold was not journaled: {exc}")
    try:
        if outcome != "held" or not sid:
            raise OSError("no session to hand it to")
        admission.write_handed_call(ledger, got, payload, fields)
        supervise.add_session_executor(repo, sid, HERE)
        lines.append(f"handed to this session's executor as ticket {got}; its return: python admission.py wait {got}")
    except OSError:   # not handed: the ticket goes, so it holds no place at the head
        slots.remove_ticket(ledger, got)
    sys.stderr.write("\n".join(lines + [RULE_LINE % HOLD_RULE]) + "\n")
    return 2


def run_admit(ledger, payload, repo) -> int:
    """S2, S3, the `inflight-admit` pack."""
    tool, call = payload.get("tool_name"), read_payload_id(payload, "tool_use_id")
    pid = run_housekeeping(ledger, payload, repo)
    if tool not in ("Agent", "Workflow") or not call:
        return 0
    inputs = payload.get("tool_input") if isinstance(payload.get("tool_input"), dict) else {}
    act = os.environ.get("GOV_ACT", "")
    if tool == "Workflow" and act:
        held = [d for _k, d in slots.read_slot_dirs(ledger)
                if slots.read_slot_file(d, "owner") == f"act:{act}" and slots.read_slot_file(d, "run") == f"act:{act}"]
        if held:
            slots.set_reservation_run(ledger, slots.read_slot_file(held[0], "res"), f"call:{call}")
            return 0
    mode = read_inflight_mode()
    fields = {"agent": SPLIT_AGENT} if mode == "split" else {}
    if tool == "Agent":
        fields["type"] = str(inputs.get("subagent_type") or "general-purpose")
        size = 1
    else:
        size = read_stage_cap(inputs.get("scriptPath") or "", repo)
    return run_spawn_hold(ledger, payload, size, fields, pid, repo)


def run_launched(ledger, payload, repo) -> int:
    """S4, the `inflight-launched` pack: the call's slots re-keyed to the run its response names."""
    run_housekeeping(ledger, payload, repo)
    call, resp = read_payload_id(payload, "tool_use_id"), payload.get("tool_response")
    run = resp.get("runId") if isinstance(resp, dict) else None
    if not call or not isinstance(run, str) or not ID_RE.match(run):
        return 0
    for res in {slots.read_slot_file(d, "res") for _k, d in slots.read_slot_dirs(ledger)
                if slots.read_slot_file(d, "run") == f"call:{call}"}:
        slots.set_reservation_run(ledger, res, f"run:{run}")
    return 0


def run_start(ledger, payload, repo) -> int:
    """S5, the `inflight-start` pack: under `ledger` the agent counted once."""
    pid = run_housekeeping(ledger, payload, repo)
    agent = read_payload_id(payload, "agent_id")
    if read_inflight_mode() != "ledger" or not agent:
        return 0
    owner = f"session:{read_payload_id(payload, 'session_id') or 'unknown'}"
    run = derive_agent_run(payload, read_payload_transcript(payload), repo)
    match = None if run else {"owner": owner, "type": str(payload.get("agent_type") or "")}
    slots.add_agent_slot(ledger, owner, f"run:{run}" if run else None, agent, pid, slots.SESSION_SLOT_TTL, match)
    return 0


def run_stop(ledger, payload, repo) -> int:
    """S6, the `inflight-stop` pack, printing nothing: the agent's slot returned or cleared."""
    run_housekeeping(ledger, payload, repo)
    agent = read_payload_id(payload, "agent_id")
    if not agent:
        return 0
    if read_inflight_mode() == "ledger":
        slots.remove_agent_slot(ledger, agent)
        return 0
    if derive_agent_run(payload, read_payload_transcript(payload), repo) is None:
        owner, kind = f"session:{read_payload_id(payload, 'session_id') or 'unknown'}", str(payload.get("agent_type") or "")
        for _k, d in slots.read_slot_dirs(ledger):
            if slots.read_slot_file(d, "owner") == owner and slots.read_slot_file(d, "type") == kind \
                    and slots.remove_guarded(d, lambda s: slots.read_slot_file(s, "type") == kind):
                break
    return 0


PACKS = {"admit": run_admit, "launched": run_launched, "start": run_start, "stop": run_stop}


def print_status(ledger, repo=None) -> int:
    """S10: the ledger's line, then one line per owner."""
    agents, reserved = measure_inflight(ledger)
    print(f"{SAY} — {read_inflight_mode()} · {agents} in flight · {reserved} reserved · limit "
          f"{slots.read_slot_limit(repo, HERE)}")
    owners = {}
    for _k, d in slots.read_slot_dirs(ledger):
        kept = owners.setdefault(slots.read_slot_file(d, "owner") or "-", [0, 0])
        kept[slots.read_slot_file(d, "agent") in (slots.RESERVED, "")] += 1
    for owner, (claimed, held) in sorted(owners.items()):
        print(f"{owner} · {claimed} in flight · {held} reserved")
    return 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["--fixture"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--plant" and argv[2] in PLANTS)):
        return run_fixture(argv[2] if len(argv) == 3 else None)
    if argv[:1] == ["mode"]:
        return print_mode(argv[1:])
    if argv != ["status"] and (len(argv) != 1 or argv[0] not in PACKS):
        print("usage: python inflight.py admit | launched | start | stop | mode [--write | --check] | status"
              " | --fixture [--plant <case>]", file=sys.stderr)
        return 2
    try:
        ledger = slots.resolve_ledger()
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2 if argv == ["status"] else 0   # a pack outside a repository admits: there is no ledger to bound
    if argv == ["status"]:
        return print_status(ledger)
    return PACKS[argv[0]](ledger, read_payload(), os.getcwd())


# ------------------------------------------------------------------------------------------ the fixture
FX_SESSION = "11111111-1111-4111-8111-111111111111"
FX_STUB_HANDOFF = r'''import pathlib, subprocess, sys
if sys.argv[1:2] == ["stage-rows"]:
    print((pathlib.Path(__file__).parent / "stage-rows.json").read_text(encoding="utf-8"))
    sys.exit(0)
sys.exit(subprocess.run([sys.executable, %r] + sys.argv[1:]).returncode)
'''


class Fixture:
    """A scratch repository under the host temp directory, short-named: copies of this kit and the policy kit at
    their own directory names, a stand-in roles kit whose `stage-rows` prints one workflow of stage `cap` and passes
    every other verb to the real `handoff.py`, a committed policy file setting the limit, an adapter table under
    GOV_HARNESS_TABLES, and a session transcript with its run journals; each pack is this kit's copy, its payload on
    stdin."""

    def __init__(self, limit=6, mode="ledger", hold=13, stops=("yes", "yes", "yes", "yes"), cap=3):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="if-"))
        tools = self.top / HERE.parent.name
        self.kit = tools / HERE.name
        shutil.copytree(HERE, self.kit, ignore=shutil.ignore_patterns("fixtures", "__pycache__"))
        policy = launch.resolve_kit_dir("policy", "policy.py", HERE)
        self.policy = tools / policy.name
        shutil.copytree(policy, self.policy, ignore=shutil.ignore_patterns("__pycache__"))
        roles = launch.resolve_kit_dir("roles", "handoff.py", HERE)
        (tools / roles.name).mkdir()
        (tools / roles.name / "handoff.py").write_text(FX_STUB_HANDOFF % str(roles / "handoff.py"), encoding="utf-8")
        (tools / roles.name / "stage-rows.json").write_text(json.dumps(
            {"fx-wf": {"driver": "fx", "order": 1, "keys": {"lens": {"role": "fx-role", "fan": cap, "cap": cap}}}}),
            encoding="utf-8")
        self.tables = self.top / "tables"
        self.tables.mkdir()
        self.write_rows(stops, hold)
        self.write_mode(mode)
        self.env = dict(os.environ, GOV_HARNESS_TABLES=str(self.tables))
        self.env.pop("GOV_ACT", None)
        self.run_git("init", "-q", "--template=")
        self.run_git("symbolic-ref", "HEAD", "refs/heads/main")
        self.write_limit(limit)
        self.ledger = slots.resolve_ledger(self.top)
        self.sdir = self.top / "sess" / FX_SESSION
        (self.sdir / "subagents").mkdir(parents=True)
        self.transcript = self.top / "sess" / f"{FX_SESSION}.jsonl"
        self.transcript.write_text("", encoding="utf-8")
        import supervise
        self.image = supervise.read_pid_image(os.getpid()) or ""
        self.write_harness(FX_SESSION, os.getpid(), self.image)   # a live session, so no pack walks the census

    def run_git(self, *args):
        return subprocess.run(["git", "-c", "user.name=fx", "-c", "user.email=fx@example.invalid", *args],
                              cwd=str(self.top), capture_output=True, timeout=slots.BOUND)

    def write_limit(self, limit):
        policy = self.top / ".governance" / "policy.toml"
        policy.parent.mkdir(exist_ok=True)
        policy.write_text(f"[runtime]\nagents-in-flight = {limit}\n", encoding="utf-8", newline="\n")
        self.run_git("add", ".governance/policy.toml")
        self.run_git("commit", "-q", "--no-verify", "-m", f"limit {limit}")

    def write_rows(self, stops, hold):
        rows = list(zip(STOP_ROWS, stops)) + [(HOLD_ROW, hold)]
        text = '[binary]\nname = "claude"\n' + "".join(
            f'\n[[capability]]\nname = "{n}"\nvalue = {json.dumps(v)}\n' + (
                "" if v == "unmeasured" else 'measured-on = "2026-12-14"\nbinary-version = "1.0.0"\n')
            for n, v in rows)
        (self.tables / "claude-code.toml").write_text(text, encoding="utf-8", newline="\n")

    def write_mode(self, mode):
        (self.kit / MODE_FILE).write_text(mode + "\n", encoding="utf-8", newline="\n")

    def write_harness(self, sid, pid, image):
        write_session_file(self.ledger, sid, "harness", f"{pid}\t{image}")

    def add_line(self, obj, path=None):
        with open(path or self.transcript, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(obj) + "\n")

    def add_call(self, call, run=None):
        """A `Workflow` call in the transcript, and its result naming `run` where given."""
        self.add_line({"type": "assistant", "message": {"content": [
            {"type": "tool_use", "id": call, "name": "Workflow", "input": {"scriptPath": "fx-harness.js"}}]}})
        if run:
            self.add_line({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": call}]},
                           "toolUseResult": {"runId": run}})
            (self.sdir / "subagents" / "workflows" / run).mkdir(parents=True, exist_ok=True)

    def add_notice(self, call):
        self.add_line({"type": "user", "message": {"content": f"<task-notification><tool-use-id>{call}</tool-use-id>"
                                                              f"<status>completed</status></task-notification>"}})

    def add_started(self, run, agent):
        self.add_line({"type": "started", "agentId": agent, "label": agent},
                      self.sdir / "subagents" / "workflows" / run / "journal.jsonl")

    def build_payload(self, event, **extra):
        return dict({"hook_event_name": event, "session_id": FX_SESSION, "transcript_path": str(self.transcript),
                     "cwd": str(self.top)}, **extra)

    def build_workflow_admit(self, call):
        return self.build_payload("PreToolUse", tool_name="Workflow", tool_use_id=call,
                                  tool_input={"scriptPath": "fx-harness.js"})

    def build_agent_admit(self, call):
        return self.build_payload("PreToolUse", tool_name="Agent", tool_use_id=call,
                                  tool_input={"subagent_type": "fx-role", "prompt": "x"})

    def build_launched(self, call, run):
        return self.build_payload("PostToolUse", tool_name="Workflow", tool_use_id=call, tool_response={"runId": run})

    def build_agent_event(self, event, agent, run=None, path=True):
        extra = {"agent_id": agent, "agent_type": "fx-role"}
        if path:
            folder = self.sdir / "subagents" / ("workflows/" + run if run else "")
            extra["agent_transcript_path"] = str(folder / f"agent-{agent}.jsonl")
        return self.build_payload(event, **extra)

    def run_pack(self, verb, payload):
        return self.run_cli(verb, stdin=json.dumps(payload))

    def run_cli(self, *argv, stdin=""):
        return subprocess.run([sys.executable, str(self.kit / "inflight.py"), *argv], input=stdin, cwd=str(self.top),
                              env=self.env, capture_output=True, text=True, encoding="utf-8", errors="replace",
                              timeout=300)

    def run_pack_background(self, verb, payload):
        p = subprocess.Popen([sys.executable, str(self.kit / "inflight.py"), verb], stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(self.top), env=self.env,
                             text=True, encoding="utf-8", errors="replace")
        p.stdin.write(json.dumps(payload))
        p.stdin.close()
        return p

    def read_status(self):
        return self.run_cli("status").stdout.splitlines()[:1] or [""]

    def measure_total(self):
        return slots.measure_ledger(self.ledger)[0]

    def remove(self):
        import supervise   # a call denied past its hold started this session's executor (TOOL-dWellOiledMachine-45)
        path = supervise.resolve_pid_path(self.top, f"session-{FX_SESSION}")
        end = time.monotonic() + 30   # its log is opened before it starts, its pid file written once it runs
        while path.with_suffix(".log").exists() and not path.exists() and time.monotonic() < end:
            time.sleep(0.3)
        pid = slots.read_slot_file(path.parent, path.name).split(" ")[0]
        if pid.isdigit() and int(pid) != os.getpid():
            supervise.run_tree_kill(int(pid))
            time.sleep(1)

        def remove_readonly(func, path, _exc):   # git writes its objects read-only on Windows
            os.chmod(path, 0o700)
            func(path)
        shutil.rmtree(self.top, onexc=remove_readonly)


def run_plant_mode(fx):
    """AC1: the four rows all `yes` arm `ledger`; `subagent-stop-killed` unmeasured arms `split`; `mode --check`
    exits 1 over a file that disagrees and 0 over one that agrees."""
    yes = fx.run_cli("mode").stdout.strip()
    fx.write_rows(("yes", "yes", "yes", "unmeasured"), 13)
    unmeasured = fx.run_cli("mode").stdout.strip()
    fx.write_mode("ledger")
    stale = fx.run_cli("mode", "--check")
    written = fx.run_cli("mode", "--write")
    fresh = fx.run_cli("mode", "--check")
    return [("AC1 all four rows yes print ledger", yes == "ledger", yes),
            ("AC1 subagent-stop-killed unmeasured prints split", unmeasured == "split", unmeasured),
            ("AC1 mode --check over a file reading ledger against rows deriving split exits 1",
             stale.returncode == 1 and "reads ledger" in stale.stdout, (stale.returncode, stale.stdout)),
            ("AC1 mode --write then --check exits 0", written.returncode == 0 and fresh.returncode == 0
             and read_inflight_mode(fx.kit) == "split", (written.stdout, fresh.returncode, fresh.stdout))]


def run_workflow_up(fx, call, run, agents=3, path=True):
    """A Workflow call admitted, launched as `run`, and `agents` of its agents started."""
    rcs = [fx.run_pack("admit", fx.build_workflow_admit(call)).returncode]
    fx.add_call(call, run)
    rcs.append(fx.run_pack("launched", fx.build_launched(call, run)).returncode)
    for i in range(1, agents + 1):
        fx.add_started(run, f"a{i}")
        rcs.append(fx.run_pack("start", fx.build_agent_event("SubagentStart", f"a{i}", run, path)).returncode)
    return rcs


def run_plant_six(fx):
    """AC2: a limit of 6, a three-agent Workflow running, one direct spawn admitted at once, in both modes."""
    out, split = [], Fixture(mode="split")
    try:
        for mode, f in (("ledger", fx), ("split", split)):
            up = run_workflow_up(f, "toolu_w1", "wf_r1")
            t0 = time.monotonic()
            admit = f.run_pack("admit", f.build_agent_admit("toolu_d1"))
            took = time.monotonic() - t0
            f.run_pack("start", f.build_agent_event("SubagentStart", "ad1"))
            status = f.read_status()[0]
            out.append((f"AC2 {mode}: the direct spawn is admitted at once and status prints 4 in flight",
                        up == [0] * 5 and admit.returncode == 0 and took < 5
                        and f"{SAY} — {mode} · 4 in flight · 0 reserved · limit 6" in status,
                        (up, admit.returncode, round(took, 1), admit.stderr[-300:], status)))
    finally:
        split.remove()
    return out


def run_plant_total(fx, wired=True):
    """AC3: three Workflow agents in flight, then six direct spawns at a limit of 6: three admitted, the fourth
    held then denied past a 3 s hold, the total never past 6; with the admission pack unwired it reaches 9."""
    if wired:
        run_workflow_up(fx, "toolu_w1", "wf_r1")
    else:
        fx.add_call("toolu_w1", "wf_r1")
        for i in (1, 2, 3):
            fx.add_started("wf_r1", f"a{i}")
            fx.run_pack("start", fx.build_agent_event("SubagentStart", f"a{i}", "wf_r1"))
    rcs, held, peak = [], None, fx.measure_total()
    for i in range(1, 7):
        t0 = time.monotonic()
        rc = fx.run_pack("admit", fx.build_agent_admit(f"toolu_d{i}")).returncode if wired else 0
        if i == 4 and wired:
            held = round(time.monotonic() - t0, 1)
        rcs.append(rc)
        if rc == 0:
            fx.run_pack("start", fx.build_agent_event("SubagentStart", f"ad{i}"))
        peak = max(peak, fx.measure_total())
    if not wired:
        return [("AC3 with the admission pack unwired the same plant reaches 9", peak == 9, (peak, rcs))]
    out = [("AC3 three direct spawns admitted, the fourth held 3 s then denied, the total never past 6",
            rcs == [0, 0, 0, 2, 2, 2] and held is not None and held >= 3 and peak == 6, (rcs, held, peak))]
    unwired = Fixture()
    try:
        return out + run_plant_total(unwired, wired=False)
    finally:
        unwired.remove()


def run_plant_unmeasured_hold(fx):
    """TOOL-dWellOiledMachine-79 AC49: `hook-hold-seconds` unmeasured and the limit full, a direct spawn is denied at
    once with the `admission — waiting` notice, exit 2, and the case is journaled; the pack never crashes open."""
    run_workflow_up(fx, "toolu_w1", "wf_r1")
    for i in (1, 2, 3):
        fx.run_pack("admit", fx.build_agent_admit(f"toolu_d{i}"))
        fx.run_pack("start", fx.build_agent_event("SubagentStart", f"ad{i}"))
    t0 = time.monotonic()
    denied = fx.run_pack("admit", fx.build_agent_admit("toolu_d4"))
    took = round(time.monotonic() - t0, 1)
    log = fx.top / ".git" / "runlog" / "runtime.log"
    text = log.read_text(encoding="utf-8") if log.is_file() else ""
    return [("79 AC49 an unmeasured hold denies at once, exit 2, with the admission — waiting notice",
             denied.returncode == 2 and took < 5 and "admission — waiting · " in denied.stderr,
             (denied.returncode, took, denied.stderr[-300:])),
            ("79 AC49 the deny is journaled, limit-hold naming the unmeasured row",
             "limit-hold" in text and f"{HOLD_ROW}-unmeasured" in text, text[-300:])]


def run_plant_second_run(fx):
    """AC4: under `split` a second Workflow call is held while the first run has no saved result, admitted within
    a poll of its notification; with `hook-hold-seconds` 20 and no notification, denied after 10 s, exit 2."""
    first = fx.run_pack("admit", fx.build_workflow_admit("toolu_w1")).returncode
    fx.add_call("toolu_w1", "wf_r1")
    fx.run_pack("launched", fx.build_launched("toolu_w1", "wf_r1"))
    p = fx.run_pack_background("admit", fx.build_workflow_admit("toolu_w2"))
    time.sleep(4)
    still = p.poll() is None
    fx.add_notice("toolu_w1")
    t0 = time.monotonic()
    try:
        rc2 = p.wait(timeout=60)
    except subprocess.TimeoutExpired:
        p.kill()
        rc2 = None
    took = round(time.monotonic() - t0, 1)
    fx.add_call("toolu_w2", "wf_r2")
    fx.run_pack("launched", fx.build_launched("toolu_w2", "wf_r2"))
    t1 = time.monotonic()
    third = fx.run_pack("admit", fx.build_workflow_admit("toolu_w3"))
    waited = round(time.monotonic() - t1, 1)
    last = (third.stderr.strip().splitlines() or [""])[-1]
    return [("AC4 the second call is held while the first run has no saved result", first == 0 and still,
             (first, still)),
            ("AC4 once the first run's notification lands the call is admitted within one poll",
             rc2 == 0 and took <= 6, (rc2, took)),
            ("AC4 with hook-hold-seconds 20 and no notification the call is denied after 10 s, exit 2, the notice "
             "and the rule line last", third.returncode == 2 and 10 <= waited <= 20
             and "admission — waiting · " in third.stderr and last == RULE_LINE % HOLD_RULE,
             (third.returncode, waited, third.stderr[-400:]))]


def run_plant_convert(fx):
    """AC5: a Workflow call of cap 3 reserved, re-keyed at PostToolUse and three of its agents started, each found
    through its run's journal, counted once; one stopped returns its slot; the run's notification clears the rest."""
    fx.run_pack("admit", fx.build_workflow_admit("toolu_w1"))
    reserved = fx.read_status()[0]
    fx.add_call("toolu_w1", "wf_r1")
    fx.run_pack("launched", fx.build_launched("toolu_w1", "wf_r1"))
    keyed = sorted({slots.read_slot_file(d, "run") for _k, d in slots.read_slot_dirs(fx.ledger)})
    for i in (1, 2, 3):
        fx.add_started("wf_r1", f"a{i}")
        fx.run_pack("start", fx.build_agent_event("SubagentStart", f"a{i}", "wf_r1", path=False))
    started = fx.read_status()[0]
    fx.run_pack("stop", fx.build_agent_event("SubagentStop", "a1", "wf_r1"))
    stopped = fx.read_status()[0]
    fx.add_notice("toolu_w1")
    fx.run_pack("stop", fx.build_agent_event("SubagentStop", "zz"))
    saved = fx.read_status()[0]
    line = f"{SAY} — ledger · %s · limit 6"
    return [("AC5 the call reserves 3, re-keyed to its run", line % "0 in flight · 3 reserved" in reserved
             and keyed == ["run:wf_r1"], (reserved, keyed)),
            ("AC5 three agents started read 3 in flight · 0 reserved, never 6",
             line % "3 in flight · 0 reserved" in started, started),
            ("AC5 one stopped reads 2 in flight · 1 reserved", line % "2 in flight · 1 reserved" in stopped, stopped),
            ("AC5 the run's notification reads 0 in flight · 0 reserved", line % "0 in flight · 0 reserved" in saved,
             saved)]


def run_plant_dead_session(fx):
    """AC6: a session whose cached harness pid no longer runs has its slots cleared at the next pack run, and a
    live session's are kept."""
    dead = subprocess.Popen([sys.executable, "-c", "pass"])
    dead.wait(timeout=60)
    gone = "22222222-2222-4222-8222-222222222222"
    slots.add_reservation(fx.ledger, f"session:{gone}", "call:toolu_x", 2, dead.pid, slots.SESSION_SLOT_TTL,
                          repo=fx.top, here=fx.kit)
    slots.add_reservation(fx.ledger, f"session:{FX_SESSION}", "call:toolu_y", 1, os.getpid(), slots.SESSION_SLOT_TTL,
                          repo=fx.top, here=fx.kit)
    fx.write_harness(gone, dead.pid, fx.image)
    before = sorted(slots.read_slot_file(d, "owner") for _k, d in slots.read_slot_dirs(fx.ledger))
    fx.run_pack("stop", fx.build_agent_event("SubagentStop", "zz"))
    after = sorted(slots.read_slot_file(d, "owner") for _k, d in slots.read_slot_dirs(fx.ledger))
    return [("AC6 the dead session's slots are cleared and the live session's kept",
             before == [f"session:{FX_SESSION}"] + [f"session:{gone}"] * 2 and after == [f"session:{FX_SESSION}"]
             and not read_session_file(fx.ledger, gone, "harness"), (before, after))]


def run_plant_split_render(fx):
    """AC7: `policy.py settings --check` over a scratch settings file expects 3 and 3 at a limit of 6 under
    `split`, then 3 and 2 at 5; 6 and 6 under `ledger`; the limit twice with the runtime kit's mode absent."""
    settings = fx.top / "s.json"

    def check(direct, workflow):
        settings.write_text(json.dumps({"env": dict(zip(
            ("CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS", "CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS"),
            (str(direct), str(workflow))))}), encoding="utf-8")
        p = subprocess.run([sys.executable, str(fx.policy / "policy.py"), "settings", "--check", str(settings)],
                           cwd=str(fx.top), capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=120)
        return p.returncode, p.stdout.strip()

    fx.write_mode("split")
    split6, split6_red = check(3, 3), check(6, 6)
    fx.write_mode("ledger")
    ledger6 = check(6, 6)
    (fx.kit / MODE_FILE).unlink()
    absent, absent_red = check(6, 6), check(3, 3)
    fx.write_mode("split")
    fx.write_limit(5)
    split5 = check(3, 2)
    return [("AC7 split at 6 expects 3 and 3, and reds the limit twice",
             split6[0] == 0 and split6_red[0] == 1 and "split expects 3" in split6_red[1], (split6, split6_red)),
            ("AC7 split at 5 expects 3 and 2", split5[0] == 0, split5),
            ("AC7 ledger at 6 expects 6 and 6", ledger6[0] == 0, ledger6),
            ("AC7 with the mode absent it expects the limit twice", absent[0] == 0 and absent_red[0] == 1,
             (absent, absent_red))]


PLANTS = {"mode": run_plant_mode, "six": run_plant_six, "total": run_plant_total, "second-run": run_plant_second_run,
          "convert": run_plant_convert, "dead-session": run_plant_dead_session, "split-render": run_plant_split_render,
          "unmeasured-hold": run_plant_unmeasured_hold}
PLANT_ARGS = {"second-run": {"mode": "split", "hold": 20}, "unmeasured-hold": {"hold": "unmeasured"}}


def run_fixture(plant=None) -> int:
    """Each plant over a fresh scratch repository at a limit of 6: one `inflight: ok|FAIL · <case>` line per check."""
    bad = 0
    for name in [plant] if plant else list(PLANTS):
        fx = None
        try:
            fx = Fixture(**PLANT_ARGS.get(name, {}))
            results = PLANTS[name](fx)
        except Exception as exc:  # noqa: BLE001 — a fixture that raised is a failed case, named
            results = [(f"{name} ran", False, f"{type(exc).__name__}: {exc}")]
        finally:
            if fx is not None:
                fx.remove()
        for case, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {name} · {case}{'' if ok else ' · %s' % (got,)}", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
