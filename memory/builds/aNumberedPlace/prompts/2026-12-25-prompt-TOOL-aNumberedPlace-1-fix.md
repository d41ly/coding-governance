# Fix pass — aNumberedPlace: the closing review's nine items and one red of the pass legs

**Serves:** research TOOL-aNumberedPlace-1
**Caused-by:** TOOL-aNumberedPlace-1

## The brief

### Goal

Repair every item of `memory/builds/aNumberedPlace/reviews/2026-12-25-review-TOOL-aNumberedPlace-1-diff-review-round1.md` and the red of the
`shell hygiene (a loop fed by a command substitution)` leg, in one commit. The review states each item's cause, its fix and
its row. Where it calls a finder's fix UNSOUND or INSTANCE-ONLY, build the skeptic's fix it gives in its place.

### Items

1. **M1** — the own place is removed at every ending of the wait that returns 0, not at a plain take alone.
2. **M2** — the blocker is recorded before the second read of a listing whose place did not come.
3. **M3** — a place that cannot be fetched holds the turn open for up to `PLACE_TRIES` sleeping polls. In that time no free
   ticket is taken and no own place is created. After it, one line names the place left out, and the wait goes on without it.
4. **M4, M5, M6** — the missing rows. M6's row expects M3's polls and M3's line.
5. **L1, L2, L3** — the comment of `cmd_prepare`, the hint asserted in row 93, and AC12's three commands, each seen to fail
   on the page at 465b13c464.
6. **The leg** — `read_landing_places` feeds its loop from `<<<"$TICKET_LIST"`, a variable filled by a command
   substitution. Feed it in a form `tools/gate-lint/sh_hygiene.py` does not gate, and add no registry row for it.
7. The help page names M3's line under "What the other lines mean", and says what now becomes of a place when a landing goes
   on without a ticket.

### Acceptance

- Each behaviour item has a row that is red on the lander at 2f2e70435d and green after the fix.
- Rows 92 to 102 stay green, and so do rows 74, 75, 87, 90 and 91.
- A landing with no rival still writes no place, and a renewal still makes no extra push.
- `python tools/gate-lint/sh_hygiene.py` names no site of `tools/push-main.sh` without a row.

### Gates

The pass legs after the commit, run by the main loop. No suite runs without the owner's typed opt-in.

### Non-goals

- Those of the build's brief stand. No new conf key, environment variable, kit file or verb.
- No change to a ticket's life, to who may renew it, or to a build that keeps it after a failed landing.

### Limitations

- No write to this repository's origin. No ticket is released and no other worktree is touched.
- A departure from the spec is a deviation record. The spec's revision is folded after the pass.
- The diff stays compact: another unmerged branch changes the same three files.
