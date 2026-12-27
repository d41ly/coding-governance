# DEPL-dShippedRelease-6 deviation 954 — a verify-signature value must hold its image

**Serves:** deviation DEPL-dShippedRelease-6

- **Departs from:** `DEPL-dShippedRelease-6@rev-6` [4, The values]
- **Hand-off:** spec-to-code
- **Before:** The verify-signature row admits words of the transport's characters and braces, or the empty value.
- **After:** Its pattern also demands {image} somewhere in the command, so a command that never names the image is refused at the policy file.
- **Cause:** builder discovery
- **Reason:** A command without it checks nothing about what is promoted, and a zero exit from it would promote an unsigned image.
- **Evidence:** `tools/integrations/engines/compose_systemd.py#check_signature`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-6
- **Made-by:** lease-dShippedRelease
- **Origin:** written
