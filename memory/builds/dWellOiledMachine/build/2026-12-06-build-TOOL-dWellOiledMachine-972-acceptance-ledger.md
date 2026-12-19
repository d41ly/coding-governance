# TOOL-dWellOiledMachine-972 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-972
**Caused-by:** TOOL-dWellOiledMachine-972

This pass ran no merge bar and no self-test suite; the one gate it ran is the naming lexicon (`lexicon.py --check`, OK in 17.23 s, and `lexicon.py --tags` over the 25 new unit tags and 18 message keys, 43 graded, 0 refused, PINNED 2026-12-19).
The pass started from base `9e747bef7`. It moves unattended-unit's one builder prompt, and every fragment it composes, into 18 `harness.unattended-unit.<name>` sections (PINNED 2026-12-19) of `tools/playbook/templates/harness-prompt.template.md`.
Their fixed text is 25 new rows of `tools/workflows/instructions.toml`, 23 constraint and 2 definition, 8 `line` and 17 `block`, the longest 585 bytes (PINNED 2026-12-19), and the `role-stamp` section selects unattended-build's `role-stamp.p1`, whose `scope` gains its key.
The region is rendered into `tools/workflows/unattended-unit.js` itself by `render_playbook.py --render-scope messages`, since the script has no `.template.js`, never by hand.
The rows came from unit 971's scratch generator pointed at this script, over a section list cut from the base script's own prompt, evaluated with each value a `{slot}` sentinel, so no prompt line was retyped (DERIVED). `$SCRATCH` was a directory under the session scratchpad; every command ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-972
- AC1 — `grep -cF` over the script with the region deleted by the criterion's `sed` printed `0` (PINNED 2026-12-19). Liveness: the same command over `git show HEAD:tools/workflows/unattended-unit.js` at the pass's base printed `8`, the spec's pinned figure (PINNED 2026-12-19).
- AC2 — `comm -3` of the 18 sorted key literals of the `renderHarnessPrompt('harness.unattended-unit.` calls outside the region with the template's 18 `## harness.unattended-unit.` headings printed nothing, and `grep -cP` for an `agent(` handed a literal printed `0` (PINNED 2026-12-19). Liveness: the same `comm -3` with one key no section holds added printed that key (PINNED 2026-12-19).
- AC3 — `render_playbook.py --check-render --scope messages` exited 0, 9 files checked, 0 drifted, in 3.39 s (PINNED 2026-12-19); with the `close-untyped.p1` row's `reason.` changed to `REASON.` it exited 1 naming `tools/workflows/unattended-unit.js`, and with the row restored it exited 0 (PINNED 2026-12-19).
- AC4 — `check_statement`, `check_unit_row` and `check_one_fact`, imported from `tools/playbook/instruction_units.py` by a scratch probe, graded the tree's 623 units with 0 reds each, in 57.6 s wall (PINNED 2026-12-19). The criterion's two commands, `instruction_units.py schema one-fact` and `grammar`, are gate legs the role guard refuses a builder, so they are owed to the close.
- Rationale apart — `check_rationale_apart`, imported from `tools/playbook/writing_practice.py` over `read_populations('.')`, printed 0 reds, 0 under `unit.harness.unattended-unit.` (PINNED 2026-12-19); liveness: the same check over `orders.p1` with a build record path appended printed 1 red (PINNED 2026-12-19).
- AC5 — `node prompt-trace.js` (scratch, the suite's `run_wf` evaluation with a recording stub agent) evaluated the pass's base script and the pass's script over 26 argument sets, attended and unattended, untyped, untyped with `facts` and typed, each with and without `passBase` and `prebuild`, and two runs with a ground ending on a line break and fenced fact texts; 0.07 s a run (PINNED 2026-12-19). Unit 969's classifier, reading each line with its trailing spaces aside, printed `bad 0`: 270 value lines, 54 base lines rebuilt from R4's cuts, 78 lines differing by R4's code spans, and 9 lines losing a trailing space (PINNED 2026-12-19). A stricter read, each line equal to a slot value of its set dropped and the backticks stripped, found both prompts' words equal in order in all 26 (PINNED 2026-12-19). Every `<!-- gov:fact` line is byte-equal at base and pass, 34 lines (PINNED 2026-12-19), and every return is byte-equal.
- AC6 — `node tools/workflows/check-workflow-syntax.js tools/workflows/unattended-unit.js` exited 0, `1 workflow script(s) parsed clean` (PINNED 2026-12-19).
- S5 — a scan of the suite's literal `has` and `hasnt_` needles against the base's and the pass's flattened prompts found 4 the base held and the pass did not, each re-pointed; after the edit every needle reads the pass's prompts as it read the base's, and `bash -n` parses the suite (PINNED 2026-12-19). The TP1 T2 cut, re-pointed, leaves the attended prompt equal to the default one over the pass's trace. A probe of the DBR92 shape, `readWorkOrderAllowance` over the typed child's prompt, read `none` over fenced texts and `entries handed/` over unfenced ones, at base and pass alike (PINNED 2026-12-19).

## R4's code spans, each unit's spanned word

7 new units took F3's code span (PINNED 2026-12-19), each untyped: `Build` docs-typed.p1; `Build` docs-untyped.p1; `Build` docs-paths.p1; `input` handed.p1; `input` handed-spec.p1; `The` craft-typed.p1; `IN` close-typed.p1. The shared `role-stamp.p1` keeps unattended-build's `This`.

## R4's cuts

4 lines were cut, each at sentence boundaries (PINNED 2026-12-19): the worktree paragraph, 396/395 bytes; the documents line handed by path, 479/131; the recorded steps' first line, 523/573; and the no-gate paragraph, 497/478.

## Folds and readings

- The sections: `build`, the prompt, holds the `base` order between its `head` and `rest` slots; `role-stamp`; `worktree`; `docs-typed`, `docs-untyped` and `docs-paths`, the documents line; `handed` and `handed-spec`, the two handed blocks; `craft-typed` and `craft-untyped`; `steps-attended`, `steps-own` and `steps-recorded`, the driver steps; `prebuild-attended` and `prebuild-declared`; `orders`, the no-gate, bound, commit and checklist lines; and `close-typed` and `close-untyped`, the commit line's branch (DERIVED).
- The documents line holds value-bearing branches, so R9 gives each reachable combination of the builder and `facts` its whole host line, three of four, since a typed call without `facts` throws. Where the documents are handed by path the untyped craft stands on that line, so `docs-paths` holds it as fixed text; elsewhere it is its own line, `craft-untyped`.
- The commit line's branch holds no value, so it is the `close` in-line slot of `orders` (R2), and its text renders once more at the section's end (R3).
- The handed brief text stands between fixed lines, so `handed-spec` is `handed`'s later `rest` slot (R3). The fact keys and classes render once more after the spec block. Each fact line keeps its bytes; F3's span lands on the heading word `input`.
- `role-stamp` holds the text unattended-build's `role-stamp.p1` holds byte for byte, so that one unit serves both sections (R4).
- The parent's ground is a value, joined to the stamp in code as the base joined it, so a ground ending on a line break keeps the stamp on a line of its own and the suite's ground keeps it on the ground's line. A section a blank line opens carries that line itself (R12), and each composed fragment joins the next on one line break.
- No code identifier is minted: the region's `PROMPTS`, `renderSlots` and `renderHarnessPrompt` are spec 21's renderer's, and `memory/map/generated/symbols.json` is re-rendered by `gen_map.py --write`.

## Deviation — AC5 traces the pass's base, where it names `2513c881`

- **Departs from:** TOOL-dWellOiledMachine-972@rev-4 [§6 AC5]
- **Hand-off:** spec-to-code
- **Before:** AC5 evaluates "the base's script, read by `git show` at `2513c881`".
- **After:** AC5's probe evaluates `git show 9e747bef7:tools/workflows/unattended-unit.js`, this pass's base, against the pass's script.
- **Cause:** builder discovery
- **Reason:** Six commits changed `tools/workflows/unattended-unit.js` after `2513c881` (PINNED 2026-12-19), units 93 and 96 among them, which reworded the recorded driver steps. A trace from that base differs from the pass's base in lines this pass does not move, so AC5 could not attribute them. Units 968 and 969 took the same base for the same reason.
- **Evidence:** `git log --oneline 2513c881..HEAD -- tools/workflows/unattended-unit.js` lists 6 commits; the classifier over `2513c881` printed `bad 90`, every one in the recorded steps, and over the pass's base `bad 0` (PINNED 2026-12-19).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-972, recorded in this ledger

## Deviation — the role line ends on `task.`, where the base ended it on a space

- **Departs from:** TOOL-dWellOiledMachine-972@rev-4 [§2 S4]
- **Hand-off:** spec-to-code
- **Before:** S4: "each recorded prompt equals today's but for the lines and marks unit 968's R3 and R4 force".
- **After:** A typed prompt's role line ends on `task.` and not `task. `, and its value line follows.
- **Cause:** builder discovery
- **Reason:** The stamp's text is the one unattended-build's `role-stamp.p1` holds byte for byte, so R4 makes it one unit serving both sections, and that unit carries no trailing space. A unit text ending on a space would be a second unit of one fact. The space ended the line, since the stamp is followed by a blank line or the worktree paragraph's.
- **Evidence:** The AC5 classifier, reading each line with its trailing spaces aside, prints `bad 0`, and counts 9 lines that lost a trailing space, the role line of each typed set (PINNED 2026-12-19).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-972, recorded in this ledger

## Deviation — the suite's stamp needles move with F3's code span, a reach S5 does not name

- **Departs from:** TOOL-dWellOiledMachine-972@rev-4 [§2 S5]
- **Hand-off:** spec-to-code
- **Before:** S5 re-points each arm whose needle spans a value line R3 adds or a boundary R4 cuts.
- **After:** The OC4 AC4 stamp arm reads `` `This` stage runs as the gov-builder agent type ``, and the OC4 AC1 negative arm reads `stage runs as the`, a needle the span leaves standing.
- **Cause:** builder discovery
- **Reason:** The shared `role-stamp.p1` carries F3's span on `This`, so the positive needle no longer matched and the negative one would pass on nothing. Unit 969 moved the same needles of its own stamp the same way.
- **Evidence:** The needle scan printed these two arms beside the two prebuild joins, and after the edit no needle reads the pass's prompts other than it read the base's (PINNED 2026-12-19).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-972, recorded in this ledger

Owed to the main loop at the close: the gate legs §7 names, the unattended-build self-test, workflow script syntax, verifier fan-out, policy fixtures and instruction legs among them, and the RED-first observation of §7's arm: the prebuild join arms and TP1 T2's paragraph cut of `tools/workflows/unattended-build.test.sh`, each staged against a prompt whose prebuild or worktree paragraph loses a line.
