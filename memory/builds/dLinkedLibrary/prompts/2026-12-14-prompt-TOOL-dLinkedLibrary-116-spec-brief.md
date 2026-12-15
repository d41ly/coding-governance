**Serves:** journal TOOL-dLinkedLibrary-116
**Caused-by:** TOOL-dLinkedLibrary-116

# Spec brief — TOOL-dLinkedLibrary-116, round 1's mediums and low, batched

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

The closing diff review's round 2 recorded NON-CONVERGENT on 2026-12-14 with `--disposition promote`, so every
finding it and round 1 confirmed is promoted to a unit of this build, specced, audited as a spec, built and closed
(`memory/guides/UNATTENDED-VERBS.md`, "Review rounds"). This unit is one of them, added by
`--rescope --act add` with the finding as its reason.

## The brief

### Goal

Spec one unit that closes round 1's MEDIUM and LOW findings of `memory/builds/dLinkedLibrary/reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md`: M1 (id 2), M2 (id 3), M3 (id 5) and L1
(id 1). They are batched into one unit by the promotion rule; split into two only if their write sets are disjoint and
you say so in section 8.

Write it against the run branch's head `3ebf5bc67`.

### Items

- **R1 — M1.** `reuse-probed` in `tools/unattended/unattended.sh` and `tools/codebase-map/house_index.py#render_slot`
  read one row and answer sha `-` oppositely. Put the grading behind one reader both call, and align the
  PROTOCOL template's `reuse-probed` row with it.
- **R2 — M2.** Retire the `reuse-lookups` row of `tools/memory-tree/record-kinds.toml` whose writer
  `reuse_lookup.py` no longer ships, re-render the HYGIENE table, and decide whether a writer-resolves check joins
  the `record-kinds` leg.
- **R3 — M3.** Re-declare the `adopt program selftest` row of `tools/run-gates/selftest-budgets.txt` from a reading,
  and decide whether a stale-row check joins the budget leg; a slow suite starts only on the owner's typed opt-in, so
  say how the reading is taken without one.
- **R4 — L1.** `tools/codebase-map/house_index.py` `--bench` validates each case's slug, short and repo when it reads
  them, and asserts containment before its `shutil.rmtree`; the gotchas class
  `tree-removal-path-from-an-unvalidated-input` gets its catalogue entry.
- Write the spec new, from `memory/TEMPLATE-SPEC.md`, as
  `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-116.md`, status `READY` once section 8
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

- `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-116.md` exists at rev-1, its finding closed by a
  mechanism, not by the instance alone.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-116` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this.
- Any spec but unit 116; a sibling it constrains is named in the return.
