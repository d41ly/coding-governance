# TOOL-dWellOiledMachine-36 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-36
**Caused-by:** TOOL-dWellOiledMachine-36

No merge bar and no self-test suite ran in this pass, the naming lexicon excepted (`lexicon OK`, P1 offenders
unchanged at 1454 with the pass's files staged). One `points.py check` was run by mistake while probing the
edited adapter tables and printed `0 finding(s)`; it stands in for no leg. The criteria were observed on
2026-12-05 at base `6a2ebbfe3` by `conformance.py`'s own CLI and `python -c` probes of its functions over
scratch copies of the replay records, scratch node homes, scratch tables and scratch repositories under the
session scratchpad. The section 7 `New arm:` line was written, not run: `test_conformance` in
`tools/runtime/selftest.py`. Its RED-first observation against the three stubs the line names, the
unattended suite's new node-floor and retention arms, and the legs section 7 lists are owed to the main
loop at the close.

**Evidences:** TOOL-dWellOiledMachine-36
- AC1 — `conformance.py run --replay fixtures/conformance` printed the claude-code 2.1.332 rows
  `program-launch · yes`, `preset-session-id`, `resume` and `headless-fork` `· unmeasured` and
  `schema-return · yes`, no `differs` line, exit 0. With the spike's `red-no-structured` result.json copied
  over a scratch copy's `main/result.json`, it printed `schema-return · no` and `differs · claude-code 2.1.332 ·
  schema-return · the record states yes, the derivation reads no`, exit 1.
- AC2 — not observed: a role pass may not spend the plan. `scan_harness_binaries` found
  `claude.EXE` on PATH, `read_binary_version` read `2.1.332`, and `build_binary_row` composed a row with
  `node 24.22.3`; no session was launched. Owed: `conformance.py run --live --write` by the main loop or the
  owner, whose record replaces `fixtures/conformance/claude-code-2.1.332/`.
- AC3 — a scratch copy given an `on-failure` launch whose hooks log holds the crash probe and whose stream
  holds a Bash call carrying `conformance-gated` derived `on-failure` `yes` with the tool_result `is_error`
  true, and `no` with it false.
- AC4 — the synthetic codex record derived `hook-trust · skipped-after-edit`; with an `edited` probe line
  planted in a scratch copy's hooks log it derived `ran-after-edit`.
- AC5 — a scratch copy's `main/hooks.jsonl` holding a hook-bash line naming
  `C:/Program Files/Git/usr/bin/bash.exe` with `sed` resolved empty derived that bash, `missing ['sed']` and
  `timeout absent`. The probe hook itself, run under Git Bash, logged `C:/Program Files/Git/usr/bin/bash`,
  every tool resolved and `timeout (GNU coreutils) 8.32`.
- AC6 — scratch facts with conforming rows at 2.1.292 (a stub `claude.exe` on PATH) and 2.1.299 and a
  non-conforming pin at 2.1.301: `conformance.py binary claude-code` printed a `binary — NOTE` line, the
  policy read refused in an uncommitted repository, then `C:/apps/claude-299/claude.exe · 2.1.299`;
  `--value path` printed the stub's path at 2.1.292; `--value C:/pinned/claude.exe` printed
  `binary — none conforming · claude-code · C:/pinned/claude.exe`, exit 1.
- AC7 — with `runtime.harnesses = ["claude-code"]` committed in a scratch repository,
  `resolve_owner_harness(env={"AI_AGENT": "claude-code_2-1-308_agent"})` answered `claude-code`; handed
  `codex` it raised `owner-harness — refused · codex · not in runtime.harnesses (claude-code)`.
- AC8 — `conformance.py preflight` over a scratch table with a 30-day `transcript-retention` printed
  `preflight — warn · claude-code transcripts kept 30 days, shorter than runtime.journal 60` under a
  committed `journal = 60` and `... runtime.journal all` under `"all"`; at 90 days under 60 it printed none.
  The driver's branch, sourced with a stubbed `run_runtime_tool`, echoed the warn line prefixed
  `unattended: `. Owed: the unattended suite's arm over a real `--preflight`.
- AC9 — `conformance.py --check-toolchain` over the tree printed `19 kit(s) read, 0 refused`, exit 0. Over
  a planted tool root it printed `tools/fx/kit.toml · ships a.fragment.json run by node and declares no
  toolchain = ["node"]` and `.governance/deploy.toml · toolchain_notes names no node, which 1 kit(s)
  declare`, exit 1; repaired, exit 0; notes naming `node 20` against the floor 22 refused.
- AC10 — `conformance.py preflight` over scratch facts whose node reads `20.1.0` printed
  `preflight — refuse · node 20.1.0 · floor 22`, exit 4, and at `22.22.3` exit 0. The driver's branch,
  sourced with a stubbed `run_runtime_tool` returning 4, printed `UNATTENDED check 120 FAILED — ...: node
  20.1.0 · floor 22`. Owed: the unattended suite's arm over a real `--preflight`.
- AC11 — `grep -cE "bypassPermissions|dangerously-skip-permissions|--bare|--safe-mode"` over
  `tools/runtime/conformance.py` printed `0`.
- AC12 — `grep -n "runtime.owner-harness"` over `help/runtime.md` printed line 104, S9's section heading.
- AC13 — under `GOV_HARNESS_TABLES` naming a scratch copy, `write_capability_rows` wrote `hook-bash` at
  2.1.292, `spike.write_rows` then wrote `subagent-start` at 2.1.292, `harness.py capability claude-code
  hook-bash --version 2.1.292` printed the conformance row, the copy kept its header and `[install]`,
  `harness.py --check` over it printed `0 refusal(s)`, and a second conformance write left one `hook-bash` row.
