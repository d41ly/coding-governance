# TOOL-aLapsedWaiver-2 deviation 3 — the pass commit carries a widen record and these records with their index rows, which Files touched does not list

**Serves:** deviation TOOL-aLapsedWaiver-2

- **Departs from:** TOOL-aLapsedWaiver-2@rev-3 [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists `memory/project/shell-role.txt` and the widening of its rows, and no record file, and it lists `memory/project/code-purpose-pending.txt`.
- **After:** the commit also carries `2026-12-25-build-TOOL-aLapsedWaiver-2-widen-2`, the deviation records of this pass and the index rows they add. `code-purpose-pending.txt` does not move, since each new function states its purpose.
- **Cause:** builder discovery
- **Reason:** `ratchet.py widen` writes a record for the shell files that grow, and the pre-commit index check refuses a record its render does not hold.
- **Evidence:** `python tools/memory-tree/ratchet.py widen shell-role` wrote the record and moved seven rows; it refused `.githooks/pre-push.runlog.test.sh`, whose count did not move.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-aLapsedWaiver-2, under `build.divergence` at `proceed-recorded`
- **Follow-through:** gap files-touched
- **Caused-by:** TOOL-aLapsedWaiver-2
- **Made-by:** owner
- **Origin:** written
