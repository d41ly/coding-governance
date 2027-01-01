# TOOL-aPunctualBrief-3 deviation 5 — three more fixtures copy the leg, and one takes a stub

**Serves:** deviation TOOL-aPunctualBrief-3

- **Departs from:** `TOOL-aPunctualBrief-3@rev-1` [7]
- **Hand-off:** spec-to-code
- **Before:** mkfixture copies brief_row.py and history_store.py beside the leg
- **After:** the range and the store fixtures copy both as well, and the batch fixture writes a stub brief_row.py that answers stands
- **Cause:** builder discovery
- **Reason:** the leg is exit 2 without the module in any fixture, and the batch arms need every run cold, which a copied history_store.py would end
- **Evidence:** tools/unattended/check-brief-recorded.test.sh#seed_batch_fixture
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aPunctualBrief under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualBrief-3
- **Made-by:** lease-aPunctualBrief
- **Origin:** written
