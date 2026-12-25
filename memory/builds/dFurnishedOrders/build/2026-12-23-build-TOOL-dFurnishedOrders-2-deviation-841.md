# TOOL-dFurnishedOrders-2 deviation 841 — the prompt writer's closing return line names tasks

**Serves:** deviation TOOL-dFurnishedOrders-2

- **Departs from:** `TOOL-dFurnishedOrders-2@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S3 gives the role body one sentence for the batch's return and one for JSON
- **After:** Both sentences, and the body's last paragraph, which lists the shapes a return takes, names framed with tasks beside framed with job and nostop
- **Cause:** builder discovery
- **Reason:** That paragraph says exactly which shapes to return, so left as it was it would contradict the new sentence
- **Evidence:** `tools/roles/agents/gov-prompt-writer.agent.md`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-2
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
