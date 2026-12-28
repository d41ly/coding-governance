# DEPL-dShippedRelease-115 deviation 1014 — the disposal refused a report with findings and no table already, and the close alone let it by

**Serves:** deviation DEPL-dShippedRelease-115

- **Departs from:** `DEPL-dShippedRelease-115@rev-5` [1]
- **Hand-off:** spec-to-code
- **Before:** A CLEAN WITH FIXES report that lost its appendix writes a disposal of no finding, files nothing and passes the term.
- **After:** dispose-landing refused such a report already, in a sentence of its own. That test is gone, and one rule stands for both sides, which also reads the harness's line. What the pass closes is the close's side, and a CLEAN report whose line counts findings.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-85 built the disposal's half on its way, and the spec was re-grounded on its figures and not on that function.
- **Evidence:** `tools/loop/deploy_items.py#parse_confirmed_findings`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-115
- **Made-by:** lease-dShippedRelease
- **Origin:** written
