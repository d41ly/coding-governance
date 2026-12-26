# PLAY-aKeenWhetstone-2 deviation 4 — a hunk that only adds code is reached through the new side

**Serves:** deviation PLAY-aKeenWhetstone-2

- **Departs from:** PLAY-aKeenWhetstone-2@rev-1 [§4]
- **Hand-off:** spec-to-code
- **Before:** a changed or removed old code line counts as proven only when an old run reached it; the text says nothing of a hunk with no old line.
- **After:** a hunk that adds code and removes none counts as reached when a run of the new code executed one of its added lines; a file that is not Python counts as reached when a run opened it, and a shell or JavaScript file never does.
- **Cause:** builder discovery
- **Reason:** over a pure addition the rule of section 4 has nothing to judge and passes, so code no command runs would read as reached, which is the bug class fixture-passes-by-finding-nothing.
- **Evidence:** a fixture commit that adds an unused function reads unproven, naming the first added line. (DERIVED from the builder's probe, node a, 2026-12-26)
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aKeenWhetstone under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** PLAY-aKeenWhetstone-2
- **Made-by:** lease-aKeenWhetstone
- **Origin:** written
