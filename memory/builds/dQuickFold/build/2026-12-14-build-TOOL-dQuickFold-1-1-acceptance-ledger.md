# TOOL-dQuickFold-1 — acceptance ledger

**Serves:** log TOOL-dQuickFold-1
**Made-by:** lease-dQuickFold
**Caused-by:** TOOL-dQuickFold-1

No merge bar, self-test suite or gate leg ran in this pass but the naming lexicon. Every observation below is
a pass-time probe of this unit's own code on 2026-12-14, from base `2c3422d57`, its probe outputs kept in the
run's scratch directory outside the repository. One suite arm is owed a RED-first observation at the close,
named by the spec's `New arm:` line: the memory hygiene self-test's `build-records: PASS fold` hit (AC1 to AC5),
red on main where `fold` is no plant choice, then with `FOLD_WIDTH` set to 100.

**Evidences:** TOOL-dQuickFold-1
- AC1 — `python tools/memory-tree/build_records.py --fixture --plant fold` — exited 0 printing `build-records: PASS fold`; its replay case folded blob `daea43fe` with deviation 15 and fold-3's clause, committed the spec, and the committed blob equalled blob `c6984824` once each blob's `gen:spec-records` region was dropped. With `FOLD_WIDTH` set to 100 in process the replay case printed `FAIL fold · replay: ... differs from blob c6984824` and the plant exited 1.
- AC2 — `the spec writer folds it` — the plant's spec-writer cases exited 1 with that line naming the `spec-to-code` record and the `spec-revised` loosening record, the spec's bytes unchanged; its body case found one line out and four in, the header and the three lines of the appended entry. With `FOLD_ADMITS` widened to admit `spec-to-code` and loosening in process, both cases printed FAIL, the first exiting 0 with the spec changed.
- AC3 — `refused` — the rev case exited 2 naming the spec, `rev-4` and `rev-3`; two-units exited 2 naming `TOOL-tFold-1` and `TOOL-tFold-2`; not-deviation exited 2 naming the `red-fix-1.md` record; says exited 2 naming the record and `--says`; the spec's bytes unchanged after each.
- AC4 — `already folded` — the retry case over the replay's committed spec exited 3 with one `already folded` line naming the record, the spec's bytes those the replay committed. A scratch probe of `write_spec_fold` over a log naming `deviation-15` folded `deviation-1` rather than calling it folded, and a log naming one of two stems exited 2.
- AC5 — `FOLD_DEFAULT_ENTRY` — the default case, with no `--says`, wrote the entry `fold: the spec already carries each record's After, per 2026-12-14-build-TOOL-dFreeFlow-3-deviation-15; no design change.` on two lines at width 98, the file equal byte for byte outside the generated region to blob `c6984824` with its rev-5 entry replaced by that one.
- AC6 — `grep -c` — `THE SPEC FOLD` counted 2 in `tools/memory-tree/build_records.py`; a `build_records.py` row naming `fold` counted 1 in `tools/memory-tree/README.md`; `## The fold verb` counted 1 in `help/deviation-close.md`, which names `build_records.py fold`, `the spec writer folds it` and the exits 0, 1, 2 and 3 in one table.
- seen-red — `memory-hygiene self-test` — red `cbfe5ed87` — green `34c33c0f0` — the hit's argv `build_records.py --fixture --plant fold` exits 2 at main, which has no `fold` plant, and passes 10 cases at green
- seen-red — `memory-hygiene self-test` — red `34c33c0f0` — green `34c33c0f0` — `FOLD_WIDTH` set to 100 over green reds the plant's replay case, and restored to 98 it passes
