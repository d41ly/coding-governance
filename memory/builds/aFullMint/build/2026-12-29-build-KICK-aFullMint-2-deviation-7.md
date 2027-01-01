# KICK-aFullMint-2 deviation 7 — check 5 compares the newest stamp's tree with HEAD, and the walk over commits goes

**Serves:** deviation KICK-aFullMint-2

- **Departs from:** `KICK-aFullMint-2@rev-2` [§4 The walk of check 5]
- **Hand-off:** spec-to-code
- **Before:** S2, S3, §4 The walk of check 5 and AC4 go on from a parent that read_version_only_parent names, and the third rejected alternative refuses to compare the tree at the stamp with HEAD.
- **After:** Where the newest stamp commit S does not cover the newest watched commit, check 5 is green only where check_version_only_diff reads the patch from S to HEAD as version-only; read_version_only_parent and the loop are gone. A range whose markers were raised and put back is an empty patch, so it stays red, as at b917efc7.
- **Cause:** builder discovery
- **Reason:** A stale side that raises its markers in its own commit makes the merge that keeps its files equal to that side, so git leaves the merge out of the path walk and no rule about parents sees the audited change it dropped. The rejected alternative compared the commit last-audit names, which is below a change bundled with its stamp; this rule compares S itself.
- **Evidence:** `skills/session-kickoff/manifest-check.sh#check_version_only_diff`; the arm vo-dropped-stamp-raised exits 0 on the checker of 850b2fa1dd and 1 on this one, every other arm of the block keeps its answer (DERIVED from the scratch run of the block)
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aFullMint under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** KICK-aFullMint-2
- **Made-by:** lease-aFullMint
- **Origin:** written
