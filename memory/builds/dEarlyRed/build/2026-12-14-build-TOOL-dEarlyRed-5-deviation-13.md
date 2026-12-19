# TOOL-dEarlyRed-5 deviation 13 — the help page's runner command needs a usage row, and the map render moves CARDS.md, neither in the files-touched list

**Serves:** deviation TOOL-dEarlyRed-5

- **Departs from:** `TOOL-dEarlyRed-5@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the files-touched estimate names neither tools/govkit/usage.toml nor memory/map/generated/CARDS.md
- **After:** usage.toml gains the [[usage]] row script:{prefix}/run-gates/run-gates.sh (shape verb, its seven flags), help/bar-attribution.md anchors it with fingerprint d51671ee, and gen_map.py --write moves the run-gates card in CARDS.md beside symbols.json
- **Cause:** builder discovery
- **Reason:** docs_leg.py names a page command whose tracked entrypoint has no row UNROWED, and the page shows how to run the attributed bar; the dossier glob S7 adds changes the card counts gen_map.py renders
- **Evidence:** tools/govkit/docs_leg.py@fe1c6faf:532
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-5
- **Made-by:** lease-dEarlyRed
