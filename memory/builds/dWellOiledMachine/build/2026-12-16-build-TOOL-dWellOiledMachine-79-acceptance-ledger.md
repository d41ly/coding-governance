# TOOL-dWellOiledMachine-79 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-79

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --suggest <name> --as <cell>`, `OK` for each of the 20 names this pass adds or
moves). The criteria were observed on 2026-12-16 at base `be73bb1c2` with this pass's change applied, each
through the unit's own fixture or a probe of its own code.

**The spec stays INPROGRESS.** Three items cannot be built as the spec states them, and every item that asks a
CLOSED spec for a rev bump is handed back (below). The spec is not closed by this pass.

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
- AC3 — `harness.py --read claude-code on-failure` prints the row value or `unmeasured`, exit 0; check-wiring's
  session arm reads it for its `hook-failure — closed · onFailure ignored` note.
- AC4 — `python commit_queue.py --fixture` printed `commit — refused · act-0a1b2c3d4e5f · session pending` and
  `ran in order [0, 1, 2, 3, 4]`, 2 cases, 0 failed (PINNED 2026-12-16).
- AC7 — `git grep "CredReadW\|CredWriteW\|secret-tool" -- tools/runtime` names only `secret_scan.py`;
  `GOV_SECRET_NODE_SALT=ab python commit_keys.py digest s1` in a scratch repo under `trace.identity = salted`
  printed the HMAC of `ab` over `s1`, exit 0, and with the variable unset exited 2 naming it (PINNED 2026-12-16).
- AC8 — a scratch dispatcher run, a SubagentStop refuse pack printing the returns hold under a row declaring
  `return-unusable`, exited 0 with stdout `{"decision":"block","reason":"…\nrefusal — hold · rule
  return-unusable · …"}`; `python returns.py --fixture` PASS, its oversized case holding three times by a stdout
  block at exit 0 (PINNED 2026-12-16).
- AC12 — `journal.JOURNAL_CLASSES` names none of `budget-spent`, `deadline-passed`, `cycle`, `secret-hit`.
- AC13 — `python selftest.py --modules --list` printed 20 modules; an empty repository exits 1, `0 module(s)`,
  not a pass (PINNED 2026-12-16).
- AC14 — `python act.py --fixture` PASS, 19 cases, its new case observing `GOV_ACT`, `GOV_SESSION_KIND=act` and
  `GIT_COMMITTER_EMAIL=<act>@gov-act.invalid` on the launch env (PINNED 2026-12-16).
- AC20 — `python cadence.py period weekly --at 2026-10-27T00:00:00Z` printed `2026-W44`, exit 0.
- AC22 — `derive_abs_dir` over the `C:/`, `C:\` and `/c/` spellings of one directory printed one spelling, and
  exit 1 for a missing one.
- AC23, AC44 — `python intake.py fixture --case multiline|no-prompt-field|bad-json` PASS: `a\nb\n` stored as
  typed with no CRLF; no `prompt`, no `session_id`, and stdin that is no JSON each exit 1 writing nothing; a
  present empty prompt exits 0 writing nothing (PINNED 2026-12-16).
- AC24 — `python spike.py --fixture --case env`: 15 child keys, none of the planted session keys, and the
  case.toml lists them (PINNED 2026-12-16).
- AC25 — `preflight.derive_launch_env` keeps `SystemDrive` and drops `CLAUDE_CODE_ENTRYPOINT` and `GOV_SECRET_*`.
- AC28 — `tools/runtime/tickets.py` is the one ticket queue; `slots.py` and `commit_queue.py` import it.
- AC29 — the `gov_returns_js` row of `PARITY_ROWS`; a scratch copy with one byte changed showed the drift.
- AC31 — `dispatch.js`'s and `stall-recorder.js`'s python runs go through `bash pyrun.sh`; a scratch run with a
  9009 `python` first on PATH journaled one `hook-failure` line, and `writeStallLine` one `stall` line. Folded:
  `git grep "'python'" -- tools/runtime` still names three lines that spawn nothing, `gate-guard.js`'s command
  classifier, a planted string in `selftest.py` and `supervise.py`'s image-name fallback.
- AC17 — `manifest-check.sh`'s exit 124 or 137 fallback prints `next — none · unanswered · next verb did not
  answer in ${CARD_NEXT_BOUND}s`; its suite's AC3 case and `help/orientation-card.md` read the same line.
- AC36 — the `resume-tick.sh` exemption row and its check-32 scan are gone from `check-unattended.sh`.
- AC37 — `grep -c "tools/unattended/resume-tick.test.sh\|tools/unattended/gate-guard" spawn-idiom-sites.txt`
  printed 0.
- AC41 — `python tools/policy/policy.py mirror --write` printed `policy: mirror fresh`.
- AC42 — `skills/session-kickoff/SKILL.md` is 18368 bytes, at or under 18432 (PINNED 2026-12-16).
- AC45 — two packs of 300000 and 400000 budget-ms on one event rendered `"timeout": 710` (PINNED 2026-12-16).
- AC46 — a scratch dispatcher run: a UserPromptSubmit refusal emitted as its block, a PostToolUse context
  joined, StopFailure and SessionEnd emitting nothing at exit 0.
- AC48 — `python supervise.py --fixture --plant binding-unreachable` PASS: nothing launched, `act-launch`
  `binding=failed govref — refused …`, its slots released, the next beat launching (PINNED 2026-12-16).
- AC49 — `python inflight.py --fixture --plant unmeasured-hold` PASS: denied at once, exit 2, `admission —
  waiting`, journaled `limit-hold`; `--plant total` still PASS (PINNED 2026-12-16).
- Found already met at base: AC2, AC5, AC6, AC18, AC30, AC34 (map_extractors reads hook-packs), AC35, AC39.

**Not met, held:**
- AC43 — the render is 11495 bytes (PINNED 2026-12-16), at its gated limit row of 11495, down from 11644, and
  over the criterion's 10240; the playbook path's `there is no machine half` sentence is check 25's literal
  and stays.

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
