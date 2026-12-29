# TOOL-aNamedLanding-1 deviation 11 — the callers of read_binding say why nothing was fetched

**Serves:** deviation TOOL-aNamedLanding-1

- **Departs from:** `TOOL-aNamedLanding-1@rev-4` [§2 S4, §4 The readers, §4 Inventory, §4 Files touched, §7]
- **Hand-off:** spec-to-code
- **Before:** `read_binding` answers `not-local` with the reason as `why`, and its callers outside the table need no edit of their own
- **After:** `tools/runtime/session_node.py#resolve_act` refuses with that reason once the binding is neither local nor fetched, before the malformed and the recorded-act answers, so `show` exits 2. `tools/runtime/act_binding.py#read_act_facts` carries `why` in its `binding`, only where it is set, and the `not-local` denial of `tools/runtime/act-binding.js` ends with it. Any other refusal of the ladder sets no `why`, and every text stays as it was
- **Cause:** review finding
- **Reason:** item M1 of the closing review's round 2 report: both callers read the source alone, so the node of an act read `unresolved` or `node unknown` where a fetch could have named it, and the act guard pointed at a stale epoch
- **Evidence:** `tools/runtime/selftest.py#test_declaration_refused`, its three new refusal checks red over 3308df2e81 and the check of two remotes and no declaration green on both sides
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of TOOL-aNamedLanding-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-1
- **Made-by:** owner
- **Origin:** written
