# TOOL-dWellOiledMachine-79 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-79
**Caused-by:** TOOL-dWellOiledMachine-79

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --suggest <name> --as <cell>`, `OK` for each of the 20 names this pass adds or
moves). The criteria were observed on 2026-12-16 at base `be73bb1c2` with this pass's change applied, each
through the unit's own fixture or a probe of its own code.

**The spec stayed INPROGRESS at this pass** (it closed at rev-9 with TOOL-dWellOiledMachine-992's pass, below).
Three items cannot be built as the spec states them, and every item that asks a CLOSED spec for a rev bump is
handed back (below). The spec is not closed by this pass.

Folded by M3, no design change:
- S4: `enqueue_commit` refuses `session pending` only where an act record exists and is not ready; a commit
  under an act with no record (workspace.py's fixture) is not judged, so the guard reads the record before it
  refuses.
- S13: the `runtime selftest` leg is an `[[exempt_leg]]` row of `tools/govkit/registry.toml`, not a
  `[[gate_leg]]` of the runtime kit.toml; its argv gains `--modules` there, and `tools/gate-legs.json` is its
  render (`leg_factory.py --write`, DERIVED).
- S7, AC7: the commit-keys verb is `digest`, not `salt`; the salt is read as the secret reference `node_salt`,
  so its env form is `GOV_SECRET_NODE_SALT` (`secret_scan.derive_env_name`).
- S8, AC8: the dispatcher swaps a refuse pack's `rule — <rule>` line for its `refusal — … · rule <rule> · …`
  line (TOOL-dWellOiledMachine-31 S3), so the stdout block carries `rule return-unusable` inside that line.
- S37: `memory/project/substitution-fed-loops.txt` already keys `tools/runtime/gate-guard.test.sh`; only
  `spawn-idiom-sites.txt` is re-keyed.

**Evidences:** TOOL-dWellOiledMachine-79
- AC1 — `conformance.py`'s `derive_conformance_rows` gains the `prompt-submit` row; the replay over a
  recorded launch is owed to unit 90's fixture.
- AC3 — `check-wiring.sh --session` printed `onFailure ignored by 2.1.332` (PINNED 2026-12-17) in this tree, whose
  claude-code table reads the row `unmeasured`, which the session arm's `onf_value in ("no", "unmeasured")`
  branch reads as the criterion's `on-failure = "no"` does; `harness.py --read claude-code on-failure` feeds it.
- AC4 — `python commit_queue.py --fixture` printed `commit — refused · act-0a1b2c3d4e5f · session pending` and
  `ran in order [0, 1, 2, 3, 4]`, 2 cases, 0 failed (PINNED 2026-12-16).
- AC7 — `git grep "CredReadW\|CredWriteW\|secret-tool" -- tools/runtime` names only `secret_scan.py`;
  `GOV_SECRET_NODE_SALT=ab python commit_keys.py digest s1` in a scratch repo under `trace.identity = salted`
  printed the HMAC of `ab` over `s1`, exit 0, and with the variable unset exited 2 naming it (PINNED 2026-12-16).
- AC8 — stdout carried `{"decision":"block"` with `rule return-unusable` inside its refusal line: a scratch
  dispatcher run, a SubagentStop refuse pack printing the returns hold under a row declaring `return-unusable`,
  exited 0 with stdout `{"decision":"block","reason":"…\nrefusal — hold · rule return-unusable · …"}` (folded
  above, S8); `python returns.py --fixture` PASS, its oversized case holding three times by a stdout block at
  exit 0 (PINNED 2026-12-16).
- AC12 — `journal.JOURNAL_CLASSES` names none of `budget-spent`, `deadline-passed`, `cycle`, `secret-hit`.
- AC13 — `grep -c "runtime selftest"` over `tools/run-gates/selftest-budgets.txt` printed 1 (PINNED 2026-12-17);
  `python selftest.py --modules --list` printed 20 modules, each run by its own `--fixture` under `--modules`, and an
  empty repository exits 1, `0 module(s)`, not a pass (PINNED 2026-12-16).
- AC14 — `python act.py --fixture` PASS, 19 cases, its new case observing `GOV_ACT`, `GOV_SESSION_KIND=act` and
  `GIT_COMMITTER_EMAIL=<act>@gov-act.invalid` on the launch env (PINNED 2026-12-16).
- AC20 — `python cadence.py period weekly --at 2026-10-27T00:00:00Z` printed `2026-W44`, exit 0.
- AC22 — `derive_abs_dir` over the `C:/`, `C:\` and `/c/` spellings of one directory printed one spelling, and
  exit 1 for a missing one.
- AC23 — `python intake.py fixture --case multiline` PASS: `a\nb\n` stored as typed, no `\r\n` added
  (PINNED 2026-12-16).
- AC44 — `intake.py fixture --case no-prompt-field` and `--case bad-json` each printed `intake: PASS — 0 failed`
  (PINNED 2026-12-17): no `prompt`, no `session_id`, and stdin that is no JSON each exit 1 writing nothing.
- AC24 — `python spike.py --fixture --case env`: 15 child keys, none of the planted session keys, and the
  case.toml lists them (PINNED 2026-12-16).
- AC25 — `preflight.derive_launch_env` keeps `SystemDrive` and drops `CLAUDE_CODE_ENTRYPOINT` and `GOV_SECRET_*`.
- AC28 — `tools/runtime/tickets.py` is the one ticket queue; `slots.py` and `commit_queue.py` import it.
- AC29 — the `gov_returns_js` row of `PARITY_ROWS`; a scratch copy with one byte changed showed the drift.
- AC31 — `dispatch.js`'s and `stall-recorder.js`'s python runs go through `bash pyrun.sh`; a scratch run with a
  9009 `python` first on PATH journaled one `hook-failure` line, and `writeStallLine` one `stall` line. Folded:
  `git grep "'python'" -- tools/runtime` still names three lines that spawn nothing, `gate-guard.js`'s command
  classifier, a planted string in `selftest.py` and `supervise.py`'s image-name fallback.
- AC17 — `next — none · unanswered · next verb did not answer in ${CARD_NEXT_BOUND}s` is `manifest-check.sh`'s
  exit 124 or 137 fallback, `CARD_NEXT_BOUND` defaulting to `10` (DERIVED from its line 319), so the stubbed hang's
  `<answer>` segment reads `next verb did not answer in 10s`; its suite's AC3 case and `help/orientation-card.md`
  read the same line.
- AC36 — the `resume-tick.sh` exemption row and its check-32 scan are gone from `check-unattended.sh`.
- AC37 — `grep -c "tools/unattended/resume-tick.test.sh\|tools/unattended/gate-guard" memory/project/spawn-idiom-sites.txt`
  printed 0 (PINNED 2026-12-17).
- AC41 — `python tools/policy/policy.py mirror --write` printed `policy: mirror fresh`.
- AC42 — `skills/session-kickoff/SKILL.md` is 18368 bytes, at or under 18432 (PINNED 2026-12-16).
- AC45 — two packs of 300000 and 400000 budget-ms on one event rendered `"timeout": 710` (PINNED 2026-12-16).
- AC46 — a `UserPromptSubmit` refusal was emitted unchanged as its block and a `PostToolUse` context joined, in a
  scratch dispatcher run, StopFailure and SessionEnd emitting nothing at exit 0.
- AC48 — `python supervise.py --fixture --plant binding-unreachable` PASS: nothing launched, `act-launch`
  `binding=failed govref — refused …`, its slots released, the next beat launching (PINNED 2026-12-16).
- AC49 — `python inflight.py --fixture --plant unmeasured-hold` PASS: denied at once, exit 2, `admission —
  waiting`, journaled `limit-hold`; `--plant total` still PASS (PINNED 2026-12-16).
- AC2 — `python harness.py --check` printed `harness: 2 table(s), 0 refusal(s)`, exit 0 (PINNED 2026-12-17), with
  `reattach-cap-bytes` and `session-start-output-cap` both in `harness.py`'s capability names.
- AC5 — `commit_keys.derive_gov_trailers` over an act binding with its item, unit and session under `session`
  printed `Gov-Act`, `Gov-Unit`, `Gov-Item` and `Gov-Session: s1`, in that order (PINNED 2026-12-17); the
  fixture's own run is the `commit-keys selftest` leg's, owed to the close.
- AC6 — `git grep -n "harness-session\|mint_act" -- tools/runtime` printed nothing, exit 1 (PINNED 2026-12-17);
  `session_node.py`'s `runs-in` edge is the `runtime selftest` arm `test_session_node`'s, owed to the close.
- AC18 — `grep -n 'tag = "record.act"' record-kinds.toml` printed the row at line 937 (PINNED 2026-12-17).
- AC30 — `git ls-files measure_hook_cap.py` printed nothing; `conformance.py` writes the `session-start-output-cap`
  row, and `python conformance.py run --replay claude-code-2.1.292` printed
  `conformance — NOT MEASURED · claude-code-2.1.292 holds no record`, exit 3 (PINNED 2026-12-17): the recorded
  transcript is unit 90's, as AC1's replay is.
- AC34 — `grep -c "PreToolUse tools/hooks/agent-cap.js" memory/map/generated/inventories.json` printed 0 after
  `gen_map.py --write` (PINNED 2026-12-17): no file `tools/hooks/agent-cap.js` exists, `agent-cap` being the kit
  that owns the hook packs, not a script. The red-when does not hold: the inventory lists the packs' own keys,
  `PreToolUse tools/hooks/scratch-guard.js` among them, not only dispatcher keys.
- AC35 — `git grep -n "\.git/health\.log" -- tools/run-gates tools/runtime tools/process-monitor` printed
  nothing, exit 1 (PINNED 2026-12-17).
- AC39 — `bash tools/check-playbook-parity.sh` is the `playbook parity` leg, the close's to run; its fail-4 test
  `named_in_playbook runtime` holds, the runbook naming `<prefix>/runtime/` twice (PINNED 2026-12-17).
- AC16 — the `runtime selftest` arm `79 AC16` pushes from `na` holding `push-main-active` under the 60 s stub bar
  and reads `decision skip-nondefault` within 10 s; it runs only under that leg, owed to the close.
- AC43 — `wc -c .claude/skills/unattended/SKILL.md` printed 11495, and its row in `tools/template-size-limits.txt`
  reads 11495 (both PINNED 2026-12-17), so the render is at most its row, the criterion rev-8 amended.
- AC10 — amended rev-9: moved to TOOL-dWellOiledMachine-992 as its AC1, built and observed in that unit's pass.
- AC40 — amended rev-9: moved to TOOL-dWellOiledMachine-992 as its AC2, observed in that unit's pass.
- AC47 — amended rev-9: moved to TOOL-dWellOiledMachine-992 as its AC3, built and observed in that unit's pass.
- AC50 — amended rev-9: moved to TOOL-dWellOiledMachine-992 as its AC4, built and observed in that unit's pass.
- AC51 — amended rev-9: moved to TOOL-dWellOiledMachine-992 as its AC5, built and observed in that unit's pass.

## Divergences, hand-backs and the owed list of the first pass

**Divergences — not buildable as the spec states:**
- S10 — `--lease fence unit <slug> <unit>` is not a verb: `unattended.sh` fences only `build`, and the
  driver is not in the files-touched list.
- S15 — `GOV_HARNESS_TABLES` is a defined override (`tools/runtime/harness.py`), and govkit resolves the
  runtime kit from its own install (`upgrade_steps.resolve_skill_home`), not the target's copy, so the plant
  has no home without a change to a path the spec does not list.
- S47 — the door's namespaces are spelled in the `gov_ref_sh` block, five byte-identical copies, none listed.

**Handed back, a CLOSED spec being frozen:** the rev bumps of S9, S11, S12 (specs 16, 47), S15 (14),
S16 (40), S17 (23), S19, S21, S26, S27, S28 (9, 11), S32, S33, S38 and S46 (10).

**Owed to the close (M6):** the RED-first observation of each new arm — `selftest.py` AC13 and AC16,
`resolve-python.test.sh` AC29, `dispatch.test.sh` AC8, AC31 and AC46, `intake.py` AC23 and AC44, `inflight.py`
AC49, `supervise.py` AC48, `settings-merge.py` 7e, `act.py` AC14, `commit_queue.py --fixture`,
`manifest-check.test.sh`'s re-read AC3 case; the legs §7
names; the `runtime selftest` budget under `--modules`, unmeasured; the spawn-idiom ledger's raised re-keyed rows
(`tools/runtime/resume-tick.sh` `date-fmt` 10, `cat-file` 1; `resume-tick.test.sh` `var-pipe` 20;
`stop-guard.test.sh` `cat-file` 6), each owing a widen record or a drain; the stale `runtime returns block
parity` comments in `tools/workflows/*.js`, outside this pass's paths.

## Fix pass — the pass legs' three reds over `be73bb1c2..35022dc27`

The main loop's pass legs went red on three legs; this fix pass ran no gate but the naming lexicon.

- `lexicon naming predicates` and `lexicon wiring`, one cause: verb offenders 1482 over the pin of 1480
  (PINNED 2026-12-16), the two new ones the ordering plant's nested helpers `call` and `fn` in
  `tools/runtime/commit_queue.py`. Renamed `run_ticket` and `add_arrival`, each `OK` under
  `lexicon.py --suggest <name> --as py.function`; the pin did not move. Observed: `lexicon.py --offenders`
  names neither in `commit_queue.py` and counts 1480 verb rows (PINNED 2026-12-16); `commit_queue.py --fixture`
  reports 2 cases, 0 failed, the ordering plant `ran in order [0, 1, 2, 3, 4]` (PINNED 2026-12-16).
- `encoding posture`: the env case's `subprocess.run` in `tools/runtime/spike.py` read text IO with no named
  encoding; it now passes `encoding="utf-8"` as the file's other text-mode calls do, none of which names
  `errors`. Observed: `spike.py --fixture --case env` reports ok, child keys 15, leaked none (PINNED 2026-12-16).
  The leg itself is the close's to re-run.

No symbol the map indexes moved, so `memory/map/generated` was not re-rendered.

## Close — 2026-12-17, with TOOL-dWellOiledMachine-992's pass

Hygiene check 23 refused the close over this ledger: answers missing, a line in neither legal form, and an
answer joined to its criterion by label alone. Each criterion now has its own line above, re-observed on
2026-12-17 by the criterion's own command where a role agent may run it, and the five rev-9 moved to unit 992
(S10, S40, S47, S50, S51) are amended there. Unit 992 built those five, the stale parity comments among them.
Owed to the close beside the list above: the `runtime selftest` arms AC6 and AC16 read, and the
`commit-keys selftest` and `playbook parity` legs AC5 and AC39 name.
