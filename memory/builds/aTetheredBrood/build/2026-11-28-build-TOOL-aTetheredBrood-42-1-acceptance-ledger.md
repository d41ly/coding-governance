# TOOL-aTetheredBrood-42 — acceptance ledger

**Serves:** journal TOOL-aTetheredBrood-42
**Caused-by:** TOOL-aTetheredBrood-42

No merge bar, no self-test suite, no selftest arm and no gate leg ran in this pass. Every observation
is a scratch probe on node a, 2026-11-28, from base `3ea48e9a`: the spec's `broken` script, copied
verbatim into the run's scratchpad and run with `python -B` from the repository root, with TMP, TEMP
and TMPDIR pointed at the scratchpad and the live session's CLAUDE_* and PROCMON_* names scrubbed. The
arm starts no process but `git init`, which ran in the foreground and ended; the scratch temp dir was
empty after each probe exited, so each owned root was removed.
OWED AT THE CLOSE, by the main loop: the `leak shapes (every leftover ends within its bound)` leg, the
`recall floor` and `recall floor arms` legs, and the `New arm:` line's RED-first.

**Evidences:** TOOL-aTetheredBrood-42
- AC1 — the spec's `broken none` — printed `leak_shapes from the copy` and `pool-tops	ok: two runs made leak.a7gx7664 and leak.whf7sbeq`, exit 0.
- AC2 — the spec's `broken fixed` — `pool-tops	RED: run 2 raised FileExistsError: [WinError 183] ...`, exit 1; `broken exist-ok` — `pool-tops	RED: run 2 made nothing, and not one directory of its own holding its template`, exit 1. Each cut stood once. The `fixed` copy is `run_pool` as it stood at base, so this is also AC1's red.
- AC3 — the spec's grep printed one line, inside `main`'s `if args.check or args.shape:` block, directly after the `check_handoffs` line.
- AC4 — `gen_map.py --write` then `gen_map.py --check` exited 0; `memory/map/generated/symbols.json` holds a `check_pool_tops` row. Only `symbols.json` changed.
- design — a probe calling `init_owned_tempdir()` twice in one process read the same temp dir both times, the nested branch the spec's design relies on for `main`'s later call.
- AC1, AC2 — the main loop at the close, `4f3946e27` — the spec's `broken` call: `none` exit 0, two runs making two `leak.*` tops; `fixed` exit 1 on `FileExistsError`; `exist-ok` exit 1, its second run making nothing.
- seen-red — `leak shapes (every leftover ends within its bound)` — red `4f3946e27` — green `4f3946e27` — `check_pool_tops` over the fixed-path copy and the `exist_ok` copy of `leak_shapes.py`: each reds
