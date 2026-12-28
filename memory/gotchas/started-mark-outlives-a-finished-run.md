---
name: started-mark-outlives-a-finished-run
description: a mark written before a step is cleared on the step's best exit alone, so a run that finished is later read as one that was cut off
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1#M1
gate: annotations-read self-test
---

# The mark that says a run began stays after the run has ended

## Symptom

A step that can be killed leaves a mark before it starts, so that the next caller does not repeat it at once. The step
replaces the mark when it stores its result. It also has exits that finish and store nothing: a second check fails, or
the write itself does. Each of them leaves the mark, and the next caller waits for a run that is over.

The waiting looks like the design at work, since the mark is meant to make callers wait.

## Where it bit

`tools/hooks/annotations-read.js#readGrammar`, found by the aSparedStart closing review of 2026-12-27 (`memory/builds/aSparedStart/reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md`, M1). The hook
wrote a started item before it read the policy. Where `git config` did not answer, or the rename of the kept item failed,
the policy had answered and the item stayed. Every call of that worktree was then silent for five minutes.

## The fix

- List the exits of the step, and say for each one whether the mark stays. It stays only where a repeat would cost the
  same again: the step was cut off, or it was refused.
- Have the function that stores the result say whether it did, and clear the mark where it did not. Clear only the mark this
  run wrote: another run may have put its own mark, or its result, in the same place since
  ([[destructive-step-before-its-precondition]]).

## Related

[[remembered-state-used-past-its-own-expiry]] keeps a state past the time it carries. Here the time is right, and the run
it speaks of has already ended.

## Gated by

The M1 arms of `tools/hooks/annotations-read.test.sh`, where the config listing fails or the landed ref moves and the policy
answers. A failed rename takes the same branch and has no arm. Another kit's mark is not covered.

## What this does NOT say

- It coexists-with `procedure-omits-a-step-its-gate-demands`: there a text people follow leaves out a step, and here a
  program's own exit leaves its mark in place.
