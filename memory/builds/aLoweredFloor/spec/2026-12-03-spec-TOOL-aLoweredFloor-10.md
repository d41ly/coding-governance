# TOOL-aLoweredFloor-10 — the runner's path and scope reasons are one closed set, each checked, and its record counts what it scoped

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-2 · base d6688718 · streams tooling · order 8

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aLoweredFloor-10-1-acceptance-ledger.md](../build/2026-12-03-build-TOOL-aLoweredFloor-10-1-acceptance-ledger.md) | journal | — |
| [2026-12-03-prompt-TOOL-aLoweredFloor-10-brief.md](../prompts/2026-12-03-prompt-TOOL-aLoweredFloor-10-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The closing review left five findings on the runner's path and scope fallbacks: an evidence arm
that runs on a stale proof, reason words no check reaches, one stderr line that states the wrong
key, a scoped count the durable record never writes, and two reason tuples nothing reads. This unit
closes items H2, M7, L2, L3 and L4 of
`2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1`, so every reason word the
runner prints is a member of one checked tuple and has an arm that fails without it.

## 2. Scope (IN)

- **S1** — H2. Arm P5 of `tools/run-gates/run-gates.evidence.test.sh` moves to sit directly after
  P1, where `pp`'s proof is fresh, and gains a control asserting its run prints no
  `run-gates: paths — pp is keyed on the whole tree` line. Observed by AC1.
- **S2** — L2. The runner's read loop prints
  `run-gates: paths — <leg> keeps its guard's key: its reads.paths is not used` for a row whose
  thirteenth field is `!guarded`, in place of the whole-tree line. Every other `!` reason keeps the
  whole-tree line as it reads today. Observed by AC2.
- **S3** — L3. Each verdict-record writer of `tools/run-gates/run-gates.sh` writes a `scoped` key
  beside `skipped`: the count `scopeds` in the final writer, which writes GREEN or RED, and in the
  wall-breach RED writer, and the literal 0 in the REFUSED writer. Observed by AC3.
- **S4** — L4. The `keypaths` array of the runner is deleted, its declaration and its one append.
  `SCOPE_REASONS` in `tools/run-gates/pass_legs.py` gains `no proof was read`, and `PATHS_REASONS`
  in `tools/run-gates/py_reads.py` gains `no proof reader`, `not plain` and `guarded`, so each tuple
  holds every word the runner prints for its kind. Observed by AC4.
  **Readers:**
  by name: `tools/run-gates/run-gates.sh`, the only file that spells `keypaths`, at its
  declaration and its append, both removed by this item.
  by value: NO VALUE READERS — the array is appended per row and never read, the review's
  finding 10, and a repository grep finds no other spelling.
- **S5** — L4. `run_selftest` in `tools/run-gates/py_reads.py` gains one check: every `!`-opening
  reason literal and every `(False, "<word>")` fallback literal in the sibling `run-gates.sh` is a
  member of its tuple, a literal on a line naming `scope` read against `SCOPE_REASONS` and any
  other against `PATHS_REASONS`. Finding no literal of either kind fails the check, and a planted
  text carrying a word outside both is its failing case. Observed by AC4.
- **S6** — M7. Five arms over the lineage fixture of the evidence suite, one per reason word the
  read loop prints that no arm reaches today: `not plain`, `no proof reader`, `no proof row`,
  `guarded`, and a guarded leg whose argv names a tracked file with a non-plain byte.
  Observed by AC5 and AC6.
- **S7** — Arm 15a of `tools/run-gates/run-gates.test.sh` asserts the verdict record's `scoped`
  equals the count its closing line prints, and arm 15f asserts 0 where nothing was scoped.
  Observed by AC3.
- **S8** — `KIT_RUN_GATES_VERSION` moves one minor step past the value the builder reads, with the
  README marker beside it. `tools/run-gates/README.md` names the guarded wording, the `scoped`
  key and each tuple as the source of its reason list, and `help/pass-legs.md` says the run record
  counts the scoped legs. `FLOOR_ASSERTIONS` of each of the two suites rises by its new counted
  assertions. Observed by AC7.
- **S9** — The unit's acceptance ledger answers every criterion, records AC1's staged break as
  observed red, and marks each `New arm:` line of §7 as owed to the owner's slow-suite opt-in.
  NOT OBSERVED by a criterion of this spec: the ledger is the record the criteria are answered in,
  and hygiene's acceptance-ledger check grades its shape.

## 3. Non-goals (OUT)

- No change to which legs reuse, scope or skip. No key, guard or skip decision moves; the only
  runner output that changes is S2's stderr line and S3's record key.
- No manifest row gains `reads.paths`, and `tools/run-gates/paths-proof.txt` gains no row.
- No change to `pass_legs.py` or `py_reads.py` beyond the two tuples and S5's selftest check.
- No reason word is renamed or removed. A reader matching on today's words keeps matching.
- No new reason for the scope pass's own stderr line. `no proof was read` already prints there,
  and S4 only enters it in the tuple.
- No move of the runner's key, scope or path-read logic to Python. That is
  `TOOL-aLoweredFloor-12`, which reads this unit's literals where the runner then holds them.
  Both units write `tools/run-gates/run-gates.sh`, so their `order` values sequence them.
- No run of a suite, a pass leg or the bar by the pass. The arms are written and not run.
- No fix for items H1, H3, M1 to M6, M8 to M10, L1 or L5 of the review. Each is another unit's.

### Edges

- **hands-off** `TOOL-aLoweredFloor-12` — the closed reason tuples, the `guarded` wording, the
  deletion of the `keypaths` array, and the reason-literal check, which unit 12 carries into the
  logic it moves to Python.

## 4. Design

### What the code does today

- The manifest program sets the thirteenth field. A row with a guard reads `!guarded`
  (`tools/run-gates/run-gates.sh@107fa894:3107`). A row whose proof reader is absent or raising
  reads `!no proof reader`, the default of `proofs.get` at :3105. Any other unproven row reads `!`
  and the word `read_path_proofs` returned, a member of `PATHS_REASONS`
  (`tools/run-gates/py_reads.py@4ae8e33b:431`, which holds `no proof row` and `proof stale`).
- A scope sibling that raises gives every `scope_of` row `!no proof was read` (:3128). Any other
  unproven pair reads `!` and a word of `SCOPE_REASONS` (`tools/run-gates/pass_legs.py@e524fe40:74`).
- The read loop turns a proven path list that fails `check_plain_guard` into `!not plain` (:3252),
  appends the field to `keypaths` (:3254), which nothing reads, and prints one line for every `!`
  field (:3255): `run-gates: paths — <leg> is keyed on the whole tree: <reason>`. For `!guarded`
  that line is false, because :3258 keys the leg on its guard.
- `grep -nE` for a quoted `!` word or a `(False, "<word>")` literal over the runner finds exactly
  four: :3105, :3107, :3128 and :3252. That count is PINNED at blob `107fa894`.
- `scopeds` is counted at :4778, named on the closing line at :6168, and subtracted from `ran` at
  :6197. The wall-breach RED writer (:6253-6267), the REFUSED writer (:6284-6296) and the final
  writer (:6494 onward) write `skipped` and no scoped count.
- P5 (`tools/run-gates/run-gates.evidence.test.sh@8d8354e2:2284-2288`) runs after P4 (:2271-2283)
  appended a byte to `fx/reader.py`. Nothing re-proves `pp` between them, so `pp`'s field is
  `!proof stale` and its `keyspecs` entry is empty, and P5 cannot see the break it names.
- The guard pass reads `guards[$i]` (:3772-3777 of the runner). The break H2 names reads
  `keyspecs[$i]` there instead. For a proven `pp` that entry is `fx/`, `gp/` and `fx/reader.py`
  joined by US, which a comma read leaves as one non-plain pathspec matching nothing, so `changed`
  answers unchanged and the guard pass skips `pp`. On a stale proof the entry is empty and the
  guard pass passes `pp` over, broken or not.

### S1 — P5 after P1

P5's block, its comment and its `GATE_BASE="$(cd "$RU_T" && git rev-parse HEAD~1)"` bar move
unchanged to sit after P1's env assertion. There `HEAD` is the `other` commit, so the diff is
`other` alone, exactly the diff P5 was written for, and the proof row committed before the earning
bars is fresh. One assertion is added to P5: `! grep -q '^run-gates: paths — pp is keyed on the
whole tree' "$REC_OUT"`, so the arm fails whenever its fixture is on the fallback. P2 to P4 then
run unchanged: P5's bar is not a full bar, so it writes no lineage `full` row P2 to P4 read
(UNVERIFIED; the builder confirms P2 to P4 still pass their probes with P5 moved).

### S2 — the guarded wording

At :3255 the read loop chooses its line by the field. `!guarded` prints the S2 line and any other
`!` field prints today's line. The `guarded` word stays the field's value, so S4's tuple still
names it.

### S3 — the `scoped` key

One `printf 'scoped\t%s\n'` line beside `skipped` in each of the three writers: `"${scopeds:-0}"`
in the final and wall-breach writers, `0` in the REFUSED writer, which ran nothing. The key is
additive: the record is read by key, so no reader moves.

### S4 and S5 — one tuple per kind, and its check

`SCOPE_REASONS` becomes `no parent row`, `no case entry`, `no proof row`, `proof stale`,
`no entry script` and `no proof was read`. `PATHS_REASONS` becomes `no proof row`, `proof stale`,
`no proof reader`, `not plain` and `guarded`, under a comment calling it closed as
`SCOPE_REASONS`' comment does. `read_path_proofs` and `read_scope_proofs` still return only their
own words; the tuples are the vocabulary of the field, and a word only the runner can know is a
member because the runner prints it.

S5's check is local code inside `run_selftest`: it reads `HERE / "run-gates.sh"`, imports
`SCOPE_REASONS` from the sibling `pass_legs` there and nowhere else, collects the words by the two
patterns of §4's grep, and checks each against its tuple by the line's naming of `scope`. It runs
the same function over a planted three-line text carrying `kpaths[x] = "!planted"`, which must
yield `planted` as a miss. An empty collection over the real runner is a miss too, so a runner
whose literals moved elsewhere reds the check instead of passing on nothing.

### S6 — the five reason arms

Each arm runs on the lineage fixture after P4 and before `ru_done`, with its own manifest row
written by `write_ru_legs`, an earning plain bar and full bar first, and an `other` commit before
the asserted bar, as P1 does. Each asserts its stderr word and what the leg did.

| Arm | Fixture | Asserted |
|---|---|---|
| N1 `not plain` | row `pn`, unguarded, argv `python fx/reader.py`, `reads.paths` `fx/` and `g p/`; its proof row written through `write_paths_record` with the digest `derive_paths_digest` computes, and `--paths-check` printing `paths: pn · proven` as the control | stderr `run-gates: paths — pn is keyed on the whole tree: not plain`; under lineage `GATE ok    pn` and no `GATE reuse pn` |
| N2 `no proof reader` | `py_reads.py` deleted from the scratch kit and committed | the bar exits 0, stderr names `pp` and `no proof reader`, `GATE ok    pp` |
| N3 `no proof row` | `py_reads.py` restored, `pp`'s row deleted from `paths-proof.txt` and committed | stderr `run-gates: paths — pp is keyed on the whole tree: no proof row`, `GATE ok    pp` |
| N4 `guarded` | row `pg`, argv `python fx/reader.py`, guard `gg/`, `reads.paths` `fx/` and `gp/` | stderr carries S2's line for `pg` and no whole-tree line for it; a commit under `gp/` alone leaves `GATE reuse pg` under `GATE_REUSE=1`, and a commit under `gg/` gives `GATE ok    pg` |
| N5 non-plain argv | row `pd`, argv `bash`, `fx/a b.sh`, guard `gd/`, the script tracked | under `GATE_REUSE=1`, `GATE ok    pd` and no `GATE reuse pd`, with `GATE reuse pa` in the same run as the control |

N1 writes its proof row by the module's own functions because the row is the precondition, not the
subject: the arm grades the runner's read, and `--prove-paths` over a spaced path is another
question. N4's two commits are the discriminating pair: a key on the paths would move on `gp/` and
hold on `gg/`, a key on the guard does the opposite. `fx/reader.py` reds only on a `gp/f` holding
`broken`, so the `gp/` commit writes another word.

### S7 — the record arm

Arm 15a gains `check_hv_value "scope: the verdict record counts the scoped child" "$(read_hv_record
"$SOR" scoped)" 1`, the 1 read off the closing line's `(1 scoped)` the arm already asserts. Arm 15f
gains the same read expecting 0, after its last bar. `read_hv_record` is the suite's own reader
(`tools/run-gates/run-gates.test.sh@703f59a5:3664`).

### Figures

- The literal count of four is PINNED at blob `107fa894`; S5 re-derives it on every selftest run.
- The floors are DERIVED at build time: the evidence suite's from 372
  (`tools/run-gates/run-gates.evidence.test.sh@8d8354e2:371`) by every new `ok … || nope` pair,
  and the canary's from 524 (`tools/run-gates/run-gates.test.sh@703f59a5:382`) by S7's two.

### What this does not check

- That a reader of the run record uses `scoped`. None does today; the key is for a human reader and
  the drift report.
- A reason word printed by a line outside the four literal shapes S5 reads, such as one built by
  string concatenation in bash. Such a word reaches neither the tuple nor the check.
- That the tuples are complete for words a future sibling module returns. S5 reads the runner, not
  the modules.
- N1 does not run `--prove-paths` over a non-plain set.

### Inventory

No new identifier beyond the verdict key `scoped`, the arm labels N1 to N5, and the leg names `pn`,
`pg` and `pd`, which live in fixture manifests only. No repository naming cell grades them.

### Files touched (estimate)

- `tools/run-gates/run-gates.sh` — S2, S3, S4's array, the version.
- `tools/run-gates/pass_legs.py` — S4's tuple.
- `tools/run-gates/py_reads.py` — S4's tuple and S5.
- `tools/run-gates/run-gates.evidence.test.sh` — S1, S6 and the floor.
- `tools/run-gates/run-gates.test.sh` — S7 and the floor.
- `tools/run-gates/README.md` — S8.
- `help/pass-legs.md` — S8.
- `memory/guides/SESSION-KICKOFF.md` — its `last-audit` re-stamp, since its `watch:` line names the
  runner.

### Alternatives rejected

- Re-proving `pp` after P4 and leaving P5 in place. Rejected: it adds one `--prove-paths` run and a
  commit to a suite already past its budget row, and moving P5 reaches the same fresh proof with
  none. Both satisfy AC1, so the cheaper one is taken.
- Dropping the two tuples instead of completing them, which the review offered. Rejected: the
  owner asked for the tuples as the single source, and a reader may match on the words.
- Skipping the stderr line for `guarded`. Rejected: the line is the only sign a declared set is
  not used, and the review's left-shift gate asserts a wording.
- Placing S5's check in a new selftest of `pass_legs.py`, which has none. Rejected: `py_reads.py`
  already has `run_selftest`, run by `tools/run-gates/run-gates.gov.test.sh@04ddbe86:764`.

## 5. Production-readiness checklist

- security: N/A — no new write path, input or surface. N1 writes a proof row inside the fixture.
- perf / scale: the runner gains one `case` per row and three `printf` lines. The selftest reads
  one file. The evidence suite gains about eight fixture bars across N1 to N5, which the
  suite's budget row has not priced.
- error / empty / loading states: S5's empty collection is a miss, not a pass.
- observability: S2's line names the key a guarded row really takes, and S3's key puts the scoped
  count in the durable record.
- risks: the evidence suite's budget row grows tighter; the review's M10 owns its remeasure.
- testing: AC1 to AC7 are probes and greps of the unit's own code; the arms of §7 are the main
  loop's at the close, on the owner's opt-in.
- migration: N/A — an added key, read by key; a record without it is an older run's.
- user docs: `help/pass-legs.md` and `tools/run-gates/README.md`, by S8.

## 6. Acceptance criteria

The fixture probes build the evidence suite's lineage fixture in a scratch repository under the
system temp directory, outside the worktree, with this tree's kit files copied in, the stub leg
`pp` and the guarded `pa` written as P1 to P5 write them, and `pp` proven and committed. A
"fixture bar" is the copied runner run from that repository's root. Every command below runs from
the worktree root unless it names the fixture.

- **AC1** — When a fixture bar runs with `GATE_BASE` at `HEAD~1` after the `other` commit, its
  output holds `GATE skip  pa` and no `GATE skip  pp`, and no line opening
  `run-gates: paths — pp is keyed on the whole tree`. With the guard pass of a scratch copy of the
  runner reading `keyspecs[$i]` in place of `guards[$i]`, the same bar prints `GATE skip  pp`.
  With that copy and a byte appended to the fixture's reader script and committed, as P4 does, it
  prints no `GATE skip  pp`, which is the vacuity S1 removes. In the evidence suite,
  `grep -nE '^# P[25]' tools/run-gates/run-gates.evidence.test.sh` prints the P5 line before the
  P2 line, and P5's block holds a `paths — pp is keyed on the whole tree` control.
  Red when: P5 still runs after P4, or its fallback control is absent.
- **AC2** — When the fixture's manifest gains a row `pg` carrying both the guard `gg/` and
  `reads.paths`, a fixture bar's stderr holds
  `run-gates: paths — pg keeps its guard's key: its reads.paths is not used` and no line
  `run-gates: paths — pg is keyed on the whole tree: guarded`.
  Red when: the read loop prints the whole-tree line for a guarded row.
- **AC3** — When `grep -cF "printf 'scoped\t" tools/run-gates/run-gates.sh` runs, it prints 3. When a
  fixture bar runs over the scope stub pair arm 15 of the canary suite builds, with both legs due
  under `GATE_FULL` set, its closing line carries `(1 scoped)` and its run
  record's `verdict` file carries `scoped` 1; a bar with the parent guard-skipped carries `scoped` 0;
  and a bar whose every leg is `subject` `kit` exits 2 with `scoped` 0 in its `verdict` file.
  Red when: a writer leaves the key out, or writes a count the closing line does not print.
- **AC4** — When `grep -c keypaths tools/run-gates/run-gates.sh` runs, it prints 0. When
  `python tools/run-gates/py_reads.py --selftest` runs, it exits 0. With `guarded` removed from
  `PATHS_REASONS` in a scratch copy of the kit, the copy's `py_reads.py --selftest` exits 1 naming
  `guarded`; with the copy's runner holding none of the four literals, it exits 1 naming the
  empty collection.
  Red when: a literal the runner prints is outside its tuple and the selftest passes, or the
  check passes over a runner it read nothing from.
  figure: the four literals are PINNED at blob `107fa894`.
- **AC5** — When a probe stages N1 to N4 of §4 on the fixture, in order, each fixture bar's stderr
  holds its row's line: `not plain` for `pn`, `no proof reader` for `pp`, `no proof row` for `pp`,
  and S2's line for `pg`. `pn` prints `GATE ok    pn` and no `GATE reuse pn` after the `other`
  commit, N2's bar exits 0 with `GATE ok    pp`, and `pg` prints `GATE reuse pg` after a `gp/`
  commit and `GATE ok    pg` after a `gg/` commit under `GATE_REUSE=1`.
  Red when: a reason word stops printing, a missing proof reader stops the bar, or a guarded
  row's key follows its paths.
- **AC6** — When a probe stages N5, a fixture bar under `GATE_REUSE=1` after an earning bar and an
  `other` commit prints `GATE ok    pd` and `GATE reuse pa`, and no `GATE reuse pd`.
  Red when: the dash branch of `build_input_keys` is lost and a leg whose argv names a non-plain
  file is reused.
- **AC7** — When `grep -n '^KIT_RUN_GATES_VERSION=' tools/run-gates/run-gates.sh` runs, it no
  longer reads 1.68, and the marker on line 3 of `tools/run-gates/README.md` carries the same
  value. `grep -c "keeps its guard's key" tools/run-gates/README.md` prints at least 1, and
  `grep -n 'SCOPE_REASONS\|PATHS_REASONS' tools/run-gates/README.md` names each tuple beside its
  reason list. `grep -n 'scoped' help/pass-legs.md` holds a line naming the run record. When
  `grep -n '^FLOOR_ASSERTIONS=' tools/run-gates/run-gates.evidence.test.sh tools/run-gates/run-gates.test.sh`
  runs, the two values exceed 372 and 524 in turn, each under a comment naming
  `TOOL-aLoweredFloor-10`.
  Red when: the shipped bytes move under an unmoved version, or a doc still lists a reason set
  without its source.
  figure: 1.68, 372 and 524 are PINNED at this spec's writing, from `f2bdee7e`.

## 7. Gates

`run-gates evidence` · `run-gates canary` · `run-gates gov canary` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC1 · P5 after P1 with its fallback control, staged RED by the guard pass of the suite's runner copy reading keyspecs[$i] in place of guards[$i] · FLOOR_ASSERTIONS 372 raised by the count of new pass lines
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC5 · N1 to N4, staged RED one at a time: N1 by deleting the read loop's `not plain` assignment, N2 by making the manifest program's proof import re-raise, N3 by making read_path_proofs answer proven for a missing row, N4 by printing the whole-tree line for every reason · the same floor
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC6 · N5, staged RED by deleting the dash branch of build_input_keys for a non-plain argv word · the same floor
New arm: tools/run-gates/run-gates.test.sh · covers AC3 · arm 15's two record reads, staged RED by deleting the `scoped` line from the final verdict writer · FLOOR_ASSERTIONS 524 raised by 2
New arm: tools/run-gates/py_reads.py · covers AC4 · run_selftest's reason-literal check, staged RED by removing `guarded` from PATHS_REASONS · none

The pass verifies with AC1 to AC7 and runs no suite. The close observes each arm RED then GREEN
and runs the bar once. The evidence and canary suites are slow and run only on the owner's typed
opt-in, which the owner left owed on 2026-12-03; the selftest arm is observed RED by its direct
`--selftest` run.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-03 · initial draft from brief `2026-12-03-prompt-TOOL-aLoweredFloor-10-brief`,
  items H2, M7, L2, L3 and L4 of the closing review. Grounded at `d6688718`, code read at `f2bdee7e`.

## 10. Reuse audit

The seams are the evidence suite's lineage fixture and its `ru_run`, `write_ru_legs` and
`write_pp_commit` helpers (`tools/run-gates/run-gates.evidence.test.sh@8d8354e2:1480`), the
canary's arm 15 and its `read_hv_record` (`tools/run-gates/run-gates.test.sh@703f59a5:3664`),
`tools/run-gates/py_reads.py#run_selftest`, and the runner's existing verdict-record writers.
`tools/codebase-map/reuse_lookup.py` "check that every reason word the runner prints is a member
of a closed tuple" returned name-stem matches on `check` only, none a vocabulary check, so for S5
no existing seam fits beyond `run_selftest` itself. Recall's nearest records are this build's
spec 7, which minted the path reasons, and the review's L4 item; neither disagrees with source.

Recall terms used: `python tools/memory-recall/query.py "the runner prints a fallback reason word for a path set or scope pair and a reader matches on it from a closed tuple" --terms "PATHS_REASONS SCOPE_REASONS read loop keyspecs keyed whole tree proof stale guarded not plain scoped verdict record"`
