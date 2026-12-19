---
name: a-suite-types-a-count-the-tree-grows
description: a suite arm asserts a typed number of something the shipped tree holds, such as roles, tags, legs, fragments or rows, so the arm reds the day the tree grows by one, whatever the change was
kind: class
universal: false
cause: method
language: none
platform: any
from: none — filed from an incident, not a review finding
---

# A suite types a count the tree grows

## Symptom

A kit suite goes red on a commit that never touched the kit's code. The failing arm expects a number,
"4 unit tag(s) resolved" or "2 entries", and the tree now holds one more: a tag added to a catalogue,
a fragment added to a kit, a leg added to a manifest. The code under test is right; the arm's literal
is stale. Because a slow suite runs only at a close or on an opt-in, the red surfaces builds later,
on main, and reads as an inherited red nobody owns.

## Where it bit

The roles suite's arm 31, `ac6b` in `tools/roles/adopt-roles.test.sh`, typed `4 unit tag(s) resolved`
while the catalogue it grades resolved 5, and was red on main until dEarlyRed's unit 2 derived it.
dEarlyRed's unit 3 swept every kit suite for the class
(`memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-literal-sweep.md`) and found one more:
`tools/process-monitor/adopt-process-monitor.test.sh` counted the wired hook entries in this
repository's own settings file against a typed 2, one per hook fragment the kit shipped then.

## Why

The arm's population is read at run time from a tracked file: a catalogue, the role files, a leg
manifest, a ledger, the repository itself, read in place or copied into a fixture. Its expected
number was read off the tree once, by hand, and typed. A count the arm builds itself, a fixture
manifest of three legs written in the arm, is the fixture's own fact and is not this class: nothing
outside the arm can move it.

## The fix

Derive the expected count in the arm, from the same file the code under test reads, by the suite's
own reader: `tomllib` or `json` for a catalogue or manifest, a line count for a ledger, `git ls-files`
for a tree population. Never derive it through the checker's own output: a guard that reads what it
guards passes whatever the checker counts. Assert the derived count is above zero too, so an empty
or unreadable source reds instead of agreeing at zero. A new suite arm that compares against a
number asks first where that number's population lives.

## Gated by

No machine gate. A line predicate finds a quoted number beside a noun of the tree's kinds, but nearly
every such line counts a population its own arm built: telling the two apart is data flow across an
arm's lines, which no line predicate reads. The sweep record keeps the predicate and its measured hit
mix. This record is the checklist entry, selected by `gotchas.py --for-diff` for a diff touching a
member suite, and a reviewer of any new count assertion in a suite asks where its population lives.
