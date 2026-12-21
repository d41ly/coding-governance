# TOOL-dWellOiledMachine-45 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-45
**Caused-by:** TOOL-dWellOiledMachine-45

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --check`, OK, its `VERB_OFFENDER_PIN` re-measured 1466 for `admit`'s one arrival,
PINNED 2026-12-14). The criteria were observed on 2026-12-14 (PINNED 2026-12-14) at base `2196826e6` with this
pass's change applied. `python admission.py fixture`, run in `tools/runtime/`, printed `admission: PASS — 0 failed`
over 14 checks in 60 s (PINNED 2026-12-14).

Folded by M3, no design change:

- `call` also carries the ledger's `repo`, the kit directory `here` the mode and the limit are read from, and the
  `pid` its ticket and slots carry; `add_ticket` takes `kind` as a keyword, since the ticket holds it.
- `admit` returns `("gone", ticket)` where a resumed ticket left the queue, a dead waiter's sweep, so a resumer
  never waits on a ticket nobody holds.
- The supervisor's act is not clamped: §3 leaves the supervisor's reservation size to TOOL-dWellOiledMachine-9,
  whose AC5 has a cap-3 act at a limit of 2 short. An act whose size passes the limit is short at once and takes
  no ticket, since a ticket that could never be admitted would hold the queue's head forever.
- A kept supervisor ticket whose instance key no beat asks for again is dropped at that beat's end, so an item the
  position moved past holds no place.
- A hook's ticket carries the harness pid the pack's housekeeping finds, so it outlives the hook and is swept
  with the session. A held call with no session id is not handed: its ticket is removed and it is denied.
- The handed file holds the slot fields the pack writes (`type`, and `agent` `split`) beside the payload, and the
  executor writes them at admission. The return is `<ticket>.return.json` beside it; `wait` refuses, exit 1, a
  ticket no call was handed as.
- `launch.py#read_role_act` refuses only a role name the roles kit cannot read: `roles_lib.py act` prints the
  default harness for a well-formed unknown name (observed: `act nonexistent-role` exit 0). Such a `subagent_type`
  fails as its act's own error exit, written as the ticket's failure. A `Workflow` call's role is its
  `args.role`; with none the ticket fails `a Workflow call's args name no role for its act`.
- The executor's return is the result's `structured_output`, else its `result` text, the headless form with no
  schema. It asks with `wait_s` 0 each beat, so it reaps the acts it runs between asks.
- `run_launch_reserved`'s start is extracted as `build_act_process`, the executor's second instance.

**Evidences:** TOOL-dWellOiledMachine-45
- AC1 — `--case seventh`: `d7 · held` and `w7 · held`, no `refused`; d7 started after the SubagentStop of `ad1` and <!-- PINNED 2026-12-14 -->
  w7 after `ad2`'s, the peak 6. `--case seventh --plant no-queue` printed `d7 · refused · direct spawn over 6` and
  w7 started at once, the peak 7: FAIL, 2 failed.
- AC2 — `--case two-cap-four`: `w1 · started · size 4`, `w2 · held`, w2 started after w1's four slots were removed. <!-- PINNED 2026-12-14 -->
  `--plant no-limit` printed `w2 · started · size 4` at once, the peak 8: FAIL, 2 failed.
- AC3 — `--case clamp`: `c4 · started · size 3 · clamped from 4` after the three agents stopped, and `c1` after <!-- PINNED 2026-12-14 -->
  c4's three were removed. `--plant unclamped`: c4 never started within the fixture's 40 s bound (PINNED 2026-12-14): FAIL, 2 failed.
- AC4 — `--case outlives-hold` (hook-hold-seconds 12, a 2 s hold, limit 1): `run_spawn_hold` exited 2, its stderr <!-- PINNED 2026-12-14 -->
  the notice, `as ticket <t>; its return: python admission.py wait <t>` and `rule — held-past-hold` last; the
  executor stub, `supervise.run_serve` in a thread, started the call only after `ad1` stopped, 1 in flight;
  `admission.py wait <t>` printed `{"answer": "fx"}`, exit 0. `--plant no-limit` admitted at once, exit 0: FAIL,
  3 failed.
- AC5 — `--case split` (limit 6): `w5 · started · size 3 · clamped from 5`, and `d4 · held` with the share free. <!-- PINNED 2026-12-14 -->
  `--plant as-ledger` printed `w5 · started · size 5` and d4 started: FAIL, 2 failed.
- AC6 — `--case driver` (limit 3): the first `Supervisor.run_launch` printed `admission — waiting · ` and kept its <!-- PINNED 2026-12-14 -->
  ticket in the queue; after the first act's slots were removed the next `run_launch` launched it before the later
  call started. `--plant drop-ticket`: the later call started first: FAIL, 1 failed.
- AC7 — `--case seventh` with `--pause-held`: `python admission.py status` printed <!-- PINNED 2026-12-14 -->
  `admission — waiting · 6 in flight · 0 reserved · limit 6` and two `ticket` lines, the agent's first.
- AC8 — `python -c` over `render_dispatch_entries` with a PreToolUse row of `budget-ms` 600000 and a PostToolUse row <!-- PINNED 2026-12-14 -->
  of 30000: the PreToolUse entry carried `"timeout": 600`, the PostToolUse entry none. The `--selftest` arm 7d
  asserts the same and is owed its run at the close.
- AC9 — `grep -n "admission.py wait" help/agent-limit.md` printed lines 62 and 65; run in `help/`, <!-- PINNED 2026-12-14 -->
  `grep -n "admission.py" runtime.md` printed the `wait`, `status` and `fixture` verbs at lines 1017 to 1027.

Also observed: `python tools/runtime/slots.py --fixture` printed `slots: PASS — 0 failed`; `python
tools/runtime/inflight.py --fixture` printed `inflight: PASS — 0 failed`, its `total` and `second-run` denials now
handed to a real executor that the fixture's removal kills; `python tools/runtime/supervise.py --fixture --plant`
`slots-short`, `one-act` and `slots-adopt` each printed `supervise: PASS — 0 failed` (PINNED 2026-12-14).

Owed at the close: the `runtime selftest` arm `test_admission` and the settings-merge `--selftest` arm 7d, each
observed RED by its staged break (the `--plant` of each case; the timeout write removed) and GREEN restored.
