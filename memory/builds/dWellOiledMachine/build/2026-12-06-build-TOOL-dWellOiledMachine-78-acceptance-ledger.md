# TOOL-dWellOiledMachine-78 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-78
**Caused-by:** TOOL-dWellOiledMachine-78

The builder ran no merge bar, no self-test suite and no gate leg in this pass except the naming lexicon, whose
`--suggest` answered OK for each new name (`check_supervisor_live`, `check_supervisor_claim_stale`,
`run_supervisor_start`, `read_supervisor_pids`, `run_supervisor_kill` and the four `run_plant_*`). The criteria were
observed on 2026-12-13 at the pass's base `18890fbd2`, over the pass's working tree, by `python
tools/runtime/supervise.py --fixture --plant <case>`, each case over a fresh scratch install under the host temp
directory, the one unit 6 built: a bare remote, a clone holding a copy of the runtime kit, the tick and its
library, and stand-ins for the driver, the loop, policy and playbook kits.

Folded by M3, none a design change:
- S1 was built by TOOL-dWellOiledMachine-6: at the base `run_supervisors` already passed the pid file's image and
  stamp to `check_pid_alive`. This pass moves that read into `check_supervisor_live`, which the tick runs once
  before the claim and once under it.
- Files touched names `tools/runtime/resume-tick.sh` once TOOL-dWellOiledMachine-28 moves the tick; at the base it
  is still `tools/unattended/resume-tick.sh`, and that is the file changed.
- S3's wait of up to `SUPERVISOR_BEAT_SECONDS` for the pid file to name the new pid is met by construction: the tick
  writes the pid file itself with the launcher's pid (unit 6) before it removes its claim, so no wait loop is added.
- The claim's pid and UTC stamp are one line `<pid> <utc>` in a `tick` file inside `<slug>.starting`.
- The claim is taken after `--dry-run`'s line and before `run.host`, the lease's epoch and the reconcile, so the
  reconcile's kills run only under the claim; the tick removes its claim on every path after it.
- S4's two beats read `SUPERVISOR_BEAT_SECONDS` off `supervise.py` with `sed`, so the tick spells no second figure;
  an unread figure leaves the claim not stale. The reaping rename is `mv -T`, so a leftover target directory never
  takes the claim inside it.
- AC3's failing probe is a `tasklist` exiting 1 first on PATH under MSYS; elsewhere `kill -0` is a builtin no stub
  reaches, so the plant names the pid `absent`, which `read_pid_image` answers 2 for.
- `--plant stale-claim` also observes the loser's line: a fresh claim by a live pid prints `starting elsewhere`.

**Evidences:** TOOL-dWellOiledMachine-78
- AC1: `--plant double-tick`: two ticks started together twenty times over one lease, each run cleared of every
  supervisor process by its command line, printed one `started` line and one supervisor `running` line every run;
  `supervise: PASS — 0 failed`, 2m47s (PINNED 2026-12-13). A probe of three such runs printed `started · adopted 0 ·
  killed 0` from one tick and `starting elsewhere` from the other each time, so the claim's loser path ran.
- AC2: `--plant recycled-pid`: a pid file naming a live pid under the image `recycled.exe` read `no`; the tick printed
  one `started` and the pid file named the new pid.
- AC3: `--plant unknown-probe`: the tick printed `supervisor — fx · liveness unknown · not started`, no `started ·`,
  and the planted pid file stood unchanged.
- AC4: `--plant stale-claim`: a claim by a live pid stamped now printed `starting elsewhere` and started nothing; the
  same claim re-stamped `2020-01-01T00:00:00Z` under an exited pid was removed, the tick printed one `started`, and
  no `.starting` name remained.
- `--plant start` (unit 6's AC1) still printed `started` on the first tick and `live` on the second.

The codebase map's `symbols.json` is committed as `gen_map.py --write` rendered it, less the 28 entries of
`tools/runtime/preflight.py` (PINNED 2026-12-13), the untracked file TOOL-dWellOiledMachine-37 is building beside this
pass, so this commit's render names only the symbols its own tree holds.

Owed to the main loop:
- the spec's status header to CLOSED, dated 2026-12-13: scratch-guard refused this builder's status edit, since the
  orientation card routes TOOL-dWellOiledMachine-37 and admits a status edit from the main loop or the routed unit's
  builder only.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: the four plants against the tick staged back to 6 S2's
  start-unless-`yes` with no claim (double-tick reads two `started`; unknown-probe starts one). AC2 is already green
  at unit 6's tick, which passed the image, so its RED needs the image argument removed as well.
- the legs §7 names: `unattended kit gate`, `spec tokens`, `memory hygiene`, `runtime selftest`; the unattended kit's
  suites are waived for this build's landing (README rule 8).
- `help/runtime.md`'s supervisor section naming the claim and the two new lines (`liveness unknown · not started`,
  `starting elsewhere`), which §5 asks: the path is not in this pass's dispatch, and TOOL-dWellOiledMachine-37,
  building beside this pass, holds it in its write set.
