# TOOL-dFreeFlow-2 widen 3 — date-cutoffs widened

**Serves:** widen TOOL-dFreeFlow-2

- **Population:** date-cutoffs
- **Keys:** `.memory-tree.conf	DEVIATION_BUILDS_CUTOFF`
- **Reason:** TOOL-dFreeFlow-2 adds the conf key DEVIATION_BUILDS_CUTOFF=2026-12-14, which arms the deviation join's cutoff population over every build opened on or after it; the row is listed ahead of the unit's pass, as FORK_RECORD_CUTOFF was under its widen-52
- **Caused-by:** TOOL-dFreeFlow-2
