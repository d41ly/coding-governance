# TOOL-dOwnedPocket-1 deviation 2 — AC7's pinned 2.201 is already exceeded at the build base, since the main merge brought 2.202

**Serves:** deviation TOOL-dOwnedPocket-1

- **Departs from:** TOOL-dOwnedPocket-1@rev-1 [6. Acceptance criteria AC7]
- **Hand-off:** spec-to-code
- **Before:** AC7 reads KIT_MEMORY_TREE_VERSION above 2.201, PINNED at tools/memory-tree/check-memory-hygiene.sh@f498724c94cb:85, so a value above it shows the mint counted this run's landed range
- **After:** the run branch's merge of main at 5e16e090 (af391894) moved the line to KIT_MEMORY_TREE_VERSION=2.202 before this pass, so a value above 2.201 no longer shows the mint counted this range; the build pass leaves the line alone as section 3 says, and the discriminating figure is the value at af391894, 2.202
- **Cause:** builder discovery
- **Reason:** the spec was cut at base 70e4d30f; grep -n KIT_MEMORY_TREE_VERSION= tools/memory-tree/check-memory-hygiene.sh at the pass reads 85:KIT_MEMORY_TREE_VERSION=2.202, so AC7's Red-when cannot fire against the pinned figure
- **Evidence:** tools/memory-tree/check-memory-hygiene.sh@af391894:85; the blob f498724c94cb line 85 reads 2.201
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dOwnedPocket under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dOwnedPocket-1
- **Made-by:** lease-dOwnedPocket
- **Origin:** written
