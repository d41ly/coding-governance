# TOOL-aDatedDelegate-1 deviation 1 — two run-gates texts still call the shipped rows the ones the version-bump rule reads, and the spec does not list them

**Serves:** deviation TOOL-aDatedDelegate-1

- **Departs from:** TOOL-aDatedDelegate-1@rev-1 [4]
- **Hand-off:** spec-to-code
- **Before:** section 4 of the spec, under The texts, lists every text that states the measured set, and Files touched names no path under `tools/run-gates/`.
- **After:** the six listed texts are changed, and two more are left as they were: the held-tier paragraph of `tools/run-gates/README.md` and the selection comment of `tools/run-gates/run-gates.sh` each say that `govkit.py shipped --epoch` prints what the version-bump rule reads. The rule now reads those rows and the declared delegates.
- **Cause:** builder discovery
- **Reason:** both files are outside the paths this unit declared, and the selection they describe did not change, so the pass leaves them to a unit that holds that kit.
- **Evidence:** `git grep -n 'shipped --epoch' -- tools/run-gates`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aDatedDelegate under build.divergence proceed-recorded
- **Follow-through:** gap run-gates-measured-set-text
- **Caused-by:** TOOL-aDatedDelegate-1
- **Made-by:** owner
- **Origin:** written
