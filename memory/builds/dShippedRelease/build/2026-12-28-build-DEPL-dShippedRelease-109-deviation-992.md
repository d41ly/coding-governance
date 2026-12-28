# DEPL-dShippedRelease-109 deviation 992 — one range written in two lengths is one range, and a short one keeps its own ends

**Serves:** deviation DEPL-dShippedRelease-109

- **Departs from:** `DEPL-dShippedRelease-109@rev-6` [2 S1, 6 AC1]
- **Hand-off:** spec-to-code
- **Before:** One distinct pair is the range and two distinct pairs read ambiguous. AC1 has every plant, an 8-hex form among them, print the same range pair.
- **After:** Pairs whose ends are cuts of one another are one range, answered by its longest ends, and pairs that disagree read ambiguous. A report that spells eight digits prints those eight digits, which are the opening of the whole pair.
- **Cause:** builder discovery
- **Reason:** Recorded reviews state their one range both whole and cut short, and DEPL-dShippedRelease-90 takes that as one range. The read holds no repository, so it cannot lengthen an end: the prefix compare of S4 is what makes a short end and a whole one the same landing.
- **Evidence:** `tools/workflows/replay_scorer.py#read_report_range`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-109
- **Made-by:** lease-dShippedRelease
- **Origin:** written
