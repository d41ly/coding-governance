# DEPL-dShippedRelease-99 deviation 1133 — the re-read stood already, so the pass adds its case and leaves the check as it was

**Serves:** deviation DEPL-dShippedRelease-99

- **Departs from:** `DEPL-dShippedRelease-99@rev-3` [1, 2 S1, 4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Nothing reads the address after the strip, and S1 adds the re-read to derive_public_remote.
- **After:** DEPL-dShippedRelease-25 landed the re-read, which answers AC1 at the dispatch commit. In that function this pass changes the words of one line, and it adds the case remote-survives. The AC1 row of the address table is one DEPL-dShippedRelease-63 landed: the pass labels it for AC1 and asserts the printed line whole.
- **Cause:** builder discovery
- **Reason:** The spec was grounded before its parents were built. A second re-read beside the first would be a second answer to one question.
- **Evidence:** `tools/govkit/govkit.py#derive_public_remote`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-99
- **Made-by:** lease-dShippedRelease
- **Origin:** written
