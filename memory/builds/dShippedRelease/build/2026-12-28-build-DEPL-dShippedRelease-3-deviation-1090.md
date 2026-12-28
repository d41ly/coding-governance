# DEPL-dShippedRelease-3 deviation 1090 — the shipped hook is not wired into gov's own settings by this commit

**Serves:** deviation DEPL-dShippedRelease-3

- **Departs from:** `DEPL-dShippedRelease-3@rev-5` [4 Rollout]
- **Hand-off:** spec-to-code
- **Before:** Live at landing on gov: the first tag follows the first session after a landing record exists.
- **After:** The fragment, the host row and the cadence row ship, and .claude/settings.json and .claude/hook-packs.json are left as they were. Wiring the pack is one settings-merge.py call, owed after the landing.
- **Cause:** builder discovery
- **Reason:** The build's brief forbids wiring it into this checkout, whose sessions would cut a public tag from an unlanded tree.
- **Evidence:** `tools/runtime/session-tick.fragment.json#session-tick`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-3
- **Made-by:** lease-dShippedRelease
- **Origin:** written
