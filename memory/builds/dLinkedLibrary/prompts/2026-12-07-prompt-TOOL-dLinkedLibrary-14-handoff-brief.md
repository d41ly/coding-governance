**Serves:** journal TOOL-dLinkedLibrary-14
**Caused-by:** TOOL-dLinkedLibrary-14

# Hand-off brief — TOOL-dLinkedLibrary-14, revised to rev-6 for the hand-offs units 46 and 16 named at their re-alignment

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-14.md` (rev-5) to rev-6 so it agrees with
`memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-46.md` (rev-5) and
`memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-16.md` (rev-7), whose revision-log lines name
the hand-offs below. Change nothing else. The status stays `DEFERRED`.

### Items

- **R1 — the leg unit 46 now names.** Unit 46 rev-5 builds no `code record selftest` leg: its S2 runs the aggregate
  `tools/playbook/code_record.py --selftest` under the landed `playbook render selftest` leg. Restate the Edges
  hands-off to unit 46, the section 7 `New arm:` line and every other mention of `code record selftest` to that leg.
- **R2 — the hand-off to unit 16.** Unit 16 rev-7 S3 renders its slot from
  `tools/playbook/code_record.py#print_neighbourhood` and calls none of `derive_callers`, `derive_callees` and
  `derive_tests`; it keeps a consumes-from bullet to this unit only for the edge pair. Restate this unit's hands-off
  bullet to unit 16 to what unit 16 now reads, or retire it with the reason, keeping the pair hygiene check 12 grades.
- Re-derive nothing else; list the items and this brief in the section 9 rev-6 line. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line.

### Acceptance

- Unit 14 is at rev-6; its section 9 rev-6 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-14` admits it.

### Gates

Run no gate leg, no suite and no bar.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 14.
