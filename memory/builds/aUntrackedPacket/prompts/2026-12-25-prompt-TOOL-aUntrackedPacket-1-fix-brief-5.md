# Fix brief 5 — aUntrackedPacket: the render command shows that later backlog rows are kept

**Serves:** research TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

## The prompt

> Build it

## The brief

### Goal
A version of `open.py` whose `add_owed_rows` drops or moves the rows others filed after the opening reads `different`, while an edit of the
committed backlog still makes no re-pin refuse.

### Items
The source is R5-H1 of `memory/builds/aUntrackedPacket/reviews/2026-12-25-review-TOOL-aUntrackedPacket-1-diff-review-round5.md`.
1. `OPENING_DRIVER` keeps the rendered backlog as its input, and puts one fixed foreign line where the last ask row was cut and another where the
   last SEV row was cut, so the input holds rows the opening never wrote.
2. CP13 builds its expected text the same way, requires both foreign lines in it, and gains a version of `open.py` whose `add_owed_rows` returns
   `render_owed_backlog(chain, date)`, which must read `different` on `open.py derive_opening` alone.

### Acceptance
- The new version of item 2 is seen reading `same` on the driver of 5310d7cffd, then `different`.
- A version that adds the lacked rows at the end of their section also reads `different`, by a direct probe.
- The arm over an edited older row of the committed backlog still reads `same`.
- Each is seen by a direct probe, run with `PYTHONDONTWRITEBYTECODE` unset, and never by running a suite.

### Gates
`spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · the legs guarded by the files the pass touches.

### Non-goals
- Any change to `open.py`, to another row or driver, to the registry, to the pins file, any real re-pin, and any run of a self-test suite.

### Limitations
- `tools/chain-packet.py` holds the packet instrument's blob, so its constant follows the edited file.
- The pin of the packet instrument is stale until the main loop's re-pin, so the spec-tokens leg is red on it alone.
- Deviation record 8 says what the render command feeds `add_owed_rows`, so a new deviation record adds the two foreign lines.

### Reuse
`OPENING_DRIVER` in the packet instrument, and the `LATER` versions and the expected text of arm CP13.
