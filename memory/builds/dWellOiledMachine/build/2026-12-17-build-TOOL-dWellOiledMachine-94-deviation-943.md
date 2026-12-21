# TOOL-dWellOiledMachine-94 deviation 943 — AC18 names a limits_fixture case that does not exist, and the limits world binds its own session

**Serves:** deviation TOOL-dWellOiledMachine-94

- **Departs from:** TOOL-dWellOiledMachine-94@rev-6 [§6 AC18, §2 S25]
- **Hand-off:** spec-to-code
- **Before:** AC18 runs `python limits_fixture.py --case hold-ceiling` and expects it to reach `hand-over — fx`. S25 says each planter binds its lease to the session that the copy's API-error record carries.
- **After:** `limits_fixture.py`'s `CASES` has no `hold-ceiling` case. The stub's limit is held past the ceiling by `LimitWorld.run_hold_past_ceiling`, which the `wake-loop`, `mid-unit`, `take-over` and `ceiling-item` cases run. The limits world's run-state record binds `owner_fixture.SID`, and `owner_fixture.py` is not in Files touched. So while the recorder runs, the stub rebinds that record's `session:` line to the fixture transcript's session (`supervise.read_limit_session`), then restores the line. The `supervise.py` planters bind the fixture session directly through `write_fixture_run_state`.
- **Cause:** builder discovery
- **Reason:** AC18's case name cannot be run as written. A rebind the stub restores satisfies S25's binding without rebinding the whole owner world, which other cases rely on.
- **Evidence:** `python limits_fixture.py --list` prints no `hold-ceiling`. `limits_fixture.py --case wake-loop` was run as the stand-in and passed its 590-second bound without finishing, so it is owed to the close (PINNED 2026-12-17).
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-94, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
