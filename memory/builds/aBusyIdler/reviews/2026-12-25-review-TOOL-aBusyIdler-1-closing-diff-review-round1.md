**Serves:** diff-review TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-4
**Caused-by:** TOOL-aBusyIdler-1

# aBusyIdler: closing Tier-2 diff review of units 1, 2 and 4, round 1

Tier-2 · 2026-12-25 · adversarial fan: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds unit TOOL-aBusyIdler-1 alone, because main was merged into the branch between units. The review also covers two single commits that are already ancestors of the base: `c5816212eb` (TOOL-aBusyIdler-2, the policy reader keeps each successful read) and `9e97885ec0` (TOOL-aBusyIdler-4, `read_first_commit_date` starts its rename walk at the commits that add the path). Every line ref in the items is pinned to its blob at the reviewed sha `51efbf7a`.

**Reviewed range:** `51480bfacc99a5bb8922aed006984c26d7d193e8...51efbf7a7ec8b9fe89e0c92f826e974c937a4bfc`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. Eleven confirmed findings make six items, all MEDIUM.

- Three items concern unit 1. Its new close rule is contradicted by older copies of the commit list, omits a step a gate demands, and drops the bound its design set on repeat comparisons.
- Three items concern unit 4. Its date reader can lose its answer under one git setting, its comment claims a complete list of differences that is not complete, and no committed test holds the property it added.
- No finding concerns unit 2.

Item 4 bears on the security model. Under signed commits and a non-default git setting, one refusal is lost. This repository does not meet those conditions, but a project that installs the kit can.

This synthesis ran no gate and no probe. Observed results below come from the finders and skeptics, as each item says.

## Review shape

Intensity full, raw 14, confirmed 11, refuted 1, merged 2, unverified 0 (0 uncertain), precision 0.93.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 4 | 1 | 1 | 2 | 0 | 0 | 0.75 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 6 items, 0 BLOCKER, 0 HIGH, 6 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 11 findings, 0 blocker, 0 high, 9 medium (ids 1, 2, 3, 4, 7, 9, 11, 12, 13), 2 low (ids 10, 14).
The tallies differ because item 1 holds four findings, and items 2 and 5 hold two each.
Every finding keeps its binding grade.
The one refuted finding shown, id 8, says the attended build route was not given the comparison rule. No confirmed finding makes that claim, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 2 duplicate refutations counted as merged confirmations (ids 5 and 6, both duplicates of id 4), 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 6 judged sound, 0 judged unsound, 5 judged instance-only, 0 with none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 2 re-graded by the skeptic (id 4 from low to medium, id 10 from medium to low).
- Unverified findings: 0 answered uncertain, 0 with no usable verdict.
- Lens notes were supplied for all five lenses. Three spec documents were supplied as `specs`.
- Checklist: 21 items, each assigned to one of the 5 lenses (security 5, correctness 4, seams 4, verification 4, intent 4). By design: the caller's byDesign.

## Items

### Item 1 · MEDIUM · Older copies of "a unit takes two commits" contradict the new close rule (ids 4, 7, 10, 13)

**Where:**
- `tools/unattended/VERBS.template.md@2ccf57ee:1675` and `tools/unattended/VERBS.template.md@2ccf57ee:1683`, with the same bytes in the render `memory/guides/UNATTENDED-VERBS.md@2ccf57ee:1683`
- `help/deviation-close.md@43da6dc2:64` and `help/deviation-close.md@43da6dc2:74`
- `memory/guides/BUILD-METHOD.md@079c97c7:190`, from `tools/memory-tree/BUILD-METHOD.template.md@c72c7346:190`
- the updated copy: `help/parallel-passes.md@ae588001:42`

**What is wrong.** Unit 1 adds a rule: a unit with nothing left to build closes in one records commit, with no pass and no `Pass:` trailer. Only `help/parallel-passes.md` had its list of exceptions extended, from four cases to five. The verbs guide and `help/deviation-close.md` still say "Four cases", and none of the four is this one. All of the older copies, M6 of the build method included, say without this exception that a unit takes two commits and that its CLOSED status goes in a `Pass: none` commit. Spec section 4 of unit 1 says M6 needs no edit because its list of passes is closed. It does not consider M6's two-commits sentence.

**Consequence.** A run that follows an older copy closes the satisfied unit with `Pass: none`. That is the trailer the new rule warns about: `next:` then offers the closed unit again as READY. Five agent types carry the M6 text and not the M2 pointer: `gov-builder`, `gov-reviewer`, `gov-skeptic`, `gov-synthesizer` and `gov-tester`. The effect is contained, because the new rule states the exception and the trap, and the harm is a wrong `next:` offer.

**Grades.** Ids 4, 7 and 13 are medium. Id 10 is low: its skeptic judged that the new bullet in the same section already tells the reader the right act.

**Fix.** Make all of these edits together:
1. In `tools/unattended/VERBS.template.md`, change "Four cases stand beside it" to "Five cases stand beside it". Add the case: a unit with nothing left to build takes one records commit with no `Pass:` trailer, and no pass commit. Render `memory/guides/UNATTENDED-VERBS.md`.
2. Make the same change in `help/deviation-close.md`.
3. In `tools/memory-tree/BUILD-METHOD.template.md`, M6, change "fix passes aside" to "fix passes and a unit with nothing left to build (M2) aside". In the M2 pointer, write "closes in an untrailed records commit". Render `memory/guides/BUILD-METHOD.md` and the agent types that carry the M6 text. The guide is 31558 bytes (PINNED 2026-12-25) against its cap of 31744, so both edits fit.

The skeptic judged id 4's fix sound for the copies of the four-case list. It judged the finders' fixes for ids 7, 10 and 13 instance-only: each cures its own copy and leaves another standing. The list above is the skeptics' class-level fix.

**Left-shift gate.** Give the list of exceptions one owner and have the other pages link to it, so the `one-owner` leg has a single home to protect. Until then, a small arm in `kit/dogfood doc parity` can compare the case count across the pages that state it.

### Item 2 · MEDIUM · The close rule never asks for the fold, so a close made as written can fail the closing bar (ids 2, 11)

**Where:**
- `tools/unattended/VERBS.template.md@2ccf57ee:1535`, and its render `memory/guides/UNATTENDED-VERBS.md@2ccf57ee:1535`
- `help/parallel-passes.md@ae588001:126`
- the check it meets: `tools/memory-tree/deviation_join.py@61f3d9b8:953`

**What is wrong.** The rule lists what the closing commit holds: the acceptance ledger, one deviation record per changed name, the spec's CLOSED header and the rendered indexes. It does not say to fold each deviation record into the spec, which means a rev bump and a section 9 line that names the record. It also does not say which hand-off value the record carries. The spec's table "What each check answers" omits the leg that checks this, and the fixture closes of AC4 to AC8 carried no deviation record, so the case was never observed.

**Consequence.** `read_unfolded_records` returns every `spec-to-code` record of a build opened on or after 2026-12-14 while the spec's rev is still at or below the rev the record departs from. Each one reds the leg `routed commits name a specced unit`. A unit satisfied "under another name", which the rule explicitly allows, therefore passes every check at its commit and fails at the closing bar and the push. In the usual route the unit harness asks for the fold. This route has no harness return, so nothing asks. The effect is contained: the failure names the record and the remedy. A record handed off as `spec-revised` is not read by that function, but the rule does not say to use one.

**Fix (judged sound).** In the template, its render and `help/parallel-passes.md`, say that where the closing commit holds a deviation record, the same commit moves the spec's header one rev and adds a section 9 line naming the record. It does so by `build_records.py fold` or by the spec writer, because the fold verb declines `spec-to-code` records. Name the hand-off the record carries. Add the routed-commits leg to the spec's table.

**Left-shift gate.** An arm in `routed-commits selftest`: close a fixture unit of a cutoff build with one `spec-to-code` record and no rev bump, and see the leg red. Add the fold and see it green.

### Item 3 · MEDIUM · The shipped rule asks for a full comparison before every dispatch (id 12)

**Where:** `tools/unattended/VERBS.template.md@2ccf57ee:1520`, its render `memory/guides/UNATTENDED-VERBS.md@2ccf57ee:1520`, and `help/parallel-passes.md@ae588001:116`. The bound it lost is at `memory/builds/aBusyIdler/spec/2026-12-24-spec-TOOL-aBusyIdler-1.md@0e68fe62:121`.

**What is wrong.** The rule says that before a spec is rewritten or a unit dispatched, an agent reads every unit that is neither CLOSED nor WONTDO against one sha. The design bounded this: one comparison takes the whole remaining set, and later only a unit that was corrected, or whose paths moved, is read again. That bound is in the spec and not in the guide or the help page. The guide narrows a repeat only for a small edit and for moved paths at the close.

**Consequence.** Read as written, every dispatch owes a new comparison of all remaining units, plus the main loop's gate observations at a new sha. That includes units already sorted as real builds whose paths did not move. The result is wasted time and not a wrong answer, but it works against a build whose purpose is less waiting.

**Fix (judged sound).** Add the design's bound to the bullet: one comparison takes the whole remaining set, and a later one reads only the units that were corrected or whose named paths moved since the last compared sha. With none of either, the earlier record stands. Put the same bound in the rendered guide and the help page. The M2 pointer defers to the guide and needs no change.

**Left-shift gate.** No existing leg compares a spec's design with the text it ships. Add a bug-class checklist entry: when a unit's product is text, each limit in the spec's design section is found in the shipped text, or the spec says why it is left out.

### Item 4 · MEDIUM · The date reader answers nothing when git prints signatures into its input (id 1)

**Where:** `tools/unattended/lib-unattended.sh@879b3d37:2542`, with the `GIT` wrapper at `tools/unattended/lib-unattended.sh@879b3d37:63`.

**What is wrong.** Unit 4 pipes the output of one `git log --format=%H` into a second `git log --stdin` as revisions. Neither call pins `log.showSignature=false`. With that setting on and a signed commit among those that add the path, git prints signature text into the first output. The second `git log` stops at that text, its error is hidden by `2>/dev/null`, and the function prints nothing. The old single walk was not harmed, because the text came before each date and `tail -1` still took the last date.

**Consequence.** An empty date loses a refusal. `tools/unattended/check-unattended.sh@07a9b495:2934` raises refusal 15, for a LANDED record that names no anchor kind, only when the date is not empty. Otherwise it goes on as if the anchor were `remote`. In the other direction, `--settle` (`tools/unattended/unattended.sh@35178c2a:11888`) refuses a legacy ABORTED record as `first committed never`. It needs signed commits plus a non-default setting. This repository has no signed commit, so the defect reaches projects that install the kit and not this tree. The finder and the skeptic each showed the failure with simulated signature text (`fatal: bad revision`, rc 128). Neither used a real signed commit.

**Fix (judged sound).** Add `-c log.showSignature=false` to the `GIT` wrapper, which covers both halves of the pipe and the kit's other log reads through it. `tools/codebase-map/map_diff.py@05559427:194` and `tools/lib/commit_trailers.py@b7db46c7:12` already pin the setting for the same reason.

**Left-shift gate.** An arm in `tools/unattended/check-unattended.test.sh`: a scratch repository with a signed commit that adds the path and `log.showSignature=true`, asserting the reader still prints the add's date. See it red on the current line first.

### Item 5 · MEDIUM · The comment and the spec claim one remaining difference from the old walk, and there are more (ids 3, 14)

**Where:** `tools/unattended/lib-unattended.sh@879b3d37:2533`, and section 4 of the spec at `memory/builds/aBusyIdler/spec/2026-12-24-spec-TOOL-aBusyIdler-4.md@de82c861:87`.

**What is wrong.** The comment calls a merge that joins a line of history lacking the path "THE DIFFERENCE THAT IS LEFT". The spec names only that shape too. At least two others give another date:

| History of the path | Walk from HEAD | New walk | Basis |
|---|---|---|---|
| a merge of two lines that both add the path, each by renaming a different file | 2026-01-10 | 2026-01-01 | observed by the skeptic in a scratch repository |
| the same shape with the source dates swapped | 2026-01-01 | 2026-01-05 | observed, as above |
| no merge: added, removed, then added again, with commit dates out of order | 2026-01-01 | 2026-01-05 | observed, as above |

Id 14 derived the no-merge shape from git's walk order: `git log --stdin` takes its starting commits by committer date and not by ancestry. In that finding's own example its skeptic expects the new walk to print 02-10, where the finder said 02-01. The two walks differ either way. Id 3's explanation is also partly wrong: the old walk visits both renames, and adding `--full-history` to it does not change its answer. The observed difference stands.

**Consequence.** The date can move earlier, which exempts a record that a cutoff check graded before, or later. This answers the review's live question for unit 4: yes, other history shapes give another date. No tracked record is affected: the spec found the same date from both walks on all 156 records (PINNED 2026-12-24). The harm is that a reader trusts a complete list that is not complete.

**Grades.** Id 3 is medium. Id 14 is low: its shape needs commit dates that run backwards, and the finder found none in this repository.

**Fix.** Keep the code and stop claiming one remaining difference. In the comment and in the spec's section 4, state the general condition: the walks can differ wherever the path has more than one add, or where a merge joins a line that lacks it, and the date can then be earlier or later. Name the three observed shapes: a merge joining a line that lacks the path, a merge of two lines that both add it, and a remove and re-add with commit dates out of order. Add a fixture arm for each that compares both walks.

This is the skeptics' class-level fix. The finders' proposals cure one shape each: id 3's covers the merge of two adding lines, and id 14's names the skewed dates in the comment alone. Id 14's skeptic also offers an ordering flag (`--date-order` or `--topo-order`) on the second `git log`, only after a scratch run shows that it gives HEAD's date on that shape and keeps the answers of the spec's table. That was not run.

**Left-shift gate.** The three fixture arms above, in `tools/unattended/check-unattended.test.sh`, each comparing the reader with a walk from HEAD and stating the difference it expects. Item 6 needs arms in the same place, so write them together.

### Item 6 · MEDIUM · No committed test holds the property unit 4 added (id 9)

**Where:** `tools/unattended/lib-unattended.sh@879b3d37:2542`. The arms that assert the reader's date are at `tools/unattended/check-unattended.test.sh@8d171a9c:1896`, `tools/unattended/check-unattended.test.sh@8d171a9c:6974`, `tools/unattended/check-unattended.test.sh@8d171a9c:6989` and `tools/drift-audit/selftest.py@e1a1df42:4295`.

**What is wrong.** The walk starts at every commit that adds the path, because one add alone gives a wrong answer on two histories. Every committed fixture holds a path with exactly one add. With one add, "every add" and "the oldest add" are the same start. Spec section 6 says the existing arms already hold the reader's answers. That is not true of this property. The two histories were seen only in the uncommitted scratch run of AC3.

**Consequence.** A later simplification, such as piping the adds through `tail -1`, stays green. The reader could then print nothing, which callers read as a new record, or a date on the other side of a cutoff. The shipped code answers both histories correctly today. The mutation results come from the AC3 ledger and from reading the fixtures. The skeptic could not run them.

**Fix (judged sound).** Beside the tFloor arm in `tools/unattended/check-unattended.test.sh`, add the two histories of AC3 with pinned committer dates:
- A path added 2026-02-01, removed in its own commit, and added again 2026-04-01 as a copy of a file added 2026-01-01 must read 2026-01-01.
- A path that first enters inside a merge commit on 2026-02-01, is removed, and is added again 2026-04-01 must read 2026-04-01.

Assert both with `nofloor`, or on a name other than `RUN.md`, so the floor cannot hide the walk. See the first arm red with `| tail -1` after the list of adds, and both red with the walk started at the oldest touch.

**Left-shift gate.** The two arms are the gate. That suite is not a leg of the merge bar, and its run is owed until the owner types `slow suites:`, so these arms protect only a close where it is run.

## Where the fixes land

| Item | Unit | Files changed by hand |
|---|---|---|
| 1 | TOOL-aBusyIdler-1 | `tools/unattended/VERBS.template.md`, `help/deviation-close.md`, `tools/memory-tree/BUILD-METHOD.template.md` |
| 2 | TOOL-aBusyIdler-1 | `tools/unattended/VERBS.template.md`, `help/parallel-passes.md`, the unit's spec |
| 3 | TOOL-aBusyIdler-1 | `tools/unattended/VERBS.template.md`, `help/parallel-passes.md` |
| 4 | TOOL-aBusyIdler-4 | `tools/unattended/lib-unattended.sh`, `tools/unattended/check-unattended.test.sh` |
| 5 | TOOL-aBusyIdler-4 | `tools/unattended/lib-unattended.sh`, `tools/unattended/check-unattended.test.sh`, the unit's spec |
| 6 | TOOL-aBusyIdler-4 | `tools/unattended/check-unattended.test.sh` |

Every disposition below uses the `new:` form, because this run was handed no class slug. Four of the six slugs are names that earlier reviews in this repository already use: `parsed-git-output-under-ambient-config`, `amendment-leaves-its-other-half-standing`, `observed-by-claim-no-arm-discharges` and `restated-rule-drops-its-other-arms`.

review-shape kind=diff-review round=1 intensity=full at=synth raw=14 confirmed=11 refuted=1 merged=2 unverified=0 blocker=0 high=0 medium=9 low=2 agents=11 out-tokens=91581 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/unattended/lib-unattended.sh@879b3d37:2542 | medium | medium | confirmed | I read tools/unattended/lib-unattended.sh@879b3d37:2542 and the GIT wrapper at :63, which pins only core.useReplaceRefs and advice.graftFileDeprecated. Commit 9e97885ec0 introduced the pipe; the old single walk ended in `tail -1`, so signature text printed before the date did no harm. I re-ran the probe: a clean sha on --stdin gives 2026-12-23, and the same sha after a `gpg: Signature made x` line gives `fatal: bad revision`, rc 128, which the function hides with 2>/dev/null. An empty answer skips refusal 15 at tools/unattended/check-unattended.sh@07a9b495:2934-2937, which needs `-n "$fcommit"`, and falls through to ak=remote. It also makes --settle refuse with `first committed never` (tools/unattended/unattended.sh@35178c2a:11888). tools/codebase-map/map_diff.py@05559427:194 and tools/lib/commit_trailers.py@b7db46c7:12 already pin this setting because it prints into stdout. I did not produce a real signed commit. Medium: it needs signed commits plus a non-default setting, and this repository does not set log.showSignature. The fix is sound: the pin on the wrapper covers both halves of the pipe and the kit's other GIT log reads, and only removes output no reader wants. | sound | - | new:parsed-git-output-under-ambient-config |
| 2 | correctness | memory/guides/UNATTENDED-VERBS.md:1535 | medium | medium | confirmed | UNATTENDED-VERBS.md:1535-1537 lists the closing commit as the ledger, one deviation record per changed name, the CLOSED header and the rendered indexes. Neither it nor help/parallel-passes.md:126-128 mentions a fold, a rev bump or which hand-off the record takes. tools/memory-tree/deviation_join.py@61f3d9b8:953 read_unfolded_records returns every spec-to-code record of a cutoff build whose spec header rev is still <= the departed rev, and read_host_lines adds that count to its findings, which reds the leg. The fold order in help/deviation-close.md is tied to a committed unit-harness return, and this route has none. So a close made as the rule says, with a spec-to-code record, reds at the closing bar and the push. It is not certain for every such close: a record handed off as spec-revised is not read by that function, but the rule does not say to use one. Effect contained: the failure line names the record and the remedy, so it is a late red and not a wrong landing. The fix is sound: a rev bump in the same commit clears the predicate, and it names both the fold verb and the spec writer, which is needed because the verb declines spec-to-code records. | sound | - | new:procedure-omits-a-step-its-gate-demands |
| 3 | correctness | tools/unattended/lib-unattended.sh@879b3d37:2533 | medium | medium | confirmed | The role guard refused me a new fixture, so I ran both walks read-only over repositories already in the scratchpad that hold this shape. In u4/lax (side renames x to b, main renames a to b, the merge keeps one) the old walk gives 2026-01-10 and the new one 2026-01-01. In u4/par, with the source dates swapped, old gives 2026-01-01 and new 2026-01-05. Both parents of the merge hold b, so this is not the one difference the comment at tools/unattended/lib-unattended.sh@879b3d37:2533 and spec section 4 name, a merge joining a line that lacks the path. The date moves both ways, as claimed. The stated mechanism is partly wrong: the old walk visits both renames, and gives the same date with --full-history added, but the observed difference stands. Medium: rare shape, and the spec reports no difference on the 156 tracked records. The fix covers only this shape. u4/skew1 has no merge at all: b is added, removed and added again, with an out-of-order commit date. It also differs, old 2026-01-01 and new 2026-01-05, and dropping --full-history still gives 2026-01-05 there. After either branch of the fix, the comment's claim of a single remaining difference would still be false. | instance | - | new:comment-claims-a-complete-list |
| 4 | correctness | help/parallel-passes.md:42 | low | medium | confirmed | Re-ran the grep at 51efbf7a7e. help/parallel-passes.md:42 reads 'Five cases stand beside the two commits'; the diff raised it from four. VERBS.template.md:1683, UNATTENDED-VERBS.md:1683 and help/deviation-close.md:74 still read 'Four cases', and none of their four bullets is the close of a satisfied unit. Both of those lists put the CLOSED status in a `Pass: none` commit. The new close bullet in the same verbs guide says such a unit takes no pass and no `Pass:` trailer, because `Pass: none` makes `next:` offer the closed unit again. I took that effect from the guide's and help page's own text and did not re-derive it from position.py. The diff introduced the contradiction, and nothing in the by-design list covers it. It is contained: the close bullet and the dispatch bullet ('except the records commit that closes a unit with nothing left') both state the exception, and the harm is a stale `next:` offer. The fix covers every stale copy of the four-case list. BUILD-METHOD.md:190 has the short 'two commits' sentence but no case list, and M2 of that guide now states the exception. | sound | - | new:amendment-leaves-its-other-half-standing |
| 5 | seams | tools/unattended/VERBS.template.md:1683 | medium | - | refuted | duplicate of id=4. The claim is true: VERBS.template.md:1675-1688 still says 'A unit takes two commits', with `Pass: none` and 'Four cases stand beside it', against the new close bullet above it. Id 4 cites the same line, the same contradiction and the same consequence. This fix changes only the verbs template and its render, so help/deviation-close.md:74 would stay at four cases. | instance | - | - |
| 6 | seams | help/deviation-close.md:74 | medium | - | refuted | duplicate of id=4. The claim is true: help/deviation-close.md:64-81 still says two commits, its table puts the CLOSED status in the `Pass: none` commit, and it lists 'Four cases', while help/parallel-passes.md:42 now lists five. Id 4 already names this line and includes this edit in its fix. This fix changes only the help page, so the same list at VERBS.template.md:1683 and its render would stay at four cases. | instance | - | - |
| 7 | seams | memory/guides/BUILD-METHOD.md:190 | medium | medium | confirmed | BUILD-METHOD.md:190-192 says a unit takes two commits with only fix passes excepted, and that the CLOSED status rides a `Pass: none` records commit. The new M2 pointer (line 63) closes a unit in one records commit that is no pass and does not mention the trailer. The base had no such exception, so this diff introduced the contradiction. Spec section 4 waves M6 through on its pass list alone and does not address this sentence. The consequence is real: position.py#derive_unit_step returns `designed` when no pass commit is attributed to the unit, and the spec's scratch run shows `Pass: none` making `next:` re-offer the closed unit. A grep finds the M6 sentence in exactly the five agent types named. The effect is contained because the pointer sends the reader to the verbs guide, which states the trailer rule. The fix is only partial: UNATTENDED-VERBS.md about line 1675 (from VERBS.template.md) carries the same unqualified sentence, 'A unit takes two commits, fix passes aside', with a closed list of 'Four cases stand beside it'. The help page was moved to 'Five cases', but the guide was not, and the proposed fix leaves it standing. | instance | - | new:amendment-leaves-its-other-half-standing |
| 8 | seams | memory/guides/BUILD-METHOD.md:63 | low | - | refuted | The skill does route to the rule. .claude/skills/build/SKILL.md:10-11 says it is a router, that the procedure is BUILD-METHOD.md, to be read WHOLE before stage 3, and that the method 'wins any difference'. The M2 pointer is in that file and names the verbs guide section, so an attended session following the skill from the top is given the comparison before any dispatch. The hosted steps omit it but do not contradict it. The skill text is unchanged from the base, and the claimed effect is only the pass cost that already existed, not a wrong result. | sound | - | - |
| 9 | verification | tools/unattended/lib-unattended.sh@879b3d37:2542 | medium | medium | confirmed | I read every committed site that asserts this reader's date. The arms at tools/unattended/check-unattended.test.sh@8d171a9c:1896-1907 use write_rot_archive, which does git mv plus a rewrite of RUN.md in one commit, so each archive has one add. Line 6974 reads a single-add archive. Lines 6989-6991 read tFloor/RUN.md, rotated and rewritten in one commit, so git records M and there is one add. drift-audit/selftest.py uses the same one-commit rotation. No fixture queries a path that was added twice, or one that first entered in a merge. With a single add, 'every add' and 'the oldest add' are the same start, so a `\| tail -1` regression passes every arm. The unit's own AC3 ledger shows the wrong answers those starts give (2026-02-01, or nothing), and the scratch repository that showed them is not committed. Spec section 6's statement that the existing arms already hold the reader's answers is therefore untrue of the property this unit added. Shipped behaviour is correct today, so the effect is contained to a later edit. My own scratch reproduction was blocked by the write guard, so the mutation results rest on the ledger and on reading the fixtures. The proposed fixtures match the ledger's outcomes: the first history reds under the oldest add, and both red under the oldest touch. `nofloor` or a non-RUN.md name keeps the floor out of the reading. | sound | C9 | new:observed-by-claim-no-arm-discharges |
| 10 | verification | tools/unattended/VERBS.template.md:1683 | medium | low | confirmed | Re-ran the grep. 'Four cases stand' is still at tools/unattended/VERBS.template.md:1683, its render memory/guides/UNATTENDED-VERBS.md:1683, and help/deviation-close.md:74, while this diff moved the sibling list at help/parallel-passes.md:42 to 'Five cases' and added the satisfied unit. So the diff made the other copies incomplete. The claimed consequence is weak. The new bullet at 1533-1540, in the same section, says the close is its own records commit with no `Pass:` trailer and why `Pass: none` fails, and the sentence near 1553 carries the exception. The list at 1675 describes a unit that has a pass commit. An agent reading the section is therefore told the right act explicitly, and what remains is an inconsistency in the text. The fix cures the three list copies. It leaves the same unqualified claim, 'A unit takes two commits' with CLOSED status under `Pass: none`, in M6 at tools/memory-tree/BUILD-METHOD.template.md:190, its render, and the role files that carry that slice. | instance | C4 | new:amendment-leaves-its-other-half-standing |
| 11 | intent | tools/unattended/VERBS.template.md:1535 | medium | medium | confirmed | The bullet lists 'one deviation record per changed name, the spec's CLOSED header and the rendered indexes' and names no rev bump or section 9 line. help/parallel-passes.md has the same list. deviation_join.py#read_unfolded_records reports every `spec-to-code` record of a cutoff build whose spec header rev is <= the rev it departs from. read_host_lines adds that count to the findings the host folds into its exit, and help/deviation-close.md says each such line reds the `routed commits name a specced unit` leg at the close's bar and the push. DEVIATION_BUILDS_CUTOFF is 2026-12-14, so current builds are covered. The usual fold prompt comes from a unit-harness pass return, and this route has no pass, so nothing else reminds the run. The spec's check table omits this leg, and AC4 to AC8 stage a ledger only. The effect is contained: a late red at the bar whose message names the remedy. The proposed fix puts the fold in the same commit in both texts, names the hand-off and probes the leg, which cures the class. | sound | - | new:procedure-omits-a-step-its-gate-demands |
| 12 | intent | tools/unattended/VERBS.template.md:1520 | medium | medium | confirmed | The shipped bullet opens 'Before a spec is rewritten or a unit dispatched, COMPARE the remaining specs' and says the agent 'reads every unit that is neither CLOSED nor WONTDO against one sha'. The only narrower re-reads it states are for a small edit ('compare that unit again') and for moved paths at the close. The spec's section 4, 'Why the comparison can run again', says the rule holds each time and that 'only a unit that was corrected, or whose paths moved, is read again alone'. That limit is absent from VERBS.template.md, the M2 pointer and the new section of help/parallel-passes.md. Read literally, each dispatch owes a full comparison, including units already sorted as real builds whose paths did not move. The cost is wasted time, not a wrong result, so it is contained, but it works against the build's purpose. The fix ships the design's own bound in the guide, its render and the help page. The M2 pointer defers to the guide, so it needs no change. | sound | - | new:restated-rule-drops-its-other-arms |
| 13 | intent | tools/unattended/VERBS.template.md:1675 | medium | medium | confirmed | Re-ran the grep and read each place. VERBS.template.md:1675-1688 still says 'A unit takes two commits, fix passes aside', puts the CLOSED status in a 'Pass: none' records commit, and lists 'Four cases' without the satisfied unit. help/deviation-close.md:64-81 repeats the two commits and the four cases. BUILD-METHOD.md:190-193 states the same two commits with no exception. This diff added the opposite rule at VERBS:1533-1540 (one records commit, no Pass: trailer), amended only the trailer sentence near line 1553, and moved only help/parallel-passes.md:42 to 'Five cases'. So the diff introduced the contradiction. Spec 1 line 114 says M6 needs no edit because its list of passes is closed; that does not address M6's two-commits paragraph or the other two places. The consequence is contained: the new rule spells out the exception and the trap, and a wrong trailer only makes `next:` offer a closed unit again. Fix: it covers the guide bullet and the help page, but leaves M6 conditional on the byte cap. It also omits M6's template source and the five rendered agent types (gov-builder, gov-reviewer, gov-skeptic, gov-synthesizer, gov-tester) that carry the paragraph. | instance | - | new:amendment-leaves-its-other-half-standing |
| 14 | intent | tools/unattended/lib-unattended.sh@879b3d37:2533 | low | low | confirmed | Derived from the code and git's documented walk order; not run, because a scratch repository means writing files and this pass writes none. The pipeline at lib-unattended.sh hands every add to `git log --stdin --follow` with no ordering flag, so git pops the starting commits by committer date, not by ancestry. In the finding's linear example p's first add (02-10) and q's add (02-05) pop while the followed path is still p, before the copy dated 02-01. q's add therefore prints nothing. From HEAD the copy is met first, the path switches to q, and q's add prints 02-05. The two walks differ on a history with no merge, so 'THE DIFFERENCE THAT IS LEFT is a merge' is incomplete, and so is spec section 4, which names only the merge shape. One detail of the finding looks wrong: the copy, followed as a rename or copy, is not status A and is filtered out, so the new walk should print 02-10 rather than 02-01. The difference stands either way. Practical effect is nil today: it needs committer dates running backwards plus a remove and re-add as a copy, and the finder reports no backwards-dated commit here. Fix: naming the case in the comment leaves the same incomplete statement in spec section 4. | instance | - | new:comment-claims-a-complete-list |
