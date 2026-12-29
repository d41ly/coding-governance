# TOOL-aNamedLanding-2 deviation 3 — the pass-order suite's range fixture is given the kits its leg loads

**Serves:** deviation TOOL-aNamedLanding-2

- **Departs from:** `TOOL-aNamedLanding-2@rev-1` [§7, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the new arm of `tools/unattended/check-pass-order.test.sh` reuses the range fixture as it stands
- **After:** `seed_range_fixture` seeds the memory-tree kit through `seed_fixture_kits`, one line, as `mkfixture` of the same suite does
- **Cause:** builder discovery
- **Reason:** without it the leg exits 2 before it grades anything, over the base and over this change alike, so no arm on that fixture could turn green, the older range arms included
- **Evidence:** the fixture alone, before the line: `the subject cache holds 0 commit(s) where history has 5`, exit 2; after it the new arms are green here and red over the base
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aNamedLanding-2 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-2
- **Made-by:** owner
- **Origin:** written
