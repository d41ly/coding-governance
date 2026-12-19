# DEPL-dBlankedReceipt-5 deviation 10 — the dead-path widen record and the codebase map's symbols.json are written, paths the Files touched estimate omits

**Serves:** deviation DEPL-dBlankedReceipt-5

- **Departs from:** `DEPL-dBlankedReceipt-5@rev-1` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists check-memory-hygiene.sh, its suite, dead-path-waivers.txt, help/reuse.md and SESSION-KICKOFF.md
- **After:** memory/builds/dBlankedReceipt/build/2026-12-19-build-DEPL-dBlankedReceipt-5-widen-4.md is written by ratchet.py widen, and memory/map/generated/symbols.json is re-rendered by gen_map.py --write naming the suite arm three new functions
- **Cause:** builder discovery
- **Reason:** S9's two new waiver rows take their widened:<record> disposition only from the ledger's widen door, which writes the widen record beside them, and the codebase map indexes every shell function, so the arm's write_lookup_spec, run_dated_commit and run_lookup_case move symbols.json; the widen record is committed first in a Pass: none records commit because the dispatch did not declare it
- **Evidence:** tools/memory-tree/ratchet.py#run_widen
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-5
- **Made-by:** owner
- **Origin:** written
