# TOOL-dWellOiledMachine-46 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-46
**Caused-by:** TOOL-dWellOiledMachine-46

No merge bar and no self-test suite ran in this pass. Each criterion was observed through
`tools/runtime/progress_fixture.py --case <name>`, the unit's own fixture, over scratch worlds under `%TEMP%`, on
node a (win32), with this pass's change applied. Each world is `lifecycle_fixture.LifeWorld`: a bare remote, the
clone `a` as session `o48-s1` on fleet tag `a` and the clone `b`, each with a scratch `GOV_NODE_HOME`, plus a `bin`
first on PATH holding the stub `claude`. No world touched this repository's refs, mailbox or node home. Cases ran
up to six at a time on one machine, so each wall clock below is a loaded one. The base was `e9e30805`, on
2026-12-15. <!-- PINNED 2026-12-15 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- §10 cites `runtime.no-progress` at `tools/policy/catalogue.toml@e2b2532a:451`; the row is at line 491.
- S6, F1: the spec names B8's item `item.design.reentry` and B16's `item.test.route`. `tools/loop/loop.toml` rows
  B8 and B16 carry `item.build.unit-pass` and `item.test.attribute`, each on outcome `spec-wrong`, and B17
  `item.deploy.current` on `stale`. `loop_transition.py record` refuses a move whose item is not its row's, so the
  route records the row's own item. In `planning`, `designing` or with no move yet, the route is the draw alone:
  `budget.py draw --cause re-dispatch --item <the instance's tag>`, its exit 3 a draw made.
- S1, AC5: an act's commit that no `commit-msg` hook witnessed is activity. The `unit-commit` column is the
  workspace's new head only where the exit reads `witness=ok`, and the `witness` column is the newest commit since
  the act's launch that carries a `Gov-Transition` trailer naming the build.
- S2: the findings digest is the first 12 hex digits of the SHA-256 of the return's `structured_output.findings`
  in canonical JSON. The rule is `structured_output.rule` of a return whose `outcome` is `refused`, the role return
  shape. An item's first digest is not new, and "the act before" is the last `exit` row of another act.
- S3: the stalled count counts rows, so a reaped act whose exit is read at the next beat counts twice, the risk
  §5 accepts. AC4's ledger read `reap exit relaunch reap routed`.
- S4, F2: a row's `wait` column is read when the row is written: any `open` wait of the build inside its deadline,
  from the cached wait refs, the deadline read by the sightings driver's `deadline` verb. The verb's `wait` arm
  renews whenever such a wait's declaration commit is the witness. The hourly bound, `WAIT_RENEW_SECONDS`, is the
  supervisor's, since a lease record holds no "last renewed on a wait" to read.
- S5: the node tick's `derive_attempts` counts the sidecar's lines since the run worktree's last commit, which is
  its witness. `write_claim_beat` and the fence beat already wrote `renews: no` with no new transition, so neither
  changed.
- S10: the build is `fxProg` and its unit `TOOL-fxProg-1`, because the slug grammar refuses a two-letter slug.

Found, and not this unit's to change:

- `tools/unattended/PROTOCOL.template.md` line 489 still describes `RESUME_ATTEMPTS` as consecutive, since the last
  move. The file is outside this unit's declared paths.
- The replay over the repository's 40 run records marked 7 instances, all 7 false positives. `DETECTORS_ROUTE` <!-- DERIVED -->
  stays False (F3). S4's `--write` record of it is not in this commit: the commit hook's check 49 refused it as a
  path the pass did not declare, and this pass may not widen its declaration. The main loop widens the
  declaration and runs `python tools/runtime/progress.py replay $(git ls-files
  'memory/builds/*/build/*-runlog-*.md') --write` at the repository root, or commits the copy this pass wrote.

Observed, each case under its own world. CASE_BOUND_S 1200 bounds a case's wall clock and ACT_BOUND_S 120 each
act; AC7's wait has a 240 s deadline and a 45 s renewal interval; all are constants of the fixture. <!-- PINNED 2026-12-15 -->

**Evidences:** TOOL-dWellOiledMachine-46
- AC1 `--case transcript-loop`, 278 s: under RESUME_ATTEMPTS 3 the key was launched four times, three `relaunch` <!-- PINNED 2026-12-15 -->
  rows and one `relaunch · cap reached` line, then `progress — fxProg · routed · ... · B8 building ·
  item.build.unit-pass spec-wrong · relaunch-cap · transition — fxProg · building → designing`. The move's commit
  carries `item=item.build.unit-pass` and its run-state draw `route-back`; no `held-at`, no park, no owner item.
  Its first run, 327 s, failed this one check, which read the move's message alone; the draw is a run-state line, <!-- PINNED 2026-12-15 -->
  so the check now reads the move's patch.
- AC2 `--case repeat-raised`, 188 s: four `repeat · of=digest` lines; none `no-progress` after four acts; one <!-- PINNED 2026-12-15 -->
  `no-progress · count=5 · route=none` at the fifth.
- AC3 `--case exact-count`, 106 s: no `no-progress` line after the second act; `no-progress · count=3 · <!-- PINNED 2026-12-15 -->
  route=none` at the third.
- AC4 `--case reaped-twice`, 309 s: two `act-killed · reason=act-ceiling` lines; the ledger read `reap exit <!-- PINNED 2026-12-15 -->
  relaunch reap routed`, the route `B8 building · reaped-twice`; two `act-launch` lines for the key.
- AC5 `--case active-loop`, 218 s: acts that commit with `--no-verify` and write transcripts; the beats wrote five <!-- PINNED 2026-12-15 -->
  lease records, each `renews: no`, and `--claims` read `fxProg` `stale`.
- AC6 `--case red-pushes`, 215 s: three `--lease fence build` beats pushed with `--force-with-lease`, each <!-- PINNED 2026-12-15 -->
  `renews: no`, among seven lease records all `renews: no`; two `repeat · of=digest` lines; `--claims` read
  `stale`. <!-- PINNED 2026-12-15 -->
- AC7 `--case wait-exempt`, 315 s: under `runtime.no-progress` 2, the three acts inside the 240 s deadline each <!-- PINNED 2026-12-15 -->
  named the wait and no `no-progress` line named them; the lease renewed on the wait's declaration commit at 40,
  118 and 164 s, gaps 78 and 46 s; past the deadline the next act's row named no wait and counted, and no renewal <!-- PINNED 2026-12-15 -->
  followed. Its first run, under a 75 s deadline on a machine running six cases, read its first act's exit past <!-- PINNED 2026-12-15 -->
  the deadline and failed two checks; the case now places each row by its time and the deadline is 240 s. <!-- PINNED 2026-12-15 -->
- AC8 `--case journal-only`, 179 s: one `no-progress · count=3 · route=none`, no back move, no `routed` row. <!-- PINNED 2026-12-15 -->
- AC9 `--case replay`, 0 s, runs the verb `python progress.py replay` calls, `run_replay`, over two planted run <!-- PINNED 2026-12-15 -->
  records: one would-be `no-progress` instance, `TOOL-fxRe-1` at count 3 of 4 acts, marked a false positive since
  its spec reads `CLOSED`, totals `2 record(s) read of 2 · 1 instance(s) marked · 1 false positive(s)`. Its first
  run read no record, since the verb opened a relative path from the working directory; it now opens it under the
  repository. Over this repository's 40 run records, `python progress.py replay --write` marked 7, all false <!-- DERIVED -->
  positives.
- AC10 `grep -n "runtime.no-progress" runtime.md`, run in `help/`: line 1699, the section `## Progress: the <!-- PINNED 2026-12-15 -->
  ledger, runtime.no-progress, the lifetime relaunch cap and leases.renewal: progress`; the page names
  `leases.renewal` twice and `leases.expiry-hours` twice. <!-- PINNED 2026-12-15 -->

The arm's RED, observed once per plant in this pass:

- `closed-ignored` on `replay`, 0 s: FAIL, `TOOL-fxRe-1` marked `a true stop`. <!-- PINNED 2026-12-15 -->
- `detectors-route` on `journal-only`, 236 s: FAIL on both checks, `route=producer` and one back move. <!-- PINNED 2026-12-15 -->
- `activity-counts` on `exact-count`, 186 s: FAIL, since no `no-progress` line followed the third act. The plant <!-- PINNED 2026-12-15 -->
  reads every act row as new, since every stub act writes its transcript; it does not stage a transcript-only
  reset apart from a commit. On <!-- PINNED 2026-12-15 -->
  `active-loop` it wrote `renews: yes` lease records at 160, 281, 392 and 495 s, then overran its 580 s bound <!-- PINNED 2026-12-15 -->
  before printing a verdict; that run was skipped, not re-run.
- `relaunch-reaped` on `reaped-twice`, 424 s: FAIL on two checks: seven reaps, each relaunched, and seven <!-- PINNED 2026-12-15 -->
  `act-launch` lines, until the relaunch cap routed the instance.
- `wait-counted` on `wait-exempt`, 315 s: FAIL, since the acts inside the deadline journaled `no-progress` at <!-- PINNED 2026-12-15 -->
  counts 2 and 3. AC7's other red, a wait past its deadline that renews, has no plant here.
- AC6's break, a fence beat that renews, is a break of the unattended driver's `write_fence_beat`. It is staged
  there by whoever observes this arm, and this pass did not stage it.

Owed at the close, by the main loop:

- The §7 New arm, `tools/runtime/progress_fixture.py`, is wired into no leg: its cases take three to five minutes
  each, so it is not in `tools/runtime/selftest.py`, as `limits_fixture.py` and `graph_fixture.py` are not.
- The legs §7 names: `unattended kit gate`, `memory hygiene`, `python resolver`, `lexicon naming predicates`,
  `spec tokens`, `driver populations`, `scratch-guard self-test`, `tier2-review self-test`, `runtime selftest` and
  `runtime points registry`. `supervise.py --fixture` was not run in this pass; every beat and exit it drives now
  also reaches the progress ledger, `read_open_wait` and, past the cap, the route, so the runtime selftest that
  runs it is the observation owed. `resume-tick.test.sh` is waived for this build (README rule 8), and the tick's
  attempt count since the last commit is observed by no case here.
- Branches no case reaches, named by the bug-class checklist's `refusal-branch-with-no-arm`: the route's B16 and
  B17 rows and its draw-alone arm (every routing case plants `building`), its three `not routed` lines (the state
  unread, no route from the state, the verb refused), `read_no_progress`'s fallback to 3, `read_open_wait`'s
  `waits unread` line, and the replay's `unread` record line.
- `lexicon naming predicates` ran in this pass: OK at `VERB_OFFENDER_PIN` 1480. <!-- PINNED 2026-12-15 -->
