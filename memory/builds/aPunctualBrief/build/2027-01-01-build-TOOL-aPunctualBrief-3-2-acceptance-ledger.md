# TOOL-aPunctualBrief-3 — acceptance ledger

**Serves:** log TOOL-aPunctualBrief-3
**Caused-by:** TOOL-aPunctualBrief-3

**Evidences:** TOOL-aPunctualBrief-3
- AC1 — `python tools/unattended/brief_row.py --fixture` — 72 cases `ok`, exit 0. The new `settle` case, a build with no trailer between the pick and a trailered fix, read `misread` before the fix and `stands` after; the moved guard fails with the conf cases emptied.
- AC2 — `bash <scratch>/picks.sh c19b841698 | python tools/unattended/brief_row.py settle | cut -f1 | sort | uniq -c` — 84 `late`, 6 `misread`, 41 `stands`, after the misread rule gained its stop.
