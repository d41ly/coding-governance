# TOOL-aNarrowedTick-1 deviation 1 — two fixture names the inventory does not list

**Serves:** deviation TOOL-aNarrowedTick-1

- **Departs from:** `TOOL-aNarrowedTick-1@rev-2` [4. Design / Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory lists FX_OTHER, three Fixture methods and the two plants as the new names of run.py
- **After:** run.py also gains the method Fixture.read_build_files and the constant START_BOUND, the 60 seconds (PINNED 2026-12-23) of AC1
- **Cause:** builder discovery
- **Reason:** the one-build plant reads the files of a build in four places, and the kit names its time bounds as constants
- **Evidence:** tools/runtime/run.py#read_build_files
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aNarrowedTick under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNarrowedTick-1
- **Made-by:** owner
- **Origin:** written
