**Serves:** journal TOOL-dWellOiledMachine-968
**Caused-by:** TOOL-dWellOiledMachine-968

# Brief: unit 968's third hand-back — a unit the graders red under R4's typing order falls back to a code span, graded over every unit text the rule yields

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 968's third pass (workflow run `wf_a99ac218-622`, 2026-12-18) handed back without a commit, against spec 968
rev-3. `tools/playbook/instruction_units.py#check_one_fact` reds two active `definition` units that share one term,
the text before ` — `, as well as two units whose texts hash alike. R4 types four tier2-review units `definition`
that share terms: the finder's and the skeptic's `DURABILITY — BEFORE you return, …` lines, and `#renderIntent`'s
two `SIBLING CONTEXT — …` branches. AC4 cannot hold. The builder probed the four texts against `#VALUE_RE`,
`#DEFINITION_RE` and `#check_one_fact` and saw both reds.

Three passes have each found one more instance of a grader the rule did not model, so this revision gates the class.
The main loop decided by BUILD-METHOD M3 on 2026-12-18. R4 types a unit in its order. Where any arm of
`#check_statement` or `#check_one_fact` reds the type it chose, the unit takes F3's code span: one code span around
one word already in its text, so it types `constraint`, and the pass lists the word in its acceptance ledger. R7 and
AC5 already admit R4's code spans, so no prompt word changes.

### Items

1. Revise R4 and §8 F3 to the decision above. The §4 Evidence bullet on `#check_one_fact` names both of its arms,
   the identical-text arm and the shared-term arm.
2. Grade before you return. Write a probe that applies R1 to R11 to each harness script specs 968 to 973 migrate,
   producing every unit text and type the rules give, and pass them all, as one population, to the real functions
   `#check_statement`, `#check_one_fact` and the `#BUDGET_BYTES` check, imported from
   `tools/playbook/instruction_units.py`. The builder's import probe and the scratchpad's `trace.js`,
   `staticlines.js` and `r4cut.js` are starting points. Report each red and the rule that clears it. Pin the counts
   with their date. A red no rule clears is named in §4 with its own rule.
3. Fold the smaller finding. The RUN INTEGRITY line's lens-notes branch nests a `'no lens that ran'` fallback, so
   R9 gives four lens-notes texts and eight combinations. Correct the count where §4 states it.
4. Align specs 969 to 973 where they restate R4's typing or F3. Each aligned spec gets one rev bump and one §9 line.

### Acceptance

- The step 2 probe, run over every unit text the rules give across the six scripts, reports no red from
  `#check_statement`, `#check_one_fact` or the budget check.
- Spec 968 holds no rule that contradicts another rule or a criterion.
- `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`
  each exit 0 on every spec written.

### Gates

The spec-token checker and hygiene check 12 over every spec written. The step 2 probe imports the graders as
functions. It runs no gate CLI and no suite. No code is written.

### Non-goals

- No change to spec 21's renderer, to `#BUDGET_BYTES`, to `#check_statement`, to `#check_one_fact`, or to any CLOSED
  spec (P19).
- No edit to `tools/`.
- No prompt reworded.

### Limitations

Write only specs 968 to 973 under `memory/builds/dWellOiledMachine/spec/`, and leave each status word as you find it.
Probes and their output go under `C:/Temp/claude/s/555623870651/scratchpad/`. Do not commit: the main loop commits the
specs with their records.

### Reuse

`tools/playbook/instruction_units.py#check_statement`, `#check_one_fact`, `#VALUE_RE`, `#DEFINITION_RE` and
`#BUDGET_BYTES`, imported, not restated.
