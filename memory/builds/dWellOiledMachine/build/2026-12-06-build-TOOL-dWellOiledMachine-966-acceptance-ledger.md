# TOOL-dWellOiledMachine-966 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-966
**Caused-by:** TOOL-dWellOiledMachine-966

The builder ran no merge bar, no self-test suite and no gate leg in this pass, except the naming lexicon, which
printed `lexicon OK`. The criteria were observed on 2026-12-06 at base `b21464269`, over the pass's working tree.
The evidence is probes of `tools/unattended/gate-guard.js`, `tools/unattended/stop-guard.js` and
`tools/unattended/mail-notice.js`, plus the commands each criterion names. The arms re-pointed and added in
`tools/unattended/gate-guard.test.sh`, `tools/unattended/stop-guard.test.sh` and `tools/unattended/unattended.test.sh`
were written but not run. Their needles were checked by scratch scripts over the hooks' rendered texts, and the new
arms' needles were also checked against the HEAD deny composed in code, which they refuse.

Owed to the main loop at the close:
- each new arm's RED-first observation
- the suites' floors
- the legs section 7 lists
- the instruction-grammar leg, which a role agent may not run; a `check_statement` probe over the kit's units
  stood in for it, and printed no red for any of its 14 rows (PINNED 2026-12-06)

**Evidences:** TOOL-dWellOiledMachine-966
- AC1 — the spec's `git grep` over the three sources, comment lines filtered, printed nothing (exit 1). Liveness:
  the same grep at `HEAD` printed 6 lines (PINNED 2026-12-06).
- AC2 — a `node -e` probe read 9 key literals of `renderRefusal(` and `renderMessage(` from the three sources (PINNED
  2026-12-06):
  - Every literal was a key of `tools/unattended/messages.json`, and none was missing.
  - `gate-shapes`, `run-open` and `landing-unstamped` were each spelled by a refusal call.
- AC3 — `python tools/playbook/render_playbook.py --check-render --scope messages` reported 0 drifted (exit 0), and
  `python tools/playbook/instruction_units.py schema` printed 0 red (exit 0).
- AC4 — a `node -e` probe:
  - The spec's `renderBlock('landing-unstamped', 'tFix', 'BUILDING', 'FINISHED-UNSTAMPED', 1, 3,
    'tools/unattended', true)` printed the table's text with the lines `tFix`, `block 1/3` and
    `bash tools/unattended/unattended.sh --landed tFix`. The continuation section followed, and the text ended
    `rule — landing-unstamped`.
  - `renderDeny` over one planted `GATE_FULL=1` hit ended `rule — gate-shapes`.
  - A scratchpad copy of the kit held no `messages.json`. There, both calls returned
    `message <key> unavailable (no messages.json)` and kept their rule line.
- The mail notice — `mail-notice.js` run over a scratch fixture repository printed one `additionalContext`. It held
  the `hooks.mail-notice.unread` text, then the lines `2`, `tFix`, the two ids and the age.
