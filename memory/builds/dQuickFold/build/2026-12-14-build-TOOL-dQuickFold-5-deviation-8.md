# TOOL-dQuickFold-5 deviation 8 — §3 cites the build method's M4 by its positional name, which the positional leg reds

**Serves:** deviation TOOL-dQuickFold-5

- **Departs from:** `TOOL-dQuickFold-5@rev-2` [§3]
- **Hand-off:** spec-to-code
- **Before:** §3 cites the build method's spec-audit section by its section number, not its alias row tag
- **After:** §3 cites the build method by the alias row tag `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it`
- **Cause:** design defect
- **Reason:** the pass legs over unit 5 redded the positional leg on the spec: a positional citation must be a path#symbol, a blob-pinned line or the alias row tag
- **Evidence:** tools/playbook/positional.py
- **Risk:** editorial
- **Approver:** author, the main loop of dQuickFold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dQuickFold-5
- **Made-by:** lease-dQuickFold
