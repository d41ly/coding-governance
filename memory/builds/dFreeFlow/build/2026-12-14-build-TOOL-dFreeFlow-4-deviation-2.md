# TOOL-dFreeFlow-4 deviation 2 — the facts verb reads the new key, so the workflows suite's DBR92 tree commits it, a path the files-touched list omits

**Serves:** deviation TOOL-dFreeFlow-4

- **Departs from:** `TOOL-dFreeFlow-4@rev-2` [Files touched]
- **Hand-off:** spec-to-code
- **Before:** §4 Files touched lists the roles kit, the policy kit's catalogue and presets, the mirror, the key's reference page and help/roles.md, and no file of the workflows kit; §3 has the unit harness take the reference line with no edit.
- **After:** the pass also edits `tools/workflows/unattended-build.test.sh`: its TOOL-dBoundRoles-92 arm commits `roles.handoff-inputs = "content"` on `main` in its scratch tree before it runs `handoff.py facts`; the harness itself is not edited.
- **Cause:** builder discovery
- **Reason:** `print_input_facts` reads the key through `read_policy_setting`, which refuses in that arm's tree with no commit, so `facts` exits 1 there; and under `reference` the arm's subject, a brief holding `## Task` handed as fenced content, never reaches the prompt, so its third row reds. Its subject is copied content, the S8 rule.
- **Evidence:** in a replica of the arm's tree, `handoff.py facts --build tBFix --unit A-tBFix-1 --input prompt=... --input spec=...` exited 1 printing `roles.handoff-inputs — the policy reader refused: ... refs/heads/main names no commit`; with the policy commit it printed the brief inside a five-backtick fence.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-4
- **Made-by:** lease-dFreeFlow
