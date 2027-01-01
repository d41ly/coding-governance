# TOOL-aPunctualBrief-3 deviation 7 — the commit probe takes the absolute tree

**Serves:** deviation TOOL-aPunctualBrief-3

- **Departs from:** `TOOL-aPunctualBrief-1@rev-2` [6]
- **Hand-off:** spec-to-code
- **Before:** AC3 runs bash <scratch>/cc.sh . <scratch>
- **After:** AC3 runs bash <scratch>/cc.sh <tree> <scratch>, <tree> the absolute path of the tree under test, and the ledger of the unit says the same
- **Cause:** builder discovery
- **Reason:** the script changes into its clone before it copies the kit from its first argument, so a dot copies the clone's own kit onto itself and the kit under test is never run
- **Evidence:** memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-1-1-acceptance-ledger.md
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aPunctualBrief under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualBrief-3
- **Made-by:** lease-aPunctualBrief
- **Origin:** written
