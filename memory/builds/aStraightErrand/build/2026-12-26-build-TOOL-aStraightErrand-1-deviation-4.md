# TOOL-aStraightErrand-1 deviation 4 — a refused commit's answer can open with lines above the last list

**Serves:** deviation TOOL-aStraightErrand-1

- **Departs from:** TOOL-aStraightErrand-1@rev-2 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The answer: the hook's output is cut to its last list of faults
- **After:** Where an entry of that list says its own lines are above, or no list prints, the refusing lines above come first
- **Cause:** builder discovery
- **Reason:** The branch guard and the commit-msg hook print their reason outside the list, so the cut alone named no fault
- **Evidence:** tools/roles/close_pass.py#derive_refusal
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aStraightErrand under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aStraightErrand-1
- **Made-by:** lease-aStraightErrand
- **Origin:** written
