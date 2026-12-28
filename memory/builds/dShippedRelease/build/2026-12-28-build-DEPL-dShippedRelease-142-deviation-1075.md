# DEPL-dShippedRelease-142 deviation 1075 — a refused pin is printed in the pin's own words

**Serves:** deviation DEPL-dShippedRelease-142

- **Departs from:** `DEPL-dShippedRelease-142@rev-3` [2 S3, 6 AC3]
- **Hand-off:** spec-to-code
- **Before:** The line reads `pin refused` and a class such as `linear-history`.
- **After:** The line reads `pin refused` and why, as the pin words it: no merge the lander prepared is on the first-parent line of the commit. The verb's exit and the tree are as S3 says.
- **Cause:** builder discovery
- **Reason:** The pin at HEAD states no class. Its refusal is one line of words, which the close and `dispose-with-reason` print as they stand.
- **Evidence:** `tools/workflows/review_pin.py#read_landing_prior`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-142
- **Made-by:** lease-dShippedRelease
- **Origin:** written
