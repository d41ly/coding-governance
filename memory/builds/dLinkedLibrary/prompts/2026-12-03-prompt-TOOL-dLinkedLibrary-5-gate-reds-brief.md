**Serves:** journal TOOL-dLinkedLibrary-5
**Caused-by:** TOOL-dLinkedLibrary-5

# Brief: three spec lines the re-ground wrote, pinned or cited by their tracked path

## The prompt

> Yes, fix them

— the owner, 2026-12-03, of the positional and pinned-facts reds the re-ground commit f4c945f01 added to specs.

## The brief

### Goal

Revise TOOL-dLinkedLibrary-5, TOOL-dLinkedLibrary-12 and TOOL-dLinkedLibrary-53 in place, one rev bump and one
revision-log line each, so that the three lines below no longer read as an unpinned fact or as a citation of an
untracked file.

### Items

1. Spec 5, the rev-3 revision-log line: the figure `603 lines` is an unpinned fact. Drop the figure, or pin it on its
   line with the path it measures (`tools/memory-tree/id_grammar.py`) and the word DERIVED or the sha it was read at.
2. Spec 12, the rev-5 revision-log line: its citation of the `extract_marker` symbol names the file without its
   directory. Spell it with its tracked path, `tools/playbook/record_extract.py#extract_marker`, as the spec's other
   lines already do.
3. Spec 53, §4 or wherever the line stands: the figure `5,489,971,200 bytes` (the `index-s3.db` size) is an unpinned
   fact. Pin it on its line as DERIVED, naming the command that measured it, or reword it so no figure is stated.
4. Each status header keeps its status and every other cell: bump only `rev-<n>`. Add one line at the end of each
   revision log, in its existing form, naming this brief by its file stem.

### Acceptance

- Every citation of the `extract_marker` symbol in spec 12 carries the `tools/playbook/` directory.
- The lines holding `603 lines` and `5,489,971,200 bytes`, if the figures remain, carry a pin (DERIVED, PINNED, a
  `path:line` or an id) on the same line.
- `python tools/check-spec-tokens.py --spec <path>` prints no hit for any of the three specs.
- `git diff -- <path>` per spec shows only the item's line, the status header's rev and the new revision-log line.

### Gates

memory hygiene · spec tokens (a spec's own names resolve)

### Non-goals

- No other spec, no commit, no stage, no index render, no record.
- No change to what any unit builds.
