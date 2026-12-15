# TOOL-dWellOiledMachine-990 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-990

No merge bar and no self-test suite ran in this pass. Each criterion was observed with the unit's own code, the
plants in scratch repositories under `%TEMP%`, on node a (win32), with this pass's change applied, from base
`127d9c986` on 2026-12-15. <!-- PINNED 2026-12-15 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- §4 "The plant" step 6: the fresh plant's two step-1 rounds are refused by the review bounds, since the policy
  reader refuses the whole file under `on-exhausted = "lap"`. The step's own call still exits 1 on the module's
  refusal, as the spec's note on step 6 allows.
- S8: an invalid policy file reads its last valid revision under `policy-file.on-invalid`'s default
  `last-valid`, so the suite case commits `on-invalid = "refuse"` before the `lap` value. The plant needs no such
  line: its policy file has no earlier valid revision.
- AC6: `python tools/govkit/docs_leg.py --fingerprints` refuses at this HEAD on `tools/govkit/surface-classes.toml`
  row 16 (`module-export`), outside this unit. Both fingerprints were derived with the leg's own
  `derive_usage_fingerprint` over the rows it reads.

## Observations

**Evidences:** TOOL-dWellOiledMachine-990
- AC1 — `python tools/loop/budget.py --fixture --plant driver-exhausted-by` printed
  `loop: fixture · driver-exhausted-by · held` and exited 0. Step 1 read `open 1/10`. Step 2 exited 1 with
  `only once its rework budget is spent`, and step 3 exited 1 with `outside the closed set` and
  `legal causes: spend-cap, and the call named lap`, the file unchanged at both. Step 4 exited 0 and printed
  `exhausted — ending close-incomplete · spent 1/10 · open TOOL-tPos-1 TOOL-tPos-2 TOOL-tPos-3 · cause spend-cap`.
  Step 5 exited 0 with `already recorded, unchanged`, and one row stood. <!-- PINNED 2026-12-15 -->
- AC2 — the same run's step 6 exited 1 printing `UNATTENDED check 37 FAILED`, then
  `--exhausted records nothing for a cause outside the rework budget`, then
  `because budget.py ending --any-state does not answer`, the file unchanged. <!-- PINNED 2026-12-15 -->
- AC3 — `grep -n -- '--by' tools/unattended/unattended.sh` printed the header line 29, the `--by)` arm and the
  `EXHAUSTED_CAUSES` comment. `grep -n EXHAUSTED_CAUSES` printed its declaration and the closed-set test.
  `bash tools/unattended/unattended.sh --help` printed `unattended.sh --exhausted <slug> [--by <cause>]`.
  <!-- PINNED 2026-12-15 -->
- AC4 — `python tools/loop/budget.py --fixture --plant driver-exhausted` printed `held` and exited 0, through the
  setup now shared as `write_driver_plant`. <!-- PINNED 2026-12-15 -->
- AC5 — `python tools/loop/budget.py --fixture --plant ending` printed `held` and exited 0, its bare line
  `ending · none · unfrozen 0/8`. `python tools/loop/budget.py ending --help` named `--any-state`.
  <!-- PINNED 2026-12-15 -->
- AC6 — `--by spend-cap` appears in `help/loop.md`, `tools/unattended/VERBS.template.md` and
  `memory/guides/UNATTENDED-VERBS.md`. `cmp` of the template and its copy exited 0.
  `verb:unattended.sh:--exhausted` derives `4241e6f7` and `budget.py#ending` derives `be424d72`, and the
  `help/loop.md` anchors carry each. The old figures `40c08fe9` and `f7f47c38` were re-derived from the old rows
  first, as a check on the derivation. <!-- PINNED 2026-12-15 -->

## Owed at the close

- The two `New arm:` lines' RED-first observations: the plant `driver-exhausted-by` against the base driver and
  module, and the suite case `driver-exhausted-by` in `tools/unattended/unattended.test.sh`, written and not run.
- The legs in spec §7, `docs` among them, whose `--fingerprints` refusal is named above.
