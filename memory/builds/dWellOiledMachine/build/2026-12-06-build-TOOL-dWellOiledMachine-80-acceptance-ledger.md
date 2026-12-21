# TOOL-dWellOiledMachine-80 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-80
**Caused-by:** TOOL-dWellOiledMachine-80

The builder ran no merge bar, no self-test suite and no gate leg in this pass except the naming lexicon, whose
`--suggest` answered OK for each new name (`run_plant_incomplete_claim`, `run_plant_empty_claim`,
`run_plant_torn_claim`, `run_plant_young_empty_claim`). The criteria were observed on 2026-12-13 at the pass's base
`35c6a4fdd`, over the pass's working tree, by `python tools/runtime/supervise.py --fixture --plant <case>`, each case
over a fresh scratch install under the host temp directory, the one units 6 and 78 built.

Folded by M3, none a design change:
- Files touched names `tools/runtime/resume-tick.sh` once TOOL-dWellOiledMachine-28 moves the tick; at the base it is
  still `tools/unattended/resume-tick.sh`, and that is the file changed.
- §4 and §10 cite `check_claim_push_lock_stale` at `tools/unattended/unattended.sh@9c2c73ac:2325-2330`; no such function is in
  that file at the base. The same no-deadline age arm, `find "$1" -maxdepth 0 -mmin +2`, is the shared dir-lock's in
  `tools/lib/gov-feed.sh` (and its inline copies), and that reading is the one taken.
- AC2 speaks of a pid file and a stamp file; the claim unit 78 built holds both as one `tick` file `<pid> <utc>`, so
  `--plant torn-claim` writes a `tick` file reading `<an exited pid> garbage` (the layout finding is
  TOOL-dWellOiledMachine-94's).
- Incomplete is read as: no `tick` file, an empty one, a pid that is not all digits, or a stamp not of the shape
  `YYYY-MM-DDTHH:MM:SSZ`. A complete claim takes 78 S4's arm unchanged.
- Two beats in minutes is `SUPERVISOR_BEAT_SECONDS` doubled and rounded UP to a minute, so a beat that is not a
  multiple of thirty seconds never reaps a claim younger than two beats; at the PINNED 60 it is `-mmin +2`.
- The reap line's age is the directory's mtime read by `date -r <dir> +%s` against `EPOCHSECONDS`; the tick already
  assumes GNU `date -d` and `mv -T`. The line prints once the rename and removal succeeded, before the re-`mkdir`, so
  a tick that reaps and then loses the new claim prints both the reap and `starting elsewhere`.

**Evidences:** TOOL-dWellOiledMachine-80
- AC1: `--plant empty-claim`: an empty `fx.starting` whose mtime was set three minutes back; the tick printed
  `supervisor — fx · claim reaped · incomplete, <n>s old` and one `started`, and no `.starting` name remained;
  `supervise: PASS — 0 failed`.
- AC2: `--plant torn-claim`: a claim whose `tick` reads `<exited pid> garbage`, three minutes old, was reaped with the
  same line and one supervisor started; `supervise: PASS — 0 failed`.
- AC3: `--plant young-empty-claim`: an empty claim ten seconds old; the tick printed `starting elsewhere`, no
  `started ·` and no `claim reaped`, and `fx.starting` remained; `supervise: PASS — 0 failed`.
- A direct probe of `check_supervisor_claim_stale` extracted from the tick, `check_pid_alive` stubbed `no`, over
  eight claim directories (DERIVED from the probe's output): empty, torn, non-digit pid and empty `tick` at 180s
  each read stale with `CS_AGE=180`; empty and torn at 10s (DERIVED) read not stale; a complete claim stamped 2020 read stale
  with no `CS_AGE` (78 S4's arm), and a complete claim stamped now read not stale at 180s (DERIVED).

Owed to the main loop:
- the spec's status header to CLOSED, dated 2026-12-13: scratch-guard refused this builder's status edit, since the
  orientation card routes TOOL-dWellOiledMachine-56 and admits a status edit from the main loop or the routed unit's
  builder only.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: the three plants against the tick's 78 `check_supervisor_claim_stale`,
  which returns not-stale on an unreadable `tick` (empty-claim and torn-claim print `starting elsewhere`); AC3 is
  green at 78's tick, since its red case is a young claim reaped.
- the legs §7 names: `unattended kit gate`, `spec tokens`, `memory hygiene`, `runtime selftest`; the unattended kit's
  suites are waived for this build's landing (README rule 8).
