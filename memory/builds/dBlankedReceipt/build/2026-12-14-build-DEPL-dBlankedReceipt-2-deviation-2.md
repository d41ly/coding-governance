# DEPL-dBlankedReceipt-2 deviation 2 — a fifth key read by nothing, [config] owner, disposed DOC_ONLY

**Serves:** deviation DEPL-dBlankedReceipt-2

- **Departs from:** `DEPL-dBlankedReceipt-2@rev-2` [4. Design, The defect, measured]
- **Hand-off:** spec-to-code
- **Before:** section 4 measures four keys read by nothing (why_two_ids, requires_config_first, delegate, fallback) and its inventory gives every [config] key the reader govkit.py
- **After:** [config] owner, spelled by nine descriptors, is read by no tracked tool; it is declared DOC_ONLY by the disposition rule's rule 2 and recorded in the acceptance ledger
- **Cause:** builder discovery
- **Reason:** no tool reads config.owner: govkit, step_gate and check-kit-placeholders read only the key lists, defaults and file; its value names, for a person, the kit that owns a shared conf file, so it is a note and rule 2 takes it; rule 3 would strip nine descriptors and bump eight kits for no reader, the cost section 4 rejected for why_two_ids
- **Evidence:** tools/govkit/govkit.py#DESCRIPTOR_KEYS
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-2
- **Made-by:** lease-dBlankedReceipt
