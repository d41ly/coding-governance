**Serves:** journal TOOL-dLinkedLibrary-116
**Caused-by:** TOOL-dLinkedLibrary-116

# Revision brief — TOOL-dLinkedLibrary-116, rev-4 on its builder's S8 divergence

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-116.md` (rev-3) to rev-4 at the run
branch's head, so a builder can build it as written. Its builder handed the unit back from run `wf_ebc4078c-f3d`
because S8 and AC7 cannot be carried out inside a pass. It committed nothing. The status stays `INPROGRESS`.

### Items

- **R1 — S8's reading cannot be taken in a pass.** AC7's cost line, about ten minutes PINNED to unit 47's 557.1 s,
  no longer holds:
  - The `ci-census` plant of `tools/memory-tree/adopt_program.py#PLANTS` now builds 51 scratch trees, one per case
    of `FX_CI_DEFAULT_LINES`, `FX_CI_JOB_WIDE`, `FX_CI_HEADERS`, `FX_CI_APPLIED_BLOCKS`, `FX_CI_BOM_TREES` and
    `FX_CI_BREAK_TREES` (DERIVED, the builder's in-process count at `e8319f496`). Each runs one `adopt census`, about
    44 s a tree on node a under `python3` 3.15 (PINNED, its return), after about 200 s of setup. The builder stopped
    it at 330.7 s with 9 of 51 trees done, so the plant projects to about 40 minutes.
  - The unit 47 reading of that plant was 79.1 s over `b0836ca38` (PINNED, the row at base). The growth is this
    build's own: units 86 to 102 added the ci-census cases (DERIVED, `git log b0836ca38..e8319f496 --
    tools/memory-tree/adopt_program.py`).
  - No command a pass runs may pass 600000 ms, so a pass cannot take the plant's reading.
  - The other eight plants read, one at a time under `python3` on node a over `e8319f496` (PINNED, the builder's
    return): census 49.4 s, practices 73.2 s, split 26.6 s, floor 18.2 s, decline 33.3 s, trailers 7.9 s,
    reconstruct 73.7 s, origin 29.4 s; they sum to 311.7 s.
  Re-decide S8 and AC7. The builder named three directions: who takes the reading (the main loop or an owner-run
  command rather than a pass), how `ci-census` is priced (for example its per-tree rate over a stated tree count, as
  an ESTIMATE), or the scope. Each option says who takes each reading, when relative to the close's bar, and what AC7
  observes.
- **R2 — the leg's own ceiling.** The projected leg cost, about 40 minutes for `ci-census` plus 311.7 s for the rest,
  is above the `adopt program selftest` leg's ceiling of 1672 s (PINNED, `tools/gate-legs.json`). The close's bar is
  then likely to time that leg out whatever the budget row says, and that red is this build's own. Decide how this
  build closes it: in this unit (the plant's cost, or the ceiling, with `tools/gate-legs.json` joining Files
  touched), in a new unit of this build, or as an owner ask. A pick that relaxes a gate's ceiling says so on its
  `relaxes:` line; a pick the delegated mandate cannot make is held as an ask, not resolved.
- **R3 — AC8's sentinel.** The builder reports that AC8 cannot hold literally: "no `--out` directory exists
  afterwards" and "a sentinel directory where `../../x` resolves is intact" conflict, since that resolved path lies
  under `--out`. Its plant keeps the sentinel at the fixture's `<top>/x`. Re-state AC8 so both halves can hold.
- **R4 — keep the built work reusable.** Everything but S8 is built and probed green, saved at
  `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-116-wip-pass5.patch` (1002 lines, `git apply
  --check` clean at `e8319f496`). Leave S1 to S7, S9 and S10 unchanged unless R1, R2 or R3 forces an edit, and name
  any edit in the rev-4 line.
- The spec format's checks apply. Cite every `file#symbol` by its full tracked path. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. Cite a build-method section by its `doc.` alias tag. A choice the
  items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-4 line, and name every file the picks add to Files touched:
  the main loop widens the dispatch from that list.

### Acceptance

- Unit 116 is at rev-4, and its section 9 rev-4 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-116` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above. Run no `adopt_program.py` plant.

### Non-goals

- Code. A builder runs after this.
- Any spec but unit 116. Name any mirror the revision moves, and any new unit a pick calls for, in the return.
