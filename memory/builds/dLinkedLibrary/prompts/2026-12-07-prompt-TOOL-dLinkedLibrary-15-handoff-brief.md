**Serves:** journal TOOL-dLinkedLibrary-15
**Caused-by:** TOOL-dLinkedLibrary-15

# Hand-off brief — TOOL-dLinkedLibrary-15, revised to rev-5 for the hand-offs units 46 and 16 named at their re-alignment

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-15.md` (rev-4) to rev-5 so it agrees with
`memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-46.md` (rev-5) and
`memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-16.md` (rev-7), whose revision-log lines name
the hand-offs below. Change nothing else. The status stays `DEFERRED`.

### Items

- **R1 — the leg unit 46 now names.** Unit 46 rev-5 builds no `code record selftest` leg: its S2 runs the aggregate
  `tools/playbook/code_record.py --selftest` under the landed `playbook render selftest` leg, and its S3 says a ledger
  row naming the old leg would pass the factory unchecked. Restate the ledger row's `leg` value in S6, the Edges
  hands-off to unit 46, the section 7 `New arm:` line and every other mention of `code record selftest` to that leg,
  and name in the section 9 line that unit 46's re-point of this row is then owed nothing.
- Re-derive nothing else; list the items and this brief in the section 9 rev-5 line. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line.

### Acceptance

- Unit 15 is at rev-5; its section 9 rev-5 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-15` admits it.

### Gates

Run no gate leg, no suite and no bar.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 15.
