# Pins — aHeldSuite: TOOL-aHeldSuite-1, the two writing-practice legs' findings on the spec

**Serves:** research TOOL-aHeldSuite-1
**Caused-by:** TOOL-aHeldSuite-1

## The prompt

> Go

## The brief

### Goal
Pin the spec's four findings from the pass legs over the rev-4 pass, changing no design, as a rev-5 bump with its
revision-log line. `positional (the citation check alone)` reds line 374's `map_lib.py` line 53: write it as the blob-pinned
`tools/codebase-map/map_lib.py@50f0bb52:53`, the blob at base 9dcc07a99, since AC1's red-when describes the base line.
`writing practice (records and units)`'s pinned-facts reds `120 s` on line 265 and `600 s` on lines 266 and 490:
append `(PINNED, 2026-11-28)` on each line. The main loop pinned the same findings in this build's prompt records and
red-fix record 34 already. If the hygiene checks refuse a content edit to a CLOSED spec, say so and stop: the main loop
then reopens it with a status-only edit.

### Items
1. Line 374: `map_lib.py` line 53 becomes `tools/codebase-map/map_lib.py@50f0bb52:53`.
2. Lines 265, 266 and 490: each unpinned figure gains `(PINNED, 2026-11-28)` on its line.
3. The status line moves to rev-5 and §8 gains its revision-log line naming §4 and AC1.

### Acceptance
`python tools/playbook/positional.py check` and the writing-practice leg's pinned-facts arm read no finding in the spec,
and `check-memory-hygiene.sh --only 12 --spec` exits 0.

### Gates
`positional (the citation check alone)` and `writing practice (records and units)`.

### Non-goals
No change to the design, the scope, the acceptance criteria or any other line of the spec.
