# TOOL-aSingleRefusal-5 deviation 2 — the page that lists when a render declines is not among the touched files

**Serves:** deviation TOOL-aSingleRefusal-5

- **Departs from:** TOOL-aSingleRefusal-5@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** `help/red-fix-lane.md` is the one help page the unit touches
- **After:** `help/commit-render.md` gains one item in its list of the reasons every render declines: a commit that does not write this repository's own index
- **Cause:** builder discovery
- **Reason:** the page lists every reason a render declines, S2 adds one that a user meets, and the charter holds a user-facing change open until its page under `help/` is current
- **Evidence:** the section "When it declines" of help/commit-render.md, and `write_commit_render` in .githooks/pre-commit
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aSingleRefusal under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSingleRefusal-5
- **Made-by:** lease-aSingleRefusal
- **Origin:** written
