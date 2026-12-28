# DEPL-dShippedRelease-3 deviation 1085 — the hook pack is named session-tick, since packs run in the order of their fragments' paths

**Serves:** deviation DEPL-dShippedRelease-3

- **Departs from:** `DEPL-dShippedRelease-3@rev-5` [2 Scope S7, 4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The fragment is cadence-session.fragment.json, registered after session-binding.fragment.json.
- **After:** The fragment is session-tick.fragment.json, its pack session-tick, which sorts after the binding's.
- **Cause:** builder discovery
- **Reason:** settings-merge orders an event's rows by the fragment's path, so the spec's name put the tick ahead of the binding its lease needs. AC11's wiring check asks for the order.
- **Evidence:** `tools/settings-merge.py#set_pack_rows`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-3
- **Made-by:** lease-dShippedRelease
- **Origin:** written
