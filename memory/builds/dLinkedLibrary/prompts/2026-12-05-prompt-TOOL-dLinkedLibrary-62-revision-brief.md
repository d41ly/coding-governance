**Serves:** journal TOOL-dLinkedLibrary-62
**Caused-by:** TOOL-dLinkedLibrary-62

# Revision brief — TOOL-dLinkedLibrary-62, re-grounded on the marker registry as unit 48 built it

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-62.md` (rev-1, base
`5fede642`) so it can be built as written at HEAD. The unit it repairs, TOOL-dLinkedLibrary-48, is CLOSED
at `5cd929022`, and its precondition TOOL-dLinkedLibrary-12 is CLOSED too. The defect still holds at HEAD:
`tools/memory-tree/annotations.py#read_marker_words` sets a `{prefix}/` reader the tree does not track as
`absent` with no owner test, and `#check_marker_words` prints `not installed` for every absent row. Fold
each item below, and re-read every other claim the spec makes about code at HEAD. Settle each fork under
the delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
principle.p18), and record it as an §8 item RESOLVED (agent) with its fork record. The status stays
`DEFERRED`.

### Items

- **G1 — the ownership test as unit 48 built it.** "Owned" is no longer "names a unit of a build whose
  folder this repository holds". It is membership in the set `gen_build_index.spec_ids` returns,
  computed inside `tools/memory-tree/annotations.py#check_marker_words` and only on a run whose `stale`
  list is non-empty. Restate S1 and the §4 verdict table against that: the one owned set both the
  appears-nowhere grade and the absent-reader grade read, and when it is computed now that an absent
  reader also needs it.
- **G2 — the reader spellings as unit 12 built them.** An untracked repository-path reader is already
  refused for every row, owned or not (`#read_marker_words`); only a `{prefix}/` reader can read
  `not installed`. Narrow S2 and S3 to the `{prefix}/` spelling, and say where the owned-row refusal
  line is emitted, since `read_marker_words` holds no owner set.
- **G3 — the selftest as built.** `tools/memory-tree/annotations.py#run_selftest` holds its cases as
  one list of tuples over a `clean` tree, with a scratch spec that makes `TOOL-dLinkedLibrary-12` owned
  in the `never-written` cases. Restate AC1 and AC2 against that list: name the new cases, the files
  and conf each lays over `clean`, and say whether the existing `untracked-prefix-reader` and
  `adopter-memory-tree-only` cases keep their expected lines unchanged, and why.
- **G4 — the docs this unit owes.** The module docstring of `annotations.py` and the registry paragraph
  of `tools/memory-tree/README.md` state `not installed` with no owner condition, and both carry a
  "WHAT IT DOES NOT CHECK" clause that names this unit as the one that lifts it. Restate S4 and AC3 so
  both texts state the two rows and that clause is narrowed. Read what the `docs` leg checks, and say on
  §5's user-docs line whether a `help/` page is owed.
- **G5 — every other code claim.** Re-cite each bare `:NNN` (the spec-12 and backlog.py citations
  among them) as `path#symbol` or blob-pinned. Read which guard each touched file trips in
  `tools/gate-legs.json` and make §7's leg line match. Touch no `KIT_*_VERSION` constant and no
  `gov:kit` marker: the lander mints versions (`tools/push-main.sh` head comment, TOOL-aMendedFleet-65).
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-2 line.

### Acceptance

- The spec is at rev-2, with a §9 line naming G1 to G5 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-62` admits it.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: `lexicon.py
--suggest` for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check
pinned-facts` over the revised spec. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):`
exactly, outside any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> ·
admitted-by: principle.p18`.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-48 and -12 included: they are CLOSED.
- Re-opening a resolved fork beyond what G1 to G5 move.
