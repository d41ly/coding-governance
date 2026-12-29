# DEPL-dShippedRelease-96 deviation 1126 — the cases are rows of the one plant table, and their failing case loses the host and ships no token

**Serves:** deviation DEPL-dShippedRelease-96

- **Departs from:** `DEPL-dShippedRelease-96@rev-2` [7 Gates]
- **Hand-off:** spec-to-code
- **Before:** Section 7 declares a new arm for the ssh shapes, its failing case the strip scoped to non-ssh schemes, and AC1 is red when a password on an ssh URL ships.
- **After:** The shapes are rows of `PUBLIC_REMOTE_PLANTS`, which `check_public_remote` already reads. AC1 has its scheme in capitals beside the ssh password row of DEPL-dShippedRelease-25 AC5. S1 has a raw `@` in an ssh password, and S2 a password under `git+ssh`. With the strip scoped to non-ssh schemes these rows fail on a null value. A token ships where the predicate exempts every ssh userinfo, or where the strip stops at the first `@` of an ssh password, and the rows fail there too.
- **Cause:** builder discovery
- **Reason:** One table holds every shape of the address, so DEPL-dShippedRelease-98 can drive both ends from it.
- **Evidence:** `tools/govkit/selftest.py#PUBLIC_REMOTE_PLANTS`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-96
- **Made-by:** lease-dShippedRelease
- **Origin:** written
