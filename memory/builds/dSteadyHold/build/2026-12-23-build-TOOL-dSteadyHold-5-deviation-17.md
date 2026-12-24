# TOOL-dSteadyHold-5 deviation 17 — the 8.3 fixture sits on a volume that makes no short names

**Serves:** deviation TOOL-dSteadyHold-5

- **Departs from:** `TOOL-dSteadyHold-5@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC1's fixture is a long-named directory on a volume fsutil 8dot3name query reports as keeping 8.3 names
- **After:** the directory sat under D:/tmp, the only place fixtures may go, where fsutil reports creation disabled; fsutil file setshortname gave it the short name RUNNER~1, read back from cmd
- **Cause:** builder discovery
- **Reason:** the volume setting governs the automatic creation of short names, not a name set by hand, and the pre-fix code reds over this fixture as the held log does
- **Evidence:** tools/branch-reconcile/selftest.py#build_dir
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-5
- **Made-by:** lease-dSteadyHold
- **Origin:** written
