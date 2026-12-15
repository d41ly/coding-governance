**Serves:** journal TOOL-dLinkedLibrary-113
**Caused-by:** TOOL-dLinkedLibrary-113

# Spec brief — TOOL-dLinkedLibrary-113, the codebase-map gate and its template diverge unseen

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

The closing diff review's round 2 recorded NON-CONVERGENT on 2026-12-14 with `--disposition promote`, so every
finding it and round 1 confirmed is promoted to a unit of this build, specced, audited as a spec, built and closed
(`memory/guides/UNATTENDED-VERBS.md`, "Review rounds"). This unit is one of them, added by
`--rescope --act add` with the finding as its reason.

## The brief

### Goal

Spec the mechanism that closes round 2's HIGH, finding 1 of `memory/builds/dLinkedLibrary/reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md` (disposition
`gate:codebase-map kit selftest`): `tools/codebase-map/test_codebase_map.py` gained a row that
`tools/codebase-map/test_codebase_map.template.py` lacked, and the one arm that compares them,
`tools/codebase-map/selftest.py#test_the_gate_and_its_template_are_byte_identical`, runs only in a held self-test, so
nothing red at the commit. The instance is repaired by `bfb0b7ed6`.

Write it against the run branch's head `3ebf5bc67`.

### Items

- **R1 — where the comparison runs.** Decide how the gate/template identity reds at the commit that breaks it:
  for example the pre-commit `codebase-map coverage + freshness` leg, or the gate itself, compares the two files, so
  the held arm stops being the only witness. Say whether the held arm then stays or goes (one fact in one place).
- **R2 — other gate/template pairs.** List every other tracked `*.template.*` file a kit's adopter copies over an
  installed twin in this repository, and say for each whether the same divergence can happen unseen; a mechanism
  that covers the class covers them, and a pair left out is named with its reason.
- Write the spec new, from `memory/TEMPLATE-SPEC.md`, as
  `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-113.md`, status `READY` once section 8
  holds no open fork, and its section 9 rev-1 line names this brief and the finding.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- Section 7 names each new arm on a `New arm:` line and the leg that runs it; the arm is observed red by a direct
  check during the build pass, never by running a suite.
- Declare the unit's write set exactly: the sibling promoted units are 112 to 116, and two of them that share a path
  build one after the other, so name every path you write.

### Acceptance

- `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-113.md` exists at rev-1, its finding closed by a
  mechanism, not by the instance alone.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-113` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this.
- Any spec but unit 113; a sibling it constrains is named in the return.
