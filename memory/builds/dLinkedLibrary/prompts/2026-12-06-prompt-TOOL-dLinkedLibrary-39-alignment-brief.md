**Serves:** journal TOOL-dLinkedLibrary-39
**Caused-by:** TOOL-dLinkedLibrary-39

# Alignment brief — TOOL-dLinkedLibrary-39, aligned with the tree before its build pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-39.md` (rev-2) to rev-3 so its build pass
can build it as written against the tree at `88e32930e` and against TOOL-dLinkedLibrary-4 at rev-7, which builds now.
Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as an
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — its producers landed or moved after rev-2.** TOOL-dLinkedLibrary-1 (rev-8), -19 (rev-8) and -38 (rev-3)
  are CLOSED, and TOOL-dLinkedLibrary-4 is at rev-7. Re-verify by symbol: unit 4's `check_feature_anchors(root, conf)`
  (its S8, whose entry-to-anchor direction grades accepted and proposed entries) and its summary line (S9); the
  proposal listing `tools/memory-tree/reuse_entries.py` prints (unit 1), named in S4; and the population of
  proposals `tools/codebase-map/dossier_move.py` files (unit 19), one per seam paragraph as a part `<feature>.<n>`
  (unit 38), whose count AC3 and S3 cite. A claim that diverges is an R item of its own.
- **R2 — unit 4's hand-off.** Unit 4 rev-6 settled the anchor string as the full tag `gov:feature feature.<name>`
  (its F8 (a)), and its S15 re-spells the anchor `run_propose_call` passes to that form. Re-spell every anchor
  string S1, S2 and S4 print or read, and restate the 82-proposal population in the form unit 4's S15 leaves it.
- **R3 — the section 8 forks F1 and F2.** Keep each resolution unless R1 or R2 voids its premise; one that changes is
  re-resolved with its options line.
- Re-verify every other claim the spec makes about current code at `88e32930e` and cite it as `path#symbol`; a
  claim that no longer holds is an R item of its own, named in the revision line. Name each hand-off change to the
  units its Edges block lists, in that line.
- List the items and this brief in the section 9 rev-3 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.

### Acceptance

- Unit 39 is at rev-3 with every item folded; its section 9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names, a name TOOL-dLinkedLibrary-4 rev-7
  mints excepted where the spec says it is unit 4's.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-39` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 39.
