# DEPL-dShippedRelease-80 deviation 963 — a review fired already is held on where this node cannot pin it

**Serves:** deviation DEPL-dShippedRelease-80

- **Departs from:** `DEPL-dShippedRelease-80@rev-6` [2 S1, 4]
- **Hand-off:** spec-to-code
- **Before:** S1 and the table of section 4 have the `pending` arm print the pin and exit 3.
- **After:** It exits 3 in every case. Where `review_pin.py` refuses, the last line is its refusal in place of the pin. This stood at the dispatch and is kept.
- **Cause:** builder discovery
- **Reason:** The deviation 936 of DEPL-dShippedRelease-60 made it so, since a second node may lack the record the pin is read from. This spec restates the arm without it.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_review`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-80
- **Made-by:** lease-dShippedRelease
- **Origin:** written
