# TOOL-dWellOiledMachine-90 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-90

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

Handed on, not built here (deviations 905 and 906): S6, S9, S18, S19, S21, S31, S32, S34, S37, S40, S43, S46, S47,
S48, S50, S51, S53 and S54, with AC6, AC9, AC18, AC19, AC21, AC31, AC32, AC37, AC43, AC47, AC48, AC51 and AC54.
The spec stays INPROGRESS, as spec 85 did after its pass. Hygiene check 23 refuses a CLOSED unit whose criteria
are neither observed nor amended, and a builder edits no spec beyond its status header. Closing it is the main
loop's job, after it amends the spec or moves the handed-on items to a new unit.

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
- AC6 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-905`.
- AC7 — after this pass, the `git grep` prints the `stall-recorder.js` retirement note, the suites' own checks that
  no sidecar is written, and the unattended README's retirement note. The two witness rows that named the sidecar
  as a record no longer match (PINNED 2026-12-17).
- AC8 — amended rev-9 — dropped under P19 with the CLOSED-spec rev bumps; the spec's §9 rev-9 line logs it.
- AC9 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-906`.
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
- AC18 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-906`.
- AC19 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-906`.
- AC20 — `git grep -nE "\[\"bash\"|\['bash'" -- tools/runtime/supervise.py tools/memory-tree/door_fixture.py` printed
  nothing (PINNED 2026-12-17).
- AC21 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-905`.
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
- AC31 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-906`.
- AC32 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-906`.
- AC35 — `grep -n "session_binding.py" tools/govkit/registry.toml` prints the `manifest-check self-test` row's
  `guard`. After `leg_factory.py --write`, `leg_factory.py --check` printed `fresh · 243 legs`, exit 0
  (PINNED 2026-12-17).
- AC36 — amended rev-9 — dropped under P19 with the CLOSED-spec rev bumps; the spec's §9 rev-9 line logs it.
- AC37 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-906`; measuring the leg means running the suite, which a pass may not do.
- AC38 — check 36's EXEMPT heredoc holds no `stop-guard.js` row; `stop-guard.js` remains only in comments
  (PINNED 2026-12-17).
- AC43 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-906`.
- AC44 — already built (see the S44 fold above). Its `act.py` fixture run is owed at the close.
- AC45 — scratch probe of check 31's path block: a stub adapter answering `.agents/skills` gave
  `.agents/skills/unattended/SKILL.md`, `GOV_SKILL_HOME=x` gave `x/…`, and the real runtime kit or no kit gave
  `.claude/skills/…` (PINNED 2026-12-17).
- AC47 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-906`.
- AC48 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-905`.
- AC49 — scratch probe of the card door's store branch: a `put-card` stub exiting 2 left the card at its legacy
  home, with `card — legacy home · put-card exited 2: session binding — refused · the stub said no`. Exit 0 wrote the
  card through the binding and printed no legacy line (PINNED 2026-12-17).
- AC51 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-905`.
- AC52 — `door_fixture.py --case life-token`, `attendance-token`, `binding-token` and `decision-token` each printed
  `door — refused · <ref> · token-shape github-token · population <life|attendance|binding|decision>`, held, exit 0
  (PINNED 2026-12-17).
- AC54 — not built: handed on in `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-905`.
- AC55 — in process, the `first-use-race` plant ran two first users together 20 times over an in-memory store
  whose write lags its read: `20 of 20` rounds minted one salt with equal digests. With `locks.hold_lock` replaced
  by a null context, `2 of 20` did (RED) (PINNED 2026-12-17).

New arms owed at the close (§7), each RED-first by a direct check: `door_fixture.py` (AC29, AC52: the new cases
staged against the door without the populations or the parity), `runlog/selftest.py` (AC16), `commit_keys.py`
`first-use-race` (AC55, RED observed above by the null lock), and `commit_queue.py` `dead-head-ticket` (AC28).
The `supervise.py` and `slots.py` arms in §7 have nothing built behind them in this pass (deviation 906).
