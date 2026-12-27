# DEPL-dShippedRelease-53 deviation 871 — the setter's absent arm was already built

**Serves:** deviation DEPL-dShippedRelease-53

- **Departs from:** `DEPL-dShippedRelease-53@rev-5` [2, S2]
- **Hand-off:** spec-to-code
- **Before:** `set_landing_field` gains an absent arm: exit 1, `landing — <sha8> · absent`, nothing written.
- **After:** The setter's code is unchanged, since it already does that at the base. Its header comment now states it and names `write_landing_record` as the one creator, and the new case asserts that the ref stays absent.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-1 built the arm with `print_landing_change`, whose `CHANGE_EXITS` gives `absent` exit 1.
- **Evidence:** `tools/unattended/unattended.sh#set_landing_field` and `tools/loop/deploy_items.py#print_landing_change`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-53
- **Made-by:** lease-dShippedRelease
- **Origin:** written
