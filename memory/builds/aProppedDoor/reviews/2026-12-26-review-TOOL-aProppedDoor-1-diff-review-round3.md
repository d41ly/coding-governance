**Serves:** diff-review TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8
**Caused-by:** TOOL-aProppedDoor-1

# aProppedDoor — Tier-2 closing diff review, round 3

*2026-12-26. Subject: the repair of round 2's 15 items, and nothing else. The question was whether each repair closes
its item, and what the repair itself breaks. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis
gov-synthesizer.*

**Range reviewed: `9d8232950b7f4ef63d9d7a4db079730f2722d09e...0230aa8520ece9ec9fb9af8102d6fde622bc6594`**

**Round: 3, the last.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER. The 11 confirmed findings describe 8 defects: one HIGH, six MEDIUM and one LOW.

The HIGH item is lost data on a narrow path. The repair of round 2's item 6 sets a user's edit aside as bytes only, so
where the path is a symlink the edit is written back into the link's target (item 1).

Four MEDIUM items are behaviour these repairs changed or left half repaired:

- a registry row another process adds is committed as the verb's own (item 2);
- check 123 lets through a commit that undoes work landed only locally (item 3);
- taking back a stray registry row is still refused (item 4);
- a rewritten attendance ref leaves the background wait running to its ceiling (item 5).

The other two MEDIUM items are missing arms over code that is correct today (items 6 and 7).

The harness records this round as NON-CONVERGENT: rounds 1, 2 and 3 count 7, 2 and 2. The round limit is 3, so no
further round of this review reads the fixes of these items. The arm each item asks for is what will show them.

Every item was established by reading the code, and none was executed.

## Review shape

Intensity full, raw 16, confirmed 11, refuted 4, merged 1, unverified 0 (0 uncertain), precision 0.75.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 4 | 2 | 2 | 0 | 0 | 0 | 0.50 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 1 | 0 | 1 | 0 | 0 | 1.00 |
| verification | yes | 5 | 4 | 1 | 0 | 0 | 0 | 0.80 |
| intent | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |

The adjudicated tally, both ways:

| counted by | BLOCKER | HIGH | MEDIUM | LOW | total |
|---|---|---|---|---|---|
| item | 0 | 1 | 6 | 1 | 8 |
| raw confirmed finding | 0 | 2 | 8 | 1 | 11 |

Every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 died. Skeptic batches: 4/4 returned, 0 died.
- Verdicts: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1
  duplicate refutation counted as a merged confirmation (finding 8, into finding 5), 0 spurious verdicts discarded, 0
  duplicates.
- Fixes on confirmed findings: 7 judged sound, 4 judged unsound, 0 judged instance-only, 0 with none proposed, 0 not
  judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 3 re-graded by the skeptic.
- Unverified findings: 0 answered uncertain by a skeptic, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: no spec was supplied; `context` was the caller's statement.
- Checklist: 76 items, acquired by the harness from
  `--for-diff 9d8232950b7f4ef63d9d7a4db079730f2722d09e..0230aa8520ece9ec9fb9af8102d6fde622bc6594`, each assigned to
  exactly one of 5 lenses: security 16, correctness 15, seams 15, verification 15, intent 15.
- By design: 1 invariant from the checklist's by-design block.
- Refuted findings shown: 4. Same-address pairs shown: 3.
- Dispositions: `unclassed` is refuse, with 76 class slugs handed from the checklist and 260 leg names read from
  `tools/gate-legs.json`.

## Findings

### 1. HIGH — a stopped opening can write a user's edit through a symlink into another file

**Findings:** 3 (HIGH), 6 (HIGH)

**Where:** `tools/unattended/unattended.sh@09725ce1:12553` · `tools/unattended/unattended.sh@09725ce1:12538` ·
`tools/unattended/unattended.sh@09725ce1:12472` · `tools/unattended/unattended.sh@09725ce1:12568`

**What is wrong.** Round 2's item 6 asked that a file staged and then edited further not block the switch back. The
repair in `remove_opening_writes` keeps such a file's bytes, puts the index's version in its place, switches, and
writes the bytes back. It keeps neither the file's type nor its mode:

- `read_path_blob` tests `-e` and runs `git hash-object`, and both follow a link.
- `write_path_back` ends in `cat ... > "$1"`, which writes through a link.
- By the time it runs, `git checkout-index -f` has put the index's entry back, which may be a symlink.

**Consequence.** Take a path staged as a symlink exactly as the advertised tip holds it, which the user then replaced
with a regular file. Any refusal by check 114 on a cut branch now overwrites the file the link points at, which may lie
outside the repository. The edited path is a link again. Nothing is listed as not put back, the scratch directory with
the saved index is removed, and the last line blames another process.

Three smaller losses have the same cause. An edit that made the path a link comes back as a regular file holding the
target's content. A dangling link is taken for no file and removed. An executable bit added with the edit is lost.

Before this repair git refused the switch and touched no file. The path is narrow: it needs `core.symlinks` true, or a
mode the file system keeps, plus a cut branch that already holds the staged path, a further edit and a stopped
opening.

**Fix (both findings' fixes were judged SOUND).** Move the entry itself aside instead of its bytes:
`mv -- "$p" "$OB_DIR/kept.<n>"` before `checkout-index`. After the switch, whatever it answered, make the parent folder
as `write_path_back` does, remove what stands at the path, and `mv` the entry back. That keeps type, mode, bytes and
dangling links. A path the user deleted has nothing to move, so it is removed again after the switch, as the `-` case
does now.

If blobs are kept instead, set aside only a path that is a regular file both on disk and in the index, restore its
executable bit, and leave any other path for the plain switch to refuse.

**Left-shift gate.** An arm beside `R2 an edit made on top of a staged change comes back too` in
`tools/unattended/unattended.test.sh`: a staged link, a regular file over it and a stray file, expecting the link's
target unchanged and the regular file back. Where the platform has no symlinks it prints a line that it was skipped.
Add an arm for an added executable bit, under the same condition. The class goes into the bug-class checklist: a
put-back must restore the entry and not only the bytes read through it.

**Disposition:** both findings `new:put-back-restores-bytes-not-the-entry`

### 2. MEDIUM — a registry row another process adds is committed as the opening's own

**Findings:** 5 (MEDIUM), 9 (MEDIUM), 15 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@09725ce1:12424` · `tools/unattended/unattended.sh@09725ce1:12339` ·
`tools/memory-tree/gen_build_index.py@920763a1:5501`

**What is wrong.** The repair of round 2's item 1 admits a staged path when its blob is one the verb wrote. For the
README registry that blob is read back from the index after `--bind-readme`. The generator's `add_contract_row` reads
the registry from the worktree, appends one row and writes the whole text, and `cmd_bind_readme` runs `git add` on the
file. A row or an edit another process saved after `OB_JUDGED` was named is therefore inside the blob, and
`write_opening_stage` finds the two blobs equal.

At the base the commit step asked `check_opening_writes`, which refused with
`it changes more than this build's one row`. This diff removed that question for the registry. The second
`check_branch_carried` runs only when `later` is set.

**Consequence.** Two sessions share one tree, and one opens a build while the other adds its row. The other build's row
goes into this build's opening commit. Check 114 in the preflight is the first check sure to see it, after the commit
and, under `ANCHOR_SCOPE=published`, after the push. Check 123 stops it earlier only where the commit hook is wired and
the build opened on or after `RUN_RECORD_CUTOFF`, which the shipped example leaves empty. Running the command again
refuses again until the foreign row is gone.

The window opens when the tree is named and holds `check_branch_carried`, which can run `regen.py --expected`, so it
can be much longer than one second. The function's comment says that what another process staged stops the commit and
the push behind it, and deviation 33 (PINNED) records the change only as stricter. No arm writes to the registry in that window.

**Fix (finding 5's was judged SOUND; for findings 9 and 15 this is the skeptics' corrected fix, their own proposals
being REJECTED).** After `--bind-readme` answers 0, and before `OB_PUT[$reg]` is set, ask the one-row rule of the
judged tree:

`check_opening_writes "$slug" "$OB_JUDGED" "$(GIT write-tree)" paths <<<"$reg"`

On a refusal set `OB_WHY` from `OW_WHY` and stop. The place matters. Once `OB_PUT[$reg]` holds the blob with the foreign
row, `remove_opening_writes` sees the file unchanged and writes `OB_HAD[$reg]` over it, which deletes the other
session's row. Either way of avoiding that will do:

- leave `OB_PUT[$reg]` unset (findings 5 and 9). This is the smaller change. This build's own row then stays on disk,
  and a second run accepts it.
- set `OB_HAD[$reg]` to the registry's present bytes without this build's added row (finding 15). The put-back then
  takes out this verb's row and keeps the other one.

The skeptic of finding 9 names the same pattern in `write_audit_opt_in`, which derives the README's new bytes from the
worktree. Refuse there too, before the line is added, where the README's stored blob is no longer the one `OB_JUDGED`
holds.

Finding 8 reported this defect from another lens, and the harness counted it as merged into finding 5.

**Left-shift gate.** An arm in the `--open-build` block of `tools/unattended/unattended.test.sh`, whose stand-in
`--bind-readme` appends a second build's row before it writes its own. Expect a refusal naming the registry, HEAD
unmoved and the foreign row still in the file. See it red on the present driver.

**Disposition:** findings 5 and 15 `class:invariant-held-on-one-admission-path`; finding 9
`class:refusal-branch-with-no-arm`

### 3. MEDIUM — check 123 passes a commit that undoes work landed only on the local default branch

**Findings:** 2 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@09725ce1:21369` · `tools/unattended/unattended.sh@09725ce1:21246` ·
`tools/unattended/unattended.sh@09725ce1:8052`

**What is wrong.** The repair of round 2's item 4 makes `check_work_recorded` leave out each path that reads as it does
where the branch left the landed tip. It measures that point with `WR_TIP` alone, which is the remote-tracking ref
wherever that resolves. Check 114, in `check_branch_carried`, measures against the local default branch as well when
`LANDER_MODE` is not `in-place`. The new comment, that check 114 asks the opening against that same commit, is
therefore false in `primary` mode, the default where a project declares none.

**Consequence.** `origin/main` is at A. Local `main` is at A-B, where B landed product work that is not pushed yet. On
a branch cut from local `main`, a commit for a build whose run has finished takes B's change to `tools/x` back. The
merge base with `origin/main` is A, `tools/x` reads as it does there, and it is left out. Check 123 is asked about
nothing and passes, so product work is done with no run. The same holds for a remote-tracking ref that is behind.
Before this diff the commit was refused. The effect is contained, because it covers only undoing work that has landed
locally and is not pushed.

**Fix (the skeptic's corrected fix; the finder's proposal was REJECTED).** Let each caller hand `check_work_recorded`
the tips to measure from:

- `check_staged_work` passes `WR_TIP` and, where `LANDER_MODE` is not `in-place`, the local default branch, as
  `check_branch_carried` does.
- `check_pushed_work` keeps `WR_TIP` alone. At the push the local default branch may already contain the pushed
  commits. The merge base would then be the compared commit itself, the exemption would vanish, and a take-back
  admitted at the commit would be refused where it can no longer be repaired in place.

Correct the comment to say so.

**Left-shift gate.** Two arms in the check 123 block of `tools/unattended/unattended.test.sh`. The revert of a locally
landed commit is refused at the commit. A stray change taken back on a branch and then merged into local `main` still
passes the push.

**Disposition:** `class:two-guards-one-question-two-answers`

### 4. MEDIUM — taking back a stray registry row is still refused at check 123

**Findings:** 7 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@09725ce1:21371` · `tools/unattended/unattended.sh@09725ce1:7954`

**What is wrong.** The same repair of round 2's item 4 drops a path from check 123 only where it reads exactly as at
the merge base. In an opening the registry `memory/project/readme-contract.txt` never does, because `--bind-readme`
has just added this build's row. So the registry stays in the list and is compared with HEAD, which still holds the
stray row. The answer is `it changes more than this build's one row`. Check 114 puts the same rule to the same tree
against the merge base and admits it, and the stage check admits it too.

**Consequence.** A branch has a commit that added or changed another registry row, and the build folder is not
committed yet. The first `--open-build` stops at check 114 and names the registry. The user restores the registry and
runs it again. Check 114 and the stage check pass. The commit hook then refuses at check 123 and tells the user to run
`--open-build`, the command that was just refused. Committing the take-back alone first gets past it, and no message
says so. It needs the hook wired and the cutoff set, as this repository's conf does. The arms for item 4 use only
`src/stray.sh`, so none sees this.

**Fix (judged SOUND by the skeptic).** Where the merge base was derived, admit a path when the comparison with it
admits the path, beside the comparison with HEAD, at least for the registry:
`check_opening_writes "$s" "$k" "$tree" paths`. That allows what check 114 already allows and hides nothing more. Item 3
changes how the same `k` is derived, so make the two changes together.

**Left-shift gate.** An arm beside the `src/stray.sh` one in `tools/unattended/unattended.test.sh`: commit a foreign
registry row, take it back uncommitted, open the build with the commit-msg hook on and the cutoff set, and expect
`preflight OK`. See it red on the present driver.

**Disposition:** `class:two-guards-one-question-two-answers`

### 5. MEDIUM — after the attendance ref is rewritten, the background wait runs to its ceiling and never wakes the session

**Findings:** 14 (MEDIUM)

**Where:** `tools/runtime/lifecycle.py@43380234:627` · `tools/runtime/lifecycle.py@43380234:586`

**What is wrong.** The repairs of round 2's items 3 and 5 meet here. `read_owner_records` now raises `Refused` where
the ref does not descend from the marked commit, and `run_wait` now survives every `Refused`. That is right while the
clone has not fetched the marked commit yet. It is wrong where the fetch succeeded and the ref was rewritten, because
no later record can ever satisfy the mark. The single `doubted` flag also hides this second, permanent cause when a
passing one was said first.

**Consequence.** A run is held with `--until attend`. Its session leaves the printed
`attendance --since <commit> --wait` in the background and ends its turn. `refs/gov/attendance` is force-rewritten, and
then the owner runs `attend`. The wait does not end on that record. It loops until `flow.wait-ceiling`, which is 48, 72
or 168 hours in the presets. The repair text goes at most once into output nobody reads. Before this repair the wait
returned on the owner's record. Nothing is released wrongly, and a resume by hand prints the repair text.

**Fix (judged SOUND by the skeptic).** Record whether the last fetch in the loop succeeded. Where `read_owner_records`
raises `Refused` after a successful fetch, let the refusal propagate. The command then exits 2, which wakes the session
with the repair text. Keep waiting only while no fetch has succeeded. This also cures the hidden second cause.

**Left-shift gate.** An arm in `run_case_attend_release` of `tools/runtime/lifecycle_fixture.py`, leg
`runtime lifecycle fixtures`: after the forced push, `attendance --since <mark> --wait` exits 2 within one look. The
present arm asks about the rewritten ref without `--wait`. The class goes into the bug-class checklist: a loop that
survives a failure must tell the one that passes from the one that never will.

**Disposition:** `new:permanent-refusal-waited-out-as-transient`

### 6. MEDIUM — no arm shows that a kept edit comes back when the switch back is refused

**Findings:** 10 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@09725ce1:12553`

**What is wrong.** `remove_opening_writes` replaces the user's edited file with the index's version, runs `git switch`,
and restores the edit `whatever it answered`. The one arm that keeps an edit drives a switch that succeeds. The other
arms that expect `could not put back` keep no edit.

**Consequence.** This step overwrites a user's uncommitted bytes. If the restore loop were moved into the success
branch, every arm would stay green, and a refused switch would leave the edit gone from the tree. The code is correct
today, so this is a gap in the proof.

**Fix (the skeptic's corrected fix; the finder's proposal was REJECTED).** Add an arm with the setup of the existing
one, `two` staged and `three` in the tree:

1. Let the upstream commit also delete a file the local default branch tracks.
2. Install a post-checkout hook with `write_ob_hook` that creates that file, with other content, once HEAD is on
   `branch/tBr`. It fires on the cut, before check 114 refuses, so the plain switch back is refused over the untracked
   file.
3. Assert that `moved.txt` is `three`, HEAD is `refs/heads/branch/tBr`, and the last line says `could not put back`.

The triggers the finder named, `.git/ob-gen` and a commit hook, are never reached in this setup, because check 114
refuses first.

**Left-shift gate.** That arm, in `tools/unattended/unattended.test.sh`. See it red with the restore loop moved into
the `at=""` branch. It holds for item 1's fix as well, which keeps the same step.

**Disposition:** `class:refusal-branch-with-no-arm`

### 7. MEDIUM — no arm stages a deletion, so half of the new stage rule is unproved

**Findings:** 12 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@09725ce1:12341` · `tools/unattended/unattended.sh@09725ce1:12337`

**What is wrong.** `write_opening_stage` marks a deleted path with `-` and admits it through its `*" 000000"` case. The
new arms stage additions, modifications and one mode change. The stand-in generator never prints
`build-index: rendered - <path>`, though the real one does for a view it removes.

**Consequence.** Two breaks would leave the suite green. An honest opening whose render removes an orphaned view could
be refused. A deletion another process staged could be committed, for example if the empty default of `put` became
`-`. Today's code handles both cases, so this is a gap in the proof.

**Fix (judged SOUND by the skeptic).** Add two arms:

- `.git/ob-gen` runs `git rm -q --cached moved.txt`. The opening must stop, name `moved.txt` and leave HEAD where it
  was.
- `.git/ob-gen` removes a tracked index file and prints `build-index: rendered - <path>`. The opening must commit the
  removal.

**Left-shift gate.** Those arms, in the `--open-build` block of `tools/unattended/unattended.test.sh`. See the first red
with `put` defaulting to `-`, and the second red with the `*" 000000"` case taken out.

**Disposition:** `class:refusal-branch-with-no-arm`

### 8. LOW — the new wait arm reads a live child's pipe with no bound

**Findings:** 13 (LOW)

**Where:** `tools/runtime/lifecycle_fixture.py@cccced86:414`

**What is wrong.** The arm for round 2's item 5 reads two lines from the running wait with `late.stdout.readline()`,
before the bounded `late.communicate(timeout=120)`. If the wait stops printing its second line, the regression this arm
exists to catch, the read blocks until the child ends by itself. The case sets `flow.wait-ceiling` to 1 hour.

**Consequence.** The leg still goes red, but as a timeout. The row
`R2 a wait whose clone lacks the marked commit outlasts the outage, both reasons said` never prints, the rows after it
are lost, and the child can be left running.

**Fix (judged SOUND by the skeptic).** Read the two lines under a deadline, for example from a reader thread that feeds
a queue read with `get(timeout=60)`. On a miss, kill the child and let the row fail with what was read. This is the only
pipe `readline` in the file.

**Left-shift gate.** The class is already in the bug-class checklist, and no leg fits it. Probe: comment out the
`doubted` print in `run_wait` and see the named row fail within the bound.

**Disposition:** `class:bounded-through-a-pipe-is-unbounded`

## Twins

None flagged. The three same-address pairs are different defects:

- Finding 6 with findings 4 and 16. Finding 6 is an edit written back without its type or mode. Findings 4 and 16 are
  a removal staged while the file stays on disk, which the set-aside skips.
- Finding 12 with finding 1. Finding 12 is a missing arm for deletions. Finding 1 is an entry staged while the
  pre-commit hook runs, after the stage was judged.

Finding 11, on the Skill comparison in `run.py`, matches no confirmed finding.

review-shape kind=diff-review round=3 intensity=full at=synth raw=16 confirmed=11 refuted=4 merged=1 unverified=0 blocker=0 high=2 medium=8 low=1 agents=10 out-tokens=117844 trigger=- shape=- efforts=- role-sha=-
review-round round=3 limit=3 prior=7,2 count=2 state=NON-CONVERGENT

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/unattended/unattended.sh@09725ce1:12344 | high | - | refuted | Pre-existing, so out of scope. The window is real: write_opening_stage names the stage with write-tree, judges it, then runs a plain `git commit`, which re-reads the index after the pre-commit hook. I read the same function at 9d8232950b: it has the same order (write-tree, judge, plain commit), the same lack of any comparison of HEAD^{tree} with $tree afterwards, and the same comment that what another process staged meanwhile stops the commit. An entry staged during the hook was committed unjudged at the base too. This diff changed only how the tree is judged before the commit, and neither opened nor widened the hook window. Round 2's item 1 was about staging during the render, which the blob comparison now covers. The proposed fix also breaks its caller: a return 1 after the commit exists makes run_open_build set at=commit and call remove_opening_writes, which finds HEAD moved and reports that another process moved it. | unsound | - | - |
| 2 | security | tools/unattended/unattended.sh@09725ce1:21369 | medium | medium | confirmed | Read at 21246-21254, 21368-21374 and check_branch_carried at 8052-8065. The exemption added by this diff computes k as merge-base(base, WR_TIP), and WR_TIP is the remote-tracking ref whenever that resolves. With LANDER_MODE other than in-place, check 114 uses `merge-base HEAD` over both the advertised tip and the local default branch. With origin/main at A and local main at A-B, a commit on a branch from local main that restores a path to its state at A does not differ from k, so the path leaves `out`. check_opening_writes then gets an empty list and admits, and check 123 passes. Before the diff the path was asked against `base`, moved, and was refused as `no renderer of an opening writes it`. The comment that check 114 asks against that same commit is therefore false in primary mode. Contained: it covers only undoing work that landed locally and is not pushed. The proposed fix breaks the push side. check_pushed_work calls the same function after the branch was merged into local main, so ltip then contains `base`, the merge-base becomes `base` itself, and the exemption vanishes. A take-back commit admitted at commit time would then be refused at the push, where it cannot be repaired in place, which reopens round 2's item 4 there. | unsound | - | class:two-guards-one-question-two-answers |
| 3 | security | tools/unattended/unattended.sh@09725ce1:12553 | medium | high | confirmed | Read at 12472-12474, 12535-12553 and 12568-12572. The kept loop is new in this diff. For a path staged as a symlink exactly as the tip holds it, with a regular file in the worktree, the forward switch keeps the entry because the index equals the target. The worktree tree then differs from the tip, so check 114 itself refuses. In the restore, `git diff --quiet` reports the type change, read_path_blob keeps the regular file's bytes, and `checkout-index -f` puts the link back, before the switch and again after the found index is restored. write_path_back then runs `cat ... > "$1"`, and that redirect follows the link and overwrites its target. In the reverse case `[ -e ]` and hash-object both follow a link, so a link comes back as a regular file, and a dangling link reads as `-` and its path is removed. At the base the switch back was refused instead and nothing was overwritten. It needs core.symlinks true and a rare state, but it loses data. The closing line does name the path as changed by another process, which is a wrong cause. Moving the entry itself aside and back handles links, dangling links and file modes. The move back needs the same mkdir of the parent that write_path_back already does. | sound | - | new:put-back-restores-bytes-not-the-entry |
| 4 | security | tools/unattended/unattended.sh@09725ce1:12537 | medium | - | refuted | Not reachable: the forward switch refuses this state, so there is never a new branch to come back from. The finding assumes that switch succeeds because the index already equals the target. In git's two-way merge, a path that the old tree holds and both the new tree and the index lack, with a file on disk, is an untracked file the merge would remove, and git stops. I ran git's own dry run of that case on 2.56.1: `read-tree -n -u -m HEAD:tools/unattended <empty tree>` with an empty index. With the files on disk it answered `Untracked working tree file '.unattended.conf.example' would be removed by merge`, rc 128. With the files absent it answered rc 0. `git switch` uses the same two-way merge with worktree updates on, and --no-overwrite-ignore refuses for an ignored file as well. In write_opening_commit a failed switch sets OB_WHY and returns before OB_CUT=1, so remove_opening_writes has nothing to switch back and the user stays on the original branch with the index untouched. | unsound | - | - |
| 5 | correctness | tools/unattended/unattended.sh@09725ce1:12424 | high | medium | confirmed | Established by reading; not executed. add_contract_row reads the work-tree registry, appends one row and writes the whole file, and cmd_bind_readme runs `git add` on it. On exit 0 the driver sets OB_PUT[$reg] from `:$reg`. A row saved by another process after OB_JUDGED was named is therefore in the vouched blob, and write_opening_stage sees put = blob with an unchanged mode and continues. At the base the registry was not in IV_WROTE, so it went through check_opening_writes, whose rule 3 refuses a second row, so this diff opened the gap. The second check_branch_carried runs only when `later` is set. Under `published` the push comes before verb_preflight. Graded medium: check 114 still refuses the run after the commit. Check 123 in the commit hook also stops it first, but only where the hook is wired and the build opened on or after RUN_RECORD_CUTOFF, which the shipped example leaves empty. The fix restores the one-row rule against the judged tree. Placed before OB_PUT is set, it also keeps the put-back from erasing the foreign row. This build's own row then stays on disk, which a second run accepts. | sound | - | class:invariant-held-on-one-admission-path |
| 6 | correctness | tools/unattended/unattended.sh@09725ce1:12538 | medium | high | confirmed | Established by reading; not executed, because this role may not write a fixture. The loop keeps only read_path_blob's bytes, then runs `checkout-index -f`. After the switch the saved index is checked out again for every `moved` path, which recreates a staged symlink or a 100644 file. write_path_back then runs `cat back > "$1"`, which follows a link and overwrites its target, and which keeps the 100644 mode, so an added executable bit is lost. The write succeeds, so `left` stays empty, OB_DIR is removed, and the last line blames another process. At the base the plain switch refused such a locally changed path and touched nothing, so this diff introduced it. The path is narrow: POSIX symlinks, a cut branch that already holds the staged path, a further edit and a stopped opening. The consequence is silent loss of another file's content, which the rubric grades high on a narrow path. Moving the file itself keeps type, mode and bytes. A path the user deleted has nothing to move, and must simply be removed again after the switch, as the `-` case does now. | sound | - | new:put-back-restores-bytes-not-the-entry |
| 7 | seams | tools/unattended/unattended.sh@09725ce1:21371 | medium | medium | confirmed | Established by reading; not executed. With a stray row in HEAD and the registry restored, the staged tree is the merge base plus this build's row. The new filter drops only paths equal to the merge base, so the registry stays in `out`. check_opening_writes then compares it with `$base`, which is HEAD for a plain commit. `text` holds the stray row and `rest` does not, so it returns 'it changes more than this build's one row' and check 123 refuses. Check 114 puts the same rule to the same tree against the merge base and admits it, and write_opening_stage compares with OB_JUDGED and admits it. This is a gap in the repair of round 2's item 4, not a repeat of the original: the repair's comment says a taken-back stray change is no work under either check, which is false for the registry. The arms near tools/unattended/unattended.test.sh@33c8987d:6675 and 11192 use only src/stray.sh. It needs the hook wired and the cutoff set, as this repository's conf does. The effect is contained: an honest opening is refused, and committing the take-back alone gets past it. Admitting a path when the merge-base comparison admits it, beside the HEAD comparison, matches what check 114 already allows and hides nothing more. | sound | - | class:two-guards-one-question-two-answers |
| 8 | seams | tools/unattended/unattended.sh@09725ce1:12424 | medium | - | refuted | duplicate of id=5: the same line, the same OB_PUT[$reg] taken from `:$reg`, and the same foreign registry row committed. The defect is real and is recorded there. The proposed fix differs and is unsound. It refuses inside write_opening_stage, after OB_PUT[$reg] already holds the blob with the foreign row. remove_opening_writes then finds the file equal to OB_PUT and writes OB_HAD[$reg] over it, which erases a row the other process saved after OB_HAD was read. | unsound | - | - |
| 9 | verification | tools/unattended/unattended.sh@09725ce1:12339 | medium | medium | confirmed | Read at 0230aa85. add_contract_row reads the registry from the worktree and writes the whole text back. unattended.sh then sets OB_PUT[$reg] to whatever blob the index holds after --bind-readme. A foreign row saved after OB_JUDGED was named is therefore inside that blob, and write_opening_stage passes it because put equals blob. At the base the registry was not in IV_WROTE, so the commit step asked check_opening_writes, whose one-row rule refused it ('it changes more than this build's one row'). This diff removed that call, and the CB_LATER re-judge runs only where a generated output was left out. No arm writes to the registry between the judged tree and the bind. The window is narrow, and check 114 in the preflight still refuses it after the commit, so the effect is contained. On the fix: refusing just before the commit leaves OB_PUT[$reg] holding the foreign row. remove_opening_writes then sees the file still equal to OB_PUT and writes OB_HAD back, which deletes the other process's row from the worktree. The build README has the same pattern: write_audit_opt_in derives its new bytes from the worktree file and records them as the verb's own. | unsound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 10 | verification | tools/unattended/unattended.sh@09725ce1:12553 | medium | medium | confirmed | In remove_opening_writes, checkout-index -f replaces the edited file, then git switch runs, then the kept loop restores the edit on either outcome. The only arm that fills kept ('three' over staged 'two') has a switch back that succeeds. The other 'could not put back' arms cover an edited registry and a held index lock, neither with a kept file. Moving the restore loop into the success branch would leave the suite green while a refused switch lost the user's edit from the tree. The code is correct today, so this is a test gap over a data-preserving step. On the fix: its suggested triggers never fire in the named setup. moved.txt holding 'three' differs from the tip, so check_branch_carried refuses it as 'no renderer of an opening writes it' before the generator runs with --write and before any commit. Neither .git/ob-gen nor a commit hook is reached. | unsound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 11 | verification | tools/runtime/run.py@d5868cc7:594 | medium | - | refuted | The claimed consequence, that the 'runtime selftest' leg stays green when roles_lib.py or unattended.sh is renamed or moved, does not hold. The leg runs selftest.py --modules. tools/runtime/selftest.py@ee2cf226:133 resolves ('roles', 'roles_lib.py') at module import with no handler, so an unresolved roles kit crashes the leg. tools/runtime/selftest.py@ee2cf226:989, 1938 and 2005 resolve ('unattended', 'unattended.sh') unguarded in the arms, which run before the module fixtures, and spend.py's fixture does the same. These calls use the same resolver, kit name and anchor as RUN_SKILLS, so a kit that drops out of `owed` in this repository reds the same leg. Both anchors exist at 0230aa85. Leaving out the Skill of a kit that is not installed is the stated design, and the passing row names what was compared. What remains is a future rename that updates every other call site and misses this one, which is hypothetical. | sound | - | - |
| 12 | verification | tools/unattended/unattended.sh@09725ce1:12341 | medium | medium | confirmed | Read the loop in write_opening_stage and every arm that uses .git/ob-gen. The arms stage additions, modifications and one chmod. The stand-in generator prints only a real blob for memory/LIVE.md, never 'rendered - <path>'. The stray file taken back is already deleted in OB_JUDGED, so it is not in the compared diff. The attended reopening writes RUN.md again, which shows as a modification plus an added archive. So blob=-, put=- and the '*" 000000"' case are reached by no arm, though the real generator does print '-' for a removed view (print_rendered). Today's code handles both cases correctly, so this is a contained test gap. The fix works on a trace. A 'git rm --cached moved.txt' gives blob '-' with an empty put and is refused, and is admitted if the default became '-'. A removed index reported with '-' enters IV_WROTE, is staged by git add -A and is admitted only through the '*" 000000"' case. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 13 | verification | tools/runtime/lifecycle_fixture.py@cccced86:414 | low | low | confirmed | Read tools/runtime/lifecycle_fixture.py@cccced86:410-423. The two late.stdout.readline() calls run before the remote is restored and before any new owner record is written, so a child that omits its second line has nothing to end on except its own ceiling. The attend-release case sets flow.wait-ceiling to 1 (hour), so the read blocks until then or until the leg is killed. The bounded communicate(timeout=120) is only reached afterwards. The base fixture has no `late` child, so this diff added the unbounded read. The regression still reds the leg, but as a timeout and not as the named row, so the effect is diagnostic only. The fix covers the only pipe readline in the file; the other two readline calls read a file handle. | sound | bounded-through-a-pipe-is-unbounded | class:bounded-through-a-pipe-is-unbounded |
| 14 | intent | tools/runtime/lifecycle.py@43380234:627 | medium | medium | confirmed | Read tools/runtime/lifecycle.py@43380234:586-636. read_owner_records raises Refused whenever `merge-base since ref` is not `since`. run_wait now catches Refused, sets hit to None, prints once behind the single `doubted` flag, and loops to flow.wait-ceiling (48, 72 or 168 hours in presets.toml). After a forced rewrite the condition stays false on every look, so a later `attend` record never ends the wait. tools/unattended/unattended.sh@09725ce1:2938-2940 tells the session to leave exactly this command in the background and end its turn, so nothing wakes it. The base caught only OSError and SubprocessError here, and its rev-parse test passed for a clone still holding the old commit, so the endless wait is new in this diff. The rewritten-ref arm asks without --wait. The effect is contained: no wrong release, and a resume by hand prints the repair text. The fix is right because read_node fetches the attendance ref and raises Refused on failure, so a refusal after a successful fetch means the ref was rewritten. Propagating it exits 2 with the repair text and also cures the hidden second cause. | sound | - | new:permanent-refusal-waited-out-as-transient |
| 15 | intent | tools/unattended/unattended.sh@09725ce1:12424 | medium | medium | confirmed | Read tools/unattended/unattended.sh@09725ce1:12403-12427 and 12329-12343, and gen_build_index.py add_contract_row and cmd_bind_readme. The generator reads the worktree registry, appends this build's row and runs `git add` on the whole file. The driver then takes the index blob as OB_PUT[$reg], so write_opening_stage finds put equal to blob and admits it whatever else the file holds. The base step passed the registry to check_opening_writes in its paths form, whose one-row rule still runs there and refuses with `it changes more than this build's one row`, so the diff removed that guard. The window opens at read_worktree_tree and spans check_branch_carried, which can run a full regen --expected render, so it can be longer than the one second the brief names. The later re-judgement runs only when CB_LATER is set. Otherwise check 114 in the preflight is the first to see the row, after the commit and, under published, after the push. It is then caught, so the effect is contained. The proposed re-ask detects the row correctly, but its refusal goes to remove_opening_writes. There the worktree blob equals OB_PUT[$reg], so OB_HAD[$reg] is written back. A foreign row saved after OB_HAD was read, which is the fix's own probe, would then be erased from the other session's file. | unsound | - | class:invariant-held-on-one-admission-path |
| 16 | intent | tools/unattended/unattended.sh@09725ce1:12537 | medium | - | refuted | Pre-existing, so out of scope. The mechanism is right by reading: the path has no index entry, `git diff --quiet` answers 0, the loop skips it, and git refuses to create the file over an untracked one. I judged this from the code and git's two-tree merge rules, because the write guard refused my scratch probe. The base behaves the same in this state. At 9d823295:12513-12524 the same `moved` list is built and the same plain `git switch -q --no-overwrite-ignore` runs with nothing set aside, so it refuses and prints the same `could not put back: HEAD, the index and the branch`. The diff neither introduced this nor made it reachable. Round 2's item 6 was a file staged and then edited further, whose bytes differ from its index entry, and the new loop closes that. A staged deletion with the file kept has no index entry and is a separate older case. No bytes are lost in it. | sound | - | - |
