# TOOL-dFreeFlow-14 deviation 11 — the pass_commit arm's subshell sources this kit's driver, which sources its library, since the fixture holds no trailer reader

**Serves:** deviation TOOL-dFreeFlow-14

- **Departs from:** `TOOL-dFreeFlow-14@rev-2` [Design]
- **Hand-off:** spec-to-code
- **Before:** §4 M6: the arm calls `pass_commit` in a subshell that sources `lib-unattended.sh`, as `tools/unattended/pass-tree.test.sh` does.
- **After:** the subshell sources `$HERE/unattended.sh`, the kit's driver, which sources `lib-unattended.sh` beside it, so `read_attribution_tokens` finds the `resolve_python` it calls and `commit_trailers.py` beside the library.
- **Cause:** builder discovery
- **Reason:** check-unattended.test.sh defines no `resolve_python` and its fixture copies no `commit_trailers.py`, so the library alone refuses with no python launcher; pass-tree.test.sh has both because it sources the driver at its top.
- **Evidence:** a scratch repository's call printed `read_attribution_tokens found no python launcher` with the library alone, and the pass commit with the driver sourced.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-14
- **Made-by:** lease-dFreeFlow
