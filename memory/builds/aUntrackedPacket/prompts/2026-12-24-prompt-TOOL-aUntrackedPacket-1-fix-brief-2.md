# Fix brief 2 — aUntrackedPacket: a re-pin compares whole renders, over every instrument that loads the moved one

**Serves:** research TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

## The prompt

> a re-pin that changes content is still caught and recorded

## The brief

### Goal
No re-pin inside a live chain run reads `same` over an output nobody compared: `schedule.py` is graded wherever a module it
loads moves, a changed render shows even where the committed file is stale, and the suite derives both from what runs.

### Items
The round 2 review of commit 3b77bbfd9b is the source of each item; its report belongs to the build aCountedHours' session,
which commits it, so nothing here copies it.
1. R2-H3 first, seen red on the table as it stands: arm CP13 records which instruments a graded command really executes, through
   helper modules, loads made inside a function and child processes, and requires that command in each executed
   instrument's row. A `sitecustomize.py` on `PYTHONPATH` that adds an audit hook on `exec` reaches the children too. It
   replaces the walk over module attributes. On today's table it must name `schedule.py` as missing from the rows of
   `carries.py`, `deviations.py` and `bare-ids.py`.
2. R2-H1: `derive_graded_commands` gives those three rows `schedule.py`'s table, and the comment that `open.py` alone loads any
   other goes. CP13's literal table follows in the same commit.
3. R2-H2: compare the render and not the verdict on it.
   - `asbuilt.py`: beside `--check`, a row running `--write --out` to a file beside the scratch tree, whose bytes are
     compared as a packet's are. The row's slug field becomes the path of the file the command writes, so a packet and
     the view are one mechanism.
   - `open.py`: beside `--check` and `--summary`, a row whose small `-c` driver loads `open.py` and prints the path and the whole
     text of every file `derive_opening` gives at the opening's own date, and its contract rows. `open.py` does not change.
   - Each new row goes wherever `asbuilt.py`'s or `open.py`'s rows go.
4. R2-M1: CP13's literal table holds each row's exits and opening too, and its loop also runs each row over exit 2 with a stdout
   that matches its opening, and over an admitted exit with each refusal text. All read `unmeasured`.
5. The comment on `COMPARE_SECONDS` says what is true: a run of `bare-ids.py` over the whole tree does not end inside the limit, so
   it reads as unmeasured.

### Acceptance
- The recording check is seen red on the table of 3b77bbfd9b, naming `schedule.py` for the three instruments, then green.
- Two versions of `asbuilt.py` whose renders differ only below the committed view's first differing line read `different`, and so do two
  versions of `open.py` whose rendered files differ only below theirs. Both read `same` on the code of 3b77bbfd9b.
- Widening the exits of the `carries.py --exit` row to admit 2, and emptying the opening of the `schedule.py` row, each red CP13.
- Each new arm is seen red by a direct probe, and never by running a suite.

### Gates
`spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · the legs guarded by the files the pass touches.

### Non-goals
- R2-M2, the slow whole-tree read behind `bare-ids.py`: its repair changes the build-index generator, a kit file, and today it
  refuses and never reads `same`.
- Any change to `open.py`, `asbuilt.py` or another instrument than `packet.py`, any new pin written to the pins file, any real
  re-pin in this worktree, and any run of a self-test suite.

### Limitations
- `tools/chain-packet.py` holds the packet instrument's blob, so its constant follows the edited file.
- The pin of `packet.py` is stale from this commit until the landing's re-pin, so the spec-tokens leg is red on it alone.
- A `bare-ids.py` command cannot run to its end in the recording check, so it is recorded over a short limit, and the suite's
  header says so.
- The spec's table of graded commands and the **After** of deviation 4 are corrected by a new deviation record, since neither is
  the builder's to rewrite.

### Reuse
`run_graded`, `check_outcomes`, `derive_graded_commands` and `run_stub_compare` in the packet instrument, `asbuilt.py --write --out`, and
arm CP13 of `tools/chain-packet.test.sh`.
