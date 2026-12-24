# TOOL-dMendedMail-16 deviation 13 — two fixture helpers the inventory does not name

**Serves:** deviation TOOL-dMendedMail-16

- **Departs from:** `TOOL-dMendedMail-16@rev-1` [4. Design, Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory names four python functions and the eleven plants
- **After:** two more functions are defined: `build_limit_root` in `tools/loop/termination.py`, which makes the scratch tool root the first two plants read, and `build_ih_laps` in `tools/unattended/unattended.test.sh`, which seeds the fixture of the driver's new lap block
- **Cause:** builder discovery
- **Reason:** the scratch root has to hold a copy of each script the definition's own limits name beside the planted one, or those limits stop resolving and the plant reports findings that are not its own; and the lap block builds its fixture twice. The risk is additive, since both serve fixtures alone.
- **Evidence:** `tools/loop/termination.py`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedMail under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedMail-16
- **Made-by:** lease-dMendedMail
- **Origin:** written
