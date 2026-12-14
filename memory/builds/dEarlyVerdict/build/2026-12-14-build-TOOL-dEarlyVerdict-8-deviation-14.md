# TOOL-dEarlyVerdict-8 deviation 14 — the files-touched list gains the acceptance ledger and the codebase map's symbols.json

**Serves:** deviation TOOL-dEarlyVerdict-8

- **Departs from:** `TOOL-dEarlyVerdict-8@rev-1` [4. Design, Files touched (estimate)]
- **Hand-off:** spec-to-code
- **Before:** Files touched names seven paths and neither an acceptance ledger nor memory/map/generated/symbols.json
- **After:** the pass also writes memory/builds/dEarlyVerdict/build/2026-12-14-build-TOOL-dEarlyVerdict-8-1-acceptance-ledger.md and the regenerated memory/map/generated/symbols.json, each declared by --dispatch
- **Cause:** builder discovery
- **Reason:** the pre-commit hook refused the pass: memory hygiene's acceptance-ledger check wants a log record evidencing AC1 to AC8 of a CLOSED unit, and the codebase-map freshness test read symbols.json stale for the new check_lander_mint
- **Evidence:** memory/builds/dEarlyVerdict/build/2026-12-14-build-TOOL-dEarlyVerdict-8-1-acceptance-ledger.md#Evidences
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-8
- **Made-by:** lease-dEarlyVerdict
