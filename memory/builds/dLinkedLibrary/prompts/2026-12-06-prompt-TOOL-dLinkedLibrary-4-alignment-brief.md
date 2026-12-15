**Serves:** journal TOOL-dLinkedLibrary-4
**Caused-by:** TOOL-dLinkedLibrary-4

# Alignment brief — TOOL-dLinkedLibrary-4, aligned with the tree before its build pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md` (rev-5) to rev-6 so its build pass
can build it as written against the tree at `e9788fb2b`. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as an
§8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — its three producers landed after rev-5.** TOOL-dLinkedLibrary-1, -12 and -19 are CLOSED at rev-8, each
  revised and built after this spec's rev-5 line. Re-verify the §2 preconditions table and every scope item that
  consumes from them against the landed code, by symbol: unit 12's `tools/memory-tree/annotations.py` and its
  `marker-words.toml`, unit 1's `reuse.toml` entries and their `tag` and `anchors` fields, and unit 19's feature node,
  the dossier header read by `tools/playbook/record_extract.py#read_header_rows`. A scope item a landed unit already
  meets is dropped; a precondition that diverges is an R item of its own, named in §9.
- **R2 — unit 19 rev-8's hand-off.** A seam is a paragraph read by
  `tools/codebase-map/map_lib.py#read_affordance_paragraphs`, a dossier's header is its `feature.<stem>` node, and a
  reuse part is `<feature>.<n>` (TOOL-dLinkedLibrary-38, CLOSED). Fold that wherever S2, S8 or §4 read a `gov:feature`
  anchor's target, a seam or a part name.
- **R3 — positional cites.** §10 and other sections cite code as a bare `path:line` (17 hits DERIVED by
  `grep -c "\.py:[0-9]"` on the spec at `e9788fb2b`); re-cite each as `path#symbol`, or blob-pinned where no symbol
  fits.
- **R4 — the §8 forks F5 to F8, resolved 2026-12-04.** Keep each resolution unless R1 or R2 voids its premise; one
  that changes is re-resolved with its options line.
- Re-verify every other claim the spec makes about current code at `e9788fb2b` and cite it as `path#symbol`; a claim
  that no longer holds is an R item of its own, named in §9. Name each hand-off change to units 7, 11, 15, 17, 39, 44,
  52 and 64 that R1 or R2 forces, in the rev-6 line.
- List the items and this brief in the §9 rev-6 line. Write no numeric fact without an id, a path#symbol, PINNED or
  DERIVED on its line, spell a section sign before a digit by name or as `§3 (OUT)`, and cite every `file#symbol` by
  its full tracked path.

### Acceptance

- Unit 4 is at rev-6 with every item folded; its §9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-4` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 4.
