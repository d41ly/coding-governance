# Fix pass 2 — aFittedClock: a first install refuses over an operator's own .gitattributes edit

**Serves:** research DEPL-aFittedClock-3
**Caused-by:** DEPL-aFittedClock-3

## The prompt

> A first `apply` over a target whose .gitattributes the operator had edited and not committed must refuse by name, with its two
> regression checks. Leave the rest of aSparedReceipt out.

— the session that merges, relaying the owner's pick of this branch over aSparedReceipt, 2026-12-27

## The brief

### Goal

Carry one protection over from `branch/aSparedReceipt`, S4 and AC5 of DEPL-aSparedReceipt-1 at 9354ef3985, in one commit.

### Items

1. **The gap, reproduced at c5abc911c0** — a first `apply` over a target pinning every path exits 0 where the operator had edited
   `.gitattributes`, and where they had one untracked with `status.showUntrackedFiles=no`. Their lines are staged with gov's block.
   A second `apply` exits 2 in both, since the dirty-path precondition grades the file's receipt row outside gov's region.
2. **The design**, in `_cmd_apply` of `tools/govkit/govkit.py`, on the statements after `_pre_dirty` is bound, before any write:
   `.gitattributes` leaves `_pre_dirty`, then joins it where the receipt claims no row of that path and
   `git status --porcelain --untracked-files=all -- .gitattributes` prints anything or fails. `git diff HEAD` lists no untracked file,
   and the flag is needed because the operator's config can hide one. The `{".gitattributes"}` term of the guard's own writes goes,
   since `_pre_dirty` now answers it. Where a receipt claims the row, the precondition has already judged the operator's part.
3. **The arm** — `check_renormalize_guard` gains two cases over a first `apply`: an edited tracked `.gitattributes`, and an untracked
   one with untracked files hidden. Each exits 1 and the refusal names `.gitattributes` alone.

### Acceptance

- Both cases are RED over c5abc911c0 and GREEN over the change, by a direct call of `check_renormalize_guard`.
- Every other check of that function still passes, the second uncommitted `apply` and `apply --resume` among them.
- The comments at the guard and beside the new lines state the rule. A deviation record names the change to S3 of the spec.

### Non-goals

- No change to `update`, to `read_head_diff`, to the precondition, or to when the block is written and staged.
- Nothing else of aSparedReceipt.

### Gates

The lexicon and govkit selfcheck; `govkit selftest` is held.
