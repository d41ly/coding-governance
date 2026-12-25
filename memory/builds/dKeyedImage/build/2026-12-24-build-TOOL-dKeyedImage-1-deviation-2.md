# TOOL-dKeyedImage-1 deviation 2 — the registry's `[[retired]]` comment moves with the rows' down

**Serves:** deviation TOOL-dKeyedImage-1

- **Departs from:** `TOOL-dKeyedImage-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the program, the two kit descriptors, the selftest, the walk leg and the help page
- **After:** `tools/govkit/registry.toml` also changes: the comment above the three `[[retired]]` rows no longer says the successors' down is the predecessor's, and names the `-2` image and the `-2` down; no row's field moves
- **Cause:** builder discovery
- **Reason:** the comment states which program runs each verb of the `-2` rows, and S3 repoints the down, so left as it was it would be a second, false answer to that question
- **Evidence:** `tools/govkit/registry.toml@ad9da1dc:265`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dKeyedImage under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dKeyedImage-1
- **Made-by:** lease-dKeyedImage
- **Origin:** written
