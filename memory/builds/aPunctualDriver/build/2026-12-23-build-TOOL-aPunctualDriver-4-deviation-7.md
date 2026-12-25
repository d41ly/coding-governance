# TOOL-aPunctualDriver-4 deviation 7 — with no live spec the list reads the DEFERRED ones

**Serves:** deviation TOOL-aPunctualDriver-4

- **Departs from:** TOOL-aPunctualDriver-4@rev-1 [4. Design, The list at preflight]
- **Hand-off:** spec-to-code
- **Before:** the list takes the build's specs that are not CLOSED, WONTDO or DEFERRED
- **After:** it takes those, and where the build has none it takes the DEFERRED ones; a DEFERRED spec beside a live one is left out, as the spec says
- **Cause:** builder discovery
- **Reason:** a spec run leaves every unit DEFERRED, so the preflight of the build run after it would read no spec; the 91 specs the spec measured at `1f80ac2362` (PINNED 2026-12-23) are all DEFERRED, and the rule as written lists none of them
- **Evidence:** tools/unattended/unattended.sh#print_owner_writes; over that commit the rule as written printed `none of 0 live spec(s)`, and the rule as built names unit 52 alone
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aPunctualDriver under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualDriver-4
- **Made-by:** owner
- **Origin:** written
