# DEPL-dShippedRelease-126 deviation 1269 — a row that names the kit filling its value names it in two fields, as an adapter row does

**Serves:** deviation DEPL-dShippedRelease-126

- **Departs from:** `DEPL-dShippedRelease-22@rev-10` [2 Scope, S9]
- **Hand-off:** spec-to-code
- **Before:** A `[[selects]]` row carries `filled-by`, the kit home and the file in one string, and a value of another shape is a LoopError.
- **After:** It carries `kit` and `anchor`, handed to `resolve_kit_dir` as they stand. One without the other, and either of another shape, is a LoopError. The refusal reads `which <anchor> of the <kit> kit fills`. Every other row answers as before.
- **Cause:** builder discovery
- **Reason:** The one string is a path of a kit in a shipped file, which `tools/check-install-prefix.sh` refuses with no waiver, since it resolves to nothing at another prefix.
- **Evidence:** tools/loop/guard.py#check_expansion_value
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-126
- **Made-by:** lease-dShippedRelease
- **Origin:** written
