# TOOL-dEarlyVerdict-6 deviation 8 — --staged names a given path whose extension the declaration does not arm, beside the not-in-the-index line

**Serves:** deviation TOOL-dEarlyVerdict-6

- **Departs from:** `TOOL-dEarlyVerdict-6@rev-1` [§4 The staged mode]
- **Hand-off:** spec-to-code
- **Before:** step 5 names one per-path line besides grading: a path the index does not hold prints `lexicon: staged · <path> · not in the index`
- **After:** a path whose extension .lexicon.conf does not arm prints `lexicon: staged · <path> · .<ext> is not armed in .lexicon.conf`, and only a path the index lacks prints not in the index
- **Cause:** builder discovery
- **Reason:** read_defs_at drops every path whose extension is not armed, so a staged .md given to the mode would print not in the index though the index holds it: a false line
- **Evidence:** tools/lexicon/lexicon.py#check_staged_names
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-6
- **Made-by:** lease-dEarlyVerdict
