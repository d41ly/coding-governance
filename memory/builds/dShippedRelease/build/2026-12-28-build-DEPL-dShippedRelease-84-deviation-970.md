# DEPL-dShippedRelease-84 deviation 970 — dispose-landing asks the closed set and the BLOCKED rule too, and the reader answers None

**Serves:** deviation DEPL-dShippedRelease-84

- **Departs from:** `DEPL-dShippedRelease-84@rev-4` [2 S1, S2]
- **Hand-off:** spec-to-code
- **Before:** S1 has read_report_verdict answer forged · verdict, and S1 and S2 bind the close's term alone.
- **After:** read_report_verdict answers the member or None, and check_review_field names the term. The BLOCKED rule is test_verdict_borne_out. dispose-landing asks both through parse_confirmed_findings, so it refuses, exit 2 and nothing filed, each report whose verdict the close would call forged.
- **Cause:** builder discovery
- **Reason:** Left as it was, dispose-landing would file patches and write a disposed field for a report the close then refuses, on an honest landing. The old reader served both, and a second one would grade another set.
- **Evidence:** `tools/loop/deploy_items.py#parse_confirmed_findings`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-84
- **Made-by:** lease-dShippedRelease
- **Origin:** written
