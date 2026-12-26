# TOOL-dIndexedDesign-14 deviation 576 — the index's Return step already told scouts to fill the dark section

**Serves:** deviation TOOL-dIndexedDesign-14

- **Departs from:** `TOOL-dIndexedDesign-14@rev-7` [§2 S9]
- **Hand-off:** spec-to-code
- **Before:** S9 says no scout is told to fill `## Bug classes` until a win, and Files touched names house_index.py for the armed outcome alone
- **After:** The Return step of house_index.py now asks for `none` under that heading, and help/reuse.md says the same, in the instrument pass
- **Cause:** builder discovery
- **Reason:** At HEAD the Return step asked for the classes the bug-class CLI prints for the paths, so every scout following it would have broken the new dark cap
- **Evidence:** tools/codebase-map/house_index.py#STEPS
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-14
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
