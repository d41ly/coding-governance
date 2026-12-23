# TOOL-aNarrowedTick-2 — acceptance ledger

**Serves:** log TOOL-aNarrowedTick-2
**Made-by:** owner
**Caused-by:** TOOL-aNarrowedTick-2
**Origin:** written

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation is the builder's
direct run of `python tools/runtime/owner_fixture.py --case <name>` on 2026-12-23, node a, each in a scratch world the
fixture made and removed. The tick ran from a copy of the kits in that world, over that world's clone, and never against
this repository. No real transcript was read: every record is synthetic.

**Evidences:** TOOL-aNarrowedTick-2
- AC1 — `stopped-tick` — the first tick, started with no session id, printed `session stop — fxOwn ·
  authentication_failed · since 2026-12-20T02:33:32Z` and the `beat` row and exited 0. One item, one push past an open
  owner session, one `session-stopped` health event; the marker word in none.
- AC2 — `fxLim` — one item, one push, one health event, the item's line ending `resets 2026-12-20T03:00:00Z`.
- AC3 — `already open` — printed twice by the second tick, whose counts are the first tick's; a reply and then a new
  error raised a second item.
- AC4 — `stopped-cleared` — a reply after the login error printed nothing, exit 0; the file without it raised one item.
- AC5 — `server_error` — a newest `server_error`, and a login error with `isSidechain: true`, printed nothing, exit 0; the
  twin of each raised one item, keyed by the stamp of the episode's first error.
- AC6 — `session stop — fxOwn · not read ·` — over 1 MiB of user records behind the error, and a path that does not exist, each printed its one line,
  exit 0, no item.
- AC7 — `skip · HELD` — `fxHeld` and `fxDone` kept their rows; the tick printed two `session stop —` lines, neither theirs.
- AC8 — `stopped-dry` — `would raise session-stopped (dry-run)`, then `resumed · attempt 1`; no item, no push, no health
  event and no `resume.fxOwn.*` file.
- AC9 — `stopped-turn-end` — posted and not pushed under `turn-end-only`; pushed under `push-when-away` with the owner
  present, where the `fork` beside it was not.
- AC10 — `stopped-refused` — exit 0, the `beat` row, `session stop — exited 2` once on standard error, one
  `session-stop-unreported` event.
- AC11 — `--build fxOwn` — no line opened `session stop —`.
- AC12 — `grep -c "session-stopped"` — 2 in `help/runtime.md`, 1 in `tools/runtime/README.md`, 5 in
  `tools/runtime/owner_items.py`, 4 in `tools/runtime/resume-tick.sh` (PINNED 2026-12-23). The help paragraph names
  `gov-resume-tick` and `point.notification-adapters` and what is missing without each.
- seen-red — `runtime owner fixtures` — red `80a69b9e41` — green `80a69b9e41` — the session id default taken out of the tick's call: `stopped-tick` red on AC1, AC2 and AC3, every post reading `no session id`
- seen-red — `runtime owner fixtures` — red `80a69b9e41` — green `80a69b9e41` — the key made the newest error's stamp: `stopped-tick` red on both AC3 rows, the second tick raising again
- seen-red — `runtime owner fixtures` — red `80a69b9e41` — green `80a69b9e41` — two breaks in one run, `PUSHED_WHILE_PRESENT` emptied and the call moved above the HELD row: `stopped-tick` red on AC1 and AC2, no push recorded, and on AC7, `fxHeld` and `fxDone` reported, whose two items also redden the second tick's row of AC3
- seen-red — `runtime owner fixtures` — red `80a69b9e41` — green `80a69b9e41` — a walk that takes any error in the window: `stopped-cleared` red on AC4 and on the sidechain row of AC5
- seen-red — `runtime owner fixtures` — red `80a69b9e41` — green `80a69b9e41` — the class test dropped: `stopped-cleared` red on AC5, a `server_error` raised
- seen-red — `runtime owner fixtures` — red `80a69b9e41` — green `80a69b9e41` — the `isSidechain` test dropped: `stopped-cleared` red on AC5
- seen-red — `runtime owner fixtures` — red `80a69b9e41` — green `80a69b9e41` — an empty window that prints nothing: `stopped-cleared` red on AC6
- seen-red — `runtime owner fixtures` — red `80a69b9e41` — green `80a69b9e41` — `STALE` taken out of the verdict test: `stopped-dry` red on AC8
- seen-red — `runtime owner fixtures` — red `80a69b9e41` — green `80a69b9e41` — `--dry-run` not passed on to the verb: `stopped-dry` red on both AC8 rows, an item posted
- seen-red — `runtime owner fixtures` — red `80a69b9e41` — green `80a69b9e41` — the kind test moved above the `turn-end-only` test: `stopped-turn-end` red on AC9
- seen-red — `runtime owner fixtures` — red `80a69b9e41` — green `80a69b9e41` — the verb's exit left unread: `stopped-refused` red on both report rows of AC10

Both SHAs of each line are the commit the uncommitted change stood on. Each break was staged in a copy of `tools/` under
the scratchpad, never in the worktree the spec names, so no other process could read a broken file; the unbroken worktree
gave the green.

**Seen at the reader alone.** Two breaks AC1 and AC2 name were staged in a python call of `read_session_stop` over the
case's own records, not through the whole tick: a 256 KiB (PINNED 2026-12-23) window read `not read` where the shipped one read the stop, and
`rate_limit` taken out of `STOP_ERRORS` read no stop. Not staged: a constant key, an unread reset,
and the report as a step the `--build` exit does not skip.

**The times against the ceiling.** Over the final code, wall time by `time`, each line PINNED 2026-12-23:

- PINNED 2026-12-23: `stopped-tick` 1037 s, `stopped-cleared` 161 s, `stopped-dry` 166 s, `stopped-turn-end` 232 s, `stopped-refused` 277 s.
- PINNED 2026-12-23: their sum is 1873 s against the 1200 s of the `runtime owner fixtures` leg, before its other cases.
- PINNED 2026-12-23: between runs `stopped-refused` took 67 to 277 s, `stopped-dry` 82 to 166 s, `stopped-cleared` 146 to 282 s, `stopped-turn-end` 232 to 341 s.
- PINNED 2026-12-23: the existing case `push-turn-end-only` took 186 s.
- PINNED 2026-12-23: one whole tick outlasted 600 s once, which failed that run, so its bound is 900 s.

The node was at full load with other sessions' work and two to four of these cases ran at once. So the sum does not
show what the leg takes on a quiet node, and it does show that the leg cannot hold its ceiling at this load. The
ceiling is the close's to judge, from the leg's own first run.

**Existing cases over the changed push rule and World.** `push-push-when-away`, `push-turn-end-only` and
`push-push-items-and-parks` were run by `--case` and held.

**Owed.** The held suite `tools/runtime/resume-tick.test.sh`, whose subject changed, and the legs
`runtime owner fixtures`, `runtime session-binding fixtures`, `runtime workspace fixtures`, `memory hygiene`, `docs`,
`python resolver (behaviour + inline parity + idiom ban)`, `commit-keys selftest`, `recall floor` and
`recall floor arms` did not run.
