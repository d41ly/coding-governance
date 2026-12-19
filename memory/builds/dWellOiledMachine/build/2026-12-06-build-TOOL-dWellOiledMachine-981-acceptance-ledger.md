# TOOL-dWellOiledMachine-981 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-981
**Caused-by:** TOOL-dWellOiledMachine-981

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --suggest run_plant_reconcile_worked --as py.function`, OK). The criteria were
observed on 2026-12-14 at base `45223aac4` with this pass's change applied, from the worktree root.

Folded by M3, no design change:
- AC9 names the four product paths. The same commit also carries this ledger, the spec's status header set
  CLOSED, and the run-state lines the `--brief` verb wrote, which the harness requires of every pass commit; no
  other product path moved.

**Evidences:** TOOL-dWellOiledMachine-981
- AC1 to AC3 — `python tools/runtime/shape.py --fixture --plant reconcile-worked` printed three `ok` lines and
  `shape: PASS — 0 failed`: the worked example `clean`, ending `· clean · 6 agent(s) · every agent declared`; one
  agent at `high` `void`, naming `ran at effort high, not medium` and not `shape efforts differs`; a second
  `base.medium#3` `void`, naming `repeats a label an earlier agent carries`. About 15 s (PINNED 2026-12-14).
- AC4 — the probe printed `[] ['efforts', 'fan']`.
- AC5 — the probe printed `void clean void`.
- AC6 — `python tools/runtime/shape.py --fixture` ended `shape: PASS — 0 failed`, about 130 s (PINNED 2026-12-14),
  and `python tools/runtime/act_binding.py --fixture` ended `act-binding: PASS — 0 failed`, about 78 s (PINNED
  2026-12-14), both run at once, every plant printing only `ok` lines.
- AC7 — `grep -c "repeats a label"` printed 1 for `help/runtime.md` and 2 for `tools/runtime/act_binding.py`;
  `grep -n "not held to" help/runtime.md` printed the line saying an experiment act is not held to `E` and `F`.
- AC8 — after `python tools/codebase-map/gen_map.py --write`, the probe printed `24 True`; the render's only
  change was the one `run_plant_reconcile_worked` row.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: the `reconcile-worked` plant staged against the base's
  `run_reconcile`, which voids the worked example.
- the legs §6 names at the bar: `runtime selftest`, `runtime points registry`, `lexicon naming predicates`,
  `codebase-map coverage + freshness`, `recall floor` and `recall floor arms`.
