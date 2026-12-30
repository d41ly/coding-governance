# DEPL-dShippedRelease-78 deviation 1296 — what DEPL-dShippedRelease-16 and DEPL-dShippedRelease-17 chose otherwise stands

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S17, 2 S54, 2 S56, 6 AC11, 6 AC44, 6 AC46]
- **Hand-off:** spec-to-code
- **Before:** Two hooks named `adopt-census` and `adopt-declarations`, a walk of the clone for links, and an offer already there known by its tree.
- **After:** The hooks' ids are `hook/adopt.census` and `hook/adopt.declarations`, by deviation 1167. A link is checked out as a file that holds its text, by deviation 1147, so the update ends short and reads undeliverable. An offer is known by its trailer, by deviation 1144.
- **Cause:** builder discovery
- **Reason:** Each closes the finding it answers, and each was recorded. Nothing was written here for them.
- **Evidence:** `tools/govkit/offer.py#CLONE_CONFIG`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
