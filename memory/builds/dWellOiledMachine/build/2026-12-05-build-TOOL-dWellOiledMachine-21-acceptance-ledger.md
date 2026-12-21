# TOOL-dWellOiledMachine-21 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-21
**Caused-by:** TOOL-dWellOiledMachine-21

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon, which read
no offender in a changed file. The criteria were observed on 2026-12-06 at base `d576303df` with this
pass's change applied, by the unit's own commands over the tree, over scratch tables and kit copies under
the run's scratchpad, and over one fixture repository under `%TEMP%` (`dw21fx`). The section 7 `New arm:`
lines were written, not run: their RED-first observations, the suites they sit in and the legs section 7
lists are owed to the main loop at the close. The render gate with no scope is a leg the role hook
refuses, so its half of AC4 is owed too.

**Evidences:** TOOL-dWellOiledMachine-21
- AC1 — `## <key>` — `grep -v "^<!-- \(units\|slot\): "` over `hook-message.template.md` printed only
  its three `## <key>` headings and blank lines, and over the empty harness-prompt template nothing.
- AC2 — `message.<key>` — a python probe of `tag_index.extract_message` over the hook-message template
  returned one `message.<key>` tag row per section, three, each at its heading, and none for the empty
  harness template; `derive_tag_fault` passed each member and each unit tag. The namespace join over a
  planted dangling `scope` is owed to the close's tag check.
- AC3 — `enforced-by` — a python probe running `check_unit_row` and `check_statement`, the rules
  `python instruction_units.py schema` and its grammar verb apply, over `tools/unattended/instructions.toml`
  read 6 rows (PINNED 2026-12-06), no schema red, no grammar red and no one-fact red; a copy of a row with 601 bytes (PINNED 2026-12-06) of text
  red `over its budget's 600 bytes` under `block`, and a `constraint` with no `enforced-by` red `names no
  enforcer`.
- AC4 — `--check-render --scope messages` — `python render_playbook.py --render-scope messages` wrote
  `tools/unattended/messages.json`, and a second run wrote 0 of 1; the check exited 0, and with one unit's
  text edited exited 1 naming `DRIFT tools/unattended/messages.json`, 0 again once restored. Over the
  fixture, a `reader.every` unit and an overlay unit scoped to the section's member appear in no table.
  `--check-render` with no scope is owed.
- AC5 — `rule — run-lease` — a kit copy of `gate-guard.js` fed an `AskUserQuestion` payload under a
  planted lease whose stub liveness read `FINISHED-UNSTAMPED` exited 2, opening `BLOCKED by gate-guard:`,
  holding `fxFix`, `LANDING`, `FINISHED-UNSTAMPED`, `memory/builds/fxFix/RUN.md` and
  `unattended.sh --landed fxFix` a line each, ending `rule — run-lease`; with `messages.json` removed it
  exited 2 naming `message hooks.gate-guard.run-lease.landed unavailable (no messages.json)`, and with
  `render-message.js` removed `render-message.js not loaded`, each ending `rule — run-lease`. `diff` of the
  two `sed -n '/^\/\/ >>> resolveKitDir$/,/^\/\/ <<< resolveKitDir$/p'` blocks printed nothing.
- AC6 — `harness.fixture.run` — `render_playbook.py --render-scope messages --target <fx>` wrote the
  fixture script's region with `PROMPTS`, the fill block and `renderHarnessPrompt`, and a second render
  wrote 0 of 2; `node check-workflow-syntax.js` over it exited 0; a node probe of the region filled
  `{unit}` with `TOOL-x-1 {unit}`, kept `{path, summary}` and `{{prefix}}`, and without `unit` threw
  `harness prompt harness.fixture.run: slot unit has no value`. A unit edit made the scoped check exit 1
  naming the script.
- AC7 — `renderRefusal('hooks.gate-guard.run-lease.` — `sed -n '/^function renderAskDeny/,/^}/p'` over
  `gate-guard.js` held three such calls and no `BLOCKED by`, `rule — ` or `liveness` literal.
- AC8 — `renderRefusal` — the two patterns `check_packs` spells, read from `check-wiring.sh` and run over
  the sources, found `gate-shapes` as a rule line and `run-lease` three times as a call key in
  `gate-guard.js`, `stray-call` in a `renderRefusal('hooks.scratch-guard.stray-call.site'` sample, and
  nothing in a `renderMessage` call or either definition. The packs arm over a fixture is owed to the
  `tools/check-wiring.test.sh` arm.
- AC9 — `grep -n "gov:harness-prompts\|renderRefusal\|renderMessage" runtime.md` — `help/runtime.md`
  matched each of the three.
- AC10 — `handoff.render_refusal` — a node probe over a scratch `messages.json`, key `hooks.fx.rule-x`,
  printed `renderMessage` filling `{who}` once with `a{who}`, `{path, summary}` and `{{prefix}}` verbatim
  and no rule line, `renderRefusal` the same ending `rule — rule-x`, and without `who` each fallback
  naming `slot who has no value`; `python -c` calling `handoff.render_refusal` printed the same bytes as
  `renderRefusal` in all three cases, a missing table included.
