# TOOL-dWellOiledMachine-7 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-7
**Caused-by:** TOOL-dWellOiledMachine-7

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --suggest <name> --as py.function|js.function`, OK for every
function name this pass minted, `write_named_call`, `read_held_epoch` and `resolveActCall` among them). The
criteria were observed on 2026-12-13 (PINNED 2026-12-13) at base `e5b98db6` with this pass's change applied, from
the worktree root, by the unit's own fixture, `python tools/runtime/act_binding.py --fixture`, whose scratch
repositories sit under the host temp dir, and by `python tools/runtime/supervise.py --fixture --plant <case>`.

Folded by M3, no design change:
- S1's "exit 3" is `NamedCallRefused`, whose `code` is 3: `write_named_call` is a function the supervisor calls
  in process, and a refusal there is journaled as the launch's `refusal` line, so no act session starts.
- S1's harness args are the fields `launch.py#render_session_text` hands an in-session act's Workflow (`item`,
  `role`, `text`, `schema`, `returns` where held) plus `act`. That renderer builds the prompt before
  `act.build_act_launch` mints the act id, so the prompt's args carry no `act` and a Workflow act's call is
  denied by rule 4, failing closed; no work order carries `script` until §8 F5's ask lands, so no act reaches
  that path today. Named in `act_binding.py`'s WHAT IT DOES NOT CHECK.
- S7 reads a transcript this node does not hold as §5 reads a missing run directory: `clean`, 0 agents, the
  reason naming it, so every act the supervisor fixture launches with no transcript keeps its witness.
- The packs are not wired into this repository's `.claude/hook-packs.json`, which no path of this unit
  declares; neither file spells a `rule —` line literally, so `check-wiring.sh`'s both-ways read of
  `tools/runtime/` stays as the returns pack left it.

**Evidences:** TOOL-dWellOiledMachine-7
- AC1 — plant `named`: a no-script work order names tool `none`, target `none`, workflow `[]`; the
  `unattended-unit.js` work order names tool `Workflow`, its target, workflow `["build"]` and a 12-hex
  `args-sha` equal to `derive_args_sha` of the returned args; `tier2-review.js` names `closing-review`,
  `spec-review`; `returns` leaves `args-sha` unchanged and a changed `text` moves it; a second write and a
  script no workflow names are each refused, code 3.
- AC2 — plant `stale-epoch`: under the held epoch 4 the listed `Bash git status` and a subagent's `Edit` are
  allowed; with the pid file rewritten at epoch 5 all four calls (two events) exit 2, first line naming
  `stale epoch`, last line the `stale-epoch` rule line; with the pid file removed both are denied.
- AC3 — plant `no-binding`: the session binding deleted, the named `Workflow` call exits 2 naming `no binding`,
  ending the `no-binding` rule line; a binding naming another act is denied too; no admitted marker.
- AC4 — plant `named-call`: another harness, a changed `args.act` and an extra argument are each denied naming
  `scriptPath`, `args.act` and `args-sha`; the named call is allowed at `PermissionRequest` and creates
  `<act>.admitted`; the repeat exits 2 at `PreToolUse` and at `PermissionRequest`, each ending the
  `unnamed-call` rule line; an `Agent` call carrying `agent_id` is allowed.
- AC5 — plant `shell`: `git status` against `Bash(git status:*)` allowed; `rm -rf x` and `git status; rm -rf x`
  denied, `shell-allow`; a main-loop `Agent` denied, `agent-call`; a main-loop `Edit` in the Workflow act
  denied, `write-tool`; the same `Edit` in a headless act allowed.
- AC6 — plant `early-crash`: the twin's row runs a script exiting 1; `node dispatch.js PreToolUse` exits 0 and
  the scratch journal holds one `hook-failure` line naming `act-binding-early`, `exited 1`; `node dispatch.js
  PermissionRequest` exits 2 with `refusal — act-binding · rule unnamed-call · actor self` and no `BLOCKED by
  dispatch`. Over every plant's `PreToolUse` runs the twin printed nothing on stdout.
- AC7 — plant `reconcile`: planted rows `{a: R 2+1, b: R 2, S null}` declare R 3 and S 1, 3 R agents clean and
  4 void; over `tier2-review.js`'s real stage rows, 5 reviewers, 5 skeptics and a synthesizer reconcile
  `clean · 11 agent(s)`; one extra reviewer, a `gov-builder`, a null type and two run directories each
  reconcile `void` naming it; no run directory reconciles `clean`. `supervise.py --fixture --plant void-exit`
  journals `act-exit` with `witness=void` and `reconcile=void`, the launch wrote the named call (tool `none`),
  and the supervisor's pid file holds `epoch 4` on its second line with line one's three fields kept.
- AC8 — `grep -n "act binding\|held epoch\|reconcile" runtime.md`, run in `help/`, names each, in the new section
  `## Act binding: the named call, the held epoch and the reconcile`.
- AC9 — `python tools/settings-merge.py --resolve-pack` over each fragment exits 0 and prints the six
  `refusal.<rule>=<actor> · <remedy>` lines of S5's table.
- AC10 — through `node dispatch.js PermissionRequest` over the fixture's pack table, the repeated named call ends
  `refusal — act-binding · rule unnamed-call · actor self · remedy …` and the stale-epoch `Bash` call ends
  `refusal — act-binding · rule stale-epoch · actor driver · remedy …`.
- Beside them: `supervise.py --fixture --plant` `one-act` (`witness=missing` kept), `relaunch-returns`,
  `shared-row` and `start` (the tick reads a two-line pid file live) each passed with the change applied.

Owed to the main loop at the close:
- the `New arm:` lines' RED-first observations: `act_binding.py --fixture` staged against a decision with the
  epoch compare removed, the admitted marker removed, a reconcile reading no agent's type and a deny with no
  rule line; `supervise.py --fixture --plant void-exit` staged against a supervisor that skips the reconcile.
- §7's legs: `check-wiring self-test`, `settings-merge selftest`, `policy fixtures`, `memory hygiene`, `runtime
  selftest` and `runtime points registry`, at the bar.
