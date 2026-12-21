# TOOL-dWellOiledMachine-70 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-70
**Caused-by:** TOOL-dWellOiledMachine-70

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --suggest <name> --as py.function`, OK for every function the pass mints). The
criteria were observed on 2026-12-14 (PINNED 2026-12-14) at base `03c15b1df` with this pass's change applied, from
the worktree root. `python tools/runtime/slots.py --fixture` printed `slots: PASS — 0 failed` over 12 checks, the
four plants of unit 9 among them (PINNED 2026-12-14).

Folded by M3, no design change:

- The graveyard entry's name is `slot.<k>.<pid>-<hex>`: S1's reaper nonce carries the reaper's pid, which S3
  needs to tell whether that reaper still runs; its liveness is `act.check_alive`, imported only where an entry
  waits.
- S2's "first free index up to `slot.<limit>`, then the first free index above it" is the first free index
  counted from 1, so the restore reads no limit.
- Every rename takes its target only where it is absent: on Windows by the rename itself, on POSIX by an
  exclusive `mkdir` the rename then replaces; S5's link back is a hard link, absent-only on both.
- S5's judgement reads the holder record before the file's age, so a lock taken between the two reads is
  judged fresh.
- `slots.py status` prints `graveyard · <n>` only where an entry waits, so the status of an empty graveyard reads
  as before.
- AC5's two writers are two threads of one process, and the plant holds writer b between its judgement and its
  break until writer a has taken the lock, so the interleaving AC5 names happens every round.

**Evidences:** TOOL-dWellOiledMachine-70
- AC1 — `--plant reaper-race`: two `remove_stale_slots` threads, each held at a barrier after its judgement, against one <!-- PINNED 2026-12-14 -->
  stale slot, twenty times: every round's reaps read `[0, 1]`, no error, no slot and no graveyard entry left.
- AC2 — `--plant successor-restore`: a successor's claim made in the judgement was found in the graveyard and renamed
  back to `slot.1` with its `nonce` and `res-successor`, and `slots.py status` printed `slots — 1 in flight`;
  with `slot.1` claimed again before the restore, it went to `slot.2` and status printed `slots — 2 in flight`.
- AC3 — `--plant graveyard-sweep`: `status` printed `graveyard · 2`; the next `remove_stale_slots` deleted the
  entry of an exited pid and kept our own pid's entry and the live `slot.1`.
- AC4 — run in `tools/runtime/`, `grep -n "SLOT_REAP_WINDOW" slots.py` printed line 43, the docstring's statement, <!-- PINNED 2026-12-14 -->
  which names `TOOL-dWellOiledMachine-70` and `finding 38`; `grep -c "survives" slots.py` printed 0.
- AC5 — `python tools/runtime/session_binding.py --fixture --plant stale-break-race` printed
  `20 of 20 kept both writes, the live lock unbroken · held`. <!-- PINNED 2026-12-14 -->

Also observed: `python tools/runtime/inflight.py --fixture` printed `inflight: PASS — 0 failed`, its three
`remove_guarded` calls unchanged; `session_binding.py --fixture --plant race` printed 20 of 20 kept both writes. <!-- PINNED 2026-12-14 -->
A probe with unit 9's `remove_guarded` and no sweep swapped in printed FAIL for `reaper-race` (`[1, 1]`), for
`successor-restore`'s second case and for `graveyard-sweep`; a probe with unit 12's `hold_lock` swapped in printed
`0 of 20 kept both writes` for `stale-break-race`. AC2's first case reads green against unit 9's code, whose second <!-- PINNED 2026-12-14 -->
`nonce` read catches a swap made in the judgement. A probe of `hold_lock` took a planted stale lock, refused a
fresh one, and `remove_stale_lock` linked back a changed holder and deleted the one judged.

Owed to the main loop at the close: §7's legs at the bar, and the RED-first observation of the two `New arm:`
lines, `tools/runtime/slots.py` (`reaper-race`, `successor-restore`, `graveyard-sweep`) and
`tools/runtime/session_binding.py` (`stale-break-race`). `help/runtime.md`'s ledger section names the window and
the `graveyard · <n>` line in a commit after the pass's, since the `--dispatch` declaring it returned only after
the pass's commit.

Fix pass (leg: encoding posture): `run_plant_graveyard_sweep`'s `subprocess.run` names `encoding="utf-8"`, the one
text-mode IO call in `slots.py` that named none; at base `a2ffd6b0e`, `slots.py --fixture` printed
`slots: PASS — 0 failed` over 12 checks and `inflight.py --fixture` printed `inflight: PASS — 0 failed` over 20 (PINNED 2026-12-14).
