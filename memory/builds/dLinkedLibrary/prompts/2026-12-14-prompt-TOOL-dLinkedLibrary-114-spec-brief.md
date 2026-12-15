**Serves:** journal TOOL-dLinkedLibrary-114
**Caused-by:** TOOL-dLinkedLibrary-114

# Spec brief — TOOL-dLinkedLibrary-114, a red fix is admitted while its own leg still reds

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

The closing diff review's round 2 recorded NON-CONVERGENT on 2026-12-14 with `--disposition promote`, so every
finding it and round 1 confirmed is promoted to a unit of this build, specced, audited as a spec, built and closed
(`memory/guides/UNATTENDED-VERBS.md`, "Review rounds"). This unit is one of them, added by
`--rescope --act add` with the finding as its reason.

## The brief

### Goal

Spec the mechanism that closes round 2's HIGH, finding 2 of `memory/builds/dLinkedLibrary/reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md`
(class `hand-named-gate-list-green-while-the-bar-reds`): the red-fix lane admitted the record for `a28c8c611` and the
commits after it while the leg the fix names was still red. Unit 112 makes the record say what it ran; this unit makes
the lane, or the close, refuse a red fix whose leg has not been seen green whole at or after the fix.

Write it against the run branch's head `3ebf5bc67`.

### Items

- **R1 — the check.** Read the red-fix lane's gates: the pre-commit J1 join, `tools/memory-tree/routed_commits.py`,
  and the close items of `tools/unattended/unattended.sh` that read red-fix records. Decide which one holds the rule
  that every red-fix record's leg has a green whole run at or after its fix commit, and when a held leg's run is due
  (at VERIFYING, where the bar and the suites run), so the rule never forces a suite inside a pass.
- **R2 — the contract with 112.** Consume the OWED form unit 112 names; where 112's spec is not yet written, state the
  form you need as a fork and resolve it so both specs agree.
- Write the spec new, from `memory/TEMPLATE-SPEC.md`, as
  `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-114.md`, status `READY` once section 8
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

- `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-114.md` exists at rev-1, its finding closed by a
  mechanism, not by the instance alone.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-114` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this.
- Any spec but unit 114; a sibling it constrains is named in the return.
