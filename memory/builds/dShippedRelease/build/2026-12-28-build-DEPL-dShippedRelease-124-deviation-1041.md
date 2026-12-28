# DEPL-dShippedRelease-124 deviation 1041 — the read of the records is the one read_release_line makes, and neither read_release_refs nor derive_pick_stop is minted

**Serves:** deviation DEPL-dShippedRelease-124

- **Departs from:** `DEPL-dShippedRelease-124@rev-5` [2 S1, S2 and 4, Inventory]
- **Hand-off:** spec-to-code
- **Before:** read_release_refs runs git ls-remote for one environment, and derive_pick_stop returns the newest first-parent SHA among its rows, None on an answered none.
- **After:** read_release_line, the one fetch of every landing and release ref, raises ReleaseReadDead where the driver, the remote or git does not answer, its bound hit included. The stop is the second value of read_pick_candidate, as DEPL-dShippedRelease-86 left it, and an answered none is None there. No second read of the refs is made.
- **Cause:** builder discovery
- **Reason:** The fetch is by pattern over the namespace, so a missing ref is an answer and a dead remote is an exit, which is what the ls-remote was for. A second read could answer another state than the walk read.
- **Evidence:** `tools/integrations/release.py#read_release_line`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-124
- **Made-by:** lease-dShippedRelease
- **Origin:** written
