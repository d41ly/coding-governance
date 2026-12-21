# TOOL-dWellOiledMachine-971 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-971
**Caused-by:** TOOL-dWellOiledMachine-971

This pass ran no merge bar and no self-test suite; the one gate it ran is the naming lexicon (`lexicon.py --check`, OK in 17.65 s, and `lexicon.py --tags` over the 58 new unit tags and message keys, 0 refused, PINNED 2026-12-19).
The pass started from base `5a6b05e65`. It moves drift-audit-state's three agent texts, the find, the verify and the synthesis, and every fragment they compose, into 21 `harness.drift-audit-state.<name>` sections (PINNED 2026-12-19) of `tools/playbook/templates/harness-prompt.template.md`.
Their fixed text is 37 rows of `tools/workflows/instructions.toml`, 31 constraint and 6 definition, 9 `line` and 28 `block`, one scoped to four sections, the longest 599 bytes with its code span, no line cut (PINNED 2026-12-19).
The region is rendered into the template by `render_playbook.py --render-scope messages` and carried into `tools/workflows/drift-audit-state.js` by the kit's render, `check-protocol-parity.test.sh --render --tracked-only`, never by hand.
The rows came from unit 970's scratch generator pointed at this script, over a section list cut from the base template's own literals, each `${...}` replaced by its slot and each escaped backtick unescaped, so no prompt line was retyped (DERIVED). `$SCRATCH` was a directory under the session scratchpad; every command ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-971
- AC1 — `grep -cF` over the template with the region deleted by the criterion's `sed` printed `0` (PINNED 2026-12-19). Liveness: the same needles over `git show HEAD:tools/workflows/drift-audit-state.template.js` at the pass's base printed `7`, the spec's pinned figure (PINNED 2026-12-19).
- AC2 — `comm -3` of the 21 sorted key literals of the `renderHarnessPrompt('harness.drift-audit-state.` calls outside the region with the template's 21 `## harness.drift-audit-state.` headings printed nothing, and `grep -cP` for an `agent(` handed a literal printed `0` (PINNED 2026-12-19). Liveness: the same `comm -3` with one key no section holds added printed that key (PINNED 2026-12-19).
- AC3 — `render_playbook.py --check-render --scope messages` exited 0, 8 files checked, 0 drifted, in 3.39 s (PINNED 2026-12-19); with the `verify-batch.p1` row's text changed in `tools/workflows/instructions.toml` it exited 1 naming `tools/workflows/drift-audit-state.template.js`, and with the row restored it exited 0 (PINNED 2026-12-19).
- AC4 — `check_statement`, `check_unit_row` and `check_one_fact`, imported from `tools/playbook/instruction_units.py` by a scratch probe, graded the tree's 598 units with 0 reds each, in 57.61 s wall (PINNED 2026-12-19). The criterion's two commands, `instruction_units.py schema one-fact` and `grammar`, are gate legs the role guard refuses a builder, so they are owed to the close.
- Rationale apart — `check_rationale_apart`, imported from `tools/playbook/writing_practice.py` over `read_populations('.')`, printed 0 reds, 0 under `unit.harness.drift-audit-state.` (PINNED 2026-12-19); liveness: the same check over `verify-batch.p1` with a build record path appended printed 1 red (PINNED 2026-12-19).
- AC5 — `node prompt-trace.js` (scratch, recording stub agents returning one finding per lens and a verdict per id) evaluated `git show 2513c881:tools/workflows/drift-audit-state.js`, byte-equal to the pass's base render, and the pass's render, once with every optional argument supplied and the lenses `charter-drift` and `work-state` selected, and once with none: 16 prompts, 0.09 s a run (PINNED 2026-12-19). With R4's code-span backticks stripped from both traces, `diff` printed 0 lines the base holds and the pass lost and 231 added lines, every one a value line R3 adds (PINNED 2026-12-19). Unit 969's classifier read 4 of those as unclassed, the closing `]` of the synthesis's two JSON copies (PINNED 2026-12-19); they are value lines, read by the stripped `diff`. Both runs returned the same object at base and pass.
- AC6 — `node tools/workflows/check-workflow-syntax.js tools/workflows/drift-audit-state.js` exited 0, `1 workflow script(s) parsed clean`, and the `deriveLiveness` and `renderLivenessNote` blocks of the pass's render each equal the base's under `diff` (PINNED 2026-12-19).

## R4's code spans, each unit's spanned word

15 units took F3's code span (PINNED 2026-12-19), 13 untyped and 2 whose definition term another unit holds: `HEURISTIC` find-leads.p1; `ALREADY` find-known.p1 (the shared term); `b` find-rules.p2; `none` measured-none.p1 (the shared term); `supplied` leads-none.p1; `Then` lens-map-truth.p2; `COST` lens-memory-rot.p3; `generated` lens-charter-drift-source.p1; `hand` lens-charter-drift-rest.p1; `a` lens-charter-drift-rest.p2; `The` lens-work-state.p2; `Is` lens-work-state.p3; `ALREADY` verify-known.p1; `BATCH` verify-batch.p1; `returned` synthesis.p5.

## R4's cuts

None: no fixed line of the three texts is over the 598-byte cap (PINNED 2026-12-19).

## Folds and readings

- The sections: `find`, `find-leads`, `find-known` and `find-rules` hold `#COMMON`, the find text's head; `measured-none`, `leads-none` and `known-none` its three `||` fallbacks; `lens-map-truth`, `lens-memory-rot`, `lens-charter-drift`, `lens-work-state` and `lens-record-gate-integrity` the five briefs, with `lens-charter-drift-manifest`, `lens-charter-drift-source` and `lens-charter-drift-rest` the rest of the charter-drift brief; `verify`, `verify-known` and `verify-batch` the verify text, `verify-leads-none` and `verify-known-none` its fallbacks; and `synthesis` the synthesis text (DERIVED).
- The four `(none supplied)` fallbacks are four sections holding one text, so they share one unit, `leads-none.p1`, its `scope` naming all four (R4). Its span sits on `supplied`, not `none`, because drift-audit-code's `verify-known-none.p1` already holds that text with `none` spanned, and `#check_one_fact` reds two units of one text.
- Each `#ALL_LENSES` row keeps its `slug` and `label` and takes its brief as a `renderHarnessPrompt` result, and `#LENSES` still selects rows by the caller's `lenses`. The lens brief is `find-rules`'s trailing `brief` slot, so each finder's text is one `renderHarnessPrompt('harness.drift-audit-state.find', ...)` result.
- The synthesis's precision stays composed in code, `precision === null ? 'n/a' : precision.toFixed(2)`, as the Verify log line composes it, and reaches the section as the `precision` slot.
- `COMMON` is deleted and no code identifier is minted: the find call fills its slots in place.

## Deviation — the head is four sections and the verify text three, where S2 names the head one section

- **Departs from:** TOOL-dWellOiledMachine-971@rev-4 [§2 S2]
- **Hand-off:** spec-to-code
- **Before:** S2: "the shared head is its own section, each lens's brief another".
- **After:** The head is the chain `find` → `find-leads` → `find-known` → `find-rules`, each later one passed in as the `rest` slot, and the verify text is `verify` → `verify-known` → `verify-batch`.
- **Cause:** builder discovery
- **Reason:** Unit 968's R3 makes a value carried as whole lines its slot line alone at its place, and fixed text on both sides of one is two sections. `#COMMON` carries `measured`, `heuristics` and `byDesign` as whole lines between fixed text, and the verify text carries `heuristics` and `byDesign` the same way, so R3 splits them there.
- **Evidence:** AC2's `comm -3` holds the 21 sections and calls equal, and AC5's stripped `diff` shows no base line lost (PINNED 2026-12-19).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-971, recorded in this ledger

## Deviation — the charter-drift brief is four sections, where S2 names each lens's brief one section

- **Departs from:** TOOL-dWellOiledMachine-971@rev-4 [§2 S2]
- **Hand-off:** spec-to-code
- **Before:** S2: "each lens's brief another" section, and §4 "This script's texts" names no variant inside a brief.
- **After:** `lens-charter-drift` holds the brief up to its source line and takes the rest as its `rest` slot. That slot is `lens-charter-drift-manifest` where the caller supplies `gateManifest`, or `lens-charter-drift-source` where it does not. Each holds the whole source line and takes `lens-charter-drift-rest`, the brief's remaining lines, as its own `rest` slot.
- **Cause:** builder discovery
- **Reason:** The brief's source line carries a ternary on `gateManifest` whose taken branch holds a value inside the line. Unit 968's R9 gives each branch a section holding the whole host line. R3 then splits the brief at that line, since fixed text stands on both sides of it. The empty branch's section is the host line without the clause: its fixed text is prose, which R6 keeps out of code.
- **Evidence:** The AC5 `all` trace's charter-drift prompt holds the line `generated or authoritative source — start with` the manifest, and the `none` trace's the line without it, each otherwise equal to the base but for R4's spans and R3's value lines (PINNED 2026-12-19).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-971, recorded in this ledger

## Deviation — the synthesis carries its two JSON values twice, where §5 prices one line per in-line value

- **Departs from:** TOOL-dWellOiledMachine-971@rev-4 [§5 perf / scale]
- **Hand-off:** spec-to-code
- **Before:** §5: "each prompt grows as unit 968 §5 states", one line per in-line value.
- **After:** The lens writeups and the judged findings, each `JSON.stringify(..., null, 1)` opening inside its `lens writeups: ` or `judged findings: ` line, render once in place and once more as R3's value lines at the section's end, so the synthesis prompt carries both JSON blocks twice.
- **Cause:** builder discovery
- **Reason:** R3 makes a value inside a line `{name}` at its place and renders its slot line once more. These two values are multi-line, so that one value line is the whole block, and no section shape keeps the label lines in the region and renders the block once.
- **Evidence:** The AC5 trace's synthesis prompts end on both JSON blocks after the scalar value lines, and the `none` and `all` runs differ from the base only by value lines (PINNED 2026-12-19).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-971, recorded in this ledger

Owed to the main loop at the close: the gate legs §7 names, the workflow script syntax, verifier fan-out, drift-audit selftest and instruction legs among them. §7 declares no `New arm:` line, and this pass added none and edited no suite.
