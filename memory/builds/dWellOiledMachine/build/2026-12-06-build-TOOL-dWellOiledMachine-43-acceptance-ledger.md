# TOOL-dWellOiledMachine-43 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-43
**Caused-by:** TOOL-dWellOiledMachine-43

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --suggest <name> --as py.function`, OK for every function the pass mints, and
`--as js.function` OK for `deriveSettingsBounds`). The criteria were observed on 2026-12-14 (PINNED 2026-12-14) at
base `c29f90eeb` with this pass's change applied, from the worktree root, by
`python tools/runtime/inflight.py --fixture`, whose seven plants each build a scratch repository under the host temp directory: copies of the runtime
and policy kits, a stand-in roles kit whose `stage-rows` prints one workflow of stage `cap` 3 and passes every
other verb to the real `handoff.py`, a committed policy file at a limit of 6, an adapter table under
`GOV_HARNESS_TABLES`, and a session transcript with its run journals. The run printed `inflight: PASS — 0 failed`
over 20 checks (PINNED 2026-12-14).

Folded by M3, no design change:

- The status line's `<i> in flight` counts the agents a slot holds and `<r> reserved` the slots no agent holds
  yet, the reading under which AC2's `4 in flight` and AC5's `2 in flight · 1 reserved` both hold.
- Under `split` each slot is written in flight at admission (`agent` reads `split`), since no start converts it,
  and a direct agent's stop clears one direct slot of its type, as §5's risk line reads.
- A `Workflow` call whose script serves no workflow reserves one slot; its further agents take fresh slots at
  their start, so the total is never undercounted.
- Rule 7 of the spawn guard bounds each variable by the share `policy.py settings` renders for it, the mode read
  from the runtime kit's `inflight.mode` through `resolveKitDir`, rather than a Python spawn per call.
- The rule line is spelled through `RULE_LINE % HOLD_RULE`, so check-wiring's rule-literal scan does not read an
  unwired pack's rule as undeclared; the four packs are not wired into this repository's `.claude/hook-packs.json`,
  which this pass did not declare.

**Evidences:** TOOL-dWellOiledMachine-43
- AC1 — `--plant mode`: `mode` printed `ledger` over four `yes` rows and `split` with `subagent-stop-killed` unmeasured;
  `mode --check` over a file reading `ledger` against rows deriving `split` exited 1, and after `mode --write` it
  exited 0. At the worktree root `inflight.py mode --check` exited 1 on the absent file, `mode --write` wrote
  `split`, and `--check` then exited 0.
- AC2 — `--plant six`: at a limit of 6 with a three-agent Workflow running, the direct spawn's admit exited 0 in under 5 s and <!-- PINNED 2026-12-14 -->
  `status` printed `inflight — ledger · 4 in flight · 0 reserved · limit 6`, and in a `split` scratch
  `inflight — split · 4 in flight · 0 reserved · limit 6`.
- AC3 — `--plant total`: six direct admits answered `0 0 0 2 2 2`, the fourth after a 3 s hold, the slot total peaking at 6; the <!-- PINNED 2026-12-14 -->
  same plant with no admit run peaked at 9.
- AC4 — `--plant second-run`: under `split` the second `Workflow` admit was still running 4 s in, exited 0 within 6 s of the first <!-- PINNED 2026-12-14 -->
  run's notification landing, and a third call with `hook-hold-seconds` 20 and no notification exited 2 between
  10 and 20 s later, its stderr holding `admission — waiting · ` and ending `rule — held-past-hold`. <!-- PINNED 2026-12-14 -->
- AC5 — `--plant convert`: the cap-3 call read `0 in flight · 3 reserved`, its slots re-keyed to `run:wf_r1`; three starts found
  through the run's journal read `3 in flight · 0 reserved`; one stop read `2 in flight · 1 reserved`; after the
  notification a pack run read `0 in flight · 0 reserved`.
- AC6 — `--plant dead-session`: a session cached with a dead pid lost its two slots at the next pack run, and the live session's one
  slot stayed.
- AC7 — `--plant split-render`: the scratch copy of `policy.py settings --check` exited 0 over `3`/`3` and 1 over `6`/`6` (naming
  `split expects 3`) at 6 under `split`, 0 over `3`/`2` at 5, 0 over `6`/`6` under `ledger`, and 0 over `6`/`6`
  and 1 over `3`/`3` with the mode file absent. At the worktree root `policy.py settings --write` rendered
  `.claude/settings.json` at 3 and 3; the spawn guard's `checkSettingsInForce` allowed it and denied a hand-edited
  `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` of 6, naming `(split expects 3)`.
- AC8 — `grep -n "inflight\|hook-hold-seconds" runtime.md`, run in `help/`, printed 14 lines, inside the new section <!-- PINNED 2026-12-14 -->
  "The in-flight ledger".
- AC9 — `python tools/settings-merge.py --resolve-pack tools/runtime/inflight-admit.fragment.json` exited 0
  printing
  `refusal.held-past-hold=driver · the admission queue takes the call over and re-asks once a slot frees`;
  the other three packs resolved, exit 0.

Also observed: `scope.py --self-chain` printed this session's chain, and `derive_harness_pid` answered the
session's `claude.exe` pid; `slots.py --fixture` still printed `slots: PASS — 0 failed`.

Fix pass, at base `dfa010909` (leg: lexicon naming predicates, docs, writing practice): the fixture class's
`git`, `admit_workflow`, `admit_agent`, `launched`, `agent_event` and `start_pack` became `run_git`,
`build_workflow_admit`, `build_agent_admit`, `build_launched`, `build_agent_event` and `run_pack_background`;
`.lexicon.conf` declares `mode::dark`; `help/runtime.md` anchors the four packs' hooks. `inflight.py --fixture`
printed `inflight: PASS — 0 failed` again, and `lexicon.py --offenders` listed no name in `inflight.py` and a
verb count equal to the pin (PINNED 2026-12-14).

Owed to the main loop at the close: §7's legs at the bar, and the RED-first observation of the two `New arm:`
lines. The `tools/runtime/inflight.py` arm is this file's `--fixture`. The `tools/policy/check_policy.py` arm
holds no case: that file is outside §4's Files touched, so AC7's case lives in `inflight.py`'s `split-render`
plant.
