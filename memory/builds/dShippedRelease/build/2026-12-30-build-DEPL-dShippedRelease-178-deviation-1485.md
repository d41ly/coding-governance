# DEPL-dShippedRelease-178 deviation 1485 — files and names beyond the spec's lists

**Serves:** deviation DEPL-dShippedRelease-178

- **Departs from:** `DEPL-dShippedRelease-178@rev-1` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The list names five files, neither `tools/govkit/selftest.py` nor the symbol index, and the inventory names five functions, two of them inside the program.
- **After:** `tools/govkit/selftest.py` holds an arm for each finding of the program's census, and one git read of it goes through `run_gov_git`. `memory/map/generated/symbols.json` is rendered again. `offer.py` also gains `read_imported`, `derive_named`, `test_loader`, `read_module`, `read_report_modules`, `load_row_fixture`, `build_reader_tree`, `build_reader_gov` and the table `REPORT_BREAKS`.
- **Cause:** builder discovery
- **Reason:** The brief hands this pass the suite's red of the leg `encoding posture`. The plants of the census run in no leg of their own, so without the arms a census that stopped finding them would stay green.
- **Evidence:** `tools/govkit/offer.py#read_report_modules`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-178
- **Made-by:** lease-dShippedRelease
- **Origin:** written
