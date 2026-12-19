# TOOL-dWellOiledMachine-65 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-65
**Caused-by:** TOOL-dWellOiledMachine-65

No merge bar and no self-test suite ran in this pass. Each criterion was observed with the unit's own code over
scratch worlds under `%TEMP%`, on node a (win32), with this pass's change applied, from base `dccc6456f` on
2026-12-15. <!-- PINNED 2026-12-15 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- AC3: `limits_fixture.py` has no `hold-ceiling` case and its build is `fxLimit`, not `fx` (unit 47's fold). AC3 is
  observed with `--case ceiling-item`, whose owner item `hold-ceiling fxLimit none` is raised only by `hand_over`.
- S2: the hold reads the slug's last `stall` line in process through `read_journal_fields`, the same runtime file
  and filter that `journal.py read --class stall --key slug=<slug> --last 1` reads.
- S1: the reset is rendered by the unattended kit's `renderUtc`, `2026-10-27T09:00:00Z`, the example S1 gives.

## Observations

**Evidences:** TOOL-dWellOiledMachine-65
- AC1 — a scratch repo binding session `s-9` to build `fxRst`. `node stall-recorder.js` on a payload whose
  `quotaLimits` reads `rejected` with `resetsAt` an hour ahead, then `journal.py read --class stall --last 1`,
  printed `... error=rate_limit reset=2026-12-15T19:43:33Z`, the planted instant. On a payload with no
  `quotaLimits` it printed `... error=overloaded reset=none`. `extractResetUtc` returned `none` for an `allowed`
  status, a null payload and a string `resetsAt`. <!-- PINNED 2026-12-15 -->
- AC2 — `python supervise.py --fixture --plant limit` printed `supervise: PASS — 0 failed`. The recorder's line
  carried the reset, the beat journaled `limit-hold` naming it, and nothing launched. The wall clock was 6 s. <!-- PINNED 2026-12-15 -->
  The direct RED check replaced `Supervisor.check_limit_hold` with a hold that finds no stall, as one still reading
  the retired sidecar would. The second check FAILED with no `limit-hold` line and a launched session, and the run
  exited 1. <!-- PINNED 2026-12-15 -->
- AC3 — `python limits_fixture.py --case ceiling-item` printed `limits-fixture: PASS — 0 failed`. The stub planted
  the limit through `stall-recorder.js`, the beat declared the hold, and the sweep past the ceiling raised one owner
  item `hold-ceiling fxLimit none`. The wall clock was 86 s, under `CASE_BOUND_S` 1800. <!-- PINNED 2026-12-15 -->
- AC4 — `git grep -n "deriveSidecarPath(repo.gitDir, 'stall'" -- tools` printed nothing and exited 1.
  <!-- PINNED 2026-12-15 -->

## Owed at the close

- The two `New arm:` lines' RED-first observations through the arms themselves. The AC3 arm is the hold-ceiling
  case staged with a stub that writes the retired sidecar.
- S4's wider grep still matches `tools/runtime/witnesses.toml@5814b647:32` and `tools/unattended/stall-recorder.fragment.json@4857e596:13`.
  Each declares the sidecar as the stall recorder's witness record. Neither is in this unit's files touched, and
  TOOL-dWellOiledMachine-90's AC7 owns the retired-sidecar grep.
