# DEPL-dShippedRelease-28 deviation 1179 — an accept renders before it records, so the ruling is the last thing written

**Serves:** deviation DEPL-dShippedRelease-28

- **Departs from:** `DEPL-dShippedRelease-28@rev-5` [2 S4]
- **Hand-off:** spec-to-code
- **Before:** The overlay is written with the ruling as its record, both are staged, and then the render runs.
- **After:** The overlay is written and staged, the render runs, and the ruling comes last. A refusal of the render or of the record door puts the overlay, its index line and the render back.
- **Cause:** builder discovery
- **Reason:** With the ruling first, a run that dies before the render leaves a ruled key that no later run may touch. With it last, a run that dies anywhere leaves a key with no ruling, and the same accept finishes it.
- **Evidence:** `tools/playbook/adopt_declarations.py#write_overlay_rows`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-28
- **Made-by:** lease-dShippedRelease
- **Origin:** written
