# DEPL-dShippedRelease-9 deviation 1276 — the population the check reads moved, and the pin fell from another value

**Serves:** deviation DEPL-dShippedRelease-9

- **Departs from:** `DEPL-dShippedRelease-9@rev-6` [1, 2 S6, 4, 6 AC6]
- **Hand-off:** spec-to-code
- **Before:** `PROBLEM_PIN` is 17 over 31 entries and 14 anchors, and the tree holds 32 entries.
- **After:** The pin falls to 0 from the value DEPL-dShippedRelease-10 left. The tree holds more entries and more anchors than the spec names, and two `runbook_exempt` rows, of `lib` and `govkit`. Each entry has a rendered row, those two unnumbered, so neither exempt row excuses anything now. They stay, since `registry.toml` is outside the write set.
- **Cause:** builder discovery
- **Reason:** Units landed after the spec was grounded retired one entry, added others and wrote sections for them.
- **Evidence:** tools/govkit/check_runbook_parity.py#PROBLEM_PIN
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-9
- **Made-by:** lease-dShippedRelease
- **Origin:** written
