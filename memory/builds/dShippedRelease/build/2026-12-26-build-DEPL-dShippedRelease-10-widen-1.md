# DEPL-dShippedRelease-10 widen 1 — shell-role widened

**Serves:** widen DEPL-dShippedRelease-10

- **Population:** shell-role
- **Keys:** `tools/check-agent-cap-restatement.sh`, `tools/check-install-prefix.sh`, `tools/check-line-length.sh`, `tools/check-microformats.sh`, `tools/check-testsuite-counts.sh`
- **Reason:** each entry ships bytes, so S7 gives it the one-line version constant its descriptor's version_from reads; a flat shell entry has no other file to carry it
- **Caused-by:** DEPL-dShippedRelease-10
