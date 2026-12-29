# DEPL-dShippedRelease-28 deviation 1178 — the module tests the terminal proof itself, so a run past the core is refused too

**Serves:** deviation DEPL-dShippedRelease-28

- **Departs from:** `DEPL-dShippedRelease-28@rev-5` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** run_adopt tests the owner proof once, and the module relies on it, as its sibling does.
- **After:** core.py tests it before the dispatch, and adopt_declarations.py tests it again for a --rule, before it reads or writes anything.
- **Cause:** builder discovery
- **Reason:** The sibling says that a direct run skips the proof. Here that would let an agent rule by naming the other file, and the owner is to be the only one who rules.
- **Evidence:** `tools/playbook/adopt_declarations.py#run_verb`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-28
- **Made-by:** lease-dShippedRelease
- **Origin:** written
