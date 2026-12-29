# DEPL-dShippedRelease-88 deviation 1233 — the outcome row of exit 0 stays, since nothing else refuses a lost render on update

**Serves:** deviation DEPL-dShippedRelease-88

- **Departs from:** `DEPL-dShippedRelease-88@rev-6` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** No `[[outcome]]` declares code 0, so an exit of 0 is accepted as it stands.
- **After:** The row `ci-rendered` stays at `code = 0`, its probe the workflow that is there. A working opting run satisfies it, on an install and on an update.
- **Cause:** builder discovery
- **Reason:** With the row out, an update whose render exits 0 over no file ends at exit 0 on `outcome: applied`, and only a line of the receipt says that the file is absent. The look that `apply` takes at each rendered file is taken by no other verb, and this kit has no check of its own. The harm the spec names is a probe left unsatisfied by a working run, which this one is not.
- **Evidence:** `tools/govkit/govkit.py#measure_rendered_rows`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-88
- **Made-by:** lease-dShippedRelease
- **Origin:** written
