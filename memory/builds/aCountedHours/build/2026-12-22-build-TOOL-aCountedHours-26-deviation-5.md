# TOOL-aCountedHours-26 deviation 5 — frame prints through unit 25's one pointer function

**Serves:** deviation TOOL-aCountedHours-26

- **Departs from:** `TOOL-aCountedHours-26@rev-1` [4. Design / The verb]
- **Hand-off:** spec-to-code
- **Before:** render_pointer_prompt composes unit 25's render_pointer_line, and the line derivation moves out of main
- **After:** frame calls render_pointer_prompt(text), which unit 25 shipped outside main and which derives both lines from the text
- **Cause:** builder discovery
- **Reason:** the tree holds no render_pointer_line, and the function already does the whole job
- **Evidence:** tools/roles/handoff.py#render_pointer_prompt
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-26
- **Made-by:** lease-aCountedHours
- **Origin:** written
