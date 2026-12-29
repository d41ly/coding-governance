# KICK-aFullMint-2 deviation 8 — check 5 compares HEAD with the commit that made its stamp

**Serves:** deviation KICK-aFullMint-2

- **Departs from:** `KICK-aFullMint-2@rev-3` [§4 The walk of check 5]
- **Hand-off:** spec-to-code
- **Before:** S2, S3, §4 The walk of check 5, §5 risks, AC3 and AC4: S, the newest commit by date that moved the last-audit value, vouches for the watched files; its tree is compared only where S does not cover W, the newest watched commit; a rev-list that fails is red; the refusal lists the range from the commit the stamp names; and a merge that drops a change with no marker moved stays green.
- **After:** V is the commit that introduced the last-audit value HEAD carries, the last line of a git log -S over that value from the commit it names to HEAD. Check 5 is green exactly where the watched files at HEAD equal those of V, or differ from them by version markers alone; no V, or a git call that fails, is red. W, S, the candidate loop and the ancestor test are gone. Three flags hold it: --topo-order puts the introducing commit last whatever the dates, --ancestry-path leaves out a stamp picked onto a side that lacks the commit it names, and -m reads a merge against each parent, so a stamp made in a merge is found; --no-patch only keeps -m from printing. log.diffMerges is set to separate and textconv is off for that call, since either setting can hide the commit. The refusal lists the files between V and HEAD, names V and says a merge may have dropped an audited change. KICK-aFullMint-4 is closed by it, and markers raised and put back now read green.
- **Cause:** builder discovery
- **Reason:** Round 2 of the closing review showed a stale side's newer stamp vouching for a merge that dropped an audited change, a stamp made in a merge never found, and a refusal listing another range than the one compared; all three come from picking the stamp by date.
- **Evidence:** `skills/session-kickoff/manifest-check.sh#check_version_only_diff` and the C5 block that calls it; the rule was read over 976 landed commits in 2026-12-29-build-KICK-aFullMint-2-stamp-by-value
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aFullMint under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** KICK-aFullMint-2
- **Made-by:** lease-aFullMint
- **Origin:** written
