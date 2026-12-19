# TOOL-dEarlyRed-5 deviation 9 — the read verb also derives the key from a row hash and an argv, so the runner spells no second key derivation

**Serves:** deviation TOOL-dEarlyRed-5

- **Departs from:** `TOOL-dEarlyRed-5@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** section 4 "The cache" gives read one form, read --common <dir> --sha <40 hex> --key <key>, and the reader asks it for the leg key without saying who derives that key
- **After:** read takes --key <key>, or --row <row hash> --argv <US-joined argv>, which derives the key in the module through derive_entry_key over the working tree blob; derive_attribution calls the second form
- **Cause:** builder discovery
- **Reason:** the key is a sha256 over the row hash and the entry blob, and S1 puts the one derivation in the module; computing it in the shell would spell it twice, and one python spawn per red leg is the cost section 5 already prices
- **Evidence:** tools/run-gates/attr_cache.py#main
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-5
- **Made-by:** lease-dEarlyRed
