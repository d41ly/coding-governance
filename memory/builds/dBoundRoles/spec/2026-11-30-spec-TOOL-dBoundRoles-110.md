# TOOL-dBoundRoles-110 — the record-kinds region of the HYGIENE template re-rendered by its own writer

**Status:** CLOSED · rev-1 · 2026-11-30 · node a · Tier-1 · base de38d6718 · streams tooling · order 50

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-30-build-TOOL-dBoundRoles-110-override-5.md](../build/2026-11-30-build-TOOL-dBoundRoles-110-override-5.md) | override | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-110-1-prompt-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-1-prompt-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-110-2-spec-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-2-spec-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-110-3-prompt-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-3-prompt-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-110-4-builder.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-4-builder.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-110-spec-brief.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-spec-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The `record-kinds` leg reds at `6f91da16a` because the `gen:record-kinds` region of
`tools/memory-tree/HYGIENE.template.md` is no longer what `record_kinds.py --write` writes. The
registry gained the `return-check` row at `9b1f1a115`, and TOOL-dBoundRoles-1 and TOOL-dBoundRoles-9
changed the roles and loop items the region's `Read by` and `Written by` cells are derived from. This
unit runs the region's own writer, keeps exactly what it writes, and carries the region into
`memory/HYGIENE.md` by that file's own render, so the leg reads green. The owner chose a Tier-1 unit
over an L1 override on 2026-11-30, because the rewrite is over the red-fix lane's line bound.

## 2. Scope (IN)

- **S1** — Run `python tools/memory-tree/record_kinds.py --write` from the repo root and keep exactly
  what it writes. It writes `tools/memory-tree/HYGIENE.template.md` alone: `write_kind_region` reads
  the registry, splices `render_kind_region`'s output over the marker span and writes that one path
  (`tools/memory-tree/record_kinds.py#write_kind_region`). Observed by AC1, AC2 and AC3.
- **S2** — `memory/HYGIENE.md` carries the same region, byte-identical to the template's at
  `de38d6718`, and is rendered from the template by `adopt-memory-tree.sh --render`
  (`tools/memory-tree/README.md@1da5c218:328` names that render as the region's carrier). Run
  `bash tools/memory-tree/adopt-memory-tree.sh --render` after S1 and keep exactly what it writes;
  its `render_all` replaces a destination only where the render differs
  (`tools/memory-tree/adopt-memory-tree.sh@a125ead8:657`), so it re-renders `memory/HYGIENE.md` alone.
  Observed by AC4 and AC5.
- **S3** — Land S1 and S2 as one commit with no `Red-fix:` trailer, its message naming
  TOOL-dBoundRoles-110 and citing TOOL-dBoundRoles-1 and TOOL-dBoundRoles-9 as the cause. Observed by
  AC5.

## 3. Non-goals (OUT)

- No hand edit of either generated region, and no line of either file outside the region.
- No change to `tools/memory-tree/record-kinds.toml`, `tools/memory-tree/record_kinds.py`, the roles
  kit, the loop items or any other reader the region's cells are derived from.
- No memory-tree version bump. Moving the template's bytes owes one, and the lander mints it at the
  push boundary (`tools/govkit/govkit.py#cmd_epoch`, `tools/govkit/govkit.py#cmd_mint`); a branch owes
  none.
- No change to `tools/memory-tree/routed_commits.py`, `tools/loop/position.py`, `tools/policy/` or
  anything on `origin/main`.
- No record but this spec, no index regeneration, no other spec.
- No merge bar, no suite and no `GATE_SELFTESTS=1` run inside the unit; the main loop runs the legs
  at its close.
- No help page: the unit changes no behaviour a user reaches, only a generated table.

## 4. Design

### Evidence

The leg itself is refused to the spec writer's role, so the red was re-derived from the data the
writer reads. `render_kind_region` writes the region's third line as the row count, then `kinds`,
then the pending-purpose count (`tools/memory-tree/record_kinds.py#render_kind_region`), and
`--check` compares the region line by line with that render and names the first line that differs
(`tools/memory-tree/record_kinds.py@ce07553f:1446`). At `de38d6718` the third line of the region
(`tools/memory-tree/HYGIENE.template.md@bcfe9c68:849`) reads `58 kinds · 29 purposes pending`. A
`tomllib` read of the registry (`tools/memory-tree/record-kinds.toml@a1cc7710`) gives the figures
below, PINNED on 2026-11-30 at `de38d6718`:

- registry rows: 59
- rows with a pending purpose: 29

The row the region lacks is `return-check` (`tools/memory-tree/record-kinds.toml@a1cc7710:886`).
The region therefore differs at its third line, the line the quoted red names, and the leg still
reds at this base. The region spans `tools/memory-tree/HYGIENE.template.md@bcfe9c68:847` through
`:912`, and `memory/HYGIENE.md@0fc25966` carries it at the same lines, byte for byte.

### Mechanism

The builder runs S1, then S2, then inspects `git status --short`. The `--write` run prints an
`unarmed` line where a join does not resolve, and the region would then carry `unarmed` cells that
`--check` reds; the builder stops and reports instead of committing such a region. The adopter's
render reads the `gov:kit memory-tree@` marker on `memory/HYGIENE.md` first
(`tools/memory-tree/adopt-memory-tree.sh@a125ead8:126`), which the file carries at its first line,
and refuses before any write if a template of its set is missing
(`tools/memory-tree/adopt-memory-tree.sh#render_all`). Its three sibling docs are in parity at the
base, so `cmp` keeps them unwritten. Should the render rewrite any other path, the builder stops and
reports rather than committing it.

### Alternatives rejected

- `kit-dogfood-parity.test.sh --render` writes the same four destinations. It is the parity suite's
  own script, and it rewrites every destination whether or not it differs, so the adopter's narrow
  verb is the render this unit uses.
- A one-commit L1 override with an override record: the owner chose this unit instead.

### Files touched (estimate)

`tools/memory-tree/HYGIENE.template.md`
`memory/HYGIENE.md`

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/record_kinds.py --check` runs at the unit's commit, it
  exits 0 and prints no `region gen:record-kinds` red.
  Red when: the region was hand-edited, written from a registry or role read other than the commit's,
  or carries `unarmed` cells.
- **AC2** — When `python tools/memory-tree/record_kinds.py --write` runs again at the unit's commit,
  it prints `record-kinds: region current` and no `unarmed` line, and `git status --short` lists
  nothing it wrote.
  Red when: the committed region is not byte for byte what the writer writes.
- **AC3** — When `git diff -U0 HEAD~1 HEAD -- tools/memory-tree/HYGIENE.template.md` is read at the
  unit's commit, every hunk lies between the `<!-- gen:record-kinds -->` and
  `<!-- /gen:record-kinds -->` markers.
  Red when: a line of the template outside the region changed.
- **AC4** — When `bash tools/memory-tree/adopt-memory-tree.sh --render` runs again at the unit's
  commit, it prints no `re-rendered` line, and every hunk of
  `git diff -U0 HEAD~1 HEAD -- memory/HYGIENE.md` lies between the region's markers.
  Red when: `memory/HYGIENE.md` was not re-rendered, or was edited outside the region.
- **AC5** — When `git show --stat --format=%B HEAD` is read at the unit's commit, it lists
  `tools/memory-tree/HYGIENE.template.md` and `memory/HYGIENE.md` and no other path, and its message
  names TOOL-dBoundRoles-110 and carries no `Red-fix:` line.
  Red when: the render moved a sibling doc, the registry or a reader moved, or the commit is filed as
  a red fix.

## 7. Gates

`record-kinds` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms`

`record-kinds` is the leg this unit turns green. `kit/dogfood doc parity`, `recall floor` and
`recall floor arms` are the legs whose guards `memory/HYGIENE.md` trips; the template path trips
only broad guards, which the guards join excludes. No new arm.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-30 · initial draft.

## 10. Reuse audit

The seam is the region's own writer, `tools/memory-tree/record_kinds.py#write_kind_region`, with the
adopter's `tools/memory-tree/adopt-memory-tree.sh#render_all` carrying the template into
`memory/HYGIENE.md`; the unit extends neither and runs both. The red-fix lane
(`help/red-fix-lane.md`) is not the seam, because the rewrite is over its line bound and the owner
routed it here. `ratchet.py widen` and `gen_build_index.py --write` move no pin and no index here.
`python tools/codebase-map/reuse_lookup.py "re-render the gen:record-kinds region of the HYGIENE template"`
ranked `read_record_kinds` and `RecordKindsError` of `tools/memory-tree/record_kinds.py` among its
seams, the writer's own module, and no other module writes this region. The recall query below
found the same route already run: TOOL-dTotalRecall-1's acceptance ledger
(`memory/builds/dTotalRecall/build/2026-11-22-build-TOOL-dTotalRecall-1-2-acceptance-ledger.md`)
records `record_kinds.py --write` rendering the template's region and `adopt-memory-tree.sh --render`
re-rendering `memory/HYGIENE.md`, and TOOL-aIndexedAnchor-4 carries the same pair as its S2.

Recall terms used, through `python tools/memory-recall/query.py "how is the stale gen:record-kinds region of the HYGIENE template re-rendered and carried into memory/HYGIENE.md" --terms "record-kinds region HYGIENE.template --write re-render stale return-check purposes-pending dogfood parity adopt-memory-tree --render" --k 8`:
record-kinds region HYGIENE.template --write re-render stale return-check purposes-pending dogfood
parity adopt-memory-tree --render
