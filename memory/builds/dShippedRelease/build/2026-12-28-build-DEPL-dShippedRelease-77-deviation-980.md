# DEPL-dShippedRelease-77 deviation 980 — systemd answers on this node, and its reply for a missing unit is observed

**Serves:** deviation DEPL-dShippedRelease-77

- **Departs from:** `DEPL-dShippedRelease-77@rev-8` [4, Evidence]
- **Hand-off:** spec-to-code
- **Before:** That systemctl show answers for a unit that does not exist, with LoadState=not-found and an empty Environment, is UNVERIFIED on this node, which has no systemd.
- **After:** Observed: the Linux of this node runs systemd as its first process, and it gave that reply. The host script sent there exits 4 for the missing unit and prints none for a loaded one with no GOV_IMAGE. The shipped text states the behaviour with no mark.
- **Cause:** builder discovery
- **Reason:** The sentence is what lets an empty Environment never pass for an empty deployment, and a mark that says nobody saw it would be false.
- **Evidence:** `tools/integrations/engines/compose-systemd-host.sh#read_systemd_state`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-77
- **Made-by:** lease-dShippedRelease
- **Origin:** written
