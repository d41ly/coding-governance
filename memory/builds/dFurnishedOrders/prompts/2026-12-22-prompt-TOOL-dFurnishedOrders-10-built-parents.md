# Built parents: five unbuilt specs that still describe a parent unit as it was planned

**Serves:** research TOOL-dFurnishedOrders-10
**Caused-by:** TOOL-dFurnishedOrders-47

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. Each row below was noted by the main loop while the parent unit closed, and none has been re-checked since.

## The brief

### Goal

Correct each spec listed here where it describes a parent unit otherwise than the parent was built:

- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-10.md`: S4 reads the `notices` key of `load_agent_transcript` beside its call's own pairs. The key was seen to be None until `print_agent_lines` fills it, and the filled value to hold the call's pairs already, so a sum counts them twice.
- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-29.md`: the consumes-from edge on TOOL-dFurnishedOrders-19 calls `establishes` an arm. Deviation 696 of that unit replaced the arm, and S30 of this spec already says so.
- `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-41.md`: S7 scopes the flat-entry rule of id 15 as work of this unit. Deviation 687 of TOOL-dFurnishedOrders-40 records it as built there.
- `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-42.md`: S12 says AC2 of TOOL-dFurnishedOrders-31 greps `establishes:list`. After that unit's fold it does not.
- `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-52.md`: AC1 pins the budget input `t` that S3 of TOOL-dFurnishedOrders-47 set, and that unit's fold moved the value. The totals and receipt matching of S8, S9 and S23 were seen to be in that unit's arm already, while `read_emit_problems` and `check_receipt_reached` were not.

### Items

1. Check each row against the code and the parent's spec at commit `806c87f73c` before you edit. Where the row is wrong, leave the spec and return it under `refused` with the line that shows it.
2. Where a parent already built what an item asks, keep the item and its id, and say what the pass finds present and what it still owes, the way S30 of the spec for unit 29 does. Carry the change into every section of the same spec that repeats the claim, the criteria and the `New arm:` lines included, and leave criterion labels and numbers as they are.
3. A corrected figure names the source it was read from. For the spec of unit 52, work out whether AC1's floor can still fail once `t` is corrected, and say in the summary what you did about it.
4. One rev bump and one revision-log line for each spec. The status word stays as it is.
5. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
6. Edit the five listed spec files only, commit nothing and render no index: the main loop does both.
7. Unit TOOL-dFurnishedOrders-23 is building in this same tree, so its uncommitted files are not the state to check: read code with `git show 806c87f73c:<path>`.
8. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Each of the five specs is corrected or returned under `refused`, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for each one edited.

### Gates

The spec-token check of the acceptance, over each spec edited. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no spec outside the five.

### Limitations

Items 6, 7 and 8.
