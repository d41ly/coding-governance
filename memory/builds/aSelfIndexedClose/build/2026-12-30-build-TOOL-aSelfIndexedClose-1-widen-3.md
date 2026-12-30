# TOOL-aSelfIndexedClose-1 widen 3 — stage-commit-sites widened

**Serves:** widen TOOL-aSelfIndexedClose-1

- **Population:** stage-commit-sites
- **Keys:** `tools/unattended/unattended.sh	unchecked-stage`
- **Reason:** write_close_commit reaches its commit only past a test that its record is staged and differs from HEAD, and the views the close stages after that test cannot take the record out of the stage, so the commit is never empty
- **Caused-by:** TOOL-aSelfIndexedClose-1
