**Serves:** log KICK-aKeptRoute-2
**Caused-by:** KICK-aKeptRoute-2

# Acceptance ledger — KICK-aKeptRoute-2, the list a refused commit ends with

Node `a`, 2026-12-02. Every observation below was made in the unit's first build pass, on the
working tree over `603073a46` holding the unit's whole change, before its commit. Each case was run
alone by direct CLI, `bash tools/hooks/actions-free.fixture.sh --plant <case>`, and its printed lines
were read. No suite, no bar and no `--selftest` ran.

**Evidences:** KICK-aKeptRoute-2

- AC1 — `probes-item` — exit 0, and every line it printed ends `exit 0 · (empty stderr)`, the
  `git commit -m x` line under each value of `actions.free` among them.
- AC2 — `commit-item` — the commit's line reads `exit 2`, the arm's `actions.free (read-only-probes)
  refuses this Bash commit` line and its remedy line, the heading, and one row, `item —`, whose
  command holds `--card --boundary --build tFix --session tFixSession-1`; it holds no `ready —`,
  `tree —` or `route —` row. The `echo x > f` line reads `exit 2` and no `Card preconditions`.
- AC3 — `commit-tree` — the line reads `exit 2`, the orientation refusal ending `the card was written
  in another tree`, the heading, a `tree —` row with `cd <tree> && /session-kickoff` and an `item —`
  row, and no `ready —` or `route —` row.
- AC4 — `commit-unoriented` — the line reads `exit 2`, the orientation refusal naming the sentinel,
  the heading, and `ready —`, `tree —` and `route —` rows, the route's command `/session-kickoff`;
  it holds no `item —` row.
- AC5 — `commit-unreadable` — the line reads `exit 2`, the orientation refusal, and `ready —` and
  `route —` rows; it holds no `item —` and no `tree —` row, the directory at the card file's path
  leaving the item unjudged.
- AC6 — `tools/hooks/scratch-guard.js#checkOriented` — the sed over the function printed its first
  `readCardPreconditions` call with `keys: ['ready', 'tree']`, the `checkAuthorizedReadme` call below
  it, and the second `readCardPreconditions` call below that, inside a `try`.
- AC7 — `FLOOR_ASSERTIONS` — the grep printed the pin at 889 under a line reading
  `889 = 884 + 5: RAISED by KICK-aKeptRoute-2 S6`; the pin the pass found was 884, PINNED by the
  spec's AC7, and five is DERIVED from the spec's case table.
- AC8 — `tools/hooks/README.md` — the grep for `Card preconditions` printed 3, DERIVED from the
  heading under the second check, the `not listed` line beside it and the heading under the
  `actions.free` arm.

Fix pass, 2026-12-02, over `21f16a16e`, by fix brief `2026-12-02-prompt-KICK-aKeptRoute-2-fix-brief`: the helper `unjudged` inside `tools/hooks/scratch-guard.js#readCardPreconditions` is renamed `buildUnjudgedRow` at its definition and its twelve calls, nothing else moved; `python tools/lexicon/lexicon.py --check` read `verb offenders 1449 over pin 1448` and exit 1 before the rename (1449 and 1448 PINNED, this pass's own reading of that command at `21f16a16e`, twelve DERIVED from the rename's diff) and exit 0 with no `verb offenders` line after it, `node -e` required the hook, and `commit-item` printed its heading and `item —` row as AC2 records.

- seen-red — `scratch-guard self-test` — red `7c685cecc037` — green `057db52a7` — this build's `actions-free.fixture.sh` run by direct CLI over the base's hook from a detached worktree: `commit-item`, `commit-tree`, `commit-unoriented` and `commit-unreadable` printed no `Card preconditions` heading, and each prints its list at the green commit by the builder's direct runs; the suite itself did not run

## What this ledger does not claim

- No case was run against the base hook in this pass. The RED-first observation of the five rows is
  the close's, by the spec's `New arm:` line.
- The scratch-guard suite did not run, so the five `check_free_line` rows were read against the
  fixture's printed lines by eye and the floor of 889 has no reading against the suite's own count.
  Whether an older row of that suite pins the end of an orientation refusal is unobserved too.
- The `tree` row carries one field beyond the spec's row shape, `found`, the card's tree cell as
  written: `renderOrientationDeny` prints that cell, and the check reads it through the row.
- An `item —` line absent under `## pointers` reads `unjudged`, beside the skipped and malformed
  lines the spec's row table names.
- The naming lexicon, run bare, exited 1 on the tree's standing offenders; none of the lines it
  printed names a file this unit touches.
