**Serves:** diff-review DEPL-dBlankedReceipt-3
**Caused-by:** DEPL-dBlankedReceipt-3

# Closing diff review, round 2: the fix of round 1's H1 (DEPL-dBlankedReceipt-3, the gate_leg key sets and the govkit selftest catalog join)

Tier-2 review, follow-up after-high, synthesized by gov-synthesizer from gov-reviewer finders and gov-skeptic batches.

Range: 1e3668e182540d80620706b8da6a9d481b434d79...731f3499603d8a1f60a2c6a43b2b5a83303a9bdc · ROUND 2 · the commit reviewed is 731f34996 (it resolves as 731f34996c92fcae25df19bb5d28c738faaf769d; the head SHA the task gave does not resolve in this repo).

## Verdict: CLEAN WITH FIXES

No confirmed finding says H1 is still open. The three confirmed findings are on the fix's own work: the widened `govkit selftest` guard and two new comments in govkit.py. By item: 0 blocker, 0 high, 1 medium, 1 low (2 items). By raw confirmed finding: 0 blocker, 0 high, 1 medium, 2 low (3 findings). The bug-class checklist was not swept, so a zero there is not evidence that the project's recurring classes are absent.

Review shape: intensity full, raw 3, confirmed 3, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

## Run integrity

- Lenses: 5/5 returned, 0 died.
- Skeptic batches: 3/3 returned, 0 died.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 0 judged sound, 0 judged UNSOUND, 3 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED. An INSTANCE-ONLY fix cures the cited instance and leaves its class standing.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.
- Intent: 2 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: NONE swept. The checker tools/memory-tree/gotchas.py exited 1 because `git diff` could not read the range (the head SHA does not resolve). A zero count is not evidence that the recurring bug classes are absent.
- By design: the caller's byDesign.
- Refuted findings shown: 0. Same-address pairs shown: 0. No twin flags.
- Dispositions: unclassed refuse; 0 class slugs handed; 234 leg names read from tools/gate-legs.json.

## Items

### M1 (MEDIUM): the `govkit selftest` guard misses inputs of the new catalog-join arm (ids 1, 2)

- **Where:** tools/govkit/registry.toml@731f3499:863-867 (blob 2ede97be), the four S7 lines of the `govkit selftest` guard. The arm is `check_descriptor_catalog_arms`, tools/govkit/selftest.py@731f3499:2160-2240 (blob 5a409dca), with the plant at :2200-2210, the decls read at :2225 and the check_descriptor_keys call at :2243.
- **What is wrong:** The guard names govkit/ and the four catalog files, but the new arm depends on other files that the guard does not name:
  - tools/drift-audit/kit.toml. The arm finds the plant by the literal `name = "drift-audit wiring"` row and the `[gate_leg.gov]` header after it (tools/drift-audit/kit.toml@0a44c545:154). A missing match is the LIVENESS red "both reads.paths plants matched".
  - tools/run-gates/regen.py. tools/run-gates/leg_factory.py@718872c3:65 imports it when leg_factory.py is loaded by file.
  - tools/run-gates/product_tests.py. It is imported by `render_rows` at tools/run-gates/leg_factory.py@718872c3:458.
  - The siblings legacy_ledger.py imports at tools/lib/legacy_ledger.py@07dd80f8:58-62: `coverage_join`, `compare_base`, `resolve_kit_dir`, `resolve_prefix_token` and `resolve_bash`. If one breaks, the LEDGER_FIELDS join prints "does not load".
- **Cause:** The base selftest (1e3668e18) never loaded leg_factory, regen, product_tests or legacy_ledger, and never matched the wiring leg. This diff made those inputs reachable, but spec 3 §4 "The guard" limited S7 to the four catalog files.
- **Consequence:** Spec 3 says the runner reuses a leg's verdict while nothing its guard names has moved.
  - A change that touches only one of these files lands with the earlier green reused. Examples: renaming the drift-audit wiring leg, removing its `[gate_leg.gov]` table, adding a `reads` key there (the plant then writes a duplicate TOML key), or breaking a tools/lib sibling.
  - The red then appears on a later, unrelated govkit change and blames that author.
  - The H1 regression probe (reads.paths accepted by selfcheck and the leg factory) stays dead until someone repairs the fixture.
  - The effect is contained. The leg is held, so it runs only under `GATE_SELFTESTS`. regen, product_tests and the lib siblings have their own legs, which would go red on a real break. No wrong result ships.
- **Grades:** id 1 is MEDIUM, its binding grade. id 2 is LOW, its binding grade, kept as it stands. id 2 covers only the drift-audit/kit.toml part of this defect and adds that earlier arms planting into workflows/ and unattended/ kit.toml already have the same gap. The item's severity is the higher of the two.
- **Fix (judged INSTANCE-ONLY by the skeptics; the class-level fix is the fix):**
  - Derive the `govkit selftest` guard instead of typing it. Make it the import closure of every module the selftest loads, plus every file a selftest arm reads or matches a literal in. That includes drift-audit/kit.toml and the workflows/ and unattended/ kit.toml files the earlier arms already depend on.
  - Add a selfcheck or leg-factory check that refuses a selftest leg whose guard misses a member of that set.
  - Alternatively, have the arms plant into a fixture leg they create in the gov copy, so that no arm depends on a named leg in a kit outside the guard.
  - The finders' proposals cure only the cited instance. Those proposals were: add `{prefix}/drift-audit/kit.toml`, `{prefix}/run-gates/regen.py`, `{prefix}/run-gates/product_tests.py` and the five tools/lib siblings (or `{prefix}/lib/` whole) to the guard, then re-render gate-legs.json.
  - Build probe: in a scratch tree, change only the leg name in tools/drift-audit/kit.toml. Under `GATE_SELFTESTS=1`, `govkit selftest` is reused before the fix and re-runs red after it.
- **Left-shift gate:** Widen the guard arm of `python reads (a name never bound, an import outside its guard)` (tools/run-gates/py_reads.py) to cover these inputs. Its own "not read" list names exactly these blind spots: a module reached by a dynamic load (`load_catalog_module` loads leg_factory.py by file, so its imports of regen and product_tests are not walked) and a data file a suite reads (the drift-audit kit.toml fixture). Teach it to follow a literal-path file load and a kit.toml path a selftest opens. Failing that, add a bug-class checklist entry: a selftest guard that omits its arms' import closure and fixtures.

### L1 (LOW): two new govkit.py comments misstate what the catalog join checks (id 3)

- **Where:** tools/govkit/govkit.py@731f3499:3870-3871 and tools/govkit/govkit.py@731f3499:3889-3890 (blob 1fd8a34e).
- **What is wrong:**
  - The first comment says the selftest join goes red when KEY_ORDER or LEG_KEYS holds a member that "neither table declares". But `derive_catalog_gaps` (tools/govkit/selftest.py@731f3499:2149-2153) loops `for table in tables`, so a key missing from either one of gate_leg and gate_leg.gov is already red.
  - The second comment says CATALOG_JOINS joins "every reader's own key catalog". It joins only its nine hand-listed rows. Its own comment (tools/govkit/selftest.py@731f3499:2049) and the `derive_catalog_gaps` docstring (:2132) say that a new reader catalog joins only once someone adds its row.
- **Consequence:** Behaviour does not change, but the next author is misled. One reading suggests that declaring a new leg key in one gate_leg table is enough. The other suggests that a new reader catalog is joined automatically. The "neither table declares" wording comes word for word from spec 3 §4 Data model, so this is spec text, not a departure from the spec.
- **Grades:** id 3 is LOW, its binding grade.
- **Fix (judged INSTANCE-ONLY by the skeptic; the class-level fix is the fix):** Make the same two wording changes everywhere the wording appears.
  - At tools/govkit/govkit.py@1fd8a34e:3871 and in spec line 127 (§4), write "holds a member that either table does not declare".
  - At tools/govkit/govkit.py@1fd8a34e:3890 and in the spec summary at line 22 ("A `govkit selftest` arm joins every reader's own key catalog to ..."), write "joins each reader catalog CATALOG_JOINS lists".
  - The finder's proposal changed only the two govkit.py lines and §4, so it cures the cited instance alone.
- **Left-shift gate:** No gate leg reads what a comment claims. Add a bug-class checklist entry for a comment or spec summary that claims more coverage than the check it describes has. When reviewing such a comment, check it against the loop condition and against the check's own "does not check" list.

review-shape kind=diff-review round=2 intensity=full at=synth raw=3 confirmed=3 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=1 low=2 agents=9 out-tokens=61435 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=1 count=0 state=CONVERGED
## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/govkit/registry.toml@2ede97be:863 | medium | medium | confirmed | Checked against the code. The guard at tools/govkit/registry.toml@2ede97be:851-868 has the four catalog files this diff added and nothing else outside tools/govkit/ that the new arm depends on. The new arm `check_descriptor_catalog_arms` (tools/govkit/selftest.py@5a409dca:2160-2240) depends on three things outside that guard: - It finds the plant by the literal `name = "drift-audit wiring"` and `[gate_leg.gov]` in `KIT_NAMES['drift-audit']/kit.toml`. If either string is missing, the LIVENESS check at :2209 fails. - `load_catalog_module` loads leg_factory.py by file. leg_factory.py imports `regen` when it loads (:65), and `render_rows` imports `product_tests` (:458). - `LEDGER_FIELDS` loads tools/lib/legacy_ledger.py, which imports `coverage_join`, `compare_base`, `resolve_kit_dir`, `resolve_prefix_token` and `resolve_bash` (:58-62). If one of those breaks, the join reports "does not load". The base selftest (`git show 1e3668e18`) never loaded leg_factory, regen, product_tests or legacy_ledger, and never matched the wiring leg. So this diff made these dependencies reachable, even though spec 3 §4 "The guard" deliberately limited S7 to the four catalog files. The consequence is real but contained: - The leg is held, so it runs only under `GATE_SELFTESTS`. - The lib siblings, regen and product_tests have their own legs, which would go red on a real break. - The clearest case is renaming the drift-audit wiring leg. Its verdict is reused, and a later, unrelated govkit change goes red, pointing at the wrong author. That is a misattributed red in one held leg. It does not certify something wrong, so medium. | instance | - | gate:python reads (a name never bound, an import outside its guard) |
| 2 | seams | tools/govkit/registry.toml@2ede97be:867 | low | low | confirmed | Observed at 731f34996 (it resolves as 731f34996c92fcae...). In selftest.py lines 2200-2210, check_descriptor_catalog_arms opens gcopy/<prefix>/drift-audit/kit.toml, looks for 'name = "drift-audit wiring"\n' and the next '[gate_leg.gov]\n', and turns a missing match into the LIVENESS red 'both reads.paths plants matched'. It also reads decls for 'drift-audit wiring' at line 2225 and calls check_descriptor_keys on descs['drift-audit'] at line 2243. The govkit selftest guard in registry.toml (lines 855-867) lists govkit/, hooks/kit.toml, settings-merge.py, codebase-map/kit.toml, census.py, roles/, policy/, template_cache.py and the four S7 catalog files. It has no drift-audit path. The only drift-audit entries in registry.toml (lines 94-95, 1226, 1856) belong to other entries and legs. This diff added the arm, so it introduced this instance. A change that renames that leg or removes its gov table in drift-audit/kit.toml (row at tools/drift-audit/kit.toml@0a44c545:154) skips this leg and lands green. The red then appears on a later govkit change and points at the wrong change. The effect is contained: the regression probe goes dark and the next change gets blamed, but no wrong result ships. So it is low. | instance | - | new:selftest-guard-omits-fixture-it-reads |
| 3 | intent | tools/govkit/govkit.py@1fd8a34e:3871 | low | low | confirmed | Both comments are as the finding describes. At 731f34996, tools/govkit/govkit.py@1fd8a34e:3870-3871 says the join turns red when KEY_ORDER or LEG_KEYS holds a member that 'neither table declares'. But derive_catalog_gaps (tools/govkit/selftest.py@5a409dca:2149-2153) loops `for table in tables` and records a finding when a key is missing from any single table. So a key that only one of gate_leg and gate_leg.gov declares is already red, and the comment describes the wrong condition. tools/govkit/govkit.py@1fd8a34e:3890 says CATALOG_JOINS joins 'every reader's own key catalog'. tools/govkit/selftest.py@5a409dca:2049 says the opposite: 'Nothing re-runs that grep: a new reader catalog joins only once its row is added here'. The docstring at derive_catalog_gaps:2132 likewise lists 'a catalog no row names' as unchecked. Both comment blocks are new in this diff. Neither changes behaviour; they only mislead the next author, so this is low. | instance | - | new:comment-overstates-check-coverage |
