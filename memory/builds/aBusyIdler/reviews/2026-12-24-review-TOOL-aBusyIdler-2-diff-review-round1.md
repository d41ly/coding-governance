**Serves:** diff-review TOOL-aBusyIdler-2
**Caused-by:** TOOL-aBusyIdler-2

# Diff review, round 1: TOOL-aBusyIdler-2, the policy reader keeps each successful read for the life of its process

*Node `a`, 2026-12-24. Tier-2, through `tier2-review.js`. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Subject: one commit, `c5816212eb`, already merged into local main and waiting for a push.*

**Range reviewed: `a5ec060d9da8dbe83769a2e4748d48395639d9ee...c5816212eb2591bf330c59fa0a12b30631c8d047`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

**No item should stop the push.**
There is one item, M1, graded MEDIUM. It has no BLOCKER or HIGH beside it.
M1 is a gap in a test. The shipped reader is correct on the point M1 covers, and the test can follow after the push.
No finding of a weaker policy read, or of an answer given for another repository or worktree, was confirmed.

## Review shape

Intensity full, raw 4, confirmed 2, refuted 2, merged 0, unverified 0 (0 uncertain), precision 0.50.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| correctness | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 1 item (0 blocker, 0 high, 1 medium, 0 low).
Adjudicated tally by raw confirmed finding: 2 (0 blocker, 0 high, 2 medium, 0 low).
The tallies differ because findings 3 and 4 describe one defect and form one item, M1.
Both findings keep their binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Verdicts: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 2 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with NO usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: 1 spec document, read beside the range's commit messages.
- Checklist: 36 items for this diff, each given to one lens (security 8, correctness 7, seams 7, verification 7, intent 7).

## MEDIUM

### M1. No committed test notices if an absent mirror starts being kept

Findings 3 and 4. Does not stop the push.

**Where:**

- `tools/policy/policy-mirror.js@c5816212:219`, the untested term.
- `tools/policy/check_policy.py@c5816212:3425`, the one failure the test plants.
- `tools/policy/check_policy.py@c5816212:3441`, the only `readPolicy` call over the clone.

**What is wrong.** The reader keeps a mirror read only when its `whole` field is true:

```js
whole: !!doc && ids.status === 0
```

The two halves guard against different failures. `ids.status === 0` rejects a failed read of the blob ids. `!!doc` rejects a mirror that is absent, does not parse, or could not be read.
The fixture case `mirror-landed-once` tests only the first half. It makes the first blob-id read fail over a repository whose mirror parses.
The only absent mirror in the case belongs to the clone. The clone is read by one `readPolicy` call, and its `cat-file` starts are not counted, so keeping its mirror would not show.
The other mirror cases the skeptics found run the command line, which reads one key per process, so they cannot see a kept value either.

Spec S2 says that an absent or unparsed mirror is not kept, observed by AC2 and AC3. AC3's case does not reach it. AC2's probe does, but the spec keeps that probe in the scratchpad, uncommitted.
The docstring and spec section 4 name two situations the case leaves out: a landing during the process, and a checkout read that fails once. Neither names this one.

**Evidence.** One skeptic compiled the reader and a mutant with `whole: ids.status === 0` in memory, with git `cat-file` and the shim stubbed, and read three keys in one process. The table gives the starts of `cat-file blob` and `cat-file --batch-check`:

| Planted failure | Shipped reader | Mutant |
|---|---|---|
| first blob-id read exits 128, as the case does | 2 and 2 | 2 and 2, same reasons |
| first `cat-file blob` exits 128 | 2 and 2, recovers | 1 and 1, `mirror absent` for all three keys |
| mirror always absent | 3 and 3 | 1 and 1 |

The other skeptic reached the same conclusion by reading the source. Neither ran the fixture case itself against the mutant.

**Consequence.** A later edit could drop `!!doc` and the case would stay green. One passing failure of `git cat-file blob` would then be kept as `mirror absent` for the rest of that process.
Under `policy-file.on-invalid = refuse`, every later read in the process would refuse. Under `last-valid`, every later read would start the shim again.
Both outcomes fail closed or read the landed policy, so no weaker policy is read. That contains the effect and holds the grade at MEDIUM.

**Fix** (both proposals judged sound; they are one change). In `mirror-landed-once`:

1. Extend `countRead` so it also counts the clone's `cat-file` starts, apart from the repository's.
2. Read a second key over the clone after `other`.
3. Assert that `cat-file blob` and `cat-file --batch-check` each start twice over the clone.

The clone's id read succeeds even with no mirror, so `!!doc` alone keeps those counts at two. The clone's `landed` count stays at two, because its second lookup is kept.
Before accepting the change, see the new lines WRONG on a copy of the reader with `whole: ids.status === 0`, where each count is one.
Until it lands, add "a mirror read that fails" to what the docstring and spec section 4 say is not staged.

**Left-shift gate.** The new assertions run in the existing `policy fixtures` leg, so no new leg is needed.
The wider class has no machine gate. It is the checklist entry `filter-term-no-fixture-reaches`: for each term of a condition, name the input that only that term rejects, and find the test that supplies it.

**Disposition:** `class:filter-term-no-fixture-reaches`, for findings 3 and 4.

## Unverified

None.

## Twins

No refuted finding is a twin of M1.
Refuted finding 1 is about a list value shared between reads. Refuted finding 2 is about the search for a bash, which keeps its failure in code this diff did not change. M1 is about a missing test of the mirror read.

review-shape kind=diff-review round=1 intensity=full at=synth raw=4 confirmed=2 refuted=2 merged=0 unverified=0 blocker=0 high=0 medium=2 low=0 agents=10 out-tokens=116371 trigger=opt-in shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/policy/policy-mirror.js@3ae3e3de:263 | low | low | refuted | Not reachable, and covered by the unit's stated design. The facts cited are accurate. tools/policy/policy-mirror.js@3ae3e3de:263 returns hit.value by reference from the kept document. tools/runtime/dispatch.js@aa33f54c:370 reads runtime.attended-allowance, whose landed value is []. So the spec sentence 'Each key these callers read holds a string or a number' is wrong, since the spec names dispatch.js among those callers. None of this is a defect of this diff. (1) No caller mutates a returned value: I listed every readPolicy call under tools/ (scratch-guard, annotations-read, spawn-guard, act-binding, dispatch, script-views). The one list among the keys they name is attended-allowance. resolvePermission reads it once per PermissionRequest, only calls .some on it, and the process then exits. The finder also concedes that no wrong answer is reachable. (2) The spec's next sentence already discloses the hazard: 'A later caller that changes a list in place would change it for the rest of its own process.' The aliasing is therefore a stated trade-off, and what remains is a hypothetical future caller. (3) The wrong sentence is pre-existing: it is at line 114 of the spec at base a5ec060d, and this diff changes only the spec's status line and one records-table row. It should not stop the push. Fix: copying the list at line 263 would cure the aliasing for every key, because every list-valued key in the landed mirror holds only strings and none holds an object, and all reads of the kept document go through that line. | sound | - | - |
| 2 | correctness | tools/policy/policy-mirror.js@3ae3e3de:39 | low | - | refuted | PRE-EXISTING. The behaviour described is real, but this diff neither introduced it nor made it reachable. I loaded policy-mirror.js from both git revisions in memory, failed every `-c` bash probe during the first readPolicy('prompts.author') only, then let the probes through. The base a5ec060d9d refuses reads 1, 2 and 3 with the same `no bash can see` text, and so does c5816212. The only difference is that reads 2 and 3 start 2 git children at the base and 0 at the head. The cause, `if (BASH === undefined) BASH = scanBash(...).found \|\| null`, is line 153 at the base and line 155 at the head, unchanged. The wording is not a new defect either. The base header (line 16) already said of the landed read's refusal that it 'is not kept: the next read asks again', and the base README (line 445) already said 'a refusal is not kept'. This no-bash refusal is raised inside that same landed read, so the base text was already wrong for the same case. The diff restated that promise for all three reads. Both versions also say separately that the bash is found once per process. The outcome fails closed and is no reason to stop the push. Fix: with `if (!BASH)` applied to the head source in memory, read 1 refused, and reads 2 and 3 answered `prompt-writer`. resolveBash is the only place in this file that keeps a failure, so the fix covers the class here. | sound | - | - |
| 3 | verification | tools/policy/check_policy.py@6273e881:3425 | medium | medium | confirmed | The gap is real and this diff introduced it along with `whole`. It should not stop the push: the shipped line is correct. I compiled the c5816212 reader and a mutant with `whole: ids.status === 0` in memory, with git cat-file and the shim stubbed, and read three keys in one process. With the first id read answered 128, which is the only git failure `mirror-landed-once` plants, both gave blob 2, ids 2 and the same reasons, so the case cannot tell them apart. With the first `cat-file blob` answered 128, the built reader gave blob 2, ids 2 and recovered from absent to stale. The mutant gave blob 1, ids 1 and answered `mirror absent` for all three keys. With the mirror always absent the counts were 3/3 against 1/1. In the case itself, the clone (the only absent mirror) gets one readPolicy call, and countRead returns before counting any cat-file whose top is not the repository. The `mirror-absent-refuse` case runs one CLI process per key, so it cannot see a kept value. A grep of the hooks, roles, runtime, workflows and lib suites for policy-mirror, cat-file and batch-check showed copies or stubs of the reader and no count of its mirror reads. The spec's 'no mirror' row belongs to AC2's scratchpad probe, which is not committed. The docstring names only a landing during the process and a checkout read that fails once as not staged. A regression would fail closed or fall back to the reader, so the effect is contained. Fix: two reads over the clone with its cat-file starts counted give 2/2 on the built reader and 1/1 on the mutant, so the assertion separates them. The clone's `landed` count stays at 2 because its second answer is kept. | sound | - | class:filter-term-no-fixture-reaches |
| 4 | intent | tools/policy/check_policy.py@6273e881:3441 | medium | medium | confirmed | Judged from source at c5816212; no suite or mutated reader was run. readMirrorAt returns `whole: !!doc && ids.status === 0`, and readPolicy passes `(r) => r.whole` as checkKept. In `mirror-landed-once`, the three keys over the repository read a stale mirror that parses, since `set_landed(..., 3, True)` rendered it, so `doc` is truthy on each read. Only the planted exit 128 on the first id read makes `whole` false there. The clone sits at the earlier L, rendered with False, so its mirror is absent, and it gets exactly one readPolicy call (`other`). countRead also returns before counting any cat-file outside the repository's top. With `whole` reduced to `ids.status === 0`, every asserted count and reason would therefore stay the same. The other mirror cases I found start the CLI, which reads one key per process, so they cannot see a kept absent mirror. Spec S2 names an absent or unparsed mirror and cites AC2 and AC3, but AC3's case does not reach it. AC2's probe does (`no mirror`), and the spec says that file is not committed. The docstring and section 4 name two omissions, a landing during the process and a checkout read that fails once, and not this one. The term and the extended case are both new in this diff. The shipped reader is correct and a regression would refuse or fall back to the landed read, so the effect is contained. This does not stop the push. The fix is sound: `--batch-check` exits 0 over missing paths, so the clone's id read succeeds and only `!!doc` keeps its mirror from being kept. A second key over the clone then gives two `cat-file blob` starts, against one under the mutation. The counter must be extended to the clone's top, as the fix says. The clone's `landed` count stays at two because its second lookup is kept. The same term covers an unparsed mirror. | sound | filter-term-no-fixture-reaches | class:filter-term-no-fixture-reaches |
