# DEPL-dBlankedReceipt-2 deviation 4 — two further tables already declare their keys in tuples govkit cannot import

**Serves:** deviation DEPL-dBlankedReceipt-2

- **Departs from:** `DEPL-dBlankedReceipt-2@rev-2` [4. Design, Data model]
- **Hand-off:** spec-to-code
- **Before:** section 4 says three tables already have a declared tuple (upgrade, outcome.probe, files) and builds those entries from them, never retyped
- **After:** those three are built from STEP_KEYS, OUTCOME_PROBE_KEYS and FORK_RULE_KEYS; drive and ledger, whose keys render_playbook.py DRIVE_FIELDS and legacy_ledger.py LEDGER_FIELDS also declare, are spelled in DESCRIPTOR_KEYS and graded against those readers by S4
- **Cause:** builder discovery
- **Reason:** govkit imports neither module and DESCRIPTOR_KEYS is built at import, so importing the playbook renderer or the gov-internal lib into the deployer to read two tuples would couple its load to two other kits; S4's reader check reds any declared drive or ledger key its reader stops spelling, and arm 3e reds a key a descriptor adds that the declaration lacks
- **Evidence:** tools/playbook/render_playbook.py#DRIVE_FIELDS
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-2
- **Made-by:** lease-dBlankedReceipt
