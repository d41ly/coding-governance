# Fold — aProppedDoor: what the repairs of review round 3 changed, written back into their specs

**Serves:** research TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-5
**Caused-by:** TOOL-aProppedDoor-2

## The brief

### Goal

FOLD: the deviation records below, each into the spec of its own unit, so that each spec reads as the unit is now built.

### Items

1. Fold into the spec of `TOOL-aProppedDoor-2`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-38.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-39.md`
2. Fold into the spec of `TOOL-aProppedDoor-3`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-3-deviation-41.md`
3. Fold into the spec of `TOOL-aProppedDoor-5`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-5-deviation-40.md`

### Acceptance

`python tools/memory-tree/build_records.py fold` over the records of one unit exits 3 for each of the three, since none is left to fold.
`python tools/check-spec-tokens.py` prints no unwaived hit in a spec of this build, and so does `--spec <path>` over each of the three, whatever its status.

### Gates

The writer's own four, over the three specs.

### Non-goals

No status changes, and no criterion's label or number. No product file is edited, no record under `build/` is edited, and nothing is
staged or committed.

### Limitations

One writer holds the three specs.
A later record of a unit may take back part of an earlier one: the spec says what stands after the last.
Where a record names a file or a function the unit gained, the inventory and the files-touched list gain it.

### Reuse

None: the records state the text.
