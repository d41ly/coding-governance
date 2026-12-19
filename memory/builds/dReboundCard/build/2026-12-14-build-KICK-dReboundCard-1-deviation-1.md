# KICK-dReboundCard-1 deviation 1 — the pass commit carries memory/LIVE.md's re-render, a path the files-touched list omits

**Serves:** deviation KICK-dReboundCard-1

- **Departs from:** `KICK-dReboundCard-1@rev-1` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** §4's files-touched list names manifest-check.sh, its test, help/orientation-card.md and the kickoff manifest's re-stamp, and no generated index.
- **After:** the pass commit also carries what `gen_build_index.py --write` re-renders: memory/LIVE.md, dReboundCard's Landed-unclosed cell moving from 0 to 1; and, for this record, the build README's record count and records table, the spec's generated records block, and the dClosedLoop as-built view's deviation-record count.
- **Cause:** builder discovery
- **Reason:** the pre-commit hygiene leg's check 9 refused the commit: with LIVE_LANDED_UNCLOSED on, a staged product path outside the memory root moves the Landed-unclosed column, so the generated live index is owed in the same commit; this record is then an index input, so the renders it moves are owed beside it.
- **Evidence:** the refused commit printed `build-index: render owed under --staged — help/orientation-card.md is staged outside the memory root while LIVE_LANDED_UNCLOSED is on` and `memory/LIVE.md (stale — differs from a fresh render)`; the render's diff over LIVE.md is that one cell. (DERIVED from the builder's commit attempt)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass, under the build README's author-recorded value
- **Follow-through:** gap files-touched
- **Caused-by:** KICK-dReboundCard-1
- **Made-by:** lease-dReboundCard
