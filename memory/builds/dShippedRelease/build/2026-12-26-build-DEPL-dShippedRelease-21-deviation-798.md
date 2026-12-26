# DEPL-dShippedRelease-21 deviation 798 — an inline row spells its paths through the prefix token

**Serves:** deviation DEPL-dShippedRelease-21

- **Departs from:** `DEPL-dShippedRelease-21@rev-5` [§4]
- **Hand-off:** spec-to-code
- **Before:** a row spells `source` and `exclude` relative to the tool root, `lib/resolve-python.sh`, and `kickoff_region` is one of two stems whose canonical is a kit file
- **After:** both keys open with the prefix token, `{prefix}/lib/resolve-python.sh`, and a row that does not is refused; the table at the pass holds no `kickoff_region` row, and its rows are carried as they stand
- **Cause:** builder discovery
- **Reason:** the install-prefix ban reads a bare kit path in any tracked file under the tool root and has no waiver, and the token is how every other descriptor path is spelled
- **Evidence:** `tools/lib/inline_blocks.py#derive_inline_rows`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-21
- **Made-by:** lease-dShippedRelease
- **Origin:** written
