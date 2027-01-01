# TOOL-aGoodNeighbour-1 deviation 2 — the plant reaches the memory-tree directory through load_memory_tree, and step 4 edits a memory-tree module

**Serves:** deviation TOOL-aGoodNeighbour-1

- **Departs from:** TOOL-aGoodNeighbour-1@rev-1 [§4]
- **Hand-off:** spec-to-code
- **Before:** the plant finds the shipped memory-tree modules by calling resolve_memory_tree, and step 4 does not name the module that worktree one edits.
- **After:** the plant takes the directory of the module load_memory_tree answers, which resolve_memory_tree finds, and in step 4 worktree one edits its tree_lib.py.
- **Cause:** builder discovery
- **Reason:** section 7 wants every step red with the BASE tag_index.py, which holds no resolve_memory_tree, so a plant calling it would stop before step 1. An edit of fixture_tags.py in step 4 leaves equal memory-tree bytes and a collector that sorts first, and the BASE then derives the right version, so that step held on it.
- **Evidence:** two runs of the neighbour-kit plant over the BASE tag_index.py on 2026-12-27, step 4 held in the first and FAILED in the second, printed in the acceptance ledger.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aGoodNeighbour under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aGoodNeighbour-1
- **Made-by:** lease-aGoodNeighbour
- **Origin:** written
