# TOOL-aTetheredBrood-13 — acceptance ledger

**Serves:** journal TOOL-aTetheredBrood-13
**Caused-by:** TOOL-aTetheredBrood-13

No merge bar, no self-test suite and no gate leg ran in this pass. Every observation is a scratch
probe on node a, 2026-11-26, from base `c9c4b0a15`: `node -e` calls of the two hook files, greps of
the edited files, and the `LEAKJS` driver's text up to unit 11's cost rows lifted into scratch and
run over the tree's hooks folder, then over a folder holding the `leak-rows.js` and
`scratch-guard.js` of `8efcea31`. The only process started was `node`, and the `git show` it runs.
OWED AT THE CLOSE, by the main loop: the scratch-guard self-test whole with its verdict count, and
the `New arm:` line's RED-first: each new twin without its deciding row, and the view lines over a
copy whose `buildCommandView` skips heredoc bodies.

The driver now wants 147 verdict lines, 84 plus the 63 this unit adds (DERIVED): 24 rows, 19 twins
and 20 view lines.

**Evidences:** TOOL-aTetheredBrood-13
- AC1 — `scanHeredocBodies` — over `grep a <<< hello\ntail -f log` it printed `[]`.
- AC2 — `scanHeredocBodies` — over the quoted `sed 's/<</x/'` heredoc it printed `[{"from":35,"to":40,"quoted":true,"opener":4}]`; `grep -c "lastIndexOf('<<'"` over `leak-rows.js` printed 0.
- AC3 — the lifted driver — the five M1 misses and the here-string hit each printed `ok`; over the files of `8efcea31` the five misses answered R2 and the hit null.
- AC4 — the lifted driver — the eight rows of the M2 cross each printed `ok`; over the files of `8efcea31` the four quoted forms answered R2.
- AC5 — the lifted driver — both `bash -c` rows printed `ok` with R2, and the twin `the R2 test of an unread body` printed `ok`. Its red case without the rows is owed at the close.
- AC6 — the lifted driver — the miss `echo '<<E'` and the hit `# <<'E'` printed `ok`, and the twin `the opener filter` printed `ok`. Its red case without the rows is owed at the close.
- AC7 — the lifted driver — 34 `red twin` lines (DERIVED: 15 standing and 19 new), none FAIL, each of the 19 new names on one line.
- AC8 — the lifted driver — `read -t 5 <<< "$(tail -f /dev/null)"` printed `ok` with R2, and 20 `is the base` lines (DERIVED) each printed `ok`. Its red case is owed at the close.
- AC9 — `grep -cE` over `leak-rows.js` for the three deleted conditions printed 0, and every row of the lifted driver printed `ok`.
- AC10 — `check_leak_lines` — the lifted driver printed 138 verdict lines (DERIVED), none FAIL; with unit 11's nine cost and coverage lines it is the want, 147. The whole-suite count is owed at the close.
- AC11 — the header grep for `arithmetic` printed 1.
- AC12 — the state-table grep for `at most three ticks old` printed 1.
- AC13 — the "Taking it out" grep for `three ticks` printed 1.
