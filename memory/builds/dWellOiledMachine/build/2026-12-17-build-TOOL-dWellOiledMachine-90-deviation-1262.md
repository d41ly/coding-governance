# TOOL-dWellOiledMachine-90 deviation 1262 — the hold's owner-resume cut is read as the hand-over line its item answers, and its close is journaled

**Serves:** deviation TOOL-dWellOiledMachine-90

- **Departs from:** TOOL-dWellOiledMachine-90@rev-10 [§2 S43]
- **Hand-off:** spec-to-code
- **Before:** S43 has the hold read only recorder lines newer than the act's `act-launch` line, the last `limit-hold` close and the owner's last `resume`.
- **After:** `tools/runtime/supervise.py#read_recorder_stall` reads the slug's last `stall` line carrying `error=` after the slug's last cut, in the runtime journal's file order. The cuts are an `act-launch` line, a `limit-hold` line with `state=closed`, which `set_limit_hold_closed` now journals at each close, and the hand-over's `stall` line `reason=hold-ceiling`, which raises the `hold-ceiling` owner item whose `resume` answer is the owner's resume. The `act-launch` cut is the slug's, not one act's, since a hold launches nothing while it stands.
- **Cause:** builder discovery
- **Reason:** the owner's `resume` answer is a mailbox reply to the `hold-ceiling` item, and nothing writes it to the runtime journal the hold reads. That item is raised only by the hand-over, so the hand-over line is the last journal record before any owner resume of a hold, and no limit-hold close was journaled before this pass.
- **Evidence:** `supervise.py --fixture --plant reset-none-after-resume` and `--plant stall-from-admission-newest`, each read red under its staged break, as the acceptance ledger `memory/builds/dWellOiledMachine/build/2026-12-06-build-TOOL-dWellOiledMachine-90-acceptance-ledger.md` records.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-90, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
- **Made-by:** owner
