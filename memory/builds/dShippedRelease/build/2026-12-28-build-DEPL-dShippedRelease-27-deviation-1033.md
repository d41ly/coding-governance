# DEPL-dShippedRelease-27 deviation 1033 — each trust step names its hook, and the order row has its file

**Serves:** deviation DEPL-dShippedRelease-27

- **Departs from:** `DEPL-dShippedRelease-27@rev-7` [2]
- **Hand-off:** spec-to-code
- **Before:** S9 prints one line of the form `codex — trust step · <n> hook(s) · <command>`, while AC11 wants one per wired hook and AC12 wants the hook named; and its order row has a kind and no path.
- **After:** There is one line per hook, S9's form with the path of the hook after the command. The `codex-retrust` row holds a path, and its order file is written through `write_row_order` under the kind that DEPL-dShippedRelease-75 names. A row for the same hooks gives way to the new one.
- **Cause:** builder discovery
- **Reason:** Both criteria hold only so, and `govkit check` reads the path of every order row, so a row without one would stop it with a KeyError until DEPL-dShippedRelease-75 lands.
- **Evidence:** `tools/govkit/codex_targets.py#write_retrust_row`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-27
- **Made-by:** lease-dShippedRelease
- **Origin:** written
