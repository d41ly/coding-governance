**Serves:** diff-review TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4
**Caused-by:** TOOL-dFreeFlow-1

# dFreeFlow — Tier-2 closing diff review, round 1

*2026-12-14. This review covers the cumulative diff landing on main, units TOOL-dFreeFlow-1 to -4. Five finder lenses ran first. Skeptic batches then tried to refute each finding, and this synthesis came last. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent came from 5 spec documents supplied as `specs`, read beside the range's commit messages. The checklist had 95 items, acquired by the harness from `--for-diff 71ac11eebd1cecf4408dd9a171e073c12fadeda4..07570e3370d6ed751ab1717e8f9ebe1159871d6d`. Each item went to exactly one lens: security 19, correctness 19, seams 19, verification 19, intent 19. By design: 1 invariant from the checklist's by-design block. Lens notes were supplied for verification, intent and seams.*

**Range reviewed: `71ac11eebd1cecf4408dd9a171e073c12fadeda4...07570e3370d6ed751ab1717e8f9ebe1159871d6d`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

Nothing blocks this range. One high item and eight medium items should be fixed before the build is called done. One low item can wait.

The tally by item is 10 items: 0 blocker, 1 high, 8 medium, 1 low. The tally by raw confirmed finding is 11 findings: 0 blocker, 1 high, 8 medium, 2 low. The two counts differ because the low item merges ids 3 and 5.

Review shape: intensity full, raw 13, confirmed 11, refuted 1, merged 1, unverified 0 (0 uncertain), precision 0.92.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 0 | 0 | 1 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |

**Run integrity.**
- Lenses: 5/5 returned, 0 died.
- Skeptic batches: 5/5 returned, 0 died.
- Verdict handling: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted, 0 spurious verdicts discarded, 0 duplicates.
- 1 duplicate refutation was counted as a merged confirmation: id 1 merges into id 2.
- Fixes on confirmed findings: 10 judged sound, 1 judged UNSOUND (id 6), 0 instance-only, 0 none proposed, 0 not judged.
- Severity: 0 ungraded by the skeptic, 1 re-graded by the skeptic (id 12, high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Every counter that would mark this run incomplete is zero, so the finding set is complete.
- Refuted findings shown: 1 (id 11). Same-address pairs shown: 0.
- Twins: id 11 is not a twin of any confirmed finding. Its policy-kit fallback is a different defect from every confirmed item, so it carries no flag.

## HIGH

### H1. The render route never hands gov-builder the `build.divergence` rule that its role text says the task names (id 4)

- **Where:** `tools/roles/agents/gov-builder.agent.md@6d8793fd:27`, rendered to `.claude/agents/gov-builder.md:59`.
- **What is wrong:** This diff adds role text that tells the builder, with no condition, "your task names the rule `build.divergence` selects". Only the unit harness reads the key and hands it on (`tools/workflows/unattended-unit.js@3abb6488:306-323`). The other documented builder route is `handoff.py render --role gov-builder` (AGENTS.md:216, help/charter.md:176, help/reference/drive.md:92). That route neither reads nor hands the key: `grep -n divergence tools/roles/handoff.py tools/roles/roles_lib.py` prints nothing.
- **Consequence:** On the render route, a repository that sets `build.divergence = "hand-back"` gets a builder that finds no rule in its task. The builder then falls back to the role's stated default, proceed-recorded. It commits past spec mismatches and writes deviation records, which is exactly what hand-back exists to forbid. Nothing refuses this, so it fails silently. This needs a non-default setting to bite, so it is high, not blocker.
- **Fix (judged SOUND by the skeptic):**
  - Whenever the role is gov-builder, or any role whose text cites the key, have `render_handoff` read `build.divergence` through `lib.read_policy_setting(..., with_default=True)`.
  - Hand the value as an authored line in the task, for example a `### build.divergence` section holding the value. The harness's `divergence` arg already does this.
  - Alternatively, reword the role so it names the default only where the task carries no value.
  - Probe: in a fixture, commit `build.divergence = "hand-back"`, render gov-builder, and assert that the task names `hand-back`. This check is red today.
- **Left-shift gate:** Add a roles-render check (the `roles render selftest` leg) that requires every policy key a role's text cites to be read on every route that renders the role. A role that cites a key no `render` path hands then reds at the bar.

## MEDIUM

### M1. The handoff's "Handed above" skip is keyed on the keys the role declares, not on the keys it actually handed (id 2; refuted duplicate id 1 merged)

- **Where:** `tools/roles/handoff.py@1de36e6d:1414`.
- **What is wrong:** The S5 skip `if key in read_keys: above.append(key); continue` skips an item input whenever the role's `reads` names the key, whether or not the reads loop actually handed it. This produces two wrong results:
  1. **Contradictory work order.** An optional reads key that does not resolve lands in `absent` and is printed on the `Not supplied, optional:` line. The `### inputs` block still says ``Handed above: `brief:non-goals`.``. This is on the main path today. gov-builder, gov-planner, gov-researcher, gov-reviewer and gov-architect all read `field.brief.non-goals?`. A role item with no `inputs` of its own inherits its role's `reads`. So any build whose brief has no Non-goals gets a work order that both claims and denies the input.
  2. **Lost refusal.** An item that declares a key as required, while its role reads the same key as optional, never reaches the `elif not k.endswith("?")` refusal. A required input that resolves to nothing then renders with exit 0. This removes the refusal TOOL-dBoundRoles-3 S2 put in place. The base refused this case.
- **Consequence:** One rendered work order contradicts itself. In the narrower case, a required input is dropped without a refusal. The effect stays inside one work order, so medium.
- **Fix (judged SOUND by the skeptic):**
  - Record the reads keys actually handed in a set, `handed_reads`. Add a key whenever its block is appended, in both the pointer branch and the fact branch.
  - Test `if key in handed_reads:` instead of `read_keys`. An unresolved reads key then falls through to the item loop's existing branches: refused if the item requires it, `absent` otherwise.
  - Add two cases to arm 51:
    - A gov-builder build with no Non-goals in its brief must not name `brief:non-goals` on the Handed above line.
    - An item declaring `field.brief.non-goals` without `?` must exit 1 and name the key.
- **Left-shift gate:** Extend arm 51 in the `roles render selftest` leg with an unresolved-optional row and an item-stricter-than-role row. The arm today covers only the case where every input resolves.

### M2. The final unit of a build has no route to fold its deviation records into its spec (id 12)

- **Where:** `tools/workflows/unattended-unit.js@3abb6488:642`. The same wording is in `tools/roles/SKILL.template.md:96` and `tools/unattended/VERBS.template.md:1389`.
- **What is wrong:** The `fold` order spec 3 S4 adds runs only "beside the next dispatch, never before it". The last unit of a build has no next dispatch, and nothing names a route for it. The close step gains only the deviation-ask sentence.
- **What it caused in this range:** TOOL-dFreeFlow-4's deviation-2 to deviation-5 land while spec 4 is still at CLOSED rev-2. There is no `prompts/...-TOOL-dFreeFlow-4-fold.md` and no fold commit. Spec 4's Files touched, its §7 arm list and its AC6 steps still describe work the code does not do: the omitted workflows test edit, arm 42, the `prompts.author` commit and symbols.json. The deviation join reds a revision with no record, never a record with no revision, so nothing catches this.
- **Consequence:** Every build's final spec is left out of step with its code, against brief D4.
- **Grade:** The finder graded this high. The skeptic graded it medium, and that grade binds and is kept: the generated records table at the head of spec 4 lists each deviation record, so a reader is pointed at the departures.
- **Fix (judged SOUND by the skeptic):**
  - Give the last unit a route in the harness's `fold` text and in its carriers, for example "...beside the next dispatch, or before `--close` where none follows".
  - Alternatively, have `--close` refuse, or list, any deviation record of the build whose unit's spec has no fold revision after it.
  - Either way, fold TOOL-dFreeFlow-4's deviation-2 to deviation-5 into spec 4 before this lands.
- **Left-shift gate:** Add a close-time check, beside the deviation join, that reds a deviation record newer than its spec's last revision.

### M3. gov-spec-writer is 646 bytes over its budget, and the trim spec 3 promised never happened (id 13) (DERIVED: check_roles R5)

- **Where:** `tools/roles/agents/gov-spec-writer.agent.md@de295813:19` still reads `budget: 8660`.
- **What is wrong:**
  - Spec 3 §5 says the role "grows by about 300 bytes against its budget of 8660" (PINNED: spec 3 §5), and that a breach is "trimmed at the close bar".
  - The rendered static block, measured with front matter and CR removed, was already 8965 bytes at base 71ac11eeb, so the spec's premise was wrong. It is 9306 bytes at 07570e337.
  - The method is confirmed by gov-builder, which measures exactly 8962 against its new budget of 8962.
  - The unit's acceptance ledger (AC10) records the breach. Nothing was trimmed, the budget did not move, and no deviation record covers it.
- **Consequence:** `budgets.enforce` is in warn mode, so R5 in `tools/roles/check_roles.py@9559d38b:965-976` prints only `BUDGET WARN` and records no defect. The mitigation the spec names cannot fire, and the role grows without bound. The effect is contained to one role's prompt size and a wrong spec premise.
- **Fix (judged SOUND by the skeptic):**
  - Either trim the spec-writer static block back under 8660, or raise `budget` to the measured bytes as unit 2 did for gov-builder.
  - Record the choice as a deviation record against TOOL-dFreeFlow-3 [§5].
  - Correct spec 3's risk line, which wrongly says the role starts under budget.
- **Left-shift gate:** Have the `roles catalogue` leg red when a diff grows a role that is already over budget, even under warn mode.

### M4. The FF3 AC1 arm states a red that its mutation does not produce, and the reader's "Risk reads" decline has no arm (id 6)

- **Where:**
  - The comment at `tools/unattended/unattended.test.sh@59287d66:17247`.
  - Inside `write_deviation_asks`, the `GIT grep` selector at `tools/unattended/unattended.sh@426ecf51:14402` and the reader's `case "$risk" in loosening | breaking` at `:14427`.
- **What is wrong:** The arm claims it goes red "under a selector admitting every `Risk`: three asks". The selector and the reader each filter the same records on their own, so neither mutation changes what the arm reads:
  - Widen the grep, and the editorial record comes back from `build_records.py read` as `Risk: editorial` and is declined. The output stays "3 record(s), 2 loosening or breaking, 2 filed" with two asks.
  - Delete the reader's case instead, and the grep has already dropped the record, so the output is again unchanged.
  - No hit or miss greps `Risk reads`, so the decline branch can be collapsed with every arm green.
- **Consequence:** Production behaviour is correct today. The stated red is false, and the reader's decision, which the spec says is what decides, is unguarded. The effect is contained to coverage.
- **Fix (the finder's fix was REJECTED by the skeptic; this is the skeptic's corrected fix):**
  - Add a fixture record that the `git grep` selects but the reader declines. For example, give a record a `- **Risk:** loosening` line plus a duplicated field, which `read_record` refuses.
  - Assert that the output holds "deviations: <stem> · Risk reads '', not filed" and that no ask names that record.
  - Correct the comment's stated red to the mutation that actually reds it, the reader's case removed, and observe that red.
- **Left-shift gate:** The `harness arms (fail branches armed or pinned)` leg should list each decline string in `write_deviation_asks` and require a suite assertion for each.

### M5. The "in no commit" decline in `write_deviation_asks` has no arm (id 7)

- **Where:** `tools/unattended/unattended.sh@426ecf51:14432`.
- **What is wrong:** `GIT grep -l` searches tracked working-tree files, so a deviation record that is staged but not yet committed at the close is selected. `git log --diff-filter=A` then finds no commit that added it, and the `[ -z "$sha" ]` branch declines it. Every FF3 fixture record is committed before the filer runs (`unattended.test.sh@59287d66:17249-17259`), and no test file contains "in no commit". So the branch never runs under test.
- **Consequence:** If this branch were removed, the close would file an ask reading `git revert --no-edit ` with an empty sha, an unusable revert order, and no arm would red. The effect is contained to one malformed ask.
- **Fix (judged SOUND by the skeptic):**
  - Add a row to the sliced FF3 filer fixture: stage a fourth loosening record with `git add` and do not commit it.
  - Assert "deviations: <stem> · in no commit, so no revert names its pass; not filed".
  - Assert that no ask names the record and that the count line still says 2 filed.
  - Observe the row red with the `[ -z "$sha" ]` branch removed.
- **Left-shift gate:** Same as M4. The `harness arms (fail branches armed or pinned)` leg should require an arm for every decline string in the filer.

### M6. No arm exercises `pass_commit` forgiving the pass's own deviation records (id 8)

- **Where:** `tools/unattended/lib-unattended.sh@6e34fa2e:1234`.
- **What is wrong:** This diff changes the selector from `*) _pleft=1; break ;;` to a call to `check_deviation_path`. Spec TOOL-dFreeFlow-2 S5 claims the selector and both graders forgive one set. The FF2 arms reach only the two graders:
  - `check_commit_message`, at `unattended.test.sh@59287d66:10055-10075`.
  - check 23, at `tools/unattended/check-unattended.test.sh@8fba6a2d:4862-4881`.

  In AC8 the pass commit also touches `work/one.txt`, so `_pleft=1` whether or not the record is forgiven. `tools/unattended/pass-tree.test.sh@fb7f8de7:226` calls `pass_commit` with no deviation record.
- **Consequence:** Revert line 1234 to its base form, and the selector forgives a different set from the graders with every suite green. The invariant is unverified at the selector.
- **Fix (judged SOUND by the skeptic):**
  - Add an in-process arm that sources `lib-unattended.sh` over a scratch run. After the anchor, it commits:
    - (a) a commit touching only the brief path and `<build>/build/<date>-build-<unit>-deviation-1.md`;
    - (b) the code commit.
  - Assert that `pass_commit` prints (b)'s sha.
  - Add a control where (a) carries another unit's record, so (a) is printed.
  - Observe the arm red with `check_deviation_path` cut from line 1234.
- **Left-shift gate:** Where a spec names one forgiven set shared by several sites, require one arm per site. The `harness arms (fail branches armed or pinned)` leg is the home for this.

### M7. Two error branches of `read_cutoff_builds` have no test case (plant) or arm (id 9)

- **Where:** `tools/memory-tree/deviation_join.py@a24b32d2:655`. The StaleHeader handler is at about line 654 and the `gen_build_index.Problem` handler at about line 657.
- **What is wrong:** Two cases are never exercised:
  - A README whose front-matter header opens but does not parse (StaleHeader, which becomes Unmeasured with exit 2).
  - A README with no front matter (read as no member).

  The only README the selftest writes, the dFixC entry in CUTOFF_PLANTS (about line 1490), is well formed. UNMEASURED_PLANTS holds only `unmeasured-pin` and `unmeasured-specs`. Spec 2 §6 claims that "an unparsable README header is Unmeasured, exit 2", and no criterion exercises it.
- **Consequence:** Swap either handler, for example to `continue` on StaleHeader, and the join silently drops a cutoff build whose README has rotted. That build's unrecorded post-pass spec revisions would then never red the close, with every arm green.
- **Fix (judged SOUND by the skeptic):**
  - Add an UNMEASURED_PLANTS entry such as `cutoff-stale`. It writes a non-chain build README that opens `---` followed by an indented key, with the needle "<readme> opens a front-matter header that does not parse".
  - Add an exit-0 plant whose README has no front matter, and assert that no member names its unit.
  - Observe the first plant red with the StaleHeader handler changed to `continue`.
- **Left-shift gate:** The `harness arms (fail branches armed or pinned)` leg should cover each `except` handler in the deviation join, so that every handler has a plant.

### M8. No row checks the proceed-recorded sentence that lets a passBase builder write its own deviation records (id 10)

- **Where:** `tools/workflows/unattended-unit.js@3abb6488:436`. This is the divergence ternary in the passBase paragraph, at lines 433-438.
- **What is wrong:** Under proceed-recorded the paragraph says "Write no path outside it but this unit's own deviation records, `<prefix>build/<date>-build-<unit>-deviation-<n>.md`." No test row asserts that sentence:
  - FF2_PR carries no passBase.
  - The FF2 AC2 rows check only strings from the typed prompt.
  - The AC3 passBase row runs OC_CT, which is hand-back.

  `grep -n "own deviation records" tools/workflows/unattended-build.test.sh` prints nothing.
- **Consequence:** Revert the sentence to the base "Write no path outside it." and every arm stays green. A passBase builder under proceed-recorded would then be told both to commit records outside its write set and to write no path outside it, and could return `committed:false` instead of recording. The gap is a missing regression guard on one prompt sentence.
- **Fix (judged SOUND by the skeptic):**
  - In `unattended-build.test.sh`, add a row running FF2_PR with `"passBase":"abc1234","writes":"P1"`.
  - Assert that the prompt carries "Write no path outside it but this unit's own deviation records, `mem/builds/tBFix/build/<date>-build-A-tBFix-1-deviation-<n>.md`".
  - Assert that it does not carry "Write no path outside it. Where".
  - Observe the row red with the ternary collapsed to the hand-back text.
- **Left-shift gate:** In the `unattended-build self-test` leg, require a row for each value of the divergence policy wherever a prompt branches on it.

## LOW

### L1. The unit harness derives the build folder twice from one `specPath`, and the two rules disagree (ids 3, 5)

- **Where:** `tools/workflows/unattended-unit.js@3abb6488:634`. The first rule, RECORD_FOLDER, is at line 330. The second, `buildAt`/`buildDir`, is at lines 634-635.
- **What is wrong:**
  - RECORD_FOLDER matches `(?:^|/)builds/<slug>/spec/`, so it accepts a specPath that begins `builds/<slug>/`.
  - `buildDir` uses `indexOf('/builds/' + slug + '/')`, which needs a leading slash.
  - For `builds/tBFix/spec/s1.md`, which arises when the memory-root prefix is empty or `.`, proceed-recorded accepts the call and grades records under `builds/tBFix/build/`. But `buildDir` is '', so `foldOwed` (line 640) is false.
  - The log at line 660 then says the spec "lies under no builds/tBFix/ folder", and no `fold` is returned.
- **Consequence:** On this narrow path, deviation records a builder commits are never folded into the spec, and the log contradicts the record path the same harness accepted. The main loop still sees the deviations list. Ids 3 and 5 describe this one defect, and both are graded low.
- **Fix (judged SOUND by the skeptic, both findings):**
  - Derive the build folder once, from the RECORD_FOLDER pattern, with the `spec/` tail optional or stripped.
  - Use that one value for both the record prefix and the fold. Alternatively, make `buildAt` match `(^|/)builds/<slug>/`.
  - Add a build-suite row with `specPath: 'builds/tBFix/spec/s1.md'` and a committed return, and expect `fold` to be present. It is absent today.
- **Left-shift gate:** Add a `unattended-build self-test` row that runs with an empty memory-root prefix, so both derivations are graded against a root-level spec path.

review-shape kind=diff-review round=1 intensity=full at=synth raw=13 confirmed=11 refuted=1 merged=1 unverified=0 blocker=0 high=1 medium=8 low=2 agents=11 out-tokens=123221 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING
## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/roles/handoff.py@1de36e6d:1414 | medium | - | refuted | duplicate of id=2. It is the same defect at the same line: tools/roles/handoff.py at the tip builds `read_keys = {k.rstrip("?") for k in reads}` and skips any item key found in it, whether or not the reads loop handed that key. The skip does bypass the item-required refusal, as this finding says. id=2 states the same cause, both consequences and the same cure. | sound | - | - |
| 2 | correctness | tools/roles/handoff.py@1de36e6d:1414 | medium | medium | confirmed | At the tip, the item loop runs `if key in read_keys: above.append(key); continue` with read_keys taken straight from `reads`. An optional reads key that does not resolve goes into `absent` in the reads loop, but it is still listed on the `Handed above:` line. Case (1) is on the main path. loop_lib.resolve_item_declaration gives a role item with no `inputs` of its own its role's `reads` as inputs. gov-builder, gov-planner, gov-researcher, gov-reviewer and gov-architect all read `field.brief.non-goals?`. So a build whose brief has no Non-goals gets a work order that says `Handed above: brief:non-goals` and also lists it under `Not supplied, optional:`. Case (2) is real too: a required item key skips the `elif not k.endswith("?")` refusal when the role reads that key as optional. The base (71ac11ee) had no skip and refused it. The regression came in with this diff (TOOL-dFreeFlow-4 S5). The spec says only inputs 'already handed' are left out. The work order contradicts itself, and in the narrower case a required input is dropped without a refusal. The effect stays inside one rendered work order, so medium. | sound | - | class:guard-above-a-fold-makes-its-fallback-dead |
| 3 | correctness | tools/workflows/unattended-unit.js@3abb6488:634 | low | low | confirmed | Both lines are new in this diff; the base has neither. RECORD_FOLDER at line 330 uses `(?:^\|/)builds/<slug>/spec/`, so it accepts a specPath that starts with `builds/<slug>/`. buildDir at lines 634-635 uses `indexOf('/builds/' + slug + '/')`, which needs a leading slash. For `builds/tBFix/spec/s1.md`, the record prefix resolves to `builds/tBFix/`, but buildDir is '' and foldOwed is false. The log then says the spec lies under no builds/tBFix/ folder, so the two rules in the same file disagree. The path is only reached with an empty memory-root prefix, and the main loop still gets the deviations list, so low. | sound | - | class:two-answers-to-one-question |
| 4 | seams | tools/roles/agents/gov-builder.agent.md:27 | high | high | confirmed | The diff added the role text at tools/roles/agents/gov-builder.agent.md:27, which tells the builder unconditionally that 'your task names the rule `build.divergence` selects'. The base text has no such line. The key is read only by the unit harness: tools/workflows/unattended-unit.js@3abb6488:306-323 takes `divergence` and refuses a call without it where roles.builder travels. A grep for divergence across tools/roles/*.py finds nothing, so `handoff.py render` neither reads the key nor hands it on. render does read other policy keys through lib.read_policy_setting, such as roles.no-spawn and roles.handoff-inputs, so the mechanism exists. AGENTS.md:216 documents `handoff.py render --role gov-builder` as the build route. A builder spawned that way gets no value and falls back to the role's stated default, proceed-recorded. A repository that sets hand-back therefore gets commits past mismatches with nothing refusing them. Spec TOOL-dFreeFlow-2 S2/S4 limits the plumbing to the harness, but its S8 has the role text state the rule as if the task always carries it. The setting must be non-default for this to bite, so I grade it high, not blocker. | sound | - | class:policy-value-with-no-route |
| 5 | seams | tools/workflows/unattended-unit.js@3abb6488:634 | low | low | confirmed | At tools/workflows/unattended-unit.js@3abb6488:330-333, RECORD_FOLDER matches `(?:^\|/)builds/<slug>/spec/`, so a specPath that starts with `builds/<slug>/spec/` is accepted. At :634-635, buildAt uses indexOf('/builds/' + slug + '/'), which needs a leading slash, so the same path gives -1 and buildDir ''. foldOwed (:640) is then false and the log at :660 says the path 'lies under no builds/<slug>/ folder', while the record pattern still grades deviations under builds/<slug>/build/. Both derivations are new in this diff. The case needs a memory root at the repository root, which is narrow, and the result is a fold order that is silently dropped. | sound | - | class:two-answers-to-one-question |
| 6 | verification | tools/unattended/unattended.test.sh@59287d66:17247 | medium | medium | confirmed | The comment at tools/unattended/unattended.test.sh@59287d66:17247 claims 'RED under a selector admitting every `Risk`: three asks'. In write_deviation_asks (tools/unattended/unattended.sh@426ecf51:14402-14428), the git grep selector and the reader's `case "$risk" in loosening \| breaking` each filter on their own. If the grep is widened, the editorial record reaches build_records.py read, comes back as 'Risk: editorial', and is declined before c increments. The output therefore stays at '3 record(s), 2 loosening or breaking, 2 filed' with two asks. The only change is an extra "Risk reads 'editorial'" line, and no hit or miss checks for it. Removing the reader's case alone also changes nothing, because the grep has already dropped the record. The decline branch has no arm, and the stated red is false. Production behaviour is correct today, so the effect is contained to coverage. | unsound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 7 | verification | tools/unattended/unattended.sh@426ecf51:14432 | medium | medium | confirmed | write_deviation_asks is new in this diff: the base unattended.sh has 0 occurrences of it. The only place in tools/ that holds the string 'in no commit' is tools/unattended/unattended.sh@426ecf51:14432 itself, plus one README prose line. No test file contains it. The FF3 fixture (tools/unattended/unattended.test.sh@59287d66:17249-17255) commits all three records r1, r2 and r3 before run_ff3_filer, so `git log --diff-filter=A` always returns a sha and the `[ -z "$sha" ]` branch never runs. The case can happen: `GIT grep -l` without --cached searches tracked working-tree files, and a staged new file counts as tracked. Removing the branch would file an ask containing `git revert --no-edit ` with an empty sha, and no arm would red. The effect is contained to one malformed ask. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 8 | verification | tools/unattended/lib-unattended.sh@6e34fa2e:1234 | medium | medium | confirmed | The diff changes tools/unattended/lib-unattended.sh@6e34fa2e:1234 from `*) _pleft=1; break ;;` to call check_deviation_path. The only arms that cover it are the FF2 AC7 arm (tools/unattended/unattended.test.sh@59287d66:10055-10075, --check-commit only) and the AC8 arms (tools/unattended/check-unattended.test.sh@8fba6a2d:4862-4881). In AC8 the pass commit also touches work/one.txt, which is outside the brief set, so _pleft=1 whether or not the record is forgiven. Line 1234 therefore never decides which commit is selected. tools/unattended/pass-tree.test.sh@fb7f8de7:226 calls pass_commit, but with no deviation record. No other test references check_deviation_path. Reverting line 1234 would leave every suite green, so spec 2's claim that the selector and both graders forgive one set is unverified at the selector. | sound | - | class:observed-by-claim-no-arm-discharges |
| 9 | verification | tools/memory-tree/deviation_join.py@a24b32d2:655 | medium | medium | confirmed | read_cutoff_builds is new in this diff: the base file has 0 occurrences. Its StaleHeader handler (line 654) and its gen_build_index.Problem handler (line 657) are never reached by any plant. The only README the selftest writes is the dFixC CUTOFF_PLANTS README (line 1490), which has well-formed front matter. UNMEASURED_PLANTS holds only unmeasured-pin and unmeasured-specs. 'opens a front-matter header' and StaleHeader appear only in the handler itself and its docstring. Changing the StaleHeader handler to `continue` would silently drop a build whose README is corrupt from the cutoff population, and every arm would stay green. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 10 | verification | tools/workflows/unattended-unit.js@3abb6488:436 | medium | medium | confirmed | In tools/workflows/unattended-unit.js at lines 433-438, the passBase paragraph has a divergence ternary. Under proceed-recorded it emits 'Write no path outside it but this unit's own deviation records, `<prefix>build/<date>-build-<unit>-deviation-<n>.md`.' At the base, line 371 held only 'Write no path outside it.' I grepped every .sh/.js/.py file for 'outside it but' and 'own deviation records, '. The only hits are the source and two comments in lib-unattended.sh and unattended.sh, so no test row asserts that sentence. FF2_PR (tools/workflows/unattended-build.test.sh@aee0b222:3550-3552) carries no passBase. The FF2 AC2 rows (3553-3558) check only the typed-prompt strings. The passBase row at 3569-3572 runs OC_CT, which is hand-back, against the base harness. Reverting the proceed-recorded arm of the ternary therefore leaves every arm green. The gap is real but contained: it is a missing regression guard on one prompt sentence. | sound | - | new:prompt-variant-with-no-arm |
| 11 | intent | memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-2-1-acceptance-ledger.md:13 | medium | - | refuted | The fallback the finding describes is real. read_last_valid_value (tools/policy/policy.py@82f06a99:722-754) returns source 'last-valid', and cmd_get (1984-2014) exits 0 and writes stderr only under --explain. But this behaviour belongs to the policy kit, is present unchanged at the base, and applies to every key. The owner chose it by setting `policy-file.on-invalid = "last-valid"` in .governance/policy.toml@870f631f:9. This diff did not introduce the fallback or make it newly reachable. A mistyped value of any key in this repo silently reverts the same way. The AC1 evidence is also faithful to AC1 as written. Spec 2 AC1 (lines 414-417) explicitly names 'a scratch copy whose .governance/policy.toml sets ...', and the ledger observed exactly that. readDivergence (tools/workflows/unattended-build.js@3b4ea369:3251-3253) promises no refusal for a typo. It says a refusal, or an out-of-range value, is binding. The second clause being belt-and-braces text does not make it a defect. | unsound | staged-break-substitutes-a-synthetic-value | - |
| 12 | intent | tools/workflows/unattended-unit.js@3abb6488:642 | high | medium | confirmed | The fold string (tools/workflows/unattended-unit.js@3abb6488:642) says 'beside the next dispatch, never before it'. The carriers repeat that wording: tools/roles/SKILL.template.md:96, plus spec 3 S4/S5 (lines 44-52, 258-263). Nothing names a route for the final unit, which has no next dispatch, and the close step gains only the deviation-ask sentence. The observed tree bears this out. memory/builds/dFreeFlow/build holds TOOL-dFreeFlow-4-deviation-2..5. prompts/ has TOOL-dFreeFlow-3-fold.md but no TOOL-dFreeFlow-4 fold record. Spec 4's history in the range is b87cd0976, c2487001a, 5129d78d0, 2317b15b9 and 07570e337, with no fold commit, and its header reads CLOSED rev-2. Brief D4 says the spec writer folds recorded deviations after the pass, so the final unit's spec is left out of step with its code. I grade it medium rather than high: the spec's generated records table at its head lists each deviation record, so a reader of spec 4 is pointed at the departures. | sound | - | new:final-unit-has-no-fold-route |
| 13 | intent | tools/roles/agents/gov-spec-writer.agent.md:19 | medium | medium | confirmed | Spec 3 line 343 does say the role grows by about 300 bytes against its budget of 8660 (PINNED: spec 3 §5) and that a breach is trimmed at the close bar. tools/roles/agents/gov-spec-writer.agent.md:19 still reads `budget: 8660`. I re-measured the static block with front matter and CR stripped: .claude/agents/gov-spec-writer.md is 8965 bytes at base 71ac11eeb and 9306 at 07570e337. gov-builder measures 8962, equal to its new budget of 8962, which confirms the method. The closure's own acceptance ledger (build/...-TOOL-dFreeFlow-3-1-acceptance-ledger.md AC10) records '9306 bytes against its 8660 budget under budgets.enforce warn, 8965 before this edit'. So the breach was seen, but nothing was trimmed, the budget did not move, and no deviation record covers it: deviation-1 is only about roles.json. In check_roles.py R5 (lines ~965-976) warn mode only adds a BUDGET WARN note and adds no defect. That makes the spec's stated mitigation, 'trimmed there', inert. The breach that existed before is pre-existing, but this diff added 341 bytes and left the spec's risk line wrong. The effect is contained to one role's prompt size and an inaccurate spec premise, so medium. No other rendered role is over its budget. | sound | - | class:rule-stated-with-no-check-that-fails |
