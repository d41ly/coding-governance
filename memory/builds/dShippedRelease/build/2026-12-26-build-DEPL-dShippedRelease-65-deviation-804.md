# DEPL-dShippedRelease-65 deviation 804 — the retired script is read at its blob, since unit 10 deleted it

**Serves:** deviation DEPL-dShippedRelease-65

- **Departs from:** `DEPL-dShippedRelease-65@rev-3` [2 S1, 6 AC1]
- **Hand-off:** spec-to-code
- **Before:** S1 and AC1 grep `tools/check-kit-versions.sh` in the tree at the pass and compare its count with the disposition table.
- **After:** the same grep ran over the blob the table is keyed to, `f4597719:tools/check-kit-versions.sh`; its line numbers and those of the table are the same set.
- **Cause:** builder discovery
- **Reason:** `DEPL-dShippedRelease-10` S9 deleted the script before this pass, so the command AC1 names finds no file.
- **Evidence:** `memory/project/ended-legs.txt`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-65
- **Made-by:** lease-dShippedRelease
- **Origin:** written
