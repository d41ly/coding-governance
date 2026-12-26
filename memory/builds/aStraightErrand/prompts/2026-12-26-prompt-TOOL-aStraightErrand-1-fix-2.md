# Fix brief — aStraightErrand: the closing review's round 2, seven items

**Serves:** research TOOL-aStraightErrand-1
**Caused-by:** TOOL-aStraightErrand-1

## The brief

### Goal
Repair the seven MEDIUM items of `memory/builds/aStraightErrand/reviews/2026-12-26-review-TOOL-aStraightErrand-1-closing-diff-round2.md` in one pass. Where the record holds a skeptic's correction of a fix, take the correction.

### Items
1. The seven items of the round 2 record.

### Acceptance
Each behaviour item seen by a probe, and each missing check seen red on a staged break of the term it guards.

### Gates
The legs of section 7 of the spec of `TOOL-aStraightErrand-1`, at the close.

### Non-goals
- Any change to the role text, to an answer's first line, or to a hook.
- A new verb, flag, policy key or file beside the pass file.

### Limitations
- One commit with `Pass: TOOL-aStraightErrand-1`, and a deviation record where the repair departs from the spec.
- `roles render selftest` has a 300 s ceiling and its two closing-command arms already take 70 to 100 s each on a loaded machine. (PINNED) Add cases to a fixture that already runs before you add a run.
