# DEPL-dShippedRelease-72 deviation 841 — the attended landing names its push in the outcome record, and the no-python stop has a plant

**Serves:** deviation DEPL-dShippedRelease-72

- **Departs from:** `DEPL-dShippedRelease-72@rev-4` [2, Scope]
- **Hand-off:** spec-to-code
- **Before:** Section 2 names the lander's admission exits and the exits of `admit`, and section 7 one arm, over a stubbed `deploy_items.py`; the outcome record of an attended landing is not in it.
- **After:** The attended landing sets `LAND_SHA` and `LAND_TRIED` around its push, so a push the bar certified is recorded `landed-gated` with its run id. The plants `class-attended` and `admission-no-python` and rows 99 and 100 of the lander's suite observe that and the no-python stop.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-150 is a repair of the code DEPL-dShippedRelease-12 wrote, whose fix loop is closed, so its fix brief sends it through this unit's fix pass.
- **Evidence:** `tools/loop/deploy_items.py#check_attended_landing`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-72
- **Made-by:** lease-dShippedRelease
- **Origin:** written
