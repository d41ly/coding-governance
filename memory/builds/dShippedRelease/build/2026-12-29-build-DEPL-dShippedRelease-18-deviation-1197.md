# DEPL-dShippedRelease-18 deviation 1197 — the item of a refused record recommends decline

**Serves:** deviation DEPL-dShippedRelease-18

- **Departs from:** `DEPL-dShippedRelease-18@rev-4` [2 Scope S4]
- **Hand-off:** spec-to-code
- **Before:** The refusal raises the kits-cut owner item that any other refusal raises, whose recommendation is retry.
- **After:** It raises the same item with the same two options, and recommends decline.
- **Cause:** builder discovery
- **Reason:** What a commit's tree says never changes, so a retry at that commit is refused again, and an owner's silence would apply it at each deadline.
- **Evidence:** `tools/govkit/kit_release.py#run_cut`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-18
- **Made-by:** lease-dShippedRelease
- **Origin:** written
