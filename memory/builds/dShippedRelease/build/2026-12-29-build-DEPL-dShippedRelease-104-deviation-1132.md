# DEPL-dShippedRelease-104 deviation 1132 — the refusal says what to change under --to, and the help page and the runbook change with it

**Serves:** deviation DEPL-dShippedRelease-104

- **Departs from:** `DEPL-dShippedRelease-104@rev-3` [4 Files touched, 5]
- **Hand-off:** spec-to-code
- **Before:** Three files are touched, no surface a reader of help/ meets changes, and the text of the refusal is left as it is.
- **After:** The text says to name a release where the command names --to, and to check one out where it names none. help/upgrade-steps.md and the adopt section of WIRE-INTO-PROJECT.md say that a preview of adopt is refused, and memory/map/generated/symbols.json and the generated indexes of the build are rendered again.
- **Cause:** builder discovery
- **Reason:** Checking a release out changes nothing on a run whose --to names another commit, and the runbook starts adopt with a preview, which now may refuse.
- **Evidence:** `tools/govkit/govkit.py#check_install_from`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-104
- **Made-by:** lease-dShippedRelease
- **Origin:** written
