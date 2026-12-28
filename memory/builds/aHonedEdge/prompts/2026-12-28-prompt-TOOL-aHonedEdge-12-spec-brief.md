# Spec brief — TOOL-aHonedEdge-12: what lands is what was graded, under the policy that stands when it lands

**Serves:** research TOOL-aHonedEdge-12
**Caused-by:** TOOL-aHonedEdge-1

## What it is

The repair of items H7, H8, H9, M1, M2, M4 and M5 of the closing review, round 1:
`memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md`. Read the seven items whole, with
the notes for the fold.

## What it has to do

1. **H7.** The state of a settling lies outside the folder the improver is handed, under the repository's common git
   folder. `open`, `settle` and `--apply` use that one place, and a file planted beside the clone is not read.
2. **H8.** `improve.gates` is read after the grading, and once more before a gate batch is staged. Where it reads `owner`
   at that moment, nothing is staged and the batch becomes a waiting one, with its patch, its ask, its unit retired and
   the record saying where it went. A plain refusal is not enough: the item says why.
3. **H9.** A batch graded on top of another lands only where that other one stands on the branch as it was graded.
4. **M1.** A batch of a dropped or closed unit is not staged.
5. **M2.** `settle --drop` ends the step from any state, also where a unit has no readable spec.
6. **M4.** `--trigger` on the build's own slug asks for the step before the review is fired, by the skeptic's corrected
   fix. The check in `--review` stays, and its refusal says that the review has to run again over the improved head.
7. **M5.** The arms the item names, in `tools/unattended/unattended.test.sh`.
Every new check of `--apply` stands before the first line that stages anything.

## Limits

- `tools/improve/improve.py`, `tools/improve/selftest.py`, `tools/unattended/unattended.sh`, its test file and its verbs
  template, the documents that state the changed rules, and the generated files.
- The driver stands at its refusal ceiling of 352, PINNED at `8f3fbd1e36`: the two asks share one refusal site.
- A build that owes no step sees no other byte on stdout or stderr than before.
- The step never keeps a build from closing.
- The closed specs of this build stay as they are.

## Acceptance to spec

Each step the seven items suggest is an arm, seen red on the code before it: a forged state file, a policy that moves
between `settle` and `--apply`, the second unit applied first, a drop and then an apply, a drop with the spec deleted, a
trigger on a build that owes the step, and the opt-in at the derived base with the three ways the call can fail.
