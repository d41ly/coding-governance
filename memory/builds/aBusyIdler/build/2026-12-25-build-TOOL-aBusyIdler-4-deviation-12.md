# TOOL-aBusyIdler-4 deviation 12 — the git wrapper and two suites are touched too

**Serves:** deviation TOOL-aBusyIdler-4

- **Departs from:** `TOOL-aBusyIdler-4@rev-4` [4. Design, Rollout and Files touched; 9. Reuse audit, the seam]
- **Hand-off:** spec-to-code
- **Before:** the change is one function in one file, `tools/unattended/lib-unattended.sh`, and the seam is `read_first_commit_date` alone
- **After:** the `GIT` wrapper of the same file pins `log.showSignature=false` for each read through it, and the pass touches `tools/unattended/check-unattended.test.sh`, `tools/unattended/unattended.test.sh` and the first suite's row in `memory/project/shell-role.txt`, by a widen record; the library's own row stays
- **Cause:** review finding
- **Reason:** item 4 of the closing review, round 1: with that setting on and a signed add, the first log hands signature text to the second and the reader prints nothing; the wrapper covers both logs and the kit's other reads through it
- **Evidence:** `tools/unattended/lib-unattended.sh`
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of aBusyIdler under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-4
- **Made-by:** owner
- **Origin:** written
