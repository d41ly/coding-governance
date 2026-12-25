# TOOL-aCountedHours-27 deviation 8 — an absolute word under Files touched is no declared path

**Serves:** deviation TOOL-aCountedHours-27

- **Departs from:** `TOOL-aCountedHours-27@rev-1` [4. Design / The drift block]
- **Hand-off:** spec-to-code
- **Before:** a word is kept that is path characters, holds a slash or ends in an extension, holds no parent segment and is no one-segment directory
- **After:** the same rule, and a word opening with a slash is left out too
- **Cause:** builder discovery
- **Reason:** git refuses a pathspec outside the repository, so one backticked word such as /build under the sub-head would turn the whole measurement into one unmeasured line
- **Evidence:** tools/roles/handoff.py#DECLARED_PATH_RE
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-27
- **Made-by:** lease-aCountedHours
- **Origin:** written
