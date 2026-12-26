# DEPL-dShippedRelease-10 deviation 782 — S1's type word is a list for one key

**Serves:** deviation DEPL-dShippedRelease-10

- **Departs from:** `DEPL-dShippedRelease-10@rev-8` [S1]
- **Hand-off:** spec-to-code
- **Before:** S1 says each field carries one `type`, one of `text`, `list`, `table`, `rows` or `bool`.
- **After:** a field's `type` is one of those words or a list of them, and `toolchain` alone declares `["list", "table"]`.
- **Cause:** builder discovery
- **Reason:** the runtime kit declares `[toolchain] node`, the floor, as a table and every other kit declares the key as a list, and `conformance.py` reads both forms, so one word reds a landed descriptor.
- **Evidence:** `tools/runtime/conformance.py#check_toolchain`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-10
- **Made-by:** lease-dShippedRelease
- **Origin:** written
