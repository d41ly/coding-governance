# Fix brief — the closing review's second round, five items

**Serves:** research TOOL-aPunctualBrief-1
**Caused-by:** TOOL-aPunctualBrief-1

One fix pass in the run's own tree `C:/projects/coding-governance/.claude/worktrees/brief-record-fix-ddfc21`. Nothing else is being built beside you. The evidence and the
judged fix of each item are in `memory/builds/aPunctualBrief/reviews/2027-01-01-review-TOOL-aPunctualBrief-1-diff-review-round2.md`; where a finder's fix was judged
instance-only, take the skeptic's. Make these repairs and arms, and nothing more.

- **M1** `tools/unattended/brief_row.py#scan_pass_commit`: read a unit from the subject only where the commit's `Pass:` value is empty or holds `none`. A fixture case,
  a sibling's trailered pass that names the unit, answers `misread`; see it red first.
- **M2** a fixture case for a commit that names the unit and wrote only under the memory root, which answers `misread`; see it red with the path condition removed
  and with `root` replaced by `folder`.
- **M3** `tools/roles/render_agents.py#check_close_pass_arm`: the literal guard reaches the two programs whose lines `RELAYED` matches, its searched text built from
  `close_pass.RELAYED`; see it red with one prefix altered.
- **L1** `tools/workflows/README.md` and the `facts` comment of `tools/workflows/unattended-unit.js`: the cut comes after `--dispatch`, `--brief` and the records commit.
- **L2** `tools/workflows/unattended-build.test.sh`: an attended run that passes roles carries `cutFacts` with neither `--brief` nor `--dispatch`; see it red with the
  mode test removed. Raise the floor.

How to work:

- Run each item's own check directly: the module's `--fixture`, the two role arms in process, the one harness row alone. The replay over the real history must still
  give 84 late, 6 misread and 41 stands. Run no slow suite and no merge bar; name what is owed.
- Re-render the codebase map, the build index and any generated copy your change makes stale.
- The run record already holds your dispatch and brief rows. Leave it alone.
- Commit by hand: the `prepare-commit-msg` hook installed on this node is older than the tree's, so `close_pass.py` is refused here. End the message with
  `Pass: TOOL-aPunctualBrief-1`, a `Gov-Session:` line with the value of `CLAUDE_CODE_SESSION_ID`, and the charter's trailer last. Give the commit a timeout of
  600000 ms, and never bypass a hook.
