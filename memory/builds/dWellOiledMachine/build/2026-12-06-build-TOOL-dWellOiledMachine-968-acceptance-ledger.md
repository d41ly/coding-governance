# TOOL-dWellOiledMachine-968 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-968
**Caused-by:** TOOL-dWellOiledMachine-968

This pass ran no merge bar and no self-test suite; the one gate it ran is the naming lexicon
(`lexicon.py --offenders`, no offender in a path it wrote, and `lexicon.py --tags` over the 210 new tags, 0
refused, PINNED 2026-12-18). The pass started from base `9dc4fcbf5`. It moves tier2-review's five agent texts
and every fragment they compose into 185 `harness.tier2-review.<name>` sections (PINNED 2026-12-18) of
`tools/playbook/templates/harness-prompt.template.md`, their fixed text 210 rows of
`tools/workflows/instructions.toml` (190 constraint, 20 definition, PINNED 2026-12-18), rendered into the
script's `gov:harness-prompts` region by `render_playbook.py --render-scope messages` and carried into
`tools/workflows/tier2-review.js` by the kit's own render. `PROBE_RULES`, `WALK_RULES` and `keyDirHow` are
deleted. `$SCRATCH` was a directory under the session scratchpad; every command ran from the repository root in
Git Bash.

**Evidences:** TOOL-dWellOiledMachine-968
- AC1 — `grep -cF` over the template with the region deleted by the criterion's `sed` printed `0` (PINNED
  2026-12-18). Liveness: the same command over `git show 9dc4fcbf5:tools/workflows/tier2-review.template.js`
  printed `15` (PINNED 2026-12-18).
- AC2 — `comm -3` of the sorted key literals of the `renderHarnessPrompt('harness.tier2-review.` calls outside
  the region, 185 of them, with the template's 185 `## harness.tier2-review.` headings printed nothing, and
  `grep -cP` for an `agent(` handed a literal printed `0` (PINNED 2026-12-18). Liveness: before two computed
  keys were rewritten as literal calls the same `comm -3` printed 16 lines (PINNED 2026-12-18).
- AC3 — `render_playbook.py --check-render --scope messages` exited 0 after the pass; with the row text
  `Time a stated wall-clock goal once` changed to `twice` in `tools/workflows/instructions.toml` it exited 1
  naming `tools/workflows/tier2-review.template.js`, and with the row restored it exited 0 (PINNED 2026-12-18).
- AC4 — `check_one_fact`, `check_statement` and `check_unit_row`, imported from
  `tools/playbook/instruction_units.py` by the scratch generator, graded the tree's units with the 210 new rows
  and printed no red (PINNED 2026-12-18). The criterion's two commands, `instruction_units.py schema one-fact`
  and `grammar`, are gate legs the role guard refuses a builder, so they are owed to the close.
- AC5 — `node prompt-trace.js` evaluated `git show 9dc4fcbf5:tools/workflows/tier2-review.js` and the pass's
  render with the suite's recording stubs over 13 argument sets, 156 prompts (diff, spec and whole-design kinds,
  defaults, round 2, light, twin, roles, a named worker type, `addressTwins` shown, `fixJudge` class, every
  `unclassed` value, a dead probe, a moved subject with `disposal`, a degraded fold), and its classifier read
  every changed line as a value line, an R4 run joined by one space equal to its base line, or a code-span
  difference: `bad 0` (PINNED 2026-12-18). The same traces over the region filled with the sections' ideal text,
  no value line, no cut and no span, differ only by 70 lines joined at a leading slot (PINNED 2026-12-18).
  Diff-kind review keys are unchanged; spec-kind keys move once, as the print now hashes the probe-policy
  section's text.
- AC6 — `key` — over a copy of the pass's render whose region rewords
  `Time a stated wall-clock goal once, when one run of it is bounded.` to `twice`, the spec set's `key` read
  `spec-audit-r1-6bf80a81-f765e80d` against `spec-audit-r1-6bf80a81-ecae9454` unreworded, and every diff set's
  key held (PINNED 2026-12-18).
- AC7 — `node tools/workflows/check-workflow-syntax.js tools/workflows/tier2-review.js` exited 0,
  `1 workflow script(s) parsed clean` (PINNED 2026-12-18).

## R4's code spans, each unit's spanned word

135 units took F3's code span (PINNED 2026-12-18), 128 untyped and 7 whose definition term another unit holds:
`blobs` probe-shape-spec.p1; `base` probe-shape-diff.p1; `SUBJECT` brief-subjects.p1; `blob` brief-subject.p1;
`blob` brief-subject-moved.p1; `CONTEXT` brief-context.p1; `REVIEW` round-first.p1; `REVIEW` round-degraded.p1;
`REVIEW` round-fold.p1; `no` fold-subject-none.p1; `unchanged` fold-subject-same.p1; `git` fold-subject-diff.p1;
`REVIEW` round-fold-diff.p1; `BY` by-design-skeptic.p1; `BY` by-design-finder.p1; `PRIOR` prior-skeptic.p1;
`PRIOR` prior-finder.p1; `no` prior-no-ref.p1; `no` prior-no-claim.p1; `PRIOR` prior-none-supplied.p1; `PRIOR`
prior-first.p1; `the` prior-whole-spec.p1; `the` prior-whole-diff.p1; `SIBLING` intent-sibling-none.p1; `The`
intent-named.p1; `Read` intent-named-read.p1; `No` intent-no-spec.p1; `READ` probe-policy.p2; `ITEMS`
walk-items.p1; `step` walk-item.p1; `CELLS` walk-cells.p1; `PROJECT` lens-note.p1; `This` checklist-share.p1;
`C` checklist-item.p1; `Sweep` checklist-sweep.p1; `the` checklist-subject-spec.p1; `the`
checklist-subject-diff.p1; `This` checklist-none.p1; `LENS` find.p1; `No` emit-nits.p1; `Nothing`
emit-scope-role.p1; `No` emit-scope.p1; `SEVERITY` rubric.p1; `the` rubric-blocker-spec.p1; `on`
rubric-blocker-diff.p1; `the` rubric-high-spec.p1; `design` rubric-medium-spec.p1; `the` rubric-low-spec.p1;
`cosmetic` rubric-low-diff.p1; `Write` no-write.p1; `Return` return-walk.p1; `Return` return-spec.p1; `Return`
return-diff.p1; `WHEN` verify.p1; `For` verify-stance-spec-role.p1; `You` verify-stance-spec.p1; `For`
verify-stance-diff-role.p1; `You` verify-stance-diff.p1; `id` verify-finding-spec.p1; `spec`
fix-touched-spec.p1; `code` fix-touched-code.p1; `The` verify-fix-verdict.p1; `DURABILITY` durability-verify.p1;
`instance` verify-instance.p1; `Beside` verify-cells-return.p1; `CONFIRMED` synth-confirmed.p1; `none`
none-listed.p1; `id` synth-uncertain-item-bare.p1; `id` synth-cell-item.p1; `id` synth-unverdicted-item.p1;
`REFUTED` synth-refuted.p1; `id` synth-refuted-item.p1; `SAME` synth-pairs.p1; `confirmed` synth-pair.p1; `TWIN`
synth-twin-run.p1; `run` synth-cross-pair.p1; `A` synth-twin-candidate.p1; `Write` synth-grades.p2; `LENS`
synth-grades.p4; `its` synth-address-spec.p1; `Where` synth-instance-fix.p1; `LENS` synth-integrity.p1; `lenses`
integrity-read.p1; `severity` integrity-read.p2; `lenses` integrity-class-read.p1; `fixes`
integrity-class-read.p2; `severity` integrity-read-unread.p1; `fixes` integrity-class-read-unread.p1; `severity`
integrity-unread.p1; `fixes` integrity-class-unread.p1; `lens` integrity-class-read-unread.p2; `severity`
integrity-none.p1; `fixes` integrity-class-none.p1; `Roles` synth-roles.p1; `preset` synth-preset.p1; `walk`
synth-walk.p1; `walk` synth-walk-full.p1; `the` synth-walk-red.p1; `optIn` synth-optin.p1; `Intensity`
synth-light.p1; `as` intent-whose-spec.p1; `beside` intent-whose-diff.p1; `so` intent-whose-none-diff.p1;
`Checklist` synth-checklist.p1; `Checklist` synth-checklist-acquired.p1; `By` synth-by-design.p1; `move`
synth-move-dead.p1; `move` synth-move.p1; `move` synth-move-unchecked.p1; `no` synth-move-none.p1; `fold`
synth-fold.p1; `a` synth-fold-degraded.p1; `refuted` synth-shown.p1; `dispositions` synth-legs-line.p1;
`dispositions` synth-legs-line-none.p1; `unclassed` synth-unclassed.p1; `none` unclassed-refuse.p1; `none`
unclassed-reason.p1; `none` unclassed-owner.p1; `Class` synth-slugs.p1; `Class` synth-slugs-none.p1; `Leg`
synth-legs.p1; `Leg` synth-legs-none.p1; `A` synth-refused-whole.p1; `The` synth-record-diff.p2; `The`
synth-record-spec.p1; `REVIEWED` synth-record-opening.p1; `SERVES` synth-record-opening.p4; `SERVES`
synth-record-items.p1; `REVIEW` synth-shape-ask.p1; `SHAPE` synth-round.p1; `REVIEW` synth-round.p2; `REVIEW`
synth-twin-line.p1; `WALK` synth-walk-table.p1; `twinFlags` synth-twin-flags-field.p1.

## R4's cuts

13 lines were cut (PINNED 2026-12-18): `THE FIX, A SECOND AND SE` at a sentence boundary, parts of 559/176
bytes; `Write a markdown report` at a sentence boundary, parts of 402/285 bytes; `lenses {live}/{running}` at a
`; ` clause boundary, parts of 559/276 bytes; `lenses {live}/{running}` at a `; ` clause boundary, parts of
377/549 bytes; `lenses {live}/{running}` at a `; ` clause boundary, parts of 559/331 bytes;
`lenses {live}/{running}` at a `; ` clause boundary, parts of 377/549/54 bytes; `lenses {live}/{running}` at a
`; ` clause boundary, parts of 559/335 bytes; `lenses {live}/{running}` at a `; ` clause boundary, parts of
377/553/54 bytes; `lenses {live}/{running}` at a `; ` clause boundary, parts of 559/310 bytes;
`lenses {live}/{running}` at a `; ` clause boundary, parts of 377/583 bytes; `Open the report with a l` at a
sentence boundary, parts of 529/411/592/463 bytes; `THE RECORD'S OPENING IS` at a sentence boundary, parts of
587/402 bytes; `Return `items`, one entr` at a sentence boundary, parts of 474/378 bytes.

## Folds and readings

- Values that also feed a log, the key or a record stay composed in code and reach a section as slot values: the
  context and by-design defaults, `checklistAbsence`, `renderFixLine`, the walk gaps, the lens yield, the walk
  table, the appendix, the binding, cause and reviewed lines, and `CLASS_SLUG`. Each value an agent returns
  keeps its `renderPromptLine` and is passed through `String`, since the fill throws on an undefined slot where
  the base printed `undefined`.
- R9 is read as: a ternary any of whose branches holds a value renders every branch as the whole host line; a
  branch with no value is an in-line slot under R2.
- Deviations: `2026-12-18-build-TOOL-dWellOiledMachine-968-deviation-1264.md` (AC5's base), `-1265.md` (three
  joins the rule cannot place), `-1266.md` (the suite's needles under F3's spans) and `-1267.md` (the renders the
  commit carries beyond Files touched).

Owed to the main loop at the close: the gate legs §7 names, the tier2-review self-test first, and the RED-first
observation of both §7 arms: the probe-rule arm staged against an input print that still hashes the removed
`PROBE_RULES` literal, and each re-pointed needle staged against a prompt that loses its line or rejoins a cut.
