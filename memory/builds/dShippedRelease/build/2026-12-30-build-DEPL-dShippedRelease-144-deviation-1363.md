# DEPL-dShippedRelease-144 deviation 1363 — files beyond the list, by the build brief and by what the change needs

**Serves:** deviation DEPL-dShippedRelease-144

- **Departs from:** `DEPL-dShippedRelease-144@rev-6` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The list names the programs, the leg and its declarations, two help pages and the verbs guide.
- **After:** Written as well: the `[[inline]]` row in `tools/lib/kit.toml`, which the parity table of the resolver suite is read from, so that suite gains the note on the block alone; `tools/loop/README.md`, which states what each verb reads and prints; `help/ci-import.md`; the plant of a row whose kit is not installed in `tools/runtime/cadence.py`, of the printed recipe run to its end in `tools/govkit/kit_walk.py`, and of a skipped and a neutral job in `tools/integrations/ci_import.py`; and the files that are generated of these.
- **Cause:** builder discovery
- **Reason:** The parity rows moved to that descriptor with DEPL-dShippedRelease-21. The three plants are of the brief of this pass. No open unit holds any of the paths.
- **Evidence:** `tools/lib/kit.toml#path_key_py`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-144
- **Made-by:** lease-dShippedRelease
- **Origin:** written
