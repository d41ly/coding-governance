# TOOL-dEarlyRed-4 deviation 4 — a suite inside a bash -c body is granted like a row D4 hit

**Serves:** deviation TOOL-dEarlyRed-4

- **Departs from:** `TOOL-dEarlyRed-4@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** step 1 takes each D4 hit token and each D6 leg script word
- **After:** step 1 takes every suite hit the scan returns, which includes a D4 hit inside a bash -c body that scanDenyHits relabels D5, with the same five checks after it
- **Cause:** builder discovery
- **Reason:** scanDenyHits relabels a nested D4 hit as row D5, so reading the row label alone would refuse the same suite in bash -c that it grants bare; the hits are selected by their suite kind instead
- **Evidence:** tools/unattended/gate-guard.js#scanDenyHits
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-4
- **Made-by:** lease-dEarlyRed
