# TOOL-aHonedEdge-3 — acceptance ledger

**Serves:** log TOOL-aHonedEdge-3
**Caused-by:** TOOL-aHonedEdge-3

One builder pass, committed as `e34cfc2eb5` and rebased unchanged but for generated tables to `9bd1c512f4`, merged at
`0106b74b6e`, on 2026-12-27, node a. "Builder" marks what the pass observed by direct calls; "main loop" marks what was
observed at the merge. No held suite was run: they wait for the owner's typed opt-in.

**Evidences:** TOOL-aHonedEdge-3
- AC1 — `run_step("owed")`, by `check_answers` — builder: each answer of the criterion, `--base` given and left out.
- AC2 — `bash tools/unattended/unattended.sh --review` in a scratch clone — builder: with no key, output, exit and row equal the parent's, and with `tools/improve/` moved away too. Main loop: no line of the step, the round recorded.
- AC3 — the same command where the step is owed — builder: refused with check 37, `improve.py open` named, another subject recorded, and after `improve.py settle <slug> --drop probe` the closing round too. Main loop, under a landed `improve.close = "every"`: refused, the run-state file unchanged.
- AC4 — `run_step("open")`, by `check_openings` — builder, and main loop after the red fix: the record, the clone with no remote, the `--rescope --act add` line, a second `open` that changes nothing.
- AC5 — `run_step("bare")` and `run_step("merged")` — builder and main loop: settled with its reason, the merged files left out.
- AC6 — `render_task` for an `aimed` and a `plain` result — builder and main loop: equal up to the insert.
- AC7 — `run_step("two")` and the case `real`, by `check_landings` — builder and main loop: two units, two commits, the second reverted alone.
- AC8 — `run_step("two", gates="owner")` — builder and main loop: the ordinary commit alone, a patch that applies, one ask in `BACKLOG.md`.
- AC9 — `run_step` over the cases `none`, `unproven`, `conflict`, `ninth`, `spent` and `failed-batch` — builder: each settled with what happened.
- AC10 — `settle` stopped after a verdict and run again, and `settle --drop` with no clone — builder: no commit graded twice, a settled record.
- AC11 — `settle --apply` over a moved file and a full index — builder: exit 2, nothing staged.
- AC12 — `improve.py open` and `settle` in a scratch clone — builder: `check-spec-tokens.py --run-checks`, `writing_practice.py check pinned-facts` and `unattended.sh --check-specs` exit 0.
- AC13 — `run_step` under the four stand-ins, by `check_step_breaks` — builder: each outcome moved; the defaults equal `tools/policy/catalogue.toml`.
- AC14 — main loop at `0106b74b6e`: `policy.py get improve.close --rev HEAD` prints `opt-in` and `improve.gates` prints `auto`; `check_policy.py`, `presets.py check`, `check_layers.py`, `docs_leg.py` and `gen_map.py --check` exit 0; `gen_build_index.py --check` reds on an unrendered fold record alone, rendered in the next records commit. Builder: `improve: yes` refused, `check-arms.py --report` at 352 of 352.
- AC15 — `gen_build_index.py --asks --build aHonedEdge --all` — builder: ask TOOL-aHonedEdge-5 names dScopedBuild, dTendedCadence and dCalibratedLens, and `git diff --name-only` lists no file of theirs.
- seen-red — `improve selftest` — red `e34cfc2eb5` — green `e34cfc2eb5` — the step arm, by the builder: `check_opt_in` that says yes, a commit graded where it stood, all commits in one batch and the pinned base after a merge, each moving its outcome
- seen-red — `unattended driver selftest shard 4/8` — red `0106b74b6e` — green `0106b74b6e` — the arm's two commands in a scratch clone with a bare remote of its own: the bare answer printed shows a line where none may stand, and the refusal taken out lets an owed round past to the severity rule
