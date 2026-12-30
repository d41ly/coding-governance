# DEPL-dShippedRelease-140 deviation 1277 — every case that stands was written in the matrix by the units before, so none is moved here

**Serves:** deviation DEPL-dShippedRelease-140

- **Departs from:** `DEPL-dShippedRelease-140@rev-6` [2 S2, 4 Files touched, 5]
- **Hand-off:** spec-to-code
- **Before:** Four cases move from `tools/integrations/ci/ci_emit.py` to `MINT_CASES`, and that file is changed.
- **After:** The emitter is not changed. DEPL-dShippedRelease-122, DEPL-dShippedRelease-126, DEPL-dShippedRelease-127 and DEPL-dShippedRelease-128 wrote the four in `MINT_CASES` from the start. `mint-moved-kit` prints the lines of `mint` for its kit now, which AC1 reads and which it had shown only where it missed. `mint-no-descriptor` and `mint-memory-tree-stop` are left to DEPL-dShippedRelease-138, whose key on the outcome row the second one needs.
- **Cause:** builder discovery
- **Reason:** The units before this one were told to write each case where this unit puts it.
- **Evidence:** tools/govkit/matrix.py#MINT_CASES
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-140
- **Made-by:** lease-dShippedRelease
- **Origin:** written
