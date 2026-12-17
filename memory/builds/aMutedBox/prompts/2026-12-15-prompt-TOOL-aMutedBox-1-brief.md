# Brief — aMutedBox: the gate-guard refuses a blocking wrap_up question

**Serves:** research TOOL-aMutedBox-1
**Caused-by:** TOOL-aMutedBox-1

## The prompt

> Build a fix so an unattended run cannot ask the owner a question through the desktop app's end-of-turn box.

## The brief

### Goal
A session holding a non-terminal unattended run's lease cannot ask the owner through
`mcp__ccd_turn__wrap_up` (a non-empty `ask`, or `blocked: true`), as it cannot through `AskUserQuestion`.

### Items
1. The guard refuses such a wrap_up through `checkAsk`'s session and lease logic, reused, not copied.
2. The tool joins the matcher in `.claude/settings.json` and in the kit fragment it is merged from.
3. One declared list, or a parity check, keeps the matcher and the guard from drifting.
4. A suite arm seen red before the change and green after.

### Acceptance
A wrap_up with `ask` under a held lease is refused; one with only `recap` passes; the arms are red
against the base guard; the parity arm reds when the lists differ.

### Gates
`gate-guard.test.sh` · `check-unattended.sh` · `adopt-unattended.test.sh` · memory hygiene · line length

### Non-goals
No change to the lease or liveness logic, the runlog classifier, or any other app tool.

### Limitations
Do not touch branch `branch/nifty-jennings-f8bf80`; do not merge or push main.

### Reuse
`checkAsk` in `tools/unattended/gate-guard.js`; the wiring arm of `check-unattended.sh` already
pins `.claude/settings.json` to the fragment's matcher.

## Drawn from the session

> A wrap_up with only `recap` stays allowed.
— agent, the parent session's task, 2026-12-15

## Owner confirmation

Asked: the parent session relayed the owner's ask for this fix as its own session.
Answer: "Build a fix so an unattended run cannot ask the owner a question through the desktop app's end-of-turn box."
