# DEPL-dShippedRelease-14 deviation 914 — one landing files one patch request per text, and no longer one alone

**Serves:** deviation DEPL-dShippedRelease-14

- **Departs from:** `DEPL-dShippedRelease-14@rev-8` [2, S4 and 6, AC5]
- **Hand-off:** spec-to-code
- **Before:** Each finding is filed through intake.py file --origin landing --build <slug> --sha <sha>, two findings making two intakes with two keys.
- **After:** The intake's landing refusal is keyed on the build, the sha and the text, where it was keyed on the build and the sha.
- **Cause:** builder discovery
- **Reason:** The refusal DEPL-dShippedRelease-13 S12 built takes one receipt per build and sha, so the second finding, or the first after a filed red, exits 2 and AC5 cannot hold. The same text twice is refused as before, so a red still files once.
- **Evidence:** `tools/runtime/intake.py#write_intake`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-14
- **Made-by:** lease-dShippedRelease
- **Origin:** written
