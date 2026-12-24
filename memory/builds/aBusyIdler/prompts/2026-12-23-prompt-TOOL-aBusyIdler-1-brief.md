# Brief — aBusyIdler: an unattended build spends its time on work, not on waiting

**Serves:** research TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5 TOOL-aBusyIdler-6
**Caused-by:** TOOL-aBusyIdler-1

## The prompt

> Make unattended builds in this repository (`coding-governance`) spend their time on work instead of waiting. Units 52 and 57 of build `dFurnishedOrders` were timed from the first framing order to the last merged record on 2026-12-23; the figures are in the background. Start with `/session-kickoff`, then work this list in order. Each item is its own unit with a spec, and each must show a before and after figure.
>
> 1. Stale-spec triage. Before any spec is rewritten or any builder is launched, compare the remaining specs with the landed code once, and sort units into: nothing left to build, small edit, real build. Units with nothing left should not each cost a framing order, a spec rewrite, a dispatch, a builder, a worktree and a merge. Find out what the build method (`memory/guides/BUILD-METHOD.md` M2, M6) and the driver allow as a cheaper closing route for them, and propose the smallest rule change if none exists. Do not weaken the rule that every unit has an observed acceptance ledger.
>
> 2. Spawn guard timeouts. `tools/runtime/dispatch.js` gives the spawn-guard pack 30000 ms (`.claude/hook-packs.json`), and `tools/roles/spawn-guard.js` overran it repeatedly under load. Profile it with the item pointer and position read it reports as `rule 9 unarmed ... did not answer within 60s`, its transcript read, and its landed-revision reads (`readLandedRevision`, seen twice per call). Cut the process starts, for example by reading each fact once per call. Do not raise the budget, do not make a timeout pass, and do not drop a rule.
>
> 3. Keep-alive cost. `unattended.sh --wake` answers `FULL - claim` when the run's claim has aged, and the prompt then runs `--resume` and `--audit`. `--beat <slug>` renews the same claim with a median of 19 s. Establish whether the wake can renew by beat when only the claim is old and work is visibly in flight, leaving `--resume` and `--audit` for a real take-over or stall. Read `memory/guides/UNATTENDED-VERBS.md` on both verbs first.
>
> 4. Registration. `--dispatch` handles one unit per call and its median over 2989 recorded calls is 146 s, with 475 to 955 s on loaded days. Profile where the time goes in `verb_dispatch` (`tools/unattended/unattended.sh`), then see whether several units can be declared in one call that reads the whole-tree facts once. Every refusal it makes today must still be made for each unit.
>
> 5. Sibling merges. `tools/unattended/pass-tree.sh --merge` takes 8 to 12 minutes per unit under load. See whether sibling pass trees with disjoint write sets can be merged with one run of the hooks over the result.
>
> 6. Load on the machine. Several sessions run gates at once on 16 logical CPUs. `run-gates` already pauses on memory; see whether it should also queue heavy runs across sessions by processor load. Measure first.
>
> The timings come from `.git/runlog/driver.log` in the main checkout (`ev=end` rows, `dur_us`, `verb`, `slug`, `unit`), so use it for the before and after figures.
>
> Constraints: `dFurnishedOrders` is still running in another worktree and will change `tools/unattended/`, `tools/roles/`, `tools/workflows/` and `tools/hooks/` when it lands. Profile and write specs now, but build items that touch those files only after it has landed on main, on top of it. Do not edit that build's worktree or folder. Slow self-test suites (`*.test.sh`, `GATE_SELFTESTS=1`) run only if the owner types `slow suites:`; otherwise name them as owed. Do not stop or kill other sessions' processes. Do not merge or push to main without the owner's go.
>
> Done for the first stage: a short measured report on the six items, with a spec for each one worth building, ranked by minutes saved per unit, and the owner asked which to build.

## The brief

### Goal
Cut the waiting in an unattended build's wall time. Stage 1 measures six causes, specs each one worth building, and asks the owner which to build.

### Items
1. Triage remaining specs against landed code before any rewrite or builder, with a cheap close for a unit with nothing left [planned TOOL-aBusyIdler-1]
2. Cut the spawn guard's process starts so it answers inside its 30 s budget under load [planned TOOL-aBusyIdler-2]
3. Renew an aged claim by beat at a wake when work is visibly in flight [planned TOOL-aBusyIdler-3]
4. Declare several units in one `--dispatch` over one read of the whole-tree facts [planned TOOL-aBusyIdler-4]
5. Merge disjoint sibling pass trees under one run of the hooks [planned TOOL-aBusyIdler-5]
6. Decide by measurement whether heavy gate runs queue across sessions by processor load [planned TOOL-aBusyIdler-6]

### Acceptance
- Stage 1: a report under `build/` gives each item a measured before figure and an expected saving in minutes per unit, ranks them, and links a spec for each one worth building.
- Each later unit shows an after figure from the same instrument, and its own spec states its acceptance.

### Gates
The memory-hygiene check over the staged records for stage 1. Each unit's spec names its own legs. Slow self-test suites are owed until the owner types `slow suites:`.

### Non-goals
- Product code in stage 1.
- Raising a hook budget, letting a timeout pass, dropping a rule or a refusal, or weakening the acceptance ledger.
- Any edit to the worktree or folder of `dFurnishedOrders`.
- Stopping another session's processes.

### Limitations
- The request came from the coordinating session. Its background figures are claims this build re-measures where the log allows.
- Items touching `tools/unattended/`, `tools/roles/`, `tools/workflows/` or `tools/hooks/` build after `dFurnishedOrders` lands on main, on top of it.
- No merge or push to main without the owner's go.
- `dFurnishedOrders` forked at `5a2644f0e3`, before `aCountedHours` merged to local main, so every figure of the request times older code. This build measures local main at `c98353bda3`, which is not on `origin/main` yet.

### Reuse
`aCountedHours` studied the same waits: its units 27, 30, 36, 37 and 39 and its asks 5 to 9 and 16 bear on items 1, 3, 4 and 5. Each item states what that build leaves. The seam per item is named by its spec.

## Drawn from the session

> Measured on 2026-12-23 over units 52 and 57 of `dFurnishedOrders`, local time 15:34 to 21:13, 5 h 39 min in all. Agents were working for about 1 h 56 min of it (framer 2 min, spec writer 74 min, the two builders side by side 40 min). About 2 h 06 min passed between an order being ready and the spawn guard letting its agent start: 57 min for the framer, partly overlapping unit 51's merge and records, and 68 min for the spec writer. Seven sends were blocked by the guard's 30 s budget. Unit 57 changed no product code. In the next batch the spec writers found three of five units (53, 54, 56) with nothing left to build.
>
> In the same window the driver spent 51 min on 11 `--resume` calls, 49.5 min on 9 `--audit` calls, 28 min on 24 `--liveness` calls, 21 min on 3 `--dispatch` calls and 14 min on 17 `--wake` calls. Those ran mostly in the background, so they are load rather than elapsed time. One of the three dispatches (201 s) was a repeat caused by the main loop leaving out a declared file.
>
> Machine: 100% CPU, 58 to 71% of it kernel time, a processor queue of 22 to 35 on 16 logical CPUs, and at least 316 new processes in 10 s, mostly `bash.exe` and `git.exe`. A `git rev-parse` took 0.29 s and a bash loop of ten `/usr/bin/true` calls 1.98 s, so cost follows the number of processes started. The spawn guard answered in 2 s at a quiet moment and in 10 to 27 s under load when timed alone.
>
> The specs of these units were written on 2026-10-27, and the code moved under them while earlier units of the same build landed. That is why they needed rewriting before a builder could use them.
— agent, the coordinating session's opening message

## Owner confirmation

Asked: Which units should be built?
Answer: all units

Read as units 1, 4 and 2, the three left on the roster, with the defaults the same message named: unit 4 takes option (b) of its F1, and no spec audit is declared. Unit 2 keeps its place after TOOL-aSharedAnswer-1, option (a) of its F1. The answer gives no go for a merge or a push to main.
