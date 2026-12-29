# KICK-aFullMint-2 deviation 3 — a missing diff flag cannot red the settings arm, since the plumbing verbs read none of those settings

**Serves:** deviation KICK-aFullMint-2

- **Departs from:** `KICK-aFullMint-2@rev-1` [§6 AC6]
- **Hand-off:** spec-to-code
- **Before:** AC6 reads red when a flag of §4 is missing.
- **After:** The flags stand as §4 lists them and both settings arms pass, and neither arm reds when the external-diff flag is taken out.
- **Cause:** builder discovery
- **Reason:** diff-tree and diff-index of git 2.56.1 print a plain patch under an external diff program, a driver command, a textconv and colour set to always, so the flags are a guard for a git that differs and the arms observe the answer, not the flag.
- **Evidence:** `skills/session-kickoff/manifest-check.sh#check_version_only_diff`; the suite block passed whole over a copy without that flag (DERIVED from the builder's probe)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aFullMint under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** KICK-aFullMint-2
- **Made-by:** lease-aFullMint
- **Origin:** written
