# Brief — TOOL-aTetheredBrood-43: the review of units 41 and 42, its medium and its two lows

**Serves:** research TOOL-aTetheredBrood-43
**Caused-by:** TOOL-aTetheredBrood-43

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D3 The review of kill and refusal code has converged, with no open high or medium finding.

## The brief

### Goal
Close the three items of `reviews/2026-11-28-review-TOOL-aTetheredBrood-41-42-diff-round1.md`, as the items state them. That review converged in round 1 with no blocker and no high: one medium and two lows, none able to cause a wrong kill or a wrong verdict. M4's severity rule promotes them all into this one unit.

### Items
1. Item 1, MEDIUM (id 3): no arm reaches the `or after` branch of `after = last or after` in `read_msys_identities`, where a resumed start dies before it prints its first row. Stage that case in `test_a_dead_read_resumes_after_its_last_whole_row`: a death on the resumed start's first environ read. The row wants the resume to keep the old resume point, so the next start walks on from it and not from the top. It is seen red over a copy with the line cut to `after = last`.
2. Item 2, LOW (id 1): after a resume, `parse_msys_identities`' blind line prints the end line's count beside a row total that includes the kept rows. So its two figures count different things. Print the figures the check compares, and stage a row that reads them.
3. Item 3, LOW (id 6): spec S3 says the `+ kept` term and `refused.text` are observed by AC1, but no cut removes either. Give each a cut its arm reds on.
4. Left-shift: item 2's disposition names a new class, `refusal-message-prints-a-figure-its-check-does-not-compare`. Item 2's row is its gate. Also record the class under `memory/gotchas/`, unless an existing class already states it, in which case extend that class's file.

### Acceptance
Each item has a criterion whose red case is its line above. Every new row reads its want over the landed file, and reds over the copy with its clause cut.

### Gates
The spec-format check; the census selftest at the close.

### Non-goals
- Any change to how a row is judged once read.
- `MSYS_STARTS`' value.
- The Windows read, the runner, and `leak_shapes.py`.
- Any other unit's spec.

### Limitations
C1 to C9 of the build's prompt. A figure with a unit carries PINNED or DERIVED on its line.

### Reuse
`test_a_dead_read_resumes_after_its_last_whole_row` and its `BASH_ENV` staging; the spec's `broken` harness of unit 41.
