# TOOL-dIndexedDesign-10 deviation 585 — the resolver's path reaches git inside a revision

**Serves:** deviation TOOL-dIndexedDesign-10

- **Departs from:** `TOOL-dIndexedDesign-10@rev-6` [§5 security]
- **Hand-off:** spec-to-code
- **Before:** the path is passed after -- to git
- **After:** the path is the tail of one revision argument that opens with a resolved commit sha, read by GITSHOW, and an --at opening with a dash is refused before any read
- **Cause:** builder discovery
- **Reason:** GITSHOW is the pinned reader S2 requires and it takes one argument; that argument opens with hex, so no path can be read as an option
- **Evidence:** tools/unattended/check-playbook.sh#GITSHOW
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-10
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
