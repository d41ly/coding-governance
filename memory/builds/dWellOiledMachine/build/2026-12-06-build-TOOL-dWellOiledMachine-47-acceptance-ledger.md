# TOOL-dWellOiledMachine-47 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-47
**Caused-by:** TOOL-dWellOiledMachine-47

No merge bar and no self-test suite ran in this pass. Each criterion was observed through
`tools/runtime/limits_fixture.py --case <name>`, the unit's own fixture, over scratch worlds under `%TEMP%`, on
node a (win32), with this pass's change applied. Each world is `lifecycle_fixture.LifeWorld`: a bare remote, the
clone `a` as session `o48-s1` on fleet tag `a` and the clone `b` as session `w18-b` on fleet tag `b`, each with a
scratch `GOV_NODE_HOME`, plus a `bin` first on PATH holding the stub `claude`, `schtasks` and `crontab`. No world
touched this repository's refs, mailbox or node home. The base was `60e62966`, on 2026-12-15. <!-- PINNED 2026-12-15 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- S10: the build is `fxLimit` and its unit `TOOL-fxLimit-1`, because the slug grammar refuses `fx`.
- S2: a unit lease's `--claims` row is named `<slug>/unit/<id>`, not `<slug>/<id>`. The hand-over reads the unit id
  after `/unit/`. AC2 first observed this as a FAIL: `lease not written — 'unit/TOOL-fxLimit-1' is not a legal
  one-segment ref name`.
- S1: the wait's record id is the act holding the limit, and `none` where no act of this supervisor names the
  stalled session. A hold is declared once: a later stall line with another reset keeps the first deadline, since
  the ceiling bounds the hold, not one reset. The seconds are `int(hours × 3600)`, since `waits.py` takes whole
  seconds.
- S2: this node's fleet tag is read through `waits.read_node`, the sourced driver's `resolve_fleet_tag`, which
  honours `GOV_NODE` as the lease writer does. `profile.resolve_repo_fleet_tag` does not.
- S5: the tickets are read with `slots.read_queue`, the list `admission.py status` prints, in this process. A
  ticket's wait starts at the epoch its name carries. "No slot released in that time" is a reservation the
  supervisor saw at an earlier beat that has since gone, which restarts the wait's clock. The line is keyed `act=`
  for a driver's ticket and `session=` for a session's, and carries `ticket=`, which keeps it to one per ticket
  across a restart.
- S6: the nested branch is taken by a call with `origin` `hook`, no resumed ticket, and `GOV_ACT` in the calling
  process's environment. A driver's or an executor's call never takes it. A charge writes the call's `run` as the
  slot's `agent`, behind an exclusive `claim`, so a fan counts the spawns an act made. A refusal returns
  `("refused", <act>)` and prints its line on stderr.
- S7: the restart count is the starts already in the last hour, so the start it would make is the `n + 1`th. AC8's
  `stopped: 4 restart(s) in an hour` is the start after four. The owner item is raised at each stopped start, and
  the mailbox's duplicate check keeps it to one per `<slug>@<UTC hour>`.
- S8: `position.py` exits 2 on `invalid-input` and still prints its JSON, so the supervisor reads the JSON whatever
  the exit. The path is the first path in the answer's reason, named from the clone's top where it is inside it.
- S10: AC7's six acts each hold a reservation of two, planted as an adopted act's is, with no limit check, so the
  ledger stands at twelve slots under a limit of six. AC8's crash loop is three starts planted in `fxLimit.starts`
  within the hour and a fourth started by the tick and killed.

Found, and not this unit's to change:

- A nested refusal reaches `inflight.run_spawn_hold` as an outcome other than `held`. The hook denies the call,
  exit 2, and its stderr carries the refusal line, then the hold's own lines, which say the call still waits its
  turn. That wording is TOOL-dWellOiledMachine-43's pack.
- The in-flight ledger's start for a nested agent claims a slot of its own beside the charge, since the charged slot
  is owned by the act, not the session. That is TOOL-dWellOiledMachine-43's claim.

Observed, each case under its own world. CASE_BOUND_S 1800 bounds a case's wall clock, VERB_BOUND_S 600 each verb
and NESTED_BOUND_S 60 the six nested acts together; all are constants of the fixture. <!-- PINNED 2026-12-15 -->

**Evidences:** TOOL-dWellOiledMachine-47
- AC1 `--case wake-loop`, 762 s: the beat declared `wait — limit-hold · none · fxLimit`, the sweep past the <!-- PINNED 2026-12-15 -->
  ceiling printed `hand-over — fxLimit · 1 lease(s) released`, the build lease read `released`, and the
  supervisor's next beat printed `lease ended · exit`. Each of 115 firings of `unattended.sh --resume fxLimit` <!-- PINNED 2026-12-15 -->
  printed `resume — fxLimit · handed over at runtime.hold-ceiling: nothing to resume on this node`. The tick started
  no supervisor, no `act-launch` line was written, and the run-state file kept `phase: RUNNING` with no `held-at`.
- AC2 `--case mid-unit`, 97 s: with clone a holding `fxLimit/unit/TOOL-fxLimit-1`, the sweep printed `2 lease(s) <!-- PINNED 2026-12-15 -->
  released`, the unit lease read `released`, and `--lease acquire unit fxLimit TOOL-fxLimit-1` on clone b printed
  `take · epoch 2`. <!-- PINNED 2026-12-15 -->
- AC3 `--case take-over`, 80 s: `--lease acquire build fxLimit` on clone b printed `take · epoch 2`, and the lease <!-- PINNED 2026-12-15 -->
  read `fxLimit/build b w18-b live`.
- AC4 `--case ceiling-item`, 74 s: one `owner item hold-ceiling fxLimit none` was posted, and the second sweep <!-- PINNED 2026-12-15 -->
  printed `raised 0` with still one item.
- AC5 `--case leaked-slot`, 32 s: the act held two slots; one beat killed it, journaled `act-killed` with <!-- PINNED 2026-12-15 -->
  `reason=act-ceiling`, and the ledger counted 0 slots for it.
- AC6 `--case attended-workflow`, 32 s: the beat left the attended session alive with its three slots. <!-- PINNED 2026-12-15 -->
- AC7 `--case nested-fan`, 21 s: six acts each admitted two nested spawns, every act exited 0, the queue held no <!-- PINNED 2026-12-15 -->
  ticket, and the first act's third to seventh spawns were refused `past its declared fan of 2`.
- AC8 `--case crash-loop`, 90 s: the first tick printed `supervisor — fxLimit · started`. After the supervisor <!-- PINNED 2026-12-15 -->
  was killed, the next printed `supervisor — fxLimit · stopped: 4 restart(s) in an hour` and started nothing, and
  one `owner item restarts fxLimit fxLimit@<hour>` was posted. A third tick posted none.
- AC9 `--case invalid-input`, 63 s: with the README's front matter unclosed, the beat printed `invalid-input · <!-- PINNED 2026-12-15 -->
  memory/builds/fxLimit/README.md · nothing launched` and posted one `owner item invalid-input fxLimit
  memory/builds/fxLimit/README.md`; the second beat posted none and no `act-launch` line was written.
- AC10 `--case admission-stall`, 46 s: one `stall` line named the ticket and `holders=<act>+<act>`, the two <!-- PINNED 2026-12-15 -->
  acts sorted, and the second beat wrote none.
- AC11 `grep -n "runtime.hold-ceiling" runtime.md`, run in `help/`: the grep named line 1584, the section `## The <!-- PINNED 2026-12-15 -->
  supervisor's waits: runtime.hold-ceiling, runtime.act-ceiling, runtime.restarts and invalid-input`. The page names
  `runtime.act-ceiling` 6 times, `runtime.restarts` 3 times and `invalid-input` 4 times. <!-- PINNED 2026-12-15 -->

The arm's RED, observed once per plant in this pass:

- `no-hand-over` on `ceiling-item`, 56 s: FAIL, since the sweep raised the wait and posted no item. <!-- PINNED 2026-12-15 -->
- `no-ceiling-reap` on `leaked-slot`, 67 s: FAIL on two checks: no `act-killed` line, and two slots still held. <!-- PINNED 2026-12-15 -->
- `reap-every-holder` on `attended-workflow`, 39 s: FAIL, since the attended session was killed and its slots <!-- PINNED 2026-12-15 -->
  released.
- `no-nested-branch` on `nested-fan`, 87 s: FAIL on all three checks. Every nested act queued past the 60 s bound, <!-- PINNED 2026-12-15 -->
  and a ticket stood in the queue.
- `invalid-input-journals` on `invalid-input`, 51 s: FAIL, since no item was posted. <!-- PINNED 2026-12-15 -->
- `stall-every-beat` on `admission-stall`, 50 s: FAIL, since the second beat wrote a second line. <!-- PINNED 2026-12-15 -->
- AC8's break, a tick with no restart count, is a break of `resume-tick.sh`. It is staged there by whoever observes
  this arm, and this pass did not stage it.

Owed at the close, by the main loop:

- The §7 New arm, `tools/runtime/limits_fixture.py`, is wired into no leg. Its wake-loop case alone took 762 s in <!-- PINNED 2026-12-15 -->
  this pass, so it is not in `tools/runtime/selftest.py`, as `owner_fixture.py`, `waits_fixture.py` and
  `lifecycle_fixture.py` are not.
- The legs §7 names: `unattended kit gate`, `memory hygiene`, `python resolver`, `lexicon naming predicates`,
  `spec tokens`, `driver populations`, `scratch-guard self-test`, `tier2-review self-test`, `runtime selftest` and
  `runtime points registry`. `supervise.py --fixture` was not run in this pass. Its limit-hold case
  now also reaches `waits.declare_wait` and `owner_items`, and every beat now also runs the act ceiling and the
  stall line, so the runtime selftest that runs it is the observation owed.
- `lexicon naming predicates` ran in this pass: OK at `VERB_OFFENDER_PIN` 1478.
