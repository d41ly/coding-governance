---
name: refusal-message-prints-a-figure-its-check-does-not-compare
description: a refusal prints a figure beside one its check never compares, so once the check gains a term the two figures count different things and the line points its reader the wrong way
kind: class
universal: false
cause: logic
language: python
platform: any
from: 2026-11-28-review-TOOL-aTetheredBrood-41-42-diff-round1#2
gate: process-monitor census selftest
---

# A refusal prints a figure its check does not compare

## Symptom

A check compares two operands, `if len(rows) != expected + extra:`, and its refusal prints a figure
that is not one of them, `"listed %s rows and printed %d" % (expected, len(rows))`. The two agreed
while the check had one term on each side. Once the check gains a term, the message still prints the
old figure, so the line counts two different things: it can print two equal figures for a read it
refuses, or name a surplus where the read is short. Nothing reds, since the check itself is right.

## Where it bit

`parse_msys_identities` in `tools/process-monitor/owner.py`, item 2 of
`memory/builds/aTetheredBrood/reviews/2026-11-28-review-TOOL-aTetheredBrood-41-42-diff-round1.md`.
After a resume, the check compared the parsed rows with the end line's count plus the rows kept from
starts that died, while the refusal printed the end line's count alone: "listed 5 rows and printed 7", PINNED
to the review's item 2, for a read that is one row short.

## The fix

Bind the compared figure to one local that both the condition and the message read, so the two
cannot count different things again. Then stage a refusal whose figures differ, and read the
message's text: a row that only asks whether the call refused cannot tell the right figure from the
wrong one.

## Its gate

This instance is gated by the `count` row of `test_a_dead_read_resumes_after_its_last_whole_row` in
`tools/process-monitor/selftest.py`, which feeds the parser a kept row and a last start one row short
and wants `the shell listed 3 rows and printed 2`. Nothing reads the class elsewhere in the tree:
joining a raise's format arguments to its condition's operands needs a parse of every raise, and
nothing here builds one.

## Related

`docstring-misnames-a-returned-value`, a text naming a value the code does not return, and
`arm-literal-strands-on-message-edit`, an arm stranded by a message edit. Here the message's figure
is not the operand its condition compares.
- It coexists-with `fail-count-reads-a-pattern-the-row-never-prints`: both print a figure that does
  not count what its reader takes it to count, but there a runner's count reads the wrong line shape,
  and here a refusal prints a figure its own condition never compares.
