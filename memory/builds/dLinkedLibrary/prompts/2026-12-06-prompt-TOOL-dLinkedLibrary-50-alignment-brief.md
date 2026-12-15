**Serves:** journal TOOL-dLinkedLibrary-50
**Caused-by:** TOOL-dLinkedLibrary-50

# Alignment brief — TOOL-dLinkedLibrary-50, aligned with the tree before its build pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-50.md` (rev-2) to rev-3 so its build pass
can build it as written against the tree at `2412059c1`. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as an
§8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — the module exists now.** `tools/codebase-map/dossier_move.py` landed with unit 19 (CLOSED): its `apply`
  hard-codes `--build dLinkedLibrary --unit TOOL-dLinkedLibrary-19` and the record directory under this build.
  Re-state S1 to S3 against the module as built, by symbol: where the slug and unit are spelled, how `plan` and
  `apply` take their arguments, and how the fixture (`--fixture`, its six plants) must change for S1's
  missing-argument case and S2's other-slug case.
- **R2 — the record path's memory root.** S2 writes under `<memory root>/builds/<slug>/`; say where the module reads
  the memory root from in an adopter (the codebase-map kit's own config, as `gen_map.py` reads its map root), by
  symbol, rather than assuming `memory/`.
- **R3 — unit 19 rev-8 changed nothing this unit parameterises** (its §9 rev-8 line names no hand-off change to
  unit 50); confirm that against the module, and keep the interface to the later `apply` unit 19 §4 Migration owes.
- **R4 — the README's update step.** `tools/codebase-map/README.md` now names `apply` as the adopter's update step
  (unit 19 S7); point S4 at that line by its section, not a line number.
- Re-verify every other claim the spec makes about current code at `2412059c1` and cite it as `path#symbol`, or
  blob-pinned where no symbol fits; a claim that no longer holds is an R item of its own, named in §9.
- List the items and this brief in the §9 rev-3 line. Write no numeric fact without an id, a path#symbol, PINNED or
  DERIVED on its line, and cite every `file#symbol` by its full tracked path.

### Acceptance

- Unit 50 is at rev-3 with every item folded; its §9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-50` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 50.
