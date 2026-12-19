# TOOL-dWellOiledMachine-6 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-6
**Caused-by:** TOOL-dWellOiledMachine-6

The builder ran no merge bar, no self-test suite and no gate leg in this pass except the naming lexicon, whose run
printed `lexicon OK` once the supervisor's eight new names were re-spelled with declared verbs (`run_beat`,
`read_live_act`, `run_act_kill`, `run_exits`, `add_candidate`, `run_exit_wait`, `run_stub_wait`, `remove`). The
criteria were observed on 2026-12-08 at the pass's base `c77bfa06f`, over the pass's working tree, by `python
tools/runtime/supervise.py --fixture --plant <case>`, each case over a fresh scratch install under the host temp
directory: a bare remote, a clone holding a copy of the runtime kit, the tick and its library, stand-ins for the
driver (`--claims`, `--lease status`, `--beat`), the loop kit's position engine, the policy and playbook kits, and a
stub `claude`, `schtasks` and `crontab` first on PATH. The whole fixture printed 18 ok lines and `supervise: PASS —
0 failed` (PINNED 2026-12-08), twice.

Folded by M3, none a design change:
- S11 names no verb by which `resume-tick.sh` reaches `build_act_launch`: a thin entry, `python supervise.py
  resume-argv <slug> <session> <payload file>`, prints the argv NUL-separated, reached through
  `resolve_runtime_kit` as the tick reaches the kit's other Python (the brief's fold). It refuses a backend other
  than `headless`, since `in-session` wraps the text in a Workflow call and that is no resume. No new file.
- The tick's launcher keeps `GOV_SESSION_KIND=machine` and does not export `GOV_ACT`, so TOOL-dWellOiledMachine-77's
  binding of a tick resume stays `owner: machine`; `build_act_launch` still writes the resume's pending record.
- The tick writes the supervisor's pid file with the launcher's pid as it starts it, and the supervisor rewrites it
  with its own, so a tick inside the supervisor's start reads `live` rather than starting a second one (AC1).
- A key whose relaunch was refused or capped launches nothing more, and the position engine's answer does not
  re-launch a key the same beat's relaunch took, so the cap holds against an engine still answering the item.
- S8's rows: `commands` names the `command:<name>` actors each serves (`deploy.land`, `deploy.record`,
  `test.verdict`); argv tokens `{python}`, `{prefix}` and `{tool}` (a row's `kit` and `anchor` through
  `resolve_kit_dir`) spell no kit path; the lander's probe is `git merge-base --is-ancestor HEAD
  refs/remotes/origin/HEAD`, which reads the tracking ref and does not fetch.
- S10's rows ride the act's JSON result as `shared_rows`, `{"path", "row"}`; a path that is no shared record by
  `workspace.scan_shared_records`, absolute, or climbing with `..` is refused.
- `reap.py --kill` refuses a pid outside its declared roots; the fence then falls to the tree kill, since a fenced act
  must not outlive the beat.
- S9 reads `resetsAt` as epoch seconds, the integer `extract.py#_scan_assistant` reads.
- `build_act_launch` refuses a `resume` that is no session id (`SESSION_RE`), so a flag can never ride into the argv
  as the id: `resume-argv tRun --dangerously-skip-permissions` exited 2 naming it.

**Evidences:** TOOL-dWellOiledMachine-6
- AC1: `--plant start`: the first tick printed `supervisor — fx · started · adopted 0 · killed 0`, the second
  `supervisor — fx · live` and no `started`.
- AC2: `--plant host-unregistered`: under `run.host = os-scheduler` with the stub `schtasks` answering not registered
  the tick printed `supervisor — fx · not started: run.host os-scheduler not registered` and no pid file appeared;
  under `requesting-node`, registered, it printed `started`.
- AC3: `--plant one-act`: two beats left one stub launch and one `act-launch` line for the instance key; its argv
  carried one `--settings` and none of `--dangerously-skip-permissions`, `--allow-dangerously-skip-permissions` or
  `--permission-mode`. An act whose stub committed with no `commit-msg` witness journaled `act-exit` with
  `witness=missing`.
- AC4: `--plant relaunch-fresh` and `relaunch-resume`: the second launch's argv carried no `--resume` under `fresh`,
  and `--resume <the first act's session>` with no `--session-id` under `resume`; at `RESUME_ATTEMPTS=2` the third
  death journaled `relaunch` with `cap reached` and three launches stood. `--plant limit`: a stall line whose
  payload's `quotaLimits` read `rejected`, resetting in an hour, journaled one `limit-hold` and launched nothing.
- AC5: `--plant takeover`: with the lease's epoch moved to 5 the beat returned 3, the act's stub was dead and one
  `act-killed` line carried `reason=fenced`.
- AC6: `--plant kill-restart`: over a live act planted with its ledger row and no live supervisor the tick printed
  `started · adopted 1 · killed 0` with one stub session alive; with a second live candidate planted under epoch 3
  it printed `adopted 1 · killed 1` and one session remained. One earlier run of this case printed `resume-tick:
  REFUSED — <clone> is not a git repository` on its first tick; every later run's first tick held, and the cause was
  not found. Another run read two sessions alive just after the kill; the case now polls the kill's settling.
- AC7: `--plant adapters`: `--check-adapters` over a planted file exited 1 naming `noclass · no class` and `noprobe ·
  a reconcile row with no probe`; the shipped lander row, its probe finding the sha held, printed `witnessed by its
  probe, not run`, and the planted `push-main.sh` wrote no marker. `--check-adapters` over the shipped
  `points.toml` printed `3 command adapter row(s), 0 refused`.
- AC8: `--plant shared-row`: the supervisor's commit touched `memory/DECISIONS.md` alone and its message carried
  `Pass: none`.
- AC9: `grep -c -- "--dangerously-skip-permissions" tools/unattended/resume-tick.sh` printed 0. The tick over a
  scratch STALE run printed `resumed · attempt 1 · out <path> (dry-run)` under `--dry-run`, and without it launched
  the stub with `-p <payload> --output-format json --settings {...} --resume <session> --max-turns 40`.
- AC10: `grep -n "run.host\|runtime.relaunch\|reconcile" help/runtime.md` named each term in the new section "The
  supervisor"; `python journal.py write act-adopt act=act-0a1b2c3d4e5f` exited 0 in a scratch repository, and an
  unknown class exited 2 naming `JOURNAL_CLASSES`.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: `supervise.py --fixture`'s cases against a tick with `run_reconcile`
  removed (AC6 reads two sessions) and a supervisor with its fence read removed (AC5's act survives).
- the legs §7 names: `unattended kit gate`, `spec tokens`, `memory hygiene`, `runtime selftest`, `recall floor`,
  `recall floor arms`, `runtime points registry` and `commit-keys selftest`; the unattended kit's suites are waived
  for this build's landing (README rule 8), and `resume-tick.test.sh`'s two AC1 flag assertions are re-pointed to
  `build_act_launch`'s argv, its kit copy now holding the runtime and policy kits that argv needs. With the runtime
  kit found, the journal prune's `journal —` line reaches the tick's stdout, so the suite's four whole-output line
  counts (AC1, AC12, AC14, U13) now count `resume-tick: ` decision lines; the suite's first run at the close is
  where these re-points are observed.
