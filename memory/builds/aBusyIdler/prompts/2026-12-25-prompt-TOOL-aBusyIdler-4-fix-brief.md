# Fix brief — aBusyIdler unit 4: the date reader survives printed signatures, and its two-add rule has a test

**Serves:** research TOOL-aBusyIdler-4
**Caused-by:** TOOL-aBusyIdler-4

## The prompt

> Fix what the closing review confirms

## The brief

### Goal
`read_first_commit_date` answers the same date whether or not git prints signatures, its comment claims only what is true, and a
committed arm fails when the walk starts at one add instead of at every add.

### Items
The source is memory/builds/aBusyIdler/reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1.md, items 4, 5 and 6.
1. Item 4: the `GIT` wrapper of `tools/unattended/lib-unattended.sh` pins `log.showSignature=false`. Check first that no reader of
   the kit wants the signature text. An arm holds it: a commit that adds the path and prints signature text, with the setting on.
   A real signature is best. Where this host cannot sign without a prompt or a key of the user's, a stub `gpg.program` inside the
   fixture will do. No key of the user is read, and no git configuration outside the fixture is changed.
2. Item 5: the comment stops claiming one remaining difference. It states the general condition: the walks can differ where the path
   has more than one add, or where a merge joins a line that lacks it, and the date can then be earlier or later. The code stays.
3. Item 6: the two histories of AC3 become arms of `tools/unattended/check-unattended.test.sh`, beside the tFloor arm, with pinned
   committer dates and the dates the review names.

### Acceptance
- Each new arm is seen red by a direct probe and never by running the suite: the signature arm on the reader without the pin, the
  first history with `| tail -1` after the list of adds, and both histories with the walk started at the oldest touch.
- The reader answers the same date as before this pass on every `RUN.md` under `memory/builds/` and its archive.

### Gates
`spec tokens (a spec's own names resolve)` · `shell hygiene (a loop fed by a command substitution)` · the legs guarded by the files the pass touches.

### Non-goals
- Arms for the three histories on which the two walks differ. No caller is promised either date, so an arm would pin an accident.
- An ordering flag on the second walk.
- Any run of a self-test suite.

### Limitations
- The suite is slow and is no leg of the bar, so its run stays owed until the owner types `slow suites:`.
- Section 4 of the spec, which names one shape, and its claim that the existing arms hold the answers are corrected after this pass
  by the spec writer. Leave a deviation record for each.

### Reuse
The fixture histories of the unit's AC3 ledger, the tFloor arm, and `tools/lib/commit_trailers.py`, which pins the same setting.
