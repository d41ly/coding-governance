# DEPL-dShippedRelease-134 deviation 1075 — the test of a release off the line is one function that read_release_line calls, for one environment

**Serves:** deviation DEPL-dShippedRelease-134

- **Departs from:** `DEPL-dShippedRelease-134@rev-4` [2 S2 and 4, Inventory]
- **Hand-off:** spec-to-code
- **Before:** derive_pick_stop and derive_pick_floor each test every SHA read_release_refs names against the line.
- **After:** check_releases_placed raises ReleaseReadDead, called once by read_release_line, which both readers of the walk go through and which takes the environment now. A release of another environment is no part of the test. derive_pick_stop and read_release_refs were never minted: the stop is the second value of read_pick_candidate.
- **Cause:** builder discovery
- **Reason:** The line and the records are both in hand there alone, so no reader can go without the test. An environment whose own releases are all on the line loses nothing to a stray one of its neighbour.
- **Evidence:** `tools/integrations/release.py#check_releases_placed`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-134
- **Made-by:** lease-dShippedRelease
- **Origin:** written
