# TOOL-dWellOiledMachine-9 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-9
**Caused-by:** TOOL-dWellOiledMachine-9

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py`, `lexicon OK`, P1 offenders unchanged at 1465, with `slots.py` and
`supervise.py` staged; `--suggest` OK for every new function name). The criteria were observed on 2026-12-14 at
base `09f870ca5` with this pass's change applied, from the worktree root.

Folded by M3, no design change:
- S5's "its stage's declared `cap`": the stage is read as TOOL-dWellOiledMachine-43 §8 F3 and S2 pick, the
  largest `cap` `handoff.py stage-rows` prints for the script the position item names, over its `workflow`
  where it names one, a stage with no `cap` counted as one agent; an item naming no script reserves 1. The
  position engine names no script today, so every act the supervisor launches reserves 1, the headless form.
- The act id is minted after the reservation, so the slots are claimed as `act:pending` and
  `set_reservation_act` writes `act:<act>` and the session's pid into them once the session starts (S5's pid
  write); a refused or raised launch releases them.
- `act-launch` also carries the item's `script` and `workflow` where it names them, so an adopted act's
  relaunch reserves the same size; F3's `slots=` and `res=` are as resolved.
- The restarted supervisor calls `set_adopted_slots` for each `--adopt` act too, which beats the slots the
  reconcile rebuilt and returns their reservation id, the one it beats and releases.
- AC1 gains one check, a lowered limit (slots above it, six in flight, `slot.4` free by index) where the count
  alone refuses one more: S3's index range also bounds the limit, so the staged break "the count check
  removed" reds only on that check. AC6 gains S7's release of a killed candidate's slot.
- `tools/runtime/kit.toml` needed no change: its `**` include ships `slots.py`, and no leg is added.

**Evidences:** TOOL-dWellOiledMachine-9
- AC1 — `python tools/runtime/slots.py --fixture` printed seven `ok` lines and `slots: PASS — 0 failed`, about
  5 s (PINNED 2026-12-14). Under `--plant reserve` the first two reservations returned ids, `slots.py status`
  printed `slots — 6 in flight · 6 reserved · limit 6`, the third raised `SlotsShort` naming `limit 6` with six
  directories, and the lowered-limit reserve raised `SlotsShort` too.
- AC2 — under `--plant race`, `add_reservation` raised `SlotsShort` with `slot.5` and `slot.6` planted
  mid-reserve, and the ledger read `slot.1 slot.2 slot.5 slot.6`, nothing of its own left.
- AC3 — under `--plant nonce-swap`, `remove_reservation` removed 0 with the `nonce` rewritten between its reads,
  the slot surviving, and 1 with the `nonce` unchanged.
- AC4 — under `--plant stale`, `slots.py reap` printed `slots — reaped 1`: the slot whose `heartbeat` was older
  than its `ttl` gone, `slot.2`, fresh, kept.
- AC5 — `python tools/runtime/supervise.py --fixture --plant slots-short` printed three `ok` lines: the beat
  printed `slots — fx · short · 0 in flight · 0 reserved · need 3 · limit 2` and the stub logged no launch; at
  `cap` 2 two slots owned by the act and `act-launch` carrying `slots=2` and its `res`; after the exit,
  `slots — 0 in flight · 0 reserved · limit 2`. About 10 s (PINNED 2026-12-14).
- AC6 — `python supervise.py --fixture --plant slots-adopt`, run as `python tools/runtime/supervise.py --fixture
  --plant slots-adopt`, printed three `ok` lines over an act of `cap` 2: two slots owned by the act, none after
  their removal, `adopted 1 · killed 0` and exactly two owned by the act after
  the tick and the restarted supervisor's start; then a killed older-epoch candidate's slot released and the
  act's two kept. About 24 s (PINNED 2026-12-14).
- AC7 — `grep -n "runtime.agents-in-flight\|slots —" runtime.md`, run in `help/`, printed lines 877, 887, 895
  and 906: the key's paragraph heading, the short line, the over-limit line and the status line.
- The plants `one-act`, `relaunch-fresh`, `relaunch-resume`, `takeover`, `kill-restart`, `void-exit`,
  `shared-row`, `limit` and `start` each printed only `ok` lines over the changed supervisor and tick.

Owed to the main loop at the close:
- both `New arm:` lines' RED-first observations: `slots.py`'s plants against `add_reservation` with the count
  check removed (the AC1 lowered-limit check reds), `remove_reservation` with the second nonce read removed,
  and `remove_stale_slots` ignoring `ttl`; `supervise.py`'s `slots-short` and `slots-adopt` against a
  supervisor that launches without reserving and adopts without rebuilding.
- the legs §7 names at the bar: `policy fixtures`, `lexicon naming predicates`, `memory hygiene`,
  `runtime selftest` and `runtime points registry`, and `codebase-map coverage + freshness` over the map render.
