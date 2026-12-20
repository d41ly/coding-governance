# TOOL-dWellOiledMachine-3 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-3
**Caused-by:** TOOL-dWellOiledMachine-3

No merge bar and no self-test suite ran in this pass. Each criterion was observed through
`tools/runtime/lifecycle_fixture.py --case <name>`, the unit's own fixture, over scratch worlds under `%TEMP%`, on
node a (win32), with this pass's change applied. Each world is `owner_fixture.World`, a bare remote and the clone
`a` as session `o48-s1` on fleet tag `a`, plus the clone `b` as session `w18-b` on fleet tag `b`, each with a
scratch `GOV_NODE_HOME`. No world touched this repository's refs, mailbox or node home. The base was `bcf4f429`,
on 2026-12-15. <!-- PINNED 2026-12-15 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- S1: the owner's terminal is planted in the fixture. A win32 node has no pseudo-terminal to give a child, so the
  `--child` form sets `profile.check_terminal_proof` to answer `tty-cli`, or to answer none.
- S3: `--abort` needs a halt code, and the spec names none. The close passes `repo-state-out-of-mandate`, since the
  owner's withdrawal takes the build out of the mandate its run held. `--abort` also reads the two agent
  attestations `keepalive-reaped` and `parked-surfaced`. An unattested run refuses the withdrawal with the driver's
  own line, and the fixture's run-state files carry both attestations, as a run attests them before it ends.
- S3, S5: `--hold`, `--abort`, `--quiesce` and `--unlease` stage what they write. The card's snapshot and
  `loop_transition.py record` each refuse a staged index. So after each verb, the command commits what is staged
  under the build folder as `life(<slug>): <verb> · <id>`.
- S5: `--abort` releases the build lease, and `--quiesce` and `--unlease` admit only its holder or an owner's
  terminal. So the close takes the build lease again where it reads absent or `released`, before `--quiesce`. The
  same step serves the wake on a build no lease holds.
- S3: the build's state, which `--from` needs, is read from the `Gov-Transition` trailers on HEAD's history. A
  build with no move reads `planning`. B20's `prior` is the `from` of the move into `paused`. `--witness` is
  `HEAD`, which the transition writer resolves.
- S5, AC4: the transition writer admits no `by` field, since `by` is not in `TRANSITION_FIELDS`. T5 is recorded
  without it, and the supersession's `by` is carried by its request on `refs/gov/life/<slug>`.
- S6: the kickoff engine is found as the loop kit's transition writer finds it: through the inline resolver from
  this kit, else the one file of that name the repository tracks.
- S7: a close still waiting re-declares its `owner-request` wait under the record id `<request id>.<UTC second>`.
  The first wait's cadence lease `run/wake/<wait id>` lands after its wake, and a wait keyed again by the same
  request would carry the same wait id, so it would never wake again.
- S8: a `session` override is in force for its session on its own build. Read alone, S8 would put it in force for
  every build that session asks about, and AC6 says another build reads the override only under `repository`.
- S8: `read_breakpoints` takes the runtime kit's answer only where it is one of the `[[attendance]]` rows' values.
  Otherwise, and where the runtime kit does not resolve, the policy read's value stands.
- S11: the builds are `fxLife`, `fyLife` and `fzLife`, because the slug grammar refuses `fx`. The close cases copy
  the tracked files of the memory-tree, loop, runtime, policy, unattended and playbook kits, and the kickoff
  engine's folder, into the clone at the paths this repository tracks them under. The record door, the card's
  record writer and the build anchor each resolve their kits inside the tree they write in.
- S3: `resume` does not run `--resume` on a HELD run. `verb_resume` on a HELD record is `run_takeover`, which
  refuses a blank `--keepalive-id` with check 59, and an owner's terminal holds no keepalive, as S3 itself says of
  the hold. A made-up id would lease the slug to a job that does not exist. So the request records B20 and wakes the
  pause wait, which AC2 observes, and prints `life — run.resume · <slug> · held · its driver resumes it with
  --resume <slug> --keepalive-id <id>`. The hold `--until owner` is a condition the driver reads as met, so the
  session that will drive the run releases it. The pause-ceiling case first observed this as a FAIL: `UNATTENDED
  check 59 FAILED — a take-over is a change of driver …`.
- Ask KICK-dKeptSession-92: `write_mail_post` refuses a post with no `CLAUDE_CODE_SESSION_ID`. The fixture sets a
  session id on each node, as `owner_fixture.py` and `waits_fixture.py` do.

Found, and not this unit's to change:

- AC3's notice: `notify_dependents` posts the `withdrawn` notice on the withdrawn build's own mail ref, and
  `--unlease` then prunes that ref. So after the close, the dependent's mailbox no longer holds the notice. Its
  copy stands as a `mailbox-message` record in the build folder. The fixture observes the notice as posted
  (`notify — fxLife · withdrawn · 1 dependent(s)`) and as copied. The read AC3 states needs the notice kept past
  the prune, which is TOOL-dWellOiledMachine-48's post or TOOL-dWellOiledMachine-58's prune to change.
- AC3's title: `loop_transition.py mail-records` writes every message the build wrote `State: undisposed`, acked or
  open, under one title shape. No record is titled `undisposed at close` apart from the others. The fixture
  observes the open message copied `undisposed` before the prune.

Observed, each case under its own world. CASE_BOUND_S 1200 bounds a case's wall clock and VERB_BOUND_S 600 bounds
each verb; both are constants of the fixture. <!-- PINNED 2026-12-15 -->

**Evidences:** TOOL-dWellOiledMachine-3
- AC1 `--case request-record`, 64 s: with no proof, `pause` exited 2 with a `life — proposal` and no life ref. With <!-- PINNED 2026-12-15 -->
  the proof, the tip of `refs/gov/life/fxLife` carried `verb: pause`, and `requests fxLife` printed it.
- AC2 `--case pause-ceiling`, 271 s: the pause declared its `pause` wait. Two sweeps past the ceiling raised one <!-- PINNED 2026-12-15 -->
  `owner item owner-write fxLife <wait id>` with the options `resume+withdraw+stay-paused`. `owner_items decide` past
  `run.owner-deadline` parked it, read `acked`, with the build lease `released`. `resume fyLife` before the
  ceiling exited 0, the wait read `woken`, and no item was posted.
- AC3 `--case withdraw`, 440 s: the close exited 0 and printed its snapshot before any mail ref was pruned. The <!-- PINNED 2026-12-15 -->
  dependent `fzLife` was sent one `withdrawn` notice, whose copy is a `mailbox-message` record. At least three
  `mailbox-message` records were written, with the open one `State: undisposed`. Every lease of the build read
  `withdrawn`, and the transition record names `withdrawn` on `item.life.close`.
- AC4 `--case supersede`, 294 s: T5 was recorded and the request carries `by: fyLife`. `--case queued-replay`, <!-- PINNED 2026-12-15 -->
  388 s: the queued claim's flush printed `yield`, the build lease still read `withdrawn`, and an acquire over it <!-- PINNED 2026-12-15 -->
  was refused `tombstone`.
- AC5 `--case unleased-withdraw`, 366 s: `withdraw` printed `life — requested` and wrote no tombstone. The next <!-- PINNED 2026-12-15 -->
  sweep closed the build under `run/wake/<wait id>`, and a second sweep ran nothing (`woken 0`).
- AC6 `--case attend-session` (43 s), `attend-build` (49 s) and `attend-repository` (48 s): the writer, another <!-- PINNED 2026-12-15 -->
  session and another build read, in that order, `confirm-steps, unattended, unattended`;
  `confirm-steps, confirm-steps, unattended`; and `confirm-steps, confirm-steps, confirm-steps`. `unattend`
  read `unattended` back each time. A direct probe of `breakpoints.read_attendance_override` over a build-scope
  world read `unattended` before the override and `confirm-steps` after it, and kept the policy value where the
  answer is not one of the known values.
- AC7 `--case supersede-no-by`, 11 s: exit 2 naming `--by`, and no life ref. <!-- PINNED 2026-12-15 -->
- AC8 `--case witnesses`, 346 s: before the close, `witness fxLife item.life.close` printed `not witnessed` and <!-- PINNED 2026-12-15 -->
  exited 1. With `fyLife`'s `withdrawn` move recorded and its build lease live, `witness fyLife` printed `not
  witnessed` and exited 1. After the close, `witness fxLife` exited 0.
- AC9 `grep -n "attendance.scope" runtime.md`, run in `help/`, and `flow.wait-ceiling`: the grep named line 1641, inside the section `## Lifecycle requests:
  pause, resume, withdraw, supersede, attend and unattend`. The page names each of the six verbs as `python
  lifecycle.py <verb>`, and names `flow.wait-ceiling` three times. <!-- PINNED 2026-12-15 -->

The arm's RED, observed once per plant in this pass:

- `scope-ignored` on `attend-session`: FAIL, since the writer, another session and another build each read
  `confirm-steps`.
- `proof-ignored` on `request-record`: FAIL, since the pause with no proof exited 0, held the run and wrote its
  request.
- `no-pause-wait` on `pause-ceiling`, 180 s: FAIL on all four checks. No wait was declared, so no item was raised <!-- PINNED 2026-12-15 -->
  and nothing was parked.
- `no-snapshot` on `withdraw`, 352 s: FAIL, since the close printed no `snapshot —` line. The witness reads no <!-- PINNED 2026-12-15 -->
  snapshot, so `witnesses` does not red under this plant.
- `witness-ignores-leases` on `witnesses`, 338 s: FAIL on the build whose `withdrawn` move was recorded while its <!-- PINNED 2026-12-15 -->
  build lease was live, which the planted witness read as witnessed.
- AC4's queued replay and AC5's second wake are breaks in the unattended driver and in `waits.py`. They are staged
  there by whoever observes this arm, and this pass did not stage them.

Owed at the close, by the main loop:

- The §7 New arm, `tools/runtime/lifecycle_fixture.py`, is wired into no leg. Its close cases take 5 to 7 minutes
  each, so it is not in `tools/runtime/selftest.py`, as `owner_fixture.py` and `waits_fixture.py` are not.
- The legs §7 names: `unattended kit gate`, `memory hygiene`, `python resolver`, `lexicon naming predicates`,
  `spec tokens`, `runtime selftest` and `runtime points registry`. The record-kinds leg, which reads the two rows
  this unit adds, is owed too. Its `check_row` was run directly over `lifecycle-request` and `attendance-override`,
  and each returned no finding.
- `lexicon naming predicates` ran in this pass: OK at `VERB_OFFENDER_PIN` 1476.
