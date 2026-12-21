# TOOL-dWellOiledMachine-93 deviation 933 — the arm paths join the write set in the spec-head leg reader, which both unit-record paths read

**Serves:** deviation TOOL-dWellOiledMachine-93

- **Departs from:** TOOL-dWellOiledMachine-93@rev-4 [§2 S3]
- **Hand-off:** spec-to-code
- **Before:** S3 widens `writes` in `collect()`'s unit entry in `tools/memory-tree/gen_build_index.py`.
- **After:** `design_lib.extract_spec_head` builds the write set: `read_spec_writes(text)`, then each `read_spec_arm_lines(text)` line's suite path, which is the text between `New arm:` and the first ` · ` with backticks stripped, without repeats. None stays None. `gen_build_index.parse_spec_text` reads `writes` and `consumes` through `extract_spec_head`. `read_spec_writes` is unchanged and still reads Files touched alone.
- **Cause:** builder discovery
- **Reason:** since this spec's base, TOOL-dTotalRecall-23 S4 has split the unit entry. `collect` reads each unchanged spec's `spec-head` leg row, which `design_lib.extract_spec_head` produces and which carries no spec text, and it reads a changed spec through `parse_spec_text`. Making the join in `gen_build_index.py` alone would make a leg row and a text read of one spec give two write sets. The leg row's version is derived from `design_lib.py`'s closure bytes, so this change invalidates the old rows.
- **Evidence:** `tools/memory-tree/tree_lib.py` `LEG_READERS["spec-head"]` and `load_leg_reader`; `gen_build_index.read_spec_unit`; a `python -c` probe in which `extract_spec_head` over spec 68 holds `tools/runtime/selftest.py` and `read_spec_writes` does not; `gen_build_index.py --write`, after which step 8 of this build's build order reads `no`.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-93, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
