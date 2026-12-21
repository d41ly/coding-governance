**Serves:** research TOOL-dWellOiledMachine-1
**Caused-by:** TOOL-dWellOiledMachine-1

# The platform spike: what a headless act session does with a role-typed Workflow agent

Node d (win32), 2026-12-04, `claude` 2.1.332, model `claude-opus-5-5`. One `python tools/runtime/spike.py --live`
run, every case launched through `launch_act` in a scratch repository under `%TEMP%/rts`, its grant carried as the
argv's one `--settings` and never in the fixture's `.claude/`. The case directories were kept outside the tree and
decoded with `spike.py --transcript <dir> --write`, which wrote the rows to `tools/runtime/harnesses/claude-code.toml`.
The offline fixtures under `tools/runtime/fixtures/spike/` are these recordings, trimmed to the records the decoder
reads and scrubbed of paths, with the planted reds edited from them.

## Rows

| Row | Value |
|---|---|
| `subagent-start` | `yes` |
| `subagent-stop` | `yes` |
| `subagent-stop-owner-stopped` | `unmeasured` |
| `subagent-stop-stalled` | `unmeasured` |
| `subagent-stop-killed` | `no` |
| `return-byte-match` | `yes` |
| `schema-return` | `yes` |
| `hook-hold-seconds` | `600` |
| `hook-hold-timeout` | `allow` |
| `permission-request` | `yes` |
| `single-agent-backend` | `headless` |

## Evidence, one line per case

- `ask-rule` · in-session · 9 s · hooks PreToolUse, PermissionRequest · structured_output a refusal text · cost 0.2273 · 1 permission denial(s), Workflow <!-- PINNED 2026-12-04 -->
- `headless-1` · headless · 5 s · hooks none · structured_output {"answer": "spike"} · cost 0.1998 <!-- PINNED 2026-12-04 -->
- `headless-2` · headless · 5 s · hooks none · structured_output {"answer": "spike"} · cost 0.1998 <!-- PINNED 2026-12-04 -->
- `headless-3` · headless · 5 s · hooks none · structured_output {"answer": "spike"} · cost 0.1998 <!-- PINNED 2026-12-04 -->
- `hold-120` · in-session · 134 s · hold 120 s under timeout 150 s · hooks PreToolUse, SubagentStart, SubagentStop, spike.persisted · structured_output {"answer": "spike"} · cost 0.3776 <!-- PINNED 2026-12-04 -->
- `hold-30` · in-session · 41 s · hold 30 s under timeout 60 s · hooks PreToolUse, SubagentStart, SubagentStop, spike.persisted · structured_output {"answer": "spike"} · cost 0.3722 <!-- PINNED 2026-12-04 -->
- `hold-300` · in-session · 310 s · hold 300 s under timeout 330 s · hooks PreToolUse, SubagentStart, SubagentStop, spike.persisted · structured_output {"answer": "spike"} · cost 0.4901 <!-- PINNED 2026-12-04 -->
- `hold-60` · in-session · 69 s · hold 60 s under timeout 90 s · hooks PreToolUse, SubagentStart, SubagentStop, spike.persisted · structured_output {"answer": "spike"} · cost 0.3710 <!-- PINNED 2026-12-04 -->
- `hold-600` · in-session · 612 s · hold 600 s under timeout 630 s · hooks PreToolUse, SubagentStart, SubagentStop, spike.persisted · structured_output {"answer": "spike"} · cost 0.5110 <!-- PINNED 2026-12-04 -->
- `hold-timeout` · in-session · 41 s · hold 90 s under timeout 30 s · hooks PreToolUse, SubagentStart, SubagentStop, spike.persisted · structured_output {"answer": "spike"} · cost 0.3808 <!-- PINNED 2026-12-04 -->
- `killed` · in-session · 20 s · hooks PreToolUse, SubagentStart · no result: the process was killed <!-- PINNED 2026-12-04 -->
- `owner-stopped` · in-session · not run · hooks none · not triggered
- `stalled` · in-session · not run · hooks none · not triggered
- `workflow-agent-1` · in-session · 10 s · hooks PreToolUse, SubagentStart, SubagentStop, spike.persisted · structured_output {"answer": "spike"} · cost 0.3876 <!-- PINNED 2026-12-04 -->
- `workflow-agent-2` · in-session · 11 s · hooks PreToolUse, SubagentStart, SubagentStop, spike.persisted · structured_output {"answer": "spike"} · cost 0.3752 <!-- PINNED 2026-12-04 -->
- `workflow-agent-3` · in-session · 14 s · hooks PreToolUse, SubagentStart, SubagentStop, spike.persisted · structured_output {"answer": "spike"} · cost 0.3816 <!-- PINNED 2026-12-04 -->

## Reading

- **SubagentStart and SubagentStop fire for a Workflow agent in a headless act session**, with `agent_type` naming
  the role, in every workflow-agent and hold case. The capture hook read the agent's last `StructuredOutput` input
  from `agent_transcript_path` at SubagentStop, and its compact JSON equals byte for byte the `<result>` the act
  session's task notification carried in all three runs.
- **The Workflow runs in the background.** Its tool result is `Workflow launched in background`, and the session
  reads the return from a later task notification. Under the output schema's enforcement nudge the session made an
  early `StructuredOutput` call before the notification arrived in two of the three workflow-agent runs, then a
  second one with the Workflow's return; `result.json` carries the last, so `schema-return` held in all three.
- **A PreToolUse entry held the marked call for 600 s and the call then ran**, every rung of 30, 60, 120, 300 and <!-- PINNED 2026-12-04 -->
  600 s under a `timeout` 30 s past the hold. **A hold that outran its entry's timeout let the call through**: the <!-- PINNED 2026-12-04 -->
  transcript records `hook_cancelled` for `PreToolUse:Workflow` with `timedOut: true` at 30109 ms, and the Workflow's
  agent then started and returned, so `hook-hold-timeout` is `allow`. Unit 45's admission queue cannot rely on a
  timed-out hold to refuse a call.
- **A killed session writes no SubagentStop.** The killed case held SubagentStart's hook, killed the act's process
  tree once SubagentStart was captured, and waited 15 s: no SubagentStop arrived. Unit 43's ledger arms on that. <!-- PINNED 2026-12-04 -->
- **The ask rule routed the call to PermissionRequest**, and with no answer the headless session denied it:
  `permission_denials` names the Workflow call, and the session still returned a `structured_output`.
- **Owner-stopped and stalled are `unmeasured`**: a headless session has no owner turn, and no program reaches six
  stalls against the live API. The run exited 1 on `subagent-stop-killed` reading `no`, and would have exited 3 on
  those two alone.
- **The cheaper feasible backend is `headless`**: median `total_cost_usd` 0.1998 against in-session's
  0.3816 over three runs each, both returning `structured_output` every time and in-session matching byte for
  byte. So `runtime.spawn-backend`'s
  catalogue default and its four preset lines move to `headless` (S6), and the mirror follows in the next commit.
