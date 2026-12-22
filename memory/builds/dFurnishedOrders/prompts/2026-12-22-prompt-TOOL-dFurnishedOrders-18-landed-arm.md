# Landed arm: the feature selector spec 18 still plans to build

**Serves:** research TOOL-dFurnishedOrders-18
**Caused-by:** PLAY-dOrderedCharter-11

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read spec 18 against the tree before opening the unit and found the rows below.

## The brief

### Goal

Correct `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-18.md` where it contradicts what is landed in the code, six rows:

- `selects`: S1, the Edges and the re-citation in F2 say the `feature` row of `tools/playbook/namespaces.toml` reads `describes` and that TOOL-dLinkedLibrary-20 has yet to change it. The row reads `role = "selects"`.
- `arm`: S1 and the Inventory mint the `features` argument of `derive_load_set` and the `--feature` flag. Both are landed in `tools/playbook/load_sets.py`, with the `unarmed` report and with fixture plants for a registered and an unregistered row. What is not landed is the line S1 asks for per selected unit, `feature · <unit tag> · <text>`: the verb prints the tags of every part in one list, and a count per part.
- `reader`: S2 passes the role slot as `--reader <role>`. The verb takes a reader tag, `role.<slot>`; a bare slot selects nothing and reports an unregistered namespace.
- `slots`: S2, the Inventory and F3 add `instructions` to `ORDER_SLOTS` in `tools/roles/roles_lib.py`. It is there already.
- `boundaries`: section 4, "The blocks", calls `### allowance` the one block the `boundaries` slot holds. `FRAME_BLOCK_SLOTS` in `tools/roles/handoff.py` also puts `### bug-classes` and the launch blocks there.
- `order`: `FRAME_ORDER` in `tools/roles/render_agents.py` pins the headings of a rendered order, and a new `### instructions` block changes them. Files touched does not name that file.

### Items

1. Check each row against the code at commit `57accd137c` before you edit, with `git show 57accd137c:<path>`. Where the row is wrong, leave its text and return it under `refused` with the line that shows it.
2. For `arm`, restate S1, the Inventory, AC1's reading, the first `New arm:` line, section 5 and section 10 as what this unit still adds to the landed reader. Where the landed plants already observe a half of AC1, say so and keep the criterion's label.
3. For `reader`, give the exact call S2 makes, and say how S2 reads the feature units out of the verb's output when a unit is also selected by another part.
4. Read the callers S2, S4 and S5 name as they stand at that commit, `render_code_notes_slot`, `read_policy_setting` and `gov_tag.py bundle`, and correct a signature, a path or a cited line that no longer holds. Cite by symbol, not by line.
5. Change no decision a fork record took. F1 stands: nothing hands an order its feature tags, so both blocks still render `not-installed`.
6. One rev bump and one revision-log line. The status word stays as it is, and so do criterion labels and numbers. Add no new criterion.
7. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
8. Edit the one spec file only, commit nothing and render no index: the main loop does both.
9. Unit TOOL-dFurnishedOrders-20 is building in this same tree, so an uncommitted file is not the landed state.
10. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected or returned under `refused`, no section of the spec still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for the spec.

### Gates

The spec-token check of the acceptance. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, no reader that maps an order to its features, and no other spec.

### Limitations

Items 7 to 10.
