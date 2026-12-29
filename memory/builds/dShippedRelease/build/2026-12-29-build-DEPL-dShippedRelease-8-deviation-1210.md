# DEPL-dShippedRelease-8 deviation 1210 — every spelling of a uses key is read and what is not the one form is a finding

**Serves:** deviation DEPL-dShippedRelease-8

- **Departs from:** `DEPL-dShippedRelease-8@rev-8` [4 Why a line reader]
- **Hand-off:** spec-to-code
- **Before:** One pattern matches a `uses:` line whose comment is one word, and a line it does not match is not read.
- **After:** Each `uses:` and `permissions:` key is found first, quoted or in a flow mapping too, and what follows it is graded after, so a form the check cannot read is a finding.
- **Cause:** builder discovery
- **Reason:** A tag pin with a comment of two words, a quoted key or a flow mapping would have passed unread.
- **Evidence:** `tools/integrations/ci/ci_emit.py#scan_key`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-8
- **Made-by:** lease-dShippedRelease
- **Origin:** written
