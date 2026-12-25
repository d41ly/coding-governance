**Serves:** spec-audit TOOL-aLapsedWaiver-1@rev-3 TOOL-aLapsedWaiver-2@rev-2 TOOL-aLapsedWaiver-3@rev-2
**Caused-by:** TOOL-aLapsedWaiver-1

# Tier-2 review: the spec audit of aLapsedWaiver units 1, 2 and 3, round 2 (the fold of round 1)

Provenance: a Tier-2 spec audit at full intensity, run on 2026-12-25 over the three unit specs after each folded its items
of round 1. No code exists yet, and the three units land together. Five finder lenses ran (gov-reviewer), then five skeptic
batches (gov-skeptic), then this synthesis (gov-synthesizer).

Reviewed: memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md@3666906cd8a95a89ceb61918cbf181f8d558e27c, memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md@b1c14d55ceceaf8880e0b89277b36f1792cdd7da, memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md@5c58ecf9d1f613e3d1129f077a7e2c3f5b317b9e

ROUND 2

## Verdict: CLEAN WITH FIXES

No blocker stands. Two high, ten medium and four low items do, and each names a fix in the text of one or more specs. Fix the
two high items before any unit is built. Both sit in the text that round 1's H3 brought in, the mark of the debt file where no
remote-tracking ref says what has landed: one state never reads the mark, and one write moves it over new bad commits.

On the fold itself: three round 1 items are answered for the case they cited and leave a neighbouring case open. They are H3
(items H1, H2 and M1 here), M14 (item H1) and M6 (items M6 and M7). No confirmed finding says that another round 1 item went
unanswered. The lenses hunted defects and did not certify each round 1 item, so that is not a proof for the rest.

## Review shape

The review ran at intensity full: raw 19, confirmed 17, refuted 0, merged 2, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| coherence | yes | 5 | 4 | 0 | 1 | 0 | 0 | 1.00 |
| grounding | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| reuse | yes | 4 | 3 | 0 | 1 | 0 | 0 | 1.00 |
| blast-radius | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| failure-envelope | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |

- Tally by item: 0 blocker, 2 high, 10 medium, 4 low (16 items).
- Tally by raw confirmed finding: 0 blocker, 2 high, 11 medium, 4 low (17 findings).
- Every finding keeps its binding grade. No grade was changed in synthesis.
- Merged item: ids 6 and 12 (M5).
- Id 5 was a duplicate of id 6, and id 10 a duplicate of id 12. The harness counts both as merged, and they have no item.
- No refuted finding was shown, so there is no twin to flag.

## Run integrity

- Lenses: 5/5 returned, 0 died.
- Skeptic batches: 5/5 returned, 0 died.
- Verdicts: 0 contradictory demoted to unverified, 0 orphaned duplicate refutations demoted, 2 duplicate refutations counted
  as merged confirmations, 0 spurious discarded, 0 duplicates.
- Fixes on confirmed findings: 12 judged sound; 3 judged UNSOUND (ids 6, 17, 18); 2 judged INSTANCE-ONLY (ids 4, 16), curing
  the cited instance and leaving its class standing; 0 with none proposed; 0 NOT JUDGED.
- Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes were supplied for coherence, grounding, reuse, blast-radius and failure-envelope.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.
- Preset: unit-spec, with the lenses coherence, grounding, reuse, blast-radius and failure-envelope.
- Intent: 4 spec documents supplied as `specs`, as sibling context.
- Checklist: 11 items, each assigned to exactly one of the 5 lenses (coherence 3, grounding 2, reuse 2, blast-radius 2,
  failure-envelope 2).
- By design: the caller's byDesign.
- Move check: no checked subject moved. Fold diff: 3 of 3 subjects carried prevBlob.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed refuse, 5 class slugs handed, 259 leg names read from tools/gate-legs.json.

No lens and no batch died, so this run is complete.

## Fixes that touch the same text

Fold these groups together. The first bullet is a conflict between two fixes, seen in synthesis by reading the test's source.
The test was not run.

- **M4 and M5 conflict as written.** M4 has the leg read the lane key at `GATE_PUSH_BASE`. Step 12 of the
  `pass-and-lane-adopter` case, which M5 must keep green, sets that base to a commit made before the key is turned off, and
  expects the refusal. Read at the base, the key is still on and the fix commit is admitted. So either limit M4's rule for the
  leg to the outcome where a tip is known, or change step 12 and list `tools/policy/check_policy.py`.
- **H1, H2, M1 and M3**: the third outcome and the mark. Write one rule for who reads the mark, from which copy, with which
  ancestor test, and when `--debt-write` may take `HEAD` as its end. The way out is the same in H2 and M1: commit the deletion
  of the file, then run `--debt-write` once.
- **H1, M2 and M5**: the `landed` switch. H1 sends one more state to the third outcome, M2 states the switch for
  `--grade-commits`, and M5 splits it for the leg.
- **H2, M8 and M9**: H2 and M9 add states where both debt verbs exit 2. M8 shows that such an exit also stops every bar before
  its first leg, so M8's text must cover them all.

## High

### H1. A side branch pushed first to a new remote blocks the default branch for good (id 16)

**Specs:** TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "What has landed", the rows
  where the tip cannot be told. The same state in `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`,
  section 4 "Which commits are landed" (a base of zeros) and "The two verbs", and section 8 F1.
- **What is wrong:** the specs take "some tracking ref exists" to mean that the default tip only needs a fetch. They say nothing
  on a remote whose default branch does not exist yet. There the tip "cannot be told", the mark is not read, and
  `--debt-write` writes nothing.
- **Consequence:** take a repository with old violations and an empty remote whose `HEAD` names `main`. The first push of
  `feature` passes through the mark and creates `refs/remotes/origin/feature`. The later first push of `main` then blocks on
  all of `HEAD`. A skeptic reproduced the state: `git remote set-head origin -a` fails and `git fetch origin` brings no `main`.
  No command that the specs print ends it, short of an override or deleting the tracking ref by hand. That is the block which
  round 1's H3 and M14 were folded to end, reached one push later. The path is narrow: a host that makes the first pushed
  branch its default does not meet it. `git fetch <remote>` also cannot repair a single-branch clone.
- **Fix (judged INSTANCE-ONLY; this is the skeptic's class-level fix):** decide the state inside `resolve_landed_tip`, so that the
  leg, the merge, `--grade-commits` and both debt verbs get one answer, with or without a base. Where the remote has tracking
  refs but its `HEAD` ref is absent or names a missing ref, ask `git ls-remote --symref <remote> HEAD` once. Exit 0 with no
  output means that the remote has no default branch yet: return the third outcome, so the mark is read and `--debt-write`
  makes the file. Any other answer, a failed call included, stays "cannot be told" with its repair command. For a missing
  default ref, name `git remote set-branches --add <remote> <branch>` before `git fetch <remote>`, which also repairs a
  single-branch clone. Add arms to AC11 and AC13 of unit 2 and to AC14 of unit 3: an empty bare remote, `feature` pushed
  first, an old filed violation. Then the leg with no base, a second side-branch push, `--debt-write` and the push of `main`
  must all pass.
- **What the finder proposed:** to recognise the state from the base of zeros that the push hook gets. That cures the cited
  instance alone, the push of the default branch itself. A branch bar and a bare local bar have no base, and `--debt-write`
  reads none.
- **Left-shift gate:** those arms, run by the leg `routed-commits selftest`. For the class, a checklist entry: for every state
  that refuses, an arm runs the printed remedy and sees the refusal end.

### H2. An ordinary `regen.py --write` can move the mark over new bad commits (id 17)

**Specs:** TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "The two verbs", `--debt-write`
  step 2, against section 2 S11. The readers of the mark in the merge and in `--grade-commits` are in unit 2, section 4.
- **What is wrong:** where no ref says what has landed, step 2 takes `HEAD` as the end wherever the file gives no mark that is an
  ancestor of `HEAD`. That includes a file whose mark is missing, doubled or no longer in the history. The same step and S11
  say that no later run moves the mark. The leg takes any mark that the clone holds, with no ancestor test, while
  `--debt-check` refuses that mark.
- **Consequence:** the first run marks `HEAD`. If the marked commit is then amended, rebased or squashed, the next
  `regen.py --write` judges through the new `HEAD` and sets the mark there. A `fix: b` made in between becomes a debt row, and
  the leg goes green. Round 1's H3 required that an ordinary write cannot file a new bad commit. A skeptic confirmed in a
  scratch repository that an amend selects `HEAD`. The path is narrow: no tracking ref, and a rewritten or damaged mark.
- **Fix (the finder's fix was REJECTED; this is the skeptic's corrected fix):** in the third outcome `--debt-write` takes `HEAD` as
  the end only where neither `HEAD` nor the working tree holds the file. Where a file exists, the end is its mark if that is an
  ancestor of `HEAD`. Else it is the merge base of `HEAD` and the one mark that the clone holds. Else, with a mark that is
  missing, doubled or not held, or with no merge base, both verbs exit 2, write nothing and name the explicit act: commit the
  deletion of the file, then run `--debt-write` once. State this as the one exception in S11, S12, the verbs' state table and
  the "no longer catches" list. The leg and `--grade-commits` count a mark only as an ancestor of the graded tip. The merge arm
  counts it only as an ancestor of `HEAD` or of a `MERGE_HEAD` line. Extend AC14: write the file, amend the marked commit, add
  `fix: b`, run `regen.py --write`, and the leg still exits 1 naming `fix: b`. Do the same with a doubled mark, where the write
  exits 2 and the bytes stay. Then commit the deletion, and one run makes the file.
- **Left-shift gate:** the extended AC14 as arms of the leg `routed-commits selftest`. For the class, a checklist entry: a
  fallback for a damaged value never picks the value that excuses the most.

## Medium

### M1. After a move to another host, an older mark blocks and the printed remedy does nothing (id 1)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "The two verbs" (`--debt-write`
  step 2), S11 and AC14; `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "What has landed"
  (the refusal line) and "At the push" (the first push to a remote).
- **What is wrong:** a landing files only what the landing before it brought in, so the last landing's commits always lie after
  the mark. With no tracking ref no run of `--debt-write` moves the mark. The refusal offers that verb only "where there is
  none", and here the file exists.
- **Consequence:** a violation of the last landing on the old host blocks every push to the new, empty one. Unit 2 names the move
  to another host as the case that the mark answers. Deleting the working-tree copy does not help, since step 1 takes the
  copy at `HEAD`. A way out exists, but no refusal and no rollout text names it.
- **Fix (judged SOUND by the skeptic):** name the way out in both specs. Either the refusal line gains a second clause for a file
  with an older mark: run `--debt-write` while the old remote's refs are still there, or commit the file's deletion and write
  it again. Or `--debt-write` gets an explicit, documented way to move the mark in this state. Print that text only where a
  file with a valid mark exists. Extend AC14 and unit 2's AC11: a file whose mark is older than a bad commit landed on the old
  remote, then that remote replaced by an empty one. The run must show that the printed command ends the refusal.
- **Left-shift gate:** those arms, in the leg `routed-commits selftest`.

### M2. Two sections of unit 2 give `--grade-commits` different values of the landed switch (id 2)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "At the push" against "What has
  landed" (the third outcome); section 6 AC5 and AC11.
- **What is wrong:** "What has landed" says `landed=True` in the third outcome. "At the push", which defines the verb, says
  `landed=False` with no exception.
- **Consequence:** a builder who follows the definition refuses, on a first push to an empty remote, every red fix after the mark
  that names no unit. The lane key cannot be read there and counts as off. The limits of units 2 and 3 say that those are
  admitted. AC5 and AC11 use only commits with no trailer, which fail under either value, so no criterion sees the wrong
  build.
- **Fix (judged SOUND by the skeptic):** in "At the push" write `landed=False`, except in the third outcome of
  `resolve_landed_tip`, where it is True. Add to AC11 a red fix with a valid trailer and no unit id, after the mark, with
  `read_lane_state` answering off. `--grade-commits` and the merge arm must both admit it with no tracking ref, and both must
  refuse it where the tip is known. Stage it by handing in `landed=False`.
- **Left-shift gate:** that arm, in the leg `routed-commits selftest`.

### M3. `resolve_landed_point` does not state what it returns (id 3)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "Which commits are landed", the
  `resolve_landed_point` table.
- **What is wrong:** the column "How it is told" describes what `resolve_landed_tip` returns, not this function's own triple. In the
  third outcome with a file, a returned mark looks like a known tip: a sha and an empty reason. The spec also does not say
  which copy of the file gives the mark. The leg reads the working tree and the verbs read the settled copy at `HEAD`, but
  `repo` is the only parameter.
- **Consequence:** a caller that tells the outcomes by sha and reason takes the mark for the remote tip. It then grades with
  `landed=False`, prints a `LANDED` line with an empty ref, and reads the settled copy at the wrong commit.
- **Fix (judged SOUND by the skeptic):** state the returned triple for each outcome. Either return an explicit outcome name, or state
  that an empty ref with a sha is the third outcome and that callers must test it. Pass in the mark or the file's text, so
  the leg and the verbs each supply their own. Add a selftest arm that asserts the full triple for a known tip and for no
  remote with a file.
- **Left-shift gate:** that arm, in the leg `routed-commits selftest`.

### M4. Remote CI judges a landing by the lane key that the landing itself wrote (id 4)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "Remote CI" and S8;
  `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "At the push".
- **What is wrong:** `--grade-commits` reads `bar.inline-red-fixes` at the landed revision. At the push that is the old tip. In CI
  it is already the tip that holds the landing. S8 says "by the same rules".
- **Consequence:** a landing that turns the key off passes the push, and its red fixes with no unit are then refused in CI. The leg
  reports nothing for the same commits, so no debt row is filed. One CI run is red over commits that broke no rule when
  they were made.
- **Fix (judged INSTANCE-ONLY; this is the skeptic's class-level fix):** read the lane key at the start of the graded range wherever
  a range is given. `--grade-commits` takes an optional revision for the key, and the CI step passes `github.event.before`. The
  leg reads the key at `GATE_PUSH_BASE` where that names a commit; at a push this is the remote's own sha, so the answer there
  does not change. Where the start is all zeros, pass no revision and keep the default read. Extend AC10 with a landing that
  holds a red fix with a valid trailer and no unit id and also turns the key off: the step exits 0, and so does the leg with
  `GATE_PUSH_BASE` at the commit before that landing. The leg's half meets M5; see "Fixes that touch the same text".
- **What the finder proposed:** to pass `github.event.before` in the CI step, or to list the case as a limit. That cures the CI step
  alone and leaves the leg over a named range.
- **Left-shift gate:** the extended AC10. For the class, a checklist entry: a second process that repeats a decision is handed the
  revision that the first one read.

### M5. With no remote the lane key can be read, and a `policy fixtures` case expects that (ids 6, 12)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "Which commits are landed" (the last
  row of the `GATE_PUSH_BASE` table, and "The `landed` switch"), "Files touched" and section 7;
  `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "The third outcome".
- **What is wrong:** both specs use `landed=True` in the third outcome because the key "is read at the landed revision, and there is
  none". With no remote there is one: `derive_landed_revision` in `tools/policy/policy.py` falls back to the local default
  branch. The specs also give two openings for the summary line where a base is set and no ref says what has landed: `RANGE`
  and `UNLANDED`.
- **Consequence:** step 12 of the `pass-and-lane-adopter` case in `tools/policy/check_policy.py` goes red. It runs the grader with no
  remote, a base and the key off, and expects `names no unit`. Step 11 needs `: RANGE ` in the summary. Unit 3 names the leg
  `policy fixtures` but not that file. For an adopter, a repository with no remote that turned the lane off loses the refusal
  over a range, while the commit hook still refuses the same commit. The skeptics judged this from source and did not run the
  case.
- **Fix (id 12's is judged SOUND; id 6's was REJECTED, and the skeptic's corrected form agrees with id 12's):** use `landed=False` in
  the third outcome only where the repository has no remote and `GATE_PUSH_BASE` names a commit. Keep `landed=True` for every
  other case of the third outcome: all of `HEAD`, commits after the mark with no usable base, and a remote with no tracking
  ref. Without that limit, a key turned off would refuse for good each red fix made while it was on. Correct the reason in both
  specs: with no remote the key is readable from the local default branch, but it is not asked of history that may predate its
  change; with a remote that has no tracking ref it cannot be read. State that a set base always opens the line with `RANGE`.
  If `landed=True` is kept throughout, correct the reason, say that a readable key is ignored, and add
  `tools/policy/check_policy.py` with the new results of steps 11 and 12 to "Files touched" and section 7. Either way the build
  runs that case against the new module.
- **Left-shift gate:** the leg `policy fixtures`, which holds the case.

### M6. `regen.py` copies code that a sibling file already holds, and the copy breaks an unlisted leg (id 8)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md`, section 4 "`regen.py --fresh <rev>`" (the
  paragraph on four inline blocks), section 7 and section 10.
- **What is wrong:** the fold of round 1's M6 has `regen.py` carry the owned-tempdir code inline.
  `tools/run-gates/held_halves.py` of the same shipped kit already defines `build_scratch_dir`, `resolve_owned_work` and
  `init_owned_tempdir`, and its siblings import it. The copy has a shape that `measure_legs.py#test_write_atomic_temp` fails
  with no exemption, and section 7 does not list the leg `measure-legs selftest`.
- **Consequence:** about 110 duplicated lines, and one more offender in an arm that is already recorded red with a repair unit owed.
  The builder is not told.
- **Fix (judged SOUND by the skeptic):** have `run_fresh` import `held_halves` lazily and call its `init_owned_tempdir` and
  `build_scratch_dir`, as `regen.py` already reaches its sibling `profile_bar.py`. Carry only `git_env_leaks_py` inline, since no
  file of the kit holds that block. Correct section 10 and add `measure-legs selftest` to section 7. If the copies stay, say why
  an import does not serve, and name the known red that the unit adds to.
- **Left-shift gate:** the leg `measure-legs selftest`, once its recorded red is repaired. For the class, derive a spec's leg list
  from the guards of the files that it touches.

### M7. The kill arm for AC15 cannot reach its branch inside a bar (id 9)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md`, section 6 AC15 and section 7, the row
  `New arm: tools/run-gates/run-gates.test.sh`.
- **What is wrong:** AC15 needs an empty folder outside any owned root. The arm row says only "a plain temporary folder". Inside a bar
  the suite's `mktemp -d` lands under the bar's own root, so `init_owned_tempdir` makes no `gate-work.*` folder.
  TOOL-dQuietDisk-37 recorded that this branch cannot be reached there, and the spec does not name that decision.
- **Consequence:** a correct build fails the first half of the arm under a bar. If only the second half is asserted, the arm passes
  with nothing swept. It also answers differently alone and under a bar.
- **Fix (judged SOUND by the skeptic):** say in the arm row how the folder is made: a fresh directory beside the outermost owned
  `gate-work.*` root and not under it, removed by the suite's trap. Require the arm to assert that a `gate-work.*` entry with a
  dead `py:` owner exists after the kill and before the second run. Cite TOOL-dQuietDisk-37's non-goal as the record that this
  supersedes. Otherwise keep AC15 as a direct run and drop it from the arm. The build should run the arm once alone and once
  with `TMPDIR` under a planted `gate-work.x/owner`.
- **Left-shift gate:** the leg `run-gates canary`, with the assertion that the leftover exists before it is swept.

### M8. A refusal of the remote ladder stops every bar, and F1 does not tell the owner (id 13)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "The two verbs" (the last state row)
  and Rollout, and section 8 F1.
- **What is wrong:** `--debt-check` exits 2 where the ladder refuses. As the check of a `[[generated]]` row it also runs in
  `regen.py --check`, which `run-gates.sh` runs before the first leg of every bar. The spec names only the landing as what
  stops.
- **Consequence:** in a clone with several remotes and none chosen, a bar on a detached `HEAD`, or on a branch with no configured
  remote, ends with exit 2 before any leg runs, even over a clean history. The remedy `run-gates.sh --regen` fails too. F1's
  recommended option (a), "a clean history passes", cannot be reached through a bar. The owner would choose without that fact.
  Exporting `GOV_REMOTE` or setting `GATE_REGEN_CHECK=0` clears it.
- **Fix (judged SOUND by the skeptic):** name the bar in the paragraph under the state table, in Rollout and in F1. Then either accept
  it openly, so that every bar in such a clone needs `GOV_REMOTE`, or let the refusal stop only the write path. For example,
  `--debt-check` exits 0 with the reason where the ladder refuses, and another signal makes `--debt-write` a failure that
  `run_writes` cannot read as declined. Add a criterion to AC11: `regen.py --check` in the two-remote, detached state, with its
  expected exit.
- **Left-shift gate:** that criterion as an arm. For the class, a checklist entry: a new `[[generated]]` row lists the bar among the
  callers of its check.

### M9. The debt verbs judge a cut history and file it for good (id 18)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "The two verbs" (the state table, and
  `--debt-write` steps 2 to 6), and section 5 error states.
- **What is wrong:** the leg refuses a shallow clone, an empty id map and a cut log. Those refusals stand in the leg's own body, and
  the state table of the two verbs has none of them.
- **Consequence:** in a shallow clone `--debt-write` starts at the cutoff, and the boundary commit has no parent. A good commit then
  gets a row, and the mark moves past commits that were never read. With a broken `FAMILIES` value every landed commit after
  the mark that names a unit is filed. Once a row has landed no verb takes it out. The effect is contained: the leg refuses in
  the same clone, so the lander's bar stops.
- **Fix (the finder's fix was REJECTED; this is the skeptic's corrected fix):** both verbs exit 2 and write nothing, before any row is
  judged, in three states:
  - a shallow clone;
  - a tree where specs are tracked and none of all the tracked specs defines an id over `FAMILIES`. Ask this of the whole spec
    set through `load_spec_paths`, never of the map that `load_named_specs` returns: that one is empty wherever the commits
    name no id;
  - a log pass whose parsed count differs from `git rev-list --count` over the same range.

  Add the three states to the state table and to section 5. Extend AC11 with a depth-1 clone and with a `FAMILIES` value that
  matches no spec: both verbs exit 2, `regen.py --write` exits 1, and the file's bytes stay. Add one control: a landing whose
  commits name no id still writes and exits 0.
- **Left-shift gate:** those arms, in the leg `routed-commits selftest`.

### M10. At the commit and the merge, a crash of the check reads as a broken rule (id 19)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 2 S6, section 4 "At the commit" and "At
  a merge", and section 6 AC8.
- **What is wrong:** the spec tells a finding from a crash at the push alone. `.githooks/commit-msg` refuses on any exit 1, and a
  Python traceback also exits 1. The verb now starts for every commit.
- **Consequence:** an uncaught error in the module or its imports, for example in an adopter's half-updated kit, refuses every commit
  and every merge in that tree. The journal records it as a `routed-commits` finding. The traceback is visible, and repairing
  the kit clears it.
- **Fix (judged SOUND by the skeptic):** give section 4 an exit table for the commit hook like the one for the push. Exit 1 with any
  line that opens `routed-commits FAILED` is a finding and refuses. Exit 2 prints one line and goes on. Anything else is a
  crash. Choose the crash outcome on purpose. The natural choice prints the output and one line that the check did NOT run, and
  lets the commit through, since the push refuses as `routed-commits-unjudged`. Extend AC8: with a `routed_commits.py` that only
  raises `ImportError('x')`, a commit under `memory/` and a merge give the stated answer, and the output does not call it a
  finding.
- **Left-shift gate:** the extended AC8 as arms of the commit hook's test.

## Low

### L1. A third kind of amend passes the commit hook, and the spec counts two (id 7)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "An amend." and "What the check does
  not catch", AC10, and section 5 user docs.
- **What is wrong:** the verb counts what the index adds to `HEAD`. An amend that grows a red fix past a limit therefore passes the
  hook. The module's present docstring names this case, and the spec's "two amends" does not.
- **Consequence:** the push still refuses it. The help page, the README and the gotcha would tell their readers that only two forms
  escape.
- **Fix (judged SOUND by the skeptic):** name the third amend in section 4: one that grows a red fix past a limit, or puts a trailer on
  an oversized commit; the verb counts what the index adds to `HEAD`. Change two to three in "What the check does not catch",
  AC10, section 5 and the gotcha text. Add the case to the F12 arm: passed by the hook, refused by `--grade-commits`.
- **Left-shift gate:** the F12 arm, in the leg `routed-commits selftest`.

### L2. The reuse audit misses the nearest seam, `resolve_default_tip` (id 11)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 10, the paragraph "For the tip itself no
  existing seam fits".
- **What is wrong:** it names `resolve_compare_base` as the nearest. `resolve_default_tip` in
  `tools/memory-tree/migrate_backlog.py`, of the same kit, already returns the default branch's name and tip, refuses to guess
  `main`, and prints the same remedy.
- **Consequence:** the kit gets a second tip resolver, and the audit tells the next reader that none exists. No verdict changes,
  because the existing one cannot be used as it stands.
- **Fix (judged SOUND by the skeptic):** name `resolve_default_tip` as the nearest seam, with the real reasons against it: the local ref
  first, the `GOV_DEFAULT_BRANCH` fallback, and one refusal for all three outcomes. Say whether it could later call
  `resolve_landed_tip` for its remote half. Unit 3's matching paragraph can point to this one.
- **Left-shift gate:** none is mechanical. A checklist entry: before "no existing seam fits", search the same kit for the printed
  remedy text, here `set-head`.

### L3. The help page would still quote a refusal text that this unit replaces (id 14)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 5 user docs and section 6 AC10; the page
  is `help/red-fix-lane.md`.
- **What is wrong:** section 4 changes `at the index` to `at that commit`. The page quotes the old text and says that the hook runs
  the verb only for a message with a `Red-fix:` line. Neither section 5 nor AC10 names that passage.
- **Consequence:** the unit can meet every criterion with a sample that the tool no longer prints.
- **Fix (judged SOUND by the skeptic):** add the part that begins "The trailer is graded at the commit that writes it, too" to the
  user-docs line of section 5. Extend AC10 with `grep -c "at the index" help/red-fix-lane.md` printing 0; it prints 1 today.
- **Left-shift gate:** that grep in AC10.

### L4. The page that lists the journal's rule names does not learn `routed-commits` (id 15)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 2 S8 and section 4 "Files touched"; the
  page is `help/runtime.md`.
- **What is wrong:** S8 renames the hook's rule in the refusal journal. `help/runtime.md` lists the rules that `commit-msg` writes,
  and no text of the unit names that page. It never held the old name, so AC10's grep for that name finds nothing.
- **Consequence:** a reader who decodes the journal meets a rule that the page does not list. Behaviour is not affected.
- **Fix (judged SOUND by the skeptic):** add `help/runtime.md` to "Files touched", add `routed-commits` to its list of `commit-msg`
  rules, and have AC10 grep that paragraph for the name.
- **Left-shift gate:** that grep. For the class, a check that every rule name handed to `write_refusal_exit` is in that list.

review-shape kind=spec-audit round=2 intensity=full at=synth raw=19 confirmed=17 refuted=0 merged=2 unverified=0 blocker=0 high=2 medium=11 low=4 agents=11 out-tokens=151174 trigger=opt-in shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=4 count=2 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 'The two verbs' (--debt-write step 2), S11 and AC14; with TOOL-aLapsedWaiver-2 section 4 'What has landed' (refusal line) and 'At the push' (The first push to a remote) | medium | medium | confirmed | Read at the pinned blobs. Unit 3 lines (PINNED 2026-12-25) 231-232: with no ref the end is 'the file's mark, and HEAD where the file gives no mark that is an ancestor of HEAD ... no later run moves the mark'. Lines 225-226 and 230: the settled copy is the file at HEAD, so deleting only the working-tree copy changes nothing. Line 262: a landing files only what the landing before it brought in, so the last landing's commits always lie after the mark. If the old remote is removed and a new empty one added, unit 2's third outcome applies. The leg (last table row, base of zeros included) and --grade-commits then grade everything after the mark, so a violation from the last landing is refused. The printed line offers only a fetch, or --debt-write 'where there is none', and neither helps here. Unit 2 lines 242-244 name the move to another host as the case the mark answers. The BY DESIGN rule covers trusting the mark and one run making the file. It does not cover a file that exists with an older mark. A way out exists (a hand-moved mark, or a file deleted and made again, both listed only as limits), but no refusal or rollout text names it. AC14 starts with no file, and unit 2 AC11 sets the mark at or after the old commit, so no criterion covers this. The effect is contained to a host move with an unfiled violation. Fix: traced through steps 1-3, both named ways work. With the old refs present, the end is the landed point. With the deletion committed and no working-tree copy, the end is HEAD. | sound | C1 | new:retired-escape-leaves-a-state-with-no-remedy |
| 2 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 'At the push' (--grade-commits paragraph) against 'What has landed' (The third outcome); section 6 AC5 and AC11 | medium | medium | confirmed | Read at the pinned blob. Unit 2 lines (PINNED 2026-12-25) 147-148 say that in the third outcome 'what is left is graded with landed=True'. Lines 238-239, which define the verb, say it 'calls check_commit_rules with landed=False' with no exception. The paragraph on the first push (242-247) adds only the mark and never the switch. The merge arm at line 213 does state the condition. Line 283 and unit 3 line 170 ('as --grade-commits does') show that True is intended, so the verb's own definition is wrong. In code, derive_landed_revision raises Refusal where refs/remotes/<remote>/<branch> names no commit, read_policy_value turns that into ValueError, and read_lane_state returns (False, reason). So landed=False refuses every red fix after the mark that names no unit on a first push. AC5 and AC11 use only 'fix: a' and 'fix: b', which fail under either value. AC3's lane-key arm uses the message verb, and unit 3 AC14 runs the leg. No criterion would catch the wrong build. Fix: it corrects the one wrong sentence and adds a check that tells the two values apart. The merge arm is already right, and the commit-time case is a named limit. | sound | C1 | class:two-answers-to-one-question |
| 3 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 'Which commits are landed', the resolve_landed_point table | medium | medium | confirmed | Read at the pinned blob. Unit 3 line 144 says resolve_landed_point(repo) returns (sha, ref, reason). The 'How it is told' column gives 'a sha, an empty reason' for a known tip and 'an empty sha, an empty reason' for no ref. In that last row the landed point is the commit the mark names. If the returned sha is the landed point, the third outcome with a file yields a sha and an empty reason, the same as a known tip. The column therefore describes the input from resolve_landed_tip, and the output triple is never stated. An empty ref would tell the two apart, but the text gives that meaning only for the second outcome. The copy of the file is also unstated for this function: the leg takes the mark from the working tree (line 181), the verbs from the settled copy at HEAD (225-232), and repo is the only parameter. The criteria do not close the gap. AC14 asks the lane key only 'with no remote and no file', so landed=False chosen by mistake where a file exists would pass. Unit 2 AC13 asserts only resolve_landed_tip. Fix: an explicit outcome (or the empty-ref test), the mark passed in, and an arm on the triple cover every caller. | sound | - | class:docstring-misnames-a-returned-value |
| 4 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 'Remote CI' and S8; with TOOL-aLapsedWaiver-2 section 4 'At the push' (--grade-commits passes landed=False) | medium | medium | confirmed | Checked in the tree. The bar job runs git clone and then git checkout -B main "$GITHUB_SHA", so refs/remotes/origin/main already holds the landing. derive_landed_revision resolves that ref, and read_policy_value is called by read_lane_state with no rev, so the key is read after the landing. bar.inline-red-fixes is a live key in .governance/policy.json and reads 'on' today. The step runs --grade-commits, which passes landed=False. At the push the same read gives the old tip. A landing that turns the key off is therefore admitted at the push, and its red fixes with no unit are refused in CI. The leg grades them with landed=True, so no debt row is filed. S8 says 'by the same rules', and 'Where it refuses more than it should' lists only the fork and the first push to a new host. AC10 does not cover it. The effect is one red CI step in one run. Fix: reading the key at github.event.before cures the CI step, and read_policy_value already takes a rev. It leaves a sibling: unit 3's table grades a base-named range with landed=False 'even where its commits are landed by now', for a person who asks about one landing, and that also reads the key at today's tip. The fix also does not say what an all-zeros before does: 'policy.py get ... --rev 0000...' exited 2 with 'names no commit', which read_lane_state would take as off. | instance | - | class:decision-re-derived-by-a-second-process |
| 5 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 'The landed switch' (last sentence); also TOOL-aLapsedWaiver-2 section 4 'The third outcome' | low | - | refuted | duplicate of id=6. The claim itself is true: tools/policy/policy.py#derive_landed_revision uses `refs/heads/{branch}` when there is no remote, so unit 3 section 4 'there is none' is false in that state. id=6 cites the same sentence, the same unit 2 paragraph and the same split between the commit hook and the leg, and adds the test that breaks. It is confirmed in this answer. | sound | - | - |
| 6 | grounding | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 'Which commits are landed', last row of the GATE_PUSH_BASE table and 'The landed switch'; the same premise in unit 2 section 4 'The third outcome'; section 4 'Files touched' and section 7 of unit 3 | medium | medium | confirmed | Read tools/policy/policy.py@8eee84b9:541-569: with no remote the reader resolves local refs/heads/<branch>, else main, and returns 'local <branch>: this clone has no remote'. So 'the key is read at the landed revision, and there is none' (unit 3 section 4) is false for a repository with no remote, which the table sends to its last row with landed=True. tools/policy/check_policy.py@f09a41dc:7463 run_pass_lane_case, step 12 (7611-7615), runs the grader with GATE_PUSH_BASE=<pass commit> and the key off, and requires the fix commit to be listed as 'names no unit'. The adopter target comes from `git init` with no `remote add`, and the docstring of build_pass_lane_target says 'on `main` with no remote, so local main is the landed revision every policy reader takes'. Under the new last row that commit is admitted, no line names it, and the case goes WRONG. PASS_LANE_CASES is in the case table that the `policy fixtures` leg runs, and unit 3 section 7 names that leg. Its 'Files touched' does not list tools/policy/check_policy.py. Unit 2 discloses that the key is ignored, but not the false reason or the broken case. I did not run the leg; this is judged from source. On the fix: its main form also grades commits after the mark with landed=False when no base is set. The mark never moves in the third outcome, so a red fix made while the key was on would then be refused on every later run once the key is turned off, and no waiver is left to clear it. Today's WHOLE half admits it. | unsound | - | gate:policy fixtures |
| 7 | grounding | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 'An amend.' ('Two amends pass here, and the push refuses both'), 'What the check does not catch' second bullet, AC10 'both amends', section 5 user docs | low | low | confirmed | Unit 2 section 4 says 'Two amends pass here, and the push refuses both' and lists a message-only amend and an amend that adds product code to its spec's commit. Steps 2 to 4 build the commit from the index's tree with HEAD as parent, and step 3 adds only HEAD's paths, so the line count is that of the index against HEAD. A red fix amended past the bound in small steps therefore passes the hook and is refused at the push. The present docstring (tools/memory-tree/routed_commits.py@fa3d365d:50-51) says so: 'one that adds a little to an oversized commit passes here and is refused at the push'. A grep for 'amend' over the three specs finds no text that names this case. 'What the check does not catch', section 5, AC10 and the F12 arm all say two or both amends. The message-only trailer example already falls under the first bullet, but the growing amend does not. The push still catches it and the verdict line says 'an amend is judged at the push', so only the text and one arm are affected. | sound | C7 | class:commit-time-diff-blind-to-amend |
| 8 | reuse | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md:section 4 '`regen.py --fresh <rev>`' (the paragraph 'regen.py carries four blocks inline'), section 7 gate list, section 10 | medium | medium | confirmed | Unit 1 section 4 has regen.py carry owned_tempdir_py inline. held_halves.py of the same kit defines build_scratch_dir, resolve_owned_work and init_owned_tempdir, tools/run-gates/kit.toml@3cd3ec04:267 says it ships, and tools/run-gates/measure_legs.py@c08ffb26:101 and tools/run-gates/precommit.py@40037364:46 import it as a sibling. The block's init_owned_tempdir calls `open(staged, ...)` and then os.replace, with no tempfile.mkstemp. measure_legs.py#test_write_atomic_temp walks every *.py under the kit and fails exactly that shape, with no exemption. The arm's present offenders include tools/run-gates/held_halves.py@396b210f:181, tools/run-gates/leg_factory.py@66e6a16d:205, tools/run-gates/measure_legs.py@c08ffb26:236 and tools/run-gates/product_tests.py@38cdf59f:186, so a copy in regen.py adds one more. aMendedHold's owner-decisions record, line 17, lists that arm as red with a unit owed. The guard of `measure-legs selftest` covers {prefix}/run-gates/, yet unit 1 section 7 does not list the leg, while units 2 and 3 do. Copying inline within the kit has precedent, so the copy alone would be a preference; the unlisted leg and the new offender are the defect. The effect is contained, because the arm is already red. The fix holds: regen.py already loads its sibling profile_bar.py lazily, and held_halves imports only the standard library and profile_bar. | sound | - | class:hand-named-gate-list-green-while-the-bar-reds |
| 9 | reuse | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md:section 6 AC15 and section 7, the `New arm: tools/run-gates/run-gates.test.sh` row | medium | medium | confirmed | All evidence reproduces. The section 7 arm row lists AC15 for tools/run-gates/run-gates.test.sh and says only 'a kill during the checkout', staged 'by a plain temporary folder'. It never says how the suite gets a folder 'outside any owned root', which AC15 needs. That suite is the `run-gates canary` leg, and tools/run-gates/run-gates.sh@0e7d4320:2572 exports TMPDIR, TEMP and TMP as `$WORK/tmp`, so the suite's plain `mktemp -d` (line 1187) lands under the bar's owned root. In owned_scratch.py, `init_owned_tempdir` returns the ambient folder at once when `resolve_owned_work` finds an owned `gate-work.*` in any parent, so no root is made there. TOOL-dQuietDisk-37 records this branch as not reachable inside a bar, and resolve-python.test.sh repeats it. Unit 1 itself says 'Under a bar the owned root is the bar's own', but does not apply that to the arm. The arm would answer differently alone and under a bar, or pass with nothing swept if only the second half is asserted. The fix gives the folder a place outside the owned root and requires the leftover to be seen before the second run, which cures both. | sound | C3 | class:fixture-inherits-ambient-machine-state |
| 10 | reuse | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 'Which commits are landed', paragraph 'The `landed` switch'; same reason in TOOL-aLapsedWaiver-2 section 4 'What has landed', 'The third outcome' | medium | - | refuted | duplicate of id=12. Both name one defect in the same paragraphs: with no remote, the third outcome uses landed=True on the false premise that the lane key has no landed revision to be read at. The premise is false as claimed: `derive_landed_revision` falls back to refs/heads/<branch> with no remote. Id 12 cites the same unit 3 table row and `landed` switch, and its fix also corrects unit 2's 'The third outcome'. The admission itself is a stated limit in unit 3, 'What the check no longer catches': 'The lane key in that state ... A red fix is admitted whatever the key says'. The proposed fix is unsound. With no remote the mark never moves on a later write, so landed=False for every commit after the mark would refuse, for good, each red fix made while the key was on once the key is turned off. Section 4 gives landed=True to avoid exactly that. A merge of local main into a branch would hit the same refusal. | unsound | - | - |
| 11 | reuse | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 10 Reuse audit, paragraph 'For the tip itself no existing seam fits' | low | low | confirmed | tools/memory-tree/migrate_backlog.py defines `resolve_default_tip(root)`, which returns `(name, sha)` for the default branch. It calls the same `resolve_remote` ladder, lets the observed remote HEAD win, refuses to guess `main`, and prints `git remote set-head <remote> -a`. Unit 2 section 10 says 'For the tip itself no existing seam fits. `resolve_compare_base` is the nearest', and rejects that block partly because it takes `main` and answers with a merge base; neither objection holds for `resolve_default_tip`. A grep for the name over memory/builds/aLapsedWaiver prints nothing. The function still cannot be used as it stands: it prefers refs/heads/<name>, uses GOV_DEFAULT_BRANCH where no HEAD is observed, and raises where there is no remote and no variable. So only the audit text is wrong and no verdict changes. The fix states the right seam and the right reasons. | sound | - | new:reuse-audit-misses-a-same-kit-seam |
| 12 | blast-radius | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 "Which commits are landed" (last table row and "The `landed` switch"), section 4 Files touched, section 7 | medium | medium | confirmed | The last table row of unit 3 section 4 grades `<base>..HEAD` with landed=True where no ref says what has landed, and gives as the reason that the key is read at the landed revision 'and there is none'. In policy.py, `derive_landed_revision` answers with refs/heads/<branch> when there is no remote, so the key is readable there. In check_policy.py, `build_pass_lane_target` builds its target 'on `main` with no remote, so local main is the landed revision'. Step 12 of the adopter case turns the lane key off, runs the grader with GATE_PUSH_BASE set to the pass commit, and requires the fix commit's line to end with `names no unit`. Under landed=True the red fix is admitted, no line names it, and step 12 goes red. Step 11 requires `: RANGE ` in the summary; the spec says a set base keeps `RANGE`, but also says the third outcome's first line opens with `UNLANDED ...`, so the opening is ambiguous. A grep for check_policy over all three specs finds nothing, though unit 3 lists the `policy fixtures` leg. I read the source and did not run the case. The fix restores today's behaviour for a pushed range, keeps landed=True where all of HEAD blocks so old red fixes stay admitted, corrects both specs' reason and settles the opening. | sound | - | gate:policy fixtures |
| 13 | blast-radius | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 "The two verbs" (last state row), section 4 Rollout, section 8 F1 | medium | medium | confirmed | Read unit 3 'The two verbs': both verbs exit 2 when the remote ladder refuses, and the spec names only the landing as what stops. Section 8 F1 (a) says 'A clean history passes' and lists 'several remotes with none chosen' as one of its causes. The [[generated]] row registers --debt-check as its check. In tools/run-gates/run-gates.sh the block 'GENERATED OUTPUTS ARE PROVED FRESH BEFORE THE QUEUE' runs `regen.py --check` and does `exit 2` on any nonzero code. regen.py#run_checks counts any nonzero check as stale and returns 1. So in that clone state every bar is refused before a leg runs, clean history or not, and the --regen remedy fails too because --debt-write also exits 2. Calling resolve_remote on a scratch repository on branch main with two remotes returned 'cannot choose a remote: GOV_REMOTE is unset, branch main has no configured remote', so a detached HEAD is not needed. A grep of the spec finds no mention of the bar's own regen check. The effect is contained: exporting GOV_REMOTE or setting GATE_REGEN_CHECK=0 clears it. F1 is an open fork, but its description of option (a) is incomplete, which the brief allows to be reported. The fix names the bar in all three places, makes the choice explicit and adds a criterion, so it cures the class. | sound | - | new:new-caller-of-a-check-goes-unlisted |
| 14 | blast-radius | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 5 user docs, section 6 AC10 | low | low | confirmed | help/red-fix-lane.md:83 prints 'names no leg of tools/gate-legs.json at the index', and the paragraph above it says the hook runs the verb 'Where a message holds a `Red-fix:` line'. Unit 2 section 4 says the trailer texts 'now say `at that commit` where the verb said `at the index`'. The section 5 user-docs line names three other parts of that page and not this one. AC10 checks that the page no longer says a message with no such line starts no python, and its greps do not match 'at the index'. S9 is general and does not list this passage. The result is a stale sample in a help page, with no effect on behaviour. `git grep` found the phrase in help only at that line; the two self-test arms in routed_commits.py are already covered by the spec's statement that those arms are rewritten. The fix covers the whole passage and adds a grep that prints 1 today. | sound | - | class:a-spelling-change-strands-its-readers |
| 15 | blast-radius | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 2 S8 Readers, section 4 Files touched | low | low | confirmed | help/runtime.md:2114-2115 says `commit-msg` names `check-commit`, `commit-keys` or `transition-audit` in the refusal journal. .githooks/commit-msg:186 calls `write_refusal_exit red-fix-trailer 1`, which S8 renames to `routed-commits`. Unit 2's Files touched list and its S8 readers do not hold help/runtime.md, and a grep of the spec for that name prints nothing. The page already omits the old name, so the gap predates this unit, but the unit makes the rule fire for any product commit or merge and leaves the list incomplete. AC10 greps only for the old names, so it would not notice. This is documentation only. `git grep` over help found no second page that lists these rule names, so the fix covers the class. | sound | - | class:a-spelling-change-strands-its-readers |
| 16 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 "What has landed", table row "the remote has other tracking refs and not this one"; same state in TOOL-aLapsedWaiver-3 section 4 "Which commits are landed" (zeros base, cannot be told), "The two verbs", and section 8 F1 | high | high | confirmed | Reproduced in a scratch repository with a bare remote whose HEAD names main and only `feature` pushed. `git for-each-ref refs/remotes` printed only origin/feature. `git remote set-head origin -a` printed 'Cannot determine remote HEAD', rc 1. `git fetch origin` gave rc 0 and brought no main. `git remote set-head origin main` printed 'Not a valid ref', rc 1. By unit 2's table this state is 'the remote has tracking refs and its HEAD names no branch', so the tip cannot be told. In unit 3 a base of zeros with that outcome blocks on all of HEAD. The mark is not read there, and --debt-write exits 0 with nothing written. .githooks/pre-push:3014 exports GATE_PUSH_BASE as the remote's sha, which is zeros for a new branch. So the first push of main with an old violation is refused, and no command the specs print repairs it. Neither 'Where it refuses more than it should' section names the case; unit 2 only advises pushing the default branch first, for a different reason. The path is narrow: it needs old violations, a side branch pushed first, and a host that does not make the first pushed branch its default. On that path the block is permanent short of an override or deleting the tracking ref by hand. The fix cures only the push of the default branch itself. The hook unsets GATE_PUSH_BASE for a branch bar and a bare local bar has none, so the leg still blocks on all of HEAD in both. --debt-write reads no base, so it cannot recognise the state by the proposed test. | instance | - | new:retired-escape-leaves-a-state-with-no-remedy |
| 17 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 "The two verbs", --debt-write step 2 ("and HEAD where the file gives no mark that is an ancestor of HEAD"), against section 2 S11 | high | high | confirmed | Unit 3 section 4, --debt-write step 2 reads: 'Else it is the file's mark, and `HEAD` where the file gives no mark that is an ancestor of `HEAD`. So the first run there files the history through `HEAD`, and no later run moves the mark'. The first sentence contradicts the second and S11. Step 3 then starts at the cutoff and step 6 sets the mark to HEAD, so a new bad commit is filed and excused. I probed this in a scratch repository: two commits, the second one marked, then amended, then `fix: b` on top. `git merge-base --is-ancestor <mark> HEAD` gave rc 1, which selects HEAD. The mark object still resolves, so `rev-list HEAD ^<mark>` still works and lists 2 commits (PINNED 2026-12-25). The leg's third-outcome row says 'or none where there is no file or the clone does not hold that commit' and has no ancestor test, while --debt-check does refuse a mark that is no ancestor. The spec says regen.py --write runs the same command with no remote. The 'no longer catches' list names only a mark moved by hand and a file deleted and made again. AC14 tests only a mark that stays an ancestor. The path is narrow: no tracking ref, plus an amend, rebase, squash or damaged mark. The BY DESIGN trust in the mark does not cover the write moving it. The proposed fix is unsound for three reasons. (1) Its remedy loops. Deleting the file and running the verb again still finds the file at HEAD, which is the settled copy, so the verb refuses again until the deletion is committed. (2) Refusing a missing or doubled mark contradicts S12 ('repairs whatever --debt-check refuses') and the fix does not amend S12. (3) At a merge the mark is read from the merged index and may be an ancestor of MERGE_HEAD alone, so the check's test against HEAD would drop a good mark. | unsound | - | class:fallback-fabricates-the-passing-value |
| 18 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 "The two verbs", state table and --debt-write steps 2 to 6; section 5 error states | medium | medium | confirmed | The shallow refusal (tools/memory-tree/routed_commits.py@fa3d365d:733), the empty id map refusal and the parsed-count refusal all stand inside the body of check_routed_commits. Unit 3 keeps them only in 'The leg' ('An unarmed conf, a shallow clone, an empty id map and a cut log are refused with exit 2 as before'). The table 'What they do depends on the state of the clone' for the two verbs has four rows and none of these states. Section 5 names only the tip outcomes, an absent file, an unparsable line and a blank key. As written, in a shallow clone the mark is not held or is no ancestor, so step 3 starts at the cutoff. The boundary commit has no parent, so the existing rule 'no first parent' files it. A row in the settled copy is then never judged again. The effect is contained: the leg refuses in the same clone, so the lander's bar stops, and a full clone's --debt-check refuses a false row that is not yet settled. The proposed fix is unsound in its empty-map part. Step 5 loads specs with load_named_specs, which reads only the builds that the commits name. That map is legitimately empty whenever the commits after the mark name no id, for example only `fix: a` as in AC1 or only records commits. Refusing on 'an empty id map where specs are tracked' would then stop an ordinary landing at regen.py --write, because both the write and the check would exit 2. The shallow and count parts are right, and so is making the check refuse in the same states. | unsound | - | class:invariant-held-on-one-admission-path |
| 19 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 2 S6 and section 4 "At the commit" / "At a merge"; section 6 AC8 | medium | medium | confirmed | .githooks/commit-msg:185-187 runs the verb and then `[ "$rc" = 1 ] && write_refusal_exit red-fix-trailer 1`, with no test of the output. `python -c "raise ImportError('x')"` printed a traceback and exited 1. main() catches Refusal alone, so any other uncaught error exits 1 too. The pre-push block does tell `1:*routed-commits FAILED*` from any other output. Unit 2 S6 speaks of 'A push check that crashes', the exit table stands only under 'At the push', and AC8 tests only pushes. 'At the commit' and 'At a merge' define only findings (exit 1), a clean exit 0 and, at the merge, exit 2. The block's condition on a `Red-fix:` line and no MERGE_HEAD goes, so the module now starts for every commit and every merge, and a crash would refuse each one and journal it as a `routed-commits` finding. Section 5's risk line speaks of an error in the shared function showing everywhere, but states no crash outcome. The effect is contained: the traceback is visible and repairing the kit clears it. The fix is sound. Every finding the verb prints, in the present kit and in the specced texts, has a line that opens `routed-commits FAILED`, so an older kit under the new hook still refuses properly. A crash that is let through is caught at the push as `routed-commits-unjudged`. The remote CI step fails on any nonzero exit, so no other caller is left. The match must be on any line, since the merge arm prints its count line first, and the fix's words 'with a line that opens' allow that. | sound | - | class:invariant-held-on-one-admission-path |
