# TOOL-dWellOiledMachine-975 deviation 1618 — TOOL-dWellOiledMachine-975 added to the roster

**Serves:** deviation TOOL-dWellOiledMachine-975

- **Departs from:** dWellOiledMachine [roster]
- **Hand-off:** design-to-spec
- **Before:** the roster as the build's rescope rows before 2026-12-13T12:06:26Z left it, without `TOOL-dWellOiledMachine-975`.
- **After:** the roster also carries `TOOL-dWellOiledMachine-975`, whose spec is titled: TOOL-dWellOiledMachine-975 — the roles kit's two read verbs: `handoff.py stage-rows <harness>` and `handoff.py agents --run <run-id> --json`.
- **Cause:** builder discovery
- **Reason:** the rescope row gives it: adopted discovery (`doc.build-method#m10-if-the-run-is-unattended`): units 7, 30, 43 and 54 read two roles-kit verbs asked of dBoundRoles and never built, handoff.py stage-rows <harness> (TOOL-dBoundRoles-112) and handoff.py agents --json (unit 30 F3); both are thin CLIs over roles_lib.derive_stage_rows and handoff.load_run_journal, so this build builds them ahead of unit 7
- **Evidence:** the rescope add row of `TOOL-dWellOiledMachine-975` in `memory/builds/dWellOiledMachine/RUN.md`, and its spec `memory/builds/dWellOiledMachine/spec/2026-12-13-spec-TOOL-dWellOiledMachine-975.md`.
- **Risk:** additive
- **Approver:** author, the run's main loop, which wrote the rescope row, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** new unit TOOL-dWellOiledMachine-975
- **Caused-by:** TOOL-dWellOiledMachine-62
