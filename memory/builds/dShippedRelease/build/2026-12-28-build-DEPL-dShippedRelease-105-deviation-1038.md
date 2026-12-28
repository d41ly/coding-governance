# DEPL-dShippedRelease-105 deviation 1038 — every refusal after the write is told apart from one before it

**Serves:** deviation DEPL-dShippedRelease-105

- **Departs from:** `DEPL-dShippedRelease-105@rev-5` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** A swap whose override is written and whose restart fails exits 5.
- **After:** So does any swap that is written and whose image does not run, for one a compose file that does not take its image from GOV_IMAGE. A swap after which nothing could say what runs exits 4, its line with swap written in it: a daemon that fell silent, and a service that release.engine.compose-systemd.<environment>.service does not name.
- **Cause:** builder discovery
- **Reason:** Exit 2 reads as nothing swapped, so no refusal after the write may keep it. Where the engine cannot tell, a red would roll back a first deployment that may well run, and DEPL-dShippedRelease-77 has the next tick find that deployment once the key is set.
- **Evidence:** `tools/integrations/engines/compose-systemd-host.sh#print_answer`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-105
- **Made-by:** lease-dShippedRelease
- **Origin:** written
