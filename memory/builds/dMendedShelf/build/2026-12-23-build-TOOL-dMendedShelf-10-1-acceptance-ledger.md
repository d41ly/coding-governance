# TOOL-dMendedShelf-10 — acceptance ledger

**Serves:** log TOOL-dMendedShelf-10
**Caused-by:** TOOL-dMendedShelf-10

Observed by the gov-builder pass on node d, 2026-12-23, over base `b84a49c12c`, whose
`tools/workflows/tier2-review.test.sh`, `tier2-review.js`, `tier2-review.template.js` and
`instructions.toml` are blobs 2e7126e6, 8a49653a, 9dddcdce and 74f0549d. The probe is a scratch
generator that cuts one arm group out of the suite's runner: its prelude, its `runReview` loader and
stub builders, and then that group's block alone, run with node over a render. The by-design range the
fixture arm reads is the real `gotchas.py --for-diff` over the suite's two-commit fixture, rebuilt under
`%TEMP%`. The span-free copy is the BASE render with every one-word code span inside its `PROMPTS`
region unwrapped, 183 of them. No gate, suite or bar ran in the pass: the tier2-review self-test whole,
its assertion count, the statement grammar and one-fact legs, and the `New arm:` line's RED-first
observation, are the main loop's at the close, and the held suite's run is owed to the owner's
`slow suites:`.

## F1 — the probe, run first, before any edit

The population is the 18 FAIL lines of held run 51049694464, `tier2-review self-test`. Each arm alone,
BASE render then span-free copy:

| Arm | BASE | span-free | Class | Located at |
|---|---|---|---|---|
| args header documents all 33 fields, missing `returns` | FAIL | FAIL | another cause | the args header, no `returns:` key |
| checklist string: every item in exactly one finder prompt | FAIL | FAIL | another cause | the checklist-item section's slot tail |
| checklist string: continuation lines stay with their item | FAIL | FAIL | another cause | the checklist-item section's slot tail |
| checklist array: each element is one item | FAIL | FAIL | another cause | the checklist-item section's slot tail |
| checklist string: a line not starting "- " continues its item | FAIL | ok | span-caused | `C` in checklist-item.p1 |
| spec-audit: the checklist splits over the spec lenses | FAIL | FAIL | another cause | the checklist-item section's slot tail |
| FH15 AC1 the three acquired items reach the finders as C1, C2, C3 | FAIL | ok | span-caused | `C` in checklist-item.p1 |
| FH15 S3 an acquired checklist is stated in RUN INTEGRITY | FAIL | ok | span-caused | `Checklist` in synth-checklist-acquired.p1 |
| FH15 AC5 the acquired items reach the finders as C<n> | FAIL | ok | span-caused | `C` in checklist-item.p1 |
| intensity: a light run announces its skipped lenses | FAIL | ok | span-caused | `Intensity` in synth-light.p1 |
| intensity: every checklist item reaches a running lens | FAIL | FAIL | another cause | the checklist-item section's slot tail |
| spec skeptic: one-line, two-line and absent evidence | FAIL | ok | span-caused | `id` in verify-finding-spec.p1 |
| spec evidence: a pipe in evidence reaches the verify line | FAIL | ok | span-caused | `id` in verify-finding-spec.p1 |
| spec evidence: evidence that is only a line break | FAIL | ok | span-caused | `id` in verify-finding-spec.p1 |
| fold: each subject's FOLD DIFF line in every prompt | FAIL | ok | span-caused | `no`, `unchanged`, `git` in the three fold-subject rows |
| lens yield: the spec synthesis prompt carries the marked block | FAIL | FAIL | another cause | `LENS` in synth-grades.p4 |
| preset: RUN INTEGRITY names design-audit | FAIL | ok | span-caused | `preset` in synth-preset.p1 |
| optIn: AC2 the return carries the swap | FAIL | ok | span-caused | `optIn` in synth-optin.p1 |

The first value off each arm's expectation: the checklist-item section rendered
`` `C`1 [ ] ACQONEX `` and then `1` and `[ ] ACQONEX` on its slot lines, so every item's text sat twice in
its finder prompt, which the five another-cause checklist arms count as once (deviation 22). The lens
yield arm wants the opening line `LENS YIELD -` bare and the closing marker `` `LENS` YIELD>>> `` spanned,
an arm `TOOL-dWellOiledMachine-968` re-pointed, so the span-free copy reds it on the closing marker and
BASE on the opening line; the fix sits at the opening row. The fold arm compares each subject line byte
for byte, so no word of the three fold-subject rows can carry a span (deviation 21).

Stranded blocks: none. The held log carries no `HARNESS-BROKEN` and no `tier2-review-test:` line, its
summary reads `632 passed, 18 failed`, and the floor reads the passed count, so the 18 reds are the 8
missing (deviation 23). No cause sits outside `tools/workflows/` and `tools/playbook/`, so nothing is
handed back.

## The re-worded rows

Each moves its span to the first other word whose span leaves the arms green, the readers' tokens and
the arms' needles left out: `lens=` is a join token beside `id=`, and `light` and `YIELD` are halves
of the tokens `Intensity: light` and `LENS YIELD`. A `git grep` of every shell, JS and Python file under
`tools/` but the harness and its template for `| impact`, `impact: {`, `the {preset}`, `lenses ran:`,
`replaced lens`, `were NOT run, so`, `item(s), acquired` and `the table between` finds no arm reading
the moved spans, only the drift-audit schemas' `impact` field.

- `unit.harness.tier2-review.verify-finding-spec.p1`: `id` to `impact`
- `unit.harness.tier2-review.synth-grades.p4`: `LENS` to `the`
- `unit.harness.tier2-review.synth-preset.p1`: `preset` to `the`
- `unit.harness.tier2-review.synth-optin.p1`: `optIn` to `the`
- `unit.harness.tier2-review.synth-light.p1`: `Intensity` to `the`
- `unit.harness.tier2-review.synth-checklist-acquired.p1`: `Checklist` to `item`

Deleted with their harness-prompt sections: `unit.harness.tier2-review.checklist-item.p1`,
`unit.harness.tier2-review.fold-subject-none.p1`, `unit.harness.tier2-review.fold-subject-same.p1` and
`unit.harness.tier2-review.fold-subject-diff.p1`.

**Evidences:** TOOL-dMendedShelf-10
- AC1 — the probe's `runReview` over DIFF with the checklist `- CLA1X` — at BASE `find:security` holds the lines `` `C`1 CLA1X `` and `CLA1X`; at the tip it holds the one line `C1 CLA1X`; `grep -c "checklist-item"` over `tools/workflows/instructions.toml`, `tools/playbook/templates/harness-prompt.template.md`, `tools/workflows/tier2-review.template.js` and `tools/workflows/tier2-review.js` prints `0` for each.
- AC2 — each arm group alone under the probe at the tip, the render `render_playbook.py --render-scope messages` then `render_lenses.py` wrote — the checklist group `6 passed, 0 failed`, FH15 `4, 0`, FH15 AC5 `7, 0`, intensity `5, 0`, evidence `6, 0`, fold `2, 0`, preset `9, 0`, optIn `19, 0`, every arm F1 classed span-caused among them printing `ok`; at BASE each of those arms printed `FAIL`, as the table above records.
- AC3 — `grep -n "returns:" tools/workflows/tier2-review.template.js` — line 1619, the args header's `returns: { "<kept label>": <return> }` key naming the kept-return map `readKeptReturn` reads; the args group alone prints `2 passed, 0 failed` at the tip, where BASE printed `missing: returns`.
- AC4 — this ledger — the 18 arms with their F1 class, recorded at BASE before any edit, and each passing at the tip under the probe: another cause by the args, checklist-split, intensity-checklist and lens-yield arms (`13 passed, 0 failed` for the lens yield group), span-caused by the rest, and no block stranded. The arms now passing are the 18 the held run counted failed, so its count of 632 passed reaches 650 against `FLOOR_ASSERTIONS=640`, unlowered; the whole suite's count is the close's.
- AC5 — `instruction_units.check_statement` over each re-worded row at the tip — all six green; at BASE the checklist item row with its span removed and no other edit reds `a constraint carries no value`, and each fold-subject row with its span removed reds the same; the `grammar` and `one-fact` legs whole are the close's, refused to this role.
