# TOOL-aTetheredBrood-24 — acceptance ledger

**Serves:** journal TOOL-aTetheredBrood-24
**Caused-by:** TOOL-aTetheredBrood-24

No merge bar, no self-test suite, no selftest arm and no gate leg ran in this pass. Every observation
is a scratch probe on node a, 2026-11-27, from base `f1055f08`: the spec's `broken` script, copied
verbatim into the run's scratchpad and run with `python -B` from the repository root, its temporary
copies under the scratchpad and the live session's CLAUDE_* and PROCMON_* names scrubbed; and the
spec's two AC8 calls as written. The arm starts no process, so nothing was started or ended by a probe.
OWED AT THE CLOSE, by the main loop: the census selftest, the `leak shapes` leg, the two recall floor
legs, the codebase-map coverage of the new class record, and the `New arm:` line's RED-first.

**Evidences:** TOOL-aTetheredBrood-24
- AC1 — the spec's `broken none` — printed `leak_shapes from the copy` and eight `handoff` lines, each `ok`: `judged`, `kept-member` and `new-start` `ok: passed`; `nothing-new`, `empty-hand`, `owner-left-out` and `past-bound` `ok: expected KEPT, and read no member`; `judged-wrong` `ok: expected KEPT, and read 8 sleep.exe LEFTOVER (stub)`; exit 0.
- AC2 — the spec's `broken vacuous` — `empty-hand` read `RED: expected a red naming no member, and got a pass`, the other seven `ok`, exit 1; the cut stood once. The copy is the guard as it stood before this unit, so this is also AC1's red.
- AC3 — the spec's `broken greedy` — `kept-member` read `RED: expected a pass, and got expected KEPT, and read 8 sleep.exe LEFTOVER (stub)`, the other seven `ok`, exit 1.
- AC4 — the spec's `broken oracle` — `owner-left-out` read `RED: expected a red naming no member, and got a pass` and `new-start` read `RED:`, the other six `ok`, exit 1.
- AC5 — the spec's `broken pid-only` — `new-start` read `RED: expected a pass, and got expected KEPT, and read no member`, the other seven `ok`, exit 1.
- AC6 — the spec's `broken unbounded` — `past-bound` read `RED: expected a red naming no member, and got a pass`, the other seven `ok`, exit 1.
- AC7 — the spec's `broken bare` — `judged`, `judged-wrong` and `new-start` read `RED:`, the other five `ok`, exit 1; `broken lax` — `nothing-new` and `owner-left-out` read `RED:`, the other six `ok`, exit 1.
- AC8 — `gotchas.py --for-paths tools/process-monitor/leak_shapes.py` printed `vacuous-any-over-an-empty-input (universal)` naming `memory/gotchas/vacuous-any-over-an-empty-input.md`; `gotchas.py --check` exited 0 after `--write`, with a warn-only budget line, universal-gotchas 7 count over 6 (DERIVED, the check's own output).
- AC1 to AC7 — the main loop at the close, `cbcab7656` — the spec's `broken` call, extracted from the spec and equal to the builder's copy: `none` exit 0, every row ok; each cut exit 1, reds `vacuous` empty-hand, `greedy` kept-member, `oracle` owner-left-out and new-start, `pid-only` new-start, `unbounded` past-bound, `bare` judged, judged-wrong and new-start, `lax` nothing-new and owner-left-out.
- seen-red — `leak shapes (every leftover ends within its bound)` — red `cbcab7656` — green `cbcab7656` — `check_handoffs` over seven copies of `leak_shapes.py`, each with one guard of the re-take cut: every cut reds the rows the spec names, and the landed file reads every row ok
