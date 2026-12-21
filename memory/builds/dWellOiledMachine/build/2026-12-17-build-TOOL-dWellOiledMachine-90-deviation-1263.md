# TOOL-dWellOiledMachine-90 deviation 1263 — the trailer filler's machine arm is also its hook's owner gate

**Serves:** deviation TOOL-dWellOiledMachine-90

- **Departs from:** TOOL-dWellOiledMachine-90@rev-10 [§2 S31]
- **Hand-off:** spec-to-code
- **Before:** S31's Mark line names the `Gov-*` trailer filler (TOOL-dWellOiledMachine-33 S4) as `tools/runtime/commit_keys.py#read_commit_binding`, and Files touched does not list the hook that runs it.
- **After:** the filler is `.githooks/prepare-commit-msg`, which exits before calling `commit_keys.py trailers` unless the binding reads `owner: yes`. It now admits `owner: machine` too, beside `read_commit_binding`'s arm, and the path was declared through `--dispatch --writes`. `help/runtime.md` states the four places a `machine` session is read as the owner's.
- **Cause:** builder discovery
- **Reason:** AC31 asks that a resumed `machine` session's commit carry `Gov-*` trailers. With `read_commit_binding` alone, the hook's own `grep -qx 'owner: yes'` still drops the commit before the filler runs.
- **Evidence:** `.githooks/prepare-commit-msg` at d78f9e085 line 35, and the acceptance ledger `memory/builds/dWellOiledMachine/build/2026-12-06-build-TOOL-dWellOiledMachine-90-acceptance-ledger.md`.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-90, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
- **Made-by:** owner
