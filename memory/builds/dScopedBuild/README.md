---
slug: dScopedBuild
node: d
opened: 2026-10-21
streams: tooling
roster: TOOL
ids: TOOL-dScopedBuild-1 TOOL-dScopedBuild-2 TOOL-dScopedBuild-3 TOOL-dScopedBuild-4 TOOL-dScopedBuild-5 TOOL-dScopedBuild-6 TOOL-dScopedBuild-7 TOOL-dScopedBuild-8 TOOL-dScopedBuild-9 TOOL-dScopedBuild-10 TOOL-dScopedBuild-11 TOOL-dScopedBuild-12 TOOL-dScopedBuild-13 TOOL-dScopedBuild-14 TOOL-dScopedBuild-15 TOOL-dScopedBuild-16 TOOL-dScopedBuild-17 TOOL-dScopedBuild-18 TOOL-dScopedBuild-19 TOOL-dScopedBuild-20 TOOL-dScopedBuild-21 TOOL-dScopedBuild-22 TOOL-dScopedBuild-23 TOOL-dScopedBuild-24 TOOL-dScopedBuild-25 TOOL-dScopedBuild-26 TOOL-dScopedBuild-27 TOOL-dScopedBuild-28 TOOL-dScopedBuild-29 TOOL-dScopedBuild-30 TOOL-dScopedBuild-31 TOOL-dScopedBuild-32 TOOL-dScopedBuild-33 TOOL-dScopedBuild-34 TOOL-dScopedBuild-35 TOOL-dScopedBuild-36 TOOL-dScopedBuild-37 TOOL-dScopedBuild-38 TOOL-dScopedBuild-39 TOOL-dScopedBuild-40 TOOL-dScopedBuild-41 TOOL-dScopedBuild-42 TOOL-dScopedBuild-43
parents: dIndexedDesign dWitnessedBar dWellOiledMachine dFurnishedOrders
may: PLAY-dClosedLoop-3
---

# dScopedBuild — the Build build of the dClosedLoop chain

## The problem this build exists to solve

dScopedBuild owns 10 gaps at the baseline `59ff8f2ac`, as its row of v2's `[chain]` names them: gap-spine-03,
gap-build-01, gap-build-02, gap-build-03, gap-build-04, gap-flow-05, gap-build-05, gap-build-06, gap-flow-22,
gap-mem-23. Closing every one is this build's goal bound.

## Expected improvements

- Each of the 15 clauses of its row in v2's `[chain]` carried by a spec pinned to its hash, one roster unit per
  clause.
- Each unit built and landed, so the 10 owned gaps above close.

## Detriments if this is not built

- Its 10 owned gaps stay open.
- Its 1 child build waits on it: dConvergedCharter.

## Build-level rules

- Phase, from the tree: a run whose `BACKLOG.md` at its baseline holds an open ask and whose starting roster has a
  unit `MISSING` is the spec run; it specs, audits and defers every unit, each it added a departure, and closes by
  carry-forward. Any other run is the build run: it builds every carried unit, deferring none again.
- Read in the packet's order, `packet.py --check dScopedBuild` green before the first pass; a moved instrument blob is
  a stop, never re-rendered away.
- Push the run branch after every pass commit, hold and hand-off.
- Close on the prepared merge after `--phase VERIFYING` and the last `push-main.sh --prepare`:
  `deviations.py --report dScopedBuild`, a record per member "recorded by nobody", the same with `--write` (commit it
  as `…-departures-spec.md` or `-build.md`) and `--check`, then `--authorization` and `--close`; again after a
  re-prepare.
- Deviation values: `report` and `author-recorded`.
- Forks by the plan's rungs: a rung 5 or 6 choice's §8 mark and `Decided:` trailer cite its ruling (ER:240, ER:388,
  ER:328 or P0.8 row 5) and carry `widens:` and `relaxes:`, a value or `none`; a `relaxes:` value joins a record with
  `**Bound:**`, `**Tier:**`, `**Reason:**`, a `widens:` value one with `**Surface:**`, `**Reason:**`; a grant-lifted
  choice carries `grants: <id> <change>`.
- Writes stay in this build's folder and a build run's `--dispatch --writes` paths; outside, only an ask row in
  another build's `BACKLOG.md` and the shared renders. The departures report lists the rest.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Carries | Clause |
|---|---|---|---|
| 1 | `TOOL-dScopedBuild-1` | `cl-dClosedLoop-0399@182b9f2d` | one exit contract with a history-derived base |
| 2 | `TOOL-dScopedBuild-2` | `cl-dClosedLoop-0400@d5dcbafa` | built specs frozen |
| 3 | `TOOL-dScopedBuild-3` | `cl-dClosedLoop-0401@e53987d9` | scope at the push |
| 4 | `TOOL-dScopedBuild-4` | `cl-dClosedLoop-0402@19e9688b` | the closing review recorded |
| 5 | `TOOL-dScopedBuild-5` | `cl-dClosedLoop-0403@3c89f2a1` | a write gate reading derived state |
| 6 | `TOOL-dScopedBuild-6` | `cl-dClosedLoop-0404@f111410c` | the per-pass checklist's retirement witnessed at Build |
| 7 | `TOOL-dScopedBuild-7` | `cl-dClosedLoop-0405@431edacd` | the core checks run by the executor at Build's exit |
| 8 | `TOOL-dScopedBuild-8` | `cl-dClosedLoop-0406@c1850071` | `build.unit-pass` and `build.scope` draining the legacy a unit touches as `retrofit.drain` says |
| 9 | `TOOL-dScopedBuild-9` | `cl-dClosedLoop-0407@b6ab4b28` | the touch join as `build.scope`'s one check |
| 10 | `TOOL-dScopedBuild-10` | `cl-dClosedLoop-0408@e14d93bc` | a red-first reproduction |
| 11 | `TOOL-dScopedBuild-11` | `cl-dClosedLoop-0409@5b78cbe2` | a playbook's pieces built as units with piece records joined by hash |
| 12 | `TOOL-dScopedBuild-12` | `cl-dClosedLoop-0410@dce90a3a` | `build.reuse-check` |
| 13 | `TOOL-dScopedBuild-13` | `cl-dClosedLoop-0411@78cc90dd` | the closing review handed |
| 14 | `TOOL-dScopedBuild-14` | `cl-dClosedLoop-0412@021fa28b` | the deviation gate under `deviation.gate`: dTrueNorth's joins read at the commit and at the Build exit beside `build.scope` |
| 15 | `TOOL-dScopedBuild-15` | `cl-dClosedLoop-0506@2200c4c7` | `build.acceptance` writing the seen-red record: the executor re-running each new or changed gate's planted red beside the unit's acceptance commands |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** DEFERRED · 34 unit(s) · node d · opened 2026-10-21 · streams tooling
ids TOOL-dScopedBuild-1 TOOL-dScopedBuild-2 TOOL-dScopedBuild-3 TOOL-dScopedBuild-4 TOOL-dScopedBuild-5 TOOL-dScopedBuild-6 TOOL-dScopedBuild-7 TOOL-dScopedBuild-8 TOOL-dScopedBuild-9 TOOL-dScopedBuild-10 TOOL-dScopedBuild-11 TOOL-dScopedBuild-12 TOOL-dScopedBuild-13 TOOL-dScopedBuild-14
ids TOOL-dScopedBuild-15 TOOL-dScopedBuild-16 TOOL-dScopedBuild-17 TOOL-dScopedBuild-18 TOOL-dScopedBuild-19 TOOL-dScopedBuild-20 TOOL-dScopedBuild-21 TOOL-dScopedBuild-22 TOOL-dScopedBuild-23 TOOL-dScopedBuild-24 TOOL-dScopedBuild-25 TOOL-dScopedBuild-26 TOOL-dScopedBuild-27 TOOL-dScopedBuild-28
ids TOOL-dScopedBuild-29 TOOL-dScopedBuild-30 TOOL-dScopedBuild-31 TOOL-dScopedBuild-32 TOOL-dScopedBuild-33 TOOL-dScopedBuild-34 TOOL-dScopedBuild-35 TOOL-dScopedBuild-36 TOOL-dScopedBuild-37 TOOL-dScopedBuild-38 TOOL-dScopedBuild-39 TOOL-dScopedBuild-40 TOOL-dScopedBuild-41 TOOL-dScopedBuild-42
ids TOOL-dScopedBuild-43

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dScopedBuild-1 — one exit contract with a history-derived base](spec/2026-11-01-spec-TOOL-dScopedBuild-1.md) | 1 | 2 | DEFERRED | rev-5 | 2026-11-03 |
| [TOOL-dScopedBuild-14 — the deviation gate under `deviation.gate`, at the commit and at the Build exit](spec/2026-11-01-spec-TOOL-dScopedBuild-14.md) | 2 | 2 | DEFERRED | rev-4 | 2026-11-01 |
| [TOOL-dScopedBuild-32 — one bar call, `run_gate_bar`, carrying `gates-green`'s knob scrub, for the Build exit and the core run](spec/2026-11-01-spec-TOOL-dScopedBuild-32.md) | 2 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-33 — `read_first_passes` stays in `deviation_join.py` as two landed ancestors leave it, and `read_build_base` reaches it by the lazy import the leg already makes](spec/2026-11-01-spec-TOOL-dScopedBuild-33.md) | 2 | 2 | DEFERRED | rev-1 | 2026-11-01 |
| [TOOL-dScopedBuild-2 — built specs frozen, and every closing-review finding disposed as new units](spec/2026-11-01-spec-TOOL-dScopedBuild-2.md) | 3 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-30 — the gate keys read through the memory-tree kit's one policy adapter, `read_policy_value`, not a second reader in `routed_commits.py`](spec/2026-11-01-spec-TOOL-dScopedBuild-30.md) | 3 | 2 | DEFERRED | rev-4 | 2026-11-01 |
| [TOOL-dScopedBuild-37 — the bar scrub is the hook's `BAR_SCRUBBED_KNOBS` plus the driver's two, so `GATE_REGEN_CHECK` is scrubbed too](spec/2026-11-01-spec-TOOL-dScopedBuild-37.md) | 3 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-28 — the pre-commit hook runs the hygiene leg on a deletion-only memory commit, so check 32's freeze reaches a deleted landed spec](spec/2026-11-01-spec-TOOL-dScopedBuild-28.md) | 4 | 2 | DEFERRED | rev-2 | 2026-11-01 |
| [TOOL-dScopedBuild-3 — scope at the push: each commit's routed paths inside its unit's write set, graded by `build.scope`](spec/2026-11-01-spec-TOOL-dScopedBuild-3.md) | 4 | 2 | DEFERRED | rev-4 | 2026-11-01 |
| [TOOL-dScopedBuild-34 — `derive_kit_dir` reduces a file directly under `tools/` or `skills/` to itself, never to the whole root](spec/2026-11-01-spec-TOOL-dScopedBuild-34.md) | 5 | 2 | DEFERRED | rev-2 | 2026-11-01 |
| [TOOL-dScopedBuild-9 — the touch join as `build.scope`'s one check: the unit's own hunks, the map's grace shrink behind a point, and the claim arm `not-installed` where the map is absent](spec/2026-11-01-spec-TOOL-dScopedBuild-9.md) | 5 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-27 — the push leg under `warn-and-ask` prints its ask lines and writes no `BACKLOG.md`; the Build exit files them](spec/2026-11-01-spec-TOOL-dScopedBuild-27.md) | 6 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-29 — the claim arm and the grace writer launch `map_diff.py` under the running interpreter, and read a non-zero exit as `not-installed`](spec/2026-11-01-spec-TOOL-dScopedBuild-29.md) | 6 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-38 — `derive_kit_dir` reduces over the routed roots `ROUTED_PATHS` declares, so an adopter's `src/` file is never its whole root](spec/2026-11-01-spec-TOOL-dScopedBuild-38.md) | 6 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-8 — `build.unit-pass` and `build.scope` draining the legacy a unit touches as `retrofit.drain` says, and claiming the baselined map keys its write set holds as `retrofit.claim-on-touch` says](spec/2026-11-01-spec-TOOL-dScopedBuild-8.md) | 6 | 2 | DEFERRED | rev-4 | 2026-11-01 |
| [TOOL-dScopedBuild-36 — the no-ask arm reads a checked-out fixture's index, status and bytes, and its planted red really stages a row](spec/2026-11-01-spec-TOOL-dScopedBuild-36.md) | 7 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-40 — `derive_kit_dir` never reduces a path to a directory that holds a routed entry, so a nested routed root stays out of an unrouted sibling's write set](spec/2026-11-01-spec-TOOL-dScopedBuild-40.md) | 7 | 2 | DEFERRED | rev-2 | 2026-11-01 |
| [TOOL-dScopedBuild-5 — a write gate reading derived state: the routed unit's step from the position engine and its lease's write set, never its status line](spec/2026-11-01-spec-TOOL-dScopedBuild-5.md) | 7 | 2 | DEFERRED | rev-6 | 2026-11-01 |
| [TOOL-dScopedBuild-6 — the per-pass checklist's retirement witnessed at Build: a pass whose prompt calls the lookup by its write set's paths refused before it spawns](spec/2026-11-01-spec-TOOL-dScopedBuild-6.md) | 8 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-7 — the core checks run by the executor at Build's exit: the exit's graded legs narrowed to the core set, a core-only run of its own, its result recorded](spec/2026-11-01-spec-TOOL-dScopedBuild-7.md) | 9 | 2 | DEFERRED | rev-5 | 2026-11-01 |
| [TOOL-dScopedBuild-15 — `build.acceptance` writing the seen-red record: each gate a unit adds or changes re-run on its planted red beside the unit's acceptance commands](spec/2026-11-01-spec-TOOL-dScopedBuild-15.md) | 10 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-31 — `core-result` registered as a typed record kind through the registry factory, its records bound `**Serves:** core-result`](spec/2026-11-01-spec-TOOL-dScopedBuild-31.md) | 10 | 2 | DEFERRED | rev-2 | 2026-11-01 |
| [TOOL-dScopedBuild-11 — a playbook's pieces built as units, each piece record joined to its unit's build commit by hash, and a proposal to amend the playbook filed as an ask](spec/2026-11-01-spec-TOOL-dScopedBuild-11.md) | 11 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-10 — a red-first `reproduction` before the fix of a reported bug: `--dispatch` refusing a unit that closes a bug report until a confirmed reproduction serves it](spec/2026-11-01-spec-TOOL-dScopedBuild-10.md) | 12 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-12 — `build.reuse-check`: the reuse scout over the units a unit's commits add, before the closing review](spec/2026-11-01-spec-TOOL-dScopedBuild-12.md) | 13 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-26 — `reuse_check.py` reads its two policy keys through the memory-tree adapter, a call the `.py` reader shape counts](spec/2026-11-01-spec-TOOL-dScopedBuild-26.md) | 14 | 2 | DEFERRED | rev-2 | 2026-11-01 |
| [TOOL-dScopedBuild-4 — the closing review recorded as `review.build.when` says: per build, per unit or per landing, in both modes](spec/2026-11-01-spec-TOOL-dScopedBuild-4.md) | 14 | 2 | DEFERRED | rev-5 | 2026-11-01 |
| [TOOL-dScopedBuild-13 — the closing review handed each unit's acceptance criteria and MUST seams as rows every finder answers, recorded, gating once measured](spec/2026-11-01-spec-TOOL-dScopedBuild-13.md) | 15 | 2 | DEFERRED | rev-4 | 2026-11-01 |
| [TOOL-dScopedBuild-25 — unit 4's `review.build.when` read spelled `policy.py get`, so the reader-coverage arm counts it](spec/2026-11-01-spec-TOOL-dScopedBuild-25.md) | 15 | 2 | DEFERRED | rev-3 | 2026-11-01 |
| [TOOL-dScopedBuild-35 — the round-1 spec audit's 38 minors, batched: 32 MEDIUM and 6 LOW findings, each its own scope item](spec/2026-11-01-spec-TOOL-dScopedBuild-35.md) | 16 | 2 | DEFERRED | rev-4 | 2026-11-01 |
| [TOOL-dScopedBuild-39 — the round-1 audit of units 25 to 35, its 29 minors batched: 16 MEDIUM and 13 LOW findings, each its own scope item](spec/2026-11-01-spec-TOOL-dScopedBuild-39.md) | 17 | 2 | DEFERRED | rev-4 | 2026-11-01 |
| [TOOL-dScopedBuild-41 — the round-1 audit of units 36 to 39, its 22 minors batched: 10 MEDIUM and 12 LOW findings, each its own scope item](spec/2026-11-01-spec-TOOL-dScopedBuild-41.md) | 18 | 2 | DEFERRED | rev-2 | 2026-11-01 |
| [TOOL-dScopedBuild-42 — the exit arm's rerun witness counts the staged ask rows, so a duplicated row turns it red](spec/2026-11-01-spec-TOOL-dScopedBuild-42.md) | 19 | 2 | DEFERRED | rev-2 | 2026-11-01 |
| [TOOL-dScopedBuild-43 — the round-1 audit of units 40 and 41, its 11 minors batched: 7 MEDIUM and 4 LOW findings, each its own scope item](spec/2026-11-01-spec-TOOL-dScopedBuild-43.md) | 20 | 2 | DEFERRED | rev-2 | 2026-11-01 |
<!-- /gen:build-units -->

Records: 94 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dScopedBuild-42 TOOL-dScopedBuild-43.

Ids whose spec moved past its audited revision: TOOL-dScopedBuild-1@rev-1 TOOL-dScopedBuild-10@rev-1 TOOL-dScopedBuild-11@rev-1 TOOL-dScopedBuild-12@rev-1 TOOL-dScopedBuild-13@rev-1 TOOL-dScopedBuild-14@rev-1 TOOL-dScopedBuild-15@rev-1 TOOL-dScopedBuild-2@rev-1 TOOL-dScopedBuild-25@rev-1
TOOL-dScopedBuild-26@rev-1 TOOL-dScopedBuild-27@rev-1 TOOL-dScopedBuild-28@rev-1 TOOL-dScopedBuild-29@rev-1 TOOL-dScopedBuild-3@rev-1 TOOL-dScopedBuild-30@rev-1 TOOL-dScopedBuild-31@rev-1 TOOL-dScopedBuild-32@rev-1 TOOL-dScopedBuild-34@rev-1 TOOL-dScopedBuild-35@rev-1 TOOL-dScopedBuild-36@rev-1
TOOL-dScopedBuild-37@rev-1 TOOL-dScopedBuild-38@rev-1 TOOL-dScopedBuild-39@rev-1 TOOL-dScopedBuild-4@rev-1 TOOL-dScopedBuild-40@rev-1 TOOL-dScopedBuild-41@rev-1 TOOL-dScopedBuild-5@rev-1 TOOL-dScopedBuild-6@rev-1 TOOL-dScopedBuild-7@rev-1 TOOL-dScopedBuild-8@rev-1 TOOL-dScopedBuild-9@rev-1.
<!-- /gen:build-index -->

<!-- gen:build-coverage -->

design.coverage refuse

Coverage of dScopedBuild's 15 clause(s) and 23 owned node(s), over 34 spec(s) at or after SPEC_CARRIES_CUTOFF 2026-10-21:

- carried whole: 15
- carried in parts: 0 (none)
- moved, retired or deferred: none
- uncarried: 0 (none)
- stale: 0 (none)
- ambiguous: 0 (none)
- owned nodes no spec names: none
- uncarried units: none
- specs derived from no clause: `spec/2026-11-01-spec-TOOL-dScopedBuild-25.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-26.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-27.md` (PLAY-dClosedLoop-2),
  `spec/2026-11-01-spec-TOOL-dScopedBuild-28.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-29.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-30.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-31.md` (PLAY-dClosedLoop-2),
  `spec/2026-11-01-spec-TOOL-dScopedBuild-32.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-33.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-34.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-35.md` (PLAY-dClosedLoop-2),
  `spec/2026-11-01-spec-TOOL-dScopedBuild-36.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-37.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-38.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-39.md` (PLAY-dClosedLoop-2),
  `spec/2026-11-01-spec-TOOL-dScopedBuild-40.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-41.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-42.md` (PLAY-dClosedLoop-2), `spec/2026-11-01-spec-TOOL-dScopedBuild-43.md` (PLAY-dClosedLoop-2)
- clauses the token arm cannot see: cl-dClosedLoop-0399, cl-dClosedLoop-0401, cl-dClosedLoop-0403, cl-dClosedLoop-0404, cl-dClosedLoop-0405, cl-dClosedLoop-0409, cl-dClosedLoop-0411
<!-- /gen:build-coverage -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dScopedBuild-1` | no |
| 2 | `TOOL-dScopedBuild-14`, `TOOL-dScopedBuild-32`, `TOOL-dScopedBuild-33` | no |
| 3 | `TOOL-dScopedBuild-2`, `TOOL-dScopedBuild-30`, `TOOL-dScopedBuild-37` | no |
| 4 | `TOOL-dScopedBuild-28`, `TOOL-dScopedBuild-3` | yes |
| 5 | `TOOL-dScopedBuild-34`, `TOOL-dScopedBuild-9` | no |
| 6 | `TOOL-dScopedBuild-27`, `TOOL-dScopedBuild-29`, `TOOL-dScopedBuild-38`, `TOOL-dScopedBuild-8` | no |
| 7 | `TOOL-dScopedBuild-36`, `TOOL-dScopedBuild-40`, `TOOL-dScopedBuild-5` | no |
| 8 | `TOOL-dScopedBuild-6` | no |
| 9 | `TOOL-dScopedBuild-7` | no |
| 10 | `TOOL-dScopedBuild-15`, `TOOL-dScopedBuild-31` | yes |
| 11 | `TOOL-dScopedBuild-11` | no |
| 12 | `TOOL-dScopedBuild-10` | no |
| 13 | `TOOL-dScopedBuild-12` | no |
| 14 | `TOOL-dScopedBuild-26`, `TOOL-dScopedBuild-4` | yes |
| 15 | `TOOL-dScopedBuild-13`, `TOOL-dScopedBuild-25` | no |
| 16 | `TOOL-dScopedBuild-35` | no |
| 17 | `TOOL-dScopedBuild-39` | no |
| 18 | `TOOL-dScopedBuild-41` | no |
| 19 | `TOOL-dScopedBuild-42` | no |
| 20 | `TOOL-dScopedBuild-43` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

- **Parent builds:** [dFurnishedOrders](../dFurnishedOrders/README.md), [dIndexedDesign](../dIndexedDesign/README.md), [dWellOiledMachine](../dWellOiledMachine/README.md), [dWitnessedBar](../dWitnessedBar/README.md)
- **Child builds:** [dConvergedCharter](../dConvergedCharter/README.md)
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| run state | `RUN.md` |
| the units | the units table above |
| briefs | `2026-12-04-prompt-TOOL-dScopedBuild-3-askfold-brief.md`, `2026-12-04-prompt-TOOL-dScopedBuild-3-2-spec-writer.md` and 24 more under prompts/ |
| reviews | `2026-11-01-review-TOOL-dScopedBuild-40-spec-audit-round1.md` (CLEAN WITH FIXES), `2026-11-01-review-TOOL-dScopedBuild-36-spec-audit-round1.md` (CLEAN WITH FIXES) and 2 more under reviews/ |
| deviation | `2026-11-03-build-TOOL-dScopedBuild-1-deviation-13.md`, `2026-11-01-build-TOOL-dScopedBuild-9-deviation-93.md` and 51 more under build/ |
| research | `2026-12-04-build-TOOL-dScopedBuild-1-askfold.md`, `2026-11-03-build-TOOL-dScopedBuild-1-reground-returns.md` and 7 more under build/ |
| logs | `2026-11-01-build-TOOL-dScopedBuild-1-departures-spec.md`, `2026-11-01-build-TOOL-dScopedBuild-1-agent-ledger.md` |
| open asks | `BACKLOG.md`, 0 open |
| card ref | `refs/gov/builds/dScopedBuild/card` |
<!-- /gen:build-routes -->
