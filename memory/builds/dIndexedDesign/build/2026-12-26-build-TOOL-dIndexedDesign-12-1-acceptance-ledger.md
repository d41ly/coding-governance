# TOOL-dIndexedDesign-12 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-12
**Caused-by:** TOOL-dIndexedDesign-12

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `a5d9b1360f` with the pass's edits
and renders in place. Scratch files and the scratch install stood outside the tree.

**Evidences:** TOOL-dIndexedDesign-12
- AC1 — `python tools/memory-tree/design_lib.py --edges` — the design's example with a section edge and a fenced one
  printed the three header edges as `tag`, `pinned-id` and `tag`, the section's with `section.design`, nothing for the
  fenced line, then `4 edge(s) · 0 refused`, exit 0; a CRLF copy of the file read the same.
- AC2 — `design_lib.py --edges` — the pinned unit id and the section target each refused naming the `path:line` and the
  three forms, the malformed line naming its `path:line` and the parser's grammar, exit 1. A bare clause id, a feature tag
  of a further segment and a word that is no id were refused too.
- AC3 — `edge_grammar.parse_edge_lines` — stubbed to return no edge, the adapter returned `[]`; stubbed to raise, its
  DesignRefusal held the stub's text.
- AC4 — `python tools/memory-tree/design_lib.py --bundle practice.verify` — line for line what `gov_tag.py bundle` printed
  for that tag, and for `kit.memory-tree`; `feature.nope-not-a-tag` exited 1 naming the tag and
  `resolves to no row`.
- AC5 — `python -c "import design_lib; design_lib.read_spec_edges"` — in a scratch prefix holding this kit alone the
  module loaded and `read_spec_edges` answered, both new functions refused with `no playbook kit holding`, and each flag
  exited 2; `tomllib` read `design_lib.py` in the `playbook-render` row of the kit descriptor.
- AC6 — `grep -n "implements=" tools/memory-tree/SPEC-TEMPLATE.template.md` — the section, its three forms and the
  `**Carries:**` rule stand in it and in `memory/TEMPLATE-SPEC.md`, which the kit's own renderer wrote. The parity leg is
  owed to the close.
  Note, TOOL-dIndexedDesign-38 S37: `grep -n "implements=" tools/memory-tree/SPEC-TEMPLATE.template.md` stands whole on the criterion's first line.
- AC7 — `python tools/playbook/edge_grammar.py --fixture --plant spec-implements-clause` — exit 1 with one red, the
  `tests` line's `pins a target`; `--list` printed the `implements` row with `clause-id` in its `to` and `pin clause`.

The arm of `tools/check-spec-tokens.test.sh` ran alone from its own bytes, every assertion of it ok. Its RED reading and the
plant's, and the suites that hold them, are owed to the close.
