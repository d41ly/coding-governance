**Serves:** spec-audit TOOL-aLapsedWaiver-1@rev-2 TOOL-aLapsedWaiver-2@rev-1 TOOL-aLapsedWaiver-3@rev-1
**Caused-by:** TOOL-aLapsedWaiver-1

# Tier-2 review: the spec audit of aLapsedWaiver units 1, 2 and 3 (the routed-commits check)

Provenance: a Tier-2 spec audit at full intensity, run on 2026-12-25 over the three unit specs of the build. No code
exists yet, and the three units land together. Five finder lenses ran (gov-reviewer), then five skeptic batches
(gov-skeptic), then this synthesis (gov-synthesizer). The brief and the replay record served as intent and evidence.

Reviewed: memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md@81f4c13d87b8ff6f8bfa5a6375eefd25712b43ad, memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md@c11f057f577cad3b345be465371d1ad1800dce3e, memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md@deff13cb33d4c3e8dd741068c322f0b344339dd3

ROUND 1

## Verdict: CLEAN WITH FIXES

No blocker stands. Three high, eighteen medium and six low items do, and each names a fix in the text of one or more
specs. The three high items should be fixed before any unit is built: two are in unit 1's `regen.py --fresh`, and one is
unit 3's treatment of a repository with no remote.

## Review shape

The review ran at intensity full: raw 33, confirmed 32, refuted 0, merged 1, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| coherence | yes | 9 | 9 | 0 | 0 | 0 | 0 | 1.00 |
| grounding | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| reuse | yes | 5 | 4 | 0 | 1 | 0 | 0 | 1.00 |
| blast-radius | yes | 7 | 7 | 0 | 0 | 0 | 0 | 1.00 |
| failure-envelope | yes | 9 | 9 | 0 | 0 | 0 | 0 | 1.00 |

- Tally by item: 0 blocker, 3 high, 18 medium, 6 low (27 items).
- Tally by raw confirmed finding: 0 blocker, 4 high, 22 medium, 6 low (32 findings).
- Every finding keeps its binding grade. No grade was changed in synthesis.
- Merged items: ids 10 and 28 (H1), ids 4 and 25 (H3), ids 1 and 2 (M1), ids 6, 11 and 32 (M4).
- H3 holds one medium finding (id 4) and one high (id 25), so the item is high.
- Id 13 was a duplicate of id 11. The harness counts it as merged, and it has no item of its own.
- No refuted finding was shown, so there is no twin to flag.

## Run integrity

- Lenses: 5/5 returned, 0 died.
- Skeptic batches: 5/5 returned, 0 died.
- Verdicts: 0 contradictory demoted to unverified, 0 orphaned duplicate refutations demoted, 1 duplicate refutation
  counted as a merged confirmation, 0 spurious discarded, 0 duplicates.
- Fixes on confirmed findings: 19 judged sound; 8 judged UNSOUND (ids 4, 9, 20, 21, 22, 25, 27, 32); 5 judged
  INSTANCE-ONLY (ids 1, 2, 5, 24, 26); 0 with none proposed; 0 NOT JUDGED.
- Severity on confirmed findings: 0 ungraded by the skeptic, 5 re-graded (ids 14, 18, 26, 27, 30).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes were supplied for coherence, grounding, reuse, blast-radius and failure-envelope.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.
- Preset: unit-spec, with the lenses coherence, grounding, reuse, blast-radius and failure-envelope.
- Intent: 3 spec documents supplied as `specs`, as sibling context.
- Checklist: 13 items, each assigned to exactly one of the 5 lenses (coherence 3, grounding 3, reuse 3, blast-radius 2,
  failure-envelope 2).
- By design: the caller's byDesign.
- Move check: no checked subject moved.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed refuse, 6 class slugs handed, 259 leg names read from tools/gate-legs.json.

No lens and no batch died, so this run is complete.

## Fixes that touch the same text

Several fixes meet in the same tables and functions, so fold these groups together:

- **What counts as landed** (H3, M3, M4, M14, M15, M16, L1, L4): one rewrite of `resolve_landed_tip` in unit 2 and of the
  table "Which commits are landed" in unit 3. It must tell apart: a tip, no remote, a ref that is not there, a remote
  `HEAD` that names no branch, and a refusal of the remote ladder.
- **H3 and M3**: M3 asks for `landed=True` wherever all of `HEAD` blocks. H3 gives a repository with no remote a mark. After
  that mark commits are new, so the lane key can apply to them again.
- **M16 and L4**: the canonical block that L4 wants reused takes `main` where the remote's `HEAD` names no branch. M16
  removes that guess, so the shared half must not carry it.
- **M10 and M17**: both change where `--debt-write` starts from. Design the two as one rule.

## High

### H1. A red fix can declare its own hand-edited file as generated, and so escape the limits (ids 10, 28)

**Specs:** TOOL-aLapsedWaiver-1

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md`, section 4 "`regen.py --fresh <rev>`"
  steps 2, 3, 5 and 7; section 4 "What the check no longer catches"; section 5 security.
- **What is wrong:** `--fresh` reads the `[[generated]]` rows, their `path` and their check command from the `kit.toml`
  files of the commit being graded. A `Red-fix:` commit can add a row to an existing `kit.toml` with a guarded path, or
  with `path = "tools"`, and the check `["python", "-c", "pass"]`. It can also change a kit's `[check]` command. The path
  then counts as fresh. `regen.py` accepts such a check, and nothing requires the row to exist before the commit.
- **Consequence:** the file leaves the line limit (L1) and the guarded-path limit (L2) at the commit, the push and the leg.
  This includes hand-written policy sources such as `.governance/policy.toml`. The `kit.toml` edit is small, adds no file
  and is not guarded, so L1, L2 and L4 miss it. The brief requires that a hand edit of a guarded file is still refused.
  Section 4 discloses only a fix that changes a generator together with its file.
- **Fix (judged SOUND by the skeptic, ids 10 and 28):** take the `[[generated]]` rows, their `when` and `check`, and the
  kit's `[check]` command from the descriptors of the graded commit's first parent. A path is exempt only where the
  parent already declares it. Run that command in the checkout of the graded commit. Where there is no parent, no path is
  fresh. Also count the path where the commit changes the covering kit's `kit.toml`. Add a criterion that the build sees
  fail first, by reading the rows at the graded commit: a red fix that edits `.governance/policy.toml` and adds a row for
  it with an always-passing check exits 1 naming `L2`, and one that adds a row over `tools` exits 1 naming `L1` or `L2`.
- **Left-shift gate:** the `--selftest` arms of that criterion, run by the leg `routed-commits selftest`. For the class, a
  checklist entry: an exemption is read from the first parent, never from the change it exempts.

### H2. `regen.py --fresh` can move the caller's `refs/heads/main` when GIT_DIR is inherited (id 29)

**Specs:** TOOL-aLapsedWaiver-1

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md`, section 4 "`regen.py --fresh <rev>`"
  step 1, and "The caller removes git's own variables".
- **What is wrong:** the verb runs `git init` and sets `refs/heads/main` in a scratch folder, but leaves it to the caller to
  remove an inherited `GIT_DIR`. `regen.py` removes no git variable itself.
- **Consequence:** started from a hook, a suite or a bar that inherits `GIT_DIR`, the verb re-initialises the caller's
  repository and moves its local `main` to the graded commit. A skeptic reproduced this in a scratch repository, where
  `core.bare` also flipped to true. The promise that the verb writes nothing in the caller's repository holds only for a
  caller that strips the variables. `read_fresh_outputs` does. A person or suite that runs the verb as AC2 does may not.
- **Fix (judged SOUND by the skeptic):** have `--fresh` drop the git location variables itself, for every git call and every
  check it starts, after it has resolved the caller's repository. Add an arm that runs the verb with `GIT_DIR` exported
  to a scratch repository and asserts that its refs and its `core.bare` do not change.
- **Left-shift gate:** that arm in the self-test that covers `regen.py`. For the class, a shell or Python check that flags
  `git init` started without the git location variables removed.

### H3. A repository with no remote fails for good once the waiver key is gone (ids 4, 25)

**Specs:** TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "Which commits are landed",
  last row; section 6 AC11; section 8 F1. The outcome that tells "no remote" from "cannot be told" is
  `resolve_landed_tip`'s, in unit 2 section 4 (see L1).
- **What is wrong:** one table row joins "no remote" with "it cannot be told" and blocks on all of `HEAD`. Both debt verbs
  write nothing there, and S7 retires `ROUTED_COMMIT_WAIVED`. F1 describes only several remotes with none chosen, or the time
  before the first fetch. It defends option (a) by saying that the history fails until the remote is named. With no
  remote there is nothing to name.
- **Consequence:** an adopter with no remote and old waived violations goes from green to red at the upgrade, and only a
  rewrite of its history clears it. That is the state this build exists to end. The owner is asked to decide F1 without
  being told of it.
- **Fix (the finders' proposals were REJECTED; this is the skeptics' corrected fix):** give "no remote" its own row in the
  table, its own entry in F1 and its own case in AC11.
  - With no remote, the leg blocks on the commits after the debt file's mark, or on all of `HEAD` where there is no file.
  - One explicit, documented run of `--debt-write` creates the file when none exists. It judges the history through `HEAD`
    and sets the mark.
  - Later runs without a remote never move the mark, so an ordinary `regen.py --write` cannot file a new bad commit.
  - `--debt-check` accepts there a mark that is an ancestor of `HEAD`.
  - The leg's line, the upgrade help and the upgrade step name that command. The step prints it where the key is not empty
    and no remote resolves. Rollout states the chosen consequence.
  - Do not justify a leg that only reports by the commit hook, because no kit ships that hook.
  - Acceptance: a fixture with no remote and one old violation exits 0 after that one write. A new bad commit on the
    default branch exits 1, also after another `regen.py --write`.
- **Left-shift gate:** the no-remote fixture above, run by `routed-commits selftest`. For the class, a checklist entry: a spec
  that retires an escape lists every state that used it and the way out each one has afterwards.

## Medium

### M1. Two criteria compare runs over different commits, so a correct build fails them (ids 1, 2)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md` section 6 preamble and AC1;
  `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md` section 6 preamble and AC12.
- **What is wrong:** each criterion demands that the result with the unit committed equal the result "before", which is the
  last commit of the unit before it. The unit's own commit is graded too. In AC1 the `graded <n>` count and the label
  `RANGE <base8>..<head8>` change. In AC12 the list of shas and the label change.
- **Consequence:** these are the only criteria for unit 2 S1 and unit 3 S9. A builder fails them or relaxes them by eye, and
  the proof that the move changed no verdict is lost.
- **Fix (judged INSTANCE-ONLY; this is the skeptic's class-level fix):** state it in the section 6 preamble of both unit 2 and
  unit 3. Every comparison with "before" runs the old and the new `routed_commits.py` against one clone at one `HEAD`. Swap
  the module file in place in the clone's working tree, so that paths derived from the kit's folder stay the same, and
  vary only the code. Then unit 2 AC1 compares the output, and unit 3 AC12 compares the recorded modes, shas and labels.
  The finder's proposals, one per criterion, each cure the cited criterion alone.
- **Left-shift gate:** a spec check that flags a criterion comparing with "before" where its section names no fixed `HEAD`.

### M2. Unit 2 drops output lines that unit 1's AC9 and existing arms require (id 3)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "At the commit" steps 4 and 5,
  and "What this supersedes".
- **What is wrong:** the message verb prints findings, or the single line `this commit holds every rule`. Unit 1 AC9 requires
  the lines `which no spec defines` and `so its trailer is not read` at exit 0. Unit 2 supersedes only the last case of AC9.
- **Consequence:** unit 1's new arm and the existing arms on `names TOOL-tFix-1, so its trailer is not read` and
  `1 value(s), each a leg of legs.json in the index` go red, with no instruction for the builder. The author also loses the
  only notice that a mistyped id was ignored.
- **Fix (judged SOUND by the skeptic):** either say in unit 2 step 5 that the verb still prints unit 1's two informational
  lines before its verdict line. Or list unit 1 AC9 (both lines), TOOL-dEarlyVerdict-1 AC4 and AC5, and
  TOOL-aSingleRefusal-2 AC2 under "What this supersedes", and name the `--selftest` arms unit 2 rewrites.
- **Left-shift gate:** `routed-commits selftest` already goes red here. For the spec, search the quoted text of each replaced
  message over the arms and list every hit.

### M3. The leg applies the lane key to landed history where all of HEAD blocks (id 5)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "The leg" against its table
  "Which commits are landed".
- **What is wrong:** the leg calls `check_commit_rules` with `landed=False` for the commits that block. For an all-zeros base,
  and for a tip that is absent or cannot be told, those are all of `HEAD`. Today the whole history admits a red fix
  whatever the key says.
- **Consequence:** with `bar.inline-red-fixes` off, every red fix with no unit id that landed while the key was on becomes
  `names no unit`. The leg exits 1 and no waiver is left. The spec does not list this regression.
- **Fix (judged INSTANCE-ONLY; this is the skeptic's class-level fix):** call `check_commit_rules` with `landed=True` in both
  rows whose blocking population is all of `HEAD`, as today's WHOLE mode does. Where the base is all zeros and the tip is
  known, `landed=False` may be used for `HEAD ^<tip>` alone. Add arms with the key off over a history holding a valid red
  fix, one with no remote and one with an all-zeros base. The finder's proposal cures only the row where the tip cannot be
  told.
- **Left-shift gate:** those two arms in `routed-commits selftest`.

### M4. The landed tip is said to be independent of the environment, but GOV_REMOTE chooses it (ids 6, 11, 32)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "At a merge" (the
  `resolve_landed_tip` paragraph) and section 5 security;
  `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 5 security.
- **What is wrong:** unit 2 says that an environment value cannot move the tip, and both security sections say that it comes
  "never from the environment". The function calls `row_grammar.resolve_remote`, which reads the variable `GOV_REMOTE` first.
  Only `GOV_DEFAULT_BRANCH` is excluded, and `GIT_ENV_LEAKS` does not hold `GOV_REMOTE`.
- **Consequence:** in a clone with two remotes, `GOV_REMOTE=<other>` makes that remote's branch the landed tip. A bad commit
  there then counts as landed for the merge arm, the leg's range with no base set, and the debt file. A value that names
  no remote makes the ladder refuse, and the merge arm lets every merge through. No criterion covers either case. The push
  hook sets its own base, which contains the effect.
- **Fix (id 32's proposal was REJECTED; this is the skeptic's corrected fix, and the option the skeptic of id 11 preferred):**
  keep `GOV_REMOTE` as an accepted input, because it is the ladder's own remedy where several remotes exist and none is
  chosen. Correct the security lines: the branch and the sha come from the remote's own tracking refs,
  `GOV_DEFAULT_BRANCH` is not read, and `GOV_REMOTE` can choose which configured remote is asked. Correct the sentence in
  unit 2 section 4 the same way. List the case under "What the check does not catch" in both specs. Print the remote and
  the ref used in the line of the leg and of the merge arm. Add an arm with two remotes: `GOV_REMOTE` selects the tip and
  the output names it, and `GOV_DEFAULT_BRANCH` does not move it.
- **On the other option:** the fixes of ids 6 and 11 were judged SOUND and also allow holding `GOV_REMOTE` aside. The skeptic
  of id 32 found that this breaks the only remedy on a detached `HEAD`, so it is not the fix here.
- **Left-shift gate:** the arm with two remotes in `routed-commits selftest`.

### M5. AC3 cannot observe the checkout it is meant to forbid (id 12)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md`, section 6 AC3.
- **What is wrong:** the criterion puts a `git` wrapper first on `PATH` and expects its log to be empty. `regen.py` starts git
  from Python, which on Windows finds `git.exe` and passes over a wrapper script with no extension. A skeptic reproduced
  it: the log stays empty whatever runs.
- **Consequence:** the only criterion for S4's promise, that a checkout is made only where a counted path is a declared
  output, passes with the checkout in the wrong place. Every over-limit commit then pays for a checkout.
- **Fix (judged SOUND by the skeptic):** observe the checkout from inside Python. Replace the function that makes it with a
  recorder, or set `GIT_TRACE2_EVENT` to a file in the scratch folder and search it for the checkout command. Require the
  same observer to record one checkout for the AC2 call, so that an observer that sees nothing fails.
- **Left-shift gate:** that positive control. For the class, a check that flags a criterion using a `git` wrapper on `PATH`
  against a Python program.

### M6. A killed `--fresh` leaves a whole checkout that nothing sweeps (id 15)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md`, section 4 "`regen.py --fresh <rev>`"
  steps 1 and 7, and section 10.
- **What is wrong:** the spec uses a plain temporary folder and removes it only on a normal end. The house block for an owned
  scratch root sweeps what a killed process left. Section 10 does not name it, although four files of the run-gates kit
  already carry it.
- **Consequence:** the verb runs inside a commit hook and a push hook, and both get killed. Each kill leaves about 336 MB (PINNED 2026-12-25) and
  23184 files (PINNED 2026-12-25) in the temporary folder, and each retry can add another.
- **Fix (judged SOUND by the skeptic):** have `build_scratch_tree` use the `owned_tempdir_py` block with the two blocks it calls
  (`remove_tree_py`, `owned_work_py`), carried inline from `tools/lib/owned_scratch.py` as `held_halves.py` and
  `leg_factory.py` do. Name it in section 10, beside `pass-legs.sh --at`. Add an arm: kill `--fresh` during its checkout, run
  it again, and assert that the first folder is gone.
- **Left-shift gate:** that arm. For the class, a check that a shipped entry point making a repository or a checkout in a
  temporary folder carries the owned block.

### M7. The live ask TOOL-dLinkedLibrary-120 is settled by the key that this unit retires (id 16)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, header `closes` and section 4 "What this
  supersedes".
- **What is wrong:** that ask is accepted when the owner "keeps each in ROUTED_COMMIT_WAIVED or opens a unit reverting it". The
  unit removes the key, closes only TOOL-dLinkedLibrary-128, and gives ask 120 no disposition.
- **Consequence:** an open question to the owner points at a removed key, and its first arm can never hold. A later session
  could bring the key back to answer it.
- **Fix (judged SOUND by the skeptic):** add ask 120 to "What this supersedes". Say that seven of its commits are inside the new
  limits and that `a1c58755` is a debt row. Then either close the ask with this unit on the owner's word, or file its
  accept line again in terms of the debt file.
- **Left-shift gate:** a check that no open ask names a conf key that the tree no longer reads.

### M8. The new `did NOT run` line breaks an arm of a suite that unit 2 does not name (id 18)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "At the push" and "Files
  touched"; section 7 Gates.
- **What is wrong:** under unit 2 every push that publishes a file change looks up the memory-tree kit, and a missing kit
  prints a line. Today only a push with a `Red-fix:` commit does. The `nolib` arm of `.githooks/straggler-guard.test.sh`
  pushes such a change with no kit and requires every `pre-push:` line to be the secret scan's.
- **Consequence:** the leg `straggler-guard arms` goes red at the closing bar and in remote CI, on a file the builder was never
  told to change. Section 7 also leaves out three other legs guarded on `.githooks/`.
- **Fix (judged SOUND by the skeptic):** add `.githooks/straggler-guard.test.sh` to "Files touched". Widen the `nolib` filter to
  admit the new line and assert that it is there once. Add `straggler-guard arms`, `branch-guard self-test`,
  `push-main self-test` and `pre-push bar self-test` to section 7. Have the build run that suite, or its `nolib` block,
  against the new hook.
- **Left-shift gate:** `straggler-guard arms` catches the instance. For the class, a check that a spec's section 7 names every
  leg whose guard matches a file the spec touches.

### M9. The commit hook prints noise where the conf declares no routed paths (id 19)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "At the commit" step 1, and the
  new arm of section 7 for `transition-audit.test.sh`.
- **What is wrong:** the verb now runs on every commit and reads the conf first. A blank `ROUTED_PATHS` or cutoff makes
  `check_conf` refuse with exit 2, and the hook prints its could-not-run line. The spec does not say what the message verb
  does there. The F10 arm of `transition-audit.test.sh` uses such a conf and requires an ordinary commit to print nothing.
  Section 7 changes block F12 alone.
- **Consequence:** the F10 arm goes red. Every commit in a repository that wires this hook with such a conf prints the line. The
  commit still goes through.
- **Fix (judged SOUND by the skeptic):** state what the verb does where `ROUTED_PATHS` or the cutoff is blank. A silent exit 0
  fits, because no product path is declared, and it matches unit 3's rule for its two debt verbs. Otherwise name the F10
  arm and its new expected output. Add an acceptance line for a commit in a repository with the kit and such a conf.
- **Left-shift gate:** the F10 arm, run by `transition-audit arms`, plus that acceptance line.

### M10. `--debt-write` loses a filed row that it cannot parse, and nobody is told (id 20)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "The two verbs",
  `--debt-write` step 1.
- **What is wrong:** the write leaves out a line it cannot parse, prints it, and keeps the later mark. `regen.py --write` shows
  a write's output only when it fails, so the notice reaches nobody. Only commits after the mark are judged, and
  `--debt-check` passes with a row missing.
- **Consequence:** the record of that landed violation is lost for good. The spec promises that a filed row never changes.
- **Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix):** keep exit 0. Where the landed copy holds a
  line that does not parse, keep every row that does parse byte for byte, treat the file as having no mark, and judge the
  landed commits from the cutoff again, so that each violation without a row is filed afresh. Then set the mark. Have the
  leg print that the landed copy held an unparsable line. Add an arm with one malformed row, once with a readable sha and
  once without: `--debt-write` exits 0 and the violation has a row again.
- **Left-shift gate:** that arm in `routed-commits selftest`.

### M11. With several remotes, the prepared landing never files debt (id 21)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "The two verbs" and "What the
  check no longer catches".
- **What is wrong:** `push-main.sh --prepare` runs `regen.py --write` on a detached `HEAD` and passes no `GOV_REMOTE`. With two or
  more remotes the ladder then refuses. The verb exits 0 having written nothing, and `regen.py` drops its line.
- **Consequence:** no landed commit is filed and the mark never moves on that route. Every run of the leg judges the same
  commits again and lists them as `not filed`. The landing that runs on the default branch is not affected. The build does
  not edit `tools/push-main.sh`, so the lander cannot pass the remote.
- **Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix):** separate three cases in
  `resolve_landed_tip`: no remote, a ref that is not there, and a refusal of the ladder. On a refusal both `--debt-write` and
  `--debt-check` exit non-zero with the ladder's own reason, which names `export GOV_REMOTE=<remote>`. `regen.py` then
  reports FAILED with that text. The other two cases keep exit 0. Add an acceptance case with two remotes and a detached
  `HEAD`: without `GOV_REMOTE`, `regen.py --write` fails and prints the reason, and with it exported the row is filed. List
  the case under "What the check no longer catches" for the leg.
- **Left-shift gate:** that acceptance case as an arm.

### M12. An amend that adds product code to the spec commit passes the commit hook (id 22)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "An amend." and "What the
  check does not catch"; section 7.
- **What is wrong:** the spec names only an amend of the message as a case the hook misses. The hook judges the would-be commit
  with `HEAD` as its parent. If the author amends the commit that added the spec, the hook finds the spec at `HEAD` and
  prints `this commit holds every rule`.
- **Consequence:** the amended commit holds the spec and the code together, and the push refuses it. The help page takes its
  list from this section, so it would be wrong too. Section 7 has no amend arm at the commit hook, which the project's
  record of this class requires every time.
- **Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix):** do not refuse on `HEAD`'s own change,
  because that would also refuse the normal commit made after the spec commit. Name the case in "An amend.", in the
  not-caught list and in `help/commit-checks.md`. Word the success line so that it claims only the rules as judged against
  `HEAD` as the parent. Add two F12 arms, the amend of the message alone and the amend that adds code over the spec
  commit, each asserting that the hook passes and that the push refuses. Add
  `memory/gotchas/commit-time-diff-blind-to-amend.md` to "Files touched", recording this check as a stated exception to
  "every time".
- **Left-shift gate:** the two F12 arms, run by `transition-audit arms`.

### M13. The runbook does not give adopters the `merge=ours` line for the debt file (id 23)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "Rollout" and "Files touched".
- **What is wrong:** the debt file needs `merge=ours` in every adopter's attributes. `WIRE-INTO-PROJECT.md` carries the same list
  of generated views as the kit README, but the spec names only the README. `HYGIENE.template.md` and its render
  `memory/HYGIENE.md`, which describe the project folder, are not named either.
- **Consequence:** the mark line changes at every landing. An adopter wired from the runbook gets a conflict there when two
  branches each took a landing, although S6 promises none.
- **Fix (judged SOUND by the skeptic):** add `WIRE-INTO-PROJECT.md` to "Files touched", with the line
  `memory/project/routed-debt.txt merge=ours` in its block of generated views. Add an entry for the file to
  `tools/memory-tree/HYGIENE.template.md` and `memory/HYGIENE.md`. Extend AC13 with a grep for `routed-debt.txt` over the kit
  README and the runbook.
- **Left-shift gate:** a check that the `merge=ours` lists of the runbook and the kit README are equal.

### M14. The first push to a new, empty remote is refused for its whole history (id 26)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "At the push" step 1 and "What
  the check does not catch"; `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4, the
  all-zeros row.
- **What is wrong:** with no remote-tracking ref, `--not --remotes` removes nothing. Every commit since the cutoff is graded as
  new, and the leg blocks on all of `HEAD` too. Neither path reads the debt file. Neither spec names the case.
- **Consequence:** a project that adds its first remote or moves hosts is refused for commits already filed or waived. Its only
  ways out are to skip the hook or to rewrite history. A root commit that touches a product path can never comply. Today's
  hook grades red fixes alone, so this unit widens the refusal. It happens once per new remote.
- **Fix (judged INSTANCE-ONLY; this is the skeptic's class-level fix):** define first publication as "the clone holds no
  remote-tracking ref for the target remote", never as a zero base alone. In that case the push verb and the leg's zeros
  row both leave out commits at or before the debt file's mark. Where no debt file exists, they print the violations and
  let the push pass, so the next landing files them. Where a mark exists, a bad commit after it is still refused. State
  this in both specs. Add criteria for a first remote with no debt file and for a changed host with one. The finder's
  proposal cures the cited instance alone.
- **Left-shift gate:** those two fixtures as arms.

### M15. In a fork, a bad commit already on the upstream branch is judged as new (id 27)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "At a merge",
  `resolve_landed_tip`; `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "Which commits are
  landed".
- **What is wrong:** "landed" means the default tip of one remote. A merge of `upstream/main` into a fork that tracks `origin`
  grades every upstream commit not yet on `origin/main`. The leg blocks on the same commits through `<base>..HEAD`.
- **Consequence:** one upstream violation refuses the merge, with the advice to change the commit on its branch, which nobody
  in the fork can do. `--debt-check` also fails where the chosen remote's branch is behind the one that wrote the mark.
  Exporting `GOV_REMOTE=upstream` lets the merge through, and the pushed range already blocks today.
- **Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix):** do not trust every configured remote. Add
  one declared key that names extra landed refs, for example `upstream/main`, read at the landed revision and not from the
  environment or the graded branch. Subtract those tips from the merge arm's list, from the leg's blocking set including
  the `<base>..HEAD` row, and from the remote CI list, and report their violations as landed. Let `--debt-check` accept a
  mark that is an ancestor of the landed point or of a declared ref. Acceptance with two remotes: a bad commit on the
  declared upstream merges, pushes and is only reported, and the same commit on an undeclared second remote is refused.
- **Left-shift gate:** that acceptance case as an arm.

### M16. The default branch is guessed as `main` where the remote's HEAD is not set (id 30)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "At a merge"
  (`resolve_landed_tip`) and section 8 F2; `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 6
  AC11 and section 8 F1.
- **What is wrong:** where the remote's `HEAD` names no branch, the function takes `main` and ignores `GOV_DEFAULT_BRANCH`. The push
  hook honours that variable for the same repository. Both forks leave this cause out, and F1's remedy is to name the
  remote, which is already known.
- **Consequence:** with a default branch of another name, the leg blocks on the whole history if `origin/main` is absent. If a
  stale `origin/main` exists, it blocks on every landed commit past it. The real remedy, one command, is never printed.
- **Fix (judged SOUND by the skeptic):** do not guess `main`. Where the remote's `HEAD` is not set, report "cannot be told" and
  print `git remote set-head <remote> -a` as the remedy. Add this cause to both forks and to AC11, with a fixture whose
  default branch is not `main`.
- **Left-shift gate:** that fixture in `routed-commits selftest`.

### M17. Before the first debt file is landed, `--debt-write` cannot repair a row that `--debt-check` refuses (id 31)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "The two verbs",
  `--debt-write` steps 1 and 3 against `--debt-check`.
- **What is wrong:** with no landed file, the write starts from the working tree's file, keeps its rows byte for byte and judges
  only commits after its mark. The check refuses a row that today's rules do not reproduce exactly. A verdict can move
  between the first write and its landing, for example when a merge brings the missing spec.
- **Consequence:** the write succeeds and changes nothing, the freshness check stays red and the landing stops. The check's
  printed remedy does not work. Every adopter's first upgrade is in this window. Deleting the file by hand repairs it.
- **Fix (judged SOUND by the skeptic):** where the landed point holds no file, `--debt-write` judges each row of the working tree
  again by the check's own test and drops or rewrites a failing one, or judges from the cutoff. Add a criterion: with no
  landed file and one row whose finding no longer holds, `--debt-write` followed by `--debt-check` exits 0.
- **Left-shift gate:** that criterion as an arm. For the class, an arm that runs the remedy a check prints and then the check.

### M18. The commit hook strips `#` lines that git keeps, and refuses a good commit (id 33)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4 "At the commit" step 2.
- **What is wrong:** the message is always cleaned with `git stripspace --strip-comments`. Git keeps `#` lines in a commit made
  with `-m` or `-F`. The hook then grades a different message from the one that is committed.
- **Consequence:** `git commit -m "#12 TOOL-tFix-1: a"` loses its subject in the graded copy and is refused with `names no unit`,
  while the push and the leg would admit it. Today the cleaning touches red fixes alone. This unit applies it to every
  product commit.
- **Fix (judged SOUND by the skeptic):** follow the cleanup mode git will use. Strip comments only where an editor was used or
  `commit.cleanup` asks for it, and honour `core.commentChar`. If the hook cannot tell, grade the uncleaned message as well
  and refuse only when both fail. Add an arm for a `-m` subject that opens with `#`.
- **Left-shift gate:** that arm, run by `transition-audit arms`.

## Low

### L1. `resolve_landed_tip` has two contracts (id 7)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4, the table "One predicate"
  against "At a merge".
- **What is wrong:** the table gives an empty sha "and why". The merge section gives an empty sha and an empty reason for a
  repository with no remote. Unit 3 prints that reason in a line that must say why.
- **Consequence:** the leg prints an empty reason, and a caller that reads an empty reason as success could take the empty sha
  for a tip.
- **Fix (judged SOUND by the skeptic):** state the three outcomes once in the table: a sha with an empty reason; an empty sha
  with a reason (cannot be told); an empty sha with an empty reason (no remote). Have unit 3 name the text it prints for
  the third. M11 and H3 need these cases kept apart.
- **Left-shift gate:** one arm per outcome in `routed-commits selftest`.

### L2. Units 2 and 3 still amend parts that unit 1 rev-2 no longer holds (id 8)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "What this changes in
  TOOL-aLapsedWaiver-1" and "What this supersedes"; `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`,
  "What this supersedes", last bullet.
- **What is wrong:** unit 3 removes S5, AC7, F2, "The stored answer", `red-fix-fresh` and the `history_store.py` line from unit 1.
  Unit 2 supersedes the staged case of AC9. Unit 1 rev-2 holds none of these.
- **Consequence:** a builder looks for sections that do not exist and may think the revision is wrong. Behaviour is not affected.
- **Fix (judged SOUND by the skeptic):** reword both to the state at rev-2, for example "unit 1 rev-2 already dropped the store",
  and delete the superseding bullets for TOOL-aLapsedWaiver-1.
- **Left-shift gate:** a spec check that a section, scope item or criterion cited in a sibling spec exists at its current
  revision.

### L3. The documentation scope items name files that their criteria never read (id 9)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md`, section 2 S10 against section 6 AC12. The
  same gap is in unit 2 (S9 against AC10) and unit 3 (S10 against AC13).
- **What is wrong:** module docstrings, READMEs, hook comments and the leg descriptor are "Observed by" criteria that do not
  read them. In unit 1 the README half of AC12's grep is already empty today, so it decides nothing.
- **Consequence:** a build can leave these texts describing the old behaviour and still meet every criterion.
- **Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix):** give each named file one grep that is red on
  today's tree.
  - Unit 1: AC1 already covers `RED_FIX_MAX_PATHS` in the `routed_commits.py` docstring. Add that the `routed_commits.py` row
    of the memory-tree README names the fresh-file exemption, and that the `regen.py` docstring names `--fresh`.
  - Unit 2: `line starts no python` is gone from `.githooks/commit-msg`, while the separate sentence at line 148 stays.
    `--grade-commits` stands in the module docstring and in the memory-tree README.
  - Unit 3: `WHOLE beside RANGE` is gone from the `routed_commits.py` docstring. `graded with the WHOLE history beside it` and
    `ROUTED_COMMIT_WAIVED` are gone from the memory-tree README. The leg's `reads` reason in `kit.toml` names the new base.
- **Left-shift gate:** a spec check that each file a scope item names appears in the criterion that observes it.

### L4. The landed point rebuilds the house's `resolve_compare_base` (id 14)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "Which commits are landed"
  (`resolve_landed_point`) and section 10; `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 4
  (`resolve_landed_tip`).
- **What is wrong:** the two new functions together repeat the rule of `resolve_compare_base`, whose canonical copy is
  `tools/lib/compare_base.py` and which the memory-tree kit already carries. Unit 2 rejects that block because it answers
  with a merge base. Unit 3 then needs exactly a merge base, and its section 10 does not name the block.
- **Consequence:** the rule exists twice in one kit, outside the check that keeps the canonical copies equal. No verdict is
  wrong today.
- **Fix (judged SOUND by the skeptic):** split the remote, branch and tip half of the canonical block into one function that both
  callers use, and carry the copies again. Derive the landed point from that half. State the one real difference: the
  block returns the remote tip where `HEAD` is an ancestor of it. If the block stays untouched, name it in unit 3 section
  10 with that reason. A split must keep "no remote" distinct from a refusal.
- **Left-shift gate:** the parity check of the canonical copies, once the shared half is in the block.

### L5. `derive_landing` rebuilds `build_landing_index` of the drift-audit kit (id 17)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md`, section 4 "The file" (the landing), the
  Inventory row `derive_landing`, and section 10.
- **What is wrong:** `build_landing_index` in `tools/drift-audit/drift_report.py` already maps each commit to its landing with one
  git call. Section 10 cites only a throwaway script of the replay record. The spec states no algorithm and no cost.
- **Consequence:** the two implementations can drift. A builder may run one containment check per first-parent commit, and
  `HEAD` has 1328 of those.
- **Fix (judged SOUND by the skeptic):** name `build_landing_index` in section 10 as the algorithm to carry: one
  `rev-list --parents`, the first-parent chain walked oldest first, and each newly reached commit assigned to that landing.
  State that it is carried and not imported because drift-audit is a separate kit, or lift it into `tools/lib` as a
  canonical block that both kits carry.
- **Left-shift gate:** an arm that bounds the number of git calls of `derive_landing`, or the parity check if it is lifted.

### L6. The help page would still say that the hook does not read the lane key (id 24)

- **Where:** `memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md`, section 2 S3, section 5 user docs, and
  AC10.
- **What is wrong:** S3 makes the commit hook read `bar.inline-red-fixes`. Section 5 sends the builder only to "Where a fix over a
  limit is refused", and AC10 does not check the passages that state the opposite.
- **Consequence:** the help page, a README row and a hook comment can contradict the new behaviour while AC10 passes.
- **Fix (judged INSTANCE-ONLY; this is the skeptic's class-level fix):** name every statement that a hook does not read the lane
  key: `help/red-fix-lane.md:390-394` (the commit-msg and pre-push sentences) and `:425`, the `routed_commits.py` row of
  `tools/memory-tree/README.md`, and the comment at `.githooks/commit-msg:173`. In AC10, have a grep for
  `does not read the key either`, `limits does not read the key`, `grading does not read the switch`,
  `does not read the lane key` and `NOT CHECK: the lane key` over `help`, `tools/memory-tree/README.md` and `.githooks` print
  nothing. The finder's two greps cure the help page's cited passages alone.
- **Left-shift gate:** that grep in AC10.

review-shape kind=spec-audit round=1 intensity=full at=synth raw=33 confirmed=32 refuted=0 merged=1 unverified=0 blocker=0 high=4 medium=22 low=6 agents=11 out-tokens=178615 trigger=opt-in shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=4 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 6 AC1 | medium | medium | confirmed | Unit 2 section 6 says the scratch clone holds the change committed and that 'before' is unit 1's last commit. The instruments record's whole.py uses one argv R both as sys.path and as the graded repository. routed_commits.py prints `{label} · graded {graded}`, and derive_commit_range labels RANGE with head[:8]. Unit 2's own commit touches tools/, so it is graded, and the graded count and the label both move. AC1 exempts only the `exit … git calls` lines, so a correct build fails it as literally written. The effect is limited to the acceptance check. The proposed fix cures AC1, but the same pattern (one clone with the change committed, compared with an earlier commit) stands in unit 3 AC12. | instance | - | class:criterion-asserts-what-its-own-command-cannot-show |
| 2 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 6 AC12 | medium | medium | confirmed | Unit 3's section 6 preamble puts the change in the clone and sets 'before' to unit 2's last commit. AC12 requires the modes, the shas and the range label to equal those from before. The code appends (mode, label.split(' (')[0], commits) to `read`, with WHOLE read over HEAD, and the RANGE label ends in head[:8]. An extra commit therefore changes both the WHOLE sha list and the label, and nothing in the spec fixes HEAD for the comparison. The fix cures AC12, but the same defect stands in unit 2 AC1. | instance | - | class:criterion-asserts-what-its-own-command-cannot-show |
| 3 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 'At the commit' steps 4-5 and 'What this supersedes' | medium | medium | confirmed | Unit 2 step 5 says 'With no finding print one line and exit 0', and its sample line is `this commit holds every rule`. Unit 1 AC9 requires `which no spec defines` and `so its trailer is not read` on exit-0 runs, and unit 1's New arm covers AC9. Unit 2's supersedes list names AC9 'in its last case' only, the staged spec, which implies the other cases still hold. The existing arm in routed_commits.py compares `1 value(s), each a leg of legs.json in the index` and `names TOOL-tFix-1, so its trailer is not read` byte for byte. The specs contradict each other and those arms would go red with no instruction. Both options in the fix resolve it. | sound | - | class:arm-literal-strands-on-message-edit |
| 4 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 'Which commits are landed' (row 'no remote, or it cannot be told') and section 8 F1 | medium | medium | confirmed | Unit 3's table joins 'no remote, or it cannot be told' into one row that blocks on all of HEAD. AC11 says 'With no remote the exit is the same', which is exit 1. Both debt verbs exit 0 and write nothing where the landed point is empty, and S7 removes the waiver. F1 describes only several remotes with none chosen, or before the first fetch, and defends (a) with 'fails until the remote is named', which cannot be done with no remote. row_grammar.resolve_remote confirms that no remote gives an empty remote and no refusal. The fork's options are therefore incomplete, which the BY DESIGN block allows reporting. The fix's example pick is wrong: unit 2 section 3 says .githooks/commit-msg is used in this repository alone, and WIRE-INTO-PROJECT.md step 5 says no kit ships it. An adopter with no remote has no commit-hook enforcement from the kit, so a leg that only reports there would enforce nothing. | unsound | - | new:retired-escape-leaves-a-state-with-no-remedy |
| 5 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 'The leg' against its 'Which commits are landed' table | medium | medium | confirmed | Unit 3 'The leg' passes landed=False for the commits that block, and its table makes that all of HEAD for an all-zeros base and for a tip that is absent or cannot be told. Unit 2 defines landed=False as reading the lane key. Today both cases are mode WHOLE, and the code admits a red fix when `mode == "WHOLE" or lane[0][0]`. The docstring says turning the key off reds nothing that landed. With the key off, landed id-less red fixes would become `names no unit`, with no waiver left. The spec does not list this regression. It is limited to key-off repositories in those states. The fix covers only 'because the tip cannot be told' and leaves the all-zeros row, which the claim also names. | instance | - | new:landed-history-graded-as-new-work |
| 6 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 5 security (and TOOL-aLapsedWaiver-2 section 4 'At a merge', section 5 security) | medium | medium | confirmed | Unit 2 section 4 has resolve_landed_tip ask row_grammar.resolve_remote for the remote and excludes only GOV_DEFAULT_BRANCH, concluding that 'an environment value cannot move the tip'. Both section 5 security lines say 'never from the environment'. row_grammar.py reads os.environ GOV_REMOTE as the ladder's first rung. My probe printed ('origin','main','main','') with it empty, and a refusal naming GOV_REMOTE with GOV_REMOTE=gov-runs, so the variable does steer the answer. In a clone with two remotes it selects the other remote's ref. No criterion covers this. It needs a second remote and an exported variable, and a landing with GATE_PUSH_BASE set still blocks, so the effect is contained. The fix either excludes the variable or states it as the intended selector, and adds an arm either way. | sound | - | class:inherited-env-retargets-a-check |
| 7 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 'One predicate' table against 'At a merge' (interface consumed by unit 3) | low | low | confirmed | Unit 2's function table gives resolve_landed_tip two outcomes: a sha with an empty reason, or 'an empty sha and why'. The 'At a merge' part says a repository with no remote gives 'an empty sha and an empty reason'. Unit 3 describes resolve_landed_point as returning 'an empty sha and the reason', and its joined no-remote row promises 'a line that says why'. The contracts disagree, and the no-remote line would have an empty reason. The effect is mostly a blank message. The fix states the three outcomes once and names the text for the third. | sound | - | class:two-answers-to-one-question |
| 8 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 'What this changes in TOOL-aLapsedWaiver-1' and 'What this supersedes' (also TOOL-aLapsedWaiver-2 'What this supersedes', last bullet) | low | low | confirmed | Observed in the pinned blobs. Unit 3 lines (PINNED 2026-12-25) 107-111 say of unit 1 'Its S5, AC7 and F2 go, with the part The stored answer', the name red-fix-fresh and the history_store.py line, and line 261 supersedes them. Unit 1 at rev-2 goes from S4 to S6 and from AC6 to AC8, holds only F1, and its rev-2 log records the removal. Unit 2 lines 214-215 supersede a last case of unit 1 AC9 that now reads 'With a spec for TOOL-tFix-9 in an earlier commit' and leaves the staged case to unit 2. The text is stale and has no effect on behaviour. The fix covers both specs. | sound | - | class:amendment-leaves-its-other-half-standing |
| 9 | coherence | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md:section 2 S10 against section 6 AC12 (same gap: unit 2 S9 against AC10, unit 3 S10 against AC13) | low | low | confirmed | Unit 1 S10 names the two kit READMEs and both module docstrings, but AC12 greps the memory-tree README only for the old bound. My git grep found that bound only in help/red-fix-lane.md:112 and :177 and in the self-test lines of routed_commits.py, so the README half is already green. Unit 1 AC1's 'grep -c RED_FIX_MAX_PATHS ... prints 0' does reach one docstring phrase, but not the regen.py docstring or the README row. Unit 2 S9 names the README, the docstring and the hook comments, and AC10 reads only refusal names and help pages. Unit 3 S10 names the leg descriptor and the docstring, and AC13 reads neither. The proposed greps are faulty. 'starts no python' also stands at .githooks/commit-msg:148, about the commit-key arm, which stays true, so requiring that string gone forces an unrelated edit. 'WHOLE beside RANGE' is already absent from the README (git grep printed nothing), so that half could not fail. The regen.py docstring is not covered. | unsound | - | class:observed-by-claim-no-arm-discharges |
| 10 | grounding | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md:section 4, `regen.py --fresh <rev>` steps 2, 3 and 5; section 4 "What the check no longer catches"; section 5 security | high | high | confirmed | Unit 1 section 4 step 2 writes out the graded commit's own kit.toml files so that 'read_descriptors then answers for the commit'. Step 3 covers any path equal to or under a row's path, and step 7 calls (PINNED 2026-12-25) it fresh when the covering checks exit 0. Nothing requires the row to exist before the commit. regen.py#check_operand skips the script-exists test when argv[1] starts with '-', so ['python','-c','pass'] is accepted, and regen.py puts no limit on `path`. guarded-paths.txt lists no kit.toml, so adding the row is not itself an L2 finding, and L4 does not see a modified file. For contrast, routed_commits.py#read_parent_lists reads the guarded list from the first parent so that a commit cannot change its own list. 'What the check no longer catches' discloses a generator changed together with its file, not a self-declared output, and section 5 says a guarded file is left out 'only when its own check passes'. A hand edit of a guarded file can therefore pass at the commit, the push and the leg. The path is narrow because it needs an added row. The fix does not disturb the waiver list: none of the eleven commits in section 4 changes a [[generated]], path, check, write or when line in a kit.toml (count 0 for each). An altered check script remains possible and falls under the disclosed generator case. | sound | C12 | new:exemption-declared-by-the-graded-change |
| 11 | grounding | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 "At a merge", the `resolve_landed_tip` paragraph; section 5 security (repeated in TOOL-aLapsedWaiver-3 section 5 security) | medium | medium | confirmed | tools/memory-tree/row_grammar.py@d7b2630c:1079 reads os.environ.get('GOV_REMOTE') first. My probe printed ('origin','main','main','') with it empty and a refusal naming GOV_REMOTE with GOV_REMOTE=nosuch. In a scratch repository with two remotes, GOV_REMOTE=fork printed ('fork','main','main',''). GIT_ENV_LEAKS (tools/memory-tree/tree_lib.py@9ecfe307:667-680) holds only GIT_* names, so holding it aside leaves GOV_REMOTE in force. Unit 2 section 4 says 'an environment value cannot move the tip' and its section 5 says 'never from the environment'; unit 3 section 5 repeats it. All three are false. The effect is contained, because the push hook sets the base itself and grades the unpublished commits. Of the two offered fixes, keeping GOV_REMOTE as the documented chooser and correcting the claims is the better one, since the ladder's own refusal tells the user to export GOV_REMOTE. | sound | - | class:inherited-env-retargets-a-check |
| 12 | grounding | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md:section 6 AC3 | medium | medium | confirmed | I reproduced it. With an executable bash script named git first on PATH, python running subprocess.run(['git','--version']) printed git version 2.56.1.windows.1 and no log file existed. The same PATH in bash wrote 'called'. regen.py starts git by its bare name through subprocess (lines 78, 114, 401). The 'logs none' half of AC3 therefore passes on this node wherever the checkout stands, so its stated red condition is never observed. '0 declared' is printed either way. The replacement observer works: GIT_TRACE2_EVENT set to a scratch file recorded argv ['git','--version'] from the same kind of Python call. Requiring a positive control on the AC2 call closes the class. | sound | vacuous-any-over-an-empty-input | class:fixture-passes-by-finding-nothing |
| 13 | reuse | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 'At a merge' (resolve_landed_tip) and section 5 security; relied on by TOOL-aLapsedWaiver-3 section 5 security | medium | - | refuted | duplicate of id=11. It makes the same claim about the same sentences: resolve_landed_tip goes through row_grammar.resolve_remote, whose first rung is GOV_REMOTE, so 'never from the environment' in units 2 and 3 is false. The evidence reproduces (GOV_REMOTE=fork printed ('fork','main','main','')). The added point about branch.<current>.remote is configuration, not environment, and does not make a separate defect. | sound | decision-re-derived-by-a-second-process | - |
| 14 | reuse | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 'Which commits are landed' (resolve_landed_point) and section 10; with TOOL-aLapsedWaiver-2 section 4 resolve_landed_tip | medium | low | confirmed | resolve_compare_base in tools/memory-tree/coverage_join.py (canonical copy tools/lib/compare_base.py) calls the ladder, takes `observed or "main"`, resolves refs/remotes/<remote>/<branch>, then takes the merge base with HEAD and returns a reason when there is none. That is the rule resolve_landed_tip and resolve_landed_point rebuild together. Unit 2 section 10 names it and rejects it because it answers with a merge base. Unit 3 section 4 then mints exactly a merge base as 'new', and its section 10 does not name the block. The block does return the remote tip where HEAD is an ancestor of it, so it cannot be used unchanged for a branch that is behind, as the finding says. What results is a duplicated rule and an incomplete reuse audit, with no wrong verdict, so I grade it low. The fix is workable either way: split the canonical block and carry the copies again, or name it in section 10 with the reason. A split must keep 'no remote' distinct from a refusal, because unit 2 needs an empty reason there. | sound | decision-re-derived-by-a-second-process | class:decision-re-derived-by-a-second-process |
| 15 | reuse | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md:section 4 '`regen.py --fresh <rev>`' steps 1 and 7, and section 10 | medium | medium | confirmed | Spec 1 section 4 step 1 says 'Make a scratch repository in a temporary folder'. Step 7 removes it only on the normal path, and section 10 names no owned root. tools/lib/owned_scratch.py holds owned_tempdir_py ('A kill leaves the root with its owner, for the next suite to sweep'). `git grep -ln` lists held_halves.py, leg_factory.py, measure_legs.py and product_tests.py as carriers in tools/run-gates. regen.py has only `import tempfile` and TemporaryFile. A run inside a bar's owned root is swept with it, but the commit-msg and pre-push callers have no such root, so a kill there strands a whole checkout. The fix uses the house block, whose remove_tree also handles git's read-only objects on Windows. | sound | - | new:killed-run-strands-its-scratch-tree |
| 16 | reuse | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:header `closes` and section 4 'What this supersedes' | medium | medium | confirmed | memory/builds/dLinkedLibrary/BACKLOG.md:24 accepts on 'either keeps each in ROUTED_COMMIT_WAIVED or opens a unit reverting it', and line 79 is its KEEP row. No CLOSED row exists for it, and memory/backlog/TOOL.md:704 shows it OPEN. Spec 3 retires the key, closes only ask 128, and names ask 120 only in the recall line of section 10. Seven of the eight shas are in unit 1's list of rows that go, and a1c58755 is in its AC4. The only other ask naming the key, TOOL-dWellOiledMachine-1014, is CLOSED in dSettledAccounts, so ask 120 is the whole class. The effect is limited to a live owner question whose first arm can no longer be met. | sound | - | new:retired-key-strands-a-live-ask |
| 17 | reuse | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 'The file' (the landing), Inventory `derive_landing`, and section 10 | low | low | confirmed | tools/drift-audit/drift_report.py@86741e7d:4584 build_landing_index maps each commit to its landing from one `rev-list --timestamp --parents`, walking the first-parent chain oldest first. That is the same rule as spec 3's 'oldest commit on the first-parent line of the landed point that holds the commit'. Section 10 cites only options.py of the instruments record, and the spec states no algorithm for derive_landing. `git rev-list --first-parent --count HEAD` printed 1328. The result would still be correct, so this is a reuse and cost gap only. | sound | - | class:decision-re-derived-by-a-second-process |
| 18 | blast-radius | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 "At the push" and "Files touched", section 7 Gates | high | medium | confirmed | .githooks/straggler-guard.test.sh@447ddc61:493 fails if any `pre-push:` line of the nolib push lacks 'the secret scan did NOT run'. That fixture pushes an unpublished commit editing memory/backlog/TOOL.md, and it copies only pre-push with no kit. Today the no-kit line prints only inside `elif [ -n "$_rl_new" ]`, whose list is filtered on `Red-fix:`. Spec 2 drops that filter and says a missing kit prints one line, and its Rollout says so for such repositories, so the arm goes red. The leg `straggler-guard arms` is subject repo, chunk declarations, guarded on `.githooks/`. Unit 2 names neither the suite nor the leg, while units 1 and 3 list the leg. I graded it medium because the failure is a loud red at the bar and ships no wrong result. | sound | - | class:hand-named-gate-list-green-while-the-bar-reds |
| 19 | blast-radius | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 "At the commit" step 1, section 7 New arm for transition-audit.test.sh | medium | medium | confirmed | The F10 arm in tools/memory-tree/transition-audit.test.sh asserts `[ -z "$hout" ]` on an ordinary commit. Its fixture has the memory-tree kit and lib, and write_conf writes no ROUTED_PATHS and no cutoff. check_conf (tools/memory-tree/routed_commits.py@fa3d365d:264-269) raises a Refusal on either blank key, which exits 2, and the commit-msg hook then echoes a could-not-run line. Spec 2 step 1 reads the conf first and never says what a blank key does for the message verb. Its only statement on an unarmed conf is exit 2 for --grade-commits. Section 7 names block F12 alone. The hook still lets the commit through, so the effect is noise and a red arm. A silent exit 0 at the commit cures it, and the push still says the conf is unarmed. | sound | - | class:adopter-migration-sweep |
| 20 | blast-radius | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 "The two verbs", `--debt-write` step 1 | medium | medium | confirmed | regen.py run_writes does `if status == 0: continue`, and print_tail runs only on a failure, so the printed notice of a dropped line reaches nobody. Spec 3 step 1 of --debt-write leaves an unparsable line out and keeps the later mark, and step 2 reads only commits after the mark. --debt-check never fails on a missing row, so the record is lost. The 'no longer catches' list covers a deleted row, not one that the write itself removes. The fix's first option is wrong: the write always starts from the landed copy, so a non-zero exit there repeats on every landing and cannot be repaired through the lander. A landed state would then block later pushes, which the build exists to prevent. The second option covers only lines with a readable sha. | unsound | parser-drops-rows-it-cannot-place | class:parser-drops-rows-it-cannot-place |
| 21 | blast-radius | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 "The two verbs" and "What the check no longer catches" | medium | medium | confirmed | row_grammar.py resolve_remote reads the current branch from symbolic-ref HEAD. With several remotes, no GOV_REMOTE and a detached HEAD it returns the refusal 'cannot choose a remote'. push-main.sh write_prepared_merge runs `git checkout --detach "$R"` and then run_regen, whose call is `"$py" "$top/$dir/regen.py" --write` with no GOV_REMOTE. Only line 2128 hands GOV_REMOTE to a child. Spec 3 makes both verbs exit 0 with one line when the landed point is empty, and regen.py discards that line. The 'no longer catches' list omits the case. The attended landing runs on the default branch, whose configured remote resolves, so only the prepared route is affected, as claimed. The fix fails on both options. A non-zero write beside a --debt-check that still exits 0 is reported by run_writes as 'declined', with no tail and no stop. In the fallback, the mark holds no remote, and no refs/remotes/*/HEAD contains the new merge. | unsound | - | class:advisory-line-no-caller-relays |
| 22 | blast-radius | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 "An amend." and "What the check does not catch", section 7 | medium | medium | confirmed | Spec 2 section 4 step 2 makes the would-be commit with `HEAD` as its parent. check_routed_commits looks the spec up as `{c['parents'][0]}:{p}`, so an amend that adds product code to the commit that added the spec finds the spec at HEAD and passes. The hook then prints `this commit holds every rule`. The real commit's parent is HEAD^, which lacks the spec, so the push refuses it. Both 'An amend.' and the not-caught list name only an amend that changes the message. Section 7's F12 arm lists no amend at the commit hook; only AC6 has one, at the push. The gotcha file does say 'every time' and asks a new commit-time check for the arm, and it is not in Files touched. The push catches the commit, so the effect is contained. On the fix: its second alternative, refusing where HEAD's own change added the only spec, would also refuse the normal fresh commit made right after the spec commit. That is the workflow unit 1's remedy prescribes, and the gotcha record says git gives no signal that tells the two apart. | unsound | C4 | class:commit-time-diff-blind-to-amend |
| 23 | blast-radius | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 "Rollout" and "Files touched" | medium | medium | confirmed | Re-ran the grep. WIRE-INTO-PROJECT.md:338-340 and tools/memory-tree/README.md:215-217 hold the same three merge=ours rows. A grep of the specs for WIRE-INTO and HYGIENE finds neither file named. Spec 3 Rollout points an adopter only at the kit README. The spec itself records that two moved marks conflicted without the driver, and S6 promises no conflict. An adopter wired from the runbook would therefore get a conflict on the mark line. HYGIENE.template.md does open its list with 'the whole of what that directory holds', so it would also be incomplete. The effect is contained, because the write rebuilds the file from the landed copy. The fix covers both lists of attributes and the project-folder description. | sound | - | class:adopter-migration-sweep |
| 24 | blast-radius | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 2 S3, section 5 user docs, AC10 | low | low | confirmed | help/red-fix-lane.md:390 reads 'The `commit-msg` hook's grading does not read the key either', and :425 reads 'does not read the switch, which the push grades'. S3 makes both false. Section 5 sends the builder only to 'Where a fix over a limit is refused', and AC10 checks only the refusal names and the sentence about starting no python. The effect is documentation only. On the fix: its two greps leave other statements of the same class standing. These are the sentence at :393-394 that the pre-push hook's grading does not read the key, whose block calls check_commit_rules with landed=False after this unit; 'it does not read the lane key' in the routed_commits.py row of tools/memory-tree/README.md; and the comment at .githooks/commit-msg:173, 'WHAT IT DOES NOT CHECK: the lane key'. | instance | - | class:amendment-leaves-its-other-half-standing |
| 25 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4, table 'Which commits are landed', last row; section 6 AC11; section 8 F1 | high | high | confirmed | Spec 3's table puts 'no remote, or it cannot be told' in one row that blocks on all of HEAD. AC11 says that with no remote the exit is the same (1), and that both debt verbs write nothing. F1 describes only 'several remotes with none chosen, or before the first fetch', and option (a) says the history 'fails until the remote is named'. With no remote there is nothing to name. resolve_remote's docstring treats no remote as its own case with no refusal. Today ROUTED_COMMIT_WAIVED excuses the WHOLE history; after S7 nothing does. A repository with no remote and old waived violations therefore goes from green to red for good. The F1 fork is open, but its options are incomplete, which the BY DESIGN block allows to be reported. The path is narrow and the refusal is permanent. On the fix: with the local default branch as the landed point, every commit made directly on that branch is landed at once, so a new bad commit there never blocks and the proposed AC fails. The mark option has no mark to read, because the debt verbs write nothing without a remote, and the fix does not change that. | unsound | - | new:retired-escape-leaves-a-state-with-no-remedy |
| 26 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 'At the push' step 1; section 4 'What the check does not catch' (and spec 3 section 4, the 'all zeros' row) | high | medium | confirmed | Spec 2 lists commits with `--not --remotes`. With no remote-tracking ref nothing is excluded, so the whole history is handed to check_commit_rules with landed=False, less the commits before the cutoff. Spec 3's zeros row blocks on 'all of HEAD', and AC2 pins 'A base of zeros exits 1'. Neither path reads the debt file or a waiver. Today's `_rl_new` line in .githooks/pre-push filters on `^red-fix`, so unit 2 does widen the refusal to commits that name no unit. The 'no first parent' violation is there in check_routed_commits. Neither spec names the first publication to an empty remote. I grade it medium: it happens once per new remote and clears after one push past the hook. On the fix: its preferred form leans on the debt file's mark, but a project adding its first remote has none, because spec 3's verbs write nothing without a remote. Keying on a zero base also covers every newly created branch, where a hand-moved mark could hide new commits. | instance | - | new:landed-history-graded-as-new-work |
| 27 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 'At a merge', resolve_landed_tip (and spec 3 section 4 'Which commits are landed') | high | medium | confirmed | resolve_landed_tip takes its remote from resolve_remote, which returns one name: GOV_REMOTE, else branch.<cur>.remote, else the only remote. The merge arm leaves out only HEAD and that tip. A merge of upstream/main into a fork tracking origin therefore grades every upstream commit not on origin/main and advises changing the commit on its branch. Spec 3's first table row also blocks `<base>..HEAD` whatever the tip, so the push bar refuses the same commits. The mark clause of --debt-check (exit 1 when the mark is no ancestor of the landed point) also fails when the chosen fork's main is behind. A grep of the build finds no mention of an upstream remote. 'Never' is somewhat overstated: exporting GOV_REMOTE=upstream lets the merge through, and the pushed range already blocks today, since RANGE reads no waiver. Hence medium. On the fix: leaving out the default tip of every configured remote would excuse any bad commit on a contributor's fork as soon as that fork is added as a remote. It also does not say how the `<base>..HEAD` row or the mark check would change. | unsound | - | new:landed-history-graded-as-new-work |
| 28 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md:section 4 '`regen.py --fresh <rev>`' steps 3, 5 and 7; 'What the check no longer catches'; section 5 security | high | high | confirmed | Spec 1 section 4 step 2 writes out the graded commit's own kit.toml descriptors, step 5 takes each row's `check` or the kit's `[check]` argv from them, and step 7 calls a path fresh when those checks exit 0. guarded-paths.txt holds `.governance/policy.toml`, `instructions.toml` and `deploy.toml`, which are hand-written. A grep of the kit.toml `path =` rows shows no generated row covers them today. A red fix that adds one such row with an always-true check, beside a hand edit, gets the path out of L2. The kit.toml edit is a small change to an existing file, so L1 and L4 pass too. The limitation list discloses only a fix that changes the generator and the file to match, not a row or argv minted in the graded commit. check_red_fix_limits already reads the guarded list from the first parent through read_parent_lists, so the parent side is the precedent. This breaks the brief's rule that a hand edit of a guarded file is still refused, on a deliberate and narrow path. The fix closes both the added row and the changed argv. The covering kit's kit.toml is changed by none of the eleven commits section 4 lists (d1df0f2d touches the memory-tree and playbook descriptors, while gate-legs.json is covered by run-gates), so AC4 still holds. | sound | - | new:exemption-declared-by-the-graded-change |
| 29 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md:section 4 '`regen.py --fresh <rev>`' step 1 and 'The caller removes git's own variables' | high | high | confirmed | Spec 1 section 4 says 'The caller removes git's own variables', and AC2 runs the verb directly. regen.py removes no git variable: grep found only the GIT_OPTIONAL_LOCKS env at 343 and 404, a comment at 65 and the knob read at 472. I reproduced the consequence in a scratch repository with a linked worktree. With GIT_DIR set to the worktree's git folder, `git init --template= -b main` in an empty folder, then `git update-ref refs/heads/main <other>`, moved the caller's refs/heads/main from addaa104 to 96de5a35. It also flipped core.bare from false to true and left the empty folder empty. The promise 'writes nothing in the caller's repository: no ref' therefore holds only for a caller that strips. The planned caller does, through run_git's environment, so the path is narrow. The fix strips the variables inside the verb after the caller's repository is resolved, which covers every caller and every check it starts. | sound | C5 | class:inherited-git-dir-pins-the-work-tree-to-the-cwd |
| 30 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 'At a merge', paragraph on `resolve_landed_tip`; section 8 F2 (and spec 3 section 8 F1) | high | medium | confirmed | Spec 2 section 4 says the branch is the one the remote's HEAD names, '`main` where it names none', and that GOV_DEFAULT_BRANCH is not read. row_grammar.resolve_remote returns an empty `observed` in that case, so the guess is the new code's own. With default branch `trunk` and HEAD unset, an absent origin/main means the landed point cannot be told, and spec 3's table then blocks all of HEAD. A stale origin/main gives an old tip, and landed commits past it block. F2 of spec 2 and F1 of spec 3 list only several remotes or no first fetch as causes, and F1's remedy is 'how to name the remote', which does not help here. .githooks/pre-push line 626 already prints `git remote set-head`, and migrate_backlog.py line 1436 refuses to guess `main`. So the forks are incomplete, which the brief allows reporting. The effect is a false red with a one-command repair, hence medium. The fix does not break remote CI: remote-ci.yml sets or checks origin/HEAD before the bar. | sound | - | class:two-guards-one-question-two-answers |
| 31 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md:section 4 'The two verbs', `--debt-write` steps 1 and 3 against `--debt-check` | medium | medium | confirmed | The steps in spec 3 section 4 give this result. With no file at the landed point, `--debt-write` starts from the working tree's file, reads only commits after its mark, and keeps existing rows 'byte for byte'. `--debt-check` refuses a row the landed copy lacks unless today's rules give the commit exactly that finding. A stale row at or before the mark is therefore refused by the check and never touched by the write, although the check prints the write as the remedy. The spec says itself that 'A verdict on old history moves by itself'. AC4 tests a moved verdict only after the file is 'written and landed', and 'What the check no longer catches' names only a missing row in the first file, not a stale one. The window ends at the first landing, and deleting the file by hand repairs it, so the effect is contained. Re-judging the unlanded rows by the check's own test, or judging from the cutoff, makes the write and the check agree. | sound | - | class:remedy-offered-before-the-check-that-refuses-it |
| 32 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 'At a merge' (`resolve_landed_tip`) and section 5 security; spec 3 section 5 security | medium | medium | confirmed | Spec 2 section 5 says the tip comes 'never from the environment', and spec 3 section 5 says the same of what is landed. Both use row_grammar.resolve_remote, whose line 1079 reads `os.environ.get("GOV_REMOTE")` first. Spec 2 section 4 excludes only GOV_DEFAULT_BRANCH, and section 10 holds aside only git's own variables. tools/policy/guard.py line 40 lists GOV_REMOTE as a known way to move the landed revision. No AC sets it. With two remotes the variable therefore picks the landed tip, against both statements. On the fix: its first option, holding GOV_REMOTE aside, breaks the ladder. With several remotes and a detached HEAD, or a branch with no configured remote, the ladder refuses and tells the user to `export GOV_REMOTE=<remote>`. That is its only remedy on a detached HEAD, and it would then be ignored. The leg would block on the whole history with no way to follow the printed advice. | unsound | - | class:inherited-env-retargets-a-check |
| 33 | failure-envelope | memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md:section 4 'At the commit' step 2 | medium | medium | confirmed | Spec 2 section 4 step 2 always cleans the message with `git stripspace --strip-comments`. My scratch commit made with `-m "#12 TOOL-tFix-1: a" -m body` kept `#12 TOOL-tFix-1: a` as its subject in `git log`. The same text through `git stripspace --strip-comments` printed only `body`. The hook would therefore grade a commit with subject `body` and refuse it with `names no unit`, while the leg and the push read the real subject and admit it. Today the cleaning stands only in the --red-fix-message path (routed_commits.py line 2403), which commit-msg starts only for a message with a `Red-fix:` line, so this unit widens it to every product commit. No AC or listed limit covers it. The effect is a false refusal at the commit that rewording avoids. The fix follows git's own cleanup mode, and its fallback can only defer a doubtful case to the push, which grades the real commit. | sound | - | class:two-guards-one-question-two-answers |
