# DEPL-dShippedRelease-3 deviation 1089 — the answer to a kits-cut item is read by a new verb, and it holds every cadence

**Serves:** deviation DEPL-dShippedRelease-3

- **Departs from:** `DEPL-dShippedRelease-3@rev-5` [2 Scope S5 S6]
- **Hand-off:** spec-to-code
- **Before:** owner-cut cuts once its item reads cut. The text names no reader of an answer, and does not say what a tick does with the retry item of a refused push.
- **After:** owner_items.py read prints each item of a kind and build with its answer. A tick of any cadence cuts no commit whose item is open or declined, and an owner-cut question is raised at most once in a watch period, by the date the newest item was raised.
- **Cause:** builder discovery
- **Reason:** A kit imports no sibling, and the runtime kit had no verb that prints an answer. A public tag cut over a decline nobody read cannot be taken back.
- **Evidence:** `tools/runtime/owner_items.py#print_item_rows`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-3
- **Made-by:** lease-dShippedRelease
- **Origin:** written
