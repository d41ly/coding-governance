# TOOL-dMendedShelf-10 deviation 21 — the three fold-subject rows leave the rows as the checklist item row does, since a span on any of their words breaks the fold line

**Serves:** deviation TOOL-dMendedShelf-10

- **Departs from:** `TOOL-dMendedShelf-10@rev-2` [4 The re-worded rows]
- **Hand-off:** spec-to-code
- **Before:** each further row whose token F1 classes span-caused moves its span onto the first other word whose span leaves every arm green, the row keeping its type constraint
- **After:** fold-subject-none, -same and -diff are deleted with their harness-prompt sections, and the template composes each subject line into the subjects slot of harness.tier2-review.round-fold, F3 (a) applied to three more rows
- **Cause:** builder discovery
- **Reason:** F1 classed the fold arm span-caused, and it compares each subject line byte for byte, so a span on any of the rows' words reds it; with no span the rows carry no digit, no em dash, no modal and no trigger, so no statement type admits them, the case F3 decided for the checklist item row
- **Evidence:** tools/workflows/tier2-review.test.sh@2e7126e6:2307
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-10
- **Made-by:** lease-dMendedShelf
- **Origin:** written
