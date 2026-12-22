# TOOL-aCountedHours-26 deviation 7 — helpers the inventory leaves out

**Serves:** deviation TOOL-aCountedHours-26

- **Departs from:** `TOOL-aCountedHours-26@rev-1` [4. Design / Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory names no function that writes the prompt file, renders the caller refusal or runs a verb for the arm
- **After:** write_prompt_file is the shared tail of both render routes, renderFrameDeny composes the refusal for the hit and for the throw, and check_frame_cases and run_handoff_verb hold the arm's cases
- **Cause:** builder discovery
- **Reason:** each has two callers or keeps one function of the arm readable, and a copy in either route could drift
- **Evidence:** tools/roles/handoff.py#write_prompt_file
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-26
- **Made-by:** lease-aCountedHours
- **Origin:** written
