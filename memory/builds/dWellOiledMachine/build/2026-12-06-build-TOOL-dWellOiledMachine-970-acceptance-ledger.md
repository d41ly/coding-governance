# TOOL-dWellOiledMachine-970 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-970
**Caused-by:** TOOL-dWellOiledMachine-970

This pass ran no merge bar and no self-test suite; the one gate it ran is the naming lexicon (`lexicon.py --check`, OK in 17.61 s, and `lexicon.py --tags` over the 50 new unit tags and message keys, 0 refused, PINNED 2026-12-19).
The pass started from base `ed1e28e2c`. It moves drift-audit-code's three agent texts, the find, the verify and the synthesis, and every fragment they compose, into 17 `harness.drift-audit-code.<name>` sections (PINNED 2026-12-19) of `tools/playbook/templates/harness-prompt.template.md`.
Their fixed text is 33 rows of `tools/workflows/instructions.toml`, 24 constraint and 9 definition, 8 `line` and 25 `block`, none scoped to several sections, the longest 597 bytes, no line cut (PINNED 2026-12-19).
The region is rendered into the template by `render_playbook.py --render-scope messages` and carried into `tools/workflows/drift-audit-code.js` by the kit's render, `check-protocol-parity.test.sh --render --tracked-only`, never by hand.
The rows came from unit 969's scratch generator pointed at this script, over a section list cut from the base script's own literals, each `${...}` replaced by its slot, so no prompt line was retyped (DERIVED). `$SCRATCH` was a directory under the session scratchpad; every command ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-970
- AC1 — `grep -cF` over the template with the region deleted by the criterion's `sed` printed `0` (PINNED 2026-12-19). Liveness: the same command over `git show HEAD:tools/workflows/drift-audit-code.template.js` at the pass's base printed `7`, the spec's pinned figure (PINNED 2026-12-19).
- AC2 — `comm -3` of the 17 sorted key literals of the `renderHarnessPrompt('harness.drift-audit-code.` calls outside the region with the template's 17 `## harness.drift-audit-code.` headings printed nothing, and `grep -cP` for an `agent(` handed a literal printed `0` (PINNED 2026-12-19). Liveness: the same `comm -3` with one key no section holds added printed that key (PINNED 2026-12-19).
- AC3 — `render_playbook.py --check-render --scope messages` exited 0, 7 files checked, 0 drifted, in 3.36 s (PINNED 2026-12-19); with the `verify-known-none.p1` row's text changed in `tools/workflows/instructions.toml` it exited 1 naming `tools/workflows/drift-audit-code.template.js`, and with the row restored it exited 0 (PINNED 2026-12-19).
- AC4 — `check_statement`, `check_unit_row` and `check_one_fact`, imported from `tools/playbook/instruction_units.py` by a scratch probe, graded the tree's 561 units with 0 reds each, in 57.41 s wall (PINNED 2026-12-19). The criterion's two commands, `instruction_units.py schema one-fact` and `grammar`, are gate legs the role guard refuses a builder, so they are owed to the close.
- Rationale apart — `check_rationale_apart`, imported from `tools/playbook/writing_practice.py` over `read_populations('.')`, printed 0 reds, 0 under `unit.harness.drift-audit-code.` (PINNED 2026-12-19); liveness: the same check over `verify-known-none.p1` with a build record path appended printed 1 red (PINNED 2026-12-19).
- AC5 — `node prompt-trace.js` (scratch, recording stub agents returning one finding per lens and a verdict per id) evaluated `git show 2513c881:tools/workflows/drift-audit-code.js`, byte-equal to the pass's base render, and the pass's render, once with every optional argument supplied and once with none: 22 prompts, 0.063 s a run (PINNED 2026-12-19). With R4's code-span backticks stripped from both traces, `diff` printed 0 lines the base holds and the pass lost and 306 added lines, every one a value line R3 adds (PINNED 2026-12-19). Unit 969's classifier read 4 of those as unclassed, the closing `]` of the synthesis's two JSON copies (PINNED 2026-12-19); they are value lines, read by the stripped `diff`. Both runs returned the same object at base and pass.
- AC6 — `node tools/workflows/check-workflow-syntax.js tools/workflows/drift-audit-code.js` exited 0, `1 workflow script(s) parsed clean`, and the `deriveLiveness` and `renderLivenessNote` blocks of the pass's render each equal the base's under `diff` (PINNED 2026-12-19).

## R4's code spans, each unit's spanned word

10 units took F3's code span (PINNED 2026-12-19), 8 untyped and 2 whose definition term another unit holds: `import` find-rules.p2; `none` known-none.p1 (the shared term); `not` framework-none.p1 (the shared term); `b` lens-dead-code.p2; `BEHAVIOUR` lens-duplication.p2; `per` lens-inefficient.p2; `entrypoints` verify.p2; `FINDINGS` verify-batch.p1; `none` verify-known-none.p1; `lenses` synthesis.p5.

## R4's cuts

None: no fixed line of the three texts is over the 598-byte cap (PINNED 2026-12-19).

## Folds and readings

- The sections: `find`, `find-known` and `find-rules` hold `#COMMON`, the find text's head; `stack-none`, `product-none`, `measured-none`, `known-none` and `framework-none` its five `||` fallbacks; `lens-dead-code`, `lens-unwired`, `lens-duplication`, `lens-inefficient` and `lens-instruments` the five briefs, each `#LENSES` row keeping its `slug` and `label` and taking its brief as a `renderHarnessPrompt` result; `verify` and `verify-batch` the verify text, `verify-known-none` its fallback; and `synthesis` the synthesis text (DERIVED).
- The lens brief is `find-rules`'s trailing `brief` slot, so each finder's text is one `renderHarnessPrompt('harness.drift-audit-code.find', ...)` result. The two blank lines before the brief are wordless and join `find-rules`'s last unit (R12), so the brief follows them as it did.
- The synthesis's precision stays composed in code, `precision === null ? 'n/a' : precision.toFixed(2)`, as the Verify log line composes it: it is the number's rendering, not prose, and reaches the section as the `precision` slot.
- `COMMON` is deleted and no code identifier is minted: the find call fills its slots in place.

## Deviation — the head is three sections and the verify text two, where S2 names the head one section

- **Departs from:** TOOL-dWellOiledMachine-970@rev-4 [§2 S2]
- **Hand-off:** spec-to-code
- **Before:** S2: "the shared head is its own section, each lens's brief another".
- **After:** The head is the chain `find` → `find-known` → `find-rules`, each later one passed in as the `rest` slot, and the verify text is `verify` → `verify-batch`.
- **Cause:** builder discovery
- **Reason:** Unit 968's R3 makes a value carried as whole lines its slot line alone at its place, and fixed text on both sides of one is two sections. `#COMMON` carries `measured` and `byDesign` as whole lines between fixed text, and the verify text carries `byDesign` the same way, so R3 splits them there.
- **Evidence:** AC2's `comm -3` holds the 17 sections and calls equal, and AC5's stripped `diff` shows no base line lost (PINNED 2026-12-19).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-970, recorded in this ledger

## Deviation — the synthesis carries its two JSON values twice, where §5 prices one line per in-line value

- **Departs from:** TOOL-dWellOiledMachine-970@rev-4 [§5 perf / scale]
- **Hand-off:** spec-to-code
- **Before:** §5: "each prompt grows as unit 968 §5 states", one line per in-line value.
- **After:** The lens writeups and the judged findings, each `JSON.stringify(..., null, 1)` opening inside its `lens writeups: ` or `judged findings: ` line, render once in place and once more as R3's value lines at the section's end, so the synthesis prompt carries both JSON blocks twice.
- **Cause:** builder discovery
- **Reason:** R3 makes a value inside a line `{name}` at its place and renders its slot line once more; these two values are multi-line, so that one value line is the whole block. No section shape keeps the label lines in the region and renders the block once.
- **Evidence:** The AC5 trace's synthesis prompts end on both JSON blocks after the scalar value lines, and the `none` and `all` runs differ from the base only by value lines (PINNED 2026-12-19).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-970, recorded in this ledger

Owed to the main loop at the close: the gate legs §7 names, the workflow script syntax, verifier fan-out, drift-audit selftest and instruction legs among them. §7 declares no `New arm:` line, and this pass added none and edited no suite.
