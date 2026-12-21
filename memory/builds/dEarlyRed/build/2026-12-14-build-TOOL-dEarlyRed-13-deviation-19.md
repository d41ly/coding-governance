# TOOL-dEarlyRed-13 deviation 19 — the shrink remedy says no raise, not no widen, so AC4's no-widen reading holds

**Serves:** deviation TOOL-dEarlyRed-13

- **Departs from:** `TOOL-dEarlyRed-13@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** §4 The remedy spells the lower remedy as lower or delete the row in this commit, as the finding says; a shrink owes no widen and no deviation record, while AC4 wants each shrink line to carry lower or delete and no widen
- **After:** derive_remedy's lower line reads lower or delete the row in this commit, as the finding says; a shrink owes no raise and no deviation record, which carries no widen, so AC4 and arm 14h2's no-widen-after case both hold
- **Cause:** builder discovery
- **Reason:** the design's own wording holds the word AC4 forbids, so the two cannot both hold; the criterion is the observable one, and only the one noun moves
- **Evidence:** tools/run-gates/pass_shell.py#derive_remedy
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-13
- **Made-by:** lease-dEarlyRed
