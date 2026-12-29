# DEPL-dShippedRelease-7 deviation 1112 — the block's row is one [[inline]] table of the lib descriptor, not a row typed in the resolver suite

**Serves:** deviation DEPL-dShippedRelease-7

- **Departs from:** `DEPL-dShippedRelease-7@rev-5` [2 Scope S1]
- **Hand-off:** spec-to-code
- **Before:** one new PARITY_ROWS row of resolve-python.test.sh carries remote_probe_py.
- **After:** The row is a table of tools/lib/kit.toml, which that suite reads its rows from, and the suite gains the comment that names the block. The engine also carries run_tree_kill_py and run_bounded_py, so a remote that hangs cannot outlast the bound.
- **Cause:** builder discovery
- **Reason:** PARITY_ROWS holds no typed row since DEPL-dShippedRelease-21, and a pipe a descendant holds would keep the old read past its timeout.
- **Evidence:** `tools/lib/kit.toml#remote_probe_py`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-7
- **Made-by:** lease-dShippedRelease
- **Origin:** written
