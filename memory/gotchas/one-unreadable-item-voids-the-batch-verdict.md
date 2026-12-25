---
name: one-unreadable-item-voids-the-batch-verdict
description: a check moves from one call per item to one call per batch, and one item that cannot be read ends the verdict on all the others
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-25-review-TOOL-aLapsedWaiver-1-diff-review-round1#1
---

# One unreadable item voids the verdict on a whole batch

## Symptom

A check that ran once for each item is made faster by one call for all of them. One item that the reader cannot parse now ends
the call, and the caller treats the end as "the check did not run". Every other item goes through ungraded.

## Where it bit

The push check of `routed_commits.py`, found by the closing review of aLapsedWaiver (`memory/builds/aLapsedWaiver/reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-diff-review-round1.md`, H1). A commit
subject that held the byte 0x1e ended the log parse. A bad commit in the same push was then published.

## The fix

- Keep "this check is not armed here" apart from "an item cannot be read", by its own exit, and refuse on the second.
- Frame records on a byte that no item can hold, such as the NUL of `git log -z`.

## Its gate

The arms in `tools/memory-tree/routed_commits.py` and the `rl` block of `.githooks/pre-push.test.sh` hold this instance. For the class,
ask of each batched check: what does one unreadable item do to the verdict on the others?

## What this does NOT say

It coexists-with `parser-drops-rows-it-cannot-place`: there the bad row is lost in silence, and here it takes the good rows with it.
