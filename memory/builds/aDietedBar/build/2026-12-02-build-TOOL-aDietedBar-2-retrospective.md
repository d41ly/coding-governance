# What each prior bar speed build promised, shipped, and whether it fires today

**Serves:** research TOOL-aDietedBar-2
**Made-by:** owner
**Caused-by:** TOOL-aDietedBar-4
**Answers:** memory/builds/aDietedBar/prompts/2026-12-02-prompt-TOOL-aDietedBar-2-2-researcher.md task-sha=81897ef978b7

Returned by the `gov-researcher` spawned from
`memory/builds/aDietedBar/prompts/2026-12-02-prompt-TOOL-aDietedBar-2-2-researcher.md`, read-only, on
node `a` at `d2b98b96e`. No bar and no suite was run for it. Its figures are the researcher's own
readings of this node's run logs and are not re-derived here; the measurement record beside this
file is where a figure is measured.

Legend, the researcher's: R is this worktree, B is `memory/builds`, RG is
`tools/run-gates/run-gates.sh`, PP is `.githooks/pre-push`, CD is the git common dir.

## The pick

The mechanisms that fire on today's bar: the pool (aTimedTurnstile); the hold of 106 self-test legs and the wall (aQuenchedHarness); live ceilings (aBoundedCeiling); the host turnstile and lineage reuse (aFrugalTurnstile); the runner's spawn cuts, ceiling priors and tail retry (aSparedSpawn 3 and 4); the regen preflight (aPrimedIndex); the python memo (aMeasuredDrag-11); the profile table, chunk reporting and scoped decision (aPacedTurnstile).

## The reason

Legend: R = C:/projects/coding-governance/.claude/worktrees/pensive-babbage-5a41d8; B = R/memory/builds; RG = tools/run-gates/run-gates.sh; PP = R/.githooks/pre-push; CD = C:/projects/coding-governance/.git, the common dir. I ran no bar and no suite. The field evidence is node-local state that already existed: CD/runlog/gates.log (328 bars since 2026-11-15), CD/runlog/pushes.log, the stamps and caches under CD, and the header of a bar another process was running in this worktree (CD/worktrees/pensive-babbage-5a41d8/gate-run/20261202T015226Z-3361/header). The mechanisms that make a bar run fewer legs are the ones not firing. Guard scoping: the self-tests that carried most guards moved to the held tier and the default tier grew to 127 legs of which 117 are unguarded, so a scoped push runs nearly everything. Cache reuse: those 117 legs are keyed on the whole tree, so any change misses. Cover: it has never matched a pushed tree in the push log. Lineage reuse: it dies on every manifest edit, and the manifest went 70, 86, 126, 138, 233 legs. Kit-moved selection: nothing sets it and its records are 374 commits stale. Calibrated width, spawn pause, two slots and WSL each shipped dark behind a measurement still owed. The push log shows the effect: of the 22 FULL push bars from 11-26 to 11-30, one was green, 18 red and 3 refused; hook wall, queue wait included, ran 2,344-17,163 s for full pushes and 897-6,199 s for scoped ones over 11-22 to 11-30. Where a record and the code disagree: (1) R/memory/LIVE.md:38 calls aPacedTurnstile SPECCED and dormant, while units 1-7 are CLOSED in its generated index and their code runs on every bar; only unit 14 is SPECCED. (2) R/memory/LIVE.md:15 calls aMeasuredDrag DEFERRED, while 11 of 12 units are CLOSED and unit 11 is in the runner; only unit 2 is deferred. (3) B/aSparedSpawn/README.md:49-63 lists all 15 units OPEN, and the generated index below it says CLOSED. (4) B/aPacedTurnstile/README.md:64-67 rests the saving on guards; at 6517579 42 of 70 legs were guarded, now 10 of 127 default legs are. (5) B/aFrugalTurnstile/README.md:25 promises a covered push; the push log has none. (6) B/aPairedSlots/README.md:16-17 assumes a doc-only bar is a run of seconds; 107 default legs now run on one. (7) gate-profiles.txt:104-106 argues the wall from 13,644 s across 94 legs and RG:599 says 'all 86 legs'; the manifest holds 233. (8) B/aBatchedArm/README.md:23 sets under 20 minutes; the evidence file's shard readings are 35-74 minutes. The test the design must run for any new lever: read skipped, reused and held from gates.log and the decision from pushes.log after it lands; a count that stays at zero means the lever is dark.

## The builds, one by one

### aSweptBar

- **Promised:** 30 of 138 red legs of GATE_FULL=1 GATE_SELFTESTS=1 go green (B/aSweptBar/README.md:16,23).
- **Shipped:** Fixture and fork-idiom repairs, no conditional mechanism (RG:1770, RG:3400, RG:5875).
- **Fires when:** Always; the repairs are unconditional code.
- **Stopped by:** Any later bar-less landing. The green did not hold: 31 of 42 full=1 bars since 2026-11-15 read RED in CD/runlog/gates.log.
- **Losing test:** Look for a guard or knob that switches it on a bar run.
- **Result:** None exists, so there is no speed mechanism to fire.

### aMeteredSweep

- **Promised:** Nine reds fixed; unattended.sh --claims 66 s to 18 s (B/aMeteredSweep/build/2026-10-09-build-TOOL-aMeteredSweep-1-acceptance-ledger.md AC2). (DERIVED)
- **Shipped:** Nothing in the runner or hooks; its fork removal is in lib-unattended.sh.
- **Fires when:** The unattended driver is invoked, not on a bar.
- **Stopped by:** Not applicable to a bar run.
- **Losing test:** Grep RG, run-selftests.sh and R/.githooks for the build's id.
- **Result:** 0 hits in all of them.

### aMeteredSweep levers nobody built

- **Promised:** Lever 10 govkit selftest in shards, 3775 s to about 1000-1200 s; lever 15 second half, the canary in four shards, floor 5769 s to about 1500 s; a host-wide jobserver; a Defender exclusion called the largest single factor (B/aMeteredSweep/build/2026-10-08-build-TOOL-aMeteredSweep-1-speed-research.md, the lever table and 'Full rebuilds'). The menu's A1 to D2 became aSparedSpawn units 1 to 15 (B/aMeteredSweep/build/2026-10-09-build-TOOL-aMeteredSweep-1-research2-menu.md). (DERIVED)
- **Shipped:** None shipped.
- **Fires when:** Never; unbuilt.
- **Stopped by:** Not applicable.
- **Losing test:** Read tools/gate-legs.json for shard rows, grep tools/govkit/selftest.py for 'shard', grep RG for 'jobserver', read the backlog for the exclusion.
- **Result:** govkit selftest is one row, ceiling 11750, and selftest.py has 0 'shard' matches. run-gates canary is one row, ceiling 13200. RG has 0 'jobserver' matches. R/memory/backlog/TOOL.md:300 records zero Defender exclusions confirmed, DEFERRED. The Python runner was not recommended and not built. Lever 9 (kit gate parses once) and lever 18 (many cases per process) are undecided: check-unattended.sh has four cat-file --batch sites, and I did not trace whether the memoisation the lever names exists. (DERIVED)

### aSparedSpawn

- **Promised:** 4 to 7 h of full bar with self-tests lowered (B/aSparedSpawn/README.md:15-16). Per unit: about 3.3 ks tail retry, about 1.9 ks ordering, 2-5 ks width, 87 % of held seconds, about 25 ks reuse (menu rows A2, A3, C1, C2).
- **Shipped:** Unit 4 runner spawns (RG:122-134, RG:4408, RG:4449). Unit 3 ceiling priors and tail retry (RG:2979-2981, RG:3047-3052, RG:5177-5196, RG:4519-4523). Unit 2 calibrated width and spawn pause (RG:1121-1215, tools/run-gates/gate-profiles.txt:55-65). Unit 5 WSL held tier (tools/run-gates/run-held-wsl.sh@1376674a:3). Unit 12 held tier by moved kit (RG:3362-3390). Unit 13 cache reuse (RG:3851-3881, RG:4137-4168).
- **Fires when:** Unit 4: every bar. Unit 3: priors when the worktree has no ledger; the retry only when a first attempt's own ceiling fired and at most one other job runs. Unit 2: a valid CD/gate-host-calibration under seven days old from this boot, and a row spawnpause above 0. Unit 5: a WSL mirror and conf. Unit 12: GATE_SELFTESTS=changed. Unit 13: GATE_REUSE without GATE_FULL, or a scoped push whose ls-remote probe answered.
- **Stopped by:** Unit 2: a reboot or seven days voids the cache (RG:1192-1200). Unit 12: verdict.held reads on-demand (.governance/policy.json@bb6af538:1321-1325), so PP:2118-2120 never exports it. Unit 13: GATE_FULL (RG:3860-3867), and an unguarded leg is keyed on the whole-tree fingerprint (RG:3722-3723, RG:3768-3769).
- **Losing test:** Read the node-local state each unit needs, and the run log for reuse and held-tier counts.
- **Result:** Units 3 and 4 fire. Unit 2 does not: CD/gate-host-calibration is absent, every row declares spawnpause=0 (gate-profiles.txt:119,127,134), and the A/B that sets both is owed (B/aSparedSpawn/build/2026-10-11-build-TOOL-aSparedSpawn-2-acceptance-ledger.md AC1). Unit 5 does not: no gate-wsl.conf, held-green or held-parity under CD, and AC3, AC4, AC7 are owed. Unit 12 does not: 0 of 328 bars set selftests, all 63 records in CD/gate-selftest-last sit at 106bf6e9, 374 first-parent commits behind HEAD against a bound of 10 (RG:3366), and 43 held legs have no record. Unit 13 rarely: 14 of 328 bars reused anything, the live header reads 'reuse off', and 117 of 127 default legs are unguarded. Units 6 to 11, 14 and 15 live in suites and were not probed.

### aPairedSlots

- **Promised:** Two non-doc bars at once and the queue halves; a doc-only bar never waits (B/aPairedSlots/README.md:25-26). Its own A/B measured serial 8440 s and stopped both concurrent arms past that (README.md:50-56).
- **Shipped:** slots knob (RG:1420-1434), counting semaphore (RG:1713-1756), share rule (RG:1751, value full), docs key (RG:1704-1711).
- **Fires when:** Two slots: a profile row declares slots above 1 or GATE_TURNSTILE_SLOTS is set. Docs key: GATE_DOCS_BASE resolves and GATE_FULL is empty (RG:639-640); the hook sets it only on a scoped doc-only push (PP:2656, PP:2676).
- **Stopped by:** A FULL decision empties the docs mode. The docs key saves few legs: 13 default legs declare doc_reads and 107 of 127 have neither a guard nor doc_reads, so they run (RG:3675-3682); the doc-only bar still takes no slot and is uncapped.
- **Losing test:** Read the profile rows for a slots key and the manifest for doc_reads coverage.
- **Result:** No row carries slots, so two-slot is dark. The docs key is reachable in code; I found no field record of it firing.

### aPooledSweep

- **Promised:** 1692 s serial to 981 s pooled over nine suites; the whole population is a projection (B/aPooledSweep/README.md:53-55).
- **Shipped:** run-selftests.sh --pooled|--sweep (tools/run-gates/run-selftests.sh@c0692e02:360, :1004-1013, :1492).
- **Fires when:** Someone runs that runner with a declared mode; never on a bar.
- **Stopped by:** A row with no pooled reading refuses the run by name (tools/run-gates/run-selftests.sh@c0692e02:1525-1534). Under an agent it also needs the owner's opt-in (tools/run-gates/run-selftests.sh@c0692e02:1403).
- **Losing test:** Count rows in the pooled evidence file against the budget rows.
- **Result:** tools/run-gates/selftest-pooled-evidence.txt holds 19 rows, all unattended, all dated 2026-09-24, against 134 budget rows. (DERIVED)

### aQuenchedHarness

- **Promised:** A default bar runs no self-test leg; a wedged bar is bounded (B/aQuenchedHarness/README.md:27-28). 49 of 94 legs held 7969 s of 13644 s (README.md:17-18).
- **Shipped:** Hold predicate (RG:3605, RG:3659-3661), whole-run wall (RG:1249-1266, gate-profiles.txt:119 at 21600 s), heartbeat ticker (RG:1872).
- **Fires when:** GATE_SELFTESTS empty, and a wall above 0.
- **Stopped by:** GATE_SELFTESTS set; GATE_WALL=0; a ceiling above the wall (none: the largest is 16040).
- **Losing test:** Read a live header and the run log for held counts and wall breaches.
- **Result:** The live header reads selftests empty; gates.log reads held=106; 0 wall breaches in 328 bars. Unit 3 (no self-test reaches an adopter) is undecided: I found no citation in govkit.py and did not trace it.

### aBatchedArm

- **Promised:** A verdict in under 20 minutes, eight shard rows (B/aBatchedArm/README.md:23,27).
- **Shipped:** Declared modes, a bare run refuses (tools/run-gates/run-selftests.sh@c0692e02:1378); eight shard rows; evidence-derived bound (tools/run-gates/run-selftests.sh@c0692e02:413-418).
- **Fires when:** Only under the held tier or the self-test runner.
- **Stopped by:** The same no-reading refusal as aPooledSweep.
- **Losing test:** Count recent bars with selftests set; read the shard readings.
- **Result:** 0 of 328 recent bars set selftests. The recorded pooled readings for the shards are 2090-4460 s, and the landing ledger's direct shard re-runs were 1126-1635 s (B/aBatchedArm/build/2026-09-15-build-TOOL-aBatchedArm-5-3-landing-ledger.md:48).

### aTimedTurnstile

- **Promised:** 47 legs in 79.9 s at width 8 against 382.1 s serial (B/aTimedTurnstile/README.md:14-22).
- **Shipped:** The bounded pool (RG:41-44, RG:1222-1230).
- **Fires when:** Width above 1.
- **Stopped by:** GATE_JOBS=1, a calibration pick narrowing it (RG:1208-1212), or a memory pause above 90 %.
- **Losing test:** Read the width a live bar dispatched at.
- **Result:** The live header reads width 8. Unit 2 (guards on self-tests) is moot while the tier is held.

### aMeteredTurnstile

- **Promised:** An instrument only; it changes no scheduling (B/aMeteredTurnstile/README.md:36-40).
- **Shipped:** tools/run-gates/profile_bar.py (:1-7; reads the ledger at :452).
- **Fires when:** Invoked as a wrapper; never by a bar.
- **Stopped by:** Not applicable to a bar run.
- **Losing test:** Read the recorded-wall file for any row.
- **Result:** tools/run-gates/bar-wall-evidence.txt holds 0 data rows, so --record has never been used on this node.

### aFrugalTurnstile

- **Promised:** A push whose tree carries a full green runs no bar; after a red only failed and moved legs re-run; one bar per host (B/aFrugalTurnstile/README.md:25-28), against a 6 h landing (README.md:15).
- **Shipped:** Host turnstile (RG:1677-1742). First-parent lag of 10 (PP:1504-1511). Cover pass (PP:2506-2540, PP:2605-2613). Lineage reuse (PP:2671, RG:4217-4264). Post-merge bar (PP:2439, tools/push-main.sh@a9970088:467-503).
- **Fires when:** Turnstile: GATE_TURNSTILE not 0. Cover: the pushed tip's tree equals a recorded green's tree (PP:2529-2530). Lineage: a FULL decision for this runner, a ledger row ok, full=1, same manifest blob, head an ancestor, key equal. Post-merge: GATE_POST_MERGE declared in gate-env.sh.
- **Stopped by:** Lineage: any edit to tools/gate-legs.json, because the row's blob must equal this run's (RG:4241); and a push from a worktree with no ledger, since the ledger is per worktree git dir (RG:666-667).
- **Losing test:** Read the host beacon, the push log's decisions, the green stamp's reuse count and gate-env.sh.
- **Result:** The turnstile fires: a live beacon sat at ~/.gov/gate-turnstile/gate-bar-beacon and the header read queued 0. Cover has not fired: CD/runlog/pushes.log holds 75 full, 63 scoped and 0 covered decisions since 2026-09-21. Lineage fired at least once: CD/gate-full-green reads reused 5, stamped 2026-11-18; this worktree has no ledger. Post-merge does not fire: R/.githooks/gate-env.sh declares no GATE_POST_MERGE.

### aBoundedCeiling

- **Promised:** A hung leg is killed and RED instead of wedging; 6858 s was observed (B/aBoundedCeiling/README.md:23,31-32).
- **Shipped:** Per-leg ceiling (RG:4424-4431), liveness probe (RG:1106-1115).
- **Fires when:** timeout -k runs on the host and the row declares a ceiling.
- **Stopped by:** A host without timeout -k (INERT), or a row with no ceiling while the profile timeout is 0.
- **Losing test:** Read the live header's ceiling regime and count manifest rows with no ceiling.
- **Result:** The header reads leg_ceilings live and all 233 rows declare a ceiling. The default tier's ceilings sum to 79,908 s, and memory hygiene alone carries 12,720 s. (DERIVED)

### aTrimmedHook

- **Promised:** A one-file commit's hooks cost seconds; manifest-check's staged leg went 114 s to 8 s (B/aTrimmedHook/build/2026-10-11-build-KICK-aTrimmedHook-1-1-acceptance-ledger.md:11).
- **Shipped:** The commit-msg narrowing (R/.githooks/commit-msg:45-58), hygiene --staged (tools/memory-tree/check-memory-hygiene.sh@796e017c:325,362,1681), manifest-check (skills/session-kickoff/manifest-check.sh@128a3021:598).
- **Fires when:** On a commit.
- **Stopped by:** A tracked RUN.md naming the branch starts the driver again; a staged set that can move the index renders again.
- **Losing test:** Read whether any full run changes behaviour.
- **Result:** By its own rule no full run changes (B/aTrimmedHook/README.md:42), so it never fires on a bar.

### aNimbleMend

- **Promised:** Fast legs after each pass inside 600 s, 690 s at most (B/aNimbleMend/README.md:26).
- **Shipped:** tools/run-gates/pass-legs.sh and pass_legs.py; 28 manifest rows carry pass_leg.
- **Fires when:** The main loop calls it after a pass, as a separate runner call and not on the bar.
- **Stopped by:** pass.fast-legs off.
- **Losing test:** Read how the pass-leg run starts the runner.
- **Result:** It sets GATE_TURNSTILE=0 (tools/run-gates/pass-legs.sh@5f883026:18-19), so it runs beside a held bar and contends with it. tools/run-gates/pass-leg-evidence.txt:10 shows its window ended 2026-11-13.

### aPrimedIndex

- **Promised:** A stale generated output refuses before the first leg, not an hour in (B/aPrimedIndex/README.md:24-25).
- **Shipped:** The preflight (RG:1635-1670); the push scrub (PP:2365-2368).
- **Fires when:** Every bar.
- **Stopped by:** GATE_REGEN_CHECK=0, regen.py absent, or no kit descriptor (RG:1652-1657).
- **Losing test:** Read the conditions that skip the check.
- **Result:** None of the three skip conditions holds in this tree. What regen.py --check adds to every bar before the queue was not measured.

### aWarnedSuite

- **Promised:** No agent-started slow suite without the owner's typed opt-in (B/aWarnedSuite/README.md:19), against 6 to 8 h runs.
- **Shipped:** The hold-pass ask (RG:3534-3620, RG:3663-3669).
- **Fires when:** GATE_SELFTESTS and CLAUDECODE are both set (RG:3601); the bar then exits 77 with no stamp (RG:8-9).
- **Stopped by:** Either variable empty, or a live grant in CD/suite-grants.
- **Losing test:** Read the guard on the block.
- **Result:** On a default bar it does nothing. It is a brake, not a speed-up.

### aMeasuredDrag

- **Promised:** 15 to 25 h a week of confirmed waste removed (B/aMeasuredDrag/README.md:28). Unit 11 measured about 375 ms per resolution (B/aMeasuredDrag/build/2026-11-15-build-TOOL-aMeasuredDrag-11-1-acceptance-ledger.md AC8).
- **Shipped:** The resolved-python memo (RG:385-388, RG:3961-3970; read at tools/lib/resolve-python.sh@49bb7046:43-48).
- **Fires when:** The launcher is absolute and the leg's GOV_PYTHON and PATH match the bar's byte for byte.
- **Stopped by:** A leg that edits PATH, or a relative launcher.
- **Losing test:** Resolve the launcher on this node and read the export guard.
- **Result:** The launcher resolves to an absolute C:/Users/.../Python315/python3.exe, so the memo is exported. Units 1 and 3 to 10 are hook and driver work, not the bar.

### aPacedTurnstile

- **Promised:** 873 s full against 62 s pure-records, 'the 14x saving', through guards and a diff-scoped push (B/aPacedTurnstile/README.md:24-26,64-67).
- **Shipped:** Profile table (RG:677-684), chunk reporting (RG:4688-4705), turnstile, run record, scoped push with lag 10 (PP:1484-1511, RG:618-629).
- **Fires when:** The hook decides scoped.
- **Stopped by:** Any forcing predicate turns the decision FULL; a leg with no guard is never skipped.
- **Losing test:** Count guarded default legs and read a recent non-full bar's skip count.
- **Result:** Live, but the saving is nearly gone: 10 of 127 default legs carry a guard, and a recent non-full bar reads ran=125 skipped=1 held=106 in gates.log.
