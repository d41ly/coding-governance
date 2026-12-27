# Fold — aProppedDoor: what the first six units found, written back into their specs

**Serves:** research TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7
**Caused-by:** TOOL-aProppedDoor-1

## The brief

### Goal

FOLD: the deviation records below, each into the spec of its own unit, so that each spec reads as the unit was built.

### Items

1. Fold into the spec of `TOOL-aProppedDoor-1`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-1-deviation-1.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-1-deviation-2.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-1-deviation-3.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-1-deviation-4.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-1-deviation-5.md`
2. Fold into the spec of `TOOL-aProppedDoor-2`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-6.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-7.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-8.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-9.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-10.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-11.md`
3. Fold into the spec of `TOOL-aProppedDoor-3`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-3-deviation-12.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-3-deviation-13.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-3-deviation-14.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-3-deviation-15.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-3-deviation-16.md`
4. Fold into the spec of `TOOL-aProppedDoor-5`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-5-deviation-17.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-5-deviation-18.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-5-deviation-19.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-5-deviation-20.md`
5. Fold into the spec of `TOOL-aProppedDoor-6`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-6-deviation-1.md`
6. Fold into the spec of `TOOL-aProppedDoor-7`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-7-deviation-2.md`

### Acceptance

`python tools/memory-tree/build_records.py fold` over the records of one unit exits 3 for each of the six, since none is left to fold.
`python tools/check-spec-tokens.py` prints no unwaived hit in a spec of this build.

### Gates

The writer's own four, over the six specs.

### Non-goals

No status changes, and no criterion's label or number. No product file is edited, no record under `build/` is edited, and nothing is
staged or committed.

### Limitations

One writer holds the six specs. A builder is at work on `TOOL-aProppedDoor-4` in a worktree of its own, and its spec is not touched.
Where a record names a file or a function the unit gained, the inventory and the files-touched list gain it.

### Reuse

None: the records state the text.
