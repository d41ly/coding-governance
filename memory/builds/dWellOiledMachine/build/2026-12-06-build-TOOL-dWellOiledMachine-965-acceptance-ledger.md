# TOOL-dWellOiledMachine-965 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-965
**Caused-by:** TOOL-dWellOiledMachine-965

The builder ran no merge bar, no self-test suite and no gate leg in this pass, except the naming lexicon. Its
`--offenders` listing names no identifier this pass added. The criteria were observed on 2026-12-06 at base
`c742d83fb`, over the pass's working tree. The evidence is probes of `tools/roles/spawn-guard.js` and
`tools/roles/handoff.py`, plus the commands each criterion names. The arms re-pointed in
`tools/roles/spawn-guard.test.sh` and `tools/roles/adopt-roles.test.sh` were written but not run.

Owed to the main loop at the close:
- each new arm's RED-first observation
- the suites' floors
- the legs section 7 lists
- the instruction-grammar leg, which a role agent may not run; a `check_statement` probe over the appended rows
  stood in for it

**Evidences:** TOOL-dWellOiledMachine-965
- AC1 — the spec's `grep -nE "BLOCKED by|rule — [a-z]|refused this reply"` over `tools/roles/spawn-guard.js` and
  `tools/roles/handoff.py` printed nothing (grep exit 1). Liveness: read whole, the copy's block matched 1 line and
  the twin's matched 2 (PINNED 2026-12-06).
- AC2 — a `node -e` probe read 87 key literals (PINNED 2026-12-06) from the two sources:
  - Every literal was a key of `tools/roles/messages.json`, and none was missing.
  - Each of the seven rules of section 4 was spelled by at least one refusal call.
- AC3 — `python tools/playbook/render_playbook.py --check-render --scope messages` reported 0 drifted, and
  `python tools/playbook/instruction_units.py schema` printed 0 red.
- AC4 — a node probe of `tools/roles/spawn-guard.js` and a `python -c` call of `handoff.run_return_check`, over a
  scratch fixture repository holding a role index:
  - An `Agent` payload with no handoff marker exited 2. Its stderr opened `BLOCKED by spawn-guard:` and ended
    `rule — role-handoff`.
  - `handoff.run_return_check` with a reply that misses its template printed a block whose `reason` ended
    `rule — return-shape`.
- AC5 — the AC4 `Agent` probe was run against a scratch copy:
  - With `messages.json` absent, it exited 2, named
    `message hooks.spawn-guard.role-handoff.marker-count unavailable`, and ended `rule — role-handoff`.
  - With the hooks kit absent, it exited 2, named `render-message.js not loaded`, and ended `rule — guard-load`.
- AC6 — the spec's `diff` of the two `loadMessages` functions printed nothing (exit 0).
