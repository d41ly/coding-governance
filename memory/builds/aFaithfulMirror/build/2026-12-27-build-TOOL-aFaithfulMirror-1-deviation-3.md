# TOOL-aFaithfulMirror-1 deviation 3 — step 1 of the plant also counts the parses

**Serves:** deviation TOOL-aFaithfulMirror-1

- **Departs from:** `TOOL-aFaithfulMirror-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** step 1 of the plant's table requires one version for the four pairings and nothing else, and S3 is observed by AC4 and by the timing of AC8
- **After:** step 1 clears the cache of `scan_static_names` before the four pairings, and requires as many cache misses as the closures hold distinct module texts, a number read from the files and above zero
- **Cause:** review finding
- **Reason:** finding M1 of the closing review's round 1. No standing check failed when the constant that makes one text parse once per process was replaced by the module's path
- **Evidence:** `tools/playbook/gov_tag.py#run_plant`; step 1 alone read red in a scratch clone with `mod` in place of `"<module>"` in `derive_module_closure`
- **Risk:** stricter
- **Approver:** author, the gov-builder fix pass of TOOL-aFaithfulMirror-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aFaithfulMirror-1
- **Made-by:** owner
- **Origin:** written
