# Fix brief 4 — aUntrackedPacket: the third fix pass's review findings

**Serves:** research TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

## The prompt

> Build it

## The brief

### Goal
Arm CP13 passes on correct code whatever its environment holds, and neither a backlog edit nor a fetch by another session makes a
re-pin of an unchanged instrument refuse.

### Items
The source is `memory/builds/aUntrackedPacket/reviews/2026-12-25-review-TOOL-aUntrackedPacket-1-diff-review-round4.md`.
1. R4-H1: the stub loop of CP13 gives its child python the environment `run_graded` gives a graded command, with
   `PYTHONDONTWRITEBYTECODE` set, so no child runs an earlier stub's bytecode.
2. R4-L1: `OPENING_DRIVER` feeds `add_owed_rows` the text `render_owed_backlog(chain, date)` gives, with the last ask and the last SEV row cut,
   and no longer reads the committed backlog. CP13 builds its expected text the same way.
3. R4-L2: `POPULATION_DRIVER` wraps `read_decision_rows` so that a ref of `origin/main` is read at `HEAD`, which the compare's
   detached tree fixes for both sides. Any other ref passes through unchanged, so a version that reads another ref still differs. The
   argument list of the row does not change.
4. The docstring of the packet instrument names two more things no graded command runs: `deviations.py --report <slug>` with
   `--write` or `--check`, and `carries.py` without `--exit`.

### Acceptance
- With `PYTHONDONTWRITEBYTECODE` unset, the stub loop is seen red on 1b9a16352a, then green.
- Over a tree whose owed backlog has an older opening row edited, the render command compared with itself is seen `unmeasured` on
  1b9a16352a, then `same`. CP13 holds an arm for it.
- CP13's stub shows the ref its `read_decision_rows` receives: `HEAD` for `origin/main`, and another ref as given. Seen red on the driver
  of 1b9a16352a.
- Each new arm is seen red by a direct probe, run with that variable unset, and never by running a suite.

### Gates
`spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · the legs guarded by the files the pass touches.

### Non-goals
- A graded row for the two forms item 4 names. The gap is older than this follow-up, and one more whole report per build would cost
  each re-pin minutes.
- Any change to another instrument than the packet instrument, to the registry, to the pins file, any real re-pin, and any run of a
  self-test suite. The bug-class entries are the main loop's to write.

### Limitations
- `tools/chain-packet.py` holds the packet instrument's blob, so its constant follows the edited file.
- The pin of the packet instrument is stale until the main loop's re-pin, so the spec-tokens leg is red on it alone.
- Deviation record 7 says the render command cuts rows from the committed owed backlog, so a new deviation record corrects that clause and
  names the ref the plain run reads.

### Reuse
`OPENING_DRIVER` and `POPULATION_DRIVER` in the packet instrument, `render_owed_backlog` of `open.py`, and the stub loop of arm CP13.
