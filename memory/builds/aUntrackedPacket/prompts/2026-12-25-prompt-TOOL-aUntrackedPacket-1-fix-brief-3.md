# Fix brief 3 — aUntrackedPacket: a re-pin compares the outputs no graded row holds

**Serves:** research TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

## The prompt

> Build it

The owner's answer of 2026-12-25 to the question "Build the small re-pin follow-up now?", whose three items the round 3 review
left behind.

## The brief

### Goal
No re-pin inside a live chain run reads `same` over a mode of `open.py` or `deviations.py` that no command ran, and arm CP13 holds the
whole text the `open.py` render command prints.

### Items
The source is `memory/builds/aUntrackedPacket/reviews/2026-12-24-review-TOOL-aUntrackedPacket-1-diff-review-round3.md`: its section on
whether a re-pin can still read `same`, then R3-M1 and R3-L1.
1. R3-M1 first: CP13 loads `open.py` itself and requires the whole stdout of the `open.py derive_opening` command to equal the
   opening line, then every path and text `derive_opening(date)` returns, then what item 2 adds, then the contract rows, line endings
   normalised. See it red by a direct probe on a driver that skips every path ending in `BACKLOG.md`.
2. `derive_graded_commands` gains rows, and CP13's literal tables follow in the same commit:
   - `open.py`: `--families`, `--driver-builds`, `--carriers` (exit 0) and `--carriers --check` (exits 0 and 1). Each opening pattern
     matches what the mode prints first when it measured something, and never its `open: refused: ` line.
   - `deviations.py` run without `--report`, under both policies, as one row: a small `-c` driver beside `OPENING_DRIVER` loads the
     module, keeps the answer of its `read_population` so the slow read happens once, and calls `main` with no argument and
     with `--policy refuse`, printing each call's exit code after its output. The opening is `deviations: baseline `, and the
     row goes wherever the rows of `deviations.py` go.
   - The rows only `open.py --write` adds to the owed backlog: `OPENING_DRIVER` also prints what `add_owed_rows` makes of the
     committed owed backlog with the last ask and the last SEV row of the opening cut from it. With nothing cut the function adds
     nothing, so its output would not show how it adds. `--write` itself is never graded: it writes and stages in the tree
     every other command reads.
3. R3-L1: the `why` of the `chain-packet self-test` row in `tools/govkit/registry.toml` says, as the suite's header does, that CP13 runs
   every graded command, so the scratch tree also reads what those read, each build's deviation records and the chain builds'
   `BACKLOG.md` files among them.
4. `COMPARE_SECONDS` goes from 1200 to 1800, twice the slowest command that ends: the plain run of `deviations.py` took 850 s (PINNED 2026-12-25)
   alone on this node (MEASURED 2026-12-25).
5. The docstring of the packet instrument, the comments on `COMPARE_SECONDS` and `OPENING_DRIVER`, and the suite's header stay true of
   the new table.

### Acceptance
- The assertion of item 1 is seen red on the skipping driver, then green.
- A one-line change to what each new command prints reads `different` through `check_outcomes`, and `same` on the table of
  b80004ce9f. The six are the four modes of `open.py`, the plain run of `deviations.py`, and the text `add_owed_rows` returns. The change
  to the plain run is shown by a stub or a short population, since two whole runs take half an hour.
- Every new row, run in this tree against itself, reads `same`, and its measured wall time is in the pass's record.
- Each new arm is seen red by a direct probe, and never by running a suite.

### Gates
`spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · the legs guarded by the files the pass touches.

### Non-goals
- R2-M2, the slow whole-tree read behind `bare-ids.py`, which fails closed.
- The `--fixture`, `--plant` and `--control` modes, which test an instrument and report nothing about a build.
- Any change to `open.py`, `deviations.py` or another instrument than the packet instrument, any new pin written to the pins file, any
  real re-pin, and any run of a self-test suite.

### Limitations
- `tools/chain-packet.py` holds the packet instrument's blob, so its constant follows the edited file.
- The pin of the packet instrument is stale from this commit until the main loop's re-pin, so the spec-tokens leg is red on it alone.
- The new row of `deviations.py` cannot run to its end inside CP13, whose suite has a ceiling of 900 s (DERIVED from its registry row). CP13 runs it over its short
  limit, as it does `bare-ids.py`, and the suite's header says so.
- A re-pin of `carries.py`, `deviations.py` or `bare-ids.py` gets slower by that row, twice. No other instrument's does.
- The spec's table of graded commands is corrected by a new deviation record, since it is not the builder's to rewrite.

### Reuse
`run_graded`, `check_outcomes`, `derive_graded_commands` and `OPENING_DRIVER` in the packet instrument, and arm CP13 of
`tools/chain-packet.test.sh`, with its short limit for a command that does not end soon.
