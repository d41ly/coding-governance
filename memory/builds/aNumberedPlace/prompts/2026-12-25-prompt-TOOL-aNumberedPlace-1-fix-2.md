# Second fix pass — aNumberedPlace: the five items of the review of the first fix

**Serves:** research TOOL-aNumberedPlace-1
**Caused-by:** TOOL-aNumberedPlace-1

## The brief

### Goal

Repair the five items of `memory/builds/aNumberedPlace/reviews/2026-12-25-review-TOOL-aNumberedPlace-1-diff-review-round2.md` in one commit.
The review states each item's cause, its fix and its row, and its skeptics judged every fix sound. Build those fixes.

### Items

1. **M1** — a place that cannot be read and is numbered behind this landing's own live place holds nothing back. Filter it out
   at the end of `read_landing_places`, as the review says. A lower number still holds the turn.
2. **M2** — exit 6 for a place that cannot be read gets a hint of its own, and `help/landing.md` explains the waiting line,
   the exit 6 and the extra polls. Both texts give the same wait.
3. **M3, M4** — the three missing rows, over code that is right today.
4. **L1** — the comment above the ticket's rows. Prefer a pointer to the search that lists the stub's rows over a typed list.

### Acceptance

- M1's row and row 105's new hint are red on the lander at 82a3ee0ca4 and green after the fix.
- Each row of M3 and M4 is red on its staged break and green on the finished lander.
- Rows 87 and 92 to 111 stay green.

### Gates

The pass legs after the commit, run by the main loop. No suite runs without the owner's typed opt-in.

### Non-goals

- Those of the build's brief stand. Nothing beyond the five items changes.

### Limitations

- No write to this repository's origin. No ticket is released and no other worktree is touched.
- A departure from the spec is a deviation record. The spec's revision is folded after the pass.
