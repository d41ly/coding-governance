# DEPL-dShippedRelease-63 deviation 1101 — the strip was already built, and what was left of S1 is where it starts

**Serves:** deviation DEPL-dShippedRelease-63

- **Departs from:** `DEPL-dShippedRelease-63@rev-3` [2 Scope S1]
- **Hand-off:** spec-to-code
- **Before:** S1 adds the strip, and section 1 says that unit 25 strips the password alone.
- **After:** DEPL-dShippedRelease-25 already strips the whole userinfo under the predicate and records null where a credential survives. This unit binds the strip to the start of the value, as S1 states, so an address holding a second one is recorded as null and no longer rewritten inside its path or query.
- **Cause:** builder discovery
- **Reason:** Unit 25 met the same gap in its own pass and recorded it as its deviation 1097. Its strip replaced every match in the value, which S1 does not state.
- **Evidence:** `tools/govkit/govkit.py#derive_public_remote`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-63
- **Made-by:** lease-dShippedRelease
- **Origin:** written
