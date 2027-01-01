# TOOL-aPunctualBrief-3 deviation 9 — the work-order refusal prints a command that runs

**Serves:** deviation TOOL-aPunctualBrief-3

- **Departs from:** `TOOL-aPunctualBrief-2@rev-2` [4]
- **Hand-off:** spec-to-code
- **Before:** the refusal says Run unattended.sh --brief with no interpreter and no folder
- **After:** it says Run bash <the kit's folder>/unattended.sh --brief, the folder relative to the repository where it is inside it
- **Cause:** builder discovery
- **Reason:** finding L1 of the closing review: the script is on no PATH and its folder differs by install
- **Evidence:** tools/roles/handoff.py#check_brief_row
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aPunctualBrief under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualBrief-3
- **Made-by:** lease-aPunctualBrief
- **Origin:** written
