# TOOL-aCountedHours-38 deviation 28 — two files the change needs stand outside the files-touched list

**Serves:** deviation TOOL-aCountedHours-38

- **Departs from:** TOOL-aCountedHours-38@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the list names the harness instructions and the harness, and no template and no hook
- **After:** tools/playbook/templates/harness-prompt.template.md declares the build-folder slot of both worktree sections, and the comment of .githooks/commit-msg states the new refusal
- **Cause:** builder discovery
- **Reason:** the renderer refuses a slot its template does not declare, and the hook comment said that a declaration can still widen
- **Evidence:** tools/playbook/templates/harness-prompt.template.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-38
- **Made-by:** lease-aCountedHours
- **Origin:** written
