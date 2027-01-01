# Fix brief 2 — KICK-aFullMint-2: check 5 compares the stamped tree, and the merge walk goes

**Serves:** research KICK-aFullMint-2
**Caused-by:** KICK-aFullMint-2

## The brief

### Goal
Close the case the first fix pass (850b2fa1dd) left open, at its cause. The stale side raises its markers in a commit of its own, a merge then keeps that
side's files whole and drops an audited change, and check 5 exits 0. Git leaves that merge out of the path walk, so no rule about a
merge's parents can see it.

### Items
1. **The rule.** The commit `S`, the newest that moved the `last-audit` value, vouches for the watched files as they stand in its tree. Where the newest watched commit
   `W` is not covered by `S`, check 5 is green only where `check_version_only_diff diff-tree "$S" HEAD` succeeds: the watched files at `HEAD` are those of `S` but
   for version markers. Otherwise, and where there is no `S`, it is red as today. No merge is read, and no parent is chosen.
2. **What goes.** `read_version_only_parent` and the loop over `tip`. `W` is read once, as in b917efc7. A `rev-list` that fails stays red. A tree whose `W` is covered by
   `S` runs the git calls it always ran.
3. **What stays.** `check_version_only_diff` as it is, the staged form, the texts of the refusals, and every arm of the block with the answer it has now.
4. **New arm.** The case of the goal: `old` forks below the audited change, raises its markers in its own commit, and a merge keeps its files whole with nothing else moved.
   It must read `check 5 FAILED`. Name it beside the four `vo-dropped` cases.
5. **Comments** at the function and at check 5 say the rule in item 1 and why no merge is read.

### Acceptance
- The new arm is seen to exit 0 on the checker of 850b2fa1dd and 1 on this pass's.
- Each other arm of the block keeps its answer. An arm whose answer would change is a divergence: return it, do not edit the arm.
- 1c1da64da2 and 161cf5a378 print no `check 5 FAILED` in scratch clones, as AC7 says. The main loop has read the diff from `S` to each of them, and to c22cc94d86: markers alone.
- `FLOOR_ASSERTIONS` rises by one.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, at the push boundary.

### Non-goals
- `tools/govkit/`, `tools/push-main.sh`, the budget rows, check 9, check 12.
- An edit of the spec: one deviation record names S2, §4 "The walk of check 5" and the third rejected alternative. That alternative compared the commit `last-audit` names, which is below an
  audited change bundled with its stamp; this rule compares `S` itself.

### Limitations
- This commit re-stamps `memory/guides/SESSION-KICKOFF.md`, since the checker is on the manifest's watch line. The rows of `memory/project/shell-role.txt` move to the new counts by that ledger's own route.
- The checker ships to adopters: bash 3.2 and any awk.
