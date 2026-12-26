# DEPL-dShippedRelease-103 deviation 855 — the exit row's key already stands, so S1 gains its plant alone

**Serves:** deviation DEPL-dShippedRelease-103

- **Departs from:** `DEPL-dShippedRelease-103@rev-3` [2, S1]
- **Hand-off:** spec-to-code
- **Before:** S1 states the key of an exit row, since DEPL-dShippedRelease-71 states no match for it.
- **After:** The key was built by DEPL-dShippedRelease-71 for `refused` and `owner`, and by DEPL-dShippedRelease-93 for `landed`. This pass adds the plant `exit-key` over all three and moves no line of the match.
- **Cause:** builder discovery
- **Reason:** The spec was cut before DEPL-dShippedRelease-71 was folded, and its section 1 and its Evidence read the older text.
- **Evidence:** `tools/loop/deploy_items.py#read_queue_entries`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-103
- **Made-by:** lease-dShippedRelease
- **Origin:** written
