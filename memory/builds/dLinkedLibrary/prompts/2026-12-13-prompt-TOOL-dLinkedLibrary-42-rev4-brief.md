**Serves:** journal TOOL-dLinkedLibrary-42
**Caused-by:** TOOL-dLinkedLibrary-42

# Revision brief — TOOL-dLinkedLibrary-42, rev-4 against the unit 3 pass that built most of it

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-42.md` (rev-3) to rev-4 at the run branch's head `1795274d6`, so its build pass builds only the gap still open, or retire it if none is. Rev-3 was written before TOOL-dLinkedLibrary-3's pass (`b4199ec1c`), which already wrote `house_index.py` as the `MAP_CLI` value. The status stays `DEFERRED`.

### Items

- **B1 — what unit 3 already built.** At `1795274d6`, `.unattended.conf`'s `MAP_CLI` names `tools/codebase-map/house_index.py`, the step `tools/govkit/steps/retire_reuse_lookup.py` re-points a `MAP_CLI` naming the lookup at `house_index.py`, and unit 3's acceptance ledger answers its AC4 with the `house_index.py` value (DERIVED, `git grep -n MAP_CLI` and `git grep -n gov_map` over the four Files touched, and unit 3's ledger). Re-check each of S1, S3 and S4 and AC1, AC3 and AC4 against those files, and record each one that already holds as DERIVED, naming the commit that made it hold.
- **B2 — the gap still open.** The step's own docstring says its witness does not check that `house_index.py` exists where `MAP_CLI` now points, and names this unit (`tools/govkit/steps/retire_reuse_lookup.py`, its `WHAT IT DOES NOT CHECK` paragraph). Read the step's `witness` and restate S2 and AC2 against it by `path#symbol`. The example conf (`tools/unattended/.unattended.conf.example`) declares `MAP_CLI=""`: settle whether S1's example half still owes anything.
- If B1 and B2 leave nothing to build, settle retirement as a fork under the delegated mandate and say so in section 1 and section 9: the main loop runs `--rescope`. Otherwise narrow section 2, section 6 and Files touched to what is still open.
- Settle any other choice the re-reading opens as a new fork under the delegated mandate.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List B1, B2 and this brief in the section 9 rev-4 line, with any Edges mirror moved.

### Acceptance

- Unit 42 is at rev-4; its section 9 rev-4 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-42` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 42, save an Edges mirror the revision moves, named in the return.
