# Brief — aLoweredFloor: levers 1 to 5 of the merge-bar redesign plan

**Serves:** research TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6
**Caused-by:** TOOL-aLoweredFloor-3

## The prompt

> Build levers 1 to 5 of the merge-bar redesign plan as one governed build.

> 1. **`govkit acceptance matrix` off the push floor.** Build the alternative the `two-leg-speed-design` session recommends in its design record; do NOT build the plan's hold/re-tier variant.
> 2. **History legs graded cheaply at the push** (`routed commits name a specced unit`, with `pass-order history` and `brief-recorded` where the mechanism is shared). Same rule: build from the design session's record, same outcome at the push; do NOT move whole-history grading off the push.
> 3. **Input-keyed verdict reuse** for legs with a declared read set, with the invalidation rule of plan section 3.2. Extend the existing cache and reuse seams in `tools/run-gates/run-gates.sh` rather than adding a second cache.
> 4. **`leak shapes` and `spawn budget`.** Diagnose first, by probe. Then fix at the cause so each passes inside the pool and under an agent with the same check. Demoting either to the held tier is a coverage move: propose it to the owner if no fix exists, do not do it.
> 5. **Skip a leg whose `scope_of` parent runs in the same full bar.** Only for a child PROVEN a strict subset of its parent. Prove each pair by test before it skips, and leave unproven pairs running.

> "Same end outcome": for every input a leg grades today the changed bar returns the same verdict and the same failing rows at the same tier. A hold, guard, skip, exemption, waiver, baseline or registry growth, raised ceiling or budget, or loosened assertion is not that, and needs the owner's explicit approval, asked with the evidence.

> "Fires": a speed mechanism counts only when a real bar run shows it acting, read from the run's own output, never from the code.

The task came from the session that started this one, on the owner's behalf; the passages are excerpts of it, each quoted whole.

## The brief

### Goal
The push-shaped merge bar stops being bound by `govkit acceptance matrix` and the history legs, reuses a verdict whose declared inputs did not move, passes `leak shapes` and `spawn budget` in the pool under an agent, and skips a proven-subset child on a full bar, with every leg returning the verdict and failing rows it returns today.

### Items
1. Unit 1, TOOL-aLoweredFloor-1, Tier-2: `govkit acceptance matrix` off the push floor, built from the design session's record under `tools/govkit/`.
2. Unit 2, TOOL-aLoweredFloor-2, Tier-2: `routed commits name a specced unit` graded cheaply at the push with its whole-history verdict kept, and `pass-order history` and `brief-recorded` where the mechanism is shared; `tools/memory-tree/routed_commits.py`, `tools/unattended/check-pass-order.sh`.
3. Unit 3, TOOL-aLoweredFloor-3, Tier-2: a leg's verdict keyed on its manifest row, the blobs of its entry point and that entry point's imports, and the blobs of its declared read set; invalid when any of those move and never because another leg's row moved; a leg reading history, the base, the remote or the clock is keyed on that too or not cached. It extends the cache and reuse modes of `tools/run-gates/run-gates.sh` and the descriptors' `reads` key.
4. Unit 4, TOOL-aLoweredFloor-4, Tier-2: `leak shapes` passes beside its pool neighbours, fixed at the cause the probe names; `tools/process-monitor/leak_shapes.py`.
5. Unit 5, TOOL-aLoweredFloor-5, Tier-2: `spawn budget` counts the forks of its `check-unattended` row under an agent with no slow-suite grant, with the same ceiling and the same check; `tools/gate-lint/fork-count.sh` and the row it measures.
6. Unit 6, TOOL-aLoweredFloor-6, Tier-2: a full bar skips a `scope_of` child whose parent runs in that bar, only for a pair a test proves a strict subset; an unproven pair keeps running.
7. Each spec names its measured before-figure, citing a row of aDietedBar's leg table or a run taken here, and the after-figure it expects.
8. Each spec states what its check does not check.

### Acceptance
- Per unit, an equivalence test ships: old and new behaviour over the same inputs, planted violations included, verdict rows compared, and a planted violation still red through every new path (cache hit, shard, skip). Each new gate or arm is seen red on its failing case.
- For anything cached or skipped: a test that a change to each declared input invalidates it, and a test that an undeclared input the leg reads is detected or impossible.
- Each leg is run alone before and after, both outputs kept in the unit's acceptance record.
- One push-shaped bar at the branch tip, by `python tools/run-gates/profile_bar.py`, shows no leg red that this build touched or added, each mechanism firing with its counts, and the wall, longest leg and regime beside aDietedBar's baseline.

### Gates
The merge bar once at the close, push-shaped with the self-tests held. The pass legs after each unit commit. The self-test of each kit a unit edits, on the owner's typed opt-in only and otherwise reported owed.

### Non-goals
- Levers 6, 7 and 8 of the plan and its target walls.
- Any hold, re-tier, demotion, guard, exemption, waiver, registry growth, raised ceiling or loosened assertion.
- Whole-history grading leaving the push.
- The seven inherited reds that await owner decisions, except where a unit closes one at its cause.
- Any charter, practice or template change; `memory/builds/aDietedBar/`; merging to or pushing `main`.

### Limitations
- No bar, pass leg or suite runs while another bar holds the node.
- Units 1 and 2 are not built here: the design session built both on `branch/two-leg-speed-design-d51d7c` as TOOL-aHonedLegs-3 and TOOL-aHonedLegs-4, on the owner's instruction quoted in that build's brief.
- A build that edits `tools/run-gates/run-gates.sh` reads every red OWN under attribution, so its landing is the owner's.

### Reuse
- The runner's cache and its `env`, `push` and `lineage` reuse modes in `tools/run-gates/run-gates.sh`; the `reads`, `doc_reads` and `scope_of` keys rendered by `tools/run-gates/leg_factory.py`; `tools/run-gates/profile_bar.py`; `GATE_PUSH_BASE`.
- Prior records: TOOL-aFrugalTurnstile-4, TOOL-aSparedSpawn-32, TOOL-aSparedSpawn-33, TOOL-dQuietDisk-18, TOOL-dWitnessedBar-11, TOOL-aDietedBar-1, TOOL-aDietedBar-2.
- Recall terms used: GATE_REUSE lineage reuse reads doc_reads scope_of guard gate-legs leg_factory verdict cache fingerprint.

## Drawn from the session

> Start the top five levers build. Execute all 5 suggestions you surfaced in this plan.
— owner, in the measurement session, as relayed in the task

> `leak shapes (every leftover ends within its bound)` passed alone once and failed inside the pool in three bars, each time with `the broken copy spares [pids]` in cases `sibling-session`, `owner-alive`, `reused-owner-pid`; `spawn budget (forks per hot entrypoint)` reads 0 forks for its `check-unattended` row because `tools/unattended/check-unattended.sh@056624de:114` calls `check_suite_grant`, which exits 77 under an agent with no slow-suite grant.
— agent, the task's measured facts, to be re-verified before a spec relies on them

> Diagnose first, by probe: which neighbour or shared resource makes `leak shapes` fail in the pool, and whether `spawn budget` goes green once its measured entry point is not refused.
— owner's task, lever 4

> In `run_case` of `tools/process-monitor/leak_shapes.py` the healthy dry run is read through `read_until` and settles, while the broken copy's `scan_dry_run` is read once before `the broken copy spares` is raised; the three red cases are the ones whose protected processes come from a tethered `run_call` on a live owner. Read at 33ca56dfd, not yet probed: another bar held the node, so no run was taken.
— agent, a code reading at kickoff, a lead and not a diagnosis

> The plan verified one of three `scope_of` pairs: `memory hygiene (the pass checks)` runs its parent's argv with `--only 9,21,23`. `positional (the citation check alone)` under `tags (the resolver's checks)` and `spec tokens (the pass's own spec)` under `spec tokens (a spec's own names resolve)` are declared and not verified.
— agent, from aDietedBar's plan section 3.3

> A runtime probe that needs the bar, a pass leg or a suite is the main loop's to run, once no other bar holds the node: a spec names the probe, the observation that decides it and what a negative looks like, as a FACT-QUESTION.
— agent, the node-load constraint of the task

## Owner confirmation

Asked: Go on aLoweredFloor, and declare a spec audit for it?
Answer: Go, no audit
