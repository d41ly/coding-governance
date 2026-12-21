# TOOL-dWellOiledMachine-89 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-89
**Caused-by:** TOOL-dWellOiledMachine-89

The builder ran no merge bar, no self-test suite and no gate leg in this pass except the naming lexicon, whose
`--suggest --as py.function` answered OK for each new name (`run_plant_fresh_node`, `run_plant_claim_unwritable`).
The criteria were observed on 2026-12-13 at the pass's base `3b949d12c`, over the pass's working tree, by
`python tools/runtime/supervise.py --fixture --plant <case>`, each case over a fresh scratch install under the host
temp directory, the one units 6, 78, 80 and 83 built.

Folded by M3, none a design change:
- Files touched names `tools/runtime/resume-tick.sh` once TOOL-dWellOiledMachine-28 moves the tick; at the base it is
  still `tools/unattended/resume-tick.sh`, and that is the file changed.
- §4's evidence that nothing in the tick makes `gov/supervisors` is stale: unit 6 already ran `mkdir -p` on the pid
  file's parent before the claim, printing `not started: <dir> cannot be created`. S1 is built as that line
  reworded to S1's `not started · cannot make <dir>: <mkdir's stderr>`, the stderr's newlines folded to spaces.
- S2 names 78 S3's bare `mkdir` or a `write_node_lock`; at the base the claim is unit 83's
  `write_dir_lock "$claim" "$tok" 0 supervisor-start check_supervisor_claim_stale`, so the `[ -d <claim> ]` test runs
  where that take returns 1. A rival that releases its claim between the failed take and the test reads
  `not created`; the next tick reads the pid file live.
- AC2's plant fails at S1's `mkdir -p` first, so it observes S1's line and never S2's absent-claim branch (finding
  37); that branch's plant, `claim-is-file`, is TOOL-dWellOiledMachine-94 S9's. This pass observed the branch by a
  direct probe instead (below).
- AC3: `--plant double-tick` now removes `gov/supervisors/` before each of its twenty runs, so every run is a fresh
  node, and requires the tick that did not start to print `starting elsewhere` or `live`, since a loser that reaches
  the liveness read after the winner released its claim reads the new pid file live (78's design). The stale-claim
  race variant (83 AC2) is unchanged.

**Evidences:** TOOL-dWellOiledMachine-89
- AC1: `--plant fresh-node`: `gov/` removed from the clone's git common dir; one tick made `gov/supervisors/`, printed
  one `started` and no `starting elsewhere`; `supervise: PASS — 0 failed`.
- AC2: `--plant claim-unwritable`: `gov/supervisors` a regular file; the tick printed one
  `supervisor — fx · not started · cannot make <common dir>/gov/supervisors: <mkdir's stderr>`, the stderr
  reading `File exists`, no `starting elsewhere` and no `started`; `supervise: PASS — 0 failed`.
- AC3: `--plant double-tick`: twenty runs, each over a fresh node, two ticks started together; every run printed
  one `started`, wrote one `running` line to the supervisor's log, and the other tick read its rival;
  `supervise: PASS — 0 failed`.
- S2, by a direct probe over the same fixture (`python -c` building `Fixture()`): `gov/supervisors/` a directory and
  `fx.starting` a regular file; the tick printed
  `supervisor — fx · not started · claim <common dir>/gov/supervisors/fx.starting not created` and no
  `starting elsewhere`.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: the plants against 78 S3's bare `mkdir` with no parent made and every
  failure read as a rival (fresh-node and claim-unwritable print `starting elsewhere`).
- the legs §7 names: `unattended kit gate`, `spec tokens`, `memory hygiene`, `runtime selftest`; the unattended kit's
  suites are waived for this build's landing (README rule 8).
