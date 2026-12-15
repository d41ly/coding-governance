**Serves:** journal TOOL-dLinkedLibrary-115
**Caused-by:** TOOL-dLinkedLibrary-115

# Spec brief — TOOL-dLinkedLibrary-115, the retire-reuse-lookup step has no behavioural arm

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

The closing diff review's round 2 recorded NON-CONVERGENT on 2026-12-14 with `--disposition promote`, so every
finding it and round 1 confirmed is promoted to a unit of this build, specced, audited as a spec, built and closed
(`memory/guides/UNATTENDED-VERBS.md`, "Review rounds"). This unit is one of them, added by
`--rescope --act add` with the finding as its reason.

## The brief

### Goal

Spec the mechanism that closes round 1's HIGH, H1 (finding 4) of `memory/builds/dLinkedLibrary/reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md`:
`tools/govkit/steps/retire_reuse_lookup.py`, wired as `codebase-map/retire-reuse-lookup` in
`tools/codebase-map/kit.toml`, has up, down and witness that no suite runs, while the acceptance ledgers of units 42, 69
and 70 record `OWED: govkit selftest` against it.

Write it against the run branch's head `3ebf5bc67`.

### Items

- **R1 — the arm.** An arm in `tools/govkit/selftest.py` runs the step's witness, up, witness and down over scratch
  targets: both lookup files present, MAP_CLI naming a missing `house_index.py`, and a BOM-led conf with a later
  overriding MAP_CLI line. Re-point the 42, 69 and 70 OWED rows at it.
- **R2 — the class.** The report's class-level fix is a census arm that reds any `[[step]]` program named in a
  `tools/*/kit.toml` that no suite runs, seeded on the real tree with the pre-existing unexercised programs it names
  recorded as exemptions. Decide in section 8 whether this unit builds the census or files it as an ask, and why.
- Write the spec new, from `memory/TEMPLATE-SPEC.md`, as
  `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-115.md`, status `READY` once section 8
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

- `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-115.md` exists at rev-1, its finding closed by a
  mechanism, not by the instance alone.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-115` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this.
- Any spec but unit 115; a sibling it constrains is named in the return.
