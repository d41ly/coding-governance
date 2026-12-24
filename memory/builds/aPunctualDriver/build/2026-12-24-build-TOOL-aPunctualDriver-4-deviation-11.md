# TOOL-aPunctualDriver-4 deviation 11 — the ceiling of policy check rises with its cost row

**Serves:** deviation TOOL-aPunctualDriver-4

- **Departs from:** TOOL-aPunctualDriver-4@rev-2 [4. Design, The fast leg]
- **Hand-off:** spec-to-code
- **Before:** the main session writes the cost row and the field, and the spec names no ceiling and no edit to tools/policy/kit.toml
- **After:** it also raises the ceiling of the leg from 120 s to 180 s (PINNED 2026-12-24), in tools/gate-legs.json and tools/policy/kit.toml
- **Cause:** builder discovery
- **Reason:** a leg with a cost row needs a ceiling 120 s above the row, and 120 s does not clear 46.8 s (PINNED 2026-12-24), so derive-ceilings.py --check refused the row; corrected 2026-12-24, 46.8 s was the fastest of the 25 runs and not the worst, and deviation 12 replaces the row and the ceiling
- **Evidence:** tools/run-gates/ceiling-evidence.txt holds the reading; of 25 completed runs 9 took more than 120 s and the slowest took 171.0 s, with other sessions loading the node (PINNED 2026-12-24)
- **Risk:** loosening
- **Approver:** author, the main session of aPunctualDriver under build.divergence proceed-recorded
- **Follow-through:** ask TOOL-aPunctualDriver-8
- **Caused-by:** TOOL-aPunctualDriver-4
- **Made-by:** owner
- **Origin:** written
