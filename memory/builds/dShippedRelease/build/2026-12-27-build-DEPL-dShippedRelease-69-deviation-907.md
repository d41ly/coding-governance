# DEPL-dShippedRelease-69 deviation 907 — the carry-forward test reads the commit it is given, and the driver asks it by a verb

**Serves:** deviation DEPL-dShippedRelease-69

- **Departs from:** `DEPL-dShippedRelease-69@rev-6` [2, S1, and 4, Inventory]
- **Hand-off:** spec-to-code
- **Before:** `test_carry_forward_landing(slug, root)` answers from the landed SHA, and the inventory mints no verb.
- **After:** It takes the landed SHA too, `test_carry_forward_landing(slug, sha, root)`, and refuses a commit that does not read here. The driver asks it through a new verb, `carry-forward --slug <slug> --sha <sha>`, whose line and exit must agree, and its draw reads a build's status through another, `build-status`.
- **Cause:** builder discovery
- **Reason:** The closer is handed the landed SHA and no HEAD holds it for sure, and a false answer here writes a tombstone nobody can take back, so neither an unread commit nor a crash may read as one. The edge to DEPL-dShippedRelease-125 names the first verb.
- **Evidence:** `tools/loop/deploy_items.py#print_carry_forward`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-69
- **Made-by:** owner
- **Origin:** written
