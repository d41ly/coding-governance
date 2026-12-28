# Fix pass — aProppedDoor: round 3 of the closing review, its eight items in one pass

**Serves:** journal TOOL-aProppedDoor-3
**Caused-by:** TOOL-aProppedDoor-3

The report is `memory/builds/aProppedDoor/reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round3.md`. Repair every item of it, 1 to 8, in one pass carried by
`TOOL-aProppedDoor-3`. Read each item whole: its `Fix` is the one a skeptic judged, and where it says the finder's was REJECTED,
take the skeptic's. This was the last round, so no review reads this pass: the arms are its only proof.

- Item 1: move the entry itself aside, as the report's first form says, and keep no bytes by blob. The mechanism gets smaller, not larger.
- Item 2: take the smaller of the two ways, `OB_PUT` of the registry left unset on that refusal, and the same question in `write_audit_opt_in`.
- Items 3 and 4 change how one commit is derived. Build them together, and correct the comment that names check 114.
- A platform without symlinks prints that the arm was skipped, and no arm of item 1 may pass there without saying so.
- Prefer the repair that leaves less code. Three rounds of repairs have each opened something, so read every caller and every exit of a function
  before you change it, and state in the ledger which exits you walked.
- The suite's text may spell no path of an installed kit: a stand-in file sits under `src/`. A rendered template may spell no
  value of a configuration key. Neither may a fixture of a Python tool: a kit's folder is named from the program's own location.
- Search `help/` and the guides' templates for each sentence a repair makes false, and correct it in the same commit.

## Rules

- Each item names an arm. See it red on the code as it stands and green after the repair, by a direct run in a scratch clone or with the arm's own
  text outside its suite, and write both into the acceptance ledger of `TOOL-aProppedDoor-3` under a heading `## Round 3's repairs`.
- Never run a self-test suite, a gate or the bar.
- Where a repair departs from what a spec says, write a deviation record of the unit whose spec it is, through `gov_record.py new deviation`.
- File no ask: a new id would change the build's README outside its generated part, and the merge of a parallel pass then refuses it. Name what you
  could not repair in your return.
- No new `$(printf …)`, no loop fed by a here-string over a substitution, and no new `fail` site without one merged away: the driver is at 352 of
  352 refusal sites.
- A record cites code as `path#symbol` or by a pinned line, and a count beside a word such as "lines" carries `PINNED` or `DERIVED` on its line.
- The spec, its status and its text are the spec writer's. Edit none.
