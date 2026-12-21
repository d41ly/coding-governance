# TOOL-dLightToll-4 deviation 2 — the asks command path is derived from the tool root, not spelled

**Serves:** deviation TOOL-dLightToll-4

- **Departs from:** `TOOL-dLightToll-4@rev-1` [§4 The asks child]
- **Hand-off:** spec-to-code
- **Before:** The command is spelled with the literal path of `gen_build_index.py` under the tool root, and section 7 names no install-prefix gate.
- **After:** `set_reads` derives the same path from where `tree_lib.py` was loaded, relative to the folder holding the tool root, and the comment beside the packet role writes it with the `<prefix>` token.
- **Cause:** builder discovery
- **Reason:** The `install-prefix (shipped surface)` gate bans a spelled kit path in any file under the tool root, the door included, and it redded this file once before at `da288b755a`.
- **Evidence:** `tools/chain-packet.py#set_reads`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-4
- **Made-by:** owner
- **Origin:** written
