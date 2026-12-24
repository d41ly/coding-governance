# TOOL-dSteadyHold-4 deviation 15 — the pass commit carries the unit's acceptance ledger

**Serves:** deviation TOOL-dSteadyHold-4

- **Departs from:** `TOOL-dSteadyHold-4@rev-2` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names tools/check-spec-tokens.test.sh and, conditionally, tools/check-spec-tokens.py
- **After:** the commit also carries the unit's acceptance-ledger log record and the generated index files the hooks render; the checker is untouched
- **Cause:** builder discovery
- **Reason:** S1 and AC1 quote the hit rows in the acceptance ledger, and hygiene check 23 wants a CLOSED unit's criteria evidenced by a log record, but the list omits that path
- **Evidence:** memory/HYGIENE.md#check 23
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-4
- **Made-by:** lease-dSteadyHold
- **Origin:** written
