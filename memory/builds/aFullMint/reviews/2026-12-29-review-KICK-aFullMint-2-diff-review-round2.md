**Serves:** diff-review KICK-aFullMint-2 TOOL-aFullMint-1
**Caused-by:** KICK-aFullMint-2

# aFullMint — Tier-2 diff review, round 2

*2026-12-29. This round reads the repair of round 1's seven findings. Check 5 of `skills/session-kickoff/manifest-check.sh` no longer walks merges and parents: it compares the tree of the newest stamp commit with `HEAD`. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent came from 2 spec documents supplied as `specs`. The checklist had 58 items, acquired by the harness from `--for-diff db29e8ee1b1a35dea669a3c7df1580dcc7e8e639..HEAD`, each assigned to exactly one of 5 lenses: security 12, correctness 12, seams 12, verification 11, intent 11. By design: the caller's byDesign.*

**Range reviewed: `db29e8ee1b1a35dea669a3c7df1580dcc7e8e639...45004d3835cb443b25bce4e4d39cf2eca98034e9`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER.
Two items are HIGH, and both come from how check 5 picks the stamp commit whose tree vouches for `HEAD`.
H1 is a false green: a stale side's own newer stamp can vouch for a merge that dropped an audited change.
H2 is a false red: a marker-only commit on top of a merge that carries its own re-stamp stops a landing with nothing to audit.
Both paths are narrow, and the rule both rest on, that one stamp commit's tree vouches for `HEAD`, is new in this range.
Fold them together before the landing, since one selection rule decides both and the checker ships to adopters.

## Review shape

Intensity full, raw 8, confirmed 7, refuted 0, merged 1, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 0 | 0 | 1 | 0 | 0 | 1.00 |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 4 items (0 blocker, 2 high, 1 medium, 1 low).
Adjudicated tally by raw confirmed finding: 7 (0 blocker, 3 high, 2 medium, 2 low).
The tallies differ because findings 2 and 5 are one defect, 3 and 7 are one, and 4 and 8 are one.
Every finding keeps its binding grade.
Finding 1 is a same-batch duplicate of finding 2 and is counted as merged, not as an item.
No finding was refuted on its merits, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- 0 contradictory verdicts demoted to unverified.
- 0 orphaned duplicate refutations demoted to unverified.
- 1 duplicate refutation counted as a merged confirmation.
- 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound, 2 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.

## Terms

- `LA_SHA` is the commit the manifest's `last-audit` line at `HEAD` names.
- `W` is the newest commit after `LA_SHA` that touched a watched file.
- `S` is the newest commit after `LA_SHA` that moved a `last-audit` value.
- Check 5 is green where `S` contains `W`, or where the watched files at `HEAD` are those of `S` but for version markers.

## HIGH

### H1 — A stale side's own newer stamp vouches for a merge that dropped an audited change (findings 2, 5)

**Where:** `skills/session-kickoff/manifest-check.sh@71e5726d:4655` (finding 2) and `skills/session-kickoff/manifest-check.sh@71e5726d:4652` (finding 5).

**What is wrong.** The loop that finds `S` compares each candidate's stamp only with its first parent's.
It never asks whether that stamp is the one the manifest at `HEAD` carries.
`git log` lists the commits of every merged side by date, so the newest stamp may be one the merge threw away.

The failing shape:

1. `old` forks from `main`. `main` commits A, a real change to the watched `doc.md`, then a stamp that names A.
2. `old` later makes a stamp commit of its own.
3. A merge of `main` into `old` takes `main`'s manifest, keeps `old`'s watched files and raises the markers.
4. `LA_SHA` is A, so check 3 passes. `W` is the merge, and `S` is `old`'s stamp.
5. From `S` to `HEAD` only markers moved, so check 5 prints nothing and exits 0.

The manifest then claims an audit at A, while A's change to `doc.md` is gone.

**Evidence.** The finder of finding 2 reproduced this with a copy of the checker at 45004d3835 in a scratch repository.
The same tree without the stamp on `old` is red, so that stamp alone turns the red green.
Both skeptics confirmed it by tracing the source, and neither ran a fixture.
Finding 1, the merged duplicate, reaches the same green where `old` raises its markers in a commit of its own.

**Consequence.** An audited content change is lost with the check green, here and in every adopter.
AC4 of the KICK-aFullMint-2 spec requires `check 5 FAILED` for such a merge "wherever the stamp stands".
KICK-aFullMint-4 does not cover it, because that ask is about merges where no marker moved.
The five `vo-dropped` arms (`skills/session-kickoff/manifest-check.test.sh@89c15285:442`) never stamp `old`, so the suite stays green.
The path is narrow: both sides stamp, the stale side's stamp is newer, and the merge keeps the stale files with the other side's manifest.

**Fix.** Both finders' fixes were REJECTED: they turn commits red that owe no audit.
The skeptics' corrected fixes share one idea.

- Keep `S` for the ancestor test.
- For the tree comparison use a separate commit, `V`: the newest one that moved the stamp to the value `HEAD` carries.
- Where `S` does not cover `W`, go green only where `V` exists and `check_version_only_diff diff-tree "$V" HEAD` succeeds. An empty `V` is red.

Each skeptic adds one condition on `V`, and the build needs both:

- From finding 5: list merges too (`git log -m`), and accept a commit only where its stamp differs from that of every parent. Without this, H2 stays.
- From finding 2: also accept a candidate at which the manifest's current path does not exist. Without this, a marker-only commit after a stamp and a pure `git mv` of the manifest turns red.

Nobody has run the two conditions together, so the arms below decide whether they hold.

Add these arms and raise `FLOOR_ASSERTIONS` to match:

- `old` re-stamps later than `main`, and the merge takes `main`'s manifest and `old`'s watched files with markers raised: expect `check 5 FAILED`. Set the commit dates so that `old`'s stamp is the newest. This arm must first be seen passing the check, exit 0, on the 45004d3835 checker.
- A stamp, a pure `git mv` of the manifest, then a marker-only commit: expect 0.
- A merge with its own re-stamp that takes in a watched change the side's stamp covers: expect 0. The real case is merge 4738e7a561, green today.

**Left-shift.** The arms above, in the version-only block that `manifest-check self-test` runs.
Record a new class, `newest-record-taken-for-the-one-in-force`: a check picks the latest record of a kind across all merged history and trusts it, though the tree at `HEAD` carries another.
The question for a reviewer: does a fixture hold two such records, with the newer one discarded?

### H2 — A marker-only commit on a merge that re-stamped reads red with nothing to audit (finding 6)

**Where:** `skills/session-kickoff/manifest-check.sh@71e5726d:4654`; the candidate list it reads is built at `skills/session-kickoff/manifest-check.sh@71e5726d:4653`.

**What is wrong.** The candidates for `S` come from `git log -G'^last-audit:'`.
Without `-m`, `git log` shows no diff for a merge, so a stamp folded into a merge is never found.

The failing shape:

1. A merge M carries a new `last-audit` value that neither parent has. `W` is empty, so check 5 is green at M.
2. A commit that moves version markers alone follows M. `W` is now that commit.
3. `S` is empty, or it is an older stamp of one side whose watched files differ from `HEAD` in real content.
4. Either way check 5 is red.

**Evidence.** The skeptic re-derived this on two real merges, ac9f680d01 and 7432449316.
In both, `S` resolves to 8ede7f0f94, whose watched files differ from the merge in 5 files.
The finder cited six more merges, and that part of the evidence is wrong.
Their stamps name commits absent from this repository, so check 3 stops them first.

**Consequence.** This is the landing failure the unit exists to remove.
An attended mint commit on such a merge prints `check 5 FAILED`, and the landing stops for a stamp that audits nothing.
The checker at db29e8ee1b was green here, so this range introduced the red.
No arm folds a new stamp into a merge.

**Fix** (judged sound). List the candidates with `-m`, or add those of `git rev-list --merges`.
Accept a merge only where its stamp differs from that of every parent, so a merge that merely carries one side's stamp never vouches.
On ac9f680d01 the skeptic saw `git log -m -G` list the merge first, and its tree against a mint on top is markers only.
This is the same candidate list that H1's `V` is chosen from, so build the two as one change.

Add an arm: a side with an older stamp of its own or none, a `--no-commit` merge that re-stamps naming its first parent, then a marker-only commit.
Expect 0, and see it red on the 45004d3835 checker.
Correct section 4 of the spec, whose step 3 says "With no `S` it is red", and its definition of `S`.

**Left-shift.** The new arm, in `manifest-check self-test`.
The class is `a-combined-diff-read-as-what-a-merge-changed`: a history read whose default hides what a merge itself did.
Extend that entry to name `git log -G` and `-S` without `-m`.

## MEDIUM

### M1 — The refusal lists the wrong range and can omit the dropped file (findings 3, 7)

**Where:** `skills/session-kickoff/manifest-check.sh@71e5726d:4658` (finding 3) and `skills/session-kickoff/manifest-check.sh@71e5726d:4664` (finding 7).

**What is wrong.** Check 5 now decides by comparing `S` with `HEAD`, but its message still lists the files that differ between `LA_SHA` and `HEAD`.
Where the stamp is bundled with the audited change, `LA_SHA` is the commit below that change.
A merge that drops the change leaves the file equal at `LA_SHA` and `HEAD`, so the list leaves it out.
The skeptic of finding 7 rebuilt this in a scratch repository with the audited file holding no marker.
The range from `LA_SHA` listed `kit.sh` alone, and the range from `S` listed `kit.sh` and the dropped file.

**Consequence.** The red is right, but the message points away from the fault.
It names only files whose markers moved, then says that such a file needs no re-check.
A reader who follows it re-stamps, and the lost change is certified.
The bundled `vo-dropped` arms cannot show this: their `doc.md` carries a marker, and they match only `check 5 FAILED`.

**Fix** (both judged sound). List the comparison that decided: `git diff --name-only "<deciding commit>" HEAD -- "${WATCH[@]}"`.
With H1 folded, the deciding commit is `V`.
Name that commit in the text, and say that the watched files differ from its tree by more than version markers and that a merge may have dropped an audited change.
Keep the `LA_SHA` range where there is no such commit.
Initialise the variable before the test on `W`, so that a failed `rev-list` falls back too.

Add an arm: a watched file with no marker, dropped under a bundled stamp.
Assert the file's name and the deciding commit in the output, and see it red on the present line.
Amend the paragraph of spec section 4 that says the list "stays the range's".
Where markers were raised and put back, the new list is empty, so the text must read well without one.

**Left-shift.** The new arm, in `manifest-check self-test`.
The class is `refusal-message-prints-a-figure-its-check-does-not-compare`: bind the compared commit to one variable that both the condition and the message read.

## LOW

### L1 — The suite's budget row prices 32 arms and the block runs 33 (findings 4, 8)

**Where:** `tools/run-gates/selftest-budgets.txt@b55c39d7:102`

**What is wrong.** The `manifest-check self-test` row prices 32 version-only arms, 9 of them with a merge.
The block makes 33 `run` calls, 10 of them with a merge.
The second fix pass, a4800d292c, added the `stamp-raised` merge arm and raised `FLOOR_ASSERTIONS` to 583, but did not touch the row.
No record says why the row stands.

**Consequence.** The row is short by about 8 s of 6777 s (PINNED 2026-12-29).
No verdict changes.

**Fix** (both judged sound). Restate the row as 33 arms, 10 of them with a merge: 144.3 s x1.5 = 217 s added (PINNED 2026-12-29) in place of 209 s (PINNED 2026-12-29).
The other sound choice is to record in the row that the extra arm fits the margin.
H1, H2 and M1 add arms to the same block, so price the row once, after they are in.

**Left-shift.** The class is `budget-row-not-remeasured-after-added-arms`, which has no machine gate.
Round 1's suggestion stands: a commit that raises a suite's `FLOOR_ASSERTIONS` also changes that suite's budget row, or a record names the row and the reason it stands.

review-shape kind=diff-review round=2 intensity=full coverage=skip at=synth raw=8 confirmed=7 refuted=0 merged=1 unverified=0 blocker=0 high=3 medium=2 low=2 agents=10 out-tokens=84210 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=1 count=3 state=NON-CONVERGENT

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | skills/session-kickoff/manifest-check.sh@71e5726d:4655 | high | - | refuted | duplicate of id=2. Same line (skills/session-kickoff/manifest-check.sh@71e5726d:4655), same cause (S is never compared with the stamp HEAD carries) and same scenario; the only difference is that the stale side raises its markers in its own commit V instead of in the merge. The claim itself holds on reading: with W=V and S=R, V is no ancestor of R, and diff-tree R HEAD shows marker moves only, so check 5 is green. Fix: unsound for the same reason as id=2. After a pure `git mv` of the manifest, `git show "$S:$MF"` is empty, so the equality test fails and a later marker-only mint reads red with nothing to audit. | unsound | - | - |
| 2 | correctness | skills/session-kickoff/manifest-check.sh@71e5726d:4655 | high | high | confirmed | Confirmed by tracing the source and by read-only git. I did not re-run the scratch repro: the role guard refused my scratch write and the task says to write no file. Lines 4647-4653 take S as the first commit in `git log -G'^last-audit:' LA_SHA..HEAD` whose stamp differs from its first parent's. Nothing compares that value with $LA or HEAD's block. The log runs in date order over all sides and never selects a merge (0 merges selected in this repo, which has 1548). In the scenario LA_SHA is main's watched change, an ancestor of HEAD, so check 3 passes. The stale side's stamp R is dated 07-03 and main's 07-02, so S=R. The merge raised the markers, so W is the merge, which is no ancestor of R, and line 4655 decides. `diff-tree R HEAD` holds only the 1.4 to 1.5 marker moves, because R's watched files are the old ones, so drift stays empty and check 5 is green. HEAD's manifest meanwhile names a commit whose doc.md change is gone. The checker at b917efc7 reds here, since it only asks whether W is an ancestor of S. Spec AC4 demands C5 for such a merge 'wherever the stamp stands'. None of the five vo-dropped arms (skills/session-kickoff/manifest-check.test.sh@89c15285:442-456) stamps `old`. It is not KICK-aFullMint-4, because markers moved. It is in scope as a defect of the round 1 repair: the new rule that S's tree vouches for HEAD is what lets it through. High and not blocker, because the path is narrow: both sides stamp, the stale side later, and the merge keeps the stale files with the other side's manifest. Fix: it cures the cited merge but adds a false red. After a stamp, a pure `git mv` of the manifest is not a -G candidate (rename detection, as the comment at 4633-4636 says), so S is the stamp commit at the old path. There `git show "$S:$MF"` is empty and never equals HEAD's stamp, so a later marker-only commit, green today and owed green by AC1, would read red with nothing to audit. It also reds where both sides stamped identical watched files and the merge kept the older stamp, because it rejects S instead of looking for the commit that made HEAD's stamp. | unsound | - | new:newest-record-taken-for-the-one-in-force |
| 3 | seams | skills/session-kickoff/manifest-check.sh@71e5726d:4658 | medium | medium | confirmed | I read skills/session-kickoff/manifest-check.sh@71e5726d:4640-4665. The verdict comes from `check_version_only_diff diff-tree "$S" HEAD`, but the file list comes from `git diff --name-only "$LA_SHA..HEAD"`, a plain two-tree diff. Tracing the claimed input: - P is the stamped commit. A changes the marker-free doc.md and bundles a stamp naming P, so LA_SHA=P and S=A. - The side forks at P, makes an unwatched commit, then merges main keeping its own doc.md and raising kit.sh's marker. - The merge differs from both parents over the watched paths, so W is the merge, and S does not cover it. - S..HEAD holds doc.md's reverted content, so the check is red. doc.md is byte-equal at P and HEAD, so P..HEAD lists kit.sh alone. - The text at 4664-4665 then says such a file needs no re-check. The list omits the only file at fault, on exactly the bundled drop this diff set out to catch. The spec (line 180) keeps the range's list and accepts extra marker-only files, but does not mention an omission. That line is not among the by-design items. Scope: the list line itself is old, but this diff moved the decision to S..HEAD, which made the mismatch reachable. The suite cannot show it, because in the vo-dropped arms doc.md carries a marker and only `check 5 FAILED` is matched. I did not run a fixture: the role's write guard refused it. The result follows from the tree comparison as read. The exit code is right and only the guidance misleads, so medium. The fix lists from the comparison that decides, and falls back to LA_SHA when there is no S or the rev-list fails. The staged form already lists and decides from the same comparison. Two side effects: the list is empty where S and HEAD have equal watched trees (markers raised and put back), and spec line 180 must be amended with it. | sound | - | class:refusal-message-prints-a-figure-its-check-does-not-compare |
| 4 | seams | tools/run-gates/selftest-budgets.txt:102 | low | low | confirmed | The budget row at line 102 prices 32 arms: 23 with no merge and 9 with one. The suite's floor notes record +24, +8 and +1. Counting the `run` calls in the version-only block gives 33, of which 10 build a merge: merge1, two of merge2, both, merge-markers and five vo-dropped cases. The tenth merge arm, stamp-raised, came in a4800d292c, which raised FLOOR_ASSERTIONS from 582 to 583. In this range only 850b2fa1dd touched the budget file, so the row was not updated. The shortfall is about 8s of 6777, with no effect on any verdict. This is not a duplicate of round 1's budget finding: that one was about rows not re-priced at all, and this is a stale count left by the later fix pass. The fix's arithmetic holds: 138.8 + 5.5 = 144.3, and x1.5 is 216.5, rounded up to 217. | sound | - | class:budget-row-not-remeasured-after-added-arms |
| 5 | verification | skills/session-kickoff/manifest-check.sh@71e5726d:4652 | high | high | confirmed | Judged from the source at 4643-4657 plus read-only git queries; the fixture itself was not run. The candidate loop compares cur only with prev, never with $LA, and takes the first hit of a date-ordered `git log -G`. In the described merge LA_SHA=A and check 3 passes. W=M, because the raised markers make M differ from both parents. S=O, the stale side's later stamp. O does not contain M, and diff-tree O M holds marker pairs only, so check 5 is green although the doc.md change audited at A is gone. Markers moved, so KICK-aFullMint-4 does not cover it, and AC4 says such a merge is red 'wherever the stamp stands'. The base walk was also green on this shape, by going on through the stale parent. That walk is deleted, and the rule that S's tree vouches for HEAD is new in this diff, so this is a defect of the fix and not unchanged old code. In every merge arm of the test at most one side re-stamps, so no arm covers it. The path is narrow: both sides stamp, the stale stamp is newer, and the merge keeps the stale files. The fix is unsound alone. Requiring cur=$LA in the candidate loop also removes the S that the ancestor test uses. `git log` without -m lists no merge, so a merge with its own re-stamp gets no S and turns red. Real case: at merge 4738e7a561, W=148e9c009c is covered by S=0a77512643, green today, yet none of the four candidates listed in its range carries HEAD's stamp, so the proposed fix reds it. | unsound | - | new:newest-record-taken-for-the-one-in-force |
| 6 | intent | skills/session-kickoff/manifest-check.sh@71e5726d:4654 | high | high | confirmed | Re-derived with read-only git on real merges. ac9f680d01 and 7432449316 each carry a last-audit value neither parent has, naming their first parent. In both, W over the watch list is empty, so check 5 is green at the merge. S resolves to 8ede7f0f94, the other side's older stamp, whose watched files differ from the merge by 5 files (+278/-39 and +131/-70). A marker-only commit on top becomes W, is not an ancestor of S, and diff-tree S HEAD holds content, so drift=1 with nothing to audit. The code at db29e8ee was green: it found the mint version-only against its parent, moved tip to the merge, got an empty W and stopped. So this diff introduced the false red, on the mint landing the unit exists to pass. No arm folds a new stamp into a merge. Part of the evidence is wrong: the other six cited merges name stamp shas absent from this repository, so rev-list fails there and their empty W is an error; check 3 stops them before check 5. The two real cases are enough. The fix cures the claimed pattern: `git log -m -G` over 0e997f4f76..ac9f680d01 lists the merge first, its stamp differs from both parents, and its tree against a mint on top is markers only. A merge that merely carries one side's stamp is still not taken as S. | sound | - | class:a-combined-diff-read-as-what-a-merge-changed |
| 7 | intent | skills/session-kickoff/manifest-check.sh@71e5726d:4664 | medium | medium | confirmed | At HEAD the verdict runs `check_version_only_diff diff-tree "$S" HEAD`, but the refusal still lists `git diff --name-only "$LA_SHA..HEAD"`, calls those files changed since last-audit, and names neither S nor its tree. The bundled-fork arm stamps the fork, so LA_SHA..HEAD shows only raised markers in the listed files. I rebuilt that shape in a scratch repo, with the audited file holding no marker. LA..HEAD listed only kit.sh, while S..HEAD listed kit.sh and w/a.txt, so the file whose audited change was dropped is missing from the refusal. The closing sentence then tells the reader that a markers-only file needs no re-check. Read strictly, 'every change' would exclude a file whose audited commit is in the range, but the reader gets no pointer to that commit, and an omitted file is never considered. This diff made it reachable: the bundled drops were round 1's green cases and are red only now. Spec section 4 keeps the range's list, but accepts only that it may name a markers-only file, not that it omits a dropped one. Contained, because the check does go red; only the guidance is wrong. The fix lists the same comparison that decides the verdict and keeps the range list where S is absent, which also covers a failed rev-list, provided S is initialised before the W test. | sound | remedy-offered-before-the-check-that-refuses-it | class:refusal-message-prints-a-figure-its-check-does-not-compare |
| 8 | intent | tools/run-gates/selftest-budgets.txt:102 | low | low | confirmed | I counted the `run` calls in the version-only block: 1 alone, 11 in the content loop, 2 pair, 2 below/between, 1 merge1, 2 merge2, 1 both, 1 merge-markers, 5 dropped, 2 staged, 2 config, 2 gitfail, 1 walkfail. That is 33, and 10 of them build a merge. Row 102 says '32 version-only arms', priced as 23 with no merge and 9 with one. `git diff --stat 850b2fa1dd a4800d292c` does not list selftest-budgets.txt, and FLOOR_ASSERTIONS is 583. Fix brief 2 lists the budget rows as a non-goal but gives no reason, and deviation 7 and widen 3 do not mention the row. The shortfall is about 8s on a 6777s budget, so it is a stale count with no practical effect on the leg. Restating the row as 33 arms with 10 merges, or recording why it stands, cures it. | sound | budget-row-not-remeasured-after-added-arms | class:budget-row-not-remeasured-after-added-arms |
