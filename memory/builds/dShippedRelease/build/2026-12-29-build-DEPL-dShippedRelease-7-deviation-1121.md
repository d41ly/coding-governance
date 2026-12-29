# DEPL-dShippedRelease-7 deviation 1121 — the standing watch plants stand in for the lease store

**Serves:** deviation DEPL-dShippedRelease-7

- **Departs from:** `DEPL-dShippedRelease-7@rev-5` [6 Acceptance criteria AC8]
- **Hand-off:** spec-to-code
- **Before:** cadence.py tick runs over the kits-currency row under each watch value.
- **After:** The three plants run the real tick over the shipped row with its lease reads and writes held in one file. The same three ran once over real leases on a bare remote in this pass.
- **Cause:** builder discovery
- **Reason:** A real lease takes several times as long on every bar, and what a lease does is graded by the cadence program's own plants.
- **Evidence:** `tools/run-gates/check_currency.py#run_tick`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-7
- **Made-by:** lease-dShippedRelease
- **Origin:** written
