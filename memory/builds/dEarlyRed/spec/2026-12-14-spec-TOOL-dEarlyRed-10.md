# TOOL-dEarlyRed-10 — gate-guard suite arm GR4's fixture holds the runner it excludes, so the arm can fail

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-1 · base 4fb28718 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyRed-10-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyRed-10-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyRed-10-deviation-17.md](../build/2026-12-14-build-TOOL-dEarlyRed-10-deviation-17.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-10-widen-10.md](../build/2026-12-14-build-TOOL-dEarlyRed-10-widen-10.md) | widen | — |
| [2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md](../build/2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md](../build/2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-14-prompt-TOOL-dEarlyRed-8-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-8-spec-brief.md) | research | TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 |
| [2026-12-19-prompt-TOOL-dEarlyRed-9-2-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-9-2-spec-writer.md) | log | TOOL-dEarlyRed-9 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-19-prompt-TOOL-dEarlyRed-9-fold.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-9-fold.md) | research | TOOL-dEarlyRed-9 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-14-review-TOOL-dEarlyRed-8-landing-diff-review-round2.md](../reviews/2026-12-14-review-TOOL-dEarlyRed-8-landing-diff-review-round2.md) | diff-review | TOOL-dEarlyRed-3 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 |

<!-- /gen:spec-records -->

## 1. Goal

GR4 of `tools/unattended/gate-guard.test.sh` asserts that the many-kit self-test runner at
VERIFYING writes no grant, but the grant fixture plants only the kits `ka` and `kb`, so the command
names a file that does not exist there and nothing is granted whatever the hook does. This unit
plants the runner as a real file under a touched kit, so the absence GR4 asserts is one the hook's
`suite` filter produces. It closes H3 of the closing review, finding 11.

## 2. Scope (IN)

- **S1** — The grant fixture plants the run-gates kit's runner, `tools/<RUN_GATES>/run-selftests.sh`,
  carrying the `check_suite_grant` block the kit suites carry, and a `kit.toml` beside it, both
  added in the fixture's commit after `GR_BASE`, as §4 states. Observed by AC1, AC2 and AC3.
- **S2** — One liveness assertion ahead of GR4: the planted runner is a regular file carrying the
  block, and the fixture's `git diff --name-only` from `GR_BASE` to `HEAD` over the runner's kit
  prints a line. It scores on pass and on failure, and `FLOOR_ASSERTIONS` rises by one with its
  `RAISED` comment line. Observed by AC3 and AC5.
- **S3** — GR4's existing absence check of the grant directory after the runner's payload is kept
  as written; with S1 it can now fail. Observed by AC2.
- **S4** — The unit's pass leaves `memory/project/shell-role.txt` untouched, the row of
  `tools/unattended/gate-guard.test.sh` at 699, and reports the suite's measured count, 707 (both
  PINNED, read in the pass on 2026-12-14). The main loop sets the row to that count through
  `ratchet.py widen` after the passes of units 8 and 10 land. No spawn-idiom row of the suite moved.
  The growth is named here, so it owes a widen record. Observed by AC4.

## 3. Non-goals (OUT)

- No change to `tools/unattended/gate-guard.js`: the shipped hook behaves correctly today.
- No flag for an absence assertion whose input path the fixture lacks in the `harness arms` reading.
  That is the review's second left-shift for this finding, in another leg's kit, and the review
  exit's batch owns it.
- No change to arms GR1, GR2, GR3 or GR5. Kit `kb` stays untouched since `GR_BASE`, so GR2 still
  grades an untouched kit.
- No change to GR5's single payload, the review's L3, which the exit's batch owns.

## 4. Design

The grant fixture is built at `tools/unattended/gate-guard.test.sh@3399b868:902`: kits `ka` and
`kb`, each a `kit.toml` and a suite carrying the block, a first commit read as `GR_BASE`, and a
second commit, `two`, that edits kit `ka`'s `kit.toml` with `commit -am`. GR4 sends
`bash tools/${RUN_GATES}/run-selftests.sh` at VERIFYING and asserts `.git/suite-grants` stays absent
(`tools/unattended/gate-guard.test.sh@3399b868:951`). With no such file in the fixture,
`writeTouchedSuiteGrants` throws at its `statSync` and swallows it
(`tools/unattended/gate-guard.js@4db07e3b:903`), so the absence holds even with the filter
`hits.filter((h) => h.what === 'suite')` removed (`tools/unattended/gate-guard.js@4db07e3b:941`).

The edit, between `GR_BASE=` and `commit -q -am two`: make `tools/${RUN_GATES}/` in the fixture,
write its `kit.toml` as the other kits' are written, and write `run-selftests.sh` from the same
`printf` shape as the kit suites, carrying `$GR_BLOCK`; then `run_grant_git add -A`, so commit `two`
adds both. That kit is then touched in `GR_BASE..HEAD`, and the runner file carries the block and
sits under a `kit.toml`, so every condition of `writeTouchedSuiteGrants` holds for it but the `suite`
filter. S2's assertion sits immediately before GR4's `set_grant_phase VERIFYING`, so a fixture that
loses the plant reds there instead of passing GR4 by finding nothing.

### Files touched (estimate)

- `tools/unattended/gate-guard.test.sh`
- `memory/project/shell-role.txt`, the suite's row, through the widen door, by the main loop after the
  pass
- `memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-10-1-acceptance-ledger.md` (new)
- `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-10.md`

## 5. Acceptance criteria

The probes run in a fixture repository under `%TEMP%/er10` built as the suite builds its grant
fixture, with S1's plant: branch `b`, `.unattended.conf` naming `memory`, the kits `ka`, `kb` and
`run-gates`, and `memory/builds/x/RUN.md` at `phase: VERIFYING` with `run-branch: refs/heads/b` and
`base:` naming the first commit. `H` feeds a PreToolUse payload on stdin to a hook, with
`tool_name` `Bash`, `cwd` the fixture's root, `session_id` `s1` and the command
`bash tools/run-gates/run-selftests.sh`. `S` is a scratch tree under
`D:/tmp/claude/s/066523575844/scratchpad/dEarlyRed/wf/er10` holding copies of `tools/gate-legs.json`
and of `tools/unattended/gate-guard.js`, `run-lease.js` and `stop-guard.js` at those relative paths,
with the copy's `h.what === 'suite'` filter removed.

- **AC1** — When `H` runs against `node tools/unattended/gate-guard.js`, it exits 0 and the fixture's
  `.git/suite-grants` does not exist.
  Red when: the shipped hook grants the many-kit runner.
- **AC2** — When `H` runs against `S`'s copy, it exits 0 and the session file `s1.tsv` under the
  fixture's `.git/suite-grants` holds a line naming the runner's file name. In a fixture without S1's plant, the shape at `4fb28718`, the same copy
  writes nothing, observed first: that is the arm's vacuity this unit removes.
  Red when: the fixture still lacks a grantable runner, so GR4 cannot fail.
- **AC3** — When `git grep -n -e 'run-selftests.sh' -e 'GR_BASE=' -e 'commit -q -am two' --
  tools/unattended/gate-guard.test.sh` runs, a line writing the planted runner prints after the
  `GR_BASE=` line and before the `commit -q -am two` line.
  Red when: the plant lands after the commit, so the runner's kit is untouched and the arm is
  vacuous again.
- **AC4** — When `python tools/gate-lint/sh_hygiene.py --shell-role --measure .
  tools/unattended/gate-guard.test.sh` runs at the main loop's widen commit, after the passes of
  units 8 and 10 land, the count it prints equals the second field of that file's row of
  `memory/project/shell-role.txt`, and the moved row names this unit's widen record in its last field.
  Red when: the growth lands and the main loop never raises the row, so the next bar reds on it.
  figure: the count DERIVED by the measure mode at the widen commit.
- **AC5** — When `git grep -n 'FLOOR_ASSERTIONS=' -- tools/unattended/gate-guard.test.sh` runs, the
  value it prints is one above the value at `4fb28718`, and a `RAISED` comment line naming
  `TOOL-dEarlyRed-10` sits beneath it.
  Red when: S2's assertion lands without its floor, so losing it reds nothing.
  figure: both values DERIVED by the grep, at the unit's commit and at `4fb28718`.

## 6. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `unattended kit gate` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `adopt program selftest` · `adopt instructions selftest` · `recall floor` · `recall floor arms`

The hook's suite is withheld from the bar, so the close runs the unattended kit's suites directly at
VERIFYING, where TOOL-dEarlyRed-4's arm grants a touched kit's suite.

New arm: tools/unattended/gate-guard.test.sh · covers AC1 AC2 · GR4 over a fixture holding the planted runner under a touched kit, with S2's liveness assertion ahead of it; red with the `what === 'suite'` filter removed from `tools/unattended/gate-guard.js` as a staged break, where GR4 prints `FAIL GR4 the runner wrote a grant` · FLOOR_ASSERTIONS raised by one

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-14 · initial draft from the spec brief
  `2026-12-14-prompt-TOOL-dEarlyRed-8-spec-brief`, unit 10, closing H3 of
  `2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1`, grounded at `4fb28718`.
- rev-2 · 2026-12-19 · §2 S4 · §4 Files touched · §5 AC4 · §6 · folded
  `2026-12-14-build-TOOL-dEarlyRed-10-deviation-17`: the main loop widens the suite's shell-role row
  after the passes of units 8 and 10 land. §6 also names the two adopt self-test legs, whose guards
  read the kit.

## 9. Reuse audit

The seam this unit extends is the grant fixture's own kit loop in
`tools/unattended/gate-guard.test.sh`, its `printf` shape and `$GR_BLOCK`, which already plants a
suite carrying the block, and the suite's `run_grant_git` helper; nothing new is minted. `python
tools/codebase-map/reuse_lookup.py "test fixture plants a file so an absence assertion can fail"`
ranked generic fixture helpers (`fixture`, `build_fixture`, `write_fixture_files`,
`run_fixture_git`), none of them in this suite's shell, so no existing seam fits beyond the loop
being extended. Every line cited in §4 was read at `6114e181`, where both files are still the blobs
the review pinned at `4fb28718`.
The recall query was not run over the terms below in this pass: its run over TOOL-dEarlyRed-8's
terms printed nothing in twenty minutes, so no decision record is cited, and M7's regrounding
runs it from that line.
Recall terms used: gate-guard GR4 grant fixture run-selftests check_suite_grant suite filter VERIFYING
absence assertion vacuous.
