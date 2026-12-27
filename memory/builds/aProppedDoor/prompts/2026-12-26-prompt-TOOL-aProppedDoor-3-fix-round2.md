# Fix pass — aProppedDoor: round 2 of the closing review, all fifteen items in one pass

**Serves:** journal TOOL-aProppedDoor-3
**Caused-by:** TOOL-aProppedDoor-3

The report is `memory/builds/aProppedDoor/reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round2.md`. Repair every item of it, 1 to 15, in one pass carried by
`TOOL-aProppedDoor-3`: the repair loops of the other units it touches have ended. Read each item whole: its `Fix` is the one a skeptic
judged, and where it says the finder's was judged INSTANCE-ONLY or REJECTED, take the skeptic's.

- Items 1 and 4 have one repair in `write_opening_stage`: the staged tree is compared with a tree the verb vouches for, by entry and never by
  name. Build it once. If the name form of `check_opening_writes` then has no caller, delete it.
- Item 13's cited line is corrected already, in `35e5c269ae`. What is owed is the search of the suite for every other message the round 1
  repairs reworded.
- Item 7: the guard's source is the leg's row in `tools/govkit/registry.toml`, and `tools/gate-legs.json` follows it. Prove it with the
  runner's own selection, listing the legs a change to the `/unattended` Skill alone would start, and never by running a leg.
- Item 8: a project that installs only one of the two kits still passes over the one it has, and says which it read.
- Prefer the repair that leaves less code. Each of these items came out of the last repair, so a new mechanism has to earn its place with an arm that
  fails without it.
- The suite's text may spell no path of an installed kit: a stand-in file sits under `src/`. A rendered template may spell no
  value of a configuration key. Two checks went red on the last pass for these.
- Search `help/`, the guides' templates and the help pages for each sentence a repair makes false, and correct it in the same commit.

## Rules

- Each item names an arm. See it red on the code as it stands and green after the repair, by a direct run in a scratch clone or with the arm's own
  text outside its suite, and write both into the acceptance ledger of `TOOL-aProppedDoor-3` under a heading `## Round 2's repairs`.
- Never run a self-test suite, a gate or the bar.
- Where a repair departs from what a spec says, write a deviation record of the unit whose spec it is, through `gov_record.py new deviation`.
- File no ask: a new id would change the build's README outside its generated part, and the merge of a parallel pass then refuses it. Name what you
  could not repair in your return.
- No new `$(printf …)`, no loop fed by a here-string over a substitution, and no new `fail` site without one merged away: the driver is at 352 of
  352 refusal sites.
- A record cites code as `path#symbol` or by a pinned line, and a count beside a word such as "lines" carries `PINNED` or `DERIVED` on its line.
- The spec, its status and its text are the spec writer's. Edit none.
