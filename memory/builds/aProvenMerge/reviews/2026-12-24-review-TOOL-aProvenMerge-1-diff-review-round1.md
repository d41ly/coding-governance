**Serves:** diff-review TOOL-aProvenMerge-1
**Caused-by:** TOOL-aProvenMerge-1

# aProvenMerge: Tier-2 diff review of TOOL-aProvenMerge-1, round 1

Tier-2 · 2026-12-24 · adversarial fan: 3 finder lenses (`gov-reviewer`), 3 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds one unit, TOOL-aProvenMerge-1, whose spec is `memory/builds/aProvenMerge/spec/2026-12-24-spec-TOOL-aProvenMerge-1.md`. Its code change is `check_merge_content` in `tools/push-main.sh`, called once from `resolve_commit_build`, with eight new arms, F7s to F7z, in `tools/push-main.test.sh`. Every line ref in the items below is pinned to its blob at the reviewed sha `f5aabdbc`.

**Reviewed range:** `152374bd13ed98f25a2f768c9a14332221dae23c...f5aabdbc4bb461de7045cf85f46ff94811188f88`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No finding is a blocker. Two of the five defects are in the shipped check: each lets a merge that undoes another build's landed work keep this build's name. H1 needs an unusual setup, and M1 needs a submodule setting this repository does not have.

The other three are gaps in the test arms. The shipped code answers those cases correctly today.

No confirmed finding is an honest merge wrongly refused by the shipped code, or a failed git call that passes in it.

The skeptics worked in scratch repositories with the two functions cut from the reviewed sha. `tools/push-main.test.sh` was not run, by the caller's instruction.

This was a light review, not a full one: the security and intent lenses were not run.

## Review shape

Intensity light, raw 6, confirmed 6, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 5 items, 0 BLOCKER, 1 HIGH, 4 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 6 findings, 0 blocker, 2 high (ids 1, 3), 4 medium (ids 2, 4, 5, 6), 0 low.
Findings 1 and 3 are one defect, found by two lenses, and form item H1.
Every finding keeps its binding grade.
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 3/3 returned, 0 DIED.
- Skeptic batches: 3/3 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 3 judged sound (ids 2, 4, 5), 0 judged UNSOUND, 3 judged INSTANCE-ONLY (ids 1, 3, 6), 0 none proposed, 0 NOT JUDGED. An INSTANCE-ONLY fix cures the cited instance and leaves its class standing, so the items below give the skeptic's class-level fix instead.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intensity: light. The security and intent lenses were NOT run, so their classes were swept only through the checklist shares.
- Intent: 1 spec document was supplied as `specs`, beside the range's commit messages.
- Checklist: 44 items acquired by the harness from `--for-diff 152374bd13..f5aabdbc4bb461de7045cf85f46ff94811188f88`, each assigned to exactly one of 3 lenses: correctness 15, seams 15, verification 14.
- By design: the caller's byDesign was supplied.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 44 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

## Items

### H1 (HIGH, findings 1 and 3): a build's own unlanded `merge=ours` line hides that its merge dropped another build's landed edit

**Where:** `tools/push-main.sh@9cd6d054:1669`, the `git merge-tree` call in `check_merge_content`. The same unpinned call is at `tools/push-main.sh@9cd6d054:1746`, in the unnamed-merge rule of `resolve_commit_build`. Line 1746 predates this diff.

**What is wrong:** The check rebuilds the merge with `git merge-tree` and compares that tree with the merge's own. `git merge-tree` reads its merge attributes from the checked-out worktree's `.gitattributes`. Only the `check-attr` call at line 1673 is pinned to the advertised tip. So a build's own unlanded `<file> merge=ours` line applies to the reference merge too. With `merge.ours.driver=true`, the reference merge drops the other build's edit just as the real merge did, and the two trees are equal.

**How it was seen:** Two skeptics reproduced it on git 2.56.1.

1. The tip lands an edit to one line of a file.
2. This build's commit marks that file `merge=ours` and edits another line of it.
3. A plain `git merge` of the tip, under a subject naming this build, exits 0 without a conflict. The landed edit is gone.
4. `resolve_commit_build` prints `tFix`, this build's name. With the tip checked out, the same merge sha prints `unknown`.

**Consequence:** `--carry` and `--land` credit a merge that silently undoes another build's landed work. That is the hazard this unit exists to stop. The answer also depends on what is checked out. The comment at `tools/push-main.sh@9cd6d054:1714` and the spec at `memory/builds/aProvenMerge/spec/2026-12-24-spec-TOOL-aProvenMerge-1.md@89af32ce:126` both say a build cannot widen its own allowance in the landing that uses it, and that is false here. The accepted conflict limit does not cover this case, because under the tip's attributes the two edits merge without a conflict.

**Why the suite misses it:** F7x (`tools/push-main.test.sh@33a32755:983`) marks `src-seed.txt`, which only one side changed, so the merge driver never runs.

**Why HIGH and not BLOCKER:** the path is narrow. The build must mark a file `merge=ours`, unlanded, that another build also changed. `merge.ours.driver=true` is not rare, though: `check-wiring --fix` sets it, and this repository has it set.

**Fix (the skeptics' class-level fix):** Pin both reference merges to the advertised tip's attributes.

- Line 1669: `git --attr-source="$3" -c core.quotePath=false merge-tree --write-tree --name-only --no-messages "$4" "$5"`.
- Line 1746: `git --attr-source="$3" merge-tree --write-tree "$4" "$5"`.

Add one arm for a named merge and one for an unnamed merge. In both, set `merge.ours.driver=true` in the fixture. This build's commit marks a file `merge=ours` and edits a line that does not overlap the landed edit, in a file long enough for both edits to merge cleanly. Each arm must read `unknown` and `FOREIGN`, and each must be seen red on the unpinned call. Raise `FLOOR_ASSERTIONS` by two.

With line 1669 pinned, the skeptics' merge read `unknown` and honest named merges still read `tFix`. With line 1746 pinned too, the unnamed merge also read `unknown`. A git without `--attr-source` exits above 1, which already refuses.

The finders proposed pinning line 1669 alone. That cures the cited instance only: the same merge under a subject naming nothing still read `tFix`.

**Left-shift gate suggestion:** The two arms put this instance under the `push-main self-test` leg. For the class, add the checklist entry `verdict-reads-unpinned-git-settings`. Its question is: does a git call whose output decides a verdict read attributes or configuration that the graded party, or the machine, can set? A lint over `tools/push-main.sh` that refuses a `git merge-tree` without `--attr-source` would hold the narrower rule.

### M1 (MEDIUM, finding 2): a merge that puts a landed submodule pointer back is credited when that submodule is ignored

**Where:** `tools/push-main.sh@9cd6d054:1671`, the `git diff --no-renames --name-only` between the reference tree and the merge.

**What is wrong:** `git diff` honours submodule ignore settings, either `ignore = all` in `.gitmodules` or `diff.ignoreSubmodules`. With such a setting, a changed submodule pointer is not listed. The path list is empty, and line 1672 then passes the merge.

**How it was seen:** In a scratch repository with `ignore = all` for submodule `s`, the tip moved the pointer from `1111...` to `2222...`. A named merge that kept `1111...` read `tFix`.

**Consequence:** A merge that undoes another build's landed submodule bump keeps this build's name and can land. This repository has no `.gitmodules`, so the effect is limited to adopting projects whose submodules carry such a setting. The unnamed-merge rule compares tree ids and is not affected.

**Fix (judged SOUND by the skeptic):** Add `--ignore-submodules=none` to the `git diff` at line 1671, so every differing tree entry is listed whatever the repository or user configuration says. With it, the same merge read `unknown` and an honest named merge still read `tFix`.

**Left-shift gate suggestion:** Add an arm to `push-main self-test` whose fixture has a submodule entry with `ignore = all`. A named merge that keeps the old pointer must read `unknown` and `FOREIGN`. The class is the same as H1's, `verdict-reads-unpinned-git-settings`.

### M2 (MEDIUM, finding 4): no arm shows that a merge of this build's own unlanded unit stays credited

**Where:** `tools/push-main.sh@9cd6d054:1668`, the loop over the commits the second parent brings.

**What is wrong:** The only two arms that expect credit for a named merge, F7s (`tools/push-main.test.sh@33a32755:957`) and F7w (`tools/push-main.test.sh@33a32755:975`), both merge `origin/main`. That merge brings no unlanded commit, so the loop body never runs. The one arm that reaches the loop, F7v, expects a refusal. The spec's section 6 maps no arm to AC2 and does not say so. The ledger records AC2 as one observation by a scratch script.

**Consequence:** The code is correct today. A later edit that refuses every named merge bringing any commit would leave all eight arms green. Merging one's own unit into local main under a claiming subject is an ordinary honest merge, so its landing would be falsely refused. The finder staged that break with `[ -z "$out" ] || return 1` in place of the loop: the eight verdicts did not change, and the merge of the build's own unit went from `tFix` to `unknown`.

**Fix (judged SOUND by the skeptic):** Add a credit arm after F7s.

1. Make a commit `TOOL-tFix-3: unit` that adds a file, on a side branch off `origin/main^`.
2. Run `build_own`, then `write_loose_merge -m "merge: TOOL-tFix-3 the unit" <sha>`.
3. Call `check_own_merge`.

Its red is the staged break above. Raise `FLOOR_ASSERTIONS` by one.

**Left-shift gate suggestion:** The new arm puts the case under `push-main self-test`. The class is `fixture-passes-by-finding-nothing`. Its question here is: does the arm that shows a loop accepting its input give the loop any input?

### M3 (MEDIUM, finding 5): no arm holds `--no-renames`, though removing it lets a merge take away a landed file

**Where:** `tools/push-main.sh@9cd6d054:1671`, the `--no-renames` flag.

**What is wrong:** The flag decides a verdict. Without it, git's rename detection lists a moved file only at its new place. The spec gives the reason (`memory/builds/aProvenMerge/spec/2026-12-24-spec-TOOL-aProvenMerge-1.md@89af32ce:125`) but names no criterion or arm for it. None of the merges in F7s to F7z moves a file, and the ledger's staged breaks do not include the flag.

**Consequence:** The code is correct today. If a cleanup drops the flag, the suite stays green. A named merge that moves a landed shared file into `memory/builds/tFix/` would then show only a path in its own folder and be credited. In the skeptic's scratch repository that merge read `unknown` on the built code and `tFix` with the flag removed.

**Fix (judged SOUND by the skeptic):** Add a refusal arm.

1. Run `build_own`, then `write_loose_merge -m "$named" origin/main`.
2. `git mv` the landed, non-empty `src-seed.txt` into `memory/builds/tFix/`, and amend the merge.
3. Call `check_foreign_merge <arm> unknown`.

Its red is line 1671 without `--no-renames`. Raise `FLOOR_ASSERTIONS` by one.

**Left-shift gate suggestion:** The new arm puts the flag under `push-main self-test`. The class is `rule-stated-with-no-check-that-fails`.

### M4 (MEDIUM, finding 6): no arm holds the promise that a failed git read refuses

**Where:** `tools/push-main.sh@9cd6d054:1667`, and the same guard at lines 1663 and 1671. Each is `|| return 1` after a git call.

**What is wrong:** The function's comment says any failed read refuses, and the spec says "A failed read refuses, in every step" (`memory/builds/aProvenMerge/spec/2026-12-24-spec-TOOL-aProvenMerge-1.md@89af32ce:119`). No criterion covers it, and no arm makes a git call fail.

**Consequence:** The code is correct today: with a git call failing, the built check answered `unknown`. If an edit removes one of the guards, the check passes on a git failure and every arm stays green. The skeptics saw the following with a git wrapper returning 128 for one call:

| Guard removed, and its call failing | What was then credited |
|---|---|
| line 1663, the parent read | every merge tried, the octopus and the other build's included |
| line 1667, the commit list | the merge of another build's unlanded commit |
| line 1671, the diff | the merge that puts a landed file back |

**Fix (the skeptic's class-level fix):** Add an arm that puts a shim for `git` first on `PATH`. The shim exits 128 for one matching call and passes everything else to the real git. The suite already uses such a shim (`tk-bin`, near `tools/push-main.test.sh@33a32755:2586`). Run it three times on the F7s-shaped honest merge, failing in turn the call whose arguments include:

- `^@`, the parent read at line 1663;
- `--no-merges`, line 1667;
- `--no-renames`, line 1671.

Each time, the merge's own line must say `unknown` and `FOREIGN`. The arm's red is each guard removed in turn. Add a criterion to the spec for "a failed read refuses, in every step", and raise `FLOOR_ASSERTIONS` by the rows added.

The finder proposed the last two calls only. That cures the cited instance and leaves the guard at line 1663 with nothing to hold it.

**Left-shift gate suggestion:** The arm puts all three guards under `push-main self-test`. The class is `rule-stated-with-no-check-that-fails`.

review-shape kind=diff-review round=1 intensity=light at=synth raw=6 confirmed=6 refuted=0 merged=0 unverified=0 blocker=0 high=2 medium=4 low=0 agents=7 out-tokens=65046 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=2 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/push-main.sh@9cd6d054:1669 | high | high | confirmed | Reproduced with the two functions extracted from f5aabdbc, in a scratch repo with git 2.56.1 and merge.ours.driver=true, which this repo also sets. The tip changed line 18 of app.txt. The own commit added `app.txt merge=ours` and changed line 2. A plain named `git merge` exited 0 and left 0 landed lines, yet resolve_commit_build printed tFix. With the tip checked out, the same merge sha printed unknown, so the verdict depends on the worktree. Line 1669 passes no attribute source; only check-attr at 1673 is pinned to the tip. That contradicts the comment at 1714 and the spec at line 126, which say a build cannot widen its own allowance in the landing that uses it. The accepted conflict limit does not cover this, because under the tip's attributes the edits merge without conflict. F7x changes src-seed.txt on one side only, so the merge driver never runs there. Graded high, not blocker, because the build must mark a file that the tip also changed. Fix: with --attr-source at line 1669 the repro printed unknown and an honest named merge still printed tFix. It leaves the same unpinned merge-tree at line 1746, the unnamed-merge rule: the same merge with an unnamed subject still printed tFix, and printed unknown once 1746 was pinned too. Line 1746 predates this diff, so it bears on the fix verdict only. | instance | - | new:verdict-reads-unpinned-git-settings |
| 2 | correctness | tools/push-main.sh@9cd6d054:1671 | medium | medium | confirmed | Reproduced in a scratch repo whose .gitmodules sets ignore=all for s. The tip moved gitlink s from 1111... to 2222..., and a named merge kept 1111.... The extracted f5aabdbc code printed tFix, because the porcelain `git diff --name-only` at line 1671 listed nothing and line 1672 then returned 0. The call is new in this diff, and no stated limit covers it. Graded medium because this repo has no .gitmodules, so the effect is limited to adopting projects whose submodules carry such an ignore setting. Fix: with --ignore-submodules=none on that diff, the same merge printed unknown and an honest named merge still printed tFix. It is the only tree-to-tree diff in the check, and the unnamed-merge rule compares tree ids. | sound | - | new:verdict-reads-unpinned-git-settings |
| 3 | seams | tools/push-main.sh@9cd6d054:1669 | high | high | confirmed | Reproduced in a scratch repository on git 2.56.1 with merge.ours.driver=true, running the two functions extracted from push-main.sh at f5aabdbc. This build's commit added `z.txt merge=ours` and edited line 5, while the tip had landed v2 on line 1. The named merge exited 0 and left `v1 b c d mine`, so the landed v2 was lost. The plain merge-tree gave 8459022a, equal to the merge's own tree. The one pinned with --attr-source at the tip gave aed3735b. With the merge checked out, resolve_commit_build answered tFix; with the tip checked out, the same merge answered unknown. So line 1669 reads the worktree's attributes while check-attr is pinned to the tip, and the comment and spec section 4 claim that a build cannot widen its own allowance is false. .gitattributes in this repository names check-wiring --fix as what sets the driver to true, and the driver reads true here. No listed limit covers this: z.txt is not generated at the tip and did not conflict. The path is narrow, since it needs an unlanded merge=ours line on a file another build changed, hence high. Fix: with --attr-source added, the merge answered unknown from both checkouts, and honest named merges of the tip and of an own unit stayed tFix. It leaves the twin call in resolve_commit_build (line 1746) unpinned: the same tree under a subject naming nothing still answered tFix with the fix applied. That call is unchanged from the base, but it is the same class and the same bypass. | instance | - | new:verdict-reads-unpinned-git-settings |
| 4 | verification | tools/push-main.sh@9cd6d054:1668 | medium | medium | confirmed | The arms are as described. F7s and F7w are the only check_own_merge calls and both merge origin/main, so the rev-list of condition 2 is empty and its loop never runs. F7v reaches the loop and expects a refusal. F7z is an octopus and is refused earlier. Spec section 6 maps arms to AC1 and AC3 to AC10 and explains only the missing arm for AC9's quoted name; AC2 has none, and the ledger records it as one observation of `--carry`. I replaced the loop line with `[ -z "$out" ] \|\| return 1` in a scratch copy. A named merge of the default branch stayed tFix, while a named merge of this build's own unit commit went from tFix to unknown. So a regression that falsely refuses an ordinary honest merge would leave the F7s to F7z credit arms green. The shipped code handles the case correctly today, so this is a contained coverage gap. I did not run the suite. Fix: the proposed arm drives the loop's accepting side, and that same staged break turns its verdict to unknown. write_loose_merge -m and check_own_merge already support it. | sound | - | class:fixture-passes-by-finding-nothing |
| 5 | verification | tools/push-main.sh@9cd6d054:1671 | medium | medium | confirmed | I ran check_merge_content and resolve_commit_build, cut from f5aabdbc, in a scratch repository. A named clean merge of the tip, amended to move the landed src-seed.txt into memory/builds/tFix/, reads unknown on the built code and tFix once ` --no-renames` is removed. The honest, reverted, other-build and octopus merges kept their verdicts. In the test diff, no merge in F7s to F7z moves a file. The spec only gives the flag's reason in section 4, with no criterion or arm, and the ledger's list of breaks does not include it. The shipped code is correct, so the effect is a missing regression check: medium. The fix is sound: src-seed.txt is landed, non-empty (`echo seed`, line 638) and outside the build folders, so an exact rename is detected without the flag. By the probe, the arm is red without the flag and green with it. | sound | - | class:rule-stated-with-no-check-that-fails |
| 6 | verification | tools/push-main.sh@9cd6d054:1667 | medium | medium | confirmed | I ran the extracted functions in a scratch repository with a git wrapper returning 128 for one call. The built code answered unknown for every merge when the rev-list or the diff failed. With the rev-list guard removed and rev-list failing, the merge of another build's unlanded commit read tFix. With the diff guard removed and the diff failing, the reverted merge read tFix. With git healthy, both mutants gave the built code's verdicts. No arm in F7s to F7z makes a git call fail, and no criterion covers the spec's 'A failed read refuses, in every step'. The shipped code is correct, so the effect is a missing regression check: medium. The fix works for the two cited guards, and the suite already uses a PATH git shim (tk-bin, line 2585). It leaves a third guard of the same class unheld: `parents=$(git rev-parse "$1^@") \|\| return 1` at line 1663. With that guard removed and the call failing, all five of my merges read tFix, the octopus and the other build's included. | instance | - | class:rule-stated-with-no-check-that-fails |
