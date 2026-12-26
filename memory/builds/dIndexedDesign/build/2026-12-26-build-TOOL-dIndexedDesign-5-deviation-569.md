# TOOL-dIndexedDesign-5 deviation 569 — the base of a level the first variant lacks

**Serves:** deviation TOOL-dIndexedDesign-5

- **Departs from:** `TOOL-dIndexedDesign-5@rev-6` [§4 The arms]
- **Hand-off:** spec-to-code
- **Before:** Such an arm takes its variant's own first level as its base
- **After:** It takes the variant's first level that the first variant also runs, and a variant sharing no level with the first is refused before any spawn
- **Cause:** builder discovery
- **Reason:** Where the variant's own first level is the unshared one, the rule makes an arm its own base, and no other arm differs from it in one key
- **Evidence:** tools/workflows/experiment.template.js#deriveArms
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-5
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
