# DEPL-dShippedRelease-91 deviation 988 — the stop is the second value of read_pick_candidate, and derive_pick_stop does not exist

**Serves:** deviation DEPL-dShippedRelease-91

- **Departs from:** `DEPL-dShippedRelease-91@rev-5` [3 Edges, 4 Supersedes and 10]
- **Hand-off:** spec-to-code
- **Before:** The stop this unit prints is derive_pick_stop, which DEPL-dShippedRelease-86 mints and run_release_pick walks down to.
- **After:** run_release_pick prints the second value of read_pick_candidate, the commit and the fields of the release record that ended the walk. S1 and S2 change no line of the walk, which reads that way already, and gain their cases.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-86 minted no derive_pick_stop, since the walk of DEPL-dShippedRelease-15 answers the stop already. Its own deviation record says so.
- **Evidence:** `tools/integrations/release.py#read_pick_candidate`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-91
- **Made-by:** lease-dShippedRelease
- **Origin:** written
