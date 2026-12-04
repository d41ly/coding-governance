**Serves:** journal PLAY-dConvergedCharter-16
**Caused-by:** PLAY-dConvergedCharter-16

# Brief: two line citations the re-ground wrote, re-cited by symbol

## The prompt

> Yes, fix them

— the owner, 2026-12-03, of the positional reds the re-ground commit f4c945f01 added to specs.

## The brief

### Goal

Revise PLAY-dConvergedCharter-16 in place, one rev bump and one revision-log line, so that its two bare line
citations are re-cited as `path#symbol`.

### Items

1. The list near line 74 cites the lexicon kit's descriptor and the handoff renderer each by a bare line number,
   the two citations the positional check prints for this spec. Read what each line
   holds at HEAD and what the spec means by citing it, then re-cite each as `path#symbol`: for the TOML file the
   symbol is the table key or `tag` value that holds the fact, for the Python file the function or constant that
   holds it. Where no symbol holds the fact, reword the item so it no longer cites a line.
2. The status header keeps its status and every other cell: bump only `rev-<n>`. Add one line at the end of the
   revision log, in its existing form, naming this brief by its file stem.

### Acceptance

- `grep -nE 'kit\.toml:[0-9]|handoff\.py:[0-9]' <path>` prints no line.
- `python tools/check-spec-tokens.py --spec <path>` prints no hit.
- `git diff -- <path>` shows only the item's lines, the status header's rev and the new revision-log line.

### Gates

memory hygiene · spec tokens (a spec's own names resolve)

### Non-goals

- No other spec, no commit, no stage, no index render, no record.
- No change to what the unit builds.
