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

**The fix pass over round 1 of the closing review**, 2026-12-23, node a, by the same rules: every case below ran by
`--case` over a scratch world, every break stood in a scratch copy of `tools/`, and the worktree gave the green. Where
this section and one above it differ, this one is the later. Deviations 3, 4 and 5 hold the departures from the spec.

| Item | What the code does now | Its check |
|---|---|---|
| H1 | `session-stop-unreported` holds the slug and `exited <rc>`, no text of the verb | `stopped-refused`: the remote is a URL that cannot resolve, holding a marker word as its password; the verb printed the marker and `health.log` holds none |
| M2 | a scan that times out is a refusal naming the timeout; a raise scans its text once; a line `mail — posted` leaves `session-stopped` whatever the exit | `stopped-cleared`, two rows; `stopped-tick`, where the verb of `fxLim` dies after its post and push |
| M1 | a window of errors with no normal reply is read further back, to the reply or the file's start | `stopped-cleared`: one stop of four errors, 600 wake records behind each, one key at every step and `already open` at the last |
| M3 | the owner's transcript is dated an hour ahead, and the owner is asserted present when the first tick ends | `stopped-tick` |
| L3 | unchanged; the run `fxNone`, with no transcript, stands in the tick `stopped-refused` already ran | `stopped-refused`: one `not read` line on standard error, none on standard output, its `beat` row |
| L5 | `World.read_rows` raises where `--mail read` fails | every caller of it |
| `install-prefix` | `World.build_install` names each kit's copy by its resolved directory, and the runtime kit's by the fixture's own | `stopped-tick`, `stopped-dry` and `stopped-refused` ran their ticks from that copy |

- seen-red — `runtime owner fixtures` — red `89f7917d05` — green `89f7917d05` — H1, the verb's last line back in the event: `stopped-refused` red on the credential row, the marker in `health.log`
- seen-red — `runtime owner fixtures` — red `89f7917d05` — green `89f7917d05` — L3, `absent` taken out of the case pattern, in the same run: `stopped-refused` red on the `fxNone` row, the line printed by the verb on standard output
- seen-red — `runtime owner fixtures` — red `89f7917d05` — green `89f7917d05` — M1, the read held to its window: `stopped-cleared` red on the grown stop, two items for one stop
- seen-red — `runtime owner fixtures` — red `89f7917d05` — green `89f7917d05` — M2, in that same run, the second scan put back and the fixed token-shape sentence put back: `stopped-cleared` red on the scan-once row and on the timeout row
- seen-red — `runtime owner fixtures` — red `89f7917d05` — green `89f7917d05` — M2, the timeout left uncaught: `stopped-cleared` red, the case ended by `TimeoutExpired`
- seen-red — `runtime owner fixtures` — red `89f7917d05` — green `89f7917d05` — L5, `--mail read` made to exit 2: `stopped-dry` red, `--mail read project exited 2`
- seen-red — `runtime owner fixtures` — red `89f7917d05` — green `89f7917d05` — AC9 as it stands now, a push for every kind and above the `turn-end-only` test: `stopped-turn-end` red on the stop under `turn-end-only` and on the fork
- seen-red — `runtime owner fixtures` — red `89f7917d05` — green `89f7917d05` — M2, the exit read before the `mail — posted` line, as it stood: `stopped-tick` red on the row of the verb that dies after its post, `fxLim` logged as `session-stop-unreported`
- seen-red — `runtime owner fixtures` — red `89f7917d05` — green `89f7917d05` — M3, in that same run, the owner's transcript not dated ahead and the presence bound cut to one second: `stopped-tick` red on the presence row
- seen-red — `runtime owner fixtures` — red `89f7917d05` — green `89f7917d05` — M3, `PUSHED_WHILE_PRESENT` emptied with that bound at one second, so the tick outlasts it: `stopped-tick` red on the push rows of AC1 and AC2
- seen-red — `runtime owner fixtures` — red `89f7917d05` — green `89f7917d05` — AC3 over one build, in that same run, the key made the newest error's stamp: `stopped-tick` red on the second tick, which raises again

The presence bound of one second stands in for a tick slower than the shipped bound, so no run had to wait that long. The two
copies that staged a break of `stopped-tick` ran under a longer tick bound, and the first of them ran one tick, not three.

**Not built.** The arm of L3 for an install without `owner_items.py`: a kit resolves once for the whole install, so no
tick a case already runs can hold it, and it would add a whole tick. That branch prints through the same line as the one
now checked. Not staged: `World.build_install` with a kit directory of another name.

**The times against the ceiling.** The node was at full load throughout, with other sessions' work and two to five of
these cases at once:

- PINNED 2026-12-23: `stopped-tick` 1853 s, `stopped-cleared` 169 s, `stopped-dry` 239 s, `stopped-turn-end` 450 s, `stopped-refused` 379 s.
- PINNED 2026-12-23: their sum is 3090 s against the leg's 1200 s; the section above summed 1873 s at another load.
- PINNED 2026-12-23: `push-turn-end-only`, whose work is unchanged, took 334 s here and 186 s there.
- PINNED 2026-12-23: the first tick of `stopped-tick` ended about 870 s in, against its bound of 900 s; at five cases at once it outlasted that bound twice.

So the times do not show the saving, and the leg cannot hold its ceiling at this load. What was taken out: the second
tick of `stopped-tick` walks one build where it walked four, `stopped-cleared` posts one item where it posted three, and
`stopped-turn-end` raises one fork where it raised two. `stopped-refused` gained a second build and one verb call, and no
case gained a tick. The ceiling stays as it was, and is the close's to judge.

**Existing cases over the changed push path and mailbox read**, run by `--case` and green: `push-push-when-away`,
`push-turn-end-only`, `push-push-items-and-parks`, `push-token`, `notify-dependents`, `project-expired`,
`project-recipient`, `answer-no-tty`, `silence-remind-then-park`, `silence-apply-recommendation`, `question-no-policy`
and `core-only`. `owner-deadline` was red on two rows of AC13 at this load: its planted
deadline of 108 s (PINNED 2026-12-23) had passed before the decide that must come first. The same code in a scratch copy with that deadline
at 720 s (PINNED 2026-12-23) was green on every row, so the red is the load's.

**Owed.** As above, and the leg `install-prefix (shipped surface)`, whose two sites are gone.
