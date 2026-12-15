**Serves:** journal TOOL-dLinkedLibrary-112
**Caused-by:** TOOL-dLinkedLibrary-112

# Spec brief — TOOL-dLinkedLibrary-112, the red-fix record certifies a leg it never ran

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

The closing diff review's round 2 recorded NON-CONVERGENT on 2026-12-14 with `--disposition promote`, so every
finding it and round 1 confirmed is promoted to a unit of this build, specced, audited as a spec, built and closed
(`memory/guides/UNATTENDED-VERBS.md`, "Review rounds"). This unit is one of them, added by
`--rescope --act add` with the finding as its reason.

## The brief

### Goal

Spec the mechanism that closes round 2's BLOCKER, finding 3 of `memory/builds/dLinkedLibrary/reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md`
(class `criterion-asserts-what-its-own-command-cannot-show`): red-fix `a28c8c611`'s record,
`memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-4-red-fix-22.md`, claimed the
`codebase-map kit selftest` leg fixed from three arms called by hand, while the leg's byte-identity arm stayed red.
The instance is repaired by `bfb0b7ed6`; this unit closes the class at the record's writer.

Write it against the run branch's head `3ebf5bc67`.

### Items

- **R1 — the writer.** Read `tools/memory-tree/build_records.py`'s `new red-fix` verb and the record it writes. Decide
  how a `Rerun` line is made to say only what its command can show: for example the verb records the leg's own
  command, read from `tools/gate-legs.json` by `--leg`, and its exit, or writes the leg as OWED with the boundary
  that will run it when the leg is a held self-test the run cannot start before VERIFYING. Settle it in section 8.
- **R2 — the held-leg case.** The gate guard refuses a self-test suite before VERIFYING, so a red fix to a held leg
  cannot rerun it whole inside the run. The record must say so in a form a later step can read back, which unit 114
  consumes; name that form as this unit's contract with 114.
- Write the spec new, from `memory/TEMPLATE-SPEC.md`, as
  `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-112.md`, status `READY` once section 8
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

- `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-112.md` exists at rev-1, its finding closed by a
  mechanism, not by the instance alone.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-112` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this.
- Any spec but unit 112; a sibling it constrains is named in the return.
