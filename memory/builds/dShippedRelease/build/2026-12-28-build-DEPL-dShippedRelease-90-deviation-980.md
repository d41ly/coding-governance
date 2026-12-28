# DEPL-dShippedRelease-90 deviation 980 — the term reads the range by its two hex ends and never by its label

**Serves:** deviation DEPL-dShippedRelease-90

- **Departs from:** `DEPL-dShippedRelease-90@rev-4` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** The blob holds exactly one Reviewed range line, and that line equals the pin's base and the landed sha.
- **After:** read_report_range reads each range ahead of the first Verdict line, whatever its label, and every one of them has to be this landing's, each end a prefix of the full sha. One range written in two lengths is one range.
- **Cause:** builder discovery
- **Reason:** The brief rules it, item 11. The harness orders a range line in no fixed words, so one exact spelling would call an honest report forged, and recorded reviews state their one range both whole and cut short.
- **Evidence:** `tools/loop/deploy_items.py#read_report_range`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-90
- **Made-by:** lease-dShippedRelease
- **Origin:** written
