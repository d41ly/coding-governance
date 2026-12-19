# TOOL-dQuickFold-5 deviation 4 — the digit-boundary records are 7 and 71, since 7 and 17 cannot red without the lookarounds

**Serves:** deviation TOOL-dQuickFold-5

- **Departs from:** `TOOL-dQuickFold-5@rev-1` [§4 §6 AC5]
- **Hand-off:** spec-to-code
- **Before:** the digit-boundary and partial cases fold records 7 and 17 against a log naming deviation-17, and AC5 says the stem search without its digit lookarounds then prints FAIL fold · digit-boundary
- **After:** the two cases use records 7 and 71 against a log naming deviation-71, and the needle reads names ...-deviation-71 and not ...-deviation-7, so the staged break reds digit-boundary and partial
- **Cause:** builder discovery
- **Reason:** the stem of deviation-7 is no substring of the stem of deviation-17, so a plain substring search reads record 7 as unnamed either way and the case stays green under the break; the trap is a stem that is a prefix of a named one, which 7 is of 71
- **Evidence:** tools/memory-tree/build_records.py#check_fold_plant
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dQuickFold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dQuickFold-5
- **Made-by:** lease-dQuickFold
