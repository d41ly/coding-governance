**Serves:** journal TOOL-dLinkedLibrary-106
**Caused-by:** TOOL-dLinkedLibrary-106

# Revision brief — TOOL-dLinkedLibrary-106, after its pass diverged

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-12-05-spec-TOOL-dLinkedLibrary-106.md` (rev-1) to rev-2 so its
pass can commit as written against the tree at `3b3f99229`. Settle the fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18) and record it as
an §7 item RESOLVED (agent) with its fork record. The status stays `INPROGRESS`.

### Items

- **R1 — the plants' directory is refused by a third reader.** The pass built S1 to S3 whole, and its commit was
  refused by the pre-commit leg `codebase-map coverage + freshness`:
  `gotcha-classes: unexpected subdirectories ['planted'] under memory/gotchas — this inventory walks flat;
  extend the extractor before nesting the tree`. The `gotcha-classes` inventory of
  `tools/codebase-map/map_extractors.py` walks `memory/gotchas/` through
  `tools/codebase-map/map_lib.py#glob_inventory`, whose `no_subdirs` refuses any subdirectory. §4's paragraph on
  `planted/` names the structure lint and `tools/memory-tree/gotchas.py#records` as its readers and misses this one. Options the
  pass named: (a) keep `memory/gotchas/planted/<class>.patch` and widen the extractor to admit `planted/`, a
  product change §3 must then allow and Files touched must name; (b) keep every plant flat under
  `memory/gotchas/`, as `<class>.patch` beside its record, which `glob_inventory`'s `*.md` pattern and
  `tools/memory-tree/gotchas.py#records` both skip and which needs no code. A new directory at the memory root is refused by the
  structure lint (`tools/memory-tree/check-memory-hygiene.sh`, its check 3's fixed directory set), so no third
  option sits there. Verify every reader of `memory/gotchas/` at `3b3f99229` (`git grep -n "gotchas" -- tools/`),
  pick under principle.p18, and make S1, §4 and Files touched say where a plant lives and who reads it.
- **R2 — what the pass verified stands.** The diverged pass measured 10, 48, 39 and 9 again, matching the spec's
  pins; the population needs no re-pin. Change nothing outside R1.
- List R1 and this brief in the §8 rev-2 line. Write no numeric fact without an id, a path#symbol, PINNED or
  DERIVED on its line.

### Acceptance

- Unit 106 is at rev-2 with R1 folded; its §8 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-106` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly,
outside any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 106.
