# DEPL-dShippedRelease-72 deviation 839 — a node with no python stops a landing its queue could not be asked about

**Serves:** deviation DEPL-dShippedRelease-72

- **Departs from:** `DEPL-dShippedRelease-72@rev-3` [2, Scope S1]
- **Hand-off:** spec-to-code
- **Before:** The skip paths kept before admission are the three of DEPL-dShippedRelease-12 S6: claims off, no slug, no loop kit.
- **After:** The lander at HEAD had a fourth, no usable python launcher, which landed past the queue. It now stops as `refused`, exit 1, naming that cause. The three stay.
- **Cause:** builder discovery
- **Reason:** Without python nothing asks the queue and nothing can tell whether a loop kit is there, so landing on it is what the goal closes.
- **Evidence:** `tools/push-main.sh#check_queue_admission`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-72
- **Made-by:** lease-dShippedRelease
- **Origin:** written
