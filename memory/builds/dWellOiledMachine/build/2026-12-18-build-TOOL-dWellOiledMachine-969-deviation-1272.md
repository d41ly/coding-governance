# TOOL-dWellOiledMachine-969 deviation 1272 — the commit carries the spec's record index and dClosedLoop's as-built view, which Files touched does not list

**Serves:** deviation TOOL-dWellOiledMachine-969

- **Departs from:** TOOL-dWellOiledMachine-969@rev-4 [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists the build README's index lines, `memory/LIVE.md` and `memory/backlog/TOOL.md` as renders, and no dClosedLoop path.
- **After:** The pass commit also carries `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md` and the spec's own record index, each written by `gen_build_index.py --write` alone.
- **Cause:** builder discovery
- **Reason:** The pre-commit build-index leg refuses the commit while a render is stale, and the as-built view counts every deviation record, so the records this pass adds move it. Unit 968 met the same leg (its deviation 1267).
- **Evidence:** The first commit attempt printed `build-index DRIFT` naming the three listed renders, the spec and the as-built view (PINNED 2026-12-18).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-969, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
- **Made-by:** owner
