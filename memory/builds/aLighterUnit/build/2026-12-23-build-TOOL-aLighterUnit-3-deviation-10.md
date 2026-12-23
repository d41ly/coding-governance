# TOOL-aLighterUnit-3 deviation 10 — the help page says how to undo a fold, because the ask of the close still names a fold commit to revert

**Serves:** deviation TOOL-aLighterUnit-3

- **Departs from:** `TOOL-aLighterUnit-3@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the design names no reader of a fold as a commit of its own
- **After:** the deviation help page tells the owner to undo a fold by hand in the spec and not to revert the commit that carries it; the text the driver writes into the ask is left as it is
- **Cause:** builder discovery
- **Reason:** a fold now rides a records commit that also holds the next unit's dispatch, so reverting that commit undoes both, and the brief leaves the driver to a sibling session
- **Evidence:** `tools/unattended/unattended.sh#write_deviation_asks`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-3
- **Made-by:** owner
- **Origin:** written
