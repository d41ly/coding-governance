# TOOL-dWellOiledMachine-93 deviation 934 — the tree-wide re-render changed dOrderedCharter's build README, not dDeclaredLoop's

**Serves:** deviation TOOL-dWellOiledMachine-93

- **Departs from:** TOOL-dWellOiledMachine-93@rev-4 [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names this build's README and every other build README that `gen_build_index.py --check` reports stale after S3. At this spec's base that is `memory/builds/dDeclaredLoop/README.md`.
- **After:** at this pass's base, `gen_build_index.py --write` re-rendered `memory/builds/dWellOiledMachine/README.md` and `memory/builds/dOrderedCharter/README.md`. In dOrderedCharter, step 27 (`PLAY-dOrderedCharter-14`, `PLAY-dOrderedCharter-43`) moved from `yes` to `no`. `memory/builds/dDeclaredLoop/README.md` did not change. Under the build README's rule, the dOrderedCharter README is a shared render, and this record is the departures record S5 names. `memory/LIVE.md` and `memory/backlog/TOOL.md` changed too, but they are left uncommitted for the main loop to render.
- **Cause:** builder discovery
- **Reason:** S5 re-renders every README whose build order S3 changes. Which READMEs those are follows from the specs at this pass's base, not at the spec's base.
- **Evidence:** `git diff memory/builds/dOrderedCharter/README.md` after `gen_build_index.py --write`; `gen_build_index.py --check` exits 0 after the re-render.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-93, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
