**Serves:** journal TOOL-dLinkedLibrary-9
**Caused-by:** TOOL-dLinkedLibrary-9

# Revision brief — TOOL-dLinkedLibrary-9, rev-6 for the divergence its build pass returned

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-9.md` (rev-5) to rev-6 at the run branch's head `3998d5c99`, so the pass its builder already built and verified can commit as the spec says. The build pass of run `wf_b74b1be7-3a5` committed nothing and returned a DIVERGENCE: the pre-commit hook refused its commit, and four more places where spec and tree disagree. This is a narrow revision: every S-item, criterion and plant the pass built stays as written unless an item below moves it. The status stays `INPROGRESS`.

### Items

- **D1 — the dossier claim.** The hook's codebase-map coverage step (`test_every_inventory_key_is_claimed_or_baselined`) refuses a commit that adds a leg no feature dossier claims: it printed `UNCLAIMED {'gate-legs': ['record origin (stored origin against history)', 'record origin selftest']}`. Add `memory/map/features/memory-tree-hygiene.md` to section 4 Files touched, with both leg names appended to its `gate-legs` claim list, and state it in S4. The section 3 Edges bullet to TOOL-dLinkedLibrary-52 hands that claim off; take it back into this unit and move the mirror in unit 52's spec (its S33 and Edges), naming it in the return.
- **D2 — the rank function's name.** `python tools/lexicon/lexicon.py --suggest origin_rank --as py.function` refuses `origin` as a verb, and the verb-offender pin in `.lexicon.conf` must not move. The pass spells it `derive_origin_rank`. Restate S6, the Inventory, section 3 Edges and section 10 to `derive_origin_rank`, and move the mirrors in TOOL-dLinkedLibrary-2 and TOOL-dLinkedLibrary-37, which cite `origin_rank`, naming each in the return.
- **D3 — the legs' meta rows.** S4 leaves the check leg's chunk, and both legs' rows in `tools/run-gates/selftest-budgets.txt`, `tools/run-gates/ceiling-evidence.txt` and the generated `tools/govkit/subject-pins.tsv`, to TOOL-dLinkedLibrary-52 S33. `run-gates gov canary` and `govkit selftest`, both on section 7, red without them. Decide whether they stay with unit 52, whose landing precedes the bar at VERIFYING, or move into this unit; settle it as a new fork under the delegated mandate, and restate S4, section 7 and the Edges bullet to the pick. If they move in, add each file to Files touched.
- **D4 — what the pass verified.** Keep every observation the pass recorded valid: do not rename a plant, a flag, a leg, a function other than D2's, or a criterion's text.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List D1 to D3 and this brief in the section 9 rev-6 line, with each moved mirror.

### Acceptance

- Unit 9 is at rev-6; its section 9 rev-6 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-9` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. The builder re-applies its pass after this.
- Any spec but unit 9, save the Edges and S-item mirrors D1 and D2 move in units 52, 2 and 37, named in the return.
