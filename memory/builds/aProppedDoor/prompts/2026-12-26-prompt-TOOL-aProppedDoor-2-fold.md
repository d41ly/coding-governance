# Fold — aProppedDoor: what the repairs of review rounds 1 and 2 changed, written back into their specs

**Serves:** research TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-5 TOOL-aProppedDoor-7
**Caused-by:** TOOL-aProppedDoor-2

## The brief

### Goal

FOLD: the deviation records below, each into the spec of its own unit, so that each spec reads as the unit is now built.

### Items

1. Fold into the spec of `TOOL-aProppedDoor-2`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-28.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-29.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-30.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-33.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-2-deviation-34.md`
2. Fold into the spec of `TOOL-aProppedDoor-3`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-3-deviation-31.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-3-deviation-35.md`
3. Fold into the spec of `TOOL-aProppedDoor-5`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-5-deviation-32.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-5-deviation-36.md`
4. Fold into the spec of `TOOL-aProppedDoor-7`, one rev bump and one line of its revision log naming each record:
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-7-deviation-28.md`
   - `memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-7-deviation-37.md`
5. Add the leg `runtime selftest` to the section 7 leg line of the specs of `TOOL-aProppedDoor-2`, `TOOL-aProppedDoor-3` and
   `TOOL-aProppedDoor-5`: each names the unattended Skill's template among its files touched, and that leg is guarded by it since
   `TOOL-aProppedDoor-7` deviation 37. The same revision log line names it.

### Acceptance

`python tools/memory-tree/build_records.py fold` over the records of one unit exits 3 for each of the four, since none is left to fold.
`python tools/check-spec-tokens.py` prints no unwaived hit in a spec of this build, and so does `--spec <path>` over each of the four, whatever its status.

### Gates

The writer's own four, over the four specs.

### Non-goals

No status changes, and no criterion's label or number. No product file is edited, no record under `build/` is edited, and nothing is
staged or committed.

### Limitations

One writer holds the four specs.
A later record of a unit may take back part of an earlier one: the spec says what stands after the last.
Where a record names a file or a function the unit gained, the inventory and the files-touched list gain it.

### Reuse

None: the records state the text.
