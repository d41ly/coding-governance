# KICK-aFullMint-2 deviation 9 — a stamp no commit holds yet vouches for the commit it names

**Serves:** deviation KICK-aFullMint-2

- **Departs from:** `KICK-aFullMint-2@rev-3` [§4 The walk of check 5]
- **Hand-off:** spec-to-code
- **Before:** Neither the spec nor the third fix brief states what an uncommitted stamp gets. The brief makes every stamp with no introducing commit red.
- **After:** Where the search succeeds and finds no commit, and the manifest at HEAD does not carry the value, V is the commit the stamp names. A stamp in the working tree that names HEAD is green, as before this pass, and one that names a commit below a watched change is red.
- **Cause:** builder discovery
- **Reason:** The adoption step of WIRE-INTO-PROJECT.md and the scaffolding step of the kickoff skill both run the full check over a manifest that is staged and not committed, and want exit 0. A red there would stop every fresh install and every repair checked before its commit.
- **Evidence:** `skills/session-kickoff/manifest-check.sh#check_version_only_diff` and the C5 block that calls it; the two vo-uncommitted arms of the suite
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aFullMint under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** KICK-aFullMint-2
- **Made-by:** lease-aFullMint
- **Origin:** written
