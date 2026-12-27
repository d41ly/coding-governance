# DEPL-aFittedClock-3 deviation 4 — a second uncommitted apply still refuses over a file an adopter program wrote

**Serves:** deviation DEPL-aFittedClock-3

- **Departs from:** DEPL-aFittedClock-3@rev-2 [§6 AC1]
- **Hand-off:** spec-to-code
- **Before:** the same apply run again with nothing committed exits 0, with no file named as an exception.
- **After:** it exits 0 where the files the first run left are its landed files, its seeds and .gitattributes. A pinned, tracked file that an adopter program wrote in that earlier run has no oid in the receipt, so the second run refuses over it, as at the base. The comment at apply's guard states this limit.
- **Cause:** review finding
- **Reason:** nothing in the receipt tells such a file from an operator's edit, and the fix brief rules out a new receipt key for it.
- **Evidence:** the brief's item 3 states the limit, and the first read takes a path off only by the oid of its receipt row.
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of DEPL-aFittedClock-3 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-aFittedClock-3
- **Made-by:** owner
- **Origin:** written
