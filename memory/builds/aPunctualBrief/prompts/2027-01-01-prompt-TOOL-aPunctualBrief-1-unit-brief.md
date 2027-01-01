# Unit brief — TOOL-aPunctualBrief-1, the reader and the commit check

**Serves:** research TOOL-aPunctualBrief-1
**Caused-by:** TOOL-aPunctualBrief-1

Build TOOL-aPunctualBrief-1 in the run's own tree, `C:/projects/coding-governance/.claude/worktrees/brief-record-fix-ddfc21`, from its spec alone:
`memory/builds/aPunctualBrief/spec/2027-01-01-spec-TOOL-aPunctualBrief-1.md`. Nothing else is being built beside you.

- The run record `RUN.md` already holds your unit's dispatch and brief rows, committed before you started. Leave it alone.
- Write the module first, run its `--fixture`, then the driver's edit, then the docs. Save the spec's `cc.sh` probe in your scratch folder and run it.
- Observe AC1 to AC6 and write the acceptance ledger beside the build's other records.
- A new shell line in `tools/unattended/unattended.sh` raises that file's row in `memory/project/shell-role.txt`, through the population's own door.
- Add the arms the spec names to `tools/unattended/unattended.test.sh`, and do not run that suite.
- Re-render what your change makes stale: the codebase map, the build index, the copied guide.
- End the commit message with the trailers in this order, and nothing after: `Pass: TOOL-aPunctualBrief-1`, then a `Gov-Session:` line with
  the value of `CLAUDE_CODE_SESSION_ID`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`. Until another build lands, the hook
  puts the session line last and the commit check refuses it.
- Hooks take minutes: give `git commit` a timeout of 600000 ms. Never bypass one.
