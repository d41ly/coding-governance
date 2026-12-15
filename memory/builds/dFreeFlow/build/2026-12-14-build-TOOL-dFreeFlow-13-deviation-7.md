# TOOL-dFreeFlow-13 deviation 7 — R17's both-ways half grades a tuple member naming no catalogue key once, not also as uncited, so AC7 prints exactly two defects

**Serves:** deviation TOOL-dFreeFlow-13

- **Departs from:** `TOOL-dFreeFlow-13@rev-1` [Design]
- **Hand-off:** spec-to-code
- **Before:** §4 "R17", the both-ways half: one defect per member of `HANDED_POLICY_KEYS` that names no catalogue key, and one per member that no citation names. Read as written, `no.such-key` takes both, since a citation is a catalogue key name; AC7 wants exactly two defects for the tuple `build.divergence`, `roles.no-spawn`, `no.such-key`.
- **After:** the uncited arm reads only a member that names a catalogue key, an `elif` after the catalogue arm, so `no.such-key` is one defect saying it names no catalogue key and `roles.no-spawn` one saying no citation names it.
- **Cause:** builder discovery
- **Reason:** the acceptance criterion is the contract the pass is built to, and a member naming no catalogue key is uncited by construction, so its second line would restate the first.
- **Evidence:** the spec's C probe under the AC7 patch prints two R17 defects against `tools/roles/roles_lib.py`, one per member named above.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-13
- **Made-by:** lease-dFreeFlow
