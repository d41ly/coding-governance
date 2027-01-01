# Fix brief — TOOL-aDistantLatch-1: the stderr check forks once

**Serves:** log TOOL-aDistantLatch-1
**Caused-by:** TOOL-aDistantLatch-1

## The brief

### Goal

Remove the second line-count fork that the unit's commit 9dbc8c5bd5 added to `check_stderr` in
`tools/hooks/scratch-guard.test.sh`. Change nothing else.

### Items

1. The pass legs reported `shell hygiene (a fork spent on builtin work)`: the file gained one `var-pipe` site. The new mode `end`
   repeats the line count of the mode `one`. Fold the two into one branch, `one|end)`, holding that count once, with the
   last-needle test run only for `end`. The site count returns to the figure its row in `memory/project/spawn-idiom-sites.txt`
   declares, and that row does not move.

### Acceptance

- `check_stderr`, extracted and called directly, still refuses under `end` a line whose last needle does not end it, two lines,
  and a missing needle, and under `one` two lines. It still admits the good case of each mode.
- The rows d2 and d3 keep their verdicts by direct calls of the hook.

### Gates

The pass legs after the commit, run by the main loop. Run no suite.

### Non-goals

- The line count of the file, `portability (shell lines only shrink)`, is widened by the main loop through
  `ratchet.py widen`. Touch no file under `memory/`.
- No change to `scratch-guard.js`, to the README, to a row or to `FLOOR_ASSERTIONS`.
