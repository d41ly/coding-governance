**Serves:** journal TOOL-dWellOiledMachine-7
**Caused-by:** TOOL-dWellOiledMachine-7

# Brief: dWellOiledMachine's build run adopts the roles-kit read verbs unit 7 needs, and re-orders spec 7

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 7's builder handed rev-6 back before any write (run wf_e18ec9c8-e01, base `0cd1cefe5`). The spec reads three
surfaces that exist nowhere at HEAD, and its fork F4 forbids an in-process stand-in for any of them. Two of the three
are roles-kit verbs this build asked of dBoundRoles and that never landed. This build now builds them itself as the
new unit TOOL-dWellOiledMachine-975 (adopted by `doc.build-method#m10-if-the-run-is-unattended`; its `--rescope add` row is in `RUN.md`). Spec 7 is
re-ordered so that it builds after everything it reads.

### Items

1. Write spec TOOL-dWellOiledMachine-975: two read verbs in `tools/roles/handoff.py`, ordered 32, Tier-2.
   - `handoff.py stage-rows <harness>`. It is keyed as `harness-args` is (`tools/roles/handoff.py#print_harness_args`),
     and exits 1 as `harness-args` does when no workflow names that harness. It prints one line of sorted JSON over
     the workflows whose harness is that script: each workflow's `driver`, its `order` from
     `tools/roles/roles_lib.py#read_workflow_order`, and its stage keys with `role`, `fan` and `cap` from
     `roles_lib.py#derive_stage_rows`. `tools/roles/workflows.toml` refuses a `stage` key, so the order is the
     position `read_workflow_order` gives. This is the accept line of `memory/builds/dBoundRoles/BACKLOG.md`
     TOOL-dBoundRoles-112. It is what TOOL-dWellOiledMachine-43 §8 F3 resolved to ask for, and units 1, 7, 9, 19, 45
     and 54 read it.
   - `handoff.py agents --run <run-id> --session <file> --json`. One JSON object per started agent: its `id`, its
     journal `label`, its transcript `type`, its `effort` and its `tokens`, as read and unrendered. When the
     transcript carries no effort, `effort` is null: no fallback to the role file's `effort:`, unlike the rendered
     line at `tools/roles/handoff.py@abd0bd83:902-906`. Tokens are the integer count, not the rendered text. This is
     TOOL-dWellOiledMachine-30 §8 F3 (b), resolved by the owner 2026-10-29. That fork's ask was never filed in
     dBoundRoles' BACKLOG; this unit is its answer.
   - Reuse the two functions that already return this data, `derive_stage_rows` and `load_run_journal`
     (`tools/roles/handoff.py@abd0bd83:2141`). Add no new reader of `workflows.toml` or of a run journal.
   - Give each verb a fixture case and a `New arm:` line. Declare in §7 the legs the roles kit's files trip, from
     `tools/gate-legs.json` and the spec-token checker.
   - The help page for the roles kit's verbs names both (the docs leg, P42).
2. Revise spec 7 to rev-7.
   - Re-order it after TOOL-dWellOiledMachine-975 and after TOOL-dWellOiledMachine-34, whose S2 builds the inline
     `session_glob_py` block that S7 reads (unit 34 is order 53). Choose the order number from the order
     numbers in use. Check every spec that names unit 7 as an edge, so that no unit ordered before the new number
     needs unit 7 built. Any that does is re-ordered too, or recorded in §9 as the reason for the number chosen.
   - Point S1's `workflow` field and S6 at `handoff.py stage-rows`, and S7 at `handoff.py agents --json`, as
     TOOL-dWellOiledMachine-975 builds them, in place of the asks to dBoundRoles.
   - Fold the builder's three smaller findings:
     - `tools/runtime/dispatch.js` already exports `checkAllowance` (line 270), so that Files-touched entry needs no
       change.
     - S2's `epoch: <n>` must not break the supervisor pid file's one-line `<pid> <start utc> <image>` shape, which
       `tools/unattended/resume-tick.sh` and `check_pid_alive` read.
     - Until unit 66 lands `refusal` rows, the early PreToolUse twin's denies read as failed packs under failure
       `open`. AC4 observes the pack directly.
3. Record both in each spec's §9 revision log, citing this brief and the builder's run.

### Acceptance

Spec TOOL-dWellOiledMachine-975 exists, READY to build: every acceptance criterion carries its command, §7 names
every leg its files trip, and `python tools/check-spec-tokens.py --spec <path>` exits 0. Spec 7 reads rev-7 with
its new order, and the same checker exits 0 on it. Both pass `bash tools/memory-tree/check-memory-hygiene.sh --only
12 --spec <path>`.

### Gates

The spec-token checker and hygiene check 12 over each spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to a CLOSED spec.
- No write in dBoundRoles' folder. Its TOOL-dBoundRoles-112 is answered here, and the spec says so.
- Specs 30, 43 and 54 keep their text. Each one's builder finds the verbs built and folds the citation by M3.

### Limitations

Write only the two specs and the shared renders `gen_build_index.py --write` produces. Spec 7's status stays
DEFERRED, its rescope defer row being the hand-back. Spec 975's status reads DEFERRED at order 32 until the driver
dispatches it.

### Reuse

`roles_lib.derive_stage_rows`, `roles_lib.read_workflow_order`, `handoff.load_run_journal` and
`handoff.print_harness_args`'s keying and exit status.
