# TOOL-aMendedHold-7 — the dead-read resume arm stages the Git Bash rows its every-start case walks

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `process-monitor census selftest` fails alone at 41554698 on one arm,
`test_a_dead_read_resumes_after_its_last_whole_row`. The arm's every-start case needs eighteen Git
Bash processes on the node and stages none, so it is green on a busy node and red on a quiet one.
The arm changes to hold its own population, and to assert that it held.

## 2. Scope (IN)

- **S1** — The arm starts a held population of Git Bash processes before its first row and ends it
  after its last, sized from `owner.MSYS_STARTS` and the row its planted function dies on.
  Observed by AC1.
- **S2** — The arm's expectation gains one element: the count of held processes still alive after
  the last row equals the count started. Observed by AC2.
- **S3** — The leg is green alone at the fix commit with every existing element of the arm's
  expectation unchanged. Observed by AC3.

## 3. Non-goals (OUT)

- No edit to `tools/process-monitor/owner.py`. The defect is in the suite, and section 4 says why.
- No change to `owner.MSYS_STARTS`, to the planted function's third-row death, or to any element
  the arm expects today.
- No skip of the arm on a quiet node, and no retry of a red reading.
- The two sibling arms that plant a hangup, `test_a_shell_read_survives_sighup` and
  `test_a_failed_shell_read_is_blind`: neither depends on a row count.

## 4. Design

### The reading, diagnosed

The arm runs four cases against `owner.py#read_msys_identities`. Each plants a `BASH_ENV` file
whose `mapfile` function logs the row and, on its third call in one shell, hangs the shell up
(`tools/process-monitor/selftest.py#test_a_dead_read_resumes_after_its_last_whole_row`). The case
named `every` does so on every start, and expects the refusal `exit 256 on each of 6 starts`, six
starts, and three logged rows per start.

The reader resumes a start a hangup ended after the last row it printed, and returns the answer
of the first start that exits 0 (`tools/process-monitor/owner.py#read_msys_identities`). The walk
skips every `/proc` entry at or before the resume point (`tools/process-monitor/owner.py#MSYS_BODY`).
So each dying start consumes three rows, and a start reaches its third row only where three rows
still sort after the resume point. Six dying starts need 18 rows: DERIVED, three times
`owner.MSYS_STARTS`.

The base reading for that case is `(True, 6, False)` where
`('exit 256 on each of 6 starts', 6, True)` is wanted. Six starts ran, so five died. The answer is
a dictionary, so the sixth exited 0, which the planted function allows only when it was called
fewer than three times. The last element is false for the same reason: the sixth start logged
fewer than three rows. The node held between 15 and 17 walkable rows at that moment. The count at
the base run itself was not recorded, so that range is derived from the reading and the code.

A probe on 2026-12-02 confirmed the dependence on unchanged code. The arm's function was called
alone, outside the suite, while `/proc` listed 47 entries, and it printed
`ok   test_a_dead_read_resumes_after_its_last_whole_row`.

### Product or suite

The defect is in the suite. A start that walks to the end of `/proc` without dying has read
everything, and answering then is the reader's contract. The arm assumes a population it does not
establish, so its verdict follows whatever else the node is running. The other three cases need
four rows at most and share the assumption at a smaller size.

### The fix

Before the first case, the arm starts one spawner shell under the bash `scan_bash()` found, which
is the bash the reader resolves. The spawner joins a kill-on-close job from
`selftest.py#build_kill_job` and waits for one line on its standard input before it starts
anything, as `selftest.py#run_gated` does, so no child escapes the job. It then ignores `HUP`,
starts the held count of `/usr/bin/sleep` children with their output discarded, prints one line,
and waits for a second line. The arm reads the first line before it runs a case.

The held count is three times `owner.MSYS_STARTS`, with the three named once and shared with the
planted function's `++k == 3`. Held rows outlast every case, so each dying start passes at most
three of them and the sixth still finds three.

After the last case the arm writes the second line. The spawner answers with the count of its
children still running, from `jobs -pr`, and the arm appends whether that equals the held count to
`seen`, with `True` appended to the expectation. The job handle closes in the existing `finally`,
which ends the spawner and every child. The sleep is bounded at the leg's ceiling of 180 seconds (PINNED),
read from the leg's row in `tools/gate-legs.json`, so a child the job somehow missed ends by
itself.

The spawner's command string carries no `/proc/[0-9]`, so the planted `BASH_ENV` file does not act
in it. The spawner and its helper lines sit inside the arm; this unit mints no module-level name.
For the arm's duration another session's census sees up to 18 extra `sleep` rows on this node.

`selftest.py` is withheld from adopters as `project-owned`
(`tools/process-monitor/kit.toml@10acd2ea:33`), so no kit version moves.

### Alternatives rejected

- Having the planted function die on its first row. Six rows would do, and the element asserting
  that each start walks on from the one before it would assert less.
- Skipping the case below 18 rows (DERIVED). A skip is a hold the brief forbids, and it reads as coverage.
- Raising `OwnerRefused` from the reader when the last permitted start completes. That refuses a
  whole answer to satisfy a fixture.

### Files touched (estimate)

- `tools/process-monitor/selftest.py`

## 5. Acceptance criteria

- **AC1** — When `python -c` imports `selftest` from `tools/process-monitor`, calls
  `init_owned_tempdir()` and then `test_a_dead_read_resumes_after_its_last_whole_row()`, it prints
  the arm's `ok` line and `selftest.FAIL` is empty.
  Red when: the held population is not started and `/proc` lists fewer than 18 rows (DERIVED), the base
  reading.
  - `fixture:` Windows with a Git Bash; elsewhere the arm prints its `SKIP` line.
  - `cost:` about a minute, six bounded shell starts per dying case.
  - `figure:` DERIVED, three times `owner.MSYS_STARTS`.
- **AC2** — When the same `python -c` call runs with the spawner's loop bound lowered by one, the
  arm prints `FAIL` and its `got` list ends in `False` where `True` is wanted.
  Red when: the alive count is not compared with the held count, so a population that died reads
  green.
- **AC3** — When the leg `process-monitor census selftest` runs alone, it exits 1 at 41554698 and 0
  at the fix commit, and the assertion count on its last line at the fix commit is not below the
  base's.
  Red when: the every-start case still reads an answer where the refusal is wanted.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `figure:` DERIVED, both counts read from the two runs' own last lines.

## 6. Gates

`process-monitor census selftest` · `lexicon naming predicates`

The main loop observes the first leg red at the base and green at the fix commit, alone, and
records both readings under `build/`.

New arm: tools/process-monitor/selftest.py · covers AC2 · the spawner starts one child fewer than the held count · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 9. Reuse audit

The seam is `tools/process-monitor/selftest.py` itself: `build_kill_job` bounds the spawner,
`run_gated` is the wait-then-start shape it follows, and `scan_bash` names the shell.
`tools/codebase-map/reuse_lookup.py` was asked "self-test spawns Git Bash sleeper processes to hold
a process population" and ranked `scan_bash`, `scan_processes` and `read_process_table`; the last
two read a population and stage none.

Recall terms used: process-monitor census selftest dead read resume MSYS_STARTS hangup Git Bash
rows owner
