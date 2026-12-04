**Serves:** journal TOOL-dWellOiledMachine-24
**Caused-by:** TOOL-dWellOiledMachine-24

# Brief: two spec lines the re-ground wrote, cited by their tracked path

## The prompt

> Yes, fix them

— the owner, 2026-12-03, of the positional reds the re-ground commit f4c945f01 added to specs.

## The brief

### Goal

Revise TOOL-dWellOiledMachine-24 and TOOL-dWellOiledMachine-44 in place, one rev bump and one revision-log line
each, so that no line of either cites a symbol through a bare, untracked filename.

### Items

1. Spec 24, §8 near the end of the spec (the line that pairs the `INDEX_REL` constant with TOOL-dBoundRoles-1 S5's
   `check_layer_roles`): that citation names the file without its directory. Spell it with its tracked path,
   `tools/roles/render_agents.py#INDEX_REL`, as the spec's other lines already do.
2. Spec 44, the rev-4 revision-log line: its citation of the `run_find` symbol names the file without its directory.
   Spell it with its tracked path, `tools/memory-tree/record_find.py#run_find`, as S6 already does.
3. Each status header keeps its status and every other cell: bump only `rev-<n>`. Add one line at the end of each
   revision log, in its existing form, naming this brief by its file stem.

### Acceptance

- `grep -nE '(^|[^/])(render_agents|record_find)\.py#' <spec>` prints no line for either spec.
- `python tools/check-spec-tokens.py --spec <path>` prints no hit for either spec.
- `git diff -- <path>` per spec shows only the item's line, the status header's rev and the new revision-log line.

### Gates

memory hygiene · spec tokens (a spec's own names resolve)

### Non-goals

- No other spec, no commit, no stage, no index render, no record.
- No change to what any unit builds.
