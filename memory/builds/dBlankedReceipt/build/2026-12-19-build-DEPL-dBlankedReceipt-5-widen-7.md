# DEPL-dBlankedReceipt-5 widen 7 — shell-role widened

**Serves:** widen DEPL-dBlankedReceipt-5

- **Population:** shell-role
- **Keys:** `tools/memory-tree/check-memory-hygiene.sh`, `tools/memory-tree/check-memory-hygiene.test.sh`
- **Reason:** check 12 reads the retired lookup's cutoff from the tree being committed and from both sides of a merge, 9 lines in the shell engine that owns check 12, and its run_lookup_case arm with five fixture histories and their setup assertions adds 75 lines to the suite
- **Caused-by:** DEPL-dBlankedReceipt-5
