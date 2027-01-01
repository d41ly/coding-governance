# Fix brief — one helper of a suite gets its name back

**Serves:** research TOOL-aPunctualBrief-2
**Caused-by:** TOOL-aPunctualBrief-2

One fix pass in the run's own tree `C:/projects/coding-governance/.claude/worktrees/brief-record-fix-ddfc21`. Nothing else is being built beside you.

The lander refuses to land this branch. Its merge-loss check reads the merge `bc32a245b5` as losing the definition `run_facts80` of `tools/roles/adopt-roles.test.sh`: that
merge renumbered arm 80 of this build to 81 and renamed the arm's helper with it. A definition the branch's tip carries clears the loss.

- In arm 81 of `tools/roles/adopt-roles.test.sh`, rename the helper `run_facts81` back to `run_facts80`, in its definition, its four calls and its `unset`. Say in the
  comment above the definition that the name is arm 81's first number, kept because the merge check reads a renamed helper as a lost one. The arm's number and its labels stay.
- Check it with `python tools/lexicon/lexicon.py --help` for the merge-loss verb, run over `ac6df385..HEAD` once the change is staged if the verb reads the index, and with
  `bash -n` on the suite. Run no slow suite: the block is unchanged but for the name.
- Close the pass with `tools/roles/close_pass.py`, as your role says. The `prepare-commit-msg` hook installed on this node is older than the tree's, so the commit check will
  refuse the trailer order. Where that is the only fault left, stop there: leave everything staged, return `not committed` with the path of your pass file, and the main loop
  makes the commit from it. Never bypass a hook.
