**Serves:** diff-review TOOL-aScopedCheck-1 TOOL-aScopedCheck-2 TOOL-aScopedCheck-3
**Caused-by:** TOOL-aScopedCheck-1

# aScopedCheck — Tier-2 CLOSING DIFF review, round 2

*Node `a`, 2026-12-24. Subject: the fix pass that answered round 1 and two gate failures, units TOOL-aScopedCheck-1, -2 and -3. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `8ca61c483a34c030e836cfdf8e204c064dfce993...77eaed53505931c06cf1e11395506341622de788`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

**No item should stop the push.**
There are four items, all MEDIUM, and no BLOCKER or HIGH.
Every one is a gap in test cover or in when a test runs: the shipped checks were found to answer correctly today.
A skeptic ran both named-file checks on a name that does not exist, and each printed its refusal and exited 2, as the security model asks.
The items can land as a follow-up after the push.
M2, M3 and M4 are what round 1's fixes left open; M1 is a side effect of one of those fixes.

## Review shape

Intensity full, raw 5, confirmed 5, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |

Adjudicated tally by item: 4 items (0 blocker, 0 high, 4 medium, 0 low).
Adjudicated tally by raw confirmed finding: 5 (0 blocker, 0 high, 5 medium, 0 low).
The tallies differ because findings 1 and 5 describe one defect and form one item, M1.
Every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified.
- 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 3 judged sound, 1 judged UNSOUND, 1 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: 4 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 37 items, acquired by the harness from `--for-diff 8ca61c483a34c030e836cfdf8e204c064dfce993..77eaed53505931c06cf1e11395506341622de788`, each assigned to exactly one lens: security 8, correctness 8, seams 7, verification 7, intent 7.
- By design: the caller's byDesign.
- Refuted findings shown: 0. Same-address pairs shown: 0. So no twin is flagged.
- Dispositions: unclassed is `refuse`; 37 class slugs handed; 258 leg names read from tools/gate-legs.json.

No lens or skeptic batch died, so the run is complete.
The intent lens had the specs this time, and it reported no criterion that the build fails to meet.
All four items were judged from source: no skeptic ran a suite or a deliberately broken plant for them.

## MEDIUM

### M1. The leg that runs the two new plants is skipped when a file they read changes (findings 1 and 5)

**Where:** `tools/playbook/adopt-playbook.sh@4bc981a1:495` and `tools/playbook/adopt-playbook.sh@4bc981a1:498`, the new block that runs the number arm's plants.
The guard to change is at `tools/playbook/kit.toml@ac1e6d87:264`.

**What is wrong:** the block adds the `named-files` and `log-fact` plants to the `playbook render selftest` leg.
Both build their fixture from gov's own registration of the `unpinned-facts` list, which is at `tools/govkit/registry.toml@899207bd:2945`.
A guarded run starts a leg only when a path in its guard changed, and this leg's guard does not name that file.
No other leg runs the two plants.
The sibling leg `adopt instructions selftest` uses the same helper and does name the file.

**Consequence:** an edit to that registration alone, such as renaming the population or changing its fields, can break both plants while the leg is skipped.
The red then appears later, on an unrelated playbook change.
The effect is contained: a `GATE_FULL=1` run ignores guards and still runs the leg.

**Fix (the class-level fix from finding 5's skeptic):** add these to the `[gate_leg.gov]` guard of `playbook render selftest` in tools/playbook/kit.toml, then re-render tools/gate-legs.json:

- `{prefix}/govkit/registry.toml`
- `{prefix}/codebase-map/kit.toml`
- `{prefix}/drift-audit/kit.toml`
- `{prefix}/gate-lint/kit.toml`
- `{prefix}/runtime/kit.toml`
- `{prefix}/unattended/kit.toml`

The last five also hold `[[ledger]]` tables, and the helper `read_registrations` refuses on a bad table in any of them.
Confirm that the leg is selected for a diff touching only registry.toml, and for one touching only one of the five.

Both finders proposed adding registry.toml alone, which cures the cited instance alone.
The skeptics differed on the scope of that proposal.
Finding 1's skeptic judged it sound, because the leg already read every kit.toml before this diff.
Finding 5's skeptic judged it instance-only, because a bad table in any of the five still breaks the same two plants unseen.
The wider fix covers both readings and only makes the leg run more often.

**Left-shift gate:** none exists for this.
A check could compare each leg's guard with the ledger-bearing files its helper reads, and red on one left out.
The class `changed-mode-selection-ignores-doc-reads` covers it meanwhile.

### M2. The `--run-checks` test takes a lexicon check that never ran for a pass (finding 2)

**Where:** `tools/check-spec-tokens.test.sh@9d045b9b:2484`, the new `runverdicts` arms.

**What is wrong:** `--run-checks` runs a spec writer's four checks and prints one verdict line for each.
The comment says the scratch repository is set up "so each child grades".
It has no `.lexicon.conf`, so the lexicon check prints `lexicon: NOT ADOPTED` and exits 0 before it measures anything (`tools/lexicon/lexicon.py@d2f5d332:1783`).
The clean arm and the fault arm both accept that as `lexicon · exit 0`.
The test compares only the verdict lines, so it never sees the `NOT ADOPTED` text, and no arm expects a failing lexicon status.

**Consequence:** round 1 named the uncovered lexicon verdict, and this fix only appears to cover it.
A break in the lexicon row alone would pass, and a spec writer could then read `lexicon · exit 0` over a red.
The effect is contained: all rows share one status path, so a general loss of status already reds on the hygiene and writing-practice rows.
The missing-checker arm does cover the lexicon's `not run` line, and the bar's own lexicon leg grades the tree.

**Fix (the skeptic's corrected fix; the finder's proposal was REJECTED):**

- Give the `runverdicts` scratch repository a minimal `.lexicon.conf` that arms one language, and a small tracked source file in that language with a conforming definition. The clean arm's `lexicon · exit 0` then comes from a graded run.
- In the fault arm, plant one naming offender in that file and expect `lexicon · exit 1`.
- Observe it red by a change that drops the lexicon row's status, or by adding an argument to that row that exits 0 without grading. Do not use `--offenders`: once the lexicon is adopted, that mode returns the same exit as the default one.
- If the conf is too costly, correct the comment instead: say that the lexicon child is unadopted and inert here, and that its non-zero status is uncovered. Do not add a check that `NOT ADOPTED` is absent without the conf, because it would be red on every run.

**Left-shift gate:** the corrected arms run in the existing `spec-tokens self-test` leg.
The class `fixture-passes-by-finding-nothing` covers the pattern.

### M3. No test holds either named-file command to exit 2 on a bad name (finding 3)

**Where:** `tools/playbook/gov_tag.py@45d69a00:2545`, the bad-name loop of the `positional-files` plant.
The two untested exits are in `tools/playbook/positional.py@b139bd76:936` (`main`, and the `except` that follows it) and `tools/playbook/writing_practice.py@895d35bb:514` (`run_check`).

**What is wrong:** round 1 asked for a test that a bad name is refused, and the fix tests the shared resolver.
The refusal reaches the user through two callers, each of which turns it into exit 2, and neither is tested.
The `positional-files` plant calls the resolver directly, so it never enters `positional.main`.
The `named-files` plant gives `writing_practice.py` only valid files.

**Consequence:** if either caller returned 0 for a refused name, or dropped the name, every self-test would stay green.
A mistyped path would then exit 0 for the builder and spec-writer roles, which are told to run these commands.
That is the failure the security model forbids, but it needs a later regression: both commands refuse correctly today.

**Fix (judged SOUND by the skeptic):**

- In the `named-files` plant, also call `run_named('no-such.md')` and require exit 2. That call goes through the real `run_check`.
- In the `positional-files` plant, drive `positional.main(['check', <bad name>])` or a subprocess, require exit 2, and add a `SELFTEST_ROWS` line for it. `main` finds the root from its own folder and not from the scratch repository, but a missing name is refused under either.
- Observe each red with that caller's `return 2` changed to `return 0`.

**Left-shift gate:** the new terms run in the existing `playbook render selftest` and `tags positional selftest` legs.
The class `observed-by-claim-no-arm-discharges` covers the pattern: spec 1's scope item S3 cites a criterion that is a hand-run probe.

### M4. No test covers a listed saved log, or its removal, in the number check (finding 4)

**Where:** `tools/playbook/writing_practice.py@895d35bb:642`, the `log-fact` plant.
The untested branch is `tools/playbook/writing_practice.py@895d35bb:334`, in `check_pinned_facts`.

**What is wrong:** spec 2's scope item S4 says that a list row for a saved prompt log is a note and never red, and that `shrink` takes it off either list.
The plant puts a figure in a saved log but writes no list row for that log, so the branch that prints the note is never reached.
No plant runs `pinned-facts` with `--shrink`.
Only the citation check has a plant for this behaviour, `positional-log-listed`, and spec 2's AC3 observes that list alone.

**Consequence:** round 1 named this handling as uncovered, and the fix leaves it open.
Deleting the branch would turn such a row into a `stale row` red with every self-test green.
The live tree would not show it either, because the build already shrank those rows off the list.
The shipped code reads correct, so only the cover is missing.

**Fix (judged SOUND by the skeptic, from source):** in the `log` branch of `run_plant`:

- Write `FX_FACTS` with a row for `gov_tag.LOG_PATH` and the figure, through `positional.derive_fixture_list`.
- Require one `pinned-facts: listed log` line, and no `stale row` line for the log.
- Run the arm again with `shrink=True` and require the row gone.
- Observe it red with the `if p in logs` branch removed.

**Left-shift gate:** the extended plant runs in the existing `playbook render selftest` leg.
The class `observed-by-claim-no-arm-discharges` covers the pattern: the scope item promises both lists, and its criterion reads one.

review-shape kind=diff-review round=2 intensity=full at=synth raw=5 confirmed=5 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=5 low=0 agents=11 out-tokens=248370 trigger=opt-in shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | seams | tools/playbook/adopt-playbook.sh@4bc981a1:495 | medium | medium | confirmed | Read at 77eaed53. tools/playbook/adopt-playbook.sh@4bc981a1:495-501 is new in this diff and runs writing_practice.py's named-files and log-fact plants. Both go through write_fixture (tools/playbook/writing_practice.py@895d35bb:616-619), which calls positional.derive_fixture_ledger(['unpinned-facts']). That calls read_gov_registration, which reads gov's own checkout and raises TagError unless exactly one table names the population. The only such table is tools/govkit/registry.toml@899207bd:2945. The leg's guard in tools/playbook/kit.toml@ac1e6d87:264-275 and its render in tools/gate-legs.json list govkit/entries/playbook.kit.toml but not govkit/registry.toml, and neither guard file nor registry.toml changed in the range. run-gates.sh changed() skips a leg on a diff of its guard paths only, so an edit to that table alone skips this leg. A grep of tools/ and .githooks finds no other runner of the two plants. The sibling leg 'adopt instructions selftest', which uses the same helper, does list {prefix}/govkit/registry.toml (tools/playbook/kit.toml@ac1e6d87:318), so the omission departs from the repo's own practice. Pre-existing check: at the base the leg already reached read_registrations through code_record.py --selftest and code_enrich.py, but for code-purpose-pending, whose table is in tools/playbook/kit.toml@ac1e6d87:212, inside the guard. The dependency on the content of the unpinned-facts table is therefore new here. The effect is contained: the shipped checks answer correctly, and a GATE_FULL run or any guarded playbook change still runs the leg. It should not stop the push. Fix: adding the path to the gov guard and re-rendering gate-legs.json selects the leg on such an edit, matches the sibling's guard, and only makes the leg run more often. The leg's older parse of every tracked kit.toml through read_registrations is present at the base and is not this finding's class. | sound | - | class:changed-mode-selection-ignores-doc-reads |
| 2 | verification | tools/check-spec-tokens.test.sh@9d045b9b:2484 | medium | medium | confirmed | Judged from source at 77eaed53; no suite was run, and my scratch reproduction of an unadopted repo was blocked by the write guard. The arms are new in this range. `scratch()` (tools/check-spec-tokens.test.sh@9d045b9b:477-504) and the `runverdicts` setup write a leg manifest, gate.sh, a waiver file, specs, .memory-tree.conf and unpinned-facts.txt, but no .lexicon.conf. The suite holds no lexicon conf anywhere. The runner starts lexicon.py with no arguments and cwd at the scratch root (tools/check-spec-tokens.py@dbd2ce76:2019, 2035). `run()` in tools/lexicon/lexicon.py@d2f5d332:1779-1784 then prints `lexicon: NOT ADOPTED` and returns 0 before any measurement. So `lexicon · exit 0` in the clean and fault arms is the inert exit, and the comment `so each child grades` is false for that row. check_run_verdicts keeps only the verdict lines, so NOT ADOPTED is never seen, and no arm expects a non-zero lexicon status. Spec 3's AC2 does expect `exit 0` for the lexicon because it reads no spec, but that does not make an ungraded run a graded one. The impact is narrower than claimed. All rows share one status path, so a general loss of status already reds on the hygiene and practice rows, and the missing-checker arm does cover the lexicon's `not run`. Only a break specific to the lexicon row passes unseen. It is contained, because the shipped runner is correct and the bar's own lexicon leg grades the tree. It should not stop the push. On the fix: its main step, a conf plus a planted fault expecting `exit 1`, would cure the gap, but two of its instructions fail. Appending `--offenders` cannot be the observed red: once adopted, that mode returns the default mode's exit (tools/lexicon/lexicon.py@d2f5d332:1833-1849) and the arm compares only verdict lines. The fallback that requires no `NOT ADOPTED` in the output without adding a conf would be red on every run, because the unadopted child always prints it. | unsound | - | class:fixture-passes-by-finding-nothing |
| 3 | verification | tools/playbook/gov_tag.py@45d69a00:2545 | medium | medium | confirmed | True, judged from source at 77eaed53; I ran no suite and no mutated plant. The new bad-name loop in the positional-files plant calls pos.resolve_named_files directly and suppresses TagError. Its run_named calls pos.run_check with files already resolved, so positional.main (line 936 and its `except ti.TagError ... return 2`) is never entered. In writing_practice.py, run_check has its own `except ti.TagError ... return 2`, and the named-files plant passes it only BETA.md and the existing untracked NEW.md; log-fact passes no names. A grep of tools/ found no test that drives either command with a bad name. The only operand-refusal arms are for check-spec-tokens (--spec and --run-checks). So changing either caller's return to 0 would pass every existing row. The shipped behaviour is correct: I ran both commands on no-such.md and each printed its refusal and exited 2, as spec 1 AC3 requires. This is not a duplicate of M1: it is what M1's fix left open, since M1 was titled as the named-file checks refusing a bad name and the fix commit says each behaviour the build added goes red when it breaks. It is medium because only a later regression would go unseen, and it should not stop the push. On the fix: run_named('no-such.md') goes through the real run_check and its except branch, so rc 2 is observable there. positional.main resolves the root from KIT_DIR, not the scratch root, but a missing name is refused under either root, so the exit 2 assertion still holds and goes red on `return 0`. The two proposed arms cover both callers of the resolver. | sound | - | class:observed-by-claim-no-arm-discharges |
| 4 | verification | tools/playbook/writing_practice.py@895d35bb:642 | medium | medium | confirmed | Read at 77eaed53. In check_pinned_facts, the `if p in logs:` branch (tools/playbook/writing_practice.py@895d35bb:334) is reached only by a facts-list row that is not in `tree` and whose path is a saved log. The rewritten `log` branch of run_plant commits only derive_handoff_files(FACT) plus a spec and a record. It writes no FX_FACTS row, so the fixture's list stays empty, `listed - tree` is empty and the branch never runs. The plant asserts only the red files and the passed-over count. It calls run_named with shrink=False, and no other plant runs pinned-facts with shrink=True. A grep of tools/ for `listed log`, `LOG_PATH` and pinned-facts shrink runs finds a plant for the positional twin only (`positional-log-listed` in gov_tag.py). The new adopt-playbook.sh rows run `named-files` and `log-fact` alone. Deleting the branch would therefore turn such a row into a `stale row` red with every self-test green. Spec 2 S4 promises the note and the shrink for either list, but AC3 observes only the positional one. Scope: the branch itself is unchanged from the base. The finding still stands as a gap in this diff's fix, not a re-raise of M3. Round 1's M3 named 'the handling of listed log rows and of `shrink`' in its consequence, and fix commit 184a5e2cb4 claims 'each behaviour the build added goes red when it breaks', which is untrue for this one. The shipped code reads correct, so only regression cover is missing and the effect is contained. It should not stop the push. The fix is judged from source; I did not run the plant. derive_fixture_list and the fixture's ledger registration already support such a row, as the `named` plant shows. The added note line is not matched by the plant's `red · ` filter or its count check. Shrink writes `listed & tree` through write_list, which has no refusal for an empty row set. The positional twin already has this cover, so no other instance of the class is left. | sound | - | class:observed-by-claim-no-arm-discharges |
| 5 | verification | tools/playbook/adopt-playbook.sh@4bc981a1:498 | medium | medium | confirmed | Read at 77eaed5. The diff adds the rows `named-files` and `log-fact` to adopt-playbook.sh, which only the `playbook render selftest` leg runs. Both go through writing_practice.py `write_fixture`, which calls `positional.derive_fixture_ledger(["unpinned-facts"])`. That reaches `read_gov_registration`, then legacy_ledger.py `read_registrations(resolve_checkout())`, which reads the real tracked govkit/registry.toml and raises unless exactly one table names the population. That table is at tools/govkit/registry.toml@899207bd:2945. The leg's guard in tools/playbook/kit.toml@ac1e6d87:264-275 and tools/gate-legs.json names only `govkit/entries/playbook.kit.toml` from govkit. run-gates.sh `changed()` selects by `git diff` over the guard paths, so a diff touching only registry.toml skips the leg. Scope check: at the base the leg already read registry.toml indirectly, through `code_record.py --selftest`, which runs code_enrich.py's selftest and the same `read_registrations`. A malformed table there was therefore already an unguarded red. The population used there, `code-purpose-pending`, sits in playbook/kit.toml, which is guarded. No base row in this leg needed the `unpinned-facts` table, so a rename or field change breaking the leg is made reachable by this diff. The effect is contained: GATE_FULL ignores guards, and the pre-push hook's bounded full-run obligation catches it later. It should not stop the push. Fix: adding registry.toml cures the cited instance and follows the `adopt instructions selftest` precedent. It leaves the same class standing, because `read_registrations` also reads every tracked kit.toml and refuses on any bad table or duplicate home. Ledger-bearing descriptors in codebase-map, drift-audit, gate-lint, runtime and unattended stay outside the guard, so a bad table in one of them reds the same two plants while the leg is skipped. | instance | changed-mode-selection-ignores-doc-reads | class:changed-mode-selection-ignores-doc-reads |
