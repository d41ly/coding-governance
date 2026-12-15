**Serves:** journal TOOL-dLinkedLibrary-17
**Caused-by:** TOOL-dLinkedLibrary-17

# Alignment brief — TOOL-dLinkedLibrary-17, aligned with the tree before its build pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-17.md` (rev-5) to rev-6 so its build pass
can build it as written against the tree at `88e32930e` and against TOOL-dLinkedLibrary-4 at rev-7, which builds now.
Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as an
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — its producers landed or moved after rev-5.** TOOL-dLinkedLibrary-18 (rev-6) and -22 (rev-7) are CLOSED,
  and TOOL-dLinkedLibrary-4 is at rev-7 (`memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md`).
  Re-verify the section 2 preconditions and every scope item that consumes from them by symbol: unit 18's
  `read_region` and `iter_family`, unit 22's `derive_decision_rows`, and unit 4's `parse_note_line`,
  `scan_annotations` and each row's `block_end` and `rule` fields, its `ARMS` contract `(root, conf) -> (exit, lines)`
  with `unarmed` exiting 0 (S9), and its kit rule that a kit imports no sibling kit (F2, F10). A precondition that
  diverges is an R item of its own.
- **R2 — unit 4's hand-offs.** Unit 4 rev-6 hands this unit the row's `rule` field and the `end` row of
  `tools/memory-tree/marker-words.toml`, which unit 4's S14 registers with `owner = "TOOL-dLinkedLibrary-4"`
  and `reads` naming this unit's span arm. Fold both: the span arm skips or reports a refused row by its `rule`,
  and this spec adds no `end` row of its own.
- **R3 — positional cites.** The spec cites code as a bare `path:line` (12 hits DERIVED by
  `grep -c -E '[.](py|sh|js|toml|md):[0-9]'` on the spec at `88e32930e`); re-cite each as `path#symbol`, or
  blob-pinned where no symbol fits.
- **R4 — the section 8 forks F1 to F5.** Keep each resolution unless R1 or R2 voids its premise; one that changes is
  re-resolved with its options line.
- Re-verify every other claim the spec makes about current code at `88e32930e` and cite it as `path#symbol`; a
  claim that no longer holds is an R item of its own, named in the revision line. Name each hand-off change to the
  units its Edges block lists, in that line.
- List the items and this brief in the section 9 rev-6 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.

### Acceptance

- Unit 17 is at rev-6 with every item folded; its section 9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names, a name TOOL-dLinkedLibrary-4 rev-7
  mints excepted where the spec says it is unit 4's.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-17` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 17.
