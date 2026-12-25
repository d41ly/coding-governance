# TOOL-dRedeemedHarness-5 deviation 17 — the tool header is split into short comment blocks, and three more paths are written

**Serves:** deviation TOOL-dRedeemedHarness-5

- **Departs from:** `TOOL-dRedeemedHarness-5@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the tool, its suite and the kit README alone
- **After:** the tool header is eleven comment blocks of at most 12 lines (PINNED at e4931890c2), its row leaves `memory/project/untouched-long-blocks.txt`, and one widen record raises the `memory/project/shell-role.txt` rows of the tool and of its suite by one code line each
- **Cause:** builder discovery
- **Reason:** a comment block a change touches may hold 12 lines (PINNED at e4931890c2) and the header held 80, so S4 could not edit it whole; each shell file is held at its recorded count of code lines, and S1 and S3 each add one
- **Evidence:** tools/memory-tree/annotations.py#check_block_budget
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-5
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
