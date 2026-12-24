# TOOL-dFurnishedOrders-40 deviation 686 — the declared home is unjoined from gov's tool root before the target's prefix is put on

**Serves:** deviation TOOL-dFurnishedOrders-40

- **Departs from:** `TOOL-dFurnishedOrders-40@rev-2` [design]
- **Hand-off:** spec-to-code
- **Before:** the sketch joins `{prefix}/` to the `home` the descriptor read answers, and takes that read as the descriptor itself
- **After:** the read is unpacked as the pair it answers, and gov's own tool root is taken off `home` before the prefix of the target goes on
- **Cause:** builder discovery
- **Reason:** the descriptor read joins each home to the tool root of gov, so the sketch as written names a directory one tool root too deep and AC1 cannot pass; TOOL-dFurnishedOrders-45 states the same two facts
- **Evidence:** `tools/govkit/govkit.py#resolve_descriptor_paths`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-40
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
