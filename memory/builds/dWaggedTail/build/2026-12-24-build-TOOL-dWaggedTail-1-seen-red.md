# TOOL-dWaggedTail-1 — both readers seen red on the code before the unit and green on it

**Serves:** log TOOL-dWaggedTail-1
**Caused-by:** TOOL-dWaggedTail-1

The main loop made every run below on 2026-12-24, on node d, in clones on the temp drive outside this worktree.

The spend fixture ran whole at both commits. The driver suite did not run. A slice holding its prologue and the
one `driver-exhausted-by` block was refused as that suite, the owner having typed no `slow suites:` line, so the
arm itself is OWED. Its pattern was observed instead: `row-check.sh`, from the spec's section 6, counted both
readers' patterns over the row the driver wrote in the spend fixture, which ends
`· open TOOL-tHz-1 · cause spend-cap · pick close-incomplete`.

| Pattern | The row as written | Another pick | No pick |
|---|---|---|---|
| the suite's, at the base | 0 | 0 | 1 |
| the fixture's, at the base | 0 | 0 | 1 |
| the suite's, at the unit | 1 | 0 | 0 |
| the fixture's, at the unit | 1 | 0 | 0 |

**Evidences:** TOOL-dWaggedTail-1
- seen-red — `runtime selftest` — red `1142b3cb2645352decd1a9bf27e5d00dfee6af5c` — green `7a61e182c909c8e87c7a10a3318371a936ef91c1` — the code before the unit, whose match ends the row at its cause: the spend fixture's AC3 cap case
  - Red: `spend: FAIL — 7 case(s) · 1 failed`, that case alone, its matched rows `[]`.
  - Green: `spend: PASS — 7 case(s) · 0 failed`.
