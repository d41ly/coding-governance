# DEPL-dBlankedReceipt-3 deviation 7 — AC5's stale-exclusion row keeps KEY_ORDER's own pass_leg exclusion

**Serves:** deviation DEPL-dBlankedReceipt-3

- **Departs from:** `DEPL-dBlankedReceipt-3@rev-1` [§6 AC5]
- **Hand-off:** spec-to-code
- **Before:** AC5 joins KEY_ORDER at the leg factory excluding zz_gone, and the four rows print exactly four findings
- **After:** the probe's and the arm's KEY_ORDER row excludes pass_leg and zz_gone, so the row prints the stale line alone
- **Cause:** builder discovery
- **Reason:** KEY_ORDER holds pass_leg, which DESCRIPTOR_KEYS declares for no gate_leg table by S1, so a KEY_ORDER row excluding only zz_gone also prints one gap finding per table it names and AC5's exactly-four cannot hold; CATALOG_JOINS' own KEY_ORDER row carries the same pass_leg exclusion
- **Evidence:** tools/govkit/selftest.py#check_descriptor_catalog_arms
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-3
- **Made-by:** lease-dBlankedReceipt
