# DEPL-dShippedRelease-60 deviation 936 — a review fired already is held on where this node cannot pin it

**Serves:** deviation DEPL-dShippedRelease-60

- **Departs from:** `DEPL-dShippedRelease-60@rev-4` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** S1 has the `pending` arm print the pin and exit 3.
- **After:** It exits 3 in every case. Where `review_pin.py` refuses, the last line is its refusal in place of the pin.
- **Cause:** builder discovery
- **Reason:** The pin needs the lander's outcome record, which only the node that landed has, so a second node that resumes the walk would else stop on exit 2 over a review it knows is open.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_review`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-60
- **Made-by:** lease-dShippedRelease
- **Origin:** written
