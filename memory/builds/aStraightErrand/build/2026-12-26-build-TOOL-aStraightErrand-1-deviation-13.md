# TOOL-aStraightErrand-1 deviation 13 — the command renders the codebase map before it commits

**Serves:** deviation TOOL-aStraightErrand-1

- **Departs from:** TOOL-aStraightErrand-1@rev-2 [3. Non-goals (OUT)]
- **Hand-off:** spec-to-code
- **Before:** rendering the codebase map is the commit hook's, and kit.toml does not change
- **After:** with a file outside the memory tree staged and the map installed, the command runs gen_map.py --write before the commit and stages the generated folder, a note where no map is installed; kit.toml declares that optional edge
- **Cause:** review finding
- **Reason:** item G1 of the fix brief: the hook declines to render where the work tree holds anything the commit does not, which one untracked work order does
- **Evidence:** tools/roles/close_pass.py run_pass; check_close_kits_arm red with the render cut
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aStraightErrand under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aStraightErrand-1
- **Made-by:** lease-aStraightErrand
- **Origin:** written
