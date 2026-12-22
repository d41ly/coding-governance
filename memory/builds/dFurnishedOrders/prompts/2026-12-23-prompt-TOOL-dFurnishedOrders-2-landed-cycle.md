# Landed cycle: what spec 2 leaves out of the framing cycle it batches

**Serves:** research TOOL-dFurnishedOrders-2
**Caused-by:** TOOL-dFurnishedOrders-9

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read spec 2 against the tree before opening the unit and found the rows below.

## The brief

### Goal

Correct `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-2.md` against what is landed in the code, five rows:

- `matrix`: S2 reads the role-by-step matrix by its own subprocess call of `loop_items.py matrix --role <dest> --json`. `tools/roles/roles_lib.py#read_item_matrix` is landed, runs that verb once per process, and answers None with a note where no loop kit resolves. S2 does not say what a batch does on that None.
- `garbled`: S2's sentence on the count reads "It refuses and a batch of more a batch of more units than". It means that a batch of more units than the agent limit refuses. `read_agent_limit` answers None where no policy kit does, and S2 does not say what a batch does then.
- `forged`: `tools/roles/handoff.py#read_framing` refuses a return whose framing field holds a line `tools/roles/roles_lib.py#check_authored_lines` refuses, because the field is placed unfenced in the hashed task. It reads the top-level fields only. Under S3 and S4 the framing sits in the entries of `tasks`, so as specified an entry's text reaches the destination unchecked. `read_framing` also refuses a return with no top-level `job` and `nostop`, which S3 asks a batch's writer to leave empty.
- `inputs`: S1 hands one work order per unit, and `--input` is one value per key for the whole render. S1 does not say how a unit's own `input:spec` reaches its block, or what happens to an `--input spec=` given beside several units.
- `cites`: S5 cites the catalogue row of `prompts.batch` by line, and the row has moved.

### Items

1. Check each row against the code at commit `c56889d64d` before you edit, with `git show c56889d64d:<path>`. Where the row is wrong, leave its text and return it under `refused` with the line that shows it.
2. For `forged`, state in S4 that every entry of `tasks` meets the same line check as a top-level field, before any destination is rendered, and that one failing entry refuses the split for every destination, as the join does. Extend AC4 and the `New arm:` line to observe it. State in S4 what `read_framing` requires of a batch's return in place of the top-level `job` and `nostop`.
3. For `matrix`, `garbled` and `inputs`, pick the behaviour by the build method's M3 rung order where the code or the goal does not decide it, and write the pick as a fork record in section 8. A bound that cannot be read must not read as no bound.
4. Read `render_for_work_order`, `render_framing_blocks` and the shape check of a `list` field in `check_return` at that commit, and correct any other claim of S1 to S5 they contradict. Cite by symbol, not by line.
5. Unit TOOL-dFurnishedOrders-29 S13, S16, S24 and S27 settle parts of this unit later, as the Edges say. Do not move their work here.
6. One rev bump and one revision-log line. The status word stays as it is, and so do criterion labels and numbers. Add no new criterion.
7. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
8. Edit the one spec file only, commit nothing and render no index: the main loop does both.
9. Unit TOOL-dFurnishedOrders-18 is building in this same tree, so an uncommitted file is not the landed state.
10. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected or returned under `refused`, no section of the spec still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for the spec.

### Gates

The spec-token check of the acceptance. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no other spec.

### Limitations

Items 5 to 10.
