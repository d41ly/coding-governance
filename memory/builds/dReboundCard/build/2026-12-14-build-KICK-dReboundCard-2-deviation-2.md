# KICK-dReboundCard-2 deviation 2 — S6's ask is already filed as TOOL-dReboundCard-4, so the pass files none

**Serves:** deviation KICK-dReboundCard-2

- **Departs from:** `KICK-dReboundCard-2@rev-1` [S6]
- **Hand-off:** spec-to-code
- **Before:** S6 files one ask with gov_record.py new ask in memory/builds/dReboundCard/BACKLOG.md, on the owner of tools/hooks/scratch-guard.js, naming renderOrientationDeny and --card --rebind; the files-touched list names BACKLOG.md for it.
- **After:** the pass files no ask and leaves BACKLOG.md as it is: TOOL-dReboundCard-4, filed 2026-12-14 in commit 6b78c627, is that ask, naming renderOrientationDeny, its cd <tree> && /session-kickoff remedy and manifest-check.sh --card --rebind --session <sid>, with its SEV row.
- **Cause:** builder discovery
- **Reason:** a second ask for one need would be a duplicate row on the same owner; AC6, a BACKLOG row naming both --card --rebind and renderOrientationDeny, already holds at BASE of this pass.
- **Evidence:** git grep -n -- '--card --rebind' -- memory/builds/dReboundCard/BACKLOG.md prints line 7, the TOOL-dReboundCard-4 row, which also names renderOrientationDeny; git log names 6b78c627 as the commit that filed it. (DERIVED from the builder's probe)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass, under the build README's author-recorded value
- **Follow-through:** ask TOOL-dReboundCard-4
- **Caused-by:** KICK-dReboundCard-2
- **Made-by:** lease-dReboundCard
