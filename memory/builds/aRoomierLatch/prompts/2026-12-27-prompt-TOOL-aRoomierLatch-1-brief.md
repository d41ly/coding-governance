# Brief — aRoomierLatch: two record hooks get the time a loaded machine needs

**Serves:** research TOOL-aRoomierLatch-1
**Caused-by:** TOOL-aRoomierLatch-1

## The prompt

> A hook keeps blocking my prompts, this looks like a bug: BLOCKED by dispatch: pack intake failed (overran its budget of
> 5000 ms) · hook-failure closed

> Raise the limit

— the owner, 2026-12-27, the second after reading the cause and the fix below

## The brief

### Goal

Give the two record packs the time their sibling `scratch-guard-prompt` already has, and nothing else.

### Items

1. **TOOL-aRoomierLatch-1** — `budget-ms` 30000 in `tools/runtime/intake.fragment.json` (5000 now) and in
   `tools/hooks/annotations-read.fragment.json` (10000 now). `KEY_TIMEOUT_S` in `tools/runtime/intake.py` is a bound inside
   the first budget, 4 now: it rises to 25, and its comment names no figure of the budget. The packs' rendered copies in
   gov's own `.claude/` follow by their renderer, never by hand.

What was measured, node a, the processor fully loaded:

- The `intake` hook took 3739 ms, 3860 ms and 4991 ms in a scratch repository (PINNED 2026-12-27) on its shortest path, which
  finds no binding and writes nothing. A real prompt also spawns `request.py key -`.
- SDR's journal holds 26 overruns of `annotations-read` (PINNED 2026-12-27).

The dispatcher entry's own `timeout` is the sum of its packs' budgets and a margin, rendered by `tools/settings-merge.py`, so
it needs no edit.

### Acceptance

- Both fragments read 30000, and `KEY_TIMEOUT_S` in seconds is under the `intake` budget.
- One case of `intake.py fixture` reads the shipped fragment and fails where `KEY_TIMEOUT_S` does not fit under its
  `budget-ms`. It is RED with the budget put back to 5000 and the bound at 25.
- A render of the `intake` fragment beside `scratch-guard-prompt` gives the `UserPromptSubmit` entry a timeout of 70 s (DERIVED).
- Gov's own pack table and settings agree with the fragments.

### Gates

The pass legs after the commit, run by the main loop. No suite runs without the owner's typed opt-in.

### Non-goals

- No change to `runtime.hook-failure`, to a pack's `failure` or `class`, or to the dispatcher.
- No other pack's budget moves, and no work on how fast either hook runs.
