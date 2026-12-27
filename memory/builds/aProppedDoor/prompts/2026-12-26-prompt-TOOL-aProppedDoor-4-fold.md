# Fold — aProppedDoor: what the last two units found, written back into their specs

**Serves:** research TOOL-aProppedDoor-4 TOOL-aProppedDoor-8
**Caused-by:** TOOL-aProppedDoor-4

## The brief

### Goal

FOLD: the deviation records below, each into the spec of its own unit, so that each spec reads as the unit was built.

### Items

1. Fold into the spec of `TOOL-aProppedDoor-4`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-4-deviation-21.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-4-deviation-22.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-4-deviation-23.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-4-deviation-24.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-4-deviation-25.md`
2. Fold into the spec of `TOOL-aProppedDoor-8`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-8-deviation-26.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-8-deviation-27.md`

### Acceptance

`python tools/memory-tree/build_records.py fold` over the records of one unit exits 3 for each of the two, since none is left to fold.
`python tools/check-spec-tokens.py` prints no unwaived hit in a spec of this build.

### Gates

The writer's own four, over the two specs.

### Non-goals

No status changes, and no criterion's label or number. No product file is edited, no record under `build/` is edited, and nothing is
staged or committed.

### Limitations

One writer holds the two specs.
Where a record names a file or a function the unit gained, the inventory and the files-touched list gain it.

### Reuse

None: the records state the text.
