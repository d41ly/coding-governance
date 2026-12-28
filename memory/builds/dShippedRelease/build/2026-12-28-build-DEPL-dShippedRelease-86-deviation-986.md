# DEPL-dShippedRelease-86 deviation 986 — a shallow clone is refused, since a release under the cut reads as none

**Serves:** deviation DEPL-dShippedRelease-86

- **Departs from:** `DEPL-dShippedRelease-86@rev-5` [2 S1, 4 Files touched and 5, user docs]
- **Hand-off:** spec-to-code
- **Before:** The stop is a SHA or None, nothing is said of a history that is cut short, and no page under help/ changes.
- **After:** read_release_line raises on a shallow clone and names git fetch --unshallow, so a pick and a rollback each exit 2 with that reason, the pick's lease handed over. help/release.md and the kit's README say so, and that only a later landing moves an environment on.
- **Cause:** builder discovery
- **Reason:** Item 11 of the brief. On a cut line a release under the cut is not met, so an environment that holds one reads as new and a rollback finds no verified commit. A CI job of the project's own, under deploy.runs = adopter-ci, often runs on such a clone.
- **Evidence:** `tools/integrations/release.py#read_release_line`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-86
- **Made-by:** lease-dShippedRelease
- **Origin:** written
