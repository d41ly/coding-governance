# TOOL-dIndexedDesign-11 deviation 589 — no kit version line moves in this pass

**Serves:** deviation TOOL-dIndexedDesign-11

- **Departs from:** `TOOL-dIndexedDesign-11@rev-5` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** KIT_UNATTENDED_VERSION moves in this unit
- **After:** the version line is unmoved
- **Cause:** builder discovery
- **Reason:** A kit version line is the lander's to mint, as this unit's brief states, so a pass that moved one would mint a version no landing carries
- **Evidence:** tools/unattended/unattended.sh#KIT_UNATTENDED_VERSION
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-11
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
