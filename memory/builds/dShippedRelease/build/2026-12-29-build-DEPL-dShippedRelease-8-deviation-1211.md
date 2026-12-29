# DEPL-dShippedRelease-8 deviation 1211 — a render refuses a value that is more than text and a path that is a link

**Serves:** deviation DEPL-dShippedRelease-8

- **Departs from:** `DEPL-dShippedRelease-8@rev-8` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** A render refuses a destination without the marker, and substitutes the branch and the prefix as they are.
- **After:** It also refuses a branch or a prefix outside a plain alphabet, a link or a folder on the way to the file, and a project whose default branch or receipt does not answer.
- **Cause:** builder discovery
- **Reason:** Both values are a project's words in YAML that a runner executes, and a write through a link lands in a file nobody named.
- **Evidence:** `tools/integrations/ci/ci_emit.py#read_emitted`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-8
- **Made-by:** lease-dShippedRelease
- **Origin:** written
