**Serves:** journal PLAY-dConvergedCharter-16
**Caused-by:** PLAY-dConvergedCharter-16

# Brief: the S8 reader line the first gate-reds pass touched, its second citation re-cited by symbol

## The prompt

> Yes, fix them

— the owner, 2026-12-03, of the positional reds the re-ground commit f4c945f01 added to specs. The first pass, by the
brief 2026-12-03-prompt-PLAY-dConvergedCharter-16-gate-reds-brief, rewrote S8's `**Readers:**` line, so the line's
other bare line citation lost the grandfathering its old commit gave it and now reads red.

## The brief

### Goal

Revise PLAY-dConvergedCharter-16 in place, one rev bump and one revision-log line, so that S8's `**Readers:**` line
cites no file by a bare line number.

### Items

1. S8's `**Readers:**` line names, second, the govkit driver `tools/govkit/govkit.py` by a bare line range. At HEAD
   the reader branch S8 deletes, the test of the `home_root_relative` flag, sits in
   `tools/govkit/govkit.py#resolve_descriptor_paths`. Re-cite it in the form the line's first citation already uses:
   the file, then the symbol in parentheses, with no line number. Change no other citation on the line.
2. The status header keeps its status and every other cell: bump only `rev-<n>`. Add one line at the end of the
   revision log, in its existing form, naming this brief by its file stem.

### Acceptance

- The S8 `**Readers:**` line, the one that opens with the descriptor's `home_root_relative` key, holds no
  `govkit.py:` followed by a digit.
- `python tools/check-spec-tokens.py --spec <path>` prints no hit.
- `git diff -- <path>` against the file as you find it shows only that line, the status header's rev and the new
  revision-log line.

### Gates

memory hygiene · spec tokens (a spec's own names resolve)

### Non-goals

- No other spec, no commit, no stage, no index render, no record.
- No change to what the unit builds, and no edit to S8's following lines, whose citations stay as written.
