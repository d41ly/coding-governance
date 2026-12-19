# TOOL-dEarlyRed-1 deviation 7 — the docs name gov_record.py new deviation as the deviation door, which the spec says does not exist

**Serves:** deviation TOOL-dEarlyRed-1

- **Departs from:** `TOOL-dEarlyRed-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the remedy says the deviation record is authored by hand since no new deviation door exists, citing build_records.py
- **After:** the README and help page name gov_record.py new deviation, the writer the record-kind registry declares for the deviation kind
- **Cause:** builder discovery
- **Reason:** build_records.py's own doors hold no deviation kind, but gov_record.py's new verb writes it, and this pass wrote its own records through it
- **Evidence:** tools/memory-tree/record-kinds.toml@f8913ab5:211
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-1
- **Made-by:** lease-dEarlyRed
