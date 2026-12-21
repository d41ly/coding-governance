# TOOL-dWellOiledMachine-990 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-990
**Caused-by:** TOOL-dWellOiledMachine-990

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

## Fix pass — the harness-arms and budget legs over 127d9c986..47e93e5e8

- harness arms — the two `fail 37` sites in `run_exhausted` stay two. A fold into one `fail 37 "$_xm"` was written
  and probed: `check-arms.py`'s `branches()` refused it (`check 37 branch 1 has no literal run long enough to
  assert on`), and a shared literal prefix would reword both refusals and need an arm the suite does not hold. The
  ceiling rose 349 -> 351 under decision TOOL-dWellOiledMachine-990, its DECISIONS row filed. A probe of
  `branches()` read 350 fail branches in the driver, and `parse_ceilings` read the new token as
  `(351, 2026-12-15, TOOL-dWellOiledMachine-990)` with no error. `check_id_carried` found the id in
  `memory/DECISIONS.md`. `bash -n tools/unattended/unattended.sh` exited 0, the driver unchanged.
  <!-- PINNED 2026-12-15 -->
- budget row — `python tools/loop/budget.py --fixture --plant driver-exhausted-by` printed `held`, exited 0, in
  47.8s on node a. The row `loop budget fixtures` re-read as 181.2s + 47.8s = 229.0s, x1.5 344s, under its 498s, <!-- PINNED 2026-12-15 -->
  which stands. Its token is `plants=43`. A probe importing `budget.py` read 43 PLANTS, and the leg's token regex
  read `["43"]` from the row. <!-- PINNED 2026-12-15 -->
- Owed at the close: the legs `harness arms (fail branches armed or pinned)` and
  `every held leg is budgeted, every budget row resolves`, both run by the main loop. scratch-guard refused
  `check-arms.py --check` as a gate leg in this pass.
