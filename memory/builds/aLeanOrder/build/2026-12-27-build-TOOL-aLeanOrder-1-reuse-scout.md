**Serves:** research TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1
**Answers:** memory/builds/aLeanOrder/prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-4-reuse-scout.md task-sha=e023c7bafeea

# Reuse scout: the spec writer's order, its return

**outcome:** seam
**seam:** `tools/roles/handoff.py`
**Index:** b8985a24

## Matches
- tools/roles/handoff.py#render_handoff — place the three texts — extend the `opening` string for the opening paragraph; append `(slot, text, None)` tuples to `blocks` for the closing block and the call budget
- tools/roles/handoff.py#render_policy_blocks — a conditional authored block — nearest precedent: returns a list of `### <key>` blocks, empty when the condition fails, added in one `blocks +=` line
- tools/roles/handoff.py#AGENT_ROOT_LINES — where fixed order text lives — module constants beside RETURN_SCHEMA_LEAD, INCOMPLETE_LINE and UPSTREAM_CONTRACT
- tools/roles/handoff.py#FRAME_BLOCK_SLOTS — order of a new block — add its heading here; slot names are the closed lib.FRAME_SLOTS
- tools/roles/handoff.py#resolve_unit_spec — find the one unit's spec — reuse as is; returns a path, None, or raises on two
- tools/memory-tree/gen_build_index.py#FILL_MARKER — say what unfilled means — the `<fill:` slot opener; no predicate over it exists
- tools/roles/handoff.py#render_spec_drift — reach a memory-tree module from the roles kit — copy its lib.resolve_kit_dir plus guarded import, with a stated fallback
- tools/roles/render_agents.py#check_frame_cases — render the direct route and compare — extend; it runs `frame` and compares whole `## Task` sections through run_frame_routes
- tools/roles/adopt-roles.test.sh — block present for one role, absent for another — arm 53 is the pattern; arms 34 and 68 already render gov-spec-writer
- tools/check-spec-tokens.test.sh#check_run_verdicts — run the four spec checks and hold each verdict — reuse; its spec is hand-written, not a filled scaffold
- tools/memory-tree/gen_build_index.py#render_spec_skeleton — produce a real scaffold for a fixture — call it, or `gov_record.py new spec`, rather than typing a scaffold


## Evidence

The index was read whole after the direct searches. It took longer than the renderer waits, and it changed no match.

Q1, where the texts live and how a block is placed. The order's fixed texts are Python constants in tools/roles/handoff.py (AGENT_ROOT_LINES, RETURN_SCHEMA_LEAD, INCOMPLETE_LINE, UPSTREAM_CONTRACT). tools/roles/templates/work-order.template.md holds only headings and the slots role, practices, opening and reads. tools/roles/instructions.toml holds units for orientations, checklists and hook messages; an order gets units from there only through feature tags, and no reader supplies those yet (NO_FEATURES). tools/roles/agents/gov-spec-writer.agent.md is the agent file's static text, the same for every order, so it cannot carry a per-unit condition. render_handoff builds `opening` as a string and `blocks` as (slot, text, fences) tuples; lib.derive_frame sorts them stably by lib.FRAME_SLOTS: role, material, boundaries, population, upstream, contract, added, no-stop, return. The `return` slot is last, and with no --item nothing else uses it, so a closing block there ends the task. With an item, `### return` and `### witness` share that slot and append order decides. derive_block_extents takes `opening` as passed, so text added to that string stays measured.

Route. print_framed_spawn (`frame`) and --framed-by both call render_handoff, so one insertion serves both. render_for_work_order calls it too, with framed and framed_by unset and ranked=False: the prompt writer's copy of the spec writer's order would also carry the texts, followed by its own `### allowance` and `### return`. The spec must say whether that is wanted. For a batch, `unit` is None, so a test on `unit` excludes it.

Q2, an unfilled-scaffold helper. None found. Searched tools/ and skills/ for scaffold, skeleton, unfilled, placeholder, fill: and FILL_MARKER. Three near misses. handoff.py#check_placeholder grades one field value: its whole-value `<[^<>]*>` match does not read a file. check 12 of `check-memory-hygiene.sh` tests `<fill:`, `<FAMILY-slug-seq>` and YYYY-MM-DD, but inside an awk block that prints a finding. gen_build_index.py#cmd_new_spec counts FILL_MARKER only for its own message. So the predicate is new: resolve_unit_spec plus FILL_MARKER. The marker is already spelled in gen_build_index.py and in check 12; a literal in handoff.py is a third spelling. Check 12 skips fenced lines only, so a finished spec that writes the marker in backticks outside a fence both reds check 12 and would read as unfilled. This unit's own spec is exposed to that.

Q3, fixtures. Render and compare: yes. render_agents.py#check_frame_cases (arm 24) runs `frame` in process and requires its `## Task` section to equal the --framed-by render. Its destination is gov-builder and its spec.md is one plain line, so a gov-spec-writer case is new. It compares two routes with each other, not with a stored golden; I saw no stored golden order. adopt-roles.test.sh arm 53 checks a block present for one role and absent for another. Fill a scaffold and run the four checks: none found. The parts exist apart: check_run_verdicts runs `--run-checks` over a hand-written spec and holds all four verdicts; one arm of `check-memory-hygiene.test.sh` writes a scaffold with `new spec` and only compares it with a twin; another arm plants one `<fill:` slot and expects red; gen_build_index.py's render_spec_skeleton arms check headings and header.

Call budget. No per-order call-budget block or helper found in tools/roles, tools/policy, tools/runtime or tools/hooks/instructions.toml. The one precedent is prose in gov-prompt-writer.agent.md: `in at most twelve tool calls`.

Dossier. memory/map/features/roles.md names `handoff.py render` as the seam for any route handing an agent its prompt: extend via a new `reads` source, never a hand-written prompt. These texts are fixed and authored, so the policy-block path fits better than a `reads` key; the spec should say so.

Not done. No suite or gate was run; every fixture claim is from reading. The gotchas checklist was read only in part, for handoff.py and adopt-roles.test.sh. It lists consumer-armed-against-a-stub-of-its-producer and fixture-plants-a-state-no-writer-makes, both of which favour a fixture built by the real scaffold writer.

## What it establishes

- seam-render · seam · tools/roles/handoff.py#render_handoff: the opening paragraph extends the `opening` string, and the other two texts are authored tuples in `blocks`, built by a helper shaped like render_policy_blocks
- text-home · finding · fixed order texts are module constants in tools/roles/handoff.py; the template holds slots only, and instructions.toml reaches an order only through feature tags that nothing supplies
- closing-slot · interface · lib.FRAME_SLOTS ends in `return`, which is otherwise empty with no --item; a new heading needs its row in FRAME_BLOCK_SLOTS
- scaffold-predicate · finding · no helper answers whether a unit's spec is unfilled; the parts are resolve_unit_spec and gen_build_index.py#FILL_MARKER
- marker-spelling · finding · `<fill:` is already spelled in gen_build_index.py and check-memory-hygiene.sh check 12; a literal in handoff.py is a third, and an unfenced mention in a finished spec would read as unfilled
- nested-order · fork · render_for_work_order also calls render_handoff, so the prompt writer's copy of the order carries the texts unless the condition excludes it
- fixture-render · seam · tools/roles/render_agents.py#check_frame_cases with run_frame_routes already compares the direct route's whole task section; it needs a gov-spec-writer case over a scaffold
- fixture-four-checks · finding · no fixture fills a scaffold and runs the four checks; tools/check-spec-tokens.test.sh#check_run_verdicts runs them over a hand-written spec
