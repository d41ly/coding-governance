# TOOL-dPinnedCorpus-2 deviation 1 — AC4's literal count reads the comment line AC1 requires, since the block above CORPUS_REV names the 0.81 pin

**Serves:** deviation TOOL-dPinnedCorpus-2

- **Departs from:** TOOL-dPinnedCorpus-2@rev-1 [AC4]
- **Hand-off:** spec-to-code
- **Before:** AC4's first probe, the e0f261ed..<unit commit> diff of test_recall_floor.py filtered to +/- lines and counted for 0\.81|0\.7500|0\.9091|0\.8182, prints 0.
- **After:** that probe prints 1: the added comment line above CORPUS_REV that names the 0.81 pin of SINGLE, as AC1 and §4 'The constant's comment' sentence 1 require. With comment lines dropped (a further grep -vE '^[-+][[:space:]]*#') it prints 0, so no asserted literal and no SINGLE pin moves; SINGLE's line is unchanged.
- **Cause:** builder discovery
- **Reason:** AC1 requires the comment block to name the 0.81 pin and AC4 counts every added line holding 0.81, so the two criteria cannot both hold as written. The goal and AC4's red-when (a literal or the SINGLE pin moving) hold, and the probe's literal count is the only part that departs.
- **Evidence:** Builder probe on node d at the unit's working copy over bd3a356915, 2026-12-23: git diff -U0 e0f261ed -- tools/memory-recall/test_recall_floor.py | grep -E '^[-+]' | grep -cE '0\.81|0\.7500|0\.9091|0\.8182' printed 1, the comment line; with grep -vE '^[-+][[:space:]]*#' inserted it printed 0. (DERIVED from the builder's probe)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dPinnedCorpus under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dPinnedCorpus-2
- **Made-by:** lease-dPinnedCorpus
- **Origin:** written
