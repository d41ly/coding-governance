# Brief — TOOL-aTetheredBrood-18: the held suites' two reds at the close

**Serves:** research TOOL-aTetheredBrood-18
**Caused-by:** TOOL-aTetheredBrood-18

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D2 The catalogue is a permanent gate leg.

## The brief

### Goal
The close ran this build's held suites directly at `43085f262`, since the plain bar holds them and C6 forbids
`GATE_SELFTESTS=1`. Two of them stand red on this build's own code. Make both green, and change no behaviour that
ships.

### Items
1. `process-monitor adopter selftest`, row `test_clean_is_silent`, red in every environment it ran in. Its words
   with the session's keys scrubbed: `this session cannot be watched, it has no valid id or no git common dir`.
   With them: `no watcher for this session, so what it leaves behind is not cleaned up; started again`. The
   arm's fixture conf is a copy of this repository's own `.process-monitor.conf`, which declares
   `PROCMON_OWNER_MODE=reap`, so the hook's owner half (TOOL-aTetheredBrood-6) reads the live session and prints.
   The arm guards the census half's silence, TOOL-aReapedSpinner-5's seam. The hook's own rule is that a conf
   declaring no `PROCMON_OWNER_` key keeps the owner half silent outside SessionStart, so the fixture's copy
   drops those keys. The owner half's own silence stays the census selftest's to show, and the spec says so.
2. `leak shapes (every leftover ends within its bound)`, red at the close on shapes `nohup` and `bar-wall`, and
   earlier on `bar-stopped`. Each reads UNSURE `8a no reader's answer for its environment could be taken` when
   all 33 shapes run, and ok alone (`bar-stopped` twice). The leg judges a shape's verdict from one read, while
   the watcher it tests re-reads every tick. Re-read a verdict that is UNSURE for a blind read, a bounded number
   of times a tick apart and within the shape's own bound, before the shape is judged. A read that stays blind
   still reds, and a case row shows it, with a staged break whose re-read is taken out. The safety cases, the
   truth cases and the oracle are untouched.

### Acceptance
Each item has a criterion whose red case is its line above. Both suites read green over the whole tree on node a
at the unit's commit, run directly as the close runs them.

### Gates
The spec-format check; the two suites at the close.

### Non-goals
Any shipped behaviour, the hook and `owner.py` included; any other suite; the inherited `resolve_python` drift
rows, which read red at the base `3d6c1702` too.

### Limitations
C1 to C9 of the build's prompt. A figure with a unit carries the word PINNED or DERIVED on its line.

### Reuse
The hook's undeclared-keys rule; the watcher's own tick and grace from the template conf.
