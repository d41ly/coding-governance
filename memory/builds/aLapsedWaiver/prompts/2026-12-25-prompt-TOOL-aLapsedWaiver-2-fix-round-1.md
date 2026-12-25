# Fix pass 1: the closing review's findings over units 1, 2 and 3

**Serves:** research TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3
**Caused-by:** TOOL-aLapsedWaiver-2

## The brief

### Goal

Every finding of `memory/builds/aLapsedWaiver/reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-diff-review-round1.md` is
repaired in one pass over the code of the three units, by the fix that the review keeps.

### Items

1. **H1.** A listed commit that cannot be read refuses the push as `routed-commits-unjudged`, and no longer ends as "did NOT run". Exit
   2 stays for a check that is not armed and for an older kit. The log parse no longer breaks on a byte that a subject can hold.
2. **M1.** The push hook clears the four pathspec variables of git beside the ones it clears today.
3. **M2.** An amend of a merge commit is not refused for naming no unit. The output names the case, and the help page lists it.
4. **M3.** What has landed is read from every merge base and not from one, in the leg and in both debt verbs. With more than one
   base `--debt-write` leaves the file as it is, says so and exits 0.
5. **M4.** The lander hands the remote it resolved to the merge and to the regeneration that it runs with `HEAD` detached.
6. **M5.** `--debt-check` refuses a cut log also where every row has landed and where there is no file.
7. **M6 to M11.** The missing arms, each seen failing first under the break that the review names.

### Acceptance

- Each arm that the review names under "Left shift" exists, and was seen red under its break and green after.
- The evidence that the review quotes for H1, M1, M2, M3, M4 and M5 is repeated before the fix and after it.
- Every arm of the three units that touches a changed function still holds.

### Gates

The quick checks, `tools/run-gates/pass-legs.sh`. Single arms and blocks alone: no self-test suite runs whole.

### Non-goals

- L1 and the folds of the deviation records. The spec writer does both after this pass.
- The refuted finding, id 2.
- Any other change of behaviour, and any other edit of `tools/push-main.sh`.
- The three new bug classes that the review names. The main loop files them.

### Limitations

- The hooks of this repository run from a trusted copy outside this tree. Changed hooks are tested in a scratch clone.
- `.githooks/pre-push` ships verbatim to other repositories.
- A kit path in shipped code is derived. `run-gates.sh --regen` runs before the commit.

### Reuse

`GIT_ENV_LEAKS` in `tools/memory-tree/tree_lib.py`, the exits of the push block from TOOL-aSingleRefusal-5, and
`read_whole_range`, which already compares a log with git's own count.
