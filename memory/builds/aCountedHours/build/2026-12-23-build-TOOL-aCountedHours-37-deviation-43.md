# TOOL-aCountedHours-37 deviation 43 — the sweep asks the owner line before the process id

**Serves:** deviation TOOL-aCountedHours-37

- **Departs from:** TOOL-aCountedHours-37@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** step 2 of a run with --at removes each copy whose process no longer runs
- **After:** it removes such a copy only where the owner line in the copy's git dir names this shell install, machine and user; a copy with another line, or with none, stays and is named
- **Cause:** review finding
- **Reason:** closing review M1: kill -0 also fails for a live process this shell cannot see, so the sweep could delete the tree of a running check
- **Evidence:** tools/run-gates/pass-legs.sh and tools/run-gates/run-gates.test.sh
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-37
- **Made-by:** lease-aCountedHours
- **Origin:** written
