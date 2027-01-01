# TOOL-aPunctualBrief-2 deviation 2 — the door probe takes the tree as an absolute path

**Serves:** deviation TOOL-aPunctualBrief-2

- **Departs from:** `TOOL-aPunctualBrief-2@rev-1` [4]
- **Hand-off:** spec-to-code
- **Before:** AC1 runs bash <scratch>/wo.sh . <scratch>
- **After:** the probe ran as bash <scratch>/wo.sh <the absolute tree> <scratch>, its text unchanged
- **Cause:** builder discovery
- **Reason:** the script changes into its clone before it copies the kits from its first argument, so a dot names the clone itself and the kits under test are never copied in
- **Evidence:** memory/builds/aPunctualBrief/spec/2027-01-01-spec-TOOL-aPunctualBrief-2.md
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aPunctualBrief under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualBrief-2
- **Made-by:** lease-aPunctualBrief
- **Origin:** written
