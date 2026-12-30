**Serves:** diff-review TOOL-aSelfIndexedClose-1 TOOL-aSelfIndexedClose-2
**Caused-by:** TOOL-aSelfIndexedClose-1

# aSelfIndexedClose — Tier-2 diff review, round 1

*2026-12-30. The subject is two fixes. Unit 1: the unattended driver's `--close` renders and stages the build's generated views itself, through `write_close_views` in `tools/unattended/unattended.sh`. Unit 2: the fold text of `tools/workflows/unattended-unit.js` and step 6 of `tools/roles/SKILL.template.md` order a brief that the renderer takes for `gov-spec-writer`, and `check_brief_texts_arm` in `tools/roles/render_agents.py` joins both texts to the role file. Citations carry the blob at the reviewed head.*

**Range reviewed: `ae71ccf857b576ed324d69780a9c84062dbc18e0...b9aeca25ba7b3e01de61bba356597ddc58a00e58`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or HIGH.
Two MEDIUM items are live defects in unit 2's instruction texts.
M1: the fold text creates a second brief record and never says what later renders must pass, so the next render without a prompt input refuses.
M2: step 6 orders that option on later renders and never names its value, so a session can hand on the wrong record and nothing reports it.
Two MEDIUM items, M3 and M4, are missing checks over unit 1 code that is right today.
M3 leaves the rule that the close stages no path another process changed without a check that can fail.
The two LOW items are wrong or narrow instructions that the close prints to its operator.
All seven fixes were judged sound.

## Review shape

Intensity light, raw 7, confirmed 7, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

**Adjudicated tally.** By item: 0 BLOCKER, 0 HIGH, 4 MEDIUM, 2 LOW, 6 items. By raw confirmed finding: 0 blocker, 0 high, 5 medium, 2 low, 7 findings. Every finding keeps its binding grade.

| item | severity | findings | subject |
|---|---|---|---|
| M1 | MEDIUM | 1, 3 | the fold text makes a second brief record and omits the later-render rule |
| M2 | MEDIUM | 4 | step 6 orders `--input prompt=` on later renders and names no value |
| M3 | MEDIUM | 6 | no arm fails if the close's render loses its `own` argument |
| M4 | MEDIUM | 7 | three states of `write_close_views` have no arm |
| L1 | LOW | 2 | a failed stage prints a repair that stages nothing |
| L2 | LOW | 5 | the close tells its operator to commit less than it staged |

**Run integrity.** Lenses 3/3 returned, 0 died. Skeptic batches 4/4 returned, 0 died. Contradictory verdicts demoted 0, orphaned duplicate refutations demoted 0, duplicate refutations counted as merged 0, spurious verdicts discarded 0, duplicates 0. Fixes on confirmed findings: 7 judged sound, 0 judged unsound, 0 judged instance-only, 0 none proposed, 0 not judged. Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded. Unverified findings: 0.

**What this run did not cover.** This was a light review and not a full one. The security and intent lenses were not run, so their classes were swept only through the checklist shares.

**Inputs.** No lens notes were supplied, so every lens ran on the kit's generic brief. Two spec documents were supplied. The checklist held 74 items over the range `ae71ccf857b576ed324d69780a9c84062dbc18e0..b9aeca25ba`, each assigned to exactly one lens: correctness 25, seams 25, verification 24. By design: the caller's list, and 1 invariant from the checklist's by-design block. Dispositions: `none` was refused, 74 class slugs were handed and 262 leg names were read from `tools/gate-legs.json`.

**Roles.** Finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.

**Twins.** No refuted finding and no same-address pair was shown, so there is none to flag.

## MEDIUM

### M1 — the fold text makes a second brief record and omits the rule that keeps later renders working

**Findings:** 1 (medium), 3 (medium).

**Where:** `tools/workflows/unattended-unit.js@3c1f48ba:891`, against the lookup at `tools/roles/handoff.py@2164692c:1061`. The same gap is in `help/deviation-close.md@d4414aa1:102` and `tools/workflows/README.md@e5c1f752:900`.

**What is wrong.** The fold text now orders a fold record that holds both `## The prompt` and `## The brief`.
`resolve_brief_record` counts a file under `prompts/` with both headings as a brief record, and refuses when it finds two and no `--input prompt=` is given.
The fold text passes that option for the fold's own render and says nothing about the renders after it.
Only step 6 of the Skill states the later-render rule, and a session reads step 6 on `diverged: true`.
A session with a fold is on `committed: true`, where step 5 says only to act on the fold as it says.
The old text ordered no `## The prompt` heading, so the second match is new in this diff.

**Consequence.** In a build with one brief record, one fold routed to the spec writer makes every later render with no prompt input refuse.
That covers each role that reads a `brief:` key: `gov-builder`, `gov-reviewer`, `gov-researcher`, `gov-planner`, `gov-architect` and `gov-spec-writer`.
The route printed at `tools/roles/kit.toml@95af2318:233` passes no prompt input.
A probe confirmed it: a build brief beside a fold record of the old shape resolved to the build brief, and beside one of the new shape raised `holds 2 brief records`.
The effect is contained, because the refusal is loud and names its remedy, and because the harness's own builder dispatch passes the brief's path.

**Fix (judged sound).** Add one sentence to the fold text after the spawn order.
It says that every later render of this build passes `--input prompt=<the build's own brief>`, since a render without it refuses once two records hold both headings.
Word it so that a later fold's or revision's own render keeps its explicit `<that record>`.
Move the `QF5_ROUTE` pin at `tools/workflows/unattended-build.test.sh` line 1580 with it, and say the same in `help/deviation-close.md` and `tools/workflows/README.md`.

**Left shift.** Extend `check_brief_texts_arm`, in the `roles render selftest` leg: each cut that orders `## The prompt` must also name the later-render rule.
The fold text's cut must then close after `next dispatch`, since it closes today at `Render the spec writer`, before the new sentence.

### M2 — step 6 orders `--input prompt=` on every later render and names no value for it

**Finding:** 4 (medium).

**Where:** `tools/roles/SKILL.template.md@f4c6bbc7:197`, and its render at `.claude/skills/build/SKILL.md@635b13b0:197`

**What is wrong.** Step 6 says to spawn the spec writer with `--input prompt=<that record>`, and then to pass `--input prompt=` on every later render of the build.
The second option has no value, and the only path the sentence names is the revision record.
Later renders need the build's own brief, because the revision record's `### Goal` is the builder's `why` for one unit.

**Consequence.** A session that passes the revision record on gets a clean render, since `resolve_brief_record` returns whatever path it is handed.
`gov-planner`, `gov-researcher`, `gov-reviewer` and `gov-architect` then read one unit's divergence reason as the build's goal.
A later spec writer reads it as the prompt too.
Nothing reports the error.
The effect is limited, because it takes a misreading, step 3 names `<briefPath>` for the builder, and the other sub-heads are copied from the real brief.

**Fix (judged sound).** Name the value: "and pass `--input prompt=<the build's brief>` on every later render of the build, never that record, since a render without it refuses once two records hold both headings".
Then re-render `.claude/skills/build/SKILL.md`.
Use the same words in M1's sentence, so the two texts state one rule.

**Left shift.** The arm extension of M1 covers this item if it asserts the value as well as the option: a bare `--input prompt=` in either cut fails.

### M3 — no arm fails if the close's render loses its `own` argument

**Finding:** 6 (medium).

**Where:** `tools/unattended/unattended.sh@e645b6d0:17374`

**What is wrong.** `write_close_views` calls `render_index_views own`.
The `own` argument is what keeps the close from staging a path that another process changed during the render.
In the five new arms nothing but the generator writes during the render, so none of them tells the call with `own` from the call without it.
AC1 and AC2 stage only the build README, AC3 and AC4 return before the render, and AC5 replaces the helper with a stub.
The `--open-build` arms exercise the mode, but through other callers.

**Consequence.** The code is right today, and the stated security rule has no guard at this call.
The neighbouring `write_ask_views` calls the same helper with no argument, so an edit that aligns the two would pass every arm.
The close would then stage whatever another session saved during the render, and under `in-place` commit it into the LANDING record.

**Fix (judged sound).** Add an arm over `build_rv_fixture in-place green` and `build_rv_fixture primary green`.
Its generator copy also writes an untracked file, such as `src/theirs.sh`, during `--write`.
Commit that copy first, so that it does not count as a dirty input.
Assert that the file is absent from the close's commit, or from the stage under `primary`.
Assert also that the close line holds `; left unstaged, changed outside this render: src/theirs.sh`.
See the arm red with `own` removed, and raise the skip count and both floors to match.

**Left shift.** The arm is the gate, in `tools/unattended/unattended.test.sh`.

### M4 — three states of `write_close_views` have no arm

**Finding:** 7 (medium).

**Where:** `tools/unattended/unattended.test.sh@911b937c:20712`, over the branches at `tools/unattended/unattended.sh@e645b6d0:17376`

**What is wrong.** The new arms reach the miss line only through `IV_WHY`: AC3 with a dirty input and AC4 with no generator.
No arm reaches a generator that runs and fails, a stage that git refuses, or the suffix that names paths left unstaged.
The fail arm of `build_ln_inherited` runs a close with a failing generator, and asserts nothing about the `--close` line.

**Consequence.** The code is right today.
If the `IV_RC` or the `IV_STAGED` branch is deleted, the close prints `re-rendered the generated views and staged N path(s)` over a render or a stage that failed, and every arm stays green.
The operator then meets a stale index under a line that says the opposite.
Section 4 of the unit's spec names this failure as a bug class of the helper.

**Fix (judged sound).** Add three arms that drive the shipped helper.
- A committed generator that writes a view and then exits 1: assert `were not re-rendered and staged: the generator exited 1`, its indented output, and a close that exits 0.
- A failed `git add`, through the PATH shim that `run_render_helper` builds for `addfail`: assert `git could not stage the`.
- A non-empty `IV_LEFT`: assert the suffix. M3's arm can carry this one.

The `addfail` arm needs a dispatch entry of its own, because `run_render_helper` falls through to `write_run_record`.
Its stub generator must also print a `build-index: rendered <blob> <path>` line; otherwise `own` puts the path in `IV_LEFT` and no `git add` is tried.
See each arm red by deleting its branch, and raise the skip count and the floors.

**Left shift.** The arms are the gate, in `tools/unattended/unattended.test.sh`.

## LOW

### L1 — a failed stage prints a repair that stages nothing

**Finding:** 2 (low).

**Where:** `tools/unattended/unattended.sh@e645b6d0:17384`

**What is wrong.** Where the render succeeded and git refused the stage, for example under a held index lock, the close prints `repair: the --write mode of <generator>`.
The views on disk are already fresh, so a second `--write` moves nothing and stages nothing.
`write_ask_views` prints `stage them by hand` for the same state of the same helper.

**Consequence.** An operator who follows the printed repair still meets the refusal of a hook that grades the index.
The effect is small: the same line names the real cause and the paths, the state is rare, and the hook still refuses a stale index.

**Fix (judged sound).** In the `IV_STAGED` = 0 branch, make the repair the staging of the named paths, as `git add -- $IV_PATHS` or as the sibling's `stage them by hand`.
Keep `derive_index_repair` for the no-generator, dirty-input and failed-generator states.
No other stage-failure message prints the wrong repair.

**Left shift.** M4's `addfail` arm also asserts that the repair names the stage and not `--write`. The fix's own probe holds `index.lock` across the stage.

### L2 — the close tells its operator to commit less than it staged

**Finding:** 5 (low).

**Where:** `tools/unattended/unattended.sh@e645b6d0:17795`

**What is wrong.** Under `primary` the close now stages the rendered views for the commit the operator owes.
Its closing line still says only `COMMIT the run-state file`.
The help page says that commit carries what the close staged.

**Consequence.** A session that takes the line literally and commits only `RUN.md` by path leaves the staged README, live view and flake record behind.
A hook that grades the index can then refuse the commit, or the paths left behind dirty the tree for the landing.
That is the last-step stall unit 1 set out to remove.
A plain `git commit` carries everything, so the effect is narrow.

**Fix (judged sound).** Print "COMMIT everything this close staged, the run-state file and the views with it, in one commit, then land with: $LANDER".
Keep the `close OK` prefix.
Three arms match the old words and change with it: `tools/unattended/unattended.test.sh@911b937c:1885`, `:17116` and `:18969`.

**Left shift.** Those three arms then pin the new words, and AC2's arm can assert them where it already reads the stage.

review-shape kind=diff-review round=1 intensity=light coverage=skip at=synth raw=7 confirmed=7 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=5 low=2 agents=8 out-tokens=52275 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/workflows/unattended-unit.js@3c1f48ba:891 | medium | medium | confirmed | Read tools/workflows/unattended-unit.js@3c1f48ba:884-897. The fold text now orders both `## The prompt` and `## The brief`, and passes `--input prompt=<that record>` for the fold's own render only. It says nothing about later renders. resolve_brief_record (tools/roles/handoff.py@2164692c:1061-1072) raises when more than one file under prompts/ holds both headings and no prompt input is given. render_handoff calls it (tools/roles/handoff.py@2164692c:2424-2425) whenever a role's reads hold any `brief:` key. dClosedLoop/prompts holds 8 such records by grep. At the base the text ordered `no ## The prompt`, so this diff introduces the second match. The later-render clause exists only in Skill step 6, under `diverged: true`. Step 5, the committed path, says only to act on the fold as it says. The generic spawn commands at Skill lines 124 and 131 do not name `--input prompt=` as mandatory. Step 6's bare `--input prompt=` also does not say which record, and it directly follows `<that record>`. Spec unit 2 section 4 accepts the refusal as a price only because later renders are told to pass the option, and the fold path is never told that. The refusal is loud, names its remedy and loses nothing, so the effect is contained. Fix: it adds the clause to both texts that create such a record, names the record, and has the arm hold both. A later fold's or revision's own render still carries its explicit `<that record>`, which the added clause should be read as excepting. | sound | invariant-held-on-one-admission-path | class:invariant-held-on-one-admission-path |
| 2 | correctness | tools/unattended/unattended.sh@e645b6d0:17384 | low | low | confirmed | Read write_close_views (tools/unattended/unattended.sh@e645b6d0:17372-17387). The IV_STAGED=0 branch sets `why`, then falls to the shared line ending `repair: $IV_FIX$(derive_index_repair)`. derive_index_repair (tools/unattended/lib-unattended.sh@ba02d36f:808-815) prints only `the --write mode of <generator>`. In render_index_views IV_FIX is set only for a dirty input, so it is empty here. With IV_RC=0 the views on disk are already fresh, and a rerun of --write stages nothing. The sibling write_ask_views (15919-15921) prints `stage them by hand` for the same state. The spec's table gives one repair for any miss, but the wrong repair remains a defect. The same line does say `git could not stage the N path(s) the render moved: <paths>`, so the reader still sees the real cause, and the hook still refuses a stale index. The effect is a misleading hint on a rare path. Fix: a repair that names staging in the IV_STAGED=0 branch, with derive_index_repair kept for the other states, cures it. The other stage-failure messages, in write_ask_views and the run-record render near 23516, do not print the --write repair, so no other instance is left. | sound | - | class:two-answers-to-one-question |
| 3 | seams | tools/workflows/unattended-unit.js@3c1f48ba:891 | medium | medium | confirmed | I called resolve_brief_record(dir, None) over a build brief plus a fold record. The old fold shape (no `## The prompt`) resolved to a-brief.md. The new shape raised `holds 2 brief records (a-brief.md, b-fold.md); name one with --input prompt=<path>`. tools/roles/handoff.py@2164692c:2424 calls the resolver whenever a role reads any `brief:` key, optional or not. So gov-builder, gov-reviewer, gov-researcher, gov-planner, gov-architect and gov-spec-writer all refuse when rendered without a prompt. The printed route at tools/roles/kit.toml@95af2318:233 passes none. The later-render rule was added only to step 6 of the Skill, under `diverged: true`. The fold text (tools/workflows/unattended-unit.js@3c1f48ba:888-897), help/deviation-close.md:102-107 and the workflows README bullet never state it. Spec 2 section 4 records the price but claims only that S2 says it for later renders, so the fold path is a gap and not a by-design choice. The effect is contained: the refusal is loud and names the remedy, and the harness's own builder dispatch passes briefPath. The proposed fix puts the rule on every text that orders the record and has the arm hold it. The wider cut still contains every heading the arm needs. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 4 | seams | tools/roles/SKILL.template.md:197 | medium | medium | confirmed | tools/roles/SKILL.template.md:196-198 and its render at .claude/skills/build/SKILL.md:196-198 say `--input prompt=<that record>`, then `pass --input prompt= on every later render of the build` with no value. The only path named in the sentence is the revision record. resolve_brief_record returns any path it is handed without a check (tools/roles/handoff.py@2164692c:1065-1066), so passing the revision record renders cleanly. The revision record's Goal is the builder's `why`. gov-planner, gov-researcher, gov-reviewer and gov-architect read brief.goal, and gov-spec-writer reads brief.prompt and brief.goal, so each would silently get one unit's divergence reason as the build's goal. The wording is new in this diff. The effect is limited because it needs a misreading, step 3 names <briefPath> for the builder's facts, and the other sub-heads are copied from the real brief. The fix names the value and rules out the record, in the template and its render, which are the only places this instruction appears. | sound | - | gate:roles render selftest |
| 5 | seams | tools/unattended/unattended.sh@e645b6d0:17795 | low | low | confirmed | tools/unattended/unattended.sh@e645b6d0:17793-17795 now calls write_close_views under primary, with a comment that the operator's commit carries the views. The next echo still says only 'COMMIT the run-state file'. The help page (An unattended close renders its own views) says the operator commits 'from what the close staged', so the close's own instruction is narrower than its documentation. The sentence is unchanged from the base (17771 there), but this diff puts the rendered views into that owed commit, which makes the instruction incomplete for them. A path-limited commit of RUN.md leaves the staged README and flake record behind. A plain git commit carries everything, and the preceding line names the rendered paths, so the effect is small. Fix: the new wording cures the only site that prints this instruction. Three arms match the old words (tools/unattended/unattended.test.sh@911b937c:1885, 17116, 18969) and must change with it; the fix's own instruction to grep the suite first finds them. | sound | - | class:amendment-leaves-its-other-half-standing |
| 6 | verification | tools/unattended/unattended.sh@e645b6d0:17374 | medium | medium | confirmed | I read render_index_views (tools/unattended/unattended.sh@e645b6d0:15828 on). With no argument, any path that is new after the render falls to the stage+= branch and is git-added. With own, a path whose blob the generator did not report goes to IV_LEFT. In the five new arms (AC1 to AC5) nothing but the generator writes during the render, AC3 and AC4 return before it, and AC5 stubs write_close_views, so none tells the two modes apart. A search of tools/ finds 'changed outside this render' only in unattended.sh. The helper's own mode is exercised by the --open-build arms (tools/unattended/unattended.test.sh@911b937c:6799-6806, a file saved during the render), but those go through the opener's callers and cannot see the argument dropped at line 17374. The code is correct today, so this is an unguarded stated invariant, not a live defect. Fix: a generator copy that writes an untracked src/theirs.sh during --write gives different results with and without own, in both the commit or stage and the printed line. Committing that copy first keeps it from counting as a dirty input. Covering both lander modes reaches both callers of write_close_views. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 7 | verification | tools/unattended/unattended.test.sh@911b937c:20712 | medium | medium | confirmed | I read write_close_views (tools/unattended/unattended.sh@e645b6d0:17372-17387). It has separate branches for IV_WHY, IV_RC != 0 and IV_STAGED = 0, an IV_LEFT suffix, and an indented RB_OUT print. The new arms AC1 to AC5 assert only the success line and IV_WHY misses (AC3 dirty input, AC4 no generator); AC5 stubs the helper out. A grep of the suite finds 'the generator exited' only at 6795 (--open-build) and 28663 (the gates-green line of write_ask_views). 'could not stage' appears only at 20821, for write_run_record. 'changed outside this render' appears in no test. The build_ln_inherited fail arm does run a close with a failing generator, but it asserts nothing about the --close line. Deleting the IV_RC or IV_STAGED branch leaves why empty, so the helper prints 're-rendered ... and staged' over a failed render with every arm still green. Spec section 4 names failed-stage-reads-as-nothing-staged as a bug class of this helper and tabulates the IV_LEFT line. The shipped code is correct today, so the effect is limited to an unguarded regression in a report line that refuses nothing: medium. Fix: the three arms cover every unchecked branch, and each goes red when its branch is deleted. One implementation point: run_render_helper's stub generator reports no 'build-index: rendered <blob> <path>' line, and its dispatch falls through to write_run_record. The addfail arm therefore needs a dispatch entry and a stub that reports the blob; otherwise `own` puts the path in IV_LEFT and no git add is attempted. The proposed assertion would show that as red, so it cannot pass vacuously. | sound | - | class:refusal-branch-with-no-arm |
