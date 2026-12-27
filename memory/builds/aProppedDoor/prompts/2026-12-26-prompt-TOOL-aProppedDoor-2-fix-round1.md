# Fix pass — aProppedDoor: round 1 of the closing review, in the driver and the lifecycle tool

**Serves:** journal TOOL-aProppedDoor-2
**Caused-by:** TOOL-aProppedDoor-2

The report is `memory/builds/aProppedDoor/reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round1.md`. Repair its items 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13 and 14, in one pass
carried by `TOOL-aProppedDoor-2`. Read each item whole: its `Fix` is the one a skeptic judged, and where it says the finder's was judged
INSTANCE-ONLY or REJECTED, take the skeptic's. Items 4 and 15 are another builder's, at work beside you.

## Items 1, 2 and 3: how a stopped opening is put back

Start from a simpler design than the report's three parts, and leave it only where an arm of theirs proves it short:

1. The verb keeps a list of the paths it wrote itself, each with the blob it last wrote and the blob that stood there before: the registry, the
   README that got the audit line, and what the generator reports writing. Nothing else is ever staged by the render, so a path another
   process touched is neither committed nor put back. It is left as it is and named.
2. On a stop, one of its own paths goes back only while its bytes are still the ones the verb wrote. Any other path is not touched.
3. The index goes back to the copy saved right after the branch was cut. Then the branch is left with a plain `git switch`, with no force,
   which carries the user's changes and refuses where it would overwrite one. Then the index saved at the start is put back.
4. The cut branch is deleted with `git update-ref -d refs/heads/branch/<slug> <the commit it was cut at>`, and where its tip has moved, `HEAD`
   and the branch stay and the last line says so.
5. No `read-tree -u` and no `branch -D` is left in the restore. An ignored or untracked file is then never in its reach.

`run_attended_hold` stages its render the same way. Every arm the three items and item 14 name is owed, and the `could not put back` line stays
true in each.

## Beside the report

- `tools/unattended/VERBS.template.md` and its render say the stop guard refuses "up to `STOP_GUARD_BLOCKS` times". Since `TOOL-aProppedDoor-8`
  that is between two commits. Say so there.
- Item 5 changes a passage of the spec of `TOOL-aProppedDoor-3` under "Alternatives rejected", so it owes that unit's deviation record.

## Rules

- Each item names an arm. See it red on the code as it stands and green after the repair, by a direct run in a scratch clone or with the arm's own
  text outside its suite, and write both into the acceptance ledger of `TOOL-aProppedDoor-2` under a heading `## Round 1's repairs`.
- Never run a self-test suite, a gate or the bar.
- Where a repair departs from what a spec says, write a deviation record of the unit whose spec it is, through `gov_record.py new deviation`.
- File no ask: a new id would change the build's README outside its generated part, and the merge of a parallel pass then refuses it. Name what you
  could not repair in your return.
- No new `$(printf …)`, no loop fed by a here-string over a substitution, and no new `fail` site without one merged away: the driver is at 352 of
  352 refusal sites.
- A record cites code as `path#symbol` or by a pinned line, and a count beside a word such as "lines" carries `PINNED` or `DERIVED` on its line.
- The spec, its status and its text are the spec writer's. Edit none.
