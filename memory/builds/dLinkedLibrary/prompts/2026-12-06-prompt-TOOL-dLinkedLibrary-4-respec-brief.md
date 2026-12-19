**Serves:** journal TOOL-dLinkedLibrary-4
**Caused-by:** TOOL-dLinkedLibrary-4

# Respec brief — TOOL-dLinkedLibrary-4, rev-7 from its builder's divergence

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md` (rev-6) to rev-7 so its build
pass can build it as written at `7bc5ecf4b`. Its builder (workflow run `wf_dd5956db-c4a`) returned a divergence before
its first edit, nothing written; each item below is one of its findings. The status stays `INPROGRESS`. Settle any fork
under the delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
principle.p18) as an section 8 item RESOLVED (agent) with its options line.

### Items

- **D1 — Files touched omits five paths the change writes.** Re-verify each, and add it with the scope item that
  writes it:
  - `memory/map/generated/symbols.json`: S2, S4 and S9 add Python definitions the SYMBOL tier
    (`tools/codebase-map/map_extractors.py#SYMBOL_EXTRACTORS`) renders, and AC5's `gen_map.py --check` byte-compares
    it; listed as rendered by `gen_map.py --write`, never edited, as `annotations.json` is.
  - `tools/memory-tree/HYGIENE.template.md` and its render `memory/HYGIENE.md`: S5's `record_kinds.py new` re-renders
    the template's `gen:record-kinds` region (`tools/memory-tree/record_kinds.py#add_record_kind`), and
    `tools/memory-tree/kit-dogfood-parity.test.sh`'s `PAIRS` pairs the two.
  - `help/reference/policy.md`: S11's summaries move both keys off that page's unsummarised list, and the
    `help reference pages` leg compares the page with its render; name the command that re-renders it.
  - `tools/codebase-map/selftest.py`: section 7's fourth `New arm:` line names it, and it is not yet there.
- **D2 — AC15's first grep can never print nothing.** `(import|from) annotations\b` matches
  `from __future__ import annotations` in the three kits. Re-spell it so it matches only an import of the
  memory-tree module, for example `^\s*(import annotations|from annotations import)`, and confirm at `7bc5ecf4b` it
  prints nothing today.
- **D3 — AC15's second grep reads landed code out of scope.** `(import|from) tag_index\b` over `tools/memory-tree`
  already prints the call-time imports in `tools/memory-tree/build_records.py`, `record_causes.py`, `record_find.py`
  and `tree_lib.py`. Narrow it to the files this unit writes in that kit, or drop it, and say which in rev-7.
- **N1 — the `extract_code` behaviour section does not exist.** `tools/lib/resolve-python.test.sh` holds no behaviour
  section for `extract_code`; S4, Files touched and the third `New arm:` line say the comment-span cases open a new one.
- **N2 — fixture plants that set a policy value must commit.** The policy read goes through `policy.py get` at the
  landed revision and `tools/memory-tree/annotations.py#build_scratch_tree` only stages; S9 says a plant naming a
  value commits its scratch repository.
- **N3 — the `bad-note-refs` site sits outside any repository.** S10's subprocess read of `annotations.py index`
  needs `tools/playbook/edge_grammar.py`'s fixture to put that site under git; S10 says so.
- The spec is over its size warn ceiling: fold these without growing it, and trim restated text where a pointer
  serves. Name each hand-off change to units 7, 11, 17, 39, 44, 52 and 64 the items force, or none, in the rev-7 line.
- List the items and this brief in the section 9 rev-7 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name or as `§3 (OUT)`, and cite every
  `file#symbol` by its full tracked path.

### Acceptance

- Unit 4 is at rev-7 with every item folded; its section 9 line names this brief; its status reads `INPROGRESS`.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-4` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs again after this.
- Any spec but unit 4.
