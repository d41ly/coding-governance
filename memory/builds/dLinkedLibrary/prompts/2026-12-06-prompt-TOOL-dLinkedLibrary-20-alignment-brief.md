**Serves:** journal TOOL-dLinkedLibrary-20
**Caused-by:** TOOL-dLinkedLibrary-20

# Alignment brief — TOOL-dLinkedLibrary-20, aligned with the tree before its build pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-20.md` (rev-3) to rev-4 so its build pass
can build it as written against the tree at `2412059c1`. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as an
§8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — the members now exist.** TOOL-dLinkedLibrary-19 is CLOSED: `tools/playbook/record_extract.py#extract_feature`
  reads each dossier header under `memory/map/features/` as the member `feature.<stem>`, beside the `gov:feature`
  anchors, so the `feature` namespace holds one member per dossier plus the fixture anchor `feature.uploader`
  (unit 19's AC3). Re-state S2 to S4 and the acceptance criteria against those members as they now are, and say
  what the fixture's dossier-header plant reads through, now that a header becomes a member.
- **R2 — the row's `source` text.** The `feature` row of `tools/playbook/namespaces.toml` still reads "each
  feature-tag anchor of tracked code outside Markdown", which unit 19's second source makes untrue (its builder's
  return named it, outside unit 19's Files touched). S1 already edits that row: decide whether this unit corrects
  `source` beside `role`, and if so add it to S1 and Files touched.
- **R3 — the preconditions.** Re-verify that each precondition §2 names (the registry, `gov_tag.py`'s fixture, the
  `selects` class, the joins, unit selection, the site adapters, the bundle) has landed, by symbol; one that has
  not is a divergence to state, not to build around.
- Re-verify every other claim the spec makes about current code at `2412059c1` and cite it as `path#symbol`, or
  blob-pinned where no symbol fits; a claim that no longer holds is an R item of its own, named in §9.
- List the items and this brief in the §9 rev-4 line. Write no numeric fact without an id, a path#symbol, PINNED or
  DERIVED on its line, and cite every `file#symbol` by its full tracked path.

### Acceptance

- Unit 20 is at rev-4 with every item folded; its §9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-20` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 20.
