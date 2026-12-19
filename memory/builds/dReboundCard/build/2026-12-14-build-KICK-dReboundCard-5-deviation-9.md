# KICK-dReboundCard-5 deviation 9 — the M3 and M6 arms run in the card-wt3 worktree the suite already holds, not one added and removed for them

**Serves:** deviation KICK-dReboundCard-5

- **Departs from:** `KICK-dReboundCard-5@rev-1` [§4 The arms]
- **Hand-off:** spec-to-code
- **Before:** §4 adds a third worktree, `$TMP/card-wt3` on branch `card-wt3`, from the card clone before the two card-file arms, and removes it with `git worktree remove --force` and `git branch -D` after them, so every later arm sees the clone's two worktrees.
- **After:** the two arms run in the `card-wt3` worktree DL8 AC7 already adds as `CWT3` before the card-file block; nothing adds or removes a worktree or branch, and the M6 arm's empty commit and drift history land there and in the clone's common dir, the history removed after.
- **Cause:** builder discovery
- **Reason:** the suite already runs `git -C "$CCLONE" worktree add -q "$CWT3" -b card-wt3` for DL8 AC7 and never removes it, so the spec's add would fail on an existing path and branch, and the clone already holds three linked worktrees before the card-file block. No arm after DL8 AC7 reads `CWT3`, so reusing it leaves worktree B's card files and owners as the spec requires, with no second worktree to add and clean up.
- **Evidence:** `grep -n 'CWT3' skills/session-kickoff/manifest-check.test.sh` at the pass's base listed the add at the DL8 AC7 arm and no `worktree remove`. (DERIVED from the builder's probe)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass, under the build README's author-recorded value
- **Follow-through:** gap arms-worktree
- **Caused-by:** KICK-dReboundCard-5
- **Made-by:** lease-dReboundCard
