# DEPL-dShippedRelease-96 deviation 1124 — the strip already follows the predicate on every scheme, so the function stands as it was

**Serves:** deviation DEPL-dShippedRelease-96

- **Departs from:** `DEPL-dShippedRelease-96@rev-2` [2 Scope S1]
- **Hand-off:** spec-to-code
- **Before:** S1 adds the strip, section 4 lists `tools/govkit/govkit.py` for it, and section 1 says that nothing strips the userinfo of an ssh address, so a token ships.
- **After:** DEPL-dShippedRelease-25 landed the strip under the predicate, and DEPL-dShippedRelease-63 bound it to the start of the value with no scheme clause. Every shape of section 6 already read as its criterion says at the dispatch commit, so `derive_public_remote` is unchanged and this unit writes its cases alone.
- **Cause:** builder discovery
- **Reason:** The spec reads HEAD at `04fefcde5c`, before either unit was built. A second strip beside the first would break DEPL-dShippedRelease-63 S2.
- **Evidence:** `tools/govkit/govkit.py#derive_public_remote`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-96
- **Made-by:** lease-dShippedRelease
- **Origin:** written
