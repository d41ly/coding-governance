# DEPL-dShippedRelease-3 deviation 1091 — the tag is made with its message verbatim, from standard input, over a stale tag of its name

**Serves:** deviation DEPL-dShippedRelease-3

- **Departs from:** `DEPL-dShippedRelease-3@rev-5` [2 Scope S5]
- **Hand-off:** spec-to-code
- **Before:** The tag is made as git tag -a -F <notes file> <tag> <sha>.
- **After:** It is made as git tag -f -a --no-sign --cleanup=verbatim -F - <tag> <sha>, the notes on standard input. A push that ends in no release takes the local tag back out, and a tick reads only tags the remote advertises.
- **Cause:** builder discovery
- **Reason:** Git's own cleanup drops lines from a message, a signing setting would change the object, and a cut that died leaves a tag here that no remote holds.
- **Evidence:** `tools/govkit/kit_release.py#write_release_tag`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-3
- **Made-by:** lease-dShippedRelease
- **Origin:** written
