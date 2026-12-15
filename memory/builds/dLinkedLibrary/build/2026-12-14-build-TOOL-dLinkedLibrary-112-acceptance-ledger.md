# TOOL-dLinkedLibrary-112 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-112
**Caused-by:** TOOL-dLinkedLibrary-112

No merge bar, no self-test suite and no gate leg ran in this pass but the naming lexicon. Its probes ran on
2026-12-14 in the pass tree cut from `1cbf43a72`, each the unit's own CLI over a scratch fixture repository.
The `New arm:` line's failing case, `tools/memory-tree/build_records.py#derive_rerun` grading the ledger row's
status field alone, was staged in-process by a `python -c` probe that replaced the function before
`--fixture --plant red-fix-rerun` ran: the plant exited 1 with a `FAIL` line for the before-the-fix and the
side-branch cases, each written green, so the plant reds that case. At the tip the plant exits 0. The suite arm
in `tools/memory-tree/check-memory-hygiene.test.sh` that calls the plant is OWED to the main loop at the close,
its red observed there by a direct check. Every line marked OWED belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-112
- AC1 — `red-fix-rerun` — `python tools/memory-tree/build_records.py --fixture --plant red-fix-rerun` exited 0 printing `build-records: PASS red-fix-rerun`; the `ok` and `retried` cases at the fix's child each wrote a `Rerun` opening `green · run`, and the `fail`, before-the-fix, side-branch and no-ledger cases each one opening `OWED · VERIFYING`, its reason naming the reading; with `derive_rerun` grading the status alone the plant exited 1. OWED: the `memory-hygiene self-test` leg and its new arm's red.
- AC2 — `read_rerun` — the same run printed `read_rerun returned green` for each green value, `owed` for each OWED value, and `legacy` for the Rerun text of the red-fix-22 record, held as `tools/memory-tree/build_records.py#LEGACY_RERUN`, for a hand-typed value and for a green form with a short head. OWED: the `memory-hygiene self-test` leg.
- AC3 — `--rerun` — `python tools/memory-tree/build_records.py new red-fix --build tKinds --unit ARCH-tKinds-1 --leg x --red-line x --commit HEAD --rerun x` exited 2 printing `unrecognized arguments: --rerun x`, and the `git grep` over `tools`, `help` and `memory/HYGIENE.md` printed nothing, exit 1. OWED: the `govkit selftest`, `govkit refusal join` and `policy fixtures` legs.
- AC4 — `red-fix-join` — `python tools/memory-tree/build_records.py --fixture --plant red-fix-join` exited 0 printing `build-records: PASS red-fix-join`, its J6 case keyed on the derived `OWED · VERIFYING · no ledger row for the leg` line and reporting `Rerun is missing`; `--fixture --plant typed-kinds` exited 0 with the door's flags less the retired one. OWED: the `memory-hygiene self-test` leg.
- AC5 — `OWED · VERIFYING` — `grep -c` counted at least one line in each of `help/red-fix-lane.md`, `memory/HYGIENE.md` and `tools/memory-tree/HYGIENE.template.md`, and `grep -n "gate-ledger.tsv" help/red-fix-lane.md` named the ledger on the `Rerun` row. OWED: the `docs`, `help page commands` and `kit/dogfood doc parity` legs.
