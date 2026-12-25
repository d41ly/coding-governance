# TOOL-dMendedShelf-4 deviation 8 — the line the design cites for the runtime kit's mkdir is the copy's line

**Serves:** deviation TOOL-dMendedShelf-4

- **Departs from:** `TOOL-dMendedShelf-4@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the mkdir of the runtime kit directory runs after the copy, cited as tools/govkit/selftest.py@654cf89b:3522
- **After:** line 3522 of blob 654cf89b is the settings-merge.py copy and the mkdir is line 3525; the pass moved the line-3525 mkdir ahead of the line-3522 copy, as the design intends
- **Cause:** builder discovery
- **Reason:** the citation names the copy where its sentence names the mkdir; the fix the design states is unchanged by which of the two lines it cites
- **Evidence:** `tools/govkit/selftest.py@654cf89b:3525`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-4
- **Made-by:** lease-dMendedShelf
- **Origin:** written
