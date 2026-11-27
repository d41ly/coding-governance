# TOOL-aTetheredBrood-23 — acceptance ledger

**Serves:** journal TOOL-aTetheredBrood-23
**Caused-by:** TOOL-aTetheredBrood-23

No merge bar, no self-test suite, no selftest arm and no gate leg ran in this pass. Every observation
is a scratch probe on node a, 2026-11-27, from base `6208d7bc`: the spec's `broken` script, copied
verbatim into the run's scratchpad and run with `python -B` from the repository root, its temporary
copies under the scratchpad and the live session's CLAUDE_* and PROCMON_* names scrubbed; and the
spec's two AC4 greps as written. The arm starts no process, so nothing was started or ended by a probe.
OWED AT THE CLOSE, by the main loop: AC5's three load runs, the `leak shapes` leg and the census
selftest, the two recall floor legs, and the `New arm:` line's RED-first.

**Evidences:** TOOL-aTetheredBrood-23
- AC1 — the spec's `broken none` — printed `leak_shapes from the copy`, `handoff judged ok: passed`, `handoff nothing-new ok: expected KEPT, and read no member` and `handoff judged-wrong ok: expected KEPT, and read 8 sleep.exe LEFTOVER (stub)`, exit 0.
- AC2 — the spec's `broken bare` — `judged` and `judged-wrong` each read `RED:` and hold `and read no member`, `nothing-new` read `ok`, exit 1; the cut stood once.
- AC3 — the spec's `broken lax` — `nothing-new` read `RED: expected a red naming no member, and got a pass`, the other two rows `ok`, exit 1; the cut stood once.
- AC4 — the spec's greps — the call printed one line inside `main`, one past the line the `check_rereads` grep printed; the definition was not printed.
- AC5 — owed to the main loop — the load wrapper of TOOL-aTetheredBrood-21's AC7, three runs.
- AC1, AC2, AC3 — the main loop at the close, `737505923` — the spec's `broken` call, extracted from the spec and equal to the builder's copy: `none` exit 0 with three rows ok; `bare` exit 1 with `judged` and `judged-wrong` RED; `lax` exit 1 with `nothing-new` RED.
- seen-red — `leak shapes (every leftover ends within its bound)` — red `737505923` — green `737505923` — `check_handoffs` over a copy of `leak_shapes.py` without the re-take reds `judged` and `judged-wrong`; over one that returns when nothing is new it reds `nothing-new`
- AC5 — the main loop at the close, `569b10e18`, after the reconcile of origin/main — TOOL-aTetheredBrood-21's AC7 load wrapper: three runs, each exit 0, in 110, 123 and 104 s (PINNED, this run).
