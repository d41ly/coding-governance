# TOOL-dGradedGrowth-5 deviation 5 — the positional-handed rows are read off the plant's own CLI and not through run_selftest

**Serves:** deviation TOOL-dGradedGrowth-5

- **Departs from:** `TOOL-dGradedGrowth-5@rev-1` [§4 How each kind is run, AC2]
- **Hand-off:** spec-to-code
- **Before:** a `python -c` run keeps the `positional-handed` lines of `SELFTEST_ROWS` and calls `run_selftest`, each row printing `arm ok` or `arm FAIL`
- **After:** a probe runs `gov_tag.py --fixture --plant positional-handed` once per break and compares its exit and output with each row's own two fields, the test `run_selftest` makes, printing `ok` or `FAIL`
- **Cause:** builder discovery
- **Reason:** the dispatch forbids a self-test suite in a pass, and calling the function its flag calls is the same run by another spelling
- **Evidence:** `tools/playbook/positional.py#run_selftest`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-5
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
