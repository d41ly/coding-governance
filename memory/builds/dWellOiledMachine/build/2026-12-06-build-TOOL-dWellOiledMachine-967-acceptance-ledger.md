# TOOL-dWellOiledMachine-967 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-967
**Caused-by:** TOOL-dWellOiledMachine-967

The builder ran no merge bar, no self-test suite and no gate leg in this pass, except the naming lexicon, which
printed `lexicon OK`. The criteria were observed on 2026-12-07 at base `5d2244781`, over the pass's working tree.
The evidence is probes of `tools/workflows/spec-audit-optin.js`, plus the commands each criterion names. The arms
re-pointed and added in `tools/workflows/spec-audit-optin.test.sh` were written but not run; `bash -n` parsed the
suite, and the AC4 arm's byte comparison was run by hand over the repository's own pack, where it held.

Owed to the main loop at the close:
- each new `DW967` arm's RED-first observation
- the suite's floor, raised from 125 to 128 by hand (PINNED 2026-12-07)
- the legs section 7 lists
- the `instruction_units.py schema` half of AC3, which a role agent may not run. A probe of `check_unit_row`,
  `check_statement` and `check_one_fact` over the kit's units stood in for it. It printed no red for any of the
  19 rows (PINNED 2026-12-07).

**Evidences:** TOOL-dWellOiledMachine-967
- AC1 — the spec's `sed | grep | grep -v` printed nothing (exit 1). Inside the dropped `loadMessages` block the
  three patterns match 1 line (PINNED 2026-12-07). Liveness: the same pipeline over `HEAD` printed 4 lines
  (PINNED 2026-12-07).
- AC2 — a `node -e` probe read 17 key literals of `renderRefusal('` and `renderMessage('` (PINNED 2026-12-07):
  - Every literal was a key of `tools/workflows/messages.json`, and none was missing.
  - No key of the table went unnamed.
  - `optin-undeclared` and `reader-unloaded` were each spelled by a refusal call.
- AC3 — `python tools/playbook/render_playbook.py --check-render --scope messages` reported 4 files checked (PINNED 2026-12-07) and 0
  drifted (exit 0). The schema half is owed, as above.
- AC4 — a `node -e` call of `checkSpecAuditDeclared` with `repo: 7` returned the table's text for
  `hooks.spec-audit-optin.optin-undeclared.repo`. It opened `BLOCKED by agent-cap:`, carried the opt-in explanation
  (`is OPT-IN (TOOL-aBlindedTrial-6)`), and ended `rule — optin-undeclared`.
- AC5 — `node` ran the pack in scratchpad copies of the kit:
  - With no `messages.json`, the AC4 call returned
    `message hooks.spec-audit-optin.optin-undeclared.repo unavailable (no messages.json)` and ended
    `rule — optin-undeclared`.
  - With no hooks kit, `#main` over a spec-audit payload exited 2. It printed the stand-in naming
    `hooks.spec-audit-optin.reader-unloaded` and ended `rule — reader-unloaded`.
  - With a stub `scratch-guard.js` beside `render-message.js`, it exited 2 with the table's text and the load error
    in its slot.
- AC6 — the spec's `diff` of the two `loadMessages` blocks printed nothing (exit 0).
