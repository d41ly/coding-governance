**Serves:** research KICK-aFullMint-2 TOOL-aFullMint-1
**Caused-by:** KICK-aFullMint-2
**Answers:** memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-8-reuse-scout.md task-sha=e6819ef1f1de

# Reuse scout: what the two units added, against the house index

The scout ran at the close, after both units were built. The spec writers' reads of the index had not answered in their bound.

**outcome:** none-fits
**Index:** 4aedc533

## Matches
none

## Evidence

The scout built the index itself at 4aedc533, since the slot in its order was not filled.

- **A reader of marker moves alone.** None pairs the lines of a diff and masks a marker's number. The nearest is the inline marker filter in `tools/unattended/unattended.sh#check_cross_run_overlap`, which does neither.
- **The commit that introduced a value.** The nearest is `tools/memory-tree/deviation_join.py#read_row_commit`. It reads one path, it does not read a merge against its parents, and it ships in another kit.
- **A snapshot compared after a write, or a step repeated until nothing is owed.** The nearest closure is `tools/govkit/govkit.py#derive_marker_coupling`. It is static and works both ways, so it would raise kits whose bytes did not move, and it does not see what a regenerate command writes.

The two leftovers it named are filed in the build's `BACKLOG.md`: a comment in another kit that describes the check as it was, and two inline copies of the filter `derive_measured_paths` now owns.
