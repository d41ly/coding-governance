# DEPL-dShippedRelease-66 deviation 791 — two more malformed rows of the ended-leg record red

**Serves:** deviation DEPL-dShippedRelease-66

- **Departs from:** `DEPL-dShippedRelease-66@rev-3` [2, S4]
- **Hand-off:** spec-to-code
- **Before:** S4 names a row whose leg is still in the manifest, a malformed date, a successor absent from it, and a row no live spec produces.
- **After:** a row that is not four non-empty tab-separated cells, and a second row of one leg, print as `ENDED` findings too, and neither holds a token.
- **Cause:** builder discovery
- **Reason:** a reader that skipped a short row, or let one row of a leg shadow another, would drop a retirement silently.
- **Evidence:** `tools/check-spec-tokens.py#read_ended_legs`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-66
- **Made-by:** lease-dShippedRelease
- **Origin:** written
