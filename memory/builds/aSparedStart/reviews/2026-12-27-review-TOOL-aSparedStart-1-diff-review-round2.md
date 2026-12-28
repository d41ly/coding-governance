**Serves:** diff-review TOOL-aSparedStart-1 TOOL-aSparedStart-2 TOOL-aSparedStart-3
**Caused-by:** TOOL-aSparedStart-1

# aSparedStart: Tier-2 closing diff review, round 2

Tier-2 · 2026-12-27 · adversarial fan: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The subject is the repairs of round 1 alone. Round 1's report is `memory/builds/aSparedStart/reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md`. Every line ref in the item is pinned to its blob at the reviewed sha `9d68ba7d`.

**Reviewed range:** `4dfefff24f462e01f3fde0de06c2175c1a73d37e...9d68ba7d95cd60392f129711bca52c5cf5015359`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. All five lenses found the same defect, so five confirmed findings make one item, a MEDIUM.

The defect is in the repair of round 1's M1. That repair removes the kept file when a call's own answer was not kept, and it does not check whose item the file holds. The cost is a repeated policy read or a lost hold. No wrong value is served.

No finding was confirmed against the repairs of round 1's H1, M2, M3, M4 and L1.

The defect was established by reading the code. No finder or skeptic ran the interleaving: a guard refused the scratch reproductions that were tried. This synthesis read the function and its suite at the reviewed sha, and ran no gate. The caller stated that the held suites were not run whole.

## Review shape

Intensity full, raw 5, confirmed 5, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 1 item, 0 BLOCKER, 0 HIGH, 1 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 5 findings, 0 blocker, 0 high, 5 medium (ids 1, 2, 3, 4, 5), 0 low.
Every finding keeps its binding grade.
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: no spec was supplied; `context` was the caller's statement.
- Checklist: 53 items acquired by the harness from `--for-diff 4dfefff24f462e01f3fde0de06c2175c1a73d37e..9d68ba7d95cd60392f129711bca52c5cf5015359`, each assigned to exactly one of 5 lenses: security 11, correctness 11, seams 11, verification 10, intent 10.
- By design: none supplied; no caller byDesign and a block of 0.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 53 class slugs were handed, and 260 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch died, and no finding is outstanding.

## Items

### M1 (MEDIUM, findings 1, 2, 3, 4, 5): a call whose answer was not kept deletes the kept file even when another call wrote it

**Where:**

- `tools/hooks/annotations-read.js@ecddc9b6:327`: the removal, `if (!written) fs.rmSync(file, { force: true })`.
- `tools/hooks/annotations-read.js@ecddc9b6:304`: the file's name, made from the worktree and the environment variables only.
- `tools/hooks/annotations-read.js@ecddc9b6:317`: the write of the started item. Line 325 checks the key again and writes the answer.
- `tools/hooks/annotations-read.test.sh@adb7dd9f:213`: the suite's `NOT CHECKED HERE` line.

**What is wrong:** `readGrammar` writes a started item, reads the policy, then stores the answer in the same file. Where the answer was not stored, line 327 removes the file, so that a finished read leaves no hold. It never looks at what the file holds by then. Two calls in one worktree and environment share the file, because the refs, HEAD and the config are in the item's key and not in the file's name.

One interleaving that reaches it:

1. Call A writes its started item under key K1 and reads the policy.
2. A fetch or a commit moves a held ref or HEAD.
3. Call B derives key K2, so A's item does not hold it. B writes its own started item, and later its answer, to the same file.
4. A finishes and finds its key moved, so `written` stays false. Line 327 deletes B's item.

Two other exits of A reach the same line: its `git config` listing or key derivation fails, or its rename fails. There B's item can be lost with no ref moved, where both calls began with nothing kept.

Before this range, a moved key, an empty key and a failed write all left the file alone. The repair introduced the deletion.

**Consequence:** if B had finished, its sound answer is lost and the next call pays for a full policy read again. If B is still reading, its hold is lost: a third call starts a second read beside it, and if B is then killed, the next call pays the full budget again. That repeat is what the started item exists to prevent. The effect is limited to time, and to notes lost when a read runs past its budget. It ends at the next kept answer.

No check shows it. The M1 arms fail only the config listing, and no policy stub moves a ref during its read. The `NOT CHECKED HERE` line names two calls at once and does not name a key that moves during the read. The `Gated by` section of `memory/gotchas/started-mark-outlives-a-finished-run.md@506fcc43:42` names the failed rename as the only exit with no arm.

**Fix (judged SOUND by a skeptic for each of the five findings; the proposals agree):** remove the file only while it still holds this call's own started item.

1. Build the started item as an object that is in scope at line 327, and add a random nonce or `process.pid` to it, so that two calls in one millisecond differ.
2. Before `rmSync`, inside the existing `try`, read the file again and remove it only where its text equals that object as `writeGrammarItem` serialises it. Where the started item was never written, nothing matches and nothing is removed.
3. Change the function's comment, which now says without a condition that a sound value that cannot be kept removes the item.

The reader ignores an extra field, since it looks only at `files`, `key`, `local`, `value` and `started`. Round 1's M1 stays closed, because the call's own item still goes on all three exits. A very small window remains between the second read and the removal, and it costs one policy read.

The arms, in the cut-off stage of `tools/hooks/annotations-read.test.sh`, use a new `CUT_END` mode whose policy stub moves `refs/heads/main` during the read and then returns a sound value:

- **Another call's item survives.** The stub also writes another call's item into the kept file, or runs the hook once more to completion. Assert that this item is still there afterwards. It must be red over `9d68ba7d`.
- **The call's own item goes.** Without that second writer, assert that no started item is left. It must be red with the removal dropped for a moved key. A count of the next call's policy reads shows nothing here, because the moved key makes that call read the policy anyway.

**Left-shift:** both arms, in the `annotations-read self-test` leg. The class is `destructive-step-before-its-precondition`. Its entry already records a kill aimed at a pid that was never checked to be the run's own process, and here a removal is aimed at a file name in the same way. Add the instance to that entry. Also correct `started-mark-outlives-a-finished-run`: its fix says to clear the mark where the result was not stored, and it should say to clear only the run's own mark. Its `Gated by` section should name the moved key once the arms exist.

review-shape kind=diff-review round=2 intensity=full at=synth raw=5 confirmed=5 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=5 low=0 agents=11 out-tokens=45141 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/hooks/annotations-read.js@ecddc9b6:327 | medium | medium | confirmed | Confirmed by reading the code. I did not reproduce the race: a guard refused my fixture script for it, and I did not retry. readGrammar (annotations-read.js 300-329) ends with `if (!written) fs.rmSync(file, { force: true })`. It does not re-read the file or check whose item it holds. The file name hashes only the toplevel and readGrammarVars(), so parallel calls of one session share one file. `written` is false on a moved key, a failed rename, a failed config listing or a throwing derivation. If the held ref or HEAD moves while A reads the policy, B's key differs from A's started item. B therefore misses A's hold, writes its own started item and then its value. A then finds its key moved and deletes whichever B item is there. The base has no rmSync of the kept file: on a moved key or failed write it left the file alone, so this diff introduced the defect. It is not covered by the decided points. The suite header names 'two calls at once' as unchecked, and the unit's spec cites calls removing each other's items as a reason against removal after a refused read. The pushed value stays correct and the loss is one repeated read, or a lost hold if B is then killed, so the effect is contained. The fix is sound: an owner check with a nonce still clears this call's own item, so round 1's M1 stays closed, and it spares any item another call wrote. Skipping removal where the first write failed is right, because this call then owns nothing there. A very short gap between the re-read and the rmSync remains, against the present window of a whole policy read. The proposed arm moves the key during the read, so the present line 327 would delete the planted item and the arm would be red. | sound | - | class:destructive-step-before-its-precondition |
| 2 | correctness | tools/hooks/annotations-read.js@ecddc9b6:327 | medium | medium | confirmed | Judged by reading tools/hooks/annotations-read.js at 9d68ba7d and its diff from the base; I did not reproduce it at runtime. The file id hashes only the toplevel and readGrammarVars(), so two calls in one worktree and environment share one file whatever their keys are. Call A writes its started item under K1 and then runs its git config and policy reads. If a landed ref moves in that window (a fetch, for example), call B derives K2. A's item does not match K2, so B replaces it with its own started item and later its finished value. A then re-derives a key other than K1, so `written` stays false, and `fs.rmSync(file, { force: true })` runs without reading what the file now holds. That deletes B's sound answer or its live hold. The same line is reached when config listing or key derivation failed (key '') and when the rename failed. At the base, a moved key or empty key wrote nothing and removed nothing, so this diff introduced the deletion. The test header lists two calls at once as not checked. This is not one of the decided items; the brief names this state as the one that matters most. The effect is contained: later calls repeat a policy read or lose the hold, and no wrong value is served. The fix is sound: deleting only when the content equals this run's own uniquely tokened started item covers all three routes (moved key, no key, failed write), and an extra field does not disturb the reader, which checks only files, key, local, value and started. A very small gap between the compare and the delete remains, and its cost is one repeated read. | sound | - | class:destructive-step-before-its-precondition |
| 3 | seams | tools/hooks/annotations-read.js@ecddc9b6:327 | medium | medium | confirmed | Established by reading the code at 9d68ba7d and the base diff; the interleaving was not run. In readGrammar, `if (!written) fs.rmSync(file, { force: true })` compares nothing with the file's content. The file name depends only on the toplevel and readGrammarVars, so two calls in one worktree and environment share it. Interleaving 1 is reachable: A writes its started item under K1, then the landed ref or HEAD moves. B derives K2, misses on A's item, and writes its own started item and then its sound answer. A's final deriveGrammarKey no longer equals its earlier key, so `written` is false and A removes B's item. If B is still reading, its live started item goes instead. Interleaving 2 also follows from the code, since writeGrammarItem returns false on a failed rename and a failed readConfigFiles gives key ''. At the base both exits left the file alone: it returned early on `!key`, skipped the write on a moved key, and had no rmSync. So this diff introduced the defect. The test file lists 'two calls at once' under NOT CHECKED HERE. The effect is contained: one more policy read, or a second read beside a live one, and no wrong value is served. Fix: the content comparison restricts the only rmSync of the kept file to this call's own item, which cures the class of removing another call's item. It still removes the call's own started item in the moved-key, failed-listing and failed-write cases, so the round 1 repair holds. An extra nonce field is ignored by the reader, which checks only key, files, local, value and started. An absent file throws inside the existing try. The object must be declared outside the first try so that it is in scope. The remaining read-to-remove window is stated in the finding and costs one read. | sound | - | class:destructive-step-before-its-precondition |
| 4 | verification | tools/hooks/annotations-read.js@ecddc9b6:327 | medium | medium | confirmed | Read tools/hooks/annotations-read.js@ecddc9b6:303-329 at head. Line 325 short-circuits to written=false when the re-derived key differs. Line 327 then runs rmSync on the file with no check of whose item it holds. The file id hashes only the toplevel and readGrammarVars, so two calls in one worktree and environment share the file. If a ref or HEAD moves while A reads the policy, B misses on A's K0 started item (line 310) and writes its own started item or answer under K1, and A then deletes it. At the base, the moved-key exit did not touch the file, so this diff introduces the deletion. The effect is contained: an extra policy read, or a lost hold, and the state recovers. The coverage claim also holds. The CUT_END stub only answers, refuses or kills and never moves a ref. The M1 arms fail only `git config --list`. The suite's NOT CHECKED line names 'two calls at once' but not a key moved during the read, and the gotcha's 'Gated by' section names only the failed rename. None of the brief's DECIDED items covers this. On the fix: comparing the item with this call's own before removal cures every exit that reaches line 327, leaving only a tiny window between the re-read and the removal. Where no started item was written, there is nothing of its own to remove. Arm 2 would be red over this head. In arm 1 only the 'no started item is left' half discriminates, because the moved key makes the next call read the policy anyway, but the arm as a whole can fail. | sound | - | gate:annotations-read self-test |
| 5 | intent | tools/hooks/annotations-read.js@ecddc9b6:327 | medium | medium | confirmed | Established by reading readGrammar at 9d68ba7d and the range's diff; I did not run a reproduction. The final `if (!written) fs.rmSync(file, { force: true })` never checks what the file holds. The file name depends only on the toplevel and readGrammarVars, so two parallel calls of one worktree and environment share it. The refs, HEAD and config bytes are in the key but not in the name. If a held ref moves during A's policy read, B derives another key, misses on A's started item, and writes its own started item and then its answer to the same path. A then finds its key moved, `written` stays false, and it deletes whatever B left there. The branch with a failed config listing reaches the same rmSync when both calls started from a miss. At the base, an empty key returned early and a moved key only skipped the write, so neither removed the file: this diff introduced the defect. No decided item covers it, and the suite lists 'two calls at once' as not checked. The effect is contained: an extra policy read or a lost hold, never a wrong value. The fix is sound: comparing `started` and `pid` limits the removal to the call's own item. It still ends that item in all three not-kept cases, and it leaves the file alone where the call never wrote a started item. This is the only removal of the shared file in the function. A very small window remains between the re-read and the rmSync, and its worst cost is one more policy read. The extra `pid` field breaks no reader, since the reader looks only at files, key, local, value and started. | sound | started-mark-outlives-a-finished-run | class:destructive-step-before-its-precondition |
