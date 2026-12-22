# TOOL-aCountedHours-25 deviation 2 — a moved spec refuses the builder's handoff, not the prompt writer's that AC1 renders

**Serves:** deviation TOOL-aCountedHours-25

- **Departs from:** `TOOL-aCountedHours-25@rev-1` [6. Acceptance criteria / AC5]
- **Hand-off:** spec-to-code
- **Before:** the probes run on AC1's prompt writer handoff, and a changed spec the task was cut from exits 2 naming that fact's key
- **After:** no code change: AC5's second half is observed on a gov-builder handoff, which carries the spec's fact line itself; on the prompt writer's handoff both the pointer and the full prompt exit 0 after the spec moves, as at base
- **Cause:** builder discovery
- **Reason:** a prompt writer's work order quotes the destination's facts inside its input:work-order fence, and checkFactKeys reads only unfenced lines, so quoted facts are content; AC5 asks that the pointer form keep today's checks, and it does
- **Evidence:** tools/roles/spawn-guard.js#checkFactKeys
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-25
- **Made-by:** lease-aCountedHours
- **Origin:** written
