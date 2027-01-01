# Fix pass — aSelfIndexedClose unit 1: round 1 of the closing review

**Serves:** journal TOOL-aSelfIndexedClose-1
**Caused-by:** TOOL-aSelfIndexedClose-1

The report is `memory/builds/aSelfIndexedClose/reviews/2026-12-30-review-TOOL-aSelfIndexedClose-1-diff-review-round1.md`. Repair its items M3, M4, L1 and L2
in one pass, and the red leg below. Read each item whole, with its row in the appendix: its `Fix` is the one a skeptic judged. M1 and M2 are the
other unit's pass, in other files.

## The items

- **M3** — an arm that fails when `write_close_views` calls `render_index_views` without `own`, under `in-place` and under `primary`.
- **M4** — an arm for each state of the helper that has none: a generator that fails, a stage git refuses, and the suffix that names a path left
  unstaged. M3's arm may carry the last one.
- **L1** — where git refused the stage, the line's repair is to stage the named paths, in the words `write_ask_views` uses for that state. The other
  states keep the repair they have.
- **L2** — the last line of a `primary` close tells its operator to commit everything the close staged, in one commit. Move the arms that match the
  old words, and grep the tracked tree for any other reader of them before you change it.

## The red leg

`install-prefix (shipped surface)` reds on the fixture line this unit added to `tools/unattended/unattended.test.sh`, the `cat >` into the bar kit's
`verdict_flow.py`: a shipped file may not spell a kit's directory under the tool root. Derive it as the suite's other blocks do, through the kit
resolver, and see `bash tools/check-install-prefix.sh --offenders` name nothing.

## Rules

- See each new arm red with its guard taken out and green with it, by a direct run of the view-render block alone, never of the suite. Write both
  into the unit's acceptance ledger under a heading `## Round 1's repairs`, one line per case with the break that reds it.
- Raise the block's skip count, the suite's floor and its shard's by what the arms add. Raise the rows of `memory/project/shell-role.txt` through a
  widen record, and check with `cat -A` that a tab stands on each side of the count: the last pass lost one.
- Rerun the spec's probe cases at the end, since the helper moved.
- Render `memory/project/code-purpose-pending.txt` with `python3 tools/playbook/code_enrich.py --write`, and the other generated files the hook asks for.
- Where a repair departs from what the spec says, write a deviation record of the unit through `build_records.py new deviation`.
- File no ask and edit no spec. Name what you could not repair in your return.
