# Spec brief — TOOL-aHonedEdge-14: the proof for a gate file is made simple and strict

**Serves:** research TOOL-aHonedEdge-14
**Caused-by:** TOOL-aHonedEdge-13

## What it is

The last change to the proof. Round 3 of the closing review confirmed eleven items and no blocker:
`memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-13-diff-review-round3.md`. The counts of the three
rounds are 17, 3 and 11, PINNED, so patching case by case does not converge. The answer is not another list of cases.

## What it has to do

1. **The dead-definition rule goes** (H1, H2, H3). `scan_dead` and all that only it needs are deleted. Taking a dead
   definition out of a gate file reads `unproven` again, and the pages say so. It is a refusal of good work, and safe.
2. **Constants by construction** (H4 to H7, M1). In a gate file, each comparison, slice, keyword or operation that holds a
   number or a name bound outside the function is compared whole, in source order, in a function and in the module body
   alike. One that changes or comes is refused, and one that only goes is not. No list of edit kinds. A star import that
   comes or changes is refused. Where the rule cannot tell, it refuses.
3. **The claim fits the rule.** The pages say that the check on constants is a filter in front of the graded runs, name
   what it does not see, and promise nothing wider.
4. **M2, M3, M4** as the review's corrected fixes word them: no printed command that can discard other work, a failed read
   of git refuses the drop, and an arm for the rule of two weak legs.

## Limits

- `tools/improve/prove.py`, `tools/improve/improve.py`, `tools/improve/selftest.py`, the kit's README, `help/improve.md`
  and the generated map. The change to `prove.py` takes out more lines than it adds, or the spec says why not.
- Stricter only: no commit that reads unproven, does-not-apply or behaviour-changed today reads proven after it.
- No new policy key, and no change of a default.

## Acceptance to spec

Each edit that round 3 lists is refused. The controls that make an ordinary script and a gate module compact are still
proven. The rule is run over the 42 commits of the trial, PINNED on 2026-12-27, and the spec states how many it refuses, for each look apart.

## After it

No fourth open round. The main loop checks this unit by the edits of rounds 1 to 3, old code against new, and records that
the review ended by this decision and not by a clean round.
