**Serves:** journal TOOL-dLinkedLibrary-48
**Caused-by:** TOOL-dLinkedLibrary-48

# Revision brief — TOOL-dLinkedLibrary-48, re-grounded on TOOL-dLinkedLibrary-12 as built before its build

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-48.md` (rev-2, base `5fede642`)
so it can be built as written at HEAD. It repairs TOOL-dLinkedLibrary-12, which is CLOSED at `fbdeb0aee` and
red-fixed at `15e4f5beb`. That build settled part of what this spec designs. Fold each change below, and
re-read every other claim the spec makes about code at HEAD. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record
it as an §8 item RESOLVED (agent). The status stays `DEFERRED`.

### Items

- **R1 — the reader spelling as unit 12 built it.** S1 says a row's `reader` keeps gov's spelling,
  `tools/<home>/<file>` or `tools/<file>`, and resolves it through `resolve_kit_dir`. Unit 12 landed a
  different spelling: the header of `tools/memory-tree/marker-words.toml` and
  `tools/memory-tree/annotations.py#read_marker_words` spell a reader under the tool root as
  `{prefix}/<path under the tool root>`, joined onto `tree_lib.kit_rel()`'s directory, and a reader outside
  the tool root as its repository path. Restate S1 against that code: what a `{prefix}/` reader resolves to
  in an adopter's install, whether `resolve_kit_dir` is still the seam or the `{prefix}/` join already
  answers it, and what "not installed" means for each spelling. Keep one resolution rule.
- **R2 — the refusal as unit 12 built it.** `read_marker_words` refuses a row whose reader is neither
  `none` nor a tracked path, naming the row and its reader as written; that refusal is what S1's
  `not installed` reading replaces for a reader absent from this install. State which absent readers
  become `not installed` and which stay refused (a malformed spelling, say). The unit-12 fixture
  `untracked-prefix-reader` asserts the refusal text today: state what S5's plant and that fixture each
  expect after this unit, so the two do not contradict.
- **R3 — "appears nowhere" and the owner test.** Read `tools/memory-tree/annotations.py#check_marker_words`
  at HEAD. Restate S2's owned-rows test against the code: how a row's `owner` is matched to a build whose
  folder this repository's memory root holds, by which reader, and whether a seam already answers
  "does this unit id belong to a build here".
- **R4 — every other code claim.** Re-read at HEAD each `path:line` and symbol the spec cites, among them
  `tools/memory-tree/backlog.py#resolve_kit_dir`, the memory-tree `kit.toml` `include` rule, and
  `.governance/install.json`'s shape for S5's plant. Re-cite each as `path#symbol` or blob-pinned. If §7's
  leg line misses a leg a touched file's guard trips, add it.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-3 line.

### Acceptance

- The spec is at rev-3, with a §9 line naming R1 to R4 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check pinned-facts`
over the revised spec.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Re-opening a resolved fork beyond what R1 to R4 move.
