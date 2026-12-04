# Brief — aHonedLegs: the installed self-test leg's shell plant rows run concurrently

**Serves:** research TOOL-aHonedLegs-5
**Caused-by:** TOOL-aHonedLegs-1

## The prompt

> you are to build you fixes here, do not wait for the measurement session.

## The brief

### Goal
The leg `govkit acceptance matrix` runs the installed `bash tools/playbook/adopt-playbook.sh
--selftest` inside a scratch install, and that one command is most of the matrix's wall. After
`render_playbook.py --selftest` returns, the script runs its plant tables one row at a time, each
row one Python fixture process. This unit starts the rows of a table concurrently and grades them
in table order, so every line the script prints, their order and its exit stay byte-identical.

### Items
1. `run_plant_rows` in `tools/playbook/adopt-playbook.sh` reads one row per stdin line and runs
   `<script> --fixture --plant <plant and flags>` for it before reading the next. It starts the
   children of a table under a bounded job count instead, each child's output and exit code kept
   in a file of its own, and then grades the rows in table order from those files with the `case`
   it grades them with today.
2. The layer check's loop in the same file, which runs `check_layers.py --fixture` per row, takes
   the same treatment.

### Acceptance
- The main loop runs the old and the new `adopt-playbook.sh --selftest` in one copy of a scratch
  install and the two outputs are byte-identical, exit code included.
- A probe shows each row is graded from its own child: with one row's expected line changed to a
  line only another row prints, that row prints `arm FAIL` and its neighbours print `arm ok`.
- Each row still starts one child: the count of `arm` lines the script prints is unchanged.
- The script's wall falls, read from the same wrapper.

### Gates
`govkit acceptance matrix`, `playbook render selftest`, `playbook render wiring`, `portability`,
`shell hygiene`, `lexicon naming predicates`, `gate-leg conformance`.

### Non-goals
- No change to any plant row, expected exit, expected line or forbidden line, and no change to
  `gov_tag.py`, `edge_grammar.py`, `load_sets.py`, `check_layers.py` or `code_record.py`.
- No change to how a row's plant field is word-split into the child's arguments.
- No cache, hold, guard, waiver, exemption, skipped row, narrowed population or moved ceiling.
- No edit of `tools/govkit/matrix.py`, `tools/gate-legs.json` or `render_playbook.py`.
- No concurrency across tables: a table's `FAIL` line and `exit 1` stay ahead of the next table.

### Limitations
- The script ships to adopters and runs under the bash a target has. The job bound uses nothing a
  bash older than 4.3 lacks; a batch that is started and then waited for whole is enough.
- The job count is bounded and derived from the host, never above eight, and one where the host
  count cannot be read. (DERIVED)
- A row's output is graded as today's command substitution hands it over: stdout and stderr
  joined in the order written, trailing newlines dropped.
- The files live under one directory the script makes and removes on every exit path, named and
  cleaned as the repository's temp-name and cleanup gates require.
- The same plant can appear on two rows with different expectations. Each row still starts its own
  child, so the process count does not fall.
- An `UNARMED` block starts no child, as today.
- A slow self-test suite starts under an agent only on the owner's typed opt-in. The builder
  verifies with a probe of its own code and returns the need for a suite verdict.

### Reuse
- `tools/playbook/adopt-playbook.sh`: `run_plant_rows`, the layer loop, and their `case` grading.
- TOOL-aHonedLegs-4 did the same for the children `render_playbook.py --selftest` starts.

## Drawn from the session

> t=   84.7 dur= 5028.6 bash adopt-playbook.sh --selftest
> scratch install              until  5124.6  (+5076.2)
> default install              until  5330.5  (+205.9)
> aged update                  until  5873.0  (+420.9)
— agent, the profile of `python tools/govkit/matrix.py` at `958edb8a0`, started 10:51Z, wall 5874.9 s, contended: seconds into the run at which each shape's last check printed (DERIVED)

> {"label": "render-selftest", "rc": 0, "wall_s": 2291.6, "direct_spawns": 621
— agent, the profile of `render_playbook.py --selftest` alone in a copy of that scratch install, started 11:26Z, contended; the shell tables are what remains of the leg (DERIVED)

## Owner confirmation

Asked: About half of that leg is the Python self-test and the rest is shell-loop fixture plants, which becomes the next unit once this builder returns.
Answer: you are to build you fixes here, do not wait for the measurement session.
