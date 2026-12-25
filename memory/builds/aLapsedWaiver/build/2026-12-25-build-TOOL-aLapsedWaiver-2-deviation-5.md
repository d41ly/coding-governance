# TOOL-aLapsedWaiver-2 deviation 5 — a bad trailer beside an id that no spec defines is refused by the leg's line, which supersedes TOOL-aLapsedWaiver-1 AC9

**Serves:** deviation TOOL-aLapsedWaiver-2

- **Departs from:** TOOL-aLapsedWaiver-2@rev-3 [§4 What this supersedes]
- **Hand-off:** spec-to-code
- **Before:** the list names no criterion of TOOL-aLapsedWaiver-1, whose AC9 has the message verb refuse such a commit with `names no leg`.
- **After:** the message verb prints `which no spec defines, so its trailer is read` and then `no spec defines it at HEAD`, the line the leg has for that commit. The arm of that criterion in `--selftest` is rewritten to match.
- **Cause:** builder discovery
- **Reason:** the verb now asks `check_commit_rules`, and that function keeps the line of a commit with an undefined id where its trailer names no leg.
- **Evidence:** the rewritten arm `TOOL-aLapsedWaiver-1 AC9` of `routed_commits.py --selftest`, run alone, and the arm `TOOL-aLapsedWaiver-1 AC8`, which holds the same line for the leg.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aLapsedWaiver-2, under `build.divergence` at `proceed-recorded`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLapsedWaiver-2
- **Made-by:** owner
- **Origin:** written
