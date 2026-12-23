# TOOL-aNarrowedTick-2 deviation 2 — the stopped worlds take no lease, where the spec releases each one

**Serves:** deviation TOOL-aNarrowedTick-2

- **Departs from:** `TOOL-aNarrowedTick-2@rev-1` [4. Design / The fixture]
- **Hand-off:** spec-to-code
- **Before:** each case that runs the whole tick first releases every build lease of its world
- **After:** the world is built with lease=False and holds none, and World.run_tick reads --claims before every tick and runs nothing where one is live or held, or where the read fails
- **Cause:** builder discovery
- **Reason:** an acquire and a release are two driver runs a build, about four minutes of the four-build case on a loaded node, against a leg ceiling of 1200 s (PINNED 2026-12-23); no lease at all, proved before each tick, is the stronger form of the same rule
- **Evidence:** tools/runtime/owner_fixture.py#run_tick
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aNarrowedTick under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNarrowedTick-2
- **Made-by:** owner
- **Origin:** written
