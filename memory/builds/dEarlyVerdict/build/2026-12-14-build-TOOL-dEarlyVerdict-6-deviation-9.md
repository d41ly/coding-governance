# TOOL-dEarlyVerdict-6 deviation 9 — an UNRULED offender's staged line omits the corpus-wide site census the bar's line carries

**Serves:** deviation TOOL-dEarlyVerdict-6

- **Departs from:** `TOOL-dEarlyVerdict-6@rev-1` [§4 The staged mode]
- **Hand-off:** spec-to-code
- **Before:** step 6: each offender prints the detail the text measure_pass builds for that offender, DEBT rename included
- **After:** the DEBT detail is the bar's text exactly; an UNRULED tail carries no `<n> definition(s) corpus-wide lead with it` clause, which counts a corpus the mode does not read
- **Cause:** builder discovery
- **Reason:** measure_pass appends the census after a whole-corpus walk; the staged mode reads only the named paths to stay under the one-second bound, so it cannot count it
- **Evidence:** tools/lexicon/lexicon.py#render_unruled_tail
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-6
- **Made-by:** lease-dEarlyVerdict
