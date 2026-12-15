**Serves:** journal TOOL-dLinkedLibrary-52
**Caused-by:** TOOL-dLinkedLibrary-52

# Revision brief — TOOL-dLinkedLibrary-52, rev-9 against the passes built since its rev-8

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md` (rev-8) to rev-9 at the run
branch's head `4f18f76e3`, so its build pass builds only the gaps still open and observes each row against the tree
as it now stands. The status stays `DEFERRED`.

### Items

- **B1 — every unit it consumes from is terminal.** Each unit its Edges block names but TOOL-dLinkedLibrary-59 and
  TOOL-dLinkedLibrary-64 is CLOSED at the head (DERIVED, line 3 of each spec). Since rev-8 the passes of
  TOOL-dLinkedLibrary-9, -42, -83, -84, -85 and -89 landed, the last four on `tools/memory-tree/adopt_program.py`.
  Re-check each of S1 to S53 against `4f18f76e3`: keep it, narrow it to the gap still open, or drop it where a
  built unit already holds it, naming that unit and its commit. A row its own section 4 says another unit now
  lands (S33's rev-8 note) stays dropped.
- **B2 — the spec sits at its size ceiling.** It is 49107 bytes against the 49152-byte live-spec ceiling (DERIVED,
  `wc -c` and `tools/memory-tree/check-memory-hygiene.sh` check 12). Tighten the prose you touch and drop what B1
  drops; add nothing beside it. If the rows still open cannot fit under the ceiling, the split is a fork: settle it
  under the delegated mandate, name the rows each half takes in section 8, and say so in section 1 and section 9;
  the main loop runs `--rescope add`.
- **B3 — the dead-path waivers.** TOOL-dLinkedLibrary-53's pass (`7f712e138`, merging before this unit dispatches)
  keys rows of `memory/project/dead-path-waivers.txt` by the exact text of lines in
  `tools/codebase-map/kit.toml`, `tools/memory-tree/HYGIENE.template.md`, `tools/memory-tree/check-memory-hygiene.sh`
  and its suite, and `tools/memory-tree/record-kinds.toml`. Where a row still open here edits such a line, its Files
  touched names `memory/project/dead-path-waivers.txt` and its criterion re-keys that row; say which rows, or that
  none do.
- **B4 — the retired units.** TOOL-dLinkedLibrary-57 and -58 are WONTDO (`8831882e5`, `31eb055e7`); drop any clause
  that waits on them.
- If B1 to B3 leave nothing to build, settle retirement as a fork under the delegated mandate and say so in section
  1 and section 9: the main loop runs `--rescope`.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line. Cite a build-method section by its `doc.` alias tag, never by its number. A new
  fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List B1 to B4 and this brief in the section 9 rev-9 line, with any Edges mirror moved.

### Acceptance

- Unit 52 is at rev-9; its section 9 rev-9 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-52` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 52, save an Edges mirror the revision moves, named in the return.
