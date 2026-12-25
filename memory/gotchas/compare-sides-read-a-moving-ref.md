---
name: compare-sides-read-a-moving-ref
description: a compare that runs its two sides one after the other lets each side resolve a ref such as origin/main for itself, so a fetch between them changes the input and the difference is blamed on the subject
kind: class
cause: logic
language: any
platform: any
from: 2026-12-25-review-TOOL-aUntrackedPacket-1-diff-review-round4#R4-L2
---

# Two sides of a compare, each reading the ref where it stands

## Symptom

A compare runs the old version of a tool, then the new one, and calls any difference the tool's. Both sides read a ref
that another session can move, such as `origin/main`. A linked worktree shares its refs with every other worktree of the
clone, so a detached tree does not fix them. A fetch between the two runs gives the sides different inputs, and equal
versions read as different.

## Where it bit

`TOOL-aUntrackedPacket-1`, node `a`, 2026-12-25, found by its review and never seen to fire. The re-pin's compare gained the
plain run of `deviations.py`, which reads `memory/DECISIONS.md` at `origin/main` and takes about a quarter of an hour a side.

## The fix

**Fix every ref either side reads before the first side runs.** Read the ref at the commit the compare's own tree is
detached at, or resolve it to a sha once and hand that sha to both sides. Pass any other ref through unchanged, so a version
that starts reading another ref still reads as different.

No machine gate: which refs a graded command reads is known only by running it. Arm CP13 of `tools/chain-packet.test.sh`
holds the one instance.
