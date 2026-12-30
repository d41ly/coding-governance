# Spec brief — TOOL-aForeignRunner-3: a cold brief-recorded run costs a batch, not a process per unit

**Serves:** research TOOL-aForeignRunner-3
**Caused-by:** TOOL-aForeignRunner-3

Evidence: `memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-1-causes.md`. A claim about code here is a pointer: the code wins. Tier-2.

## Settled

- The outcome of every unit stays what it is. The leg's whole output over this repository, cold, is byte-identical before and after, and that comparison is the unit's first acceptance.
- No ceiling moves, and the store's key grammar and body grammar do not change.
- `build_commit` in `tools/unattended/lib-unattended.sh` stays the ONE predicate both history legs share. What changes is where it reads from: caches a caller opts into by declaring them, as `_SUBJ` and `_BC_MEMO` are. A caller that declares none, the driver among them, keeps today's reads.
- The walk visits only the commits that name the unit. The candidate map `BR_CANDS` in the leg already holds them, token to commits. The order, the cap and `TRUNCATED` must answer as the full walk does, so a candidate's place in the memoised range list decides, never the map's own order.
- The file list of a candidate commit comes from ONE batched `git show --stdin` over every candidate of every unit the store did not answer, with the same merge semantics as today's `git show --pretty=format: --name-only <sha>`.
- In the miss path of `check-brief-recorded.sh` the blob reads go through the `cat-file --batch` coprocess the leg already holds (`read_bh_blob`, `read_bh_info`), and the claim, the brief row and the hash are read in bash. The target is no process per unit on the common path.
- A failure of any batch falls back to today's read for what it did not answer, and never to an empty answer: an empty file list would grade a unit unbuilt.

## To settle in the spec

- Which of these `check-pass-order.sh` takes. It shares the walk, so it gains from the candidate map; say whether it declares the caches in this unit.
- The measured target. Cold, on this node, the leg has not finished in 20 minutes. Name a bound that leaves a runner whose forks cost three times ours well inside its 900 s (PINNED 2026-12-30), and how it is observed: a fork count over a fixture, not a clock.
- The arms, in `check-brief-recorded.test.sh` and `check-unattended.test.sh`: each cache's answer against the uncached one, over a merge commit, a commit naming two units, two candidates of which the earlier touches only records, a capped walk that truncates, and a batch that fails.

## Not in this unit

The verdict store itself, a store carried between runners, and the workflow file.
