# Built hook: what units 3, 22 and 23 left that specs 10 and 32 still state otherwise

**Serves:** research TOOL-dFurnishedOrders-32
**Caused-by:** TOOL-dFurnishedOrders-23

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. Two spec writers named the rows below in their returns, as mismatches outside the spec each was handed.

## The brief

### Goal

Correct each spec listed here where it contradicts what a built unit left in the code:

- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-10.md`, three rows. S2 has `load_agent_transcript` start a runlog subprocess for the key `calls`, while unit TOOL-dFurnishedOrders-3 keeps that function free of one, since the stop hook reads through it. Section 4 says a missing row means not measured, while an unread transcript fills `notices` with an empty list, which would count as zero. AC5's fixture has to set `notices.record`, whose default is `none`.
- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-32.md`, two rows. It places the subject comparison in `checkAnsweredCall`, while unit TOOL-dFurnishedOrders-23 built it in `deriveAnswer`, which that function calls. It says AC1 and AC2 of that unit name `gov-spec-reviewer` and `gov-diff-reviewer`, while the two roles were merged into `gov-reviewer` before that unit built, and its suite draws its roles from the rendered index.

### Items

1. Check each row against the code at commit `b6ef09dbfb` before you edit. Where the row is wrong, leave its text and return it under `refused` with the line that shows it.
2. For the first row of unit 10, follow the shape unit 3 gave `notices`, where the function answers the key and its caller fills it, unless the code shows a reason against it. Bring S2, its fork record's reading of S2, the inventory, the criteria and the estimate in line with each other.
3. For the second row of unit 10, state how a reader tells an unread transcript from one that was read and held none, and give the criterion that covers that row a red-when for it. Add no new criterion.
4. For unit 32, say what the merged role changes for its own items: which branch of its merged and unmerged cases is live, and which text describes roles that no longer exist.
5. One rev bump and one revision-log line for each spec. The status word stays as it is, and so do criterion labels and numbers.
6. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
7. Edit the two listed spec files only, commit nothing and render no index: the main loop does both.
8. Unit TOOL-dFurnishedOrders-9 is building in this same tree, so its uncommitted files are not the state to check: read code with `git show b6ef09dbfb:<path>`.
9. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected or returned under `refused`, no section of either spec still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for each spec edited.

### Gates

The spec-token check of the acceptance, over each spec edited. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no spec outside the two.

### Limitations

Items 7, 8 and 9.
