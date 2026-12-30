# Fix pass — aSelfIndexedClose unit 2: round 1 of the closing review

**Serves:** journal TOOL-aSelfIndexedClose-2
**Caused-by:** TOOL-aSelfIndexedClose-2

The report is `memory/builds/aSelfIndexedClose/reviews/2026-12-30-review-TOOL-aSelfIndexedClose-1-diff-review-round1.md`. Repair its items M1 and M2 in one
pass, and the red row below. Read each item whole, with its row in the appendix: its `Fix` is the one a skeptic judged. M3, M4, L1 and L2 are the
other unit's pass, in other files.

## The items

- **M1** — the fold text says what every later render of the build must pass, since the record it orders is a second brief record. So do
  `help/deviation-close.md` and the fold bullet of `tools/workflows/README.md`.
- **M2** — step 6 of the build Skill names the value of that option, the build's own brief, and never the revision record. Its render follows.
- Both texts state one rule in the same words, and a later fold's or revision's own render keeps the record it names.
- `check_brief_texts_arm` holds the rule in both texts: the option with its value. A bare option, a text without the rule, and a value that is the
  record each fail it. The fold text's cut closes after the new sentence. No arm types a key the role file already gives.

## The red row

The row `FF3 AC6 ...orders a record whose Goal opens FOLD:` of `tools/workflows/unattended-build.test.sh` still looks for the words before this
unit. Move it to the new ones, and move the `QF5_ROUTE` pin with the new sentence.

## Rules

- See the arm red for each of the three breaks above and green without them, by a direct call of the arm. Run the fold block of the harness suite
  alone, from `CHILD_FF3` to the last `QF5` row, over the new harness, with no failure, and over the harness at `f91b44d263`, where the route row
  fails. Never run the suite. Write both into the unit's acceptance ledger under a heading `## Round 1's repairs`.
- Render `memory/project/code-purpose-pending.txt` with `python3 tools/playbook/code_enrich.py --write`, and the other generated files the hook asks for.
- Where a repair departs from what the spec says, write a deviation record of the unit through `build_records.py new deviation`.
- File no ask and edit no spec. Name what you could not repair in your return.
