**Serves:** journal TOOL-dLinkedLibrary-70
**Caused-by:** TOOL-dLinkedLibrary-70

# Revision brief — TOOL-dLinkedLibrary-70, rev-2 against unit 57's retirement and unit 69's reader

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-70.md` (rev-1) to rev-2 at the run
branch's head `5ccb2fbc2`, so its build pass reads the step and its reader as they will stand when it runs. The
status stays `DEFERRED` until its dispatch; if no row is left to build, retire it instead, as unit 57 was.

### Items

- **R1 — unit 57 is WONTDO.** `TOOL-dLinkedLibrary-57` retired at rev-3 by its section 8 F2, so "57 S1's
  double-quoted-or-bare rule" and "57 S3" name rows that never built. The reader this unit calls is
  `TOOL-dLinkedLibrary-69` S1's `read_map_cli` (spec 69 rev-3, section 4): it sits beneath `read_lookup_clis` in
  `tools/govkit/steps/retire_reuse_lookup.py` and reaches `tools/govkit/govkit.py#parse_conf_assignment` through
  `tools/govkit/upgrade_steps.py#load_govkit`. Unit 69 is building now (workflow run `wf_ba07fcb9-8f6`, pass base
  `5ccb2fbc2`) and is not at head yet: cite its reader by spec 69's S1, and say what this unit needs from it.
- **R2 — `render_conf` is this unit's.** Spec 69's section 8 F2 leaves `render_conf` out of 69's scope and hands it
  here; spec 69's Rollout records the interim, where `up` over an `export` lookup line takes the lookup files out and
  writes the conf unchanged, and its witness then exits 1 naming the conf. Re-word S1 to S3 against the step as
  `TOOL-dLinkedLibrary-42` built it (`74a38311b`) plus 69's reader, and name every function the rows change.
- **R3 — stale cites.** The goal cites `tools/unattended/unattended.sh@2c9ec03f:10557-10559`, a bare `path:line`; cite it by
  `path#symbol` or blob-pinned, after checking it still says what the goal claims.
- **R4 — acceptance.** Re-observe each criterion's red at `5ccb2fbc2`, and say for each whether it stays red once 69
  lands; a criterion 69 alone turns green belongs to 69, not here.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-2 line.

### Acceptance

- Unit 70 is at rev-2, or WONTDO with its retirement recorded in section 8; its section 9 rev-2 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-70` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 70, save an Edges mirror the revision moves, named in the return.
