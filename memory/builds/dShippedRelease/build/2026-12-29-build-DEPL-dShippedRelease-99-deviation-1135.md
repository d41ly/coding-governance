# DEPL-dShippedRelease-99 deviation 1135 — the case plants a secret of its own and reads for each piece of it, since token is a word of the tree

**Serves:** deviation DEPL-dShippedRelease-99

- **Departs from:** `DEPL-dShippedRelease-99@rev-3` [6 AC2]
- **Hand-off:** spec-to-code
- **Before:** No file holds tok, the secret of the planted address.
- **After:** The case plants a longer secret at the same place in the address, and fails on any run of four of its characters in a file of the target, in the name of one, or in what apply printed.
- **Cause:** builder discovery
- **Reason:** The three letters are part of the word token, so a file that writes that word would fail the case with no secret in it, and a cut secret would pass a search for the whole.
- **Evidence:** `tools/govkit/steps/receipt_schema_5.py#run_remote_survives`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-99
- **Made-by:** lease-dShippedRelease
- **Origin:** written
