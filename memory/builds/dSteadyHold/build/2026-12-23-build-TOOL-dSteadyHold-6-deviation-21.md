# TOOL-dSteadyHold-6 deviation 21 — AC2's check reads the population fixture, not the AC4 fixture

**Serves:** deviation TOOL-dSteadyHold-6

- **Departs from:** `TOOL-dSteadyHold-6@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC2 runs check_time_classes(sch, fx) over the AC4 fixture
- **After:** it is observed over build_sentinel_model's fixture, the one the arm passes, and the AC4 class fixture is observed through read_class_values
- **Cause:** builder discovery
- **Reason:** check_time_classes reads the public times and their differences, which only the population fixture carries
- **Evidence:** tools/runlog/selftest.py#check_time_classes
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-6
- **Made-by:** lease-dSteadyHold
- **Origin:** written
