# TOOL-dWellOiledMachine-973 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-973
**Caused-by:** TOOL-dWellOiledMachine-973

This pass ran no merge bar and no self-test suite; the one gate it ran is the naming lexicon (`lexicon.py --check`, OK in 17.10 s, and `lexicon.py --tags` over the 7 new unit tags and 8 message keys, 15 graded, 0 refused, PINNED 2026-12-19).
The pass started from base `e07c7a4f5`. It moves orient-counterfactual's one kickoff prompt, and every branch it chooses, into 8 `harness.orient-counterfactual.<name>` sections (PINNED 2026-12-19) of `tools/playbook/templates/harness-prompt.template.md`.
Their fixed text is 7 new rows of `tools/workflows/instructions.toml`, 5 constraint and 2 definition, 4 `line` and 3 `block`, the longest 525 bytes, and 2 rows each scoped to two sections (PINNED 2026-12-19).
The region is rendered into `tools/workflows/orient-counterfactual.js` itself by `render_playbook.py --render-scope messages`, since the script has no `.template.js`, never by hand.
The rows came from unit 972's scratch generator pointed at this script, over a section list cut from the base script's own prompt, evaluated with each value a `{slot}` sentinel, so no prompt line was retyped (DERIVED). The script is byte-identical at `2513c881` and at the pass's base, so AC5's base is the spec's own. `$SCRATCH` was a directory under the session scratchpad; every command ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-973
- AC1 — `grep -cF` over the script with the region deleted by the criterion's `sed` printed `0` (PINNED 2026-12-19). Liveness: the same command over the script at the pass's base printed `8`, the spec's pinned figure (PINNED 2026-12-19).
- AC2 — `comm -3` of the 8 sorted key literals of the `renderHarnessPrompt('harness.orient-counterfactual.` calls outside the region with the template's 8 `## harness.orient-counterfactual.` headings printed nothing, and `grep -cP` for an `agent(` handed a literal printed `0` (PINNED 2026-12-19). Liveness: the same `comm -3` with one key no section holds added printed that key, and the `grep -cP` printed `1` before the header comment's fold below (PINNED 2026-12-19).
- AC3 — `render_playbook.py --check-render --scope messages` exited 0, 10 files checked, 0 drifted (PINNED 2026-12-19); with the `recall-out.p1` row's `card` changed to `CARD` it exited 1 naming `tools/workflows/orient-counterfactual.js`, and with the row restored it exited 0 (PINNED 2026-12-19).
- AC4 — `check_statement`, `check_unit_row` and `check_one_fact`, imported from `tools/playbook/instruction_units.py` by a scratch probe, graded the tree's 630 units with 0 reds each, in 56.58 s wall (PINNED 2026-12-19). Liveness: a second row holding `recall-in.p1`'s text, scoped to `reuse-in` alone, made `check_one_fact` print 2 reds, and `engine-none.p1` with its code spans stripped made `check_statement` print 1 red (PINNED 2026-12-19). The criterion's two commands, `instruction_units.py schema one-fact` and `grammar`, are gate legs the role guard refuses a builder, so they are owed to the close.
- Rationale apart — `check_rationale_apart`, imported from `tools/playbook/writing_practice.py` over `read_populations('.')`, printed 0 reds, 0 under `unit.harness.orient-counterfactual.` (PINNED 2026-12-19); liveness: the same check over `kickoff.p1` with a build record path appended printed 1 red (PINNED 2026-12-19).
- AC5 — `node prompt-trace.js` (scratch, stub agents returning a spawned run) evaluated the base's script, read by `git show` at `2513c881`, and the pass's script over the eight arms of `engine` given or not and each probe IN or OUT, plus one Explore arm whose first run refuses a step so the default-type fallback spawns: 19 prompts each (PINNED 2026-12-19). Unit 969's classifier printed `bad 0`, 125 value lines, no cut and no code span (PINNED 2026-12-19). A stricter read removed each R3 value line at its exact place, the engine path after the engine line and the recall clause, reuse clause, run number, repository and task after the return line, and found every pass prompt byte-equal to its base prompt, `bad 0` of 19; every return is byte-equal (PINNED 2026-12-19). Liveness: the pass trace with the engine path's line reworded printed `bad 11` under the strict read (PINNED 2026-12-19). A task carrying `{repo}` renders it verbatim, so the fill reads the task once.
- AC6 — `node tools/workflows/check-workflow-syntax.js tools/workflows/orient-counterfactual.js` exited 0, `1 workflow script(s) parsed clean` (PINNED 2026-12-19).

## R4's code spans, each unit's spanned word

No unit took F3's code span (PINNED 2026-12-19): five units hold a value by a digit or a code span, and the two probe clauses open in the definition shape, `IN — ` and `OUT — `, whose terms no other unit defines.

## R4's cuts

No line was cut: the longest fixed line, the return line, measures 525 bytes, under the 598-byte cap (PINNED 2026-12-19).

## Folds and readings

- The sections: `kickoff`, the run, timing and task lines; `engine-path` and `engine-none`, the engine line; `kickoff-probes`, the probe-set, rules and return lines; and `recall-in`, `recall-out`, `reuse-in` and `reuse-out`, the probe-set line's clauses (DERIVED).
- The engine line's path branch holds a value, so R9 gives each branch its whole host line, the no-engine branch included since its line is prose, and the rendered line is `kickoff`'s whole-line `engine-line` slot. Fixed text stands on both sides of it, so the probe-set, rules and return lines are the later section `kickoff-probes`, passed in as the `rest` slot (R3).
- The probe clauses hold no value, so each is an in-line slot of `kickoff-probes` (R2) and renders once more at that section's end (R3). The recall and reuse clauses hold one text each way, so `recall-in.p1` serves `reuse-in` and `recall-out.p1` serves `reuse-out` (R4).
- The run number, the repository and the task are in-line values of `kickoff`, each rendered once more after `rest` (R3). The task's line keeps its two-space indent as fixed text of `kickoff.p1`.
- A section a blank line opens carries that line itself, and each composed fragment joins the next on one line break, as in unit 972.
- No code identifier is minted: the region's `PROMPTS`, `renderSlots` and `renderHarnessPrompt` are spec 21's renderer's, and `memory/map/generated/symbols.json` is re-rendered by `gen_map.py --write`, staging only that render.

## Deviation — eight sections, where §4 counts the kickoff section and six branch sections

- **Departs from:** TOOL-dWellOiledMachine-973@rev-4 [§4 This script's text]
- **Hand-off:** spec-to-code
- **Before:** "the script carries the kickoff section and six branch sections".
- **After:** The script carries 8 sections: `kickoff`, its later part `kickoff-probes`, and the six branch sections.
- **Cause:** builder discovery
- **Reason:** S1 builds under unit 968's R9 and R3. The engine line's path branch holds a value inside its line, so R9 makes each engine branch render its whole host line, and that line reaches `kickoff` as a whole-line slot. R3 holds a section's fixed text in one run, so fixed text on both sides of a whole-line slot is two sections, the later passed in as a later slot. Unit 971 split its head and verify texts the same way.
- **Evidence:** AC2's `comm -3` over the 8 call keys and the 8 headings prints nothing, and AC5's strict read finds every prompt byte-equal to the base's but for R3's value lines (PINNED 2026-12-19).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-973, recorded in this ledger

## Deviation — the header comment's `await agent(` loses its backtick to AC2's literal grep

- **Departs from:** TOOL-dWellOiledMachine-973@rev-4 [§6 AC2]
- **Hand-off:** spec-to-code
- **Before:** AC2's `grep -cP "agent\(\s*[\x22\x27\x60]"` prints `0` once no `agent(` call is handed a literal.
- **After:** The header comment's `` `await agent(` `` reads `` `await agent(...)` ``, so the grep counts calls alone and prints `0`.
- **Cause:** builder discovery
- **Reason:** The grep matched the comment's closing backtick, not a call: it printed `1` at the base and after the call sites moved. The comment names the one loop shape the fan-out gate admits and keeps that meaning; the marker and the run literal §3 keeps are untouched.
- **Evidence:** `grep -nP` printed line 10 of the script, the comment, before the fold and nothing after it (PINNED 2026-12-19).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-973, recorded in this ledger

Owed to the main loop at the close: the gate legs §7 names, workflow script syntax, policy fixtures, recall floor and the instruction legs among them, including AC4's `instruction_units.py schema one-fact` and `grammar`. §7 declares no `New arm:` line, so no RED-first observation is owed by this unit.
