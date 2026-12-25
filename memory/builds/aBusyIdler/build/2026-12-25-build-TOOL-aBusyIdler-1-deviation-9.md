# TOOL-aBusyIdler-1 deviation 9 — the close folds all its deviation records in one act

**Serves:** deviation TOOL-aBusyIdler-1

- **Departs from:** `TOOL-aBusyIdler-1@rev-4` [4. Design, The rule, as the verbs guide will state it]
- **Hand-off:** spec-to-code
- **Before:** the quoted close bullet sends each deviation record to a folder by its own `Hand-off:` line: a `spec-to-code` one to the spec writer, a `spec-revised` one to `build_records.py fold`
- **After:** the quoted close bullet reads as `tools/unattended/VERBS.template.md` does: `build_records.py fold` is run once over all the commit's records, and where it declines any, it folds none, and the spec writer folds all in one rev bump and one revision-log line
- **Cause:** review finding
- **Reason:** item 1 of the closing review, round 2: a `spec-revised` record folded first moves the header, and the leg then no longer names the unfolded `spec-to-code` one
- **Evidence:** `tools/unattended/VERBS.template.md`
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of aBusyIdler under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-1
- **Made-by:** owner
- **Origin:** written
