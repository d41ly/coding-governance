**Serves:** journal TOOL-dBoundRoles-110
**Caused-by:** TOOL-dBoundRoles-110

# Brief — dBoundRoles: TOOL-dBoundRoles-110, the record-kinds region re-rendered as a unit

## The prompt

> Tier-1 micro-spec unit

— the owner's pick on 2026-11-30, relayed by the session that started this one (local_bd063e7d), answering how the 70-line
re-render of the `gen:record-kinds` region should land. The relay adds: no L1 override is granted, so none is recorded; the
unit is routed through gov-spec-writer and gov-builder, commits without a `Red-fix:` trailer, and cites TOOL-dBoundRoles-1
and TOOL-dBoundRoles-9 as the cause.

## The brief

### Goal

Write a new Tier-1 micro-spec, `memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-110.md`, by
`memory/TEMPLATE-SPEC.md`: status `OPEN`, `rev-1`, dated 2026-11-30, node a, base `de38d6718`, `streams tooling`, and the
tail `order 50`. It binds by `**Derived:** PLAY-dClosedLoop-2`, the line this build's promoted units carry. The unit
re-renders the `gen:record-kinds` region of `tools/memory-tree/HYGIENE.template.md` with its own writer, so the
`record-kinds` leg reads green.

### The gap

The full bar at `6f91da16a` reds `record-kinds` with: `RED region gen:record-kinds: line 3 of the region, '58 kinds · 29
purposes pending', is not what --write writes from the registry and a fresh read of the roles and items; run --write`.
The registry gained the `return-check` row at `9b1f1a115`, and TOOL-dBoundRoles-1 and TOOL-dBoundRoles-9 changed the
roles and items the region's reader columns are read from. `python tools/memory-tree/record_kinds.py --write` rewrites
the region, and the rewrite is over the red-fix lane's L1 line bound, so it lands as this unit.

### Items

1. Probe at HEAD that the leg still reds as quoted: `python tools/memory-tree/record_kinds.py --check`. If it is green,
   say what you ran and return.
2. One scope item: run the region's writer, `record_kinds.py --write`, and keep exactly what it writes. Name every file it
   writes. Say whether `memory/HYGIENE.md` carries the same region and whether anything renders it from the template; if
   one does, the unit includes that render, by its own writer.
3. No hand edit of a generated region, and no change to the registry, `record_kinds.py` or any reader.
4. §6 criteria each name the command that observes them: `record_kinds.py --check` exits 0, and the region's diff is
   what `--write` writes, no other line of the file changed.
5. §7 lists every leg Files touched trips (`python tools/check-spec-tokens.py --list` prints them).
6. §10 reuse audit, naming the writer as the seam, with `python tools/codebase-map/reuse_lookup.py "<behaviour>"` and a
   recall query, each named with its terms.
7. Cite code as `path#symbol` or `path@<blob8>:<line>`, never a bare `path:line`; pin any count on its own line; never
   set a number before a counted noun in prose, and never write a section number beside one.
8. `python tools/check-spec-tokens.py --spec memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-110.md` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-110.md`
   exit 0 before you return.

### Acceptance

The spec exists, OPEN at rev-1, and both checks exit 0. The built unit's `record_kinds.py --check` exits 0.

### Gates

memory hygiene · spec tokens (a spec's own names resolve) · record-kinds

### Non-goals

No other spec, no product code beyond the writer's own output, no record but this spec. No change to
`tools/memory-tree/routed_commits.py`, `tools/loop/position.py`, `tools/policy/` or anything on `origin/main`. No
`GATE_SELFTESTS=1`, and no merge bar or suite.

### Limitations

The spec writer's write grant is the spec file alone. Work at HEAD of this worktree; do not merge or read another branch.
Node a is held by another session's landing, so run only the two spec checks named above, never a leg or a bar.

### Reuse

`record_kinds.py --write`, the region's one writer; the `return-check` row its registry gained at `9b1f1a115`.

## Owner confirmation

Asked: How should the 70-line `HYGIENE.template.md` re-render land: as a one-commit L1 override with an override record, or as a Tier-1 unit?
Answer: Tier-1 micro-spec unit

The owner's own reply to the same question, typed in this session on 2026-11-30:

> Tier-1 unit
