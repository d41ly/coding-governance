# KICK-aFullMint-2 deviation 4 — check 5 never ran at 570a931e1e, so the evidence table's red there is the sketch's reading

**Serves:** deviation KICK-aFullMint-2

- **Departs from:** `KICK-aFullMint-2@rev-1` [§4 Evidence]
- **Hand-off:** spec-to-code
- **Before:** The table says check 5 is red today at 570a931e1e and green with the rule.
- **After:** At that commit check 3 refuses the stamp and check 5 is skipped, with the old checker and the new; the function alone names the second parent, as the table says.
- **Cause:** builder discovery
- **Reason:** the stamp in the manifest of that merge names a commit that is no ancestor of it, so the range has no base. No criterion rests on that row.
- **Evidence:** `skills/session-kickoff/manifest-check.sh#read_version_only_parent` over 570a931e1e printed a24c667b0c (DERIVED from the builder's probe)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aFullMint under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** KICK-aFullMint-2
- **Made-by:** lease-aFullMint
- **Origin:** written
