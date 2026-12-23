**Serves:** diff-review TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10
**Caused-by:** TOOL-dSteadyHold-1

# dSteadyHold — Tier-2 diff review, round 1

*2026-12-23. Subjects: build dSteadyHold's ten units. They turn the records kits' held self-test suites green after the daily held job reded them, and stop a placed build's scaffolded `status: OPEN` from wedging `gen_build_index.py --write`. The product diff is under `tools/`, `skills/session-kickoff/` and `help/orientation-card.md`; the rest of the range is records under `memory/`. Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `e0f261ed0881e844cc78e86d48ed93c4bbf94519...7b72fc79c73fbb36c9923ec93d2f1e8ce268b2c6`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or a HIGH.
Five items are MEDIUM and four are LOW.
Two of the MEDIUM items change what a user or an adopter meets: the card append no longer marks some untrue citations (M1), and shipped instructions still describe a refusal this diff removed (M2).
The other three are gaps in gate selection or in test arms, over behaviour that is correct today (M3, M4, M5).
Fix M1 before L3 and L4, because M1 moves the exemption that L3 reports on and L4 tests.

## Review shape

Intensity full, raw 14, confirmed 11, refuted 3, merged 0, unverified 0 (0 uncertain), precision 0.79.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |
| verification | yes | 5 | 4 | 1 | 0 | 0 | 0 | 0.80 |
| intent | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |

Adjudicated tally by item: 9 items, 0 BLOCKER, 0 HIGH, 5 MEDIUM, 4 LOW.
Adjudicated tally by raw confirmed finding: 11 findings, 0 BLOCKER, 0 HIGH, 7 MEDIUM, 4 LOW.
The tallies differ because M2 holds findings 3 and 7 on one defect, and M3 holds findings 6 and 9 on one defect.
Every finding keeps its binding grade.

Run integrity: lenses 5/5 returned, 0 DIED.
Skeptic batches 5/5 returned, 0 DIED.
0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted to unverified, 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and 0 duplicates were found.
Fixes on confirmed findings: 11 judged sound, 0 judged unsound, 0 judged instance-only, 0 with none proposed, 0 not judged.
Severity on confirmed findings: 0 left ungraded by the skeptic, 1 re-graded by the skeptic (finding 9, high to medium).
Unverified findings: 0 answered uncertain, 0 with no usable verdict.
Lens notes: none supplied, so every lens ran on the kit's generic brief.
Intent: 10 spec documents were supplied beside the range's commit messages.
Checklist: 83 items from `--for-diff e0f261ed0881e844cc78e86d48ed93c4bbf94519..HEAD`, each assigned to exactly one of 5 lenses: security 17, correctness 17, seams 17, verification 16, intent 16.

## BLOCKER

None.

## HIGH

None.

## MEDIUM

### M1 — `--card --append` stops grading typed lines that open with a cell's word (finding 1, medium)

**Where:** `skills/session-kickoff/manifest-check.sh@e328fc7c:2659`

**What is wrong:** The skip for `CARD_OUTSIDE_CELLS` sits in `extract_card_tokens`.
Unit 8 meant it for `--card --check`, whose derived cells depend on inputs outside the tree.
`--card --append` calls the same function through `add_card_body` and `check_card_citations "$body"` (line 2963), so the skip also covers the body a session types.
A body line above the first `## ` heading that opens `cli —`, `worktrees —`, `drift —`, `memory —` or `health —` is no longer graded.

**Consequence:** The append is the write door that marks a session's untrue path and id citations.
A preamble line such as `memory — <missing path>` was marked UNVERIFIED before this diff, and now lands unmarked.
The closing `0 unverified` line does not mention the skip, because only the failing branch of `check_card` prints the `not graded` count.
A later `--card --check` skips the same line when no heading precedes it in the stored card.
The effect is limited to preamble lines that open with one of the five words.

**Fix (judged sound):** Apply the exemption only to the stored card's startup part.
Have `check_card` blank the `CARD_OUTSIDE_CELLS` lines in the awk that already blanks the `recent —` run, limited to the lines before the tail.
Leave `extract_card_tokens` grading every line of a body.
Move the `outside` count along with the awk.

**Left-shift:** Add an append arm to `skills/session-kickoff/manifest-check.test.sh`, run by the `manifest-check self-test` leg.
Its body opens with `memory — <untracked path>` above its first heading, and it expects the UNVERIFIED line.
See it red against the current extractor.
Class: `refinement-replaces-the-rule-it-refines`, since a rule meant for the derived cells was applied to every caller of a shared extractor.

### M2 — shipped instructions still say an authored `status: OPEN` is refused and must be deleted by hand (findings 3 and 7, both medium)

**Where:**
- `tools/memory-tree/gen_build_index.py@42496e9c:1195`, the changed rule
- `WIRE-INTO-PROJECT.md@532b2504:542`
- `tools/unattended/ASKS.template.md@63573639:37`, rendered to `memory/guides/UNATTENDED-ASKS.md@63573639:37`
- `tools/unattended/VERBS.template.md@40f58973:1208`, rendered to `memory/guides/UNATTENDED-VERBS.md@40f58973:1208`

**What is wrong:** `derive_status` now accepts the scaffold's `status: OPEN` beside a spec with a parseable header, and `--write` removes the line.
Only another value is refused.
The module docstring and `tools/memory-tree/README.md` were updated, and the documents above were not.
`WIRE-INTO-PROJECT.md` still calls any `status:` key there a HARD ERROR.
The unattended texts still tell the build's first spec commit to delete the line by hand, or the index reds.
These statements were true at the base, and this diff made them false.

**Consequence:** Adopters install documents that contradict each other on one rule.
An adopter who follows the runbook expects an error, while the tool rewrites the README's front matter.
Unit 3's spec says the guard refuses that hand edit in a placed build's session.
The shipped instruction therefore sends an unattended run into the wedge the unit set out to remove.
The effect is contained, because a run that does delete the line still ends in a valid tree.

**Fix (both judged sound):** In `WIRE-INTO-PROJECT.md`, say that `gen_build_index.py --write` retires the scaffold's `status: OPEN` once a spec header exists, that `--check` reports drift until then, and that only another value is refused.
Rewrite the paragraph in `ASKS.template.md` and the sentence in `VERBS.template.md` the same way.
Then re-render `memory/guides/UNATTENDED-ASKS.md` and `memory/guides/UNATTENDED-VERBS.md`.

**Left-shift:** No existing gate compares prose with the generator's rule, and the `kit/dogfood doc parity` leg compares a template with its render, so it stays green while both are stale.
Keep it as a documented check: a unit that changes what a generator refuses greps every shipped document for the old refusal before it closes.
Class: `amendment-leaves-its-other-half-standing`.

### M3 — the `drift-audit selftest` guard misses 26 modules its fixture now copies (findings 6 and 9, both medium)

**Where:** `tools/gate-legs.json@cef7f906:3810`, whose guard is declared at `tools/govkit/registry.toml@e014f7c6:1344`, for the fixture at `tools/drift-audit/drift_report.py@830e6d77:3946`

**What is wrong:** `run_gate_health_fixture` now copies the whole import closure of `build_records.py`, 32 memory-tree modules found through `import_walk.py`.
It exits 2 when any of them does not parse.
The guard of the leg that runs it was not widened.
It names six memory-tree files: `id_grammar.py`, `tree_lib.py`, `backlog.py`, `ratchet.py`, `legacy_ledger.py` and `coverage_join.py`.
The other 26 are outside it, `build_records.py`, `record_causes.py`, `gen_build_index.py` and `import_walk.py` among them.
The same range did widen the `policy fixtures` guard for the same kind of closure copy.
Part of the gap is older: `build_records.py`, `design_lib.py` and `record_causes.py` were already unguarded inputs at the base.

**Consequence:** An edit to one of those modules can red the suite while the guard skips the leg as unchanged.
A new import in `build_records.py` is that kind of edit, and it caused the reds unit 7 repairs.
The loss is a late red on an opted-in local run.
The leg is held, the remote bar runs `GATE_FULL=1`, and the daily held job applies no guard, so the break is still caught there.

**Grade:** Finding 9 was filed high, and the skeptic re-graded it medium because the daily job and the remote bar still catch the break.
The binding medium stands.

**Fix (both judged sound):** Widen the guard in `tools/govkit/registry.toml` and in `tools/gate-legs.json`.
`{prefix}/memory-tree/` covers the whole closure, and more than 30 other legs already carry it.
If that trips `BROAD_LEG_FLOOR`, list the closure's files instead, `import_walk.py` included.
Confirm by joining `import_walk.derive_module_closure('tools/memory-tree/build_records.py', ['tools/memory-tree'])`, plus `import_walk.py`, against the guard and reading zero uncovered.

**Left-shift:** Add a check that the closure is a subset of the leg's guard, so a new import cannot fall outside it.
The `python reads (a name never bound, an import outside its guard)` leg gates this class, but it cannot see this instance, because drift loads these modules through `load_memory_tree` with a computed name.
Class: `held-suite-guard-misses-a-sibling-kit`.

### M4 — the refusal of an unparsable closure module has no test arm (finding 10, medium)

**Where:** `tools/drift-audit/drift_report.py@830e6d77:3931`, for the arm at `tools/drift-audit/selftest.py@310d803b:3134`

**What is wrong:** Unit 7 S3 added an `except (SyntaxError, ValueError)` branch that names the module the walk could not parse and exits 2.
`test_gate_health` runs only `differs`, `lower`, `short`, `write` and `held`, each against an intact kit.
No arm plants a broken module, and no file under `tools/` reads the refusal's text.
The branch also holds a hand-written fallback that finds the module by its bytes, and nothing exercises that either.

**Consequence:** Deleting the branch, returning 0 from it, or naming the wrong module would leave every check green.
The behaviour is correct today: the skeptic planted `def (`, a null byte and a 0xff byte in `record_causes.py`, and each run exited 2 and named the file.
The effect is confined to a fixture mode.

**Fix (judged sound):** Add an arm to `test_gate_health` that copies the drift-audit and memory-tree kits to a scratch tree and plants `def (` in `record_causes.py`.
Run `--gate-health --fixture held --selection <empty>`.
Want exit 2, `record_causes.py does not parse` on stderr, and no `Traceback`.
Repeat with a null byte to cover the fallback.
See it red with the `except (SyntaxError, ValueError)` branch removed.

**Left-shift:** The arm runs in the `drift-audit selftest` leg.
The `harness arms (fail branches armed or pinned)` leg reads shell gates only, so it does not see a Python refusal with no arm.
Class: `observed-by-claim-no-arm-discharges`, since S3 says AC3 observes it and AC3 was discharged once, by hand.

### M5 — the runlog wall-time clause is never staged red (finding 12, medium)

**Where:** `tools/runlog/selftest.py@946c6db2:7051`

**What is wrong:** `check_record_times` gained a clause that a `wall` token must be the rendered form of a public time difference.
`test_record_time_population` stages five REDs, for a duration, a journal utc, an epoch second, a clock time and an ISO form.
None stages a bad wall.
`render_staged` always computes the act row's wall from the record window's own two commit times, so the token is legal by construction.

**Consequence:** If the clause were deleted, or `walls` were widened to accept anything, every check would still pass.
The new `("Units", "acts", "wall")` slot would then be reported as graded when it is not.
The clause is correct today, and the only evidence that it can fail is a one-off `9h59m` probe in unit 6's acceptance ledger.

**Fix (judged sound):** Give `render_staged` a `wall=None` parameter.
Add a RED beside RED 1 that renders with `9h59m`.
Have it first assert that the token reached both copies and is outside the public differences, then assert that `check_record_times` names it.
See that arm fail with the wall clause removed.

**Left-shift:** The arm runs in the `runlog selftest` leg.
Class: `observed-by-claim-no-arm-discharges`: a staged condition that lives only in a ledger is an observation by hand.
M4 is the same class, so sweep the build's other acceptance ledgers for a staged red that no shipped arm repeats.

## LOW

### L1 — `status : OPEN`, with a space before the colon, is accepted and never removed (finding 2, low)

**Where:** `tools/memory-tree/gen_build_index.py@42496e9c:2959`

**What is wrong:** `parse_front_matter` strips the text before the colon, so `status : OPEN` is a valid `status` key.
`remove_front_matter_status` matches only a line that starts with `status:`, and it returns the text unchanged when it finds none.

**Consequence:** Before this diff the key was refused beside a spec header.
It is now accepted, `--write` leaves the line in place, and `--check` reports no drift.
That contradicts the README's statement that `--write` removes it.
Only a hand edit reaches this, because the scaffolds write `status:`, and the derived status is still correct.

**Fix (judged sound):** Match the key as the parser does, with `line.partition(":")[0].strip() == "status"`.
Raise a `Problem` when a build flagged `status_retired` has no line to remove, as `apply_front_matter_ids` does for a missing `ids:` line.

**Left-shift:** Add an arm with `status : OPEN` to the `build-index selftest` leg.
Class: `two-answers-to-one-question`, since two readers of one key hold two rules for it.

### L2 — a corrupt branch ref reads as a repository with no commit, so library views report off (finding 5, low)

**Where:** `tools/memory-tree/library_views.py@7694f1a9:219`.
The finding cites line 693, which is past the end of this 609-line file; `check_head_born` is at lines 215 to 219.

**What is wrong:** `check_head_born` treats exit 1 from `git rev-parse --verify --quiet HEAD` as an unborn HEAD.
A damaged branch ref also exits 1.
The docstring says a tree git cannot read meets the policy reader's own refusal, and here it does not.

**Consequence:** On a repository whose current branch ref is damaged, `read_armed_views` returns `[]` and the printed line says HEAD names no commit.
At the base the policy reader ran and raised `ValueError`.
The path needs a corrupted ref, on which other git reads also fail.

**Fix (judged sound):** On exit 1, confirm the unborn state before answering False.
Resolve `git symbolic-ref -q HEAD` and require that the ref does not exist, with no loose file and no packed entry.
Look the ref up through git or the common directory, so a linked worktree resolves.
Otherwise return True, so the policy reader refuses.

**Left-shift:** Add a plant with a garbage ref file beside the unborn-HEAD arm.
Class: `swallowed-delegate-reads-as-clean`, since a git call that could not answer is read as an empty answer.

### L3 — `--card --check` says a card carries no path token when it skipped the only one (finding 4, low)

**Where:** `skills/session-kickoff/manifest-check.sh@e328fc7c:3063`

**What is wrong:** The zero-token guard does not read `$CARD_TMP/outside`, the count of skipped lines.
A startup card whose only path-shaped token sits in a skipped cell now fails as DEAD PROBE, with the message that it "carries no path-shaped and no id-shaped token".
The skeptic judged this from source and did not run it on a real card.

**Consequence:** In an adopter tree with no pockets section and no health log, the message is false for a card with no kickoff body.
The `not graded` count prints only in the later misses branch, so the reader gets no hint that cells were skipped.
The exit code is 1 before and after this diff, so only the message misleads.

**Fix (judged sound):** In the `CARD_TOKENS=0` branch of `check_card`, read `$CARD_TMP/outside`.
When it is above 0, name the ungraded lines and the `CARD_OUTSIDE_CELLS` words in the message, or exit 0 if every citation sat in those cells.

**Left-shift:** Add an arm to the `manifest-check self-test` leg over a card whose only path is the `health —` line.
Class: `refusal-message-prints-a-figure-its-check-does-not-compare`: the check counts graded lines, and the message speaks for the whole card.

### L4 — four of the five skipped cell words have no test (finding 13, low)

**Where:** `skills/session-kickoff/manifest-check.test.sh@eb0fb09c:1934`

**What is wrong:** `CARD_OUTSIDE_CELLS` lists `cli worktrees drift memory health`, and only `health` is exercised.
The one count check accepts any number above zero, which the `health —` line alone satisfies.
The other four cells print no gradable path in the fixture.

**Consequence:** Dropping `cli`, `worktrees`, `drift` or `memory` from the list reds nothing, although `help/orientation-card.md` promises that all five cells are ungraded.
No behaviour is wrong today.

**Fix (judged sound):** Add an arm that writes one line per word above the card's first `## ` heading, each naming `nope/<word>.md`.
Want `--card --check` to print no UNVERIFIED line for those five.
Add a sixth line under a graded cell, such as `live — nope/live.md`, and want that one reported.
See the arm red with each word removed from `CARD_OUTSIDE_CELLS` in turn.
After M1's fix, plant the lines in the stored card's startup part, where the exemption will apply.

**Left-shift:** The arm runs in the `manifest-check self-test` leg.
Class: `filter-term-no-fixture-reaches`.

## Unverified findings

None.
Every finding got a confirmed or refuted verdict.

## Refuted findings and twins

Findings 8, 11 and 14 were refuted as pre-existing at the base, and they are in no count, grade or item.
No refuted finding describes the same defect as a confirmed one, so no twin is flagged.
Findings 8 and 14 describe one defect, but both are refuted.
Finding 11 also concerns a guard, but on the `manifest-check self-test` leg, which is a different defect from M3.

review-shape kind=diff-review round=1 intensity=full at=synth raw=14 confirmed=11 refuted=3 merged=0 unverified=0 blocker=0 high=0 medium=7 low=4 agents=11 out-tokens=92807 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | skills/session-kickoff/manifest-check.sh@e328fc7c:2659 | medium | medium | confirmed | The skip sits in extract_card_tokens (skills/session-kickoff/manifest-check.sh@e328fc7c:2653-2662). add_card_body calls check_card_citations "$body" at line 2963, so typed bodies pass through it. I ran the HEAD awk over a body of `memory — tools/nope/gone.py`, `notes — …`, `## task`, `memory — …`. The first line was blanked with outside=1 and the other lines survived. At the base (line 2647) only UNVERIFIED lines were blanked, so that line was graded and annotated. The append's closing `N unverified` line prints no ungraded count. Spec unit 8 S2 scopes the change to `--card --check`, whose cells all sit in the startup part, so no ruling exempts typed bodies. The effect is confined to preamble lines that open with one of five words. The fix is sound: every such cell renders above `recent —`, so check_card can blank them there. The route re-check at line 3876 discards citation misses, so it loses nothing. The `outside` count has to move with the awk. | sound | - | class:refinement-replaces-the-rule-it-refines |
| 2 | security | tools/memory-tree/gen_build_index.py@42496e9c:2959 | low | low | confirmed | parse_front_matter keys on `k.strip()` after partition(":"), so `status : OPEN` is the key `status`. derive_status (line 1195) now derives past the value OPEN, and `status_retired` is set. remove_front_matter_status matches only `line.startswith("status:")`. I ran it on front matter holding `status : OPEN` and the text came back unchanged. plan() then renders the line as is, so `--check` sees no drift and `--write` keeps it. The base refused any status key beside a spec header, so this diff introduced the gap. Only a hand-edited spelling reaches it, and the derived status is still correct. The fix is sound: it uses the parser's own key rule, and the raise can only fire for a flagged build with no matching line. | sound | two-answers-to-one-question | class:two-answers-to-one-question |
| 3 | correctness | tools/memory-tree/gen_build_index.py@42496e9c:1195 | medium | medium | confirmed | tools/unattended/ASKS.template.md:37-40 still says the generator `refuses an authored status beside a parseable spec header`, and that the first spec commit must remove the line `or the generated index reds on it`. VERBS.template.md:1207-1208 repeats the deletion, as do the rendered memory/guides/UNATTENDED-ASKS.md:37 and UNATTENDED-VERBS.md:1208. The diff touches none of the four. The text was true at the base. derive_status now accepts OPEN and `--write` removes the line, so this diff made the text false. Unit 3's spec section 1 says the guard refuses that hand edit for a placed build's session, so the shipped instruction sends a run into the act the unit set out to remove. A run that does succeed in deleting the line still ends in a valid tree, which contains the effect. The fix is sound: a grep over tools, skills, guides and templates found no other instruction text stating the old rule. | sound | a-folded-field-leaves-its-row-shape-docs-behind | class:amendment-leaves-its-other-half-standing |
| 4 | correctness | skills/session-kickoff/manifest-check.sh@e328fc7c:3063 | low | low | confirmed | Judged from source: scratch-guard refused my write of a scratch end-to-end fixture, so I did not run the check on a real card. `extract_card_tokens` now blanks the `health —` line above the first `## ` heading. `check_card_citations` decrements CARD_TOKENS for an untracked `cand` such as `LIVE.md`. The other startup cells and the literal `skipped:` texts I read normally carry no path or id token. So on a card with no body and no pockets section, `render_health_cell`'s `none recorded: no runlog/health.log` line held the only counted token. At the base that token was counted and gave an UNVERIFIED miss. Now CARD_TOKENS is 0, and line 3063 exits 1 saying the card carries no path-shaped token, which is false. The `not graded` count prints only in the later misses branch, so the reader gets no hint of the skip. The exit code is 1 either way, and the header comment documents exit 1 for a card with nothing to check. Only the message misleads. The fix works because `$CARD_TMP/outside` is already written before that guard runs. | sound | - | class:refusal-message-prints-a-figure-its-check-does-not-compare |
| 5 | correctness | tools/memory-tree/library_views.py@7694f1a9:693 | low | low | confirmed | Reproduced in a scratch repository. `git rev-parse --verify --quiet HEAD` gave rc=1 while unborn, and rc=1 again after a real commit once the branch's loose ref file was overwritten with garbage. `git log` there says the current branch appears to be broken. On that damaged repository `check_head_born` returned False and `read_armed_views` returned [], while a direct `tree_lib.read_policy_value(..., rev='HEAD')` raised ValueError. The base called that reader unconditionally, so this diff turns its refusal into 'views off' and contradicts the new docstring. It needs a corrupted ref, which other git reads also fail on, so the effect is small. Requiring that the symbolic ref does not exist before answering False separates the two states, provided the ref is looked up through git or the common dir so a linked worktree resolves. | sound | - | class:swallowed-delegate-reads-as-clean |
| 6 | seams | tools/drift-audit/drift_report.py@830e6d77:3946 | medium | medium | confirmed | I ran `derive_module_closure` on build_records.py and got 32 modules, import_walk.py among them. The `drift-audit selftest` guard is identical at the base and at the tip, and names only six memory-tree files, so 26 closure modules sit outside it. `test_gate_health` runs the fixture, which now exits 2 when any closure module does not parse. Part of the gap is older: the base already loaded build_records.py and copied it and design_lib.py unguarded. The diff added the direct dependency on import_walk.py and on the lazily imported modules such as gen_build_index.py, so the widened gap is in scope. The impact is smaller than claimed. The leg is a held kit suite, so an ordinary bar holds it whatever its guard says, and GATE_SELFTESTS=changed selects by the owning kit's shipped sources first. The guard matters on an opted-in GATE_SELFTESTS=1 run, where the leg can be skipped as unchanged, and the daily job still catches the break. Guarding the memory-tree directory, or listing the closure with a subset check, covers every module. | sound | changed-mode-selection-ignores-doc-reads | class:held-suite-guard-misses-a-sibling-kit |
| 7 | seams | WIRE-INTO-PROJECT.md:542 | medium | medium | confirmed | The diff changes derive_status to refuse only when fm['status'] != SCAFFOLD_STATUS ('OPEN'), and plan() now calls remove_front_matter_status. WIRE-INTO-PROJECT.md step 3 still says a status: key beside a spec with a parseable header 'is a HARD ERROR'. tools/unattended/ASKS.template.md:37-40 still says the generator 'refuses an authored status beside a parseable spec header', so the first spec commit must remove the line by hand. VERBS.template.md:1208 and both renders under memory/guides/ repeat it. These statements were true at the base and this diff made them false; only the module docstring and tools/memory-tree/README.md were updated. The effect is contained: following the old text by deleting the line still gives a correct tree. The fix names every live statement of the rule that my grep over the md, sh, js and toml files outside memory/builds found. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 8 | seams | help/orientation-card.md:221 | low | - | refuted | Pre-existing. At e0f261ed, cmd_latest_records filtered on rec['kind'] in RECORD_KIND_TOKENS less TYPED_RECORD_KINDS. That base set is spec-audit, diff-review, log and research, because 'journal' was already only an alias in tree_lib. So the base command could not print a `journal` line either: it dropped those records and printed `log` for the others. The example at line 213 and the 'a journal' text at line 221 were already wrong at the base. The diff's only hunk in help/orientation-card.md is the --card --check paragraph near line 17, so it neither introduced this mismatch nor made it reachable. | sound | amendment-leaves-its-other-half-standing | - |
| 9 | verification | tools/gate-legs.json@cef7f906:3810 | high | medium | confirmed | I re-ran derive_module_closure on build_records.py: it returns 32 memory-tree modules. The `drift-audit selftest` guard, in tools/gate-legs.json and in its source tools/govkit/registry.toml, names six of them: id_grammar, tree_lib, backlog, ratchet, legacy_ledger and coverage_join. The other 26 are uncovered, and the diff left this guard unchanged. Part of the gap is older: build_records.py, design_lib.py and the eagerly imported record_causes.py were already unguarded inputs at the base. The diff does add new ones. run_gate_health_fixture now loads import_walk.py, and it parses and copies every lazily imported module, exiting 2 if one does not parse. A change to one of those can now red the leg while its guard skips it. The effect is contained, so this is not high: the leg is in the held selftests tier, the remote bar runs GATE_FULL=1, and the daily held job builds its matrix from run-selftests.sh --list with no guard applied. The loss is a late red on a local guarded run, not a permanently false green. The proposed `{prefix}/memory-tree/` guard covers the whole closure and is already carried by more than 30 other legs, so it brings in no new broad guard. | sound | held-suite-guard-misses-a-sibling-kit | class:held-suite-guard-misses-a-sibling-kit |
| 10 | verification | tools/drift-audit/drift_report.py@830e6d77:3931 | medium | medium | confirmed | The diff added the `except (SyntaxError, ValueError)` branch in run_gate_health_fixture. test_gate_health (tools/drift-audit/selftest.py@310d803b:3134-3163) loops over only differs, lower, short, write and held, each against the intact kit. A search of tools/ and skills/ finds the refusal's wording in drift_report.py only at the print itself, and no check reads it. Unit 7 AC3 is therefore proved only once, by hand. I ran the mode on a scratch copy of the two kits with `def (`, a null byte and a 0xff byte planted in record_causes.py. Each run exits 2 and names record_causes.py, so the behaviour is right today and only the regression check is missing. The effect is contained to a fixture mode. The proposed fix works: the scratch setup it describes reproduces, and it covers both the filename path and the byte-scan fallback. With the branch removed, the error would escape as a traceback and the arm would go red. | sound | - | class:observed-by-claim-no-arm-discharges |
| 11 | verification | tools/memory-tree/gen_build_index.py@42496e9c:1028 | medium | - | refuted | Pre-existing gap. At base e0f261ed, gen_build_index.py's `--latest-records` hits are likewise only the definition, usage text and dispatch, with no selftest arm. The `manifest-check self-test` guard at base holds the same three entries, without gen_build_index.py. The diff changed neither fact. The alias read it did add has a check: the pointers-render plant in skills/session-kickoff/card-store.fixture.sh commits two records bound as `journal` a day apart. It wants `log <newer path>` on the `records —` line and the older path absent, so it goes red if the alias is dropped or the row is keyed `journal`. What remains is where that check lives and what triggers it, which is unchanged from base. On the fix alone: the build-index selftest guard covers all of `{prefix}/memory-tree/`, so the proposed arm would trip on any edit to the verb or to resolve_kind. | sound | held-suite-guard-misses-a-sibling-kit | - |
| 12 | verification | tools/runlog/selftest.py@946c6db2:7051 | medium | medium | confirmed | The diff added the wall clause in check_record_times and the declared (`Units`,`acts`,`wall`) slot. render_staged (tools/runlog/selftest.py@946c6db2:7070) always sets the wall to render_wall(close - start) of the record window, and it has no wall parameter. All seven render_staged calls vary only the duration, timeline, run or ledger. The five REDs in test_record_time_population are duration, commit-row utc, epoch second, clock time and ISO form, and none stages a bad wall. The AC1 liveness check scans for wall tokens itself, and check_slots_rendered only asks that the slot is non-empty. Deleting the clause or widening `walls` would therefore leave every check green. The `9h59m` probe appears only in the unit 6 acceptance ledger, not under tools/. The effect is contained to a test guard whose current logic is correct. The proposed fix works: `9h59m` matches the wall class, reaches both copies through the acts row, and only the wall clause can name it. The finder's assertion that the token lies outside the public differences keeps the probe live. | sound | - | class:observed-by-claim-no-arm-discharges |
| 13 | verification | skills/session-kickoff/manifest-check.test.sh@eb0fb09c:1934 | low | low | confirmed | The diff added CARD_OUTSIDE_CELLS="cli worktrees drift memory health" (skills/session-kickoff/manifest-check.sh@e328fc7c:366), and extract_card_tokens blanks those cells' lines. The only arm on the count, skills/session-kickoff/manifest-check.test.sh@eb0fb09c:1934, greps `[1-9][0-9]* line(s)`, which the health line alone satisfies, and it does not match the word list printed after the count. The printers for the other cells (lines 1238-1244, 1256-1279, 1353) emit version numbers, a count, or slashless names such as `drift-history.tsv`. The tokenizer makes those `cand` tokens, which are never a miss when untracked, so dropping a word changes no clean-card result. The cli, drift and memory cell arms read the printed cell and never run --card --check on a path inside it. The body arm at 1924 also uses only `health`. This is a contained test gap with no wrong behaviour today. The fix covers every word plus a graded control. Its `live` line is the one `nope/` miss expected, so the no-miss want applies to the five listed words only. | sound | - | class:filter-term-no-fixture-reaches |
| 14 | intent | help/orientation-card.md:213 | low | - | refuted | Pre-existing. The page's `journal` wording was already wrong at the base. At e0f261ed08, tools/memory-tree/tree_lib.py@8ab7c7ad:874 already has RECORD_KIND_TOKENS without `journal`, and line 878 already aliases it to `log`. The base cmd_latest_records kept a record only when `rec["kind"] in base`, so a record bound as `journal` was dropped and never printed as `journal`. The finding's premise that the diff changed the printed word from `journal` to `log` is therefore false: the diff turned an omitted record into a `log` entry. The lines at help/orientation-card.md:213 and 220-222 are outside the diff's one hunk in that file, and they were equally unprintable before it. | sound | - | - |
