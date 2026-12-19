# Brief — aMutedBox: the runlog counts a wrap_up question as an ask

**Serves:** research TOOL-aMutedBox-2
**Caused-by:** TOOL-aMutedBox-2

## The prompt

> build the tools/runlog/extract.py follow-up.

## The brief

### Goal
`tools/runlog/extract.py#derive_tool_class` classes a `mcp__ccd_turn__wrap_up` call that asks the
owner (a non-empty `ask`, or `blocked: true`) as `ask`, as it classes `AskUserQuestion`; a
recap-only wrap_up stays `other`.

### Items
1. The classifier returns `ask` for a wrap_up that asks, by the same rule TOOL-aMutedBox-1 gave the gate-guard.
2. Rows in `tools/runlog/fixtures/tool-classes.json` pin the ask, the blocked-only and the recap-only cases.

### Acceptance
The new fixture rows are red against the base classifier (the asking rows read `other`) and green after.

### Gates
`runlog selftest` (the kit's `selftest.py`) · line length · memory hygiene

### Non-goals
No change to the gate-guard, to the record's rendering, or to any other tool's class.

### Limitations
Do not merge or push main; do not touch branch `branch/nifty-jennings-f8bf80`.

### Reuse
`TOOL_CLASSES` and `derive_tool_class` in `tools/runlog/extract.py`; the fixture rows the selftest's AC10 arm already reads.

## Drawn from the session

> `tools/runlog/extract.py` still doesn't count a wrap_up with `ask` as a question in its run reports.
— agent, the TOOL-aMutedBox-1 close, 2026-12-15

## Owner confirmation

Asked: the TOOL-aMutedBox-1 close named the runlog classifier as a follow-up, not done here.
Answer: "build the tools/runlog/extract.py follow-up."
