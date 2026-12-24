# TOOL-dSteadyHold-2 deviation 5 — ratchet.py and record_kinds.py drop the pathspec modes so the five new probes23 rows hold under them

**Serves:** deviation TOOL-dSteadyHold-2

- **Departs from:** `TOOL-dSteadyHold-2@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names library_views.py and gen_build_index.py alone, and S5 adds five probes23 rows the AC1 AC2 AC4 arm grades under the four pathspec modes
- **After:** ratchet.read_root_confs reads through tree_lib.read_git_output and record_kinds.run_git drops the four GIT_*_PATHSPECS variables of tree_lib.GIT_ENV_LEAKS, so the rows hold under every mode
- **Cause:** builder discovery
- **Reason:** a direct probe of the five readers over a _fixture tree read ratchet.read_root_confs, record_kinds.read_tracked and record_kinds.check_home empty under GIT_LITERAL_PATHSPECS, because LL._run_git and record_kinds.run_git inherit the caller's modes, so the new rows would red the AC1 AC2 AC4 arm on moved= instead of turning it green
- **Evidence:** tools/memory-tree/record_kinds.py#run_git
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-2
- **Made-by:** lease-dSteadyHold
- **Origin:** written
