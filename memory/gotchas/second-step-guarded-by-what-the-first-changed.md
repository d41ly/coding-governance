---
name: second-step-guarded-by-what-the-first-changed
description: the second of two steps runs only while the state reads as it did before the first, so a run that stopped between them never does the second again
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1#M8, 2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1#M3
---

# A second step guarded by the state its first step changed

## Symptom

A program writes a state and then does the work that belongs to it: closes a wait, writes an order, tells somebody. The second step
asks a condition on the state from before. A run that is stopped between the two, or whose second step failed once, is run again as
the procedure says. Now the state reads as changed, the condition is false, and the second step is skipped for good, with exit 0.

The tell to hand a reviewer: **stop the program between its two writes and run it again. Which step finds nothing to do, and was it
done?**

## Where it bit

The closing review of build `dShippedRelease`, round 1, found it in two areas.

- Area A, M8. A disposal in `tools/loop/deploy_items.py#run_review_disposal` set the `review` field to `disposed` and closed the
  review's wait only where the field had read `fired`. After one failed close no repeat of any verb closed that wait, and its
  ceiling raised a false owner item.
- Area B, M3. An update saved the receipt with the new hook hashes and worked out the Codex trust order near its end, from the
  hashes before against the hashes after. A run that died in between left them equal, so the resumed run ordered nothing and Codex
  went on skipping the changed hook.

## The fix

- Guard the second step by its own result: do it wherever it is not done, whatever the first step finds. A step that does nothing
  on a finished state needs no guard at all.
- Where the second step needs the state from before, write what it needs in the same save as the first.
- Give the case its fixture: the first step done, the second not, and the program run again.

## The check

No machine gate covers the class. This record is the checklist entry, and a reviewer asks the question above of a diff that
adds a step after a write of state.
