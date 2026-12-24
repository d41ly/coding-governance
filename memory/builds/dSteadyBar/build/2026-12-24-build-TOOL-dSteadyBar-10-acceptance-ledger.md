# TOOL-dSteadyBar-10 — acceptance ledger

**Serves:** log TOOL-dSteadyBar-10
**Caused-by:** TOOL-dSteadyBar-10

This pass ran no merge bar, no suite and no gate: it mints no function, so the naming lexicon had nothing to grade.
It started from base `9b75e2f8aa`. Each run below is a probe on node d: the spec's two §4 probes with the runner's
path as a parameter, and an excerpt of the evidence suite. A staged break is a scratch copy of the runner, never an
edit of the tree. "The base runner" is `tools/run-gates/run-gates.sh` at `9b75e2f8aa`.

**Evidences:** TOOL-dSteadyBar-10
- AC1 — `PS=hang TO=none` — the changed function printed one `unknown` line, `rc=0`, `took=11s` and
  `left in census.ps: 0` (PINNED 2026-12-24). The base runner's printed no line and `rc=124` at the outer bound.
- AC2 — `PS=real` — the second field was a number with `TO=none` and with `TO=host`. With the read put behind
  `timeout -k`, the `TO=none` run printed `unknown`.
- AC3 — `ps gone` — printed with `PS=hang` under either `TO`. With the kill of the `ps` pid taken out, the line read
  `ps alive`.
- AC4 — `PS=fail TO=none` — printed `unknown` with `took=0s` (PINNED 2026-12-24). The break the spec names, an exit
  code nobody reads, printed `unknown` there too, so its red was observed with a `ps` that prints the real rows and
  then exits 1: the break printed a number and the changed function `unknown`. The deviation record holds this.
- AC5 — `sleep-notimeout` — over the changed runner both of the case's assertions printed `ok`, the run taking 13 s (PINNED 2026-12-24)
  and so did the loop's other seven. Its red over the
  base runner is owed to the close, below.
- AC6 — `census.ps` — the README paragraph bounds the read at 10 s (PINNED 2026-12-24) "by the shell itself on every host", and the grep
  for `three where ceilings are live` printed 0.
- AC7 — `PYTHONDONTWRITEBYTECODE` — with `GRAND` empty and with `GRAND=1` the changed runner printed `rc=0`, the
  `slot point.flow.version · filled` line, `gates GREEN` and no `.pyc` row. The base runner printed `rc=3`,
  `gates TREE MOVED` and the `sib` row, and with `GRAND=1` the `far` row too. A child given `-B` alone printed `rc=3`
  and the `far` row with `GRAND=1`. The variable exported to the legs printed `rc=1` and `gates RED`.
- seen-red — `run-gates evidence` — red `facf0c1c33` — green `facf0c1c33` — the runner at `e0f261ed` under the AC3 loop's `sleep-notimeout` case, which then took 323 s (PINNED 2026-12-24); excerpt run alone, the suite itself not run

The V3 arm, cut out with its `ps` stub and run without `CEILINGS_LIVE`, printed `ok` for both of its cases.

Owed to the close: the direct RED check of the `New arm:` line, whose staged break is the base runner under the AC3
loop's `sleep-notimeout` case, and the whole runs of `run-gates evidence` and `run-gates canary`, which wait for the
owner's typed opt-in.
