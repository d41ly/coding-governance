# TOOL-dWellOiledMachine-34 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-34
**Caused-by:** TOOL-dWellOiledMachine-34

This pass ran no merge bar and no self-test suite. The only gate leg it ran was the naming lexicon's
`--suggest`, and that returned OK for every new name once `count_health_lines` was renamed to
`measure_health_lines` and `pm_ev` to `measure_pm_events`. The criteria were observed on 2026-12-13
(PINNED 2026-12-13) at base `44927363`, from the worktree root. The tools were the unit's own CLI
(`python tools/runtime/trace.py --fixture`) and probes of the changed code. Their scratch files sat
under the session scratchpad, and their scratch git repositories under `%TEMP%`.

The four `New arm:` lines of section 7 were written but not run. Two kinds of observation are owed to
the main loop at the close: each arm's RED-first observation, and the legs section 7 lists.

**Evidences:** TOOL-dWellOiledMachine-34
- AC1 — `python trace.py trace <key>` — `python tools/runtime/trace.py --fixture` ran each event's
  one `trace` or `why` call and printed `trace: ok` for four checks. The commit's trace names its act
  and session. The refusal's why chain reaches the act's item, its unit and the unit's ask. The other
  node's transcript row reads `not-local: node b`, and the old stall row reads `pruned`. The fixture
  checked every row it printed for an empty cell, and took about 9 s. (PINNED 2026-12-13)
- AC2 — `trace — 15 earlier row(s) beyond trace.rows 60` — with the planted `trace.rows = 60` and
  75 events, the same fixture printed that cut line and 60 rows (`trace: ok · AC2 trace.rows 60 over (PINNED 2026-12-13)
  75 events prints 60 rows and says the cut`). Under `all` it printed all 75. A key with a leading dash (PINNED 2026-12-13)
  was refused.
- AC3 — `last-stall:` — before `stall-recorder.js` was re-pointed, the fixture's AC3 check printed
  FAIL: no stall line was written. After it, the check printed `trace: ok`: one `class=stall` line in
  `runtime.log`, keyed `session=`, and no `stall.<slug>.log`. A seeded `adopt-unattended.test.sh`
  fixture held the runtime kit's journal and the memory-tree kit. In it, `unattended.sh --liveness
  fxFix` printed `last-stall: none`. After one payload through the copied hook, it printed
  `last-stall: v=1 t=… p=runtime ev=once class=stall session=11111111-2222-3333-4444-555555555555
  slug=fxFix error=rate_limit`, and no `.git/unattended/` existed. A linked worktree's stall was read
  from both checkouts, one journal. Over a fixture where `runlog` was a file, the hook printed
  `stall-recorder: journal-unwritten — …` and exited 0.
- AC4 — `check_line` — in a scratch clone, the shell block wrote a line under
  `GOV_ACT=act-0123456789ab` and the Python block one with neither variable set. Both are in
  `<common>/runlog/health.log`, and `check_line` admits each. `journal.py read --producer health | cut
  -f3-` printed `p=health|ev=once|class=hookspath-set|source=check-wiring|act=act-0123456789ab|detail=a
  b c` and `p=health|ev=once|class=tree-killed|source=reap|session=none|detail=c d\\e`.
  `render_health_cell` was cut from `manifest-check.sh` and run over a scratch clone. With three
  grammar-v1 lines and one refused line, it printed `health — 2 in the last 24h of 3 logged ·
  check-wiring hookspath-set ×1 · run-gates retry-passed ×1 · 1 unreadable`. `sorted(PRODUCER_FILES)`
  from `journal.py` and from `runlog_lib.py` both printed `['driver', 'gates', 'health', 'pushes',
  'runtime']`. The README paragraph names five files and `health.v0.log`.
- AC5 — `render_model_json` — `tools/runlog/*.py` was copied alone into a scratch dir, with no
  memory-tree kit beside it, once at HEAD and once from the working tree. Each copy's
  `build_run_model(<worktree>, "aBatchedArm")` was rendered. The two renders differ only in the
  measured `wall_s` (1.712 against 1.751). The `timeline_py` copies (`trace.py`, `model.py`) compared
  identical, and so did the `session_glob_py` copies (`extract.py`, `trace.py`).
- AC6 — `grep -n "trace.rows"` — over `help/runtime.md` it found the section "Tracing a key: `gov
  trace`, `gov why` and `trace.rows`". The section names both verbs, the values `60`, `120` and `all`,
  `not-local: node <x>` and `pruned`. `grep -n "health.v0.log"` found the move and the reverse `mv`.
- AC7 — `python trace.py trace TOOL-dWellOiledMachine-34` — exited 0 in 6.4 s, its rows naming this
  unit's records. `python trace.py why TOOL-dWellOiledMachine-34` exited 0 in 0.38 s. Its last hop is
  `why — end · TOOL-dWellOiledMachine-62 · no record`.
- AC8 — `write_retired_health_log` — section 16 of `run-gates.test.sh` was cut out and sourced alone,
  with a counting `check_hv_value`. It printed `n=4 fail=0`: the old file reached
  `runlog/health.v0.log` unchanged with none left at the top, and a second run and a both-names run
  moved nothing. `grep -n -A4 'name = "health-logs"'` shows `home = "<git-common-dir>/procmon-stamp"`,
  and the row's writer is `procmon-hook.js`. `python tools/memory-tree/record_kinds.py --write`
  printed `record-kinds: region current`. `git diff --exit-code -- tools/memory-tree/HYGIENE.template.md`
  exited 0. The `health-logs` line of `memory/HYGIENE.md` equals the template's.
- AC9 — `resolve_home(<clone>)[0]` — after a health line was written in a scratch clone,
  `tether.resolve_home` printed that clone's git common dir. It matched under normcase and realpath,
  and does not end in `runlog`.
