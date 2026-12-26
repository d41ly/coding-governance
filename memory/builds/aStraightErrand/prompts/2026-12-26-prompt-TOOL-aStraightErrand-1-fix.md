# Fix brief — aStraightErrand: the closing review's round 1, everything below the blocker

**Serves:** research TOOL-aStraightErrand-1
**Caused-by:** TOOL-aStraightErrand-1

## The brief

### Goal
Repair items M1 to M10, L1 and L2 of `memory/builds/aStraightErrand/reviews/2026-12-26-review-TOOL-aStraightErrand-1-closing-diff-round1.md`, and one gap that the command's first real use showed, in one pass. Item B1 is `TOOL-aStraightErrand-8`, built before this pass. Take each item's proposed fix unless the code says better.

### Items
1. M1 to M10, L1 and L2 of the review record.
2. G1 — the map. The commit hook stages the codebase-map render only where the work tree holds nothing the commit does not. One untracked work order in the tree, which is the usual case, and `close_pass.py` answers `not committed` with `STALE symbols.json — regen: python tools/codebase-map/gen_map.py --write` after minutes of hooks. The command runs that render itself before it commits, wherever the codebase-map kit is installed and a staged file lies outside the memory tree, and stages what the render changed under the map's generated folder. A kit that is not installed is a note, as the other optional parts are.

### Acceptance
Each item's own fix observed by a probe, the ones that name a missing check by that check seen red on a staged break. For G1: with an untracked file in the tree and a staged Python file that adds a function, one run answers `committed` and the commit holds `symbols.json`.

### Gates
The legs of section 7 of the spec of `TOOL-aStraightErrand-1`, at the close.

### Non-goals
- A new verb, a new flag or a new policy key.
- Any change to a hook, to the replayed wording of the role text, or to what the answer's first line says.
- Running a held suite. Where an arm sits in one, observe it by its own lines cut out, as the first pass did.

### Limitations
- The fix is a fix pass: no spec, a deviation record where the repair departs from the spec, one commit with `Pass: TOOL-aStraightErrand-1`.
- Two agents may share the machine's index. Bound every probe.
