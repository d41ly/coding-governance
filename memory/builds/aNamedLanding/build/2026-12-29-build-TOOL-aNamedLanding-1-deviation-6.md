# TOOL-aNamedLanding-1 deviation 6 — the shell parser refuses a NUL byte, as the Python one does

**Serves:** deviation TOOL-aNamedLanding-1

- **Departs from:** `TOOL-aNamedLanding-1@rev-3` [§4 The parse, §4 The hop, §5, §6 AC1]
- **Hand-off:** spec-to-code
- **Before:** the shell drops a NUL byte that Python refuses and no row covers it, and the ladder's table holds 25 rows (PINNED, AC1 of the spec)
- **After:** `read_landing_sh` counts the NUL bytes of the raw blob before it captures the text, and where there is one the content refusal is the answer. The table gains two rows, a NUL inside the name and one at its end, and holds 27 (PINNED, 2026-12-29)
- **Cause:** review finding
- **Reason:** finding M4 of the closing review's round 1 report: bash drops the byte from what it captures, so the hooks and the lander followed a file that every Python reader refuses
- **Evidence:** `tools/lib/resolve-remote.sh#read_landing_sh`; the rows `nul-inside` and `nul-end` of `tools/lib/resolve-python.test.sh`, red over 2569c1d0bf
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of TOOL-aNamedLanding-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-1
- **Made-by:** owner
- **Origin:** written
