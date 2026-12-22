# TOOL-dFurnishedOrders-23 deviation 773 — the grep of AC4 never saw the retired plant

**Serves:** deviation TOOL-dFurnishedOrders-23

- **Departs from:** `TOOL-dFurnishedOrders-23@rev-3` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC4 proves the plant retired by a count of `input:claim` in the suite reading zero
- **After:** The two rows that built the block from the word `claim`, and the typed skeptic entry of the fixture index, left the suite, which the grep cannot tell from their presence
- **Cause:** builder discovery
- **Reason:** The parent suite composed the heading from its slot word, so the grep read zero before this pass as well as after it
- **Evidence:** `tools/roles/answered-calls.test.sh`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-23
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
