# Brief — dBridgedDrive: a path spelled relative to a repository answers when the two sit on different drives

**Serves:** research TOOL-dBridgedDrive-1
**Caused-by:** TOOL-dBridgedDrive-1

## The prompt

> In coding-governance, run `/session-kickoff`, then carry one small build that stops `tools/playbook/tag_index.py` crashing when the registry and the repository root sit on different Windows drives.
>
> The defect: `derive_context` (around lines 959-960) calls `os.path.relpath` twice with no guard. On Windows `relpath` raises `ValueError: path is on mount 'C:', start on mount 'D:'` when the two paths are on different drives.
>
> How to see it: on node d the repository is on `C:` and the temp folder is on `D:`. From a worktree on `C:`, `python tools/runtime/spend.py --fixture` fails 4 cases with that error; from a clone on `D:` the same commit passes all 7.
>
> Work: reproduce it first, find out whether other `os.path.relpath` calls under `tools/` can meet two drives (grep them, and check how existing guarded callers handle it so the fix reuses that form), decide what the fields should hold when no relative path exists, and fix the class rather than the one line. The spec goes through `gov-spec-writer` and the code through `gov-builder`, per `AGENTS.md`.
>
> Done means: `python tools/runtime/spend.py --fixture` passes from a `C:` worktree with the temp folder on `D:`, a check covers the cross-drive case and has been seen red, and the full bar is green. Do not run the suites under `tools/unattended/`; run other slow held suites only on the owner's typed `slow suites:` line. Merging to main and pushing each wait for the owner's explicit ask.

## The brief

### Goal
Every `os.path.relpath` call under `tools/` that can meet two Windows drives answers instead of raising, through one shared derivation, and a check refuses the next bare one.

### Items
1. `tools/playbook/tag_index.py#derive_context` answers where the registry and the root sit on different drives, its `kit` and `registry` fields holding the absolute path.
2. One block in `tools/lib/`, carried inline by each kit that needs it, derives a path relative to a root: the relative path, or the absolute one where none exists.
3. Every other caller that can meet two drives takes the block, and each unguarded caller has a recorded verdict.
4. `tools/lib/resolve-python.test.sh` holds the block's copies to one text, runs it over a table with two drives in it, and plants a bare call the ban must red.
5. The ban over the tree is a leg of its own with `subject = "repo"`, declared as the leg `portability (the interpreter floor, run for real)` is, so every bar runs it. The suite of item 4 is a held leg, `subject = "kit"`, and no ordinary bar runs it.

### Acceptance
Item 1: from a `C:` worktree with the temp folder on `D:`, `python tools/runtime/spend.py --fixture` prints no mount error; at the base four cases print it. Item 2: the table's two-drive row reads the absolute path, and is red with the guard taken out. Item 3: each changed caller answers under a `relpath` that raises. Item 4: a planted bare call reds the ban naming its file and line, and the tree is clean without it. Item 5: the new leg runs green on the bar, and reds on a bare call planted in a tracked file.

### Gates
The full bar, with the new leg on it. The leg `python resolver (behaviour + inline parity + idiom ban)` is held, so its new arms are run from the suite's own lines and the suite's run is named owed.

### Non-goals
The callers that already answer across drives, unless the block replaces one with no change of answer; `posixpath.relpath`; the cap case of `spend.py --fixture`, which `dWaggedTail` fixes; `tools/unattended/`; the region census's own site in that held suite, red before this build; landing on main.

### Limitations
- The kits ship separately, so no kit imports `tools/lib/`: the block is carried inline.
- An answer that is absolute, or opens with `..`, names no tracked path; a caller that tests for `..` alone must read the absolute form as outside too.
- No suite under `tools/unattended/` runs, and no held suite runs without the owner's typed `slow suites:`. Units run no gate.
- The check must be seen red on a node with one drive too, so its arms use a `relpath` that raises, beside any arm that uses a real second drive letter.
- A unit that grows a shell file widens its `shell-role` row in the same commit, through `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit <id>`.

### Reuse
`tools/lib/legacy_ledger.py#derive_seed_prefix`, `tools/memory-tree/ratchet.py#render_seed_command` and `tools/memory-tree/annotations.py#check_ledger_rows` answer the absolute path across drives; `tools/run-gates/py_reads.py#derive_rel` and `tools/memory-tree/gen_build_index.py#resolve_render_inputs` answer None. The absolute path is the commonest form for a printed or joined path. `tools/lib/resolve_prefix_token.py` is the shape of a carried block, and `tools/lib/resolve-python.test.sh` holds the parity rows and the bans it needs. The recall query named TOOL-aTrimmedHook-7, TOOL-dWitnessedBar-63 and TOOL-aRepatriatedFork-47.

## Drawn from the session

> At 0561beeb0b, from this `C:` worktree with `TEMP=D:\tmp`, `spend.py --fixture` fails 4 of 7 cases, each printing `path is on mount 'C:', start on mount 'D:'`. With `relpath` patched to answer the absolute path across drives, 6 of 7 pass, the seventh being the cap case, and every patched call was `derive_context`'s.
— agent, this session, 2026-12-25

> An AST scan of `os.path.relpath` over the tracked Python outside `memory/` finds 20 guarded calls and 38 unguarded ones. Read by hand, these take their two paths from separate sources, so can meet two drives: `tools/lib/region.py#scan_census`, `tools/loop/stage_coverage.py#read_stage_parts`, `tools/memory-tree/annotations.py#read_command_paths`, `tools/memory-tree/convert_registry.py#main`, `tools/playbook/positional.py#read_list_registration`, `tools/playbook/render_playbook.py#read_message_sections`, `tools/roles/handoff.py#print_agent_lines`, the calls of `tools/roles/render_agents.py`, `tools/run-gates/leg_factory.py#run_conform_adopter`, `tools/run-gates/measure_legs.py#derive_kit_rel`, `tools/run-gates/pass_legs.py#derive_scope_root`, `tools/run-gates/product_tests.py#derive_tool_rel` and `tools/runtime/next.py#run_check_commands`; and one shell heredoc, `tools/drift-audit/adopt-drift-audit.sh`. These share a root by construction: `check-slow-suites.py`, `branch_reconcile.py` behind `check_under`, `door_fixture.py`, `row_grammar.py`, `edge_grammar.py`, `gov_tag.py`, `tether.py`, `regen.py`, `lifecycle.py`, `record_kinds.py` and the forwarder blocks of `gen_build_index.py`. The lists are a first reading, and the spec re-derives each verdict.
— agent, this session, 2026-12-25

## Owner confirmation

Asked: none in this session; the work was handed over by the session that started it, with the spec and the build ordered in the prompt.
Answer: the prompt's own order, "carry one small build", with "The spec goes through `gov-spec-writer` and the code through `gov-builder`", relayed 2026-12-25. No spec audit was declared.
