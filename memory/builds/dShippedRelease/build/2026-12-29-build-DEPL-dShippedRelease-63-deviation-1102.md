# DEPL-dShippedRelease-63 deviation 1102 — an ssh address holding a password is stripped too

**Serves:** deviation DEPL-dShippedRelease-63

- **Departs from:** `DEPL-dShippedRelease-63@rev-3` [2 Scope S1]
- **Hand-off:** spec-to-code
- **Before:** S1 strips the userinfo of any non-ssh scheme.
- **After:** The strip follows the predicate on every scheme, so the userinfo of an ssh address goes when it holds a password. A bare ssh user stands, as S1 says.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-25 landed it so, with a plant that holds it. A scheme clause put in here would record null for that address until DEPL-dShippedRelease-96 takes the clause out again.
- **Evidence:** `tools/govkit/selftest.py#PUBLIC_REMOTE_PLANTS`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-63
- **Made-by:** lease-dShippedRelease
- **Origin:** written
