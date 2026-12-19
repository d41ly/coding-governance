**Serves:** journal TOOL-dLinkedLibrary-69
**Caused-by:** TOOL-dLinkedLibrary-69

# Revision brief — TOOL-dLinkedLibrary-69, rev-3 against the built step and unit 57's retirement

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-69.md` (rev-2) to rev-3 at the run
branch's head `9ec2e8e05`, so its build pass reads the step as it now stands. The status stays `DEFERRED` until its
dispatch; if no row is left to build, retire it instead, as unit 57 was.

### Items

- **R1 — unit 57 is WONTDO.** `TOOL-dLinkedLibrary-57` retired at rev-3 by its section 8 F2: its S1, the witness
  keyed on the before-image's `MAP_CLI`, earns no build, and its F2 hands the rescope of this unit's S2 to the main
  loop. S2 as written selects "57 S2's row" on a before-image value no witness reads. Re-word S2 against the witness
  `TOOL-dLinkedLibrary-42` built at `74a38311b`, or drop it; say which.
- **R2 — the step exists.** `tools/govkit/steps/retire_reuse_lookup.py` was built by `TOOL-dLinkedLibrary-42` at
  `74a38311b`. It reads `MAP_CLI` through the byte pattern `tools/govkit/steps/retire_reuse_lookup.py#MAP_CLI_LINE`
  in `parse_lookup_cli` and `read_lookup_clis`, which `render_conf`, `derive_kit_dirs`, `derive_paths`, `cmd_up`
  and `cmd_witness` all reach. That pattern is the second reading id 19 names. Re-cite S1 to the names the file
  holds, say whether `read_map_cli` replaces those two functions or sits beneath them, and say whether `render_conf`,
  the writer, is in scope: a single-quoted or `export` lookup value it cannot match is left un-repointed.
- **R3 — stale cites.** `tools/govkit/govkit.py@ad5cb225:5143` and `:5210-5213` no longer hold `parse_conf_assignment` and
  `read_conf_key_gaps`; cite each by `path#symbol`.
- **R4 — AC2.** It stages a before-image the witness does not read. Re-word it to the witness the step holds.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  R1 to R4 leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-3 line.

### Acceptance

- Unit 69 is at rev-3; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-69` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 69, save an Edges mirror the revision moves, named in the return.
