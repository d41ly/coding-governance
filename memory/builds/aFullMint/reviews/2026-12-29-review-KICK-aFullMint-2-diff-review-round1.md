**Serves:** diff-review KICK-aFullMint-2 TOOL-aFullMint-1
**Caused-by:** KICK-aFullMint-2

# aFullMint — Tier-2 diff review, round 1

*2026-12-29. This round reads both units of the build: TOOL-aFullMint-1, where one `mint` run raises every kit its own writes moved, and KICK-aFullMint-2, where a change of version markers alone owes no manifest re-stamp. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent came from 2 spec documents supplied as `specs`. The checklist had 72 items, acquired by the harness from `--for-diff acef60b26a495389b13faf3334048689e32351dd..HEAD`, each assigned to exactly one of 5 lenses: security 15, correctness 15, seams 14, verification 14, intent 14. By design: the caller's byDesign.*

**Range reviewed: `acef60b26a495389b13faf3334048689e32351dd...db29e8ee1b1a35dea669a3c7df1580dcc7e8e639`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER.
One item is HIGH: check 5 now reads green on a merge that drops an audited watched change, where the checker before this build was red (finding 7).
It needs a merge resolved to the stale side together with a version raise, so the path is narrow.
Fold it before the landing, since the checker ships to adopters.
The other six items name missing checks or an unpriced budget row, over code the skeptics judged correct.
No confirmed finding says that `mint` leaves a kit unraised, raises one twice, fails to end or changes an `epoch` verdict.

## Review shape

Intensity full, raw 7, confirmed 7, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 6 | 6 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 7 items (0 blocker, 1 high, 4 medium, 2 low).
Adjudicated tally by raw confirmed finding: 7 (0 blocker, 1 high, 4 medium, 2 low).
Each finding is its own defect, so the two tallies agree.
Every finding keeps its binding grade.
No finding was refuted, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- 0 contradictory verdicts demoted to unverified.
- 0 orphaned duplicate refutations demoted to unverified.
- 0 duplicate refutations counted as merged confirmations.
- 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 6 judged sound, 0 judged UNSOUND, 1 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.

## HIGH

### H1 — A merge that drops an audited watched change reads green in check 5 (finding 7)

**Where:** `skills/session-kickoff/manifest-check.sh@740d0fa3:4553`

**What is wrong.** `read_version_only_parent` must not pass over a merge that went back to files from before the audited commit.
It skips a merge parent only when that parent is itself an ancestor of the commit `last-audit` names.
One commit of its own on the stale side, watched or not, makes the stale tip no ancestor, and the stale parent is then accepted.

The failing shape:

1. The base holds the markers at 1.4. `main` gains A, a real change to the watched `doc.md`, then a stamp that names A.
2. `old` forks at the base and gains one commit that touches an unwatched file.
3. A merge of `main` into `old` keeps `old`'s `doc.md`, takes the stamped manifest and raises the markers to 1.5.
4. Against `old` the merge moved markers alone, so the walk goes on from `old`. It finds no watched commit there, and check 5 is green.

The skeptic reproduced this in a scratch repository with the two shipped functions and a transcription of the walk; the checker itself was not run.
The checker from before the build is red on this merge, and the new one is green, although the audited line is gone.

A second shape has the same result.
Where the audited change and the stamp are one commit, `last-audit` names that commit's parent.
The new checker is then green both with `old` exactly at the fork and with `old` one unwatched commit past it.

**Consequence.** A real content change that was red now reads green, in this repository and in every adopter.
Section 4 and AC4 of the KICK-aFullMint-2 spec both state that such a merge reds.
The arm `vo-dropped` (`skills/session-kickoff/manifest-check.test.sh@cd23091a:423`) tests only an `old` with no commit of its own, which is the rare case.
The same merge with no marker move was green before this build too, by git's own path simplification.

**Fix** (the skeptic's class-level fix). In `read_version_only_parent`, accept parent `p` of a merge only if every other parent `q` lost no watched content.
That holds where `git diff --quiet $(git merge-base p q) q -- <watch>` succeeds, or where `check_version_only_diff diff-tree $(git merge-base p q) q` succeeds.
A failed `merge-base` counts as content.
This tests what the merge dropped and does not depend on where the audited commit stands, so it covers the follow-up stamp and the bundled one.
The skeptic found that the accepted parents of the real prepared merges 161cf5a378, 570a931e1e and c22cc94d86 still satisfy it.

Add three red arms:

- the stale side with one unwatched commit;
- a bundled stamp with the stale side at the fork;
- a bundled stamp with the stale side carrying its own commit.

Correct section 4 and AC4 of the spec to state this limit.

The finder's proposal cures the cited instance alone.
It accepts a parent that equals the audited commit or descends from it, and the bundled stamp passes through that condition.

**Left-shift.** The three arms above, in the version-only block that `manifest-check self-test` runs.
Record a new class, `dropped-side-judged-by-tip-ancestry`: a guard against a merge that discards audited work asks whether the stale tip is an ancestor, and one unrelated commit on that side defeats it.
The question for a reviewer: does the fixture's stale branch carry a commit of its own?

## MEDIUM

### M1 — The failing-git arm stays green when git's exit code is not read (finding 1)

**Where:** `skills/session-kickoff/manifest-check.test.sh@cd23091a:458`

**What is wrong.** The arm `vo-gitfail` puts a stub `git` first on `PATH` that exits 128 for `diff-tree` and prints nothing.
The awk program already fails on a patch with no pair (`skills/session-kickoff/manifest-check.sh@740d0fa3:4541`).
So the read of git's exit code on the next line, `PIPESTATUS[0]`, never decides the arm.
The skeptic ran a mutant that reads awk's status alone. It still fails on the empty output, and it succeeds on a marker-only patch followed by exit 128.

**Consequence.** AC6 says the arm reds when git's exit code is not read, and it does not.
If a later edit drops that read, a patch cut short after a marker-only hunk reads as version-only.
A real watched change would then pass check 5 in every adopter, with the suite green.
The shipped code is correct.

**Fix** (judged sound). Make the stub print a valid version-only patch and then exit 128: for `diff-tree`, run the real git on a marker-only commit, then `exit 128`.
Keep the empty-output case as a second arm.
See the new arm red with the `PIPESTATUS[0]` read removed, and raise `FLOOR_ASSERTIONS` by one.

**Left-shift.** The new arm, in `manifest-check self-test`.
The class is `observed-by-claim-no-arm-discharges`: break the exact behaviour a "Red when" line names, and see its arm red.

### M2 — No check fails if the closure stops reading declared delegates (finding 2)

**Where:** `tools/govkit/selftest.py@126c9096:1519`

**What is wrong.** `cmd_mint` snapshots each kit's shipped files and its declared delegates (`tools/govkit/govkit.py@ffade010:15147`).
In `check_mint_verb`, every measured file that moves in a later round is a shipped `note.sh`.
The one kit with a delegate, `dk`, has a `side.py` that carries no other kit's marker.
Dropping the delegates from the snapshot leaves every arm passing, by the skeptic's reading of the source.

**Consequence.** The spec says the closure and `epoch` measure one set of paths.
If the closure lost the delegates, a kit whose delegate carries a raised kit's marker would stay unraised.
The attended landing would then red at the push, and under `--prepare` nothing would report it.
The path is real: the memory-tree kit declares `check-spec-tokens.py` as a delegate, and that file carries the marker of `spec-tokens`.
The shipped code is correct.

**Fix** (judged sound). In `check_mint_verb`, put `vk`'s marker in `side.py`, `dk`'s unshipped delegate, and list that file in `vk`'s `marker_carriers`.
Expect `mint: dk · <old> -> <new> · moved by this mint: ...side.py`.
Keep a separate untouched kit for the arm that reads `clean` last.
`dk`'s later expected values shift by one.
See it red with `*delegates` removed from the snapshot.

**Left-shift.** The new arm, in `govkit selftest`.
The class is `filter-term-no-fixture-reaches`: for each term of the measured set, name the file only that term brings in, and find the arm that moves it.

### M3 — No arm covers a kit moved by a regenerate command's output (finding 3)

**Where:** `tools/govkit/selftest.py@126c9096:1481`

**What is wrong.** After each round `cmd_mint` compares bytes, and that comparison must come after the regenerate commands have run (`tools/govkit/govkit.py@ffade010:15175`).
The fixture's only `[[regenerate]]` exits 3, and the docstring says no succeeding one is run.
Every later move in the fixture is a marker write.
Moving the comparison above the regenerate loop would leave every arm passing, by the skeptic's reading of the source.

**Consequence.** The spec chose the byte comparison over the marker list because of regenerate writes, so the deciding behaviour has no check.
A regression there would leave a kit with new content under an old version, with the suite green.
The shipped code is correct.

**Fix** (judged sound). Give `vk` a `[[regenerate]]` that succeeds and rewrites a file shipped by a further kit, where the file carries no marker.
Assert that this kit is raised once, with its `moved by this mint: <file>` line.
See it red with the byte comparison moved above the regenerate loop.

**Left-shift.** The new arm, in `govkit selftest`.
The class is `observed-by-claim-no-arm-discharges`: the closure covers two kinds of write, and its arms read one.

### M4 — No arm ties a masked number to its own marker's id (finding 4)

**Where:** `skills/session-kickoff/manifest-check.test.sh@cd23091a:350`

**What is wrong.** The masking replaces a version number with the id of the marker that carries it (`skills/session-kickoff/manifest-check.sh@740d0fa3:4524`).
Every fixture line holds one marker, so a mask that forgets the id gives the same answers.
The skeptic ran such a mutant on `A=1.4 # gov:kit x@1.4 gov:kit y@1.7` changed to `A=1.8 # gov:kit x@1.5 gov:kit y@1.8`.
The shipped program calls it content, and the mutant calls it version-only.
No existing arm tells the two apart.

**Consequence.** If the mask lost the id, a constant that switches from one kit's number to another's would read as a marker move, and check 5 would be green on a real change.
Lines with two markers exist, for example line 3 of `tools/workflows/tier2-review.js`.
The two numbers there move together, so a false green needs a line whose markers stand at different numbers.
The shipped code is correct.

**Fix** (judged sound). Add a watched fixture line with two markers at different numbers.
Add one green arm where both markers and the constant move together, and one red arm where the constant moves to the other marker's number.
See the red arm go green under a mask without the id.

**Left-shift.** The two arms, in `manifest-check self-test`.
The class is `fixture-value-equals-the-fallback-it-must-tell-apart`: a one-marker line gives the same answer with and without the id.

## LOW

### L1 — The new red on a failed `git rev-list` has no arm (finding 5)

**Where:** `skills/session-kickoff/manifest-check.sh@740d0fa3:4657`

**What is wrong.** A `git rev-list` that exits non-zero now makes check 5 red, as walk step 1 in section 4 of the spec says.
Before this build the same failure read green.
No arm makes `rev-list` fail; the one stub `git` fails for `diff-tree` alone.

**Consequence.** Dropping the `|| { drift=1; break; }` clause would bring the old false green back, and no arm would notice.
The shipped code is correct.

**Fix** (judged sound). Add an arm that reuses the stub's shape with `rev-list` exiting 128, over a repository with a real watched change, and expect `check 5 FAILED`.
See it red with the clause removed.

**Left-shift.** The new arm, in `manifest-check self-test`.
The class is `refusal-branch-with-no-arm`: list each branch of the walk that sets the red, and name the arm that reaches it.

### L2 — Two suites gained arms and their budget rows were neither re-priced nor explained (finding 6)

**Where:** `skills/session-kickoff/manifest-check.test.sh@cd23091a:3322`

**What is wrong.** `FLOOR_ASSERTIONS` rises from 550 to 574, and most of the new arms copy a git repository.
`check_mint_verb` gained two kits, a merge and several mint runs.
The rows `manifest-check self-test` (`tools/run-gates/selftest-budgets.txt@6df817d4:102`) and `govkit selftest` (`tools/run-gates/selftest-budgets.txt@6df817d4:68`) did not change, and no record says why.

**Consequence.** The margin shrinks unseen, and the first sign is a timeout on a loaded node at an unrelated commit.
The effect is small beside the two rows, which stand at 6568 s and 1915 s (PINNED 2026-12-29).

**Fix** (judged sound). Time the version-only block and `check_mint_verb` alone, as the main loop already runs them.
Add the measured seconds times 1.5 to both rows in the file's PINNED proxy form, or record why the rows stand.

**Left-shift.** The class is `budget-row-not-remeasured-after-added-arms`, which has no machine gate.
A gate that fits: a commit that raises a suite's `FLOOR_ASSERTIONS` also changes that suite's budget row, or a record names the row and the reason it stands.

review-shape kind=diff-review round=1 intensity=full coverage=skip at=synth raw=7 confirmed=7 refuted=0 merged=0 unverified=0 blocker=0 high=1 medium=4 low=2 agents=10 out-tokens=74585 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | verification | skills/session-kickoff/manifest-check.test.sh@cd23091a:458 | medium | medium | confirmed | The stub at skills/session-kickoff/manifest-check.test.sh@cd23091a:457 exits 128 for diff-tree and prints nothing. The awk END rule at skills/session-kickoff/manifest-check.sh@740d0fa3:4541 already fails on `!pairs`, so PIPESTATUS[0] at line 4542 never decides the arm. I re-ran the probe on the extracted function with a stubbed git exiting 128. The shipped code returns 1 on both empty output and a marker-only patch. The mutant that reads only PIPESTATUS[1] returns 1 on empty output and 0 on the marker-only patch, so the arm stays green under it. No other vo- arm makes git fail. Spec AC6 says it is red when 'the exit code of git is not read', so the arm does not check what the spec claims. The shipped code is correct, so the effect is contained to a missing check. The fix makes git's exit code the only deciding condition, and the staged form shares the same function, so the one arm covers both. | sound | - | class:observed-by-claim-no-arm-discharges |
| 2 | verification | tools/govkit/selftest.py@126c9096:1519 | medium | medium | confirmed | cmd_mint snapshots `{*shipped, *delegates}` at tools/govkit/govkit.py@ffade010:15147, and only those paths are compared at 15175-15176. Judged from the source of check_mint_verb, the files moved by mint's own writes are vk.sh, hk.sh, ik.sh, dk.sh and the two shipped note.sh files. dk's unshipped delegate side.py holds no marker, and no marker_carriers entry names it. When side.py does move, at lines 1605-1613, the move is in the commit range, so derive_epoch_state's own union raises dk in the first round and not the closure. No other selftest arm runs mint, so dropping `*delegates` from the snapshot leaves every arm passing. The path exists in the real tree: memory-tree's DELEGATES line names ../check-spec-tokens.py, whose line 591 carries `gov:kit spec-tokens@1.1`. The shipped code is correct, so this is a contained test gap. The fix works: write_version_carriers rewrites a vk marker in any tracked marker_carriers path, so side.py would move only through the closure. It shifts dk's later expected values by one, and the separate clean kit it asks for keeps the `clean` prints last arm. | sound | - | class:filter-term-no-fixture-reaches |
| 3 | verification | tools/govkit/selftest.py@126c9096:1481 | medium | medium | confirmed | Read cmd_mint and check_mint_verb at db29e8ee1b. The `after` read and the `moved` comparison sit after the regenerate loop. The fixture's only [[regenerate]] is hk's `raise SystemExit(3)`, and the docstring says it does not run an argv that succeeds. Every closure move in the fixture is a marker write into hk/note.sh or ik/note.sh by write_version_carriers. I judged the mutant from source, without running the suite: with the comparison moved between write_version_carriers and the argv loop, AC1 and AC2 have no argv to run, and AC4 still returns 1 at hk's argv before any ik line prints. All the new arms therefore still pass. The mint arms in push-main.test.sh (24 and 26) assert only the runlog mint and the commit subject, so they do not cover it either. Spec section 4 rejects the marker basis because of regenerate writes, so this is the deciding behaviour. The gap was introduced by this diff and is not in the BY DESIGN list, whose regenerate item covers only a later round's version. The shipped code is correct, so the effect is a missing regression guard. The fix is sound: a succeeding argv that rewrites a marker-free file of another kit goes red under exactly that mutant. | sound | - | class:observed-by-claim-no-arm-discharges |
| 4 | verification | skills/session-kickoff/manifest-check.test.sh@cd23091a:350 | medium | medium | confirmed | I extracted the shipped awk program and made a mutant with both id masks set to a constant. For `A=1.4 # gov:kit x@1.4 gov:kit y@1.7` to `A=1.8 # gov:kit x@1.5 gov:kit y@1.8`, the shipped program exits 1 (content) and the mutant exits 0 (version-only). The uneven-value and other-id shapes exit 1 under both, so those arms do not catch the mutant. A grep of manifest-check.test.sh shows every marker line in the fixtures holds one marker, so no arm has two. The spec requires that the mask name the marker's id, and nothing tests it. Two-marker lines do exist (tools/workflows/tier2-review.js@d594d614:3), though that line's two numbers move in lockstep, so a false green needs two markers at different numbers. The shipped code is correct, so the effect is a missing regression guard. The fix is sound: the proposed red arm is the shape I probed and it separates the two programs, and the proposed green arm exits 0 on the shipped code. | sound | - | class:fixture-value-equals-the-fallback-it-must-tell-apart |
| 5 | verification | skills/session-kickoff/manifest-check.sh@740d0fa3:4657 | low | low | confirmed | Read, not executed. At the base (line 4594), W=$(git rev-list -1 ... 2>/dev/null) ignored the exit status, so a failure left W empty and check 5 read green. The head adds `\|\| { drift=1; break; }` in the walk, and spec section 4, walk step 1, states 'A rev-list that exits non-zero is red'. A grep for rev-list in manifest-check.test.sh returns nothing, and the only PATH stub (vo-bin) exits 128 on diff-tree alone. With the clause removed, W would be empty, `[ -n "$W" ] \|\| break` would end the walk with drift unset, and no arm would notice. The shipped code is correct, so only regression cover is missing. The fix is sound: a stub failing rev-list over a real watched change reds through the clause and goes green without it. The other rev-list calls in the checker either sit in the card code or carry `\|\| echo 0`, so the stub does not disturb them. | sound | - | class:refusal-branch-with-no-arm |
| 6 | verification | skills/session-kickoff/manifest-check.test.sh@cd23091a:3322 | low | low | confirmed | The diff raises FLOOR_ASSERTIONS from 550 to 574, and its stat for tools/ lists only govkit.py, govkit/selftest.py and push-main.sh, so selftest-budgets.txt is untouched. A search of the aFullMint records for 'budget' finds no reason given for leaving the rows. The gotcha budget-row-not-remeasured-after-added-arms says a commit that raises a suite's FLOOR_ASSERTIONS re-measures its budget row 'or says why not', and that no machine gate covers this. The by-design note covers suites that were not run, not unpriced rows, and the file's PINNED proxy form exists for units that ran no suite. The effect is small: the manifest-check row stands at 6568s and the govkit row at 1915s. The fix is sound: it prices or explains both rows whose suites gained arms, in the file's own form. | sound | budget-row-not-remeasured-after-added-arms | class:budget-row-not-remeasured-after-added-arms |
| 7 | intent | skills/session-kickoff/manifest-check.sh@740d0fa3:4553 | high | high | confirmed | Reproduced in a scratch git repo, using the two functions extracted from db29e8ee1b and a transcription of the check 5 walk; the checker itself was not run. vo-dropped shape (old tip exactly at the fork): base RED, new RED. Same merge with one unwatched commit U on the old side: base RED, new GREEN, although the audited line of doc.md is gone. Cause: read_version_only_parent skips a parent only when that parent is itself an ancestor of LA_SHA. U is not, so M is version-only against U, tip becomes U, and rev-list LA_SHA..U over the watch list is empty. This contradicts spec section 4 ('Without the limit, a merge that keeps the files from before the stamp, with the versions raised, would drop an audited change and read green') and AC4's last clause. The arm vo-dropped tests only the bare-fork shape. Mitigating: the same merge with no marker move is already green at base, by git's own path simplification, and the path needs a merge resolved to the stale side plus a version raise. That makes it a narrow path, so high and not blocker. It is not one of the by-design items. Fix: it reds the cited instance, but its first two accept conditions (LA_SHA is an ancestor of p, or p equals LA_SHA) leave the bundled re-stamp form open. There the audited change and the stamp are one commit B, and last-audit names B's parent P. I observed base RED and new GREEN both for old = P and for old = P plus an unwatched commit. In both cases the proposed conditions accept the stale parent, because LA_SHA = P is that parent or its ancestor. | instance | - | new:dropped-side-judged-by-tip-ancestry |
