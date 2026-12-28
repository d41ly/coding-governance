# TOOL-aHonedEdge-2 deviation 5 — two functions the inventory does not list

**Serves:** deviation TOOL-aHonedEdge-2

- **Departs from:** `TOOL-aHonedEdge-2@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the inventory names ten functions of measure.py and no new one of prove.py
- **After:** measure.py also has derive_over, the limits one file passes, and prove.py has render_plain, the control-character rule taken out of render_line
- **Cause:** builder discovery
- **Reason:** the limits are graded in one place, and measure.py replaces control characters by the rule of prove.py and not by a copy of its pattern
- **Evidence:** tools/improve/prove.py#render_plain
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-2
- **Made-by:** lease-aHonedEdge
- **Origin:** written
