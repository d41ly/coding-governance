# DEPL-dShippedRelease-31 deviation 810 — the record-kind view and its render move with the two new rows

**Serves:** deviation DEPL-dShippedRelease-31

- **Departs from:** `DEPL-dShippedRelease-31@rev-5` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists `tools/memory-tree/record-kinds.toml` alone for S4
- **After:** `tools/memory-tree/HYGIENE.template.md` and its render `memory/HYGIENE.md` moved too, each re-rendered by its own writer
- **Cause:** builder discovery
- **Reason:** the template holds the registry's generated region, which the `record-kinds` leg compares byte for byte with what `--write` writes
- **Evidence:** `tools/memory-tree/record_kinds.py#write_kind_region`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-31
- **Made-by:** lease-dShippedRelease
- **Origin:** written
