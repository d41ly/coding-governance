# DEPL-dShippedRelease-106 deviation 1322 — the one graph walk is counted by its flag, and takes the subject it looks for

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S78, 6 AC36]
- **Hand-off:** spec-to-code
- **Before:** The grep for `first-parent --min-parents=2` prints 1.
- **After:** It prints none, since the words are parts of a list. `--min-parents=2` stands once in `deploy_items.py`, in `derive_landing_merge`, which returns the merge, its parents and its subject. `read_prepared_merge` of DEPL-dShippedRelease-78 goes through it too.
- **Cause:** builder discovery
- **Reason:** Two callers ask for two merges: the nearest one, and the nearest one the lander prepared.
- **Evidence:** `tools/loop/deploy_items.py#derive_landing_merge`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
