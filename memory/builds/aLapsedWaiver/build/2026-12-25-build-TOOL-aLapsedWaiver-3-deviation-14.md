# TOOL-aLapsedWaiver-3 deviation 14 — with several landed points a refused debt file names a merge ahead of the write

**Serves:** deviation TOOL-aLapsedWaiver-3

- **Departs from:** TOOL-aLapsedWaiver-3@rev-3 [2. Scope]
- **Hand-off:** spec-to-code
- **Before:** S12 says that `--debt-write` repairs whatever `--debt-check` refuses.
- **After:** where HEAD and the landed tip have several merge bases, `--debt-write` writes nothing, and the last line of a refusing `--debt-check` names two steps: commit the merge `git merge <ref>`, whose tip is then the one landed point, and then run `--debt-write`. With one landed point S12 holds as it stands.
- **Cause:** review finding
- **Reason:** deviation 13 made the write leave the file alone there, and the check still named that write alone, so its refusal had no way out.
- **Evidence:** item M1 of `memory/builds/aLapsedWaiver/reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-diff-review-round2.md`, and the S12 arm over the fixture `cross` in `tools/memory-tree/routed_commits.py`, which follows the two printed steps and ends with a clean check.
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of TOOL-aLapsedWaiver-2, under `build.divergence` at `proceed-recorded`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLapsedWaiver-2
- **Made-by:** owner
- **Origin:** written
