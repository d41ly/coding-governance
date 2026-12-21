# TOOL-dEarlyVerdict-7 — acceptance ledger

**Serves:** log TOOL-dEarlyVerdict-7
**Caused-by:** TOOL-dEarlyVerdict-7

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon, whose `--suggest`
answered OK for `read_count_kind`, `measure_widened_rows`, `check_widened_rows` and
`run_plant_widen_measured`. Every observation below is the builder's pass-time probe of this unit's own
code on 2026-12-14, node d, from base `e04aa7d4`. AC1 to AC4 ran through a scratch script that builds
the same fixture repositories as the `widen-measured` plant with this pass's helpers and drives this
pass's `ratchet.py widen` CLI in them, under `%TEMP%`; the plant itself, `ratchet.py --fixture --plant
widen-measured`, is the spec's `New arm:` and is owed its RED-first observation and its GREEN run at
the close (red on the base, where the plant does not exist and the widen writes the old count plus
one). AC5 ran in a scratch clone of the base carrying this pass's four product files; its leg half,
`portability (shell lines only shrink)`, is a gate leg the role refuses and is owed at the close.

**Evidences:** TOOL-dEarlyVerdict-7
- AC1 — `measure_widened_rows` — a `count = "measured"` site population, its seed printing `a.sh 7` and `b.sh 12` and its row `a.sh 5`, widened with `--key a.sh --key b.sh` exited 0 and held `a.sh 7` and `b.sh 12`, each `widened:2026-12-14-build-TOOL-dFix-1-widen-1`; with the record staged, `never-gains` exited 0 printing `widened · a.sh · admitted by` and `widened · b.sh · admitted by` and `pass`.
- AC2 — `run_widen` — a table with no `count` key, its seed printing `a 9` and `b 4` and its row `a 1`, widened with `--key a --key b` exited 0 and held `a 2` and `b 1`, each `widened:`.
- AC3 — `read_count_kind` — over one repository holding the row `a 1`, each refusal exited 2 with no widen record and the rows file byte-identical: a seed exiting 1 printed `fix-pop: seed exit 1; a measured widen writes nothing`; `--key b` against a seed printing `a 3` printed `measures no row for b`; a seed printing `a 1` printed `a is measured 1, at or below its row's 1`; `count = "bogus"` printed `kit/kit.toml: [[ledger]] 'fix-pop': count 'bogus' is outside offences | measured`.
- AC4 — `measure_widened_rows` — a `count = "measured"` cutoff population seeded by `measure-cutoffs`, its conf gaining `NEW_CUTOFF="2026-12-14"`, widened with `--key .fix.conf<TAB>NEW_CUTOFF` exited 0 and held `.fix.conf NEW_CUTOFF 20261214`.
- AC5 — `run_widen` — in the scratch clone, three code lines appended to `.githooks/commit-msg`, `sh_hygiene.py --shell-role --measure . ':!memory/'` printed `.githooks/commit-msg 74`, and `ratchet.py widen shell-role --key .githooks/commit-msg --reason probe --unit TOOL-dEarlyVerdict-7` exited 0 in 1.6 s writing the row `.githooks/commit-msg 74 widened:2026-12-14-build-TOOL-dEarlyVerdict-7-widen-2`, the measured count; the base's door writes 52 there. The leg's no-finding half is owed at the close.
- AC6 — `COUNT_KINDS` — `git grep -n 'count = "measured"'` printed `tools/gate-lint/kit.toml@1c3ec4c1:532`, `tools/memory-tree/README.md:303` and `tools/memory-tree/kit.toml@c7148985:979`, one line each, and `git grep -n 'COUNT_KINDS' -- tools/memory-tree/ratchet.py` printed five lines.
- seen-red — `ratchet selftest` — red `527e0c25c` — green `f2500596a` — `ratchet.py --fixture --plant widen-measured` run directly: on the base it exits 2, no such plant; restored, it passes 15 checks
