**Serves:** journal TOOL-dWellOiledMachine-45
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: spec 45's rev-6 — the admission queue regrounded on units 9, 43 and 70 as built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Spec TOOL-dWellOiledMachine-45 is at rev-5, written on 2026-10-28 against base `0689e7fa`. Since then three units it
builds on have been built and CLOSED: TOOL-dWellOiledMachine-9 (the slot ledger and the supervisor's reservations),
TOOL-dWellOiledMachine-43 (the in-flight ledger, `tools/runtime/inflight.py`, its four packs and the `split` render)
and TOOL-dWellOiledMachine-70 (the reap and the lock break by rename into a graveyard). Unit 43's first pass handed
back because its spec read a verb that did not exist. Spec 45 is revised before dispatch so that every item reads the
code as built, and its builder is not handed the same kind of gap.

### Items

1. Revise spec TOOL-dWellOiledMachine-45 to rev-6. Read each item S1 to S9 against HEAD, and re-point every name it
   reads to the symbol as built, in `path#symbol` form. These are:
   - `add_reservation`, `SlotsShort`, `remove_reservation`, `remove_stale_slots` and `remove_guarded` in
     `tools/runtime/slots.py`;
   - `run_spawn_hold`, `derive_inflight_mode` and the four packs, in `tools/runtime/inflight.py`;
   - `derive_settings_values` in `tools/policy/policy.py`;
   - `Supervisor.run_launch` in `tools/runtime/supervise.py`;
   - `launch_act` in `tools/runtime/launch.py`.
2. S3 reads the largest stage `cap` "through the verb TOOL-dWellOiledMachine-43 §8 F3 leaves open". That fork is
   resolved, and the verb is `handoff.py stage-rows`, built by TOOL-dWellOiledMachine-975. Cite it by symbol. Check
   S3's "a share of 0 reading as 1" against unit 43's stated residual: under `split` with a limit of 1, the
   Workflow share is 0 and rule 7 (`tools/roles/spawn-guard.js#checkSettingsInForce`) refuses every call. Say
   which unit's rule decides that case.
3. Fold the stale citations:
   - `tools/hooks/agent-cap.js@c1dce343:1775` no longer exists; rule 7 lives in `tools/roles/spawn-guard.js`;
   - `tools/policy/policy.py@345437d4:912` has moved;
   - `tools/run-gates/run-gates.sh@60f075c8:1474-1515` and `:1804`;
   - `PLAY-dOrderedCharter-7:202-205, :379-380`.
   Re-point each one to `path#symbol`, or pin it as `path@<blob>:<line>`.
4. S4 and S8 assume unit 43's packs are wired into the dispatcher. Unit 43 left `.claude/hook-packs.json` unwired,
   because that path was not declared in its pass. Read `tools/settings-merge.py` and `.claude/hook-packs.json` at
   HEAD, and state whether this unit wires the packs.
   - If it does, add `.claude/hook-packs.json` to §4 Files touched, and name any render it regenerates rather than
     declaring that render.
   - If it does not, write the fork in §8.
5. Run `check-spec-tokens.py --spec`, and name in §7 every leg that §4's Files touched trips. At rev-5,
   `runtime points registry` is missing for `tools/runtime/admission.py`.
6. Record the revision in §9, citing this brief.

### Acceptance

Spec 45 reads rev-6, and its status stays DEFERRED. `python tools/check-spec-tokens.py --spec <path>` reports 0
unwaived hits, and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to a CLOSED spec.
- No change to unit 45's design beyond reading the code as built.
- Any choice the code does not decide is a fork, written in §8 with M3's rungs.

### Limitations

Write only spec 45 under `memory/builds/dWellOiledMachine/spec/`.

### Reuse

Spec 70's rev-4 and spec 9's rev-6 are the shape to follow: each re-pointed a DEFERRED spec to units built after it
was written.
