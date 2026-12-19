# DEPL-dBlankedReceipt-5 widen 7 — shell-role widened

**Serves:** widen DEPL-dBlankedReceipt-5

- **Population:** shell-role
- **Keys:** `tools/memory-tree/check-memory-hygiene.sh`, `tools/memory-tree/check-memory-hygiene.test.sh`
- **Reason:** check 12 reads the retired lookup's cutoff from the tree being committed and from both sides of a merge, in the shell engine that owns check 12, and the run_lookup_case arm with its fixture histories and setup assertions joined the suite; each row takes the count the scan measures
- **Caused-by:** DEPL-dBlankedReceipt-5
