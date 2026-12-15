**Serves:** journal TOOL-dLinkedLibrary-2
**Caused-by:** TOOL-dLinkedLibrary-2

# Revision brief — TOOL-dLinkedLibrary-2, rev-6 for the divergence its first build pass returned

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-2.md` (rev-5) to rev-6 at the run branch's head `2897f7a46`, so its build pass can build it as written. The build pass of run `wf_24ffec33-b52` committed nothing and returned a DIVERGENCE: section 7's own legs refuse three paths the Files touched leaves out, and section 4 "Rollout" contradicts the pass's CLOSED flip. This is a narrow revision: every S-item, criterion and plant stays as written unless an item below moves it. The status stays `INPROGRESS`.

### Items

- **D1 — three paths the legs demand.** (a) S11's new `tools/workflows/reuse-bench.js` is a `workflow-scripts` key (`tools/codebase-map/map_extractors.py` globs `tools/workflows/*.js`), and the codebase-map coverage leg reds on a key no dossier claims: name the authored dossier under `memory/map/features/` that claims it and add it to Files touched. (b) S9 summarises the `reuse.delivery` row of `tools/policy/catalogue.toml`, and `help/reference/policy.md` is rendered from that catalogue by `tools/playbook/render_playbook.py#read_policy_reference_rows`, its check refusing a page that differs from a fresh render: add the page to Files touched with the command that re-renders it. (c) `memory/project/docs-undocumented.txt` holds the row `policy:reuse.delivery`, and `tools/govkit/docs_leg.py` reports it DRAINED the moment S12 or the re-rendered page anchors the key: add the file, and say in S9 or S12 that the row leaves in the same pass. Verify each against the tree at `2897f7a46` before you write it.
- **D2 — when the unit closes.** Section 4 "Rollout" says the unit closes only on S11's figures at the bar, while AC10 is a Workflow run of the main loop at the close and the pass flips the status to CLOSED. Settle it under the delegated mandate as a new fork: for example the pass closes the unit on AC1 to AC9 with AC10 owed to the close, a figure below M1c's bar there reopening it through a fix pass; or the pass leaves the status INPROGRESS and the close flips it. Restate "Rollout" and AC10 to match the pick.
- **D3 — stale claims.** S5's "1536-byte ceiling" cites `tools/roles/check_roles.py`, which holds no 1536: the ceiling is each role's front-matter `budget`, read by `tools/roles/roles_lib.py#read_role_budget`, and `tools/roles/agents/gov-reuse-scout.agent.md` declares one (DERIVED by run `wf_24ffec33-b52`); restate S5 and AC4 against it, or keep 1536 as a stricter bound the spec owns and says so. The front-matter key is `return:`, not `returns:`. Re-cite every `file:line` the spec carries (`tools/roles/handoff.py`, `tools/codebase-map/gen_map.py`, `tools/codebase-map/map_lib.py`, `tools/memory-tree/tree_lib.py`, `tools/policy/catalogue.toml`) as `path#symbol`.
- Keep every S-item, plant and criterion the pass confirmed: each symbol the spec cites exists at `2897f7a46`, M1c's `render_house_index`, `build_tree` and sketch-scout steps among them (DERIVED by run `wf_24ffec33-b52`).
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List D1, D2, D3 and this brief in the section 9 rev-6 line, with any Edges mirror moved; TOOL-dLinkedLibrary-3 (rev-6) consumes this unit's names, so rename none.

### Acceptance

- Unit 2 is at rev-6; its section 9 rev-6 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-2` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. The builder runs again after this.
- Any spec but unit 2, save an Edges mirror the revision moves, named in the return.
