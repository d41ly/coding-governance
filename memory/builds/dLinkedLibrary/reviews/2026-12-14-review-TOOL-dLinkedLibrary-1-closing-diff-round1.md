**Serves:** diff-review TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-26 TOOL-dLinkedLibrary-27 TOOL-dLinkedLibrary-35 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-103 TOOL-dLinkedLibrary-104 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-108 TOOL-dLinkedLibrary-109
**Caused-by:** TOOL-dLinkedLibrary-1

# Closing diff review, round 1: build dLinkedLibrary's unattended run, every roster unit CLOSED or retired WONTDO

Tier-2 · 2026-12-14 · adversarial fan: 5 finder lenses (gov-reviewer), 3 skeptic batches (gov-skeptic), then this synthesis (gov-synthesizer). The subject is the cumulative diff of the build landing on main. Its design is memory/builds/dLinkedLibrary/README.md and the specs under memory/builds/dLinkedLibrary/spec/.

**Reviewed range:** `1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1...fe6968f6f04c7fbfe4f2084f0aa0125a24333411`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. One HIGH: the new upgrade step `codebase-map/retire-reuse-lookup` rewrites and deletes adopter files, and no suite runs it, while three acceptance ledgers name `govkit selftest` as the check they owe. Three MEDIUMs: the `reuse-probed` DoD item and the house-index slot disagree on one row, a record-kinds row names a writer this diff deleted, and a selftest budget row was never re-measured after its plant grew from 0 to about 50 cases. One LOW: `--bench` passes an unchecked case slug to `shutil.rmtree`. Each one has a fix that can land before the bar.

## Review shape

Intensity **full** · raw **6** · confirmed **5** · refuted **1** · merged **0** · unverified **0** (0 uncertain) · precision **0.83**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |

Adjudicated, by item: **0 BLOCKER · 1 HIGH · 3 MEDIUM · 1 LOW** (5 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 1 HIGH · 3 MEDIUM · 1 LOW** (5 findings).
No findings are merged. Each id has an item of its own and keeps its binding grade, and none is re-graded here. The skeptic re-graded id 2 from high to medium, and medium is its binding grade.

The one refuted finding, id 6, is a claim that the close holds no seen-red records. It is not a twin of any confirmed finding, so no twin is flagged. It stays out of the counts and is listed in the appendix only.

## Run integrity

- Lenses **5/5** returned, **0 DIED**.
- Skeptic batches **3/3** returned, **0 DIED**.
- **0** contradictory verdicts demoted to unverified, **0** orphaned duplicate refutations demoted to unverified, **0** duplicate refutations counted as merged confirmations, **0** spurious verdicts discarded, **0** duplicates.
- Fixes on confirmed findings: **2** judged sound, **0** judged UNSOUND, **3** judged INSTANCE-ONLY, curing the cited instance and leaving its class standing, **0** none proposed, **0** NOT JUDGED.
- Severity on confirmed findings: **0** UNGRADED by the skeptic, **1** RE-GRADED by the skeptic (id 2).
- Unverified findings: **0** answered UNCERTAIN by a skeptic, **0** with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.
- Intent: no spec was supplied. `context` was the caller's statement, read beside the range's commit messages.
- Checklist: 137 items, acquired by the harness from `--for-diff 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1..HEAD`. Each is assigned to exactly one of 5 lenses: security 28, correctness 28, seams 27, verification 27, intent 27.
- By design: 1 invariant from the checklist's by-design block.
- Refuted findings shown: 1. Same-address pairs shown: 0.
- Dispositions: unclassed values are refused. 137 class slugs were handed, and 242 leg names were read from tools/gate-legs.json.

Every stage returned and every counter that could mark a hole is zero, so this run is complete. The correctness lens's zero is evidence of absence, not a gap.

## HIGH

### H1 — the retire-reuse-lookup upgrade step has no behavioural arm, and three ledgers owe one (id 4)

**Where:** `tools/govkit/steps/retire_reuse_lookup.py@e294ffb7:130`. The step is wired as `codebase-map/retire-reuse-lookup` at tools/codebase-map/kit.toml:242-246.

**What is wrong:** This range adds the step. Its `up` deletes two files in the adopter and rewrites the MAP_CLI line of the adopter's `.unattended.conf` in place. Its `down` restores them, and its `witness` decides whether the step has been applied. No gate, suite or selftest runs any of the three. tools/govkit/selftest.py has up/down/witness arms for spawn_guard_pack, reviewer_merge, house_overlays_to_instructions and memory_journal_alias, and none for this step. The only contact is the generic static scan at selftest.py:21950, which never runs the step.

**Consequence:** Units 3, 42, 69 and 70 closed on one-off pass probes alone. Those probes covered: the witness reds a dangling MAP_CLI (42 AC2); MAP_CLI is read the way bash reads it, including a BOM-led file (69/80); render_conf re-points the line in place (70). The 42, 69 and 70 ledgers each record `OWED: govkit selftest` (42 line 12, 69 line 25, 70 line 23). That leg cannot fail on this code, so the OWED rows look discharged when they are not. A regression in a step that rewrites adopter files would land green.

**Fix (skeptic judged it INSTANCE-ONLY; this is the skeptic's class-level fix):** Besides an arm for retire_reuse_lookup, add a census arm to tools/govkit/selftest.py. For every step program named by a `[[step]]` up, down or witness in any tools/*/kit.toml, the arm reds unless some suite runs that program's up, down and witness over a scratch target. Seed it on the real tree. adopter_rules_to_overlay, adopter_rules_witness, conf_pins_to_ledger, memory_front_matter, memory_retag and registry_to_ledger are not named by any selftest either. Record those as pre-existing exemptions to be paid down, and give retire_reuse_lookup no exemption.
The finder proposed an arm modelled on the dSafePassage-1 and reviewer-merge arms. Over scratch targets it would run witness, up, witness and down under `-I`, covering three cases: both lookup files present; MAP_CLI naming a missing house_index.py; a BOM-led conf with a later overriding MAP_CLI line. The arm would be observed red against the step's blob from before 74a38311b, and the 42, 69 and 70 OWED rows re-pointed at it. That proposal cures the cited instance alone.

**Left-shift gate:** the step-program census arm above, run under `govkit selftest`. It reds any `[[step]]` program that no suite executes.

## MEDIUM

### M1 — `reuse-probed` and the house-index slot read one row and give opposite answers (id 2)

**Where:** `tools/unattended/unattended.sh@2c9ec03f:16414` (the awk at 16409-16412), against `tools/codebase-map/house_index.py@4b177818:458` (render_slot).

**What is wrong:** Both read the rows of `gen_build_index.py --reuse-scouts`. The `reuse-probed` DoD item reads only column 2, the unit ids, and never reads column 3, the index sha. For a row whose sha is `-`, render_slot returns `not searched — the record carries no **Index:** line`. So a scout record that read no house index makes the DoD item MET, while the slot reports that same unit as never searched. This build's own four reuse-scout records (-a to -d) carry no `**Index:**` line, and `--reuse-scouts dLinkedLibrary` prints four rows with sha `-`.

**Consequence:** PROTOCOL.template.md:360 defines the item as "a reuse scout read the house index for a unit of THIS build". The item certifies that from records that cannot have read the index. The effect stays within one DoD item. The arm follows spec S4, which counts any record that names a unit, and it already calls the item weak. That is why the skeptic re-graded it from high to medium.

**Fix (skeptic judged it INSTANCE-ONLY; this is the skeptic's class-level fix):** Put the slot's grading behind one shared verb: Matches section present, Index line present, index not stale. For example, `house_index.py --graded-scouts <slug>` would print each record's state. Have reuse-probed and render_slot both read that verb, with reuse-probed counting only rows graded searched or matched. Change spec S4 and the PROTOCOL.template.md reuse-probed row to the same definition. Add an unattended.test.sh arm whose stubbed row has sha `-` or a stale sha, and assert the item is UNMET.
The finder proposed having the awk count a row only when `$3 != "-"`, plus a test arm whose stub prints `rel\tUNIT-1\t-`, run red first against the current code. That proposal cures the cited instance alone.

**Left-shift gate:** the unattended.test.sh arm above, under `unattended-build self-test`, with a stub row graded not-searched. Any second reader that re-derives the grade then reds.

### M2 — record-kinds still catalogues `reuse-lookups` with a writer this diff deleted (id 3)

**Where:** `tools/memory-tree/record-kinds.toml@dbda387b:655` (the row at 649-660). The same row is at HYGIENE.template.md:939 and memory/HYGIENE.md:939.

**What is wrong:** The row still declares `writer = "reuse_lookup.py"` with home `<git-common-dir>/codebase-map/*`. This diff deletes tools/codebase-map/reuse_lookup.py, and no file at fe6968f6f writes to that home. The diff edited both record-kinds.toml (+122 lines) and the HYGIENE template without retiring the row.

**Consequence:** The catalogue and the rendered HYGIENE table declare a live kind whose only writer no longer ships. record_kinds.py never checks that a writer exists ("the cell is read, never run"), so no gate catches it. A reader, or a later unit that keys on the kind, is told the lookup still writes there. Nothing changes behaviour, so the grade is medium.

**Fix (skeptic judged it SOUND):** Retire the `reuse-lookups` row from record-kinds.toml, recording it as retired in the same form the registry uses for `codebase-map/reuse-lookup`, and re-render HYGIENE.template.md. To gate the class, add a record_kinds check that reds a row whose `writer` names a `*.py` or `*.js` file that resolves to no tracked file in any kit directory. Seed the check by running it over the real tree, where it should red on this row.

**Left-shift gate:** the writer-resolves check above, inside the `record-kinds` leg.

### M3 — the `adopt program selftest` budget row was not re-measured after its plant gained about 50 cases (id 5)

**Where:** `tools/run-gates/selftest-budgets.txt@63737cca:189` (895 s).

**What is wrong:** TOOL-dLinkedLibrary-72's proxy last scaled the row. Units 77-102 then added whole-file ci-census scratch-tree cases across FX_CI_DEFAULT_LINES, JOB_WIDE, HEADERS, APPLIED_BLOCKS, BOM_TREES and BREAK_TREES. The finder counted 51 and the skeptic 49, against 0 at 200fe564a. check_ci_census_plant (adopt_program.py:1677-1681) runs one write_fixture (about 13 git subprocesses, a push and a clone) and one `core.py adopt census` subprocess for each. The row was not re-measured, and it still calls itself an ESTIMATE for the main loop to re-declare at first reading.

**Consequence:** The row's margin is shrinking unseen. A loaded node will eventually report the leg OVER BUDGET, and run-selftests.sh exits 1 on that. The breach is likely to be misread as contention or a regression, not as a stale row. The effect is contained to one leg going red. Units 71 and 72 scaled the row for much smaller additions, so this departs from the build's own practice.

**Fix (skeptic judged it INSTANCE-ONLY; this is the skeptic's class-level fix):** When a unit adds cases to any plant of a budgeted suite, that unit scales the suite's budget row with a proxy reading, as 71 and 72 did. The close step re-reads every row whose suite gained cases since its last proxy, not only this row's FX_CI_* trees.
The finder proposed timing the ci-census plant with `adopt_program.py --fixture --plant ci-census` on node a, or better, taking the leg's first runner reading. The row would then be re-declared from that reading at x1.5, with a check or a close-step line that re-reads the row when a unit adds an FX_CI_* case. That proposal cures the cited instance alone.

**Left-shift gate:** extend `every held leg is budgeted, every budget row resolves` to red a budget row whose last proxy is older than the last commit adding cases to its suite's plants.

## LOW

### L1 — `--bench` passes an unchecked case slug to `shutil.rmtree` (id 1)

**Where:** `tools/codebase-map/house_index.py@4b177818:532` (run_bench at 530-532; read_cases at 486).

**What is wrong:** `--bench` runs `shutil.rmtree(tree / "memory" / "builds" / c["slug"])` with the slug taken directly from the cases JSON. read_cases only strips the `//` head lines before `json.loads`. Nothing checks the slug's shape or keeps the path inside the bench clone. `c["short"]` and `c["repo"]`, which build `dest` and `src`, are not checked either.

**Consequence:** A case row such as `"slug": "../../../.."` with `point: in-build` deletes whatever directory it resolves to, once `bdir.exists()` holds. That can be outside `--out` and inside the operator's tree. The path is narrow: an operator runs the bench on a cases file the repo controls, which is why the grade is low.

**Fix (skeptic judged it SOUND):** Validate each case when it is read. Check the slug against the slug grammar's BUILD_SLUG_RE. Check `short` and `repo` as single plain path segments, with no `/`, `\`, `..` or leading `-`. Before the rmtree, assert that `bdir.resolve()` sits under `tree.resolve()`. As the probe, run `--bench` on a fixture whose case slug is `../../x` and check that it refuses with exit 2 and deletes nothing.

**Left-shift gate:** the `../../x` refusal arm in the `codebase-map kit selftest`. As a project checklist entry: a tree removal whose path takes a field from an input file must have a containment assertion.

review-shape kind=diff-review round=1 intensity=full at=synth raw=6 confirmed=5 refuted=1 merged=0 unverified=0 blocker=0 high=1 medium=3 low=1 agents=9 out-tokens=84870 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/codebase-map/house_index.py:532 | low | low | confirmed | tools/codebase-map/house_index.py is new in this diff: it does not exist at base 1f80ac23. In run_bench, read_cases only strips the `//` head lines before json.loads, so nothing validates the case fields. `bdir = tree / "memory" / "builds" / c.get("slug")` is then passed to shutil.rmtree whenever point == in-build and the path exists. `short` and `repo` build `base` and `tree` unchecked as well. A traversal slug therefore deletes a directory outside the bench clone. The path is real but narrow: an operator runs the bench on a cases file the repo controls. That makes it low. | sound | - | new:tree-removal-path-from-an-unvalidated-input |
| 2 | seams | tools/unattended/unattended.sh:16414 | high | medium | confirmed | This diff re-pointed the reuse-probed arm: the base arm read query logs through MAP_CLI and RECALL_CLI. I ran `gen_build_index.py --reuse-scouts dLinkedLibrary` and it prints four rows, each with sha `-`. The awk at unattended.sh:16409-16412 reads only $2, so those rows count and the item is MET. For a row with sha `-`, render_slot (house_index.py:458) returns `not searched — the record carries no **Index:** line`. So the two readers do disagree, and the PROTOCOL.template.md:360 row says the item means 'a reuse scout read the house index'. It is not blocker or high, for two reasons. The arm follows its spec's S4 to the letter, which counts any record naming a unit. And the arm itself declares the item weak ('one record naming one unit meets the item for the whole build'). The effect stays within one DoD item. | instance | - | class:two-answers-to-one-question |
| 3 | seams | tools/memory-tree/record-kinds.toml:655 | medium | medium | confirmed | At fe6968f6f, tools/memory-tree/record-kinds.toml:649-660 still declares `reuse-lookups` with writer = "reuse_lookup.py" and home <git-common-dir>/codebase-map/*. The same row is at HYGIENE.template.md:939 and memory/HYGIENE.md:939. The diff deletes tools/codebase-map/reuse_lookup.py (D in name-status), and `git ls-tree -r` at fe6968f6f finds no reuse_lookup.py anywhere. The row is unchanged from the base, but at the base its writer existed. This diff is what made the row stale, even though it edited the same catalogue. I checked every *.py/*.js writer cell against tracked files, and this is the only one that names a missing file once the generator:{prefix} forms are resolved. The effect is limited to a catalogue row that misleads readers and changes no behaviour, so I grade it medium. | sound | - | class:retirement-inventory-misses-readers-by-value |
| 4 | verification | tools/govkit/steps/retire_reuse_lookup.py:130 | high | high | confirmed | tools/govkit/steps/retire_reuse_lookup.py is new in this range. It is wired as the step codebase-map/retire-reuse-lookup at tools/codebase-map/kit.toml:242-246, and its up rewrites the adopter's .unattended.conf MAP_CLI line and deletes two files. A grep for retire_reuse_lookup, retire-reuse-lookup and MAP_CLI across tools/govkit/selftest.py and every other selftest or *.test.sh finds no behavioural arm. The only contact is the generic static scan at selftest.py:21950, which globs steps/*.py to look for direct writes to adopter-bar paths and never runs up, down or witness. The 42, 69 and 70 acceptance ledgers list `govkit selftest` as OWED for the witness, MAP_CLI parsing and in-place re-point behaviours (42 ledger line 12, 69 line 25, 70 line 23), and that leg cannot fail on this code. A regression in a step that rewrites adopter files would land green, and the ledgers suggest otherwise, so I grade it high. | instance | - | class:observed-by-claim-no-arm-discharges |
| 5 | verification | tools/run-gates/selftest-budgets.txt:189 | medium | medium | confirmed | selftest-budgets.txt:189 still reads 895 s. Its text cites only the 47 reading and the 71 and 72 proxies, and `git log 1f80ac2362..fe6968f6f` shows its last touches at 200fe564a (unit 76) and 213b6ea27. adopt_program.py did not exist at base, so the whole plant is this diff's. I parsed the dict literals at both shas: at 200fe564a, FX_CI_DEFAULT_LINES, JOB_WIDE, HEADERS, APPLIED_BLOCKS, BOM_TREES and BREAK_TREES hold 0 cases, and at fe6968f6f they hold 49 (12+5+4+20+3+5). That is close to the finder's 51. check_ci_census_plant (adopt_program.py:1677-1681) runs one write_fixture and one `adopt census` subprocess for each tree, so the plant's cost grew a lot with no proxy. Units 71 and 72 did scale the row for much smaller additions, so 77-102 broke the build's own practice. The effect is contained: at worst the leg reads OVER BUDGET and goes red, and the row already tells the main loop to re-declare it at first reading. | instance | budget-row-not-remeasured-after-added-arms | class:budget-row-not-remeasured-after-added-arms |
| 6 | intent | memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-102-acceptance-ledger.md:18 | high | - | refuted | This is the expected state at this point in the protocol, not a defect in the diff. BUILD-METHOD M8 (memory/guides/BUILD-METHOD.md:270-289) orders the closing diff-review first, then blocker fixes, then 'Observe the owed arms before the bar': the main loop records seen-red lines in a Pass: none commit, then the bar runs, then landing. This review is that closing review, so no seen-red line can exist yet. The 102 ledger (line 18-20), the 11 ledger and the 107 ledger all mark the seen-red observation OWED to the main loop at the close, by design. Flipping units to CLOSED at merge is the normal records step (fe6968f6f touches only LIVE, backlog, BACKLOG, README and the spec status). The step the finding asks for is the protocol's next step after this review, so nothing has been skipped yet. | unsound | - | - |
