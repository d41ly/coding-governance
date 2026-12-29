# DEPL-dShippedRelease-16 deviation 1148 — the wiring functions are called in the mode and refuse there, so the order holds their commands

**Serves:** deviation DEPL-dShippedRelease-16

- **Departs from:** `DEPL-dShippedRelease-16@rev-4` [2 Scope S2]
- **Hand-off:** spec-to-code
- **Before:** The wiring, the unwiring and the hole probes are declined by _rerender_on before their functions are called.
- **After:** In the mode update calls run_fragment_merges, remove_wired_fragments and run_hole_probes, and each names what it left with the command that runs it. run_target_argv answers a refusal at exit 1 to a caller that did not decline first.
- **Cause:** builder discovery
- **Reason:** A call declined before the function leaves its subject and its command off the report, which AC1 and S7 want.
- **Evidence:** `tools/govkit/govkit.py#run_fragment_merges`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-16
- **Made-by:** lease-dShippedRelease
- **Origin:** written
