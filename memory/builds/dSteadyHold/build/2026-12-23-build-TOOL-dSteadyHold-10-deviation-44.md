# TOOL-dSteadyHold-10 deviation 44 — the swapped template is refused, so the check reads the refusal by name

**Serves:** deviation TOOL-dSteadyHold-10

- **Departs from:** `TOOL-dSteadyHold-10@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** S3 and AC3 say the arm with the template's two slots swapped still reads bytes, and that the render differs from the pin
- **After:** the swap renders nothing, so the check wants output that differs from the pin and names handoff.py's refusal of the moved slot, and its label says so
- **Cause:** builder discovery
- **Reason:** derive_block_extents finds the fills in one slot order, so handoff.py exits 1 on the swapped template; the old check compared that error line to the pin and any crash would have passed it
- **Evidence:** tools/roles/handoff.py#derive_block_extents
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-10
- **Made-by:** lease-dSteadyHold
- **Origin:** written
