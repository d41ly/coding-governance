# DEPL-dShippedRelease-53 deviation 870 — the record copies a red's patch key only where this node filed that patch

**Serves:** deviation DEPL-dShippedRelease-53

- **Departs from:** `DEPL-dShippedRelease-53@rev-5` [2, S1]
- **Hand-off:** spec-to-code
- **Before:** A `RED` gives `core: red` and `patch-key` from `derive_red_key(sha)`, whoever filed it.
- **After:** `derive_core_fields` copies `core: red` always, and `patch-key` only where `read_patch_receipt` finds this node's receipt. Otherwise the key stays `-` until `deploy.core` files and sets it.
- **Cause:** builder discovery
- **Reason:** `read_core_settlement` reads the record's `patch-key` as the proof of a filing. A bar that turns red while the walk goes on to the record would leave a key nobody filed, so an unfiled red would read `open · filed` and an exception would settle it, which DEPL-dShippedRelease-13 S9 forbids. On the walk `deploy.core` files first, so AC2 reads as written.
- **Evidence:** `tools/loop/deploy_items.py#derive_core_fields` and `tools/loop/deploy_items.py#read_core_settlement`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-53
- **Made-by:** lease-dShippedRelease
- **Origin:** written
