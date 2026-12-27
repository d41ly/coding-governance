# Reuse scout: the seams the closing review's fix passes and the four largest units took

**Serves:** research TOOL-dIndexedDesign-46
**Caused-by:** TOOL-dIndexedDesign-46

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

The owner's request, 2026-12-26. The close owes a reuse probe that read the house index, and this build's four earlier scout returns name none.

## The brief

### Goal

Read the house index, then say for each behaviour below which existing seam of this repository it should extend, and whether the code as built extends that one. The build is done, so this grades the seams it took and chooses none of them.

### Items

1. A child process whose output is read under a time bound that a grandchild cannot outlive: `tools/memory-tree/design_lib.py#run_bounded`. Unit 46.
2. The units a blocked spec audit holds, one answer for two readers: `tools/memory-tree/gen_build_index.py#read_blocked_units`. Unit 16.
3. A budget row whose suite raised its assertion floor since the row last moved: `tools/run-gates/run-selftests.sh#scan_floor_drift`. Unit 16.
4. A definition of a symbol, told by language: `tools/memory-tree/tree_lib.py#check_symbol_defined`. Units 13 and 46.
5. Two units whose write sets meet: `tools/memory-tree/design_lib.py#derive_write_meet`, as `tools/memory-tree/plan_streams.py` and the overlap reader ask it. Units 2, 15 and 37.
6. Where a spec section ends, fenced text included: `tools/memory-tree/design_lib.py#scan_section_ends`. Units 9 and 46.

### Acceptance

Each item is answered by a seam with its path, or by the search that found none, and a second copy of a behaviour the tree already holds is named with both paths.

### Gates

None.

### Non-goals

No code, no spec, no record written, and no opinion on the design beyond the seam.

### Limitations

Read-only. The house index is read whole before any grep.
