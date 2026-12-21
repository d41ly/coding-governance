# TOOL-dWellOiledMachine-1012 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1012

No merge bar and no self-test suite ran in this pass, and no command carrying a `--selftest` flag. The rest was
observed on 2026-12-20 over base `798a48799` with this pass's change applied, on node a.

**Evidences:** TOOL-dWellOiledMachine-1012
**Caused-by:** TOOL-dWellOiledMachine-1012
- AC1 — `beat.py fixture --case members` exited 0 and printed an `ok` line for the one-line list over the four planted
  leases. One run took 33 s (PINNED 2026-12-20).
- AC2 — the same run printed an `ok` line for each of the four other answers: claims off, `host` refused by name, the
  moved remote's `the remote did not answer`, and `beat — no live node beat`.
- AC3 — under `--plant count-stale` the case exited 1 with one `beat: FAIL · members` line, its output holding a second
  line for the stale tag `b`.
- AC4 — `pick.py fixture --case offer` exited 0 and printed `PASS offer`: `released · offer b` on the offered unit, and
  `offer -` on all four `fresh` lines. One run took 68 s (PINNED 2026-12-20).
- AC5 — under `--plant no-offer` the case exited 1 and printed `FAIL offer`, the offered unit reading `offer -`.
- AC6 — the three `grep -cF` counts over `help/runtime.md` were 1, 1 and 0,
  and 0, 0 and 1 over the page at the base (PINNED 2026-12-20).

Three further probes. `beat.py fixture` with no case held every case, and `--case lease-fields --plant blind-reader`
still failed its two checks. `pick.py fixture` with no case held 11 of 11 cases (PINNED 2026-12-20). `beat.py members` over
this repository printed `beat — no live node beat`, exit 0.

**Owed to the close (M6):** the legs of the spec's section 7, and the RED-first observation of the `count-stale` row as
the runtime suite runs it. No leg runs `pick.py fixture`.

## Deviation — the shared fixture world holds one commit on its default branch

The spec's section 4 builds the `members` case's remote and clone as the `lease-fields` case does. That remote held no
branch, so `leases.expiry-hours` did not read and `--claims` judged every lease `unknown`: the case's first run printed
`beat — no live node beat` over four leases. `build_lease_world` in `tools/runtime/beat.py`, the one function both
cases call, now plants an empty commit on the remote's `main` before the clone. The `lease-fields` case holds as it did.

## Deviation — names the inventory does not hold

`build_lease_world` is the shared function section 4 asks for and the inventory does not name. `Fixture.run_render`
became `run_verb`, since the `members` case runs another verb the same way. `CLAIMS_OFF` in `tools/runtime/discover.py`
is the one sentence both reads refuse with, because `--lease fields` answers `lease — off`, exit 0, where claims go off
between the two reads, and that would have read as an empty fleet.

## Deviation — the pick fixture removes its scratch worlds

`tools/runtime/pick.py` removed its world with `shutil.rmtree(..., ignore_errors=True)`, which leaves git's read-only
objects in the temp directory on Windows. This unit adds a second world per run, so the call is now `remove_tree` of
`tools/runtime/bindings.py`, as unit 1007 did in `tools/runtime/beat.py`.
