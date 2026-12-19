# KICK-dReboundCard-4 deviation 8 — the pass commit carries the generated index re-renders its records owe, paths the files-touched list omits

**Serves:** deviation KICK-dReboundCard-4

- **Departs from:** `KICK-dReboundCard-4@rev-2` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** §4's files-touched list names the checker, the card-store fixture, help/orientation-card.md, the measurement record, BACKLOG.md and the kickoff manifest's re-stamp, and no build index.
- **After:** the pass commit also carries what gen_build_index.py --write re-renders: the build README's record count and records table, this spec's generated records block, memory/LIVE.md's dReboundCard row, and the dClosedLoop as-built view's deviation-record count.
- **Cause:** builder discovery
- **Reason:** this pass's measurement record and deviation records are index inputs, so the renders they move are owed in the same commit, as KICK-dReboundCard-3's deviation 6 found for its own pass.
- **Evidence:** gen_build_index.py --write, run after the records were written, rewrote memory/LIVE.md, the dReboundCard README, this spec's records block and the dClosedLoop as-built view. (DERIVED from the builder's render)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass, under the build README's author-recorded value
- **Follow-through:** gap files-touched
- **Caused-by:** KICK-dReboundCard-4
- **Made-by:** lease-dReboundCard
