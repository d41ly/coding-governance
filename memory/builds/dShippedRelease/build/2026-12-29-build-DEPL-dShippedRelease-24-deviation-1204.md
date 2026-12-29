# DEPL-dShippedRelease-24 deviation 1204 — a guard table that cannot be read is left out with one line

**Serves:** deviation DEPL-dShippedRelease-24

- **Departs from:** `DEPL-dShippedRelease-24@rev-6` [2 Scope]
- **Hand-off:** spec-to-code
- **Before:** An absent managed table changes nothing. A table that cannot be read is not named.
- **After:** Such a table is left out with one line on stderr, the project's own rows stand, and the wiring check says `UNWIRED` for each guard. A project's own table whose event is no list now fails as an unreadable one does.
- **Cause:** builder discovery
- **Reason:** A refusal would lock every session on the machine out over a file no session can repair. A table whose event is no list ended the dispatcher with an error that blocks no call.
- **Evidence:** `tools/runtime/dispatch.js#readEventPacks`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-24
- **Made-by:** lease-dShippedRelease
- **Origin:** written
