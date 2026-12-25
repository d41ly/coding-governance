# TOOL-dMendedShelf-10 deviation 22 — the composed checklist item line drops the section's slot tail too, which F1 found printing each item twice

**Serves:** deviation TOOL-dMendedShelf-10

- **Departs from:** `TOOL-dMendedShelf-10@rev-2` [4 The re-worded rows]
- **Hand-off:** spec-to-code
- **Before:** the composed item line's bytes equal the render's at BASE with the span removed, so the arms that read C<n> move nowhere
- **After:** each item renders as the one line C<n> <text>; the n and text slot lines the BASE section rendered after it are gone with the section
- **Cause:** builder discovery
- **Reason:** F1 classed five arms red over both the BASE render and its span-free copy, the four checklist-split arms and the intensity checklist arm, each counting its item exactly once in a finder prompt, and the BASE section rendered the item text a second time on its own slot line
- **Evidence:** tools/workflows/tier2-review.template.js@9dddcdce:139
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-10
- **Made-by:** lease-dMendedShelf
- **Origin:** written
