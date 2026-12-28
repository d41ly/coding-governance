# DEPL-dShippedRelease-109 deviation 994 — a pin that refuses is unpinned, and one that fails is a dead probe

**Serves:** deviation DEPL-dShippedRelease-109

- **Departs from:** `DEPL-dShippedRelease-109@rev-6` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** read_pin_range spawns review_pin.py and reads base from its JSON line. Nothing is said of a pin that prints no such line.
- **After:** A refusal of the pin raises RangeUnpinned, and the close is held on unpinned with the words of the pin: no tip here, or a landing whose range writes no one run record. A pin that does not start, does not answer in time, exits otherwise or prints no base raises ValueError, dead probe, which the close and dispose-landing refuse, exit 2.
- **Cause:** builder discovery
- **Reason:** The pin is a process now, so it can fail where the read it replaces could not. A failure of the reader is no word on where the range starts and none on who wrote the field.
- **Evidence:** `tools/loop/deploy_items.py#read_pin_range`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-109
- **Made-by:** lease-dShippedRelease
- **Origin:** written
