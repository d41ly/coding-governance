# TOOL-dFreeFlow-2 — acceptance ledger

**Serves:** log TOOL-dFreeFlow-2
**Made-by:** lease-dFreeFlow
**Caused-by:** TOOL-dFreeFlow-2

No merge bar, self-test suite or gate leg ran in this pass but the naming lexicon. Every observation below is
a pass-time probe of this unit's own code on 2026-12-14, from base `79cb0d8ab`, its probe scripts and outputs
kept in the run's scratch directory outside the repository. Four suite arms are owed a RED-first observation
at the close, named by the spec's `New arm:` lines: the build suite's `FF2` rows (AC2 to AC6), the unattended
suite's AC7 rows, the check-unattended suite's AC8 rows, and the join's cutoff plants and AC11 arm.

**Evidences:** TOOL-dFreeFlow-2
- AC1 — `python tools/policy/policy.py get build.divergence` — printed `proceed-recorded` in the repository; in a scratch copy of the policy kit under `%TEMP%` whose `.governance/policy.toml` set `hand-back` it printed `hand-back`, and in one whose only revision set `"later"` it exited 2 naming `["proceed-recorded", "hand-back"]`.
- AC2 — `gov_record.py new deviation` — a `node` probe of `tools/workflows/unattended-unit.js` under `divergence: "proceed-recorded"` traced a prompt carrying it, `spec-to-code`, `builder discovery`, `usage spec-revised` and `deviations`, without the base hand-back sentence, and logged `divergence proceed-recorded — build.divergence`.
- AC3 — `git cat-file -p 231cd419` — the base harness read so and the file under `divergence: "hand-back"` traced byte-identical `prompt:` and spawn-option lines, with and without `passBase`.
- AC4 — `THROW unattended-unit:` — a typed call with no `divergence` (naming `policy.py get build.divergence`), `divergence: "later"`, and an untyped call with `divergence: "hand-back"` each threw before any `agent:` line.
- AC5 — `deviations` — the own record path reached the return; another unit's, another build's and a newline-joined command each returned `[]` with a `deviations refused` log line; under `hand-back` the return carried no `deviations` key.
- AC6 — `dispatch.readDivergence` — the conditional spread of `tools/workflows/unattended-build.js`, evaluated by `node`, emitted it naming `policy.py get build.divergence` for `roles.builder` and nothing for a role set without one; `grep -c "build.divergence" .claude/skills/build/SKILL.md` printed 1. The whole hand-out is the build suite's `FF2 AC6` rows, owed at the close.
- AC7 — `check_deviation_path` — the predicate, sourced from `tools/unattended/lib-unattended.sh`, admitted `A-tFix-1`'s own record (and a `./` and `//` spelling of one) and refused `A-tFix-2`'s, `notes.md`, another build's, a sub-folder's, `A-tFix-10`'s and a non-numeric `<n>`. The `--check-commit` fixture is the unattended suite's `FF2 AC7` rows, owed at the close.
- AC8 — `--check-commit` — check 23, `--check-commit` and `pass_commit` each call the one predicate beside their `read_brief_paths` subtraction, read in the diff; the check 23 fixture is the check-unattended suite's AC8 rows, owed at the close.
- AC9 — `--plant cutoff-unrecorded` — `deviation_join.py --fixture --host routed-commits` printed `recorded by nobody` for `FIX-dFixC-1@rev-1` and exited 1; `cutoff-recorded` printed `joins` and exited 0; `cutoff-before` read `cutoff builds 0` and named no `FIX-dFixD-1` member; `subject-pass`, a chain member recorded by nobody, exited 0.
- AC10 — `DEVIATION_BUILDS_CUTOFF` — the join over this tree at `79cb0d8ab` with the key blank and set to `2026-12-14` read 4157 members each, `cutoff builds 0` and `1`, and the 4169 member lines compared equal less those naming a `TOOL-dFreeFlow-` unit, of which there were none.
- AC11 — `DEVIATION_BUILDS_CUTOFF="2026-13-45"` — `read_join_state` and `read_cutoff_builds` over this tree's conf so edited raised `Unmeasured` naming the key, and with every `DESIGN_*` key blank and the cutoff set, naming both.
- AC12 — `node tools/hooks/scratch-guard.js` — a `gov-builder` `Write` payload for `2026-12-14-build-TOOL-dFreeFlow-2-deviation-1.md` in this build's folder printed no `BLOCKED` line and exited 0; the same payload for this spec with a body change printed `BLOCKED` and exited 2.
- AC13 — `grep -c "deviation record" .claude/agents/gov-builder.md` — printed 3, and the `## Return` sentence at line 122 carries `deviations (a list, optional)`; `render_agents.py` measured the static block at 8962 bytes of its 8962 budget (DERIVED: render_agents.py).
- AC14 — `grep -n "usage: policy:build.divergence" help/roles.md` — printed line 374 under `## When a builder's spec and the code disagree`; `help/policy.md` links that section and `help/reference/policy.md` line 327 names `help/roles.md` under `## build.divergence`; `docs_leg.py --fingerprints` printed `policy:build.divergence c6cf0e36 help/roles.md`.
