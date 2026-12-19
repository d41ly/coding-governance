---
name: remedy-offered-before-the-check-that-refuses-it
description: a refusal's remedy is offered by the first check that fails, and a later check the same input also fails refuses it again once the remedy is followed
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1#9
---

# The remedy is offered before the check that refuses it next

## Symptom

A chain of checks refuses an input at the first one it fails, and that check names the command that
gets past it. The user runs the command and is refused again, by a later check the same input fails
as well, which the first refusal never ran. The remedy was true for its own check and false for
the chain, and it reads as a promise that the input will now land.

## The instance

dReboundCard's closing diff review, round 1, item M2, review id 9
(`2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1`): route R5 in
`skills/session-kickoff/manifest-check.sh` tests that the brief is tracked before it tests that the
brief sits under the build's `prompts/` or is its `README.md`. An untracked brief outside that
folder was offered `git add -- <brief>`, and once added it was refused by the folder test.

## The fix

Offer a remedy only for input that clears every later check, testing those checks' conditions
where the remedy is decided, without reordering the chain's verdicts. KICK-dReboundCard-5 S1 sets
R5's remedy candidate only where the folder condition already holds, so the order of R5's two
refusals, from KICK-aRoutedQuill-1, is unchanged.

## Related

[[remedy-probe-opens-an-unchecked-path]] is the sibling on the same line: how the remedy decides,
where this record is about which input it may be offered for.
- It coexists-with TOOL-aUnmannedHelm-9, the adopter path that refuses a foreign repo before it adopts: that unit refuses first, and this class is the remedy printed before a later check refuses the same input.

## Gating

The instance is gated by the M2 R5 arm in `skills/session-kickoff/manifest-check.test.sh`, an
untracked file in the build folder outside `prompts/` that gets the bare refusal with no `git add`.
The class has no machine gate: no line predicate tells a remedy's guard from the later checks it
must clear, since which checks come later is the program's control flow, not its spelling.
