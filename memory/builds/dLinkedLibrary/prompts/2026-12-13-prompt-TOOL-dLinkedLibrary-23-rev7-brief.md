**Serves:** journal TOOL-dLinkedLibrary-23
**Caused-by:** TOOL-dLinkedLibrary-23

# Revision brief — TOOL-dLinkedLibrary-23, rev-7 against the builder's divergence

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md` (rev-6) to rev-7 at the run branch's head `410f0c786`, so its rebuilt pass may write every path the change needs. The builder of workflow run `wf_2cc37dd4-1bf` returned a DIVERGENCE with no commit: every other spec claim it probed held. The status stays `INPROGRESS`.

### Items

- **B1 — the record-kinds region.** S8's item row returns `record-kind.ruling@1`, and `tools/memory-tree/record_kinds.py#derive_written_by` joins every item whose `returns` names a kind into that kind's `Written by` cell, in the generated `gen:record-kinds` region of `tools/memory-tree/HYGIENE.template.md` and its dogfooded copy `memory/HYGIENE.md`. With S8 the `ruling` row gains `item.adopt.instructions`, so `tools/memory-tree/record_kinds.py#check_record_kinds` reds until `python tools/memory-tree/record_kinds.py --write` re-renders it. TOOL-dLinkedLibrary-8 (`a57b575f2`) touched both files for `item.adopt.practices`. Add both paths to Files touched, and name the re-render in S8 or S10.
- **B2 — the loop help page.** `help/loop.md`, section "The adopt program and its `end` target", counts the adopt program's items and lists them in a table; S8 adds one. Add `help/loop.md` to S10 and Files touched, its table row and count moved.
- Settle any other choice the re-reading opens as a new fork under the delegated mandate.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List B1, B2 and this brief in the section 9 rev-7 line.

### Acceptance

- Unit 23 is at rev-7; its section 9 rev-7 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-23` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this.
- Any spec but unit 23.
