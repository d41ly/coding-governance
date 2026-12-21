# DEPL-dBlankedReceipt-2 deviation 5 — a reader whose kit is absent from the tree is counted, not graded

**Serves:** deviation DEPL-dBlankedReceipt-2

- **Departs from:** `DEPL-dBlankedReceipt-2@rev-2` [4. Design, check_descriptor_keys]
- **Hand-off:** spec-to-code
- **Before:** each reader other than DOC_ONLY is resolved against derive_tool_root(root) and must exist and spell its key, and arm 3e notes three counts
- **After:** a reader whose first path segment below the tool root is absent from the tree is skipped and collected in an optional ungraded list; arm 3e's note adds that count and names the paths, and over gov the list is empty
- **Cause:** builder discovery
- **Reason:** govkit's selftest builds minimal scratch govs holding govkit and one demo kit and asserts selfcheck green over them; grading every reader there reds each one, and copying the readers in would red selfcheck's surface arm, which refuses a tracked path no entry claims; AC5's missing reader sits in the govkit kit's present directory and is still named
- **Evidence:** tools/govkit/govkit.py#check_descriptor_keys
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-2
- **Made-by:** lease-dBlankedReceipt
