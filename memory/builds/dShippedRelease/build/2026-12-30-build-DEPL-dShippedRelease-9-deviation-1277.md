# DEPL-dShippedRelease-9 deviation 1277 — the render refuses a marker inside a purpose itself, since the region writer reads a line's start alone

**Serves:** deviation DEPL-dShippedRelease-9

- **Departs from:** `DEPL-dShippedRelease-9@rev-6` [2 Landed, 2 S5, 5]
- **Hand-off:** spec-to-code
- **Before:** `set_region` refuses a body holding its own marker, so a `purpose` that holds one is refused by it.
- **After:** `build_runbook_region` refuses a body that holds either marker anywhere, before `set_region` is called. `set_region` refuses a body line that begins with a marker, and a purpose sits inside a table row.
- **Cause:** builder discovery
- **Reason:** AC5 asks for the refusal, and `set_region` as it stands would have written the row.
- **Evidence:** tools/playbook/render_playbook.py#build_runbook_region
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-9
- **Made-by:** lease-dShippedRelease
- **Origin:** written
