# Landed index: the house index specs 11 and 18 still call not landed

**Serves:** research TOOL-dFurnishedOrders-11
**Caused-by:** TOOL-dLinkedLibrary-2

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read spec 11 against the tree before opening the unit and found the rows below.

## The brief

### Goal

Correct each spec listed here where it contradicts what is landed in the code:

- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-11.md`, three rows. S4 renders `### house-index` as `not-installed: dLinkedLibrary's house index has not landed` under both `handed` and `pointer`, while unit TOOL-dLinkedLibrary-2 landed `tools/codebase-map/house_index.py`, whose bare run prints the index. The body of `tools/roles/agents/gov-reuse-scout.agent.md` tells the scout to run that program itself before any search, so a handed index would be produced twice. Section 4 and AC5 put the block first in `## Task`, and the slot blocks after the `reads` blocks, while `render_handoff` now composes its blocks in the order units TOOL-dFurnishedOrders-4 and TOOL-dFurnishedOrders-5 built.
- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-18.md`, one row. S3 and section 4 say the house index hands an order its feature tags, and name its absence as the reason none are there; the landed index may print none.

### Items

1. Check each row against the code at commit `e8a857f6c9` before you edit. Where the row is wrong, leave its text and return it under `refused` with the line that shows it.
2. For S4, give each value of `roles.orientation.house-index` its own observable result: `handed` the index itself, `pointer` the command that prints it, `off` no block. Keep `not-installed` for an install whose codebase-map kit holds no `house_index.py`, and for a run that refused or passed its bound, with the reason. Resolve and run the program as `tools/roles/handoff.py#read_reuse_slot` does.
3. A bare run over this repository printed 34624 bytes and took about 60 s on a busy node, past the 30 s of `CHECKER_BOUND_S`. State the bound this call takes and why, and what the scout does when the index is not in its order.
4. State what changes in the reuse scout's role text, so it reads a handed index and runs the program only where none was handed. A role text edit moves its budget and its rendered agent file, so bring Files touched, the inventory and the leg line level with it.
5. The index's own headings must not end or split a block of the work order. Say how the body is carried.
6. For the third row of spec 11, state each block's place as the composition at that commit gives it, and keep the property the clause asks for: the scout is handed the index first.
7. For spec 18, state what fills its feature tags at that commit, or that nothing does, and give the stand-in line a reason that is true. Change no decision its fork record took.
8. One rev bump and one revision-log line for each spec. The status word stays as it is, and so do criterion labels and numbers. Add no new criterion.
9. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
10. Edit the two listed spec files only, commit nothing and render no index: the main loop does both.
11. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected or returned under `refused`, no section of either spec still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for each spec edited.

### Gates

The spec-token check of the acceptance, over each spec edited. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no spec outside the two.

### Limitations

Items 9, 10 and 11.
