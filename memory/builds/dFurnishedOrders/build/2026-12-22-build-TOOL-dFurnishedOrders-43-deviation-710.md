# TOOL-dFurnishedOrders-43 deviation 710 — playbook-render has gained a project-owned home beside its engine one

**Serves:** deviation TOOL-dFurnishedOrders-43

- **Departs from:** `TOOL-dFurnishedOrders-43@rev-3` [design]
- **Hand-off:** spec-to-code
- **Before:** the probe table gives playbook-render one home, the playbook directory, and names agent-cap as the one kit landing in two
- **After:** the same derivation answers playbook-render its own `{kit}` directory too, where a target holds it, as it does agent-cap
- **Cause:** builder discovery
- **Reason:** the descriptor gained a project-owned source with no `to` since the probe; the derivation reads it with no change
- **Evidence:** `tools/govkit/govkit.py#resolve_dests`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-43
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
