# TOOL-dIndexedDesign-32 deviation 609 — unit 8 already admitted both kinds, so fork moves between the lists

**Serves:** deviation TOOL-dIndexedDesign-32

- **Departs from:** `TOOL-dIndexedDesign-32@rev-6` [§2 S1 S2, §4 Evidence]
- **Hand-off:** spec-to-code
- **Before:** S1 and S2 add both tokens to a head of `spec-audit`, `diff-review`, `log` and `research`, and the Evidence quotes that head
- **After:** the head already held `feature-design` and `fork`, beside `coverage-lens` and `seams`; `feature-design` stays there and `fork` moves out of it into `TYPED_RECORD_KINDS`, so each token stands once
- **Cause:** builder discovery
- **Reason:** TOOL-dIndexedDesign-8 landed both tokens as untyped kinds, its own criteria having no population without them, and named this unit as the one that types fork
- **Evidence:** `tools/memory-tree/tree_lib.py#RECORD_KIND_TOKENS`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-32
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
