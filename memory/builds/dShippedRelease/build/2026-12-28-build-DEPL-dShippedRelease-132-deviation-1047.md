# DEPL-dShippedRelease-132 deviation 1047 — each end of a range is compared on its own, so neither spelling has to be the longer pair

**Serves:** deviation DEPL-dShippedRelease-132

- **Departs from:** `DEPL-dShippedRelease-132@rev-4` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** Two pairs are one when each end of one is a prefix of the same end of the other, and the longer pair is kept.
- **After:** Two pairs are one when each end of either is a cut of the same end of the other, whichever is the shorter, and the longest of each end is kept. Where one spelling cuts the base and the other cuts the head, the pair answered is written whole by neither.
- **Cause:** builder discovery
- **Reason:** The words of S1 leave two such spellings of one range ambiguous, and the goal is that no honest report is refused for how it spells its one range. DEPL-dShippedRelease-109 already compared end by end. The arm facts-range-fold now holds it.
- **Evidence:** `tools/workflows/replay_scorer.py#read_report_range`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-132
- **Made-by:** lease-dShippedRelease
- **Origin:** written
