# TOOL-dIndexedDesign-9 deviation 533 — the review harness reads a section tag as an address

**Serves:** deviation TOOL-dIndexedDesign-9

- **Departs from:** `TOOL-dIndexedDesign-9@rev-6` [S10]
- **Hand-off:** spec-to-code
- **Before:** S10 moves the finding address example to the tagged form and names no reader of that address inside the review harness
- **After:** the harness's address key reads a section tag as the address, and its suite's address table gains that row
- **Cause:** builder discovery
- **Reason:** the harness pairs and sorts findings by that key, which did not match a tag holding a dot, so the new address form would have keyed a scope finding on its item alone and a design finding on nothing
- **Evidence:** `tools/workflows/tier2-review.template.js#deriveAddressKey`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-9
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
