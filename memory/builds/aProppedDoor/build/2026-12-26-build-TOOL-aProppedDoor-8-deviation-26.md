# TOOL-aProppedDoor-8 deviation 26 — the protocol's cap leaves more than one byte

**Serves:** deviation TOOL-aProppedDoor-8

- **Departs from:** `TOOL-aProppedDoor-8@rev-1` [§4 Texts]
- **Hand-off:** spec-to-code
- **Before:** the cap of the protocol's render leaves one byte.
- **After:** the text is the spec's, of the same length, and the render keeps its size; its row, which TOOL-aProppedDoor-5 and TOOL-aProppedDoor-4 left standing, had 26 bytes free (PINNED) before and after.
- **Cause:** builder discovery
- **Reason:** two units changed the protocol after the spec was written, so the figure is stale and nothing that was built rests on it.
- **Evidence:** `tools/unattended/PROTOCOL.template.md#STOP_GUARD_BLOCKS`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-8
- **Made-by:** lease-aProppedDoor
- **Origin:** written
