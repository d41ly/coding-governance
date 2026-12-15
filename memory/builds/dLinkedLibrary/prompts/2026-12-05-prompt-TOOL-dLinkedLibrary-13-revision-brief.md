**Serves:** journal TOOL-dLinkedLibrary-13
**Caused-by:** TOOL-dLinkedLibrary-13

# Revision brief — TOOL-dLinkedLibrary-13, re-grounded on the memory-tree kit as this run has built it

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-13.md` (rev-4, base
`5fede642`) so it can be built as written at HEAD. Since its base this run has closed units 25, 18, 12, 43,
45, 22, 48, 55, 24, 62 and 65, several of which edited `tools/memory-tree/gen_build_index.py`,
`tools/memory-tree/tree_lib.py` and `tools/memory-tree/record-kinds.toml`, the seams this spec extends. Fold
each item below, and re-read every other claim the spec makes about code at HEAD. Settle each fork under the
delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
principle.p18), and record it as an §8 item RESOLVED (agent) with its fork record. The status stays
`DEFERRED`.

### Items

- **J1 — no kit version bump.** S9 and the Files touched line for
  `tools/memory-tree/check-memory-hygiene.sh` move `KIT_MEMORY_TREE_VERSION`. The lander mints versions
  (`tools/push-main.sh` head comment, TOOL-aMendedFleet-65): drop that clause and that Files touched line,
  touch no `KIT_*_VERSION` constant and no `gov:kit` marker, and re-join §7's leg line to the Files touched
  that remain.
- **J2 — the seams at HEAD.** Re-read S1, S3, S4, S8, §4 and §10 against HEAD: `BIND_RE`,
  `BIND_HEAD_LINES`, `unfenced`, `read_bindings`, `RECORD_KIND_TOKENS` and `record_paths` in
  `tools/memory-tree/tree_lib.py`; `cmd_check`, `plan()` and the `--selftest` arms in
  `tools/memory-tree/gen_build_index.py`; and the rows and columns of `tools/memory-tree/record-kinds.toml`
  with `tools/memory-tree/record_kinds.py#add_record_kind`. Say whether S2's row and F4's answer still hold
  against the registry as it stands, and whether S4's verdict heading still fits how `cmd_check` prints at
  HEAD.
- **J3 — the backfill population at HEAD.** Re-measure the population S6's predicate selects at HEAD with a
  read-only probe, and state whether S5's insertion rule and its `not backfilled` reason still cover every
  selected record. Keep F3's answer unless the measurement moves it.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line` or `(:NNN)`: re-cite every one in §2,
  §4 and §10. Write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. List each
  folded item in the §9 rev-5 line.

### Acceptance

- The spec is at rev-5, with a §9 line naming J1 to J3 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-13` admits it.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-6 included: the research view is its own unit.
- Re-opening a resolved fork beyond what J1 to J3 move.
