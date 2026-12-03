**Serves:** journal TOOL-dRankedPlan-31
**Caused-by:** TOOL-dRankedPlan-31

# Brief: one count the re-ground wrote, pinned on its line

## The prompt

> Yes, fix them

— the owner, 2026-12-03, of the pinned-facts reds the re-ground commit f4c945f01 added to specs.

## The brief

### Goal

Revise TOOL-dRankedPlan-31 in place, one rev bump and one revision-log line, so that its count of legs is no longer
an unpinned fact.

### Items

1. Near line 30, the phrase `the kit's 27 legs in tools/gate-legs.json` states a count. Pin it on its line as
   DERIVED from `tools/gate-legs.json`, or reword it so no count is stated. Re-count at HEAD if you keep the figure.
2. The status header keeps its status and every other cell: bump only `rev-<n>`. Add one line at the end of the
   revision log, in its existing form, naming this brief by its file stem.

### Acceptance

- The line holding the count, if it remains, carries DERIVED or PINNED on the same line.
- `python tools/check-spec-tokens.py --spec <path>` prints no hit.
- `git diff -- <path>` shows only the item's line, the status header's rev and the new revision-log line.

### Gates

memory hygiene · spec tokens (a spec's own names resolve)

### Non-goals

- No other spec, no commit, no stage, no index render, no record.
- No change to what the unit builds.
