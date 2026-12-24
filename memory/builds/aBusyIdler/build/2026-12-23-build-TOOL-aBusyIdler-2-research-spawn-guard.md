# Spawn guard timeouts: the main cause is already fixed, and one double read is left

**Serves:** research TOOL-aBusyIdler-2
**Caused-by:** TOOL-aBusyIdler-2

kind: research-return

Outcome: picked

## Pick

Candidate 1: keep each successful read once per process in tools/policy/policy-mirror.js. It is a small fix, worth about 0.16 min per unit plus fewer random refusals. It is not a large wall-time win, because the main cause is already fixed in the base.

## Reason

TRACE, one admitted Agent call at c98353bda3, exit 0, 7.2 s through dispatch.js. Times are ms from that run. dispatch.js starts two packs in order: node spawn-guard.js (6836, bound 30000), then node breaker-gate.js (140, bound 5000, starts nothing). spawn-guard.js starts 13 children, one after another. READ A, prompts.author, for rule 6: (1) git rev-parse --show-toplevel --git-common-dir in the repo, 276; (2) the same in the kit's directory, 232; (3) git --exec-path, 210; (4) Git bin/bash.exe probe, 131; (5) Git usr/bin/bash.exe probe, 74; (6) bash policy-shim.sh landed, 1648; (7) git cat-file blob <L>:.governance/policy.json, 162; (8) git cat-file --batch-check for five input ids, 190. READ B, runtime.agents-in-flight, for rule 7: (9) and (10) repeat 1 and 2, 188 and 208; (11) repeats 6, 2717; (12) and (13) repeat 7 and 8, 287 and 239. Each shim run starts git remote, grep, tr, git symbolic-ref HEAD, git config branch.<name>.remote, grep, git symbolic-ref origin/HEAD and git rev-parse origin/main. Git's own trace counted 19 git processes in all. No python starts on this path; it starts only when the mirror is stale or absent or lacks the key.

REPEATS: the landed revision, the mirror text and the input ids are each read twice, and the checkout four times. Read B was 3.6 of 6.7 s in this run and 3.9 of 18.2 s in another. When the card reads 'item — none', rule 9 adds a third policy read, actions.free (tools/hooks/scratch-guard.js@62c3412b:4000), which candidate 1 would also shorten.

THE 60 s LINE is not a child of this pack. readItemPointer reads one file and starts nothing (tools/hooks/scratch-guard.js@62c3412b:3659). The text is an old result stored in the card, written by skills/session-kickoff/manifest-check.sh@1004ec15:3523 under CARD_BOUNDARY_BOUND=60 (line 338). The lead was right, but the line that prints it is 3523, not 1452. The transcript read also starts nothing: 0.34-0.43 s on the timed run's 94 MB file.

A CHILD THAT OUTLASTS THE PACK: tools/runtime/dispatch.js@aa33f54c:176 kills only the pack's node process at 30 s. In a probe with a 2 s bound, the parent returned at 2.07 s and the grandchild ran on to its end. The call is then refused as 'failed (overran its budget)', so nothing passes. Before refusing, tools/runtime/dispatch.js@aa33f54c:296 makes a policy read of its own with no overall bound, which fits refusals arriving mostly 37-50 s after the call. The shim and most git calls have no timeout; only the three discovery calls have one, 20 s each. The one path here with 30 s children is readCard, for item-tagged handoffs, and all 145 handoffs of dFurnishedOrders carry item=-. The comment at tools/hooks/scratch-guard.js@62c3412b:1274 says 60 s where the constant is 30000.

THE TIMED RUN: 13 overruns in 207 Agent and Workflow calls, 544 s in the refused calls themselves. Waiting between a refusal and the retry is not separated from other work. The old reader explains long times only where the primary checkout's hook ran, and I could not establish which checkout's hook that session used. That branch does not change policy-mirror.js, dispatch.js or the spawn-guard budget. Its spawn-guard.js changes touch the fact grammar and the exports, not the policy reads. (PINNED 2026-12-23)

OWNERSHIP: no aCountedHours ask covers this. TOOL-aKindredCheckout-1 listed caching a policy read and speeding up the shim as out of its scope, which is a limit of that unit and not an owner ruling.

LIMITS: CPU was at 94-100% throughout, so seconds vary widely and the start counts are the firm figures. The program total of about 34 includes the shims' tools and the probes' uname, and leaves out any extra process Git's bash launcher adds. The recall probe gave no answer in two tries (timed out), so the reuse search was grep and code reading. No gate or self-test was run. The tracer files were in the session scratchpad and are removed; an early attempt to write them was refused by scratch-guard because I used relative paths, and nothing was written in the repository.

## Candidate: 1 read each fact once per call

- **row:** 1 · trace, code read, list of readPolicy callers · picked · removes 5 of the guard's 13 direct starts with no new trust
- **mechanism:** Inside policy-mirror.js, keep for the life of the process each SUCCESSFUL readCheckout(dir), readLandedRevision(top) and readMirrorAt(top, landed, kitRel). Never keep a refusal, so a refused read is retried as today. This extends the existing seam: the bash path is already kept once per process (tools/policy/policy-mirror.js@ee5ec719:149-153).
- **files:** tools/policy/policy-mirror.js (code, and the header line 'Each read spawns git and the shim'), tools/policy/README.md if it says the same, one new case in tools/policy/check_policy.py. dFurnishedOrders has not changed policy-mirror.js since its fork, so I see no conflict there.
- **losing test:** It loses if the second read in a call can lawfully differ from the first, or if any process that loads the file outlives one call.
- **result:** Survives. Both reads resolved the same revision, de682d1f. The callers found are one-shot hooks, checks and the govkit shim: tools/hooks/scratch-guard.js@62c3412b:2255,2335,3631, tools/roles/spawn-guard.js@1ffc1af5:428,699,950, tools/runtime/dispatch.js@aa33f54c:288, tools/workflows/script-views.js@acb68b56:344, tools/govkit/shims.py@25e4554d:322. Not built, so the start count after the change is derived.
- **staleness:** None across calls. Within one call, a fetch landing between the two reads is no longer seen by the second. Today such a call can be judged on two revisions; it would be judged on one.
- **before:** 13 direct starts, about 34 programs per Agent call. Guard alone: 7.3, 9.4 and 10.6 s at 94-100% CPU.
- **saving:** Direct starts 13 to 8, programs about 34 to 21. Medians: shim 1.84 + two cat-file 0.44 + two rev-parse 0.40 = 2.7 s per Agent call. The timed run made 3.7 Agent or Workflow calls per unit (median 3), so about 10 s, or 0.16 min, per unit. An avoided overrun saves about 43 s more. At the post-fix rate of 1 in 26 that is at most 6 s per unit. A Workflow call to unattended-build.js drops 2 of its 3 landed reads (by code reading, not traced). (PINNED 2026-12-23)
- **must hold:** Rules 6, 7, 8 and 9 of the spawn guard; the stale, absent and on-invalid refusals; mirror-linked-worktree, mirror-stale-*, mirror-absent-*, mirror-shim-exit-one, mirror-landed-parity, mirror-input-parity; the spawn-guard and dispatch self-tests.
- **build must run:** Preload a child_process counter and send one admitted Agent payload: exactly one 'policy-shim.sh landed' start, seen as two on the base. Then, in one process, two reads over a stale mirror and two over a refusing shim must give today's values and texts.

## Candidate: 2 batch git reads through one cat-file

- **row:** 2 · timed 5 rounds, answers correct · none · saves 0.24 s per policy read and needs a newer git
- **mechanism:** Replace readMirrorAt's two cat-file calls (tools/policy/policy-mirror.js@ee5ec719:179,193) with one 'git cat-file --batch-command' that sends one contents line and five info lines.
- **files:** tools/policy/policy-mirror.js
- **losing test:** It loses if it saves under half a second per call once candidate 1 is in.
- **result:** Loses. Median 438 ms to 200 ms, and only one pair is left after candidate 1. No use of --batch-command and no declared git floor turned up in my search of tools/.
- **staleness:** None; both forms read objects at one fixed revision.
- **saving:** 0.24 s x 3.7 = about 1 s per unit. (PINNED 2026-12-23)

## Candidate: 3 read refs or files directly

- **row:** 3 · timed 5 rounds, correct sha on this repository only · none · real saving, but it adds another copy of the remote ladder
- **mechanism:** Resolve the landed revision in JavaScript with three git calls (config, symbolic-ref, for-each-ref) and no bash. Opening ref files with fs is the stricter variant.
- **files:** tools/policy/policy-mirror.js, tools/policy/check_policy.py, and a parity row for a JavaScript ladder
- **losing test:** It loses if the saving left after candidate 1 does not pay for a further implementation of a ladder already carried in 16 files. (PINNED 2026-12-23)
- **result:** Loses for now. Shim 1838 ms plus bash discovery 415 ms, against 704 ms: 1.55 s per call, about 6 s per unit. The six ladder states of mirror-landed-parity were not run against it. The fs variant must also handle packed refs, reftable, worktree config and included config files. (PINNED 2026-12-23)
- **staleness:** None if read on every call.
- **reopen when:** Overruns continue after candidate 1. This is the next largest cut.

## Candidate: 4 run independent children at the same time

- **row:** 4 · dependency order from the trace · none · starts no fewer processes on a full CPU
- **mechanism:** Make the reader asynchronous and overlap the two rev-parse calls with bash discovery.
- **files:** policy-mirror.js and every synchronous caller
- **losing test:** It loses if the steps that depend on each other hold most of the time once candidate 1 is in.
- **result:** Loses. Discovery, then landed, then cat-file must run in order. Only the rev-parse pair can overlap, about 0.4 s at best. Every readPolicy caller is synchronous.
- **staleness:** None.

## Candidate: 5 compute a fact beforehand

- **row:** 5 · code read · none · a stored answer becomes a new thing the guard must trust
- **mechanism:** Store the landed revision or the policy values on disk, keyed by the files that decide them, as tools/hooks/annotations-read.js@67692572:200-215 does for its grammar.
- **files:** policy-mirror.js, a store under the git directory, a writer and an invalidation rule
- **losing test:** It loses if a stored value could change a verdict without the landed revision changing.
- **result:** Loses by reading. Rules 6 and 7 would take the limit and the harness revision from a writable file, while the reader refuses even the working-tree mirror (tools/policy/policy-mirror.js@ee5ec719:33). A key that misses one input, such as an included git config, gives a stale verdict.
- **staleness:** Across calls, for any input missing from the key.

## Candidate: 6 found by the trace: repair the cross-worktree stale read

- **row:** 6 · landed code, its ledger, session transcripts · none · already built, TOOL-aKindredCheckout-1, in the base
- **mechanism:** A hook run from the primary checkout over a worktree judged a fresh mirror stale and ran two extra shim reads per key.
- **losing test:** It is still open if the primary checkout's guard makes 'get' shim reads over this worktree.
- **result:** Closed. That guard now makes 13 starts, two 'landed' and no 'get', in 12.3 s at 100% CPU. Across this node's sessions on 2026-12-23, 106 of 332 Agent calls overran before it landed (21:07 UTC) and 1 of 26 after. The after sample is small and the load was not matched.
