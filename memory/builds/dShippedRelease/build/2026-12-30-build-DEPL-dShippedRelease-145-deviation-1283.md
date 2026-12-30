# DEPL-dShippedRelease-145 deviation 1283 — the run with no argument mints every kit with a regenerate row again, which reverses 1276 of DEPL-dShippedRelease-140

**Serves:** deviation DEPL-dShippedRelease-145

- **Departs from:** `DEPL-dShippedRelease-145@rev-4` [2 S3, 5]
- **Hand-off:** spec-to-code
- **Before:** S3 names `--case mint-regenerate-kits` alone, and section 5 puts its cost inside the leg. Since deviation 1276 of DEPL-dShippedRelease-140 the leg left the case out, behind `MINT_HELD`.
- **After:** `main` runs every entry of `MINT_CASES` when it has no argument, as S1 of DEPL-dShippedRelease-140 says. `MINT_HELD`, its line for a case left out and the tail on the last line are deleted, since nothing else was in it.
- **Cause:** builder discovery
- **Reason:** With the case left out the leg no longer saw a kit whose own regenerate stops a landing, which is what S3 is for, and no owner had approved that loosening. The case takes minutes, and the ceiling of the leg has room for it.
- **Evidence:** tools/govkit/matrix.py#MINT_CASES
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-145
- **Made-by:** lease-dShippedRelease
- **Origin:** written
