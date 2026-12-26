# Third fix pass — aNumberedPlace: the two items of the review of the second fix

**Serves:** research TOOL-aNumberedPlace-1
**Caused-by:** TOOL-aNumberedPlace-1

## The brief

### Goal

Repair the two items of `memory/builds/aNumberedPlace/reviews/2026-12-25-review-TOOL-aNumberedPlace-1-diff-review-round3.md` in one commit.

### Items

1. **L1** — the hint of exit 6 for a place that did not come names that place, and not `Its object`. Row 105's pattern
   follows, and one more run of that row has an own live place 2 and an unreadable place 1.
2. **M1** — row 116 is removed, a deviation record says so, and `FLOOR_ASSERTIONS` falls by one. The review proposes to widen the
   guard of the leg. The main loop chose the removal: no other line of the lander is compared with its help page, and the
   leg is held on a plain bar whatever its guard says. The suite's `WHAT THIS DOES NOT CHECK` list says that the page's
   text is not compared.

### Acceptance

- Row 105 is red on the lander at 7efb7930c6 and green after the fix.
- Rows 93, 104, 106 and 112 stay green.

### Gates

The pass legs after the commit, run by the main loop. No suite runs without the owner's typed opt-in.

### Non-goals

- Those of the build's brief stand. Nothing beyond the two items changes.

### Limitations

- No write to this repository's origin. No ticket is released and no other worktree is touched.
- A departure from the spec is a deviation record. The spec's revision is folded after the pass.
