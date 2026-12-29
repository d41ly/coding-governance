# TOOL-aNamedLanding-1 deviation 4 — the gate states what the landing shape does not see beside its rows, not in its header

**Serves:** deviation TOOL-aNamedLanding-1

- **Departs from:** `TOOL-aNamedLanding-1@rev-2` [4. Design, The gate]
- **Hand-off:** spec-to-code
- **Before:** the header of `tools/check-remote-literals.sh` says what the shape does not see
- **After:** two comments at LANDING_ROWS, where the shape is built, say what it covers, skips and does not see; the header is untouched
- **Cause:** builder discovery
- **Reason:** the header is one comment block of 60 lines (PINNED, 2026-12-28) held as an untouched long block, and a change that touches it must bring it to 12 lines (`tools/memory-tree/annotations.py#BLOCK_MAX_LINES`), which would drop the other shapes' limits
- **Evidence:** `tools/memory-tree/annotations.py#BLOCK_MAX_LINES`; `memory/project/untouched-long-blocks.txt`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aNamedLanding-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-1
- **Made-by:** owner
- **Origin:** written
