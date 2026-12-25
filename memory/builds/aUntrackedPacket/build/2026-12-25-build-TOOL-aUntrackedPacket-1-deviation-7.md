# TOOL-aUntrackedPacket-1 deviation 7 — the modes no graded row held are graded, over a longer limit

**Serves:** deviation TOOL-aUntrackedPacket-1

- **Departs from:** TOOL-aUntrackedPacket-1@rev-3 [4. Design / The re-pin]
- **Hand-off:** spec-to-code
- **Before:** the table of graded commands gives deviations.py its --report alone, and open.py its --check, its --summary and the text of the files derive_opening renders with its contract rows; and one graded command has at most 1200 seconds (PINNED at b80004ce9f, the constant COMPARE_SECONDS)
- **After:** deviations.py is also graded by its plain run under both policies, as one command that reads the population once and prints each exit, wherever its rows go; open.py is also graded by --families, --driver-builds, --carriers and --carriers --check, and its render command also prints what add_owed_rows makes of the committed owed backlog with the last ask row and the last SEV row of the opening cut from it; and one graded command has at most 1800 seconds (PINNED, the constant COMPARE_SECONDS)
- **Cause:** review finding
- **Reason:** the round 3 diff review found that a change to one of those outputs alone moved a pin as the same; and the plain run of deviations.py took 850 s alone (PINNED 2026-12-25, node a), so the limit follows it as twice the slowest command that ends
- **Evidence:** over the new table each new command, run twice at once in this tree, read same: 4 s for --families, --driver-builds, --carriers --check and the render command, 3 s for --carriers, and 852 s for the plain run (MEASURED 2026-12-25, node a); in a scratch clone a one-line change to what each prints read different over the new table and same over the table of b80004ce9f, the plain run's over a population of the first three chain builds
- **Risk:** stricter
- **Approver:** author, the gov-builder third fix pass of aUntrackedPacket under build.divergence proceed-recorded
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aUntrackedPacket-1
- **Made-by:** owner
- **Origin:** written
