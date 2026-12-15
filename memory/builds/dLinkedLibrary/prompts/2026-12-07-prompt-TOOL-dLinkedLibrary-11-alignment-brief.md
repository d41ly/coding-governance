**Serves:** journal TOOL-dLinkedLibrary-11
**Caused-by:** TOOL-dLinkedLibrary-11

# Alignment brief — TOOL-dLinkedLibrary-11, aligned with the tree before its build pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md` (rev-3) to rev-4 so its build pass
can build it as written against the tree at the run branch's head, `TOOL-dLinkedLibrary-4`, `TOOL-dLinkedLibrary-17` and
`TOOL-dLinkedLibrary-39` built and `TOOL-dLinkedLibrary-44` building before it at order 13. Settle any fork under the
delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and
record it as a section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — unit 4's arms as landed.** `TOOL-dLinkedLibrary-4` is CLOSED at `f0246739a`: re-read `parse_note_line`,
  `check_resolve`, `derive_defined_ids` and `derive_touched_blocks` in `tools/memory-tree/annotations.py` by symbol, and
  `extract_comment_spans` in `tools/lib/extract_code.py` (the canonical copy; four kits carry inline copies under the
  `extract_code` parity row). Restate every precondition and design claim that reads a signature, a return shape or a
  verdict word to what landed, and cite each by full path and symbol.
- **R2 — the ledger factory as landed.** Re-read `compare_counts`, `compare_to_base` and `carry_renames` in
  `tools/lib/legacy_ledger.py`, the seed verb, and one landed `[[ledger]]` table (`tools/drift-audit/kit.toml` holds two)
  by their real keys; restate S3's two tables to the landed table shape. `derive_pin_hash` lives in
  `tools/memory-tree/design_lib.py`.
- **R3 — unit 44's seam.** `scan_comment_lines` does not exist yet: `TOOL-dLinkedLibrary-44` (order 13) mints it, as its
  section 2 S1 states. Keep it as a precondition named by unit 44's spec and S item, not as a landed symbol.
- **R4 — the kit versions.** Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the lander, which mints at
  landing; drop the Files touched notes and rows that exist only to move one (`tools/memory-tree/check-memory-hygiene.sh`
  among them, with rev-3's `branch-guard self-test` leg if that row was its only reason).
- **R5 — positional cites.** Section 1 cites records as bare `path:line` ranges; re-spell each as a record path with a
  section or heading name, and so every other bare `path:line` in the spec, a fixture or expected-output string included.
- **R6 — `memory/map/generated/symbols.json`.** A generated output is admitted to a pass undeclared: keep it out of Files
  touched, saying the pass runs its generator and stages what it rewrites.
- Re-verify every other claim the spec makes about current code at the run branch's head and cite it as `path#symbol`;
  a claim that no longer holds is an R item of its own, named in the revision line. Name each hand-off change to the
  units its Edges block lists in that line.
- List the items and this brief in the section 9 rev-4 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.

### Acceptance

- Unit 11 is at rev-4 with every item folded; its section 9 rev-4 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-11` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 11.
