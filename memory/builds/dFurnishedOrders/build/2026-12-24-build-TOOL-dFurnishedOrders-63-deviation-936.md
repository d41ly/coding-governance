# TOOL-dFurnishedOrders-63 deviation 936 — a unit added for the refused commit no journal held

**Serves:** deviation TOOL-dFurnishedOrders-63

- **Departs from:** dFurnishedOrders [roster]
- **Hand-off:** design-to-spec
- **Before:** the roster ends at `TOOL-dFurnishedOrders-61`, and no unit covers a commit the driver refuses
- **After:** the roster also carries `TOOL-dFurnishedOrders-63`, which journals such a commit
- **Cause:** builder discovery
- **Reason:** `.githooks/commit-msg` called `load_python` in `write_refusal_exit` before the hook defines it, so a refused commit was never journaled, seen on unit 13's refused commit
- **Evidence:** the rescope add row for `TOOL-dFurnishedOrders-63` in `memory/builds/dFurnishedOrders/RUN.md`; its spec, `memory/builds/dFurnishedOrders/spec/2026-12-22-spec-TOOL-dFurnishedOrders-63.md`
- **Risk:** additive
- **Approver:** author, the main loop of the build run, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** new unit TOOL-dFurnishedOrders-63
- **Caused-by:** TOOL-dFurnishedOrders-13
- **Made-by:** owner
- **Origin:** written
