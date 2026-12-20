# TOOL-dLeanLanding-4 deviation 4 — the suite holds no close fixture with demo-item and a counting bar, so the arms build one on region eight's tLn fixture

**Serves:** deviation TOOL-dLeanLanding-4

- **Departs from:** `TOOL-dLeanLanding-4@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** The fixture is the driver suite's close fixture: a scratch repository with a live run-state file, a DOD_EXTRA of demo-item:agent, and GATE_CMD a counting stub.
- **After:** The arms build it as build_ll_fixture over region eight's tLn fixture, a CLOSED unit whose every core item write_ln_dod_records meets, with demo-item in DOD_EXTRA and bar.sh appending to a starts file outside the repository; AC3's equality with the base's stdout was observed by a direct probe of both drivers, and its suite arm asserts one start, close OK and one announcement per met item.
- **Cause:** builder discovery
- **Reason:** No arm of the suite at the base names demo-item, and the tRun close fixture leaves four items unmet, so a close over it never reaches the bar under the early pass; the suite cannot run the base driver to compare stdout.
- **Evidence:** `tools/unattended/unattended.test.sh#build_ln_fixture`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dLeanLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLeanLanding-4
- **Made-by:** lease-dLeanLanding
- **Origin:** written
