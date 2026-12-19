# TOOL-dWellOiledMachine-90 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-90
**Caused-by:** TOOL-dWellOiledMachine-90

No merge bar and no self-test suite ran in this pass. The only gate leg run was the naming lexicon
(`python tools/lexicon/lexicon.py --check` printed `lexicon OK`, and `--suggest <name> --as py.function` printed `OK` for
`run_plant_dead_head_ticket`, `run_plant_first_use_race` and `check_host_parity`). The criteria were observed on
2026-12-17 at base `4ccedd059`, with this pass's change applied. Each was observed by a direct probe of the changed
code or by the unit's own fixture CLI over a scratch world. `leg_factory.py --write` rendered the manifest. No real
keychain was touched.

Amended by spec rev-9 (P19, a CLOSED spec is frozen), so nothing was built for them: S2, S7, S8, S11, S12, S13,
S15, S27, S30, S36 and S42, which are withdrawn whole, and the rev-bump sentence of S4, S6, S26, S33 and S44. AC2,
AC8, AC11, AC12, AC13, AC15, AC30 and AC36 are AMENDED rev-9. S1 and AC1 belong to TOOL-dWellOiledMachine-93
(rev-8). After rev-9, §1's count of 55 findings and §5's observability line naming S2's render are stale. They
are folded here by M3, and the spec is left as rev-9 wrote it.

Folded by M3, with no design change:
- S3 and AC3 were already in place at HEAD. The leg's one declaration is the `[[exempt_leg]]` row of
  `tools/govkit/registry.toml`, not a `[[gate_leg]]` of `tools/runtime/kit.toml`, which withholds `selftest.py`
  (govkit selfcheck 7j3).
- S4: `commit_keys.py` has no `--fixture --case`. The existing `digest` plant (`--selftest --plant digest`) already
  holds AC4 under `env-injected`, so no `env-salt` plant was added.
- S5: unit 992 built the fleet-tag rule as `binding-node` (`cross-node`, not `cross-session`): a sessionless binding
  naming node `b` is refused, and the supervisor's own binding is written.
- S10 and S22: the registries had already been re-keyed to `tools/runtime/`. The one remaining
  `tools/unattended/resume-tick.sh` row belongs to the tracked forwarder that unit 28 S4 kept, not to a moved file.
- S14 and S39: "node writer" was already stated in `gov_record.py` and `help/runtime.md`.
- S17, S26 and S33: the print-before-stage join is made in `renderKeptLabel`, inside the byte-identical
  `gov_returns_js` block (canonical copy `tools/runtime/returns-block.js`, declared mid-pass). That function is kept,
  not deleted, because the generic `runWithRetries` wrapper holds only a label that is already rendered.
  `readKeptReturn` keys on that whole label.
- S20 was already clean at HEAD: there is no bare `bash` argv in `supervise.py` or `door_fixture.py`.
- S29: the one Python `read_host_name` is the existing `build_records.read_host_name`, not a second copy in
  `gov_record.py`.
- S44 was already built: `run_act` kills a pending (`returned`) launch after `ACT_START_SECONDS`, writes
  `state: failed` and exits 3. `act.py`'s fixture case AC4 covers it.
- S55: the refusal reads `commit keys — salted needs a node salt: no backend can store the node salt: <why>`, keeping
  the prefix the CLI prints for every missing salt.
- S41: the two witnesses that still named the retired `stall.<slug>.log` as their record (`witnesses.toml` and
  `stall-recorder.fragment.json`, both declared mid-pass) now name the journal's `class=stall` line.

The first pass handed on S6, S9, S18, S19, S21, S31, S32, S34, S37, S40, S43, S46, S47, S48, S50, S51, S53 and
S54 (deviations 905 and 906). Spec rev-10 withdrew S6, S21, S34, S48, S51, S53 and S54 with AC6, AC21, AC48, AC51
and AC54, and left eleven open.

The second pass, at base `d78f9e085`, built the eleven, each in the tree form its rev-10 Mark line states. No merge
bar and no self-test suite ran. The only gate leg run was the naming lexicon (`lexicon.py --check` printed `lexicon
OK`, and `--suggest` printed `OK` for every function minted). Each criterion was observed on 2026-12-17 by the
unit's own fixture CLI (`supervise.py --fixture --plant`, `slots.py --fixture --plant`, `intake.py fixture
--case`) or by a direct probe of the changed code. The pass also fixed the encoding-posture leg's red over
`cd9a7e690`: `commit_queue.py`'s `dead-head-ticket` plant now names `encoding="utf-8"` on its `subprocess.run`.

Folded by M3 in the second pass:
- S43 departs from its cut list as deviation `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-1262` records.
  Nothing journals the owner's `resume`, so the hand-over's `stall` line `reason=hold-ceiling` is the cut, and
  each limit-hold close is now journaled `limit-hold` `state=closed`.
- S9 and S40: `stall-recorder.test.sh`'s kit copy held neither `dispatch.js` nor `pyrun.sh`, which the recorder's
  journal write has needed since unit 79 S31. A scratch copy laid out the same way printed `journal-unwritten` for
  every payload, so the suite's own write cases could not pass. Both copies, the kit copy and the real-driver arm's,
  now carry the two files, and S40's case moves `dispatch.js` aside in that copy.
- S43: `supervise.py#run_stall_recorder` resolved `stall-recorder.js` under the unattended kit, where unit 28 S1 no
  longer homes it, so the existing `limit` plant raised `LookupError`. It now runs this kit's own copy, and the
  `limit` plant reads ok again.
- S32: the library's `check_pid_alive` is reached from Python through the new `act.run_pid_probe`, which admits
  `check_pid_alive` and `read_pid_image` alone. `run.py#read_live_supervisor` keeps its own inline call of the
  same function. Re-pointing it needs `run.py` declared, and the `--dispatch --writes` call that would have declared
  it did not return within its 110 s bound, so it was skipped. That second copy is OWED to a follow-on pass. (PINNED 2026-12-17)
- S47: on node a, a handle held open inside a slot makes the reap's rename raise `PermissionError` (observed). The
  reap now names that skip on stderr and leaves the slot for the next reap. `FileNotFoundError` stays a silent
  lost race.
- S37: measuring the leg runs the suite, which a pass may not do. The budget row's reason now says the measurement
  is OWED. The main loop measures `selftest.py --modules` once at the close, writes that reading x1.5 with its date
  into the row, and raises the registry row's `ceiling` to at least that figure.

**Evidences:** TOOL-dWellOiledMachine-90
- AC1 — `git log --format=%s 4ccedd059..HEAD -- tools/memory-tree/design_lib.py` names no commit of this unit: this
  pass leaves `design_lib.py` untouched (PINNED 2026-12-17).
- AC2 — amended rev-9 — dropped under P19 with the CLOSED-spec rev bumps; the spec's §9 rev-9 line logs it.
- AC3 — `grep -c "runtime selftest"` over `tools/run-gates/selftest-budgets.txt` printed 1. All 20 modules in
  `selftest.read_fixture_modules()` appear among the 24 runtime `*.py` files whose source carries `--fixture`
  (PINNED 2026-12-17).
- AC4 — `env-injected` with `GOV_SECRET_NODE_SALT=ab`: `digest s1` printed the HMAC under `ab`, exit 0. With the
  variable unset: exit 2, `salted needs a node salt: … set no GOV_SECRET_NODE_SALT` (PINNED 2026-12-17).
- AC5 — `door_fixture.py --case binding-node` (unit 992's case): a sessionless binding naming node `b` was refused
  `cross-node`, the supervisor's own binding of node `a` was written, held, exit 0 (PINNED 2026-12-17).
- AC6 — amended rev-10 — withdrawn with S6 (deviation 905); the spec's §9 rev-10 line logs it.
- AC7 — after this pass, the `git grep` prints the `stall-recorder.js` retirement note, the suites' own checks that
  no sidecar is written, and the unattended README's retirement note. The two witness rows that named the sidecar
  as a record no longer match (PINNED 2026-12-17).
- AC8 — amended rev-9 — dropped under P19 with the CLOSED-spec rev bumps; the spec's §9 rev-9 line logs it.
- AC9 — `selftest.check_hooks_load` over the kit printed no miss. Over a scratch copy with `run-lease.js` removed it
  named `gate-guard.js`, `mail-notice.js`, `stall-recorder.js` and `stop-guard.js`, each `requires run-lease.js,
  which does not resolve`, `gate-guard.js` among them, although its requires are all lazy and it loads. `stop-guard.js`'s
  `renderBlock`, run from a copy with no hooks kit beside it, returned `BLOCKED by stop-guard: message
  hooks.stop-guard.landing-unstamped.block unavailable (render-message.js not loaded)` with `rule — landing-unstamped`
  last. A scratch copy of `stall-recorder.js` with no `dispatch.js` printed `stall-recorder: journal-unwritten`,
  rc 0. With `dispatch.js` and `pyrun.sh` beside it, the same payload wrote one `class=stall` line. The suite cases
  carrying these, `selftest.py test_hooks_load`, `stop-guard.test.sh` and `stall-recorder.test.sh`, are owed at the
  close (PINNED 2026-12-17).
- AC10 — `grep -c "^tools/unattended/<f>	"` over both registries printed 0 for each of the nine paths that 28 S1
  and S4 moved, except `resume-tick.sh`, which prints 1 for the tracked forwarder's own `path-subst` row (fold
  above). No row of either registry names a `tools/unattended/` path that is absent from the tree
  (PINNED 2026-12-17).
- AC11 — amended rev-9 — dropped under P19 with the CLOSED-spec rev bumps; the spec's §9 rev-9 line logs it.
- AC12 — amended rev-9 — dropped under P19 with the CLOSED-spec rev bumps; the spec's §9 rev-9 line logs it.
- AC13 — amended rev-9 — dropped under P19 with the CLOSED-spec rev bumps; the spec's §9 rev-9 line logs it.
- AC14 — `grep -c "node writer"` printed 7 over `gov_record.py` and 3 over `help/runtime.md` (PINNED 2026-12-17).
- AC15 — amended rev-9 — dropped under P19 with the CLOSED-spec rev bumps; the spec's §9 rev-9 line logs it.
- AC16 — `test_record_pruned_idle_and_unparseable` was added to `tools/runlog/selftest.py`. Its run belongs to the
  `runlog selftest` leg and is owed at the close.
- AC17 — `renderKeptLabel('tBFix · spec-audit round 1 · lens:security', 'abcd1234')` rendered
  `tBFix · spec-audit round 1 · #abcd1234 · lens:security`. `split(' · ').pop()` gives `lens:security`, and
  `readKeptReturn` found the return kept under that whole label (`node -e` over `returns-block.js`, PINNED 2026-12-17).
- AC18 — `python intake.py fixture --case unwritable` on node a printed `intake: ok · unwritable` and `PASS — 0
  failed`, exit 0: a file in place of `requests/`, the hook exits 1 with one `intake — not written ·` line, the file
  untouched. Nothing was built for S18. The dispatcher half is `dispatch.test.sh`'s `DW75 AC2 closed` case, whose
  run is owed at the close (PINNED 2026-12-17).
- AC19 — `python supervise.py --fixture --plant msys-winpid` printed three `ok` lines. The claim's `tick` file named
  the tick's own pid as `read_pid_image` reads it, with that image. A second tick, run 3 s after the claim under a (PINNED 2026-12-17)
  1 s beat, printed `starting elsewhere` and started nothing, and the holding tick started one supervisor once (PINNED 2026-12-17)
  released. RED with the copy's tick recording `$$`: the claim read `839037 … absent`, the second tick reaped the
  live claim, and those two checks failed. `--plant unknown-old-claim` printed three `ok` lines. The failing probe
  reads the claim's tick `unknown`. A young claim whose tick reads `unknown` holds. One stamped 2020 is reaped and
  one supervisor starts. RED: under a stale test reaping only on `no`, the old claim blocked the start. `stale-claim` still reads
  ok (PINNED 2026-12-17).
- AC20 — `git grep -nE "\[\"bash\"|\['bash'" -- tools/runtime/supervise.py tools/memory-tree/door_fixture.py` printed
  nothing (PINNED 2026-12-17).
- AC21 — amended rev-10 — withdrawn with S21, S34 and S53 (deviation 905); the spec's §9 rev-10 line logs it.
- AC23 — every hit of `git grep -n '\.claude/skills/\(runlog\|unattended\)' -- tools` outside descriptors and suites
  is now listed in `help/runtime.md`'s claude-code-only readers. The exception is check 31, which now resolves its path
  (AC45) (PINNED 2026-12-17).
- AC24 — the trusted path stored as `C:/PROJECTS/…`'s shape (`C:/TEMP/CLAUDE/…/HOOKSDIR`) and `core.hooksPath` as `c:/projects/…`'s (`c:/temp/claude/…/hooksdir`) resolve to two spellings that
  differ in case. After the S24 line they compare equal and the landing is not refused (scratch probe of the block,
  `OSTYPE=cygwin`, PINNED 2026-12-17).
- AC25 — `grep -c -- "--read" harness.py`, run as `grep -c -- "--read" tools/runtime/harness.py`, printed 0, and `grep -n "harness.py capability"
  tools/check-wiring.sh` prints the session arm. Unmeasured, exit 1, reads `no` (PINNED 2026-12-17).
- AC28 — the `def` grep prints `tools/runtime/tickets.py` alone. `python commit_queue.py --fixture --plant
  dead-head-ticket` printed `ran after 0.2s, 0 ticket(s) left` and `ok`, exit 0 (PINNED 2026-12-17).
- AC29 — `python door_fixture.py --case host-parity`: with `COMPUTERNAME=AbC`, Python and bash both printed `abc`;
  with it unset, both printed the host name; held, exit 0 (PINNED 2026-12-17).
- AC30 — amended rev-9 — dropped under P19 with the CLOSED-spec rev bumps; the spec's §9 rev-9 line logs it.
- AC31 — `session_binding.run_bind` under the tick's marker `GOV_SESSION_KIND` bound `owner: machine` on a `resume`.
  `run_misses` then listed `card miss — s-machine · resume · … · hook never ran`, the card replayed as the
  owner's. `commit_keys.read_commit_binding` under that session returned `{'session': 's-machine'}`, where it
  raised before. The hook that calls it, `.githooks/prepare-commit-msg`, now admits `owner: machine` beside
  `yes` (deviation 1263, the fix pass). `commit_keys.run_commit_keys_fixture('hooks')` printed `machine commit
  filled`, exit 0, and with the hook at HEAD's `owner: yes` grep it printed `machine commit NOT FILLED`, exit 1
  (RED). `session_node.resolve_session_harness` took the owner's
  harness for `yes` and `machine`, the act harness for an act id, and refused `bogus`.
  `manifest-check.sh#derive_default_load`, run with a stub owner, read the default load for `yes` and `machine` and
  nothing for an act id. `scratch-guard.js`'s `ACT_ID_SHAPE` reads `machine` false, so the orientation gate still
  asks a machine session for a card, as it did before this pass (PINNED 2026-12-17).
- AC32 — `python slots.py --fixture --plant killed-reaper-holding-successor` printed two `ok` lines. `status` over
  three graveyard entries printed `0 in flight` and `graveyard · 3`. The sweep restored the held successor at
  `slot.1` with its nonce and no `reaper` file, and deleted the stale entry and the recycled-pid entry, whose
  `reaper` record names this live process under another image. RED with `check_reservation_held` forced false,
  where the held successor was deleted, and with the reaper judged by its name's pid alone, where the recycled
  entry was kept (PINNED 2026-12-17).
- AC35 — `grep -n "session_binding.py" tools/govkit/registry.toml` prints the `manifest-check self-test` row's
  `guard`. After `leg_factory.py --write`, `leg_factory.py --check` printed `fresh · 243 legs`, exit 0
  (PINNED 2026-12-17).
- AC36 — amended rev-9 — dropped under P19 with the CLOSED-spec rev bumps; the spec's §9 rev-9 line logs it.
- AC37 — `grep -n "runtime selftest" tools/run-gates/selftest-budgets.txt` prints the row at 401, its reason ending
  `MEASUREMENT OWED (TOOL-dWellOiledMachine-90 S37)`. The registry row's `ceiling = 600` is at least 401. The
  measured figure and its date are OWED: the main loop measures `selftest.py --modules` once at the close, since a
  pass runs no suite (PINNED 2026-12-17).
- AC38 — check 36's EXEMPT heredoc holds no `stop-guard.js` row; `stop-guard.js` remains only in comments
  (PINNED 2026-12-17).
- AC43 — `python supervise.py --fixture --plant stall-from-admission-newest` printed `ok`: under a newer admission
  stall, the beat held on the recorder line's reset and launched nothing. `--plant reset-none-after-resume` printed
  two `ok` lines. A recorder line reading `reset=none` held until the hold ceiling past it, launching nothing.
  After `hand_over` and the owner's resume, a fresh supervisor's beat launched one act and journaled no second
  hold. RED with the hold reading the last `stall` line of any reason (the first plant failed) and with no hand-over
  cut (the second plant's last check failed). The `limit` plant reads ok after the recorder-path fold (PINNED
  2026-12-17).
- AC44 — already built (see the S44 fold above). Its `act.py` fixture run is owed at the close.
- AC45 — scratch probe of check 31's path block: a stub adapter answering `.agents/skills` gave
  `.agents/skills/unattended/SKILL.md`, `GOV_SKILL_HOME=x` gave `x/…`, and the real runtime kit or no kit gave
  `.claude/skills/…` (PINNED 2026-12-17).
- AC47 — `python slots.py --fixture --plant open-handle` on node a printed two `ok` lines. A stale slot with a
  handle held open inside it was skipped by the reap, with `slots — slot.1 · reap skipped, retried at the next beat ·
  PermissionError: [WinError 5] Access is denied` on stderr and nothing raised, and the next reap, after the handle
  closed, removed it. A held successor restored onto an occupied `slot.1` took `slot.2`, and the occupant's nonce
  and reservation were left as they were. Its RED-first reading is owed at the close with the `slots.py` arm.
  `reaper-race`, `successor-restore`, `graveyard-sweep`, `stale`, `nonce-swap`, `reserve` and `race` still read ok
  (PINNED 2026-12-17).
- AC48 — amended rev-10 — withdrawn with S48 (deviation 905); the spec's §9 rev-10 line logs it.
- AC49 — scratch probe of the card door's store branch: a `put-card` stub exiting 2 left the card at its legacy
  home, with `card — legacy home · put-card exited 2: session binding — refused · the stub said no`. Exit 0 wrote the
  card through the binding and printed no legacy line (PINNED 2026-12-17).
- AC51 — amended rev-10 — withdrawn with S51 (deviation 905); the spec's §9 rev-10 line logs it.
- AC52 — `door_fixture.py --case life-token`, `attendance-token`, `binding-token` and `decision-token` each printed
  `door — refused · <ref> · token-shape github-token · population <life|attendance|binding|decision>`, held, exit 0
  (PINNED 2026-12-17).
- AC54 — amended rev-10 — withdrawn with S54 (deviation 905); the spec's §9 rev-10 line logs it.
- AC55 — in process, the `first-use-race` plant ran two first users together 20 times over an in-memory store
  whose write lags its read: `20 of 20` rounds minted one salt with equal digests. With `locks.hold_lock` replaced
  by a null context, `2 of 20` did (RED) (PINNED 2026-12-17).

New arms owed at the close (§7), each RED-first by a direct check: `door_fixture.py` (AC29, AC52: the new cases
staged against the door without the populations or the parity), `runlog/selftest.py` (AC16), `commit_keys.py`
`first-use-race` (AC55, RED observed above by the null lock), and `commit_queue.py` `dead-head-ticket` (AC28).
The second pass built the arms behind §7's `supervise.py` line (AC19 `msys-winpid` and `unknown-old-claim`, AC43
`stall-from-admission-newest` and `reset-none-after-resume`) and its `slots.py` line (AC32
`killed-reaper-holding-successor`, AC47 `open-handle`). Each was read red by a direct check. `unknown-old-claim`
failed its reap check under a stale test reaping only on `no`, and passed its new liveness row, the probe reading
`unknown`. `open-handle` failed its first check under the base's `remove_guarded`, which skips silently, while its
restore check reads ok there too, a regression guard for what the base already held. A seen-red line for each
arm is the main loop's at the close. Suites owed at the close,
by their legs: `runtime selftest` (`test_hooks_load`, AC9) and the moved hook suites `stop-guard.test.sh` and
`stall-recorder.test.sh` (AC9, S40); `dispatch.test.sh` (AC18's dispatcher half); and the S37 measurement of
`selftest.py --modules`.
