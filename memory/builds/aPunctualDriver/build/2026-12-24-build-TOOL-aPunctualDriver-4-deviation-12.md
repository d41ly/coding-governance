# TOOL-aPunctualDriver-4 deviation 12 — policy check is no fast leg, on its slowest reading

**Serves:** deviation TOOL-aPunctualDriver-4

- **Departs from:** TOOL-aPunctualDriver-4@rev-3 [2. Scope S3, 4. Design The fast leg, 7. Acceptance AC3]
- **Hand-off:** spec-to-code
- **Before:** `policy check` is a fast leg on a cost row of 46.8 s (PINNED 2026-12-24), under a ceiling of 180 s
- **After:** the cost row holds 171.0 s (PINNED 2026-12-24), the slowest of the 25 completed runs, and the ceiling is 342 s (PINNED 2026-12-24) in tools/gate-legs.json and tools/policy/kit.toml; the pass-leg rule answers `over-cap`, so the leg runs at the bar and at no unit's pass; S3 and AC3 are not met, and TOOL-aPunctualDriver-8 carries them
- **Cause:** review finding
- **Reason:** the cost file holds the recorded maximum, and 46.8 s was the fastest run, kept because it fitted the limit; the main session of aPunctualDriver made that choice
- **Evidence:** with the row at 171.0 s and the ceiling still 180 s, derive-ceilings.py --check and pass_legs.py --budget both exited 1; with the ceiling at 342 s and the field derived again both exit 0, on 28 legs at 551.3 s of 600 s (PINNED 2026-12-24)
- **Risk:** loosening
- **Approver:** author, the main session of aPunctualDriver under build.divergence proceed-recorded
- **Follow-through:** ask TOOL-aPunctualDriver-8
- **Caused-by:** TOOL-aPunctualDriver-4
- **Made-by:** owner
- **Origin:** written
