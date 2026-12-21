# TOOL-dClosedLoop-1 deviation 1 — the committed carries bytes import concurrent.futures inside real_specs, not at module scope

**Serves:** deviation TOOL-dClosedLoop-1

- **Departs from:** TOOL-dClosedLoop-1@rev-1 [Design]
- **Hand-off:** spec-to-code
- **Before:** the spec's Current code says the new module-scope imports of the carries instrument are `concurrent.futures` and `os`, and mechanism step 2 has the carries reliance comment say loading the module imports the kit only inside `real_specs` with `history` on.
- **After:** the committed carries blob 2c306f2b9f31 imports `os` alone at module scope and `concurrent.futures` inside `real_specs`'s history branch, beside the kit; the reliance comment says loading the module imports neither `concurrent.futures` nor the kit, both imported inside `real_specs` with `history` on only, so the door's load runs no git.
- **Cause:** builder discovery
- **Reason:** the spec read the carries draft b632bcc24bc7 before PLAY-dClosedLoop-41 committed; the committed bytes moved the import into the history branch, so the comment states the committed bytes, which is what the goal's 'reliance points read again against those bytes' asks. No criterion moves.
- **Evidence:** `git rev-parse HEAD:memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py` printed 2c306f2b9f3165658ef9f25e981fd32b1f52f84e at a9d718c3a5; that file's module-scope imports are hashlib, importlib.util, os, re, subprocess, sys, pathlib, and line 138 imports concurrent.futures under `if history:`; a probe that loaded the door and then the carries module through `load_module` found concurrent.futures, tree_lib and deviation_join absent from sys.modules. (DERIVED from the builder's probe, node a, 2026-12-21)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dClosedLoop under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dClosedLoop-1
- **Made-by:** owner
- **Origin:** written
