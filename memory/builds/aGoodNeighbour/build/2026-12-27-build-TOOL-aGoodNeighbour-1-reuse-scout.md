**Serves:** research TOOL-aGoodNeighbour-1
**Caused-by:** TOOL-aGoodNeighbour-1
**Answers:** memory/builds/aGoodNeighbour/prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-10-reuse-scout.md task-sha=849c9d983f00

# Reuse scout: the two lookups of TOOL-aGoodNeighbour-1, its return

The return of the gov-reuse-scout dispatched from
`memory/builds/aGoodNeighbour/prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-10-reuse-scout.md`, run
direct/a62072570de8a389c, shortened by the main loop. It ran after the build, when the close asked for it, so it grades the
seam the spec chose and chose none itself. The probe of the spec's section 10 was made by reading.

**outcome:** seam
**seam:** `tools/lib/resolve_kit_dir.py`
**Index:** ed39fad9

## Matches

- tools/lib/resolve_kit_dir.py — `resolve_memory_tree`, the memory-tree directory of any kit directory — already extended:
  `resolve_kit_dir(home, anchor, here)`, through the inline copy in `tools/playbook/policy_value.py`, with the other
  worktree's kit directory as `here`
- none fits `resolve_registry_kit`, the kit directory a registry is run by

## Near-misses

- `tools/policy/check_policy.py#load_tree_lib` takes a kit directory too, and it imports the module it finds. The design
  imports no other worktree's code.
- `tools/playbook/edge_grammar.py#resolve_memory_tree_kit` is tied to its own kit, and its module imports `tag_index`.
- `resolve_kit_dir("playbook", "tag_index.py", registry_dir)` gives the same answer in 23 of 23 worktrees that hold a
  registry. (PINNED, 2026-12-27) It goes by receipt or by the directory's name, so by reading, a renamed kit with no receipt
  row would refuse, and falling back to the running kit there would bring this unit's fault back.
- `tools/playbook/render_playbook.py#resolve_tree_engine_dir` agrees on the same worktrees. It checks for no kit and has no
  fallback for a fixture's registry.

## Findings

- The playbook kit now holds four named wrappers of the memory-tree lookup, in `core.py`, `edge_grammar.py`,
  `instruction_units.py` and `tag_index.py`. (PINNED, 2026-12-27) Only `resolve_memory_tree` takes a kit directory. This
  does not block the unit.
