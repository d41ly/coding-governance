---
name: held-now-read-as-held-throughout
description: a state that says a lock is held now is read as proof that it was held since some earlier event, so what happened in a gap is blamed on someone who did nothing wrong
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1#M4
gate: push-main self-test
---

# Held now does not say since when

## Symptom

A report says that a change was made while a lock was held, and names who ignored the lock. The code knows only
that the lock is held at this moment. The lock had expired, another holder took its turn, and the lock was then
taken again. The change made in that turn is reported as a breach.

## Where it bit

`cmd_land` in `tools/push-main.sh` read the state `renewed` as proof that the landing ticket was held since the
prepared merge was made. `--land` run twice after another build's landing named that build's commits.

## The fix

Record the state of the guarded thing in the lock when it is taken, keep it through each renewal, and compare from
that record. The ticket holds the default branch's tip as `base:`. A lock with no such record supports no report.

Comparing the age of the work with the age of the lock is the wrong fix. It hides a real breach where the lock was
taken again over older work that was still valid.

## Gated by

`tools/push-main.test.sh`, arms 79 and 80, one for each direction. Another lock with a report like it is not
covered.
