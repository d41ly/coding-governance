**Serves:** journal TOOL-dWellOiledMachine-48
**Caused-by:** TOOL-dWellOiledMachine-48

# Brief: spec 48 builds the mailbox's per-post deadline its F6 grant names, since no other build will

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 48's builder handed the unit back unbuilt (2026-12-15). §2 S4 and §8 F6's resolution (b) post each owner item
under its own `run.owner-deadline` "through the per-post deadline asked of dKeptSession". That deadline does not
exist at HEAD: `write_mail_post` in `tools/unattended/unattended.sh` always takes its `deadline` from
`flow.wait-ceiling`, and `--mail post` has no `--deadline` flag. The ask, KICK-dKeptSession-91, is open in
`memory/builds/dKeptSession/BACKLOG.md`, and dKeptSession dispositioned it KEEP, as outside its goal. Built as
written, an item would still read `expired` at `flow.wait-ceiling` with the asker's default as its answer. That is
F6's option (c), which decides an owner-only kind by silence and fails AC7 and S5.

F6 already carries the grant `PLAY-dClosedLoop-3 the mailbox's post takes a per-post deadline`. The main loop
resolved the hand-back by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority: this unit
builds that per-post deadline itself, under F6's grant, and closes KICK-dKeptSession-91. F6 stays resolved to (b);
only the builder of the per-post deadline changes. This revision restates the spec so that unit 48's builder can
build it.

### Items

1. S13 gains a third edit to `tools/unattended/unattended.sh`, written in the ask's own accept terms:
   - `--mail post` takes `--deadline <utc>` and writes it as the row's `deadline`.
   - `read_mailbox` reads that row `expired` past it.
   - With no `--deadline`, the `flow.wait-ceiling` default is kept.
   - A malformed `--deadline` is refused, exit 2, before any post.
   S13 stops saying "Two edits". It names KICK-dKeptSession-91 as closed by this unit under F6's grant
   PLAY-dClosedLoop-3. It also says the main loop records that disposition in dKeptSession's `BACKLOG.md` after
   the pass. That is the one write in another build's folder, which the build's brief admits as an ask row.
2. S1's raise form passes `--deadline <utc>`, the same `<utc>` the I28 line prints. Compute that `<utc>` in whole
   seconds, rounding `run.owner-deadline × 3600` the way `derive_bound_seconds` does. A fraction of an hour, such as
   the fixture's 0.0003 h, then still yields a deadline that passes.
3. S4 judges an item past its deadline by `read_mailbox`'s `expired` state on that item's own row, and adds no
   second clock. `check_deadline_passed` has no CLI verb, so the Python module must not reach it by sourcing the
   shell.
4. §4 Files touched names the new `--deadline` flag on `unattended.sh`'s entry. The `--mail` rows in
   `tools/unattended/VERBS.template.md` and `help/loop.md` gain `--deadline <utc>`.
5. One acceptance criterion observes the per-post deadline. Plant an item whose `run.owner-deadline` is longer than
   `flow.wait-ceiling`: at the ceiling it reads `open`, not `expired` and not defaulted, and it reads `expired` only
   past its own deadline. Its `Red when:` names a post that ignores `--deadline`. The §7 `New arm:` line adds that
   planted break, a post whose deadline is always `flow.wait-ceiling`.
6. Refresh the stale §4 Evidence citations the builder found. The catalogue rows now sit at
   `tools/policy/catalogue.toml@e2b2532a:591-616`, and the `verb_park` line has moved. Re-cite each by its current line or by
   symbol.
7. Bump the rev to rev-9 and the date to 2026-12-15, keep the status INPROGRESS, and record the revision in §9 with
   a citation of this brief.

### Acceptance

The following checks pass over spec 48:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-48.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n -- "--deadline" <that path>` prints S13's third edit, S1's raise form and the new criterion.

### Gates

The spec-token checker and hygiene check 12, over spec 48. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to any other spec.
- No edit to `memory/builds/dKeptSession/`. The main loop writes its disposition row after the pass.
- F6 is not re-resolved. Its option (b) and its grant stand.

### Limitations

Write only spec 48, at `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-48.md`.

### Reuse

Spec 75's rev-5 is the shape to follow: a hand-back resolved by the main loop's M3 decision, the affected items
rewritten in place, and the revision recorded in §9 citing its brief.
