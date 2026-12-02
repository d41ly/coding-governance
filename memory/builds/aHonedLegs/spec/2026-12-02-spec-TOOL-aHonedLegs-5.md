# TOOL-aHonedLegs-5 — the installed self-test starts the plant rows of a table concurrently and grades them in table order

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base d2b98b96 · streams tooling · order 3 · closes TOOL-aHonedLegs-1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-build-TOOL-aHonedLegs-3-2-two-leg-design.md](../build/2026-12-02-build-TOOL-aHonedLegs-3-2-two-leg-design.md) | research | TOOL-aHonedLegs-3 TOOL-aHonedLegs-4 |
| [2026-12-03-build-TOOL-aHonedLegs-3-agent-ledger.md](../build/2026-12-03-build-TOOL-aHonedLegs-3-agent-ledger.md) | log | TOOL-aHonedLegs-3 TOOL-aHonedLegs-4 |
| [2026-12-03-build-TOOL-aHonedLegs-5-1-acceptance-ledger.md](../build/2026-12-03-build-TOOL-aHonedLegs-5-1-acceptance-ledger.md) | log | — |
| [2026-12-03-build-TOOL-aHonedLegs-5-widen-1.md](../build/2026-12-03-build-TOOL-aHonedLegs-5-widen-1.md) | widen | — |
| [2026-12-02-prompt-TOOL-aHonedLegs-5-brief.md](../prompts/2026-12-02-prompt-TOOL-aHonedLegs-5-brief.md) | research | — |
| [2026-12-03-review-TOOL-aHonedLegs-3-closing-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aHonedLegs-3-closing-diff-review-round1.md) | diff-review | TOOL-aHonedLegs-3 TOOL-aHonedLegs-4 |

<!-- /gen:spec-records -->

## 1. Goal

After `render_playbook.py --selftest` returns, the installed `adopt-playbook.sh --selftest` runs its
plant tables one row at a time, each row one Python fixture process, and that is what remains of the
wall of the leg `govkit acceptance matrix` once TOOL-aHonedLegs-4 is in. This unit starts the rows
of a table under a bounded job count and grades them in table order from files of their own, so
every line the script prints, their order and its exit stay byte-identical.

## 2. Scope (IN)

- **S1** — A function `init_plant_rows` in `tools/playbook/adopt-playbook.sh` derives the job bound
  from the host, never above eight and one where no count reads, makes one directory, and leaves
  none behind on any exit path. Observed by AC3 and AC4.
- **S2** — `run_plant_rows` starts one child per row in batches of the job bound, each child's
  output and exit code in a file of its own, waits for the table, then grades the rows in table
  order with the `case` it holds today. Observed by AC1, AC2 and AC5.
- **S3** — The layer check's table is graded by `run_plant_rows` in place of its own loop, its
  control row `none` started with no `--plant` flag as today. Observed by AC2 and AC5.

## 3. Non-goals (OUT)

- No change to any plant row, expected exit, expected line or forbidden line, and no change to
  `gov_tag.py`, `edge_grammar.py`, `load_sets.py`, `check_layers.py` or `code_record.py`.
- No change to how a row's plant field is word-split into the child's arguments.
- No cache, hold, guard, waiver, exemption, skipped row or narrowed population.
- No edit of `tools/govkit/matrix.py`, `tools/gate-legs.json` or `tools/playbook/render_playbook.py`.
- No concurrency across tables: a table's `FAIL` line and its `exit 1` stay ahead of the next table.
- No concurrency for the edge join that follows the edge table, nor for `code_record.py --selftest`.
- No `wait -n`, no named pipe and no other construct a bash older than 4.3 lacks.
- No environment variable or flag that sets the job bound: no caller needs one.
- No shared primitive under `tools/lib/`: the script ships to adopters and carries its code inline.
- No bump of the kit's version: the lander mints one, and this build lands nothing.

## 4. Design

### What is there today

The line numbers below are at blob `e127707aff9b9cea58baa95ae16f0d096d134df1` of
`tools/playbook/adopt-playbook.sh`.

| Site | Line | Rows read as | Child command |
|---|---|---|---|
| the layer loop | 239 | `<plant>` then exit then line | `check_layers.py --fixture`, plus `--plant <plant>` unless the plant is `none` |
| `run_plant_rows` | 313 | `<plant and flags>` then exit, line and forbidden line | `<script> --fixture --plant <plant and flags>` |

`run_plant_rows` is called five times, at lines 332, 447, 468, 503 and 590. Each site runs its
child inside a command substitution with `2>&1`, reads `$?` on the same line, and grades with a
`case` on `<exit>:<output>`. The layer loop counts failures in `_lf` and the function in `_tf`.
The two `printf` formats of the layer loop, at lines 244 and 245, are the function's own formats
at lines 321 and 323 with the label `layers`.

One grading difference exists. The function's inner `case`, at line 320, fails a row whose output
holds the forbidden line, and reads an absent fourth field as the literal `<none>`. The layer loop
has no inner `case`. A layer row is therefore graded as a three-field tag row is graded today, and
a layer child printing the literal `<none>` would fail where it passes today. `check_layers.py`
at blob `ba8f4093dabe6fa1b619d605722c947fa96a3120` holds no such literal; that no layer child
prints one is UNVERIFIED here and is what AC5 observes.

Each fixture builds under its own `tempfile.mkdtemp` directory: `tools/playbook/gov_tag.py@645ebc3af44407de9905f15695caf47bbc5cddd4:930`,
`tools/playbook/edge_grammar.py@f4aacc27bf7b498e4a49ecab04c99a2499a8e735:1244`,
`tools/playbook/load_sets.py@298e67851351082091c23b54297c35c12e3cbcab:655` and
`tools/playbook/check_layers.py@ba8f4093dabe6fa1b619d605722c947fa96a3120:687`. That no fixture
writes a path outside that directory is UNVERIFIED; two children sharing one would show as a
changed line under AC5.

The script sets no trap today and makes no directory of its own.

### The setup

`init_plant_rows` is called once, on the line after the `render_playbook.py` call at line 219, so the
paths that `exec` the engine never reach it. It does four things.

1. It reads the host count from `nproc`, else `getconf _NPROCESSORS_ONLN`, else
   `NUMBER_OF_PROCESSORS`, the chain `tools/run-gates/run-gates.sh#det_cores` reads. A value that
   is empty, zero or not a digit run becomes 1, and a value above 8 becomes 8. The result is `_pj`.
2. It makes `_pd` with `mktemp -d` and exits 2 where that fails, printing one line that names it.
3. It sets `trap 'rm -rf "$_pd"' EXIT`. The trap runs no `exit`, so each of the script's exit
   codes passes through it unchanged.
4. It sets the table sequence `_pt` to 0.

### The function

`run_plant_rows <label> <script> [<control plant>]` keeps its name, its row shape and its `_tf`
counter. It runs in three steps.

1. **Start.** It adds one to `_pt`. For each row with a plant field it stores the four fields in
   arrays under the row's number, then starts
   `( "$PY_BIN" <script> --fixture --plant <plant and flags> >"$_pd/<table>-<row>.out" 2>&1; echo $? >"$_pd/<table>-<row>.rc" ) &`.
   The plant field stays unquoted and carries today's `shellcheck` waiver. A row whose plant
   equals the third argument starts with `--fixture` alone. After every `_pj` starts it runs a
   bare `wait`.
2. **Wait.** After the last row it runs a bare `wait`.
3. **Grade.** For each row number in order it restores the four fields, reads `_tout` and `_tgot`
   with the bare `$(<file)` form, and runs today's `case` over them, both `printf` arms included.

The table sequence in the file name keeps one table from reading a file an earlier table left. A
child that dies before it writes its exit code leaves `_tgot` empty, which matches no expected
exit, so the row prints `arm FAIL`. The bare `$(<file)` read drops trailing newlines as a command
substitution does, and a redirection inside it is the `redirected-read` class
`tools/gate-lint/sh_hygiene.py` bans.

One stream moves. A child started with `&` reads `/dev/null` on stdin, where today it inherits
the here-document its table is read from. No fixture reads stdin, or it would consume rows today.

### The layer table

The layer loop and its `_lf` counter go. The block calls
`run_plant_rows layers "$HERE/check_layers.py" none` over the same here-document, and its `FAIL`
line reads `_tf`. The function's definition moves above the layer block, with its comment.

### Inventory

| Name | Kind | Where |
|---|---|---|
| `init_plant_rows` | function | `tools/playbook/adopt-playbook.sh` |
| `_pj`, `_pd`, `_pt` | shell variables | `tools/playbook/adopt-playbook.sh` |

### The probe a builder runs

The builder writes two files in the run's scratch folder and commits neither.

- A stub child, `stub.py`: it reads the word after `--plant`, or `p0` where the flag is absent,
  appends its own arguments to a log, sleeps for the seconds its second argument names, prints
  `row <plant>` on stdout and `err <plant>` on stderr, and exits with the plant's digit modulo 3.
- A harness, `plant-probe.sh <jobs> <rows file>`: it sets `PY_BIN`, evaluates the text of
  `init_plant_rows` and `run_plant_rows` cut from the script by
  `sed -n '/^init_plant_rows() {/,/^}/p; /^run_plant_rows() {/,/^}/p'`, calls `init_plant_rows`, sets `_pj`
  to its first argument where one is given, calls `run_plant_rows probe stub.py p0` over the rows
  file, then prints `failed=<_tf>`, `seconds=<SECONDS>` and `dir=<_pd>`. It exports `TMPDIR` as the
  scratch folder first.

Both functions therefore open at column 0 as `<name>() {` and close with a `}` at column 0.

### Files touched (estimate)

- `tools/playbook/adopt-playbook.sh`
- `memory/project/shell-role.txt`, one row, by the main loop at the close and as F1 resolves.

### Alternatives rejected

- A second two-step loop inside the layer block. It is the function's body copied, and the layer
  rows already print the function's two formats.
- A `rm` of each pair of files after its row is graded. It is one process per row under a shell
  where a process costs 89 to 315 ms. (PINNED, the comment above `SPAWN_CLASSES` in
  `tools/gate-lint/sh_hygiene.py`)
- A running window that starts the next child as one ends. It needs `wait -n`, which a bash older
  than 4.3 lacks.

## 5. Acceptance criteria

- **AC1** — When `bash plant-probe.sh 4 rows` runs over the rows `p1 2|1|row p1`, `p2 1|2|err p2`,
  `p3 0|0|row p3|row p1` and `p4 0|1|row p4`, it prints four `arm ok    probe plant` lines in that
  order and `failed=0`. The later rows end first, so a pairing by completion order fails it.
  Red when: row 2's expected line reads `err p3`, and row 2 does not print `arm FAIL` between an
  `arm ok` for row 1 and one for row 3.
- **AC2** — When the rows of AC1 gain a first row `p0 0|0|row p0` and a blank line, `stub.py`'s log
  holds five lines, the `p0` line carries no `--plant`, and the harness prints five `arm` lines.
  Red when: the log holds four or six lines, or the control row carries the flag.
- **AC3** — When `bash plant-probe.sh 1 rows` and `bash plant-probe.sh 2 rows` run over four rows
  that each sleep 2 seconds (DERIVED), the first prints `seconds=` of 8 or more and the second 4 or more and
  less than the first's.
  Red when: the bound is not read, and the run under 1 finishes in under 8 seconds. (DERIVED)
  figure: the three thresholds are DERIVED from the stub's sleep and the batch count.
- **AC4** — When the harness shadows `nproc` with a function that prints 64, `init_plant_rows` leaves
  `_pj` at 8; with `nproc` and `getconf` shadowed to fail and `NUMBER_OF_PROCESSORS` unset it
  leaves 1; and after a harness that ends in `exit 1`, `test -d` on the printed `dir=` path fails
  and the harness's own exit code is 1.
  Red when: the cap line is removed and 64 passes through, or the trap is removed and the
  directory stays.
- **AC5** — When the old and the new `adopt-playbook.sh --selftest` run in one copy of a scratch
  install, the old file put back between the two runs, stdout, stderr and the exit code of the two
  runs are byte-identical, and no directory of the new run's remains.
  Red when: one line differs, a `FAIL` line moves behind a later table's line, or the count of
  `arm` lines moves.
  cost: the old run took 5028.6 s (PINNED, 2026-12-02 from 10:51Z, contended, the brief's profile).
  permission: the main loop's observation; a builder pass starts no self-test.
  fixture: a copy of the scratch install `govkit.py apply` wrote; the main loop holds one.
- **AC6** — When the main loop's profile wrapper times the new `adopt-playbook.sh --selftest` in
  that copy, the elapsed wall is lower than the old run's in the same copy.
  Red when: the wall does not fall.
  permission: the main loop's observation, from the wrapper that produced the brief's profile.
  figure: both walls are DERIVED at observation time, the old file put back for the old run.

## 6. Gates

`govkit acceptance matrix` · `playbook render selftest` · `playbook render wiring` · `portability (shell lines only shrink)` · `portability (execution-sensitive files are LF by class)` · `shell hygiene (a fork spent on builtin work)` · `shell hygiene (a fixed-name temp renamed into place)` · `shell hygiene (a loop fed by a command substitution)` · `shell hygiene (a quoting hazard)` · `lexicon naming predicates` · `gate-leg conformance` · `recall floor` · `recall floor arms`

This unit adds no arm and moves none, so it carries no arm-home line. The close runs the bar once.
The script's own run is a slow suite: the main loop starts it for AC5 and AC6 on the owner's typed
opt-in, and a builder pass verifies with AC1 to AC4 alone.

## 7. Open questions

- **F1 — The script grows, and its row in `memory/project/shell-role.txt` is shrink-only at 471
  code lines. How is that met?** The design above adds about six code lines net: the setup and the
  two-step function, less the layer loop. (PINNED, an estimate at writing, 2026-12-02) The brief
  rules out a moved ceiling, and the leg `portability (shell lines only shrink)` reds on a grown
  file with no widen row.
  - (a) The main loop widens the row at the close through
    `python tools/memory-tree/ratchet.py widen shell-role --key tools/playbook/adopt-playbook.sh --reason <text> --unit TOOL-aHonedLegs-5`,
    in a records commit, as commits `a3656669c` and `3dcbfdcc9` did for earlier units. The row is
    a size ledger and grades neither leg this build speeds up.
  - (b) The builder holds the file at or under 471 by compressing other lines of the script, and
    lowers the row if the count falls. It edits lines outside the brief's two items.
  - (c) The row runner moves into a Python file of the kit, as the ledger's finding text advises.
    It adds a shipped file and leaves the brief's Reuse list.
  Recommendation: (a). It is the route the ledger provides and the only option that changes no
  line outside the brief's items. The pick is the owner's, since the brief's wording on ceilings
  can be read to cover this row.
  RESOLVED (owner, 2026-12-03): (a). Asked "Widen the script's size-ledger row so the shell-loop
  unit can be built?", the owner answered "Yes, widen it". The brief's wording on ceilings does not
  cover this size-ledger row. The first builder pass counted the growth at about eleven code lines,
  not six. (DERIVED, the builder's return of run wf_99617e63-766)

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.
- rev-1 · 2026-12-03 · the setup function is named `init_plant_rows`: the second builder pass found the naming lexicon refuses the first name, whose leading word is no declared verb.

## 9. Reuse audit

`python tools/codebase-map/reuse_lookup.py "run shell fixture plant rows concurrently under a
bounded job count and grade in table order"` names no shell batch runner among its candidates, so
no existing seam fits a shared primitive, and none is built. The unit extends
`tools/playbook/adopt-playbook.sh`'s own `run_plant_rows` in place and makes the layer loop its
sixth caller. The host-count chain is the one `tools/run-gates/run-gates.sh#det_cores` reads,
carried inline because the script is copy-installed. TOOL-aHonedLegs-4 did the same work for the
children `render_playbook.py --selftest` starts. The decision-record query below had printed no
answer 120 s (PINNED, the writer's reading) after it started at writing time, on a contended host, so no prior record is cited
from it; regrounding re-runs it from the terms line.

Recall terms used: adopt-playbook selftest run_plant_rows plant fixture concurrent batch wait
mktemp trap cleanup matrix wall
