# DEPL-dShippedRelease-65 deviation 806 — a named file that loses its marker, and an alias marker, get a home the table gave to arm 5c

**Serves:** deviation DEPL-dShippedRelease-65

- **Departs from:** `DEPL-dShippedRelease-65@rev-3` [4, the disposition]
- **Hand-off:** spec-to-code
- **Before:** the disposition homes the script's checks of a kit's named README and kept files, of the runner's own-line marker and of the tier2-review alias marker in arm 5c alone.
- **After:** `template-no-marker` also covers each kept file the script named, and `restated-constant` also covers the line of `run-gates.sh` and of both tier2-review harness files, the alias included. The second marker of `settings-merge.py` is still compared by value and no longer counted.
- **Cause:** builder discovery
- **Reason:** arm 5c counts the markers of one entry together and reads no alias, so those checks would have ended with no signal, which section 1 forbids; each was seen to pass unnoticed with the function cut out.
- **Evidence:** `tools/govkit/govkit.py#check_kit_markers`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-65
- **Made-by:** lease-dShippedRelease
- **Origin:** written
