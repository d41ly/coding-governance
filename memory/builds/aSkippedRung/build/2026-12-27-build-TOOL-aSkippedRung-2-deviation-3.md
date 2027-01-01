# TOOL-aSkippedRung-2 deviation 3 — a quoted rule counts only in the source a declaring pack's command names

**Serves:** deviation TOOL-aSkippedRung-2

- **Departs from:** TOOL-aSkippedRung-2@rev-1 [§4]
- **Hand-off:** spec-to-code
- **Before:** in any source of the directory that composes its rule line, each declared rule counts as spelled where the source quotes it whole.
- **After:** it counts there only if the command of a pack declaring that rule names the source, as a whole path segment or word: `act-binding.js` by its script, `inflight.py` as the argument of `pyrun.sh`. `RULE_LIT`, `REFUSAL_CALL` and the undeclared direction do not move. A pack whose script leaves both the rule and the line to a file its command does not name reads UNWIRED.
- **Cause:** builder discovery
- **Reason:** `breaker.py` quotes `breaker-open` and `act_binding.py` quotes each `act-binding` rule, and both compose a rule line, so under rev-1 either hid the loss of the refusal in the script that refuses. The closing review of 444ea8d955..ff05716b37 found it, and the fix brief names the narrowing.
- **Evidence:** the real-pack arm of `tools/check-wiring.test.sh`, run in scratch repositories: over the check of ff05716b37 the two loss cases fail, and over the changed check all four cases pass. (DERIVED from the builder probe, node a, 2026-12-27)
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aSkippedRung under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSkippedRung-2
- **Made-by:** owner
- **Origin:** written
