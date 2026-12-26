# DEPL-dShippedRelease-21 deviation 793 — the conformance gate reads a not-installable kit in its other arms

**Serves:** deviation DEPL-dShippedRelease-21

- **Departs from:** `DEPL-dShippedRelease-21@rev-5` [S1]
- **Hand-off:** spec-to-code
- **Before:** `kit_factory.py --conform` gains one arm, `check_not_installable`
- **After:** it gains that arm; its `required` arm also reds a purpose that is blank, over one line or past `PURPOSE_BYTES`; and its two sibling-edge arms pass over a probe for a kit marked not installable
- **Cause:** builder discovery
- **Reason:** a blank purpose passed the schema, which AC1 calls a red; and once lib has a descriptor, each `resolve_kit_dir` call naming it reads as an undeclared edge, though no install holds lib and no `resolves` row could name it there
- **Evidence:** `tools/playbook/kit_factory.py#check_sibling_edges`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-21
- **Made-by:** lease-dShippedRelease
- **Origin:** written
