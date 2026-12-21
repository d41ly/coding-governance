# TOOL-dWellOiledMachine-982 deviation 1625 — TOOL-dWellOiledMachine-982 added to the roster

**Serves:** deviation TOOL-dWellOiledMachine-982

- **Departs from:** dWellOiledMachine [roster]
- **Hand-off:** design-to-spec
- **Before:** the roster as the build's rescope rows before 2026-12-14T04:56:55Z left it, without `TOOL-dWellOiledMachine-982`.
- **After:** the roster also carries `TOOL-dWellOiledMachine-982`, whose spec is titled: TOOL-dWellOiledMachine-982 — the roles kit's `handoff.py run-state` verb: a session's Workflow runs and their task notifications, from a byte offset.
- **Cause:** builder discovery
- **Reason:** the rescope row gives it: adopted discovery (doc.build-method#m10-if-the-run-is-unattended): unit 43 reads a session's Workflow runs and their notification status through handoff.py run-state --session <file> [--from <byte>], asked of dBoundRoles by 43 F4 and never built; it is a thin CLI over handoff.py's load_session_calls and NOTIFICATION_RE, so this build builds it ahead of unit 43, as unit 975 built stage-rows, closing TOOL-dBoundRoles-114
- **Evidence:** the rescope add row of `TOOL-dWellOiledMachine-982` in `memory/builds/dWellOiledMachine/RUN.md`, and its spec `memory/builds/dWellOiledMachine/spec/2026-12-14-spec-TOOL-dWellOiledMachine-982.md`.
- **Risk:** additive
- **Approver:** author, the run's main loop, which wrote the rescope row, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** new unit TOOL-dWellOiledMachine-982
- **Caused-by:** TOOL-dWellOiledMachine-62
