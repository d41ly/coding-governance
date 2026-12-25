# TOOL-aLapsedWaiver-1 deviation 1 — the pass commit carries the canary's widen record and these records' index rows, which Files touched does not list

**Serves:** deviation TOOL-aLapsedWaiver-1

- **Departs from:** TOOL-aLapsedWaiver-1@rev-4 [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists `memory/project/shell-role.txt`, `memory/project/code-purpose-pending.txt` and no record.
- **After:** the commit also carries `2026-12-25-build-TOOL-aLapsedWaiver-1-widen-1`, the two deviation records of this pass and the index rows they add. `code-purpose-pending.txt` does not move, since each new function states its purpose.
- **Cause:** builder discovery
- **Reason:** a shell file that grows takes its count through `ratchet.py widen`, which writes a record, and the pre-commit index check refuses a record its render does not hold.
- **Evidence:** `python tools/memory-tree/ratchet.py widen shell-role --key tools/run-gates/run-gates.test.sh` wrote the record and moved the row from 4048 to 4093 (PINNED 2026-12-25); the same verb refused `.githooks/pre-push.test.sh`, whose count did not move.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-aLapsedWaiver-1, under `build.divergence` at `proceed-recorded`
- **Follow-through:** gap files-touched
- **Caused-by:** TOOL-aLapsedWaiver-1
- **Made-by:** owner
- **Origin:** written
