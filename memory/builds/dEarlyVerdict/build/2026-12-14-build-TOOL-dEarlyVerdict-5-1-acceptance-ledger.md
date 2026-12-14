# TOOL-dEarlyVerdict-5 — acceptance ledger

**Serves:** log TOOL-dEarlyVerdict-5
**Caused-by:** TOOL-dEarlyVerdict-5

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is
the builder's pass-time probe of this unit's own code on 2026-12-14, node d, from base `3e474b26`: AC1 and AC5
over the real tree; AC2, AC3 and AC4 in a scratch clone of the base, outside the repository, carrying this
pass's `drift_report.py` and `drift-pins.txt`, and AC2's steps once more over the base's own two files. One
suite arm is owed a RED-first observation at the close, named by the spec's `New arm:` line: the four checks
`test_cutoff_keys_armed` gains in `tools/drift-audit/selftest.py`, red on the base, where the pin is never
derived; the base's `42 41 True` under AC2's steps below is that red's direct observation.

**Evidences:** TOOL-dEarlyVerdict-5
- AC1 — `read_drift_populations` — the probe `P` printed `41 41 True`; `git grep -c '^cutoff_keys_armed' -- memory/project/drift-pins.txt` printed nothing; `grep -c 99991231 memory/project/date-cutoffs.txt` printed `0`.
- AC2 — `derive_cutoff_pin` — with `ZZ_CUTOFF=2026-12-14` appended to `.memory-tree.conf` and its `20261214` row with a sha and `seeded` appended to `memory/project/date-cutoffs.txt`, `P` printed `42 42 True`; the same steps over the base's files printed `42 41 True`.
- AC3 — `derive_cutoff_pin` — with that date-cutoffs row removed and the conf line kept, `P` printed `42 41 True`.
- AC4 — `read_blank_cutoff` — with `tools/memory-tree/ratchet.py` removed, `P` exited 1 on `drift_report.DriftError: BLANK_CUTOFF is not read, so the cutoff_keys_armed pin cannot be derived from date-cutoffs: no memory-tree kit holding ratchet.py in this install: ...`; with `BLANK_CUTOFF` renamed in that file, it exited 1 on a DriftError naming `ratchet.py` and `BLANK_CUTOFF = <int>`.
- AC5 — `tools/drift-audit/README.md` — `git grep -n 'date-cutoffs'` listed line 157, the signal's row, and lines 173 to 183, the budget paragraph, which states the blank-arming path.
- seen-red — `drift-audit selftest` — red `527e0c25c` — green `f2500596a` — a slow suite's arm observed by a direct check: with `ZZ_CUTOFF` added to the conf and its ledger row, the base's probe P prints `42 41 True`, the pin one short; with this build's `drift_report.py` and `drift-pins.txt` it prints `42 42 True`
