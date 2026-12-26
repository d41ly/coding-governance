# DEPL-dShippedRelease-66 deviation 792 — the generated map moves with the dossier and the two functions

**Serves:** deviation DEPL-dShippedRelease-66

- **Departs from:** `DEPL-dShippedRelease-66@rev-3` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the Files touched list names no file of `memory/map/generated/`.
- **After:** `CARDS.md` and `symbols.json` of that directory are re-rendered in the pass commit by the map generator's write mode.
- **Cause:** builder discovery
- **Reason:** the dossier gains a glob and the checker gains two functions, and both files render from them.
- **Evidence:** `memory/map/features/spec-tokens.md` and `tools/check-spec-tokens.py#check_iso_date`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-66
- **Made-by:** lease-dShippedRelease
- **Origin:** written
