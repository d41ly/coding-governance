# Fix pass — aProppedDoor: round 1 of the closing review, in the two Skills and the driver's answer

**Serves:** journal TOOL-aProppedDoor-7
**Caused-by:** TOOL-aProppedDoor-7

The report is `memory/builds/aProppedDoor/reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round1.md`. Repair its items 4 and 15, in one pass carried by
`TOOL-aProppedDoor-7`. Read each whole: its `Fix` is the one a skeptic judged. The other items are another builder's, at work beside you in
`tools/unattended/unattended.sh`, its suite, `tools/unattended/VERBS.template.md` and `tools/runtime/lifecycle.py`; touch none of those.

- The unattended Skill renders to its size row with no byte to spare, and the row is not raised. Pay for what you add there by cutting words that say
  nothing a reader needs.
- The check that item 4 asks for reads the answers from `run_build` itself and never from a second list. Give it the smallest home that
  runs already: a plant of `tools/runtime/run.py` is one. Where a project has neither Skill, it says so and passes.

## Rules

- Each item names an arm. See it red on the code as it stands and green after the repair, by a direct run in a scratch clone or with the arm's own
  text outside its suite, and write both into the acceptance ledger of `TOOL-aProppedDoor-7` under a heading `## Round 1's repairs`.
- Never run a self-test suite, a gate or the bar.
- Where a repair departs from what a spec says, write a deviation record of the unit whose spec it is, through `gov_record.py new deviation`.
- File no ask: a new id would change the build's README outside its generated part, and the merge of a parallel pass then refuses it. Name what you
  could not repair in your return.
- No new `$(printf …)`, no loop fed by a here-string over a substitution, and no new `fail` site without one merged away: the driver is at 352 of
  352 refusal sites.
- A record cites code as `path#symbol` or by a pinned line, and a count beside a word such as "lines" carries `PINNED` or `DERIVED` on its line.
- The spec, its status and its text are the spec writer's. Edit none.
