# TOOL-dIndexedDesign-47 deviation 636 — the clause of unit 41 AC2 left standing is the one for the folded fail 9 site

**Serves:** deviation TOOL-dIndexedDesign-47

- **Departs from:** `TOOL-dIndexedDesign-47@rev-2` [§2 S2]
- **Hand-off:** spec-to-code
- **Before:** S2 leaves unchanged the clause of unit 41 AC2 for the folded `fail 31` site
- **After:** the ledger note leaves unchanged the clause of AC2 for the folded `fail 9` site, the one that criterion names
- **Cause:** builder discovery
- **Reason:** TOOL-dIndexedDesign-41 at rev-4 found the `fail 31` pair already one site and folded the `fail 9` pair instead, so its AC2 holds no `fail 31` clause
- **Evidence:** `tools/unattended/unattended.sh#check_run_markers`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-47
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
