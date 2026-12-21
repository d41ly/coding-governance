# Reuse scout — KICK-dReboundCard-2, its return

**Serves:** research KICK-dReboundCard-2
**Caused-by:** KICK-dReboundCard-2
**Answers:** memory/builds/dReboundCard/prompts/2026-12-19-prompt-KICK-dReboundCard-2-3-reuse-scout.md task-sha=44e9771c5b42

The return of the gov-reuse-scout dispatched from
`memory/builds/dReboundCard/prompts/2026-12-19-prompt-KICK-dReboundCard-2-3-reuse-scout.md`, run
direct/a81945da71a126d6b. It ran at the close, after the unit was built, so it reports duplicates and
informed no design. Its line citations are pinned, its lead-in path is shortened to the repository's
own, and its repeated index and seam fields are given once; nothing else is changed. Its findings 1
and 2 are filed as KICK-dReboundCard-7 and KICK-dReboundCard-8.

outcome: seam

seam: skills/session-kickoff/manifest-check.sh

## Matches

Every unpinned name is in `skills/session-kickoff/manifest-check.sh` at 221f11e8, unless another file is named.

- `skills/session-kickoff/manifest-check.sh#write_session_card` — both behaviours — EXTENDED. This is the one locked writer of a stored card: it takes the lock, re-reads the card, composes the tail by mode, checks the cap, then writes a temp and renames it. `rebind` is a new mode beside `keep`, `adopt`, `pointers`, `item-at` and `body`.
- `skills/session-kickoff/manifest-check.sh#render_tree_cell` — re-pointing — EXTENDED (called). It is the one spelling of the `tree —` line. `write_card_rebind` calls it and takes the READY pair from that line, so there is no second git read.
- `skills/session-kickoff/manifest-check.sh#write_session_card`, `body` mode — re-pointing — EXTENDED. The loop that swaps the `tree —` line was lifted out of this arm, and both modes now share it.
- `skills/session-kickoff/manifest-check.sh#write_card` and `#print_rekeyed_card`, both through `keep` mode — re-pointing, tree cell only — PARTLY OVERLAPPED. Both already re-point the `tree —` cell and keep the READY line. See finding 1.
- `skills/session-kickoff/manifest-check.sh#write_session_card`, `item-at` mode — single-line rewrite under the lock — EXTENDED by a sibling mode. It is the nearest precedent: it rewrites one `item —` line and prints the other tail lines as read (less any trailing CR).
- `tools/unattended/unattended.sh#set_fact` and `#set_field` — single-line rewrite — NOT REPEATED. Both replace a `key: value` line and leave the other lines. Neither function takes a lock, and neither can address one ` · ` field inside a READY line.

**Index:** 221f11e8

## Evidence

- re-pointing a stored session card to another tree · house index read whole, searches for re-point/rebind and for card readers and writers, the diff of 3575e164, and a scratch-clone run · `seam` · the built code extends the card door and `render_tree_cell`. Its tree-cell half overlaps what `--write` and a moved-key `--replay` already did; its READY-pair half is new.
- rewriting single lines of a stored record in place, under its lock, leaving the rest byte-identical · searches for lock takers, atomic replaces, `sed -i` and setter functions over tools/, skills/ and .githooks/ · `seam` · `write_session_card` already did this for one line (`item-at`), and `rebind` extends it. I found no generic locked line rewriter to call instead.

Verdict on KICK-dReboundCard-2: it extends the seam. I found no second card writer, lock or tree-cell spelling.

## Findings

1. The spec's reuse premise is wrong, and part of the behaviour already existed.
   - Spec section 4 says the door's `body` arm is "the only writer that re-renders the `tree —` cell after session start". `--card --write` and a moved-key `--card --replay` do it too.
   - I ran the current script in a scratch clone with two worktrees, A and B, on a card with a real READY line naming A. Run in B, each verb changed the `tree —` cell to B and left the READY line on A's branch and base. `--rebind` changed both.
   - The unit's diff does not touch `write_card` or `print_rekeyed_card`, and the parent of 3575e164 has the same `keep` calls. So this overlap predates the unit. That is read from the code: I did not run the parent version.
   - `readCardPreconditions` in `tools/hooks/scratch-guard.js` judges the tree from that cell's first field, not from the READY branch. By reading, its tree row would already be met after `--card --write` in the new tree. I did not run the guard.
   - What `--rebind` adds is the READY branch and base, the refusals, and a narrower rewrite: `--write` also refreshes the header and the other startup cells.
2. The unit adds another copy of the refusal mapping. `write_card_rebind` has its own `case "$CARD_DOOR_WHY"` block. Similar blocks are in `print_card_refusal`, `add_card_body`, `resolve_build_card` and `print_rekeyed_card`. The closest is `add_card_body`, whose wording differs mainly in "appended" against "rebound". The spec chose to reuse those words, so this is duplicated text, not a second writer.
3. "The rest byte-identical" has one documented exception. Every card-composing door write re-derives `## pockets`. In my run the rebind diff was the `tree —` line, the READY line and the pockets overflow lines, as the spec and help page state.

## Limits

- The spec's section 10 cites `tools/codebase-map/reuse_lookup.py`, which was retired (b4199ec1c9), so that search cannot be re-run. I used the house index and text searches.
- A copy of the parent-version script into worktree B of my scratch clone was refused by scratch-guard, which resolved the target to a path in this repository. I did not retry it.
- I wrote nothing in the repository, and removed my scratch fixture.
