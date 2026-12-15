**Serves:** journal TOOL-dLinkedLibrary-38
**Caused-by:** TOOL-dLinkedLibrary-38

# Alignment brief — TOOL-dLinkedLibrary-38, aligned with the tree before its build pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-38.md` (rev-2) to rev-3 so its build pass
can build it as written against the tree at `2412059c1`. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as an
§8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — TOOL-dLinkedLibrary-60 landed most of this unit.** `tools/memory-tree/reuse_entries.py#derive_part_name`
  takes the valued `--feature <feature>` and reads the name `<feature>`, `<feature>.<n>` or `<feature>-<n>` as the
  part `<feature>.<n>` with the record tail `<feature>-<n>`; S1 here still says `--feature` "stays the bare flag".
  `tools/codebase-map/dossier_move.py` (unit 19, CLOSED) already calls `propose --feature <feature> --name
  <feature>-<ordinal>`. Re-measure S1 to S4 against that: say which scope items are already met at HEAD and drop
  them, keeping only what no landed unit does — for instance `check_reuse_entries` reading a numbered part
  `<feature>.<n>.reuse.toml` beside `<feature>.md`. If nothing remains, say so and recommend retiring the unit in §9
  rather than writing scope for it.
- **R2 — S4's re-file has nothing to re-file.** Unit 19's migration filed no proposal while backlog row
  TOOL-dLinkedLibrary-27 is open (every seam listed `not proposed`), so no `<feature>-<ordinal>` proposal record
  exists under `memory/builds/dLinkedLibrary/build/`. Re-state or drop S4 and AC5 accordingly.
- **R3 — unit 19 rev-8's hand-off.** A seam is now a paragraph (`tools/codebase-map/map_lib.py#read_affordance_paragraphs`),
  `<ordinal>` counts paragraphs and `--text` is the joined paragraph; the 82 `seam:` lines §1 cites (PINNED at `82a392696`) are 87 at unit
  19's base (unit 19 §4 Evidence, DERIVED). Fold that wherever the spec reads "each `seam:` line".
- Re-verify every other claim the spec makes about current code at `2412059c1` and cite it as `path#symbol`, or
  blob-pinned where no symbol fits; a claim that no longer holds is an R item of its own, named in §9.
- List the items and this brief in the §9 rev-3 line. Write no numeric fact without an id, a path#symbol, PINNED or
  DERIVED on its line, and cite every `file#symbol` by its full tracked path.

### Acceptance

- Unit 38 is at rev-3 with every item folded; its §9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-38` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 38.
