# TOOL-dWellOiledMachine-10 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-10
**Caused-by:** TOOL-dWellOiledMachine-10

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon: the role hook
refused `adopt-process-monitor.sh --check` (the "process-monitor wiring" leg) and a `python -` over
`tools/govkit/selftest.py` (the "govkit selftest" leg), so those were observed by direct probes of the changed
code instead. The criteria were observed on 2026-12-06 at base `a066b34e0`, the first builder's patch applied
and rev-10's S13, S14, S17 and S18 built on it, by the unit's own commands over the tree, over scratch
directories under the run's scratchpad, and over fixture clones under `%TEMP%` (`C:/Temp/dw10h`). The
section 7 `New arm:` lines were written, not run: their RED-first observations, and the legs section 7 lists,
are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-10
- AC1 — `python tools/settings-merge.py --resolve-pack` over a copy of `gate-guard.fragment.json` with no
  `class` exited 2 printing `field class: None is outside refuse, warn, record`, and over one whose `failure`
  is `maybe` exited 2 printing `field failure: 'maybe' is outside closed, open`, each naming the file; every
  one of the 17 tracked `*.fragment.json` resolved with all five scalar pack fields.
- AC2 — `node tools/runtime/dispatch.js PreToolUse` over a scratch table of three `Bash` packs, the refusing
  one second, exited 2 with that pack's stderr and the third pack's marker file was never written; a `warn`
  pack exiting 2 on `Stop` was admitted, exit 0. Owed: `tools/runtime/dispatch.test.sh`.
- AC3 — `python tools/settings-merge.py <every tracked fragment in table order> --check` exited 0 printing all
  17 packs already wired, the settings holding one dispatcher entry per event (PostToolUse's foreign group
  beside it, §8 F8); with `stall-recorder.fragment.json`'s `budget-ms` changed, `--check` exited 1 printing
  `DRIFT`, and exit 0 once restored.
- AC4 — `bash tools/check-wiring.sh --check` in this tree printed `ok packs — 17 pack(s) over 8 event(s) · 1
  foreign entr(ies) declared`. The planted cases are owed: `tools/check-wiring.test.sh`.
- AC5 — the tree's render carries `"onFailure": "block"` on all 9 dispatcher entries and check-wiring printed
  `hook-failure — closed · 9 entr(ies) fail closed`. The `open` session line is owed: `tools/check-wiring.test.sh`.
- AC6 — `BLOCKED by dispatch: pack` refused a scratch pack exiting 1, the line reading `BLOCKED by dispatch:
  pack f failed (exited 1) · hook-failure closed`, exit 2. The budget and `{` cases and the `open` cases'
  `hook-failure` journal lines are owed: `tools/runtime/dispatch.test.sh`.
- AC7 — the spec's `launch.launch_act` call in `tools/runtime/` returned one `--settings` holding
  `{"permissions":{"allow":["Read"],"ask":["Workflow","Bash","PowerShell","Write","Edit","MultiEdit","NotebookEdit","Agent"]}}`
  and `GOV_SESSION_KIND=act`. The no-permissions and moved-baseline cases are owed: `tools/runtime/selftest.py`.
- AC8 — `node dispatch.js PermissionRequest` with `GOV_SESSION_KIND=act` and no pack answered
  `{"behavior":"deny", …}`. The `allowance` and `person` cases are owed: `tools/runtime/dispatch.test.sh`.
- AC9 — owed: `tools/check-wiring.test.sh`, whose `check_packs` cases plant `"allow": ["Bash(*)"]` and a second
  `PermissionRequest` hook.
- AC10 — check-wiring printed every `witnesses.toml` row with its `armed-by`; the missing `Stop` row is owed:
  `tools/check-wiring.test.sh`.
- AC11 — owed: `.githooks/pre-commit.test.sh`.
- AC12 — owed: `.githooks/pre-commit.test.sh`.
- AC13 — in a fixture clone, `check-wiring.sh --fix` in the primary tree, while the linked worktree's branch
  edited `.githooks/pre-commit`, printed `FIXED hooks — core.hooksPath -> …/.git/gov/hooks, the hooks of
  refs/heads/main`, the copy holding main's bytes; with the value unset and a planted line in the copy,
  `--session` in the linked worktree printed `a linked worktree: … neither moved here`, the value still unset
  and the planted line kept; a value planted at the linked checkout printed `UNWIRED hooks — … resolves into
  the checkout`.
- AC14 — in that fixture with a remote, `push-main.sh --prepare` with a trusted copy present and
  `core.hooksPath` `.githooks` exited 2 printing `REFUSING — core.hooksPath is '.githooks', not the trusted
  copy …/.git/gov/hooks`; with the copy removed it printed `hooks-path — no trusted copy yet · run
  check-wiring.sh --fix in the primary tree` and went on. The descriptor reads `version_from` from
  `PUSH_MAIN_VERSION` and `requires = ["run-gates"]`.
- AC15 — `grep -n "point.hook-packs" tools/runtime/points.toml` finds the row with its `purpose` and `contract`;
  the tag index is owed to the `runtime points registry` leg.
- AC16 — `grep -n "runtime.hook-failure\|runtime.attended-judge\|trusted copy" runtime.md` over `help/` matches
  each of the three terms.
- AC17 — `python tools/codebase-map/gen_map.py --write`, then `grep -c "PreToolUse tools/hooks/scratch-guard.js"
  memory/map/generated/inventories.json` printed 1 and `grep -c "tools/runtime/dispatch.js"` printed 0; the
  extractor raised naming `Stop` with that table row removed, and naming `PreToolUse` with no table.
- AC18 — `hook-packs.json` read beside the settings file: the wiring arm's flattened reader of
  `bash tools/unattended/adopt-unattended.sh --check`, run over this tree's settings and table, read
  `gate-guard`, stop-guard, mail-notice and stall-recorder wired, `gate-guard` under a wrong matcher or event
  UNWIRED, and every one UNWIRED over the dispatcher-only settings alone; over the base's settings alone,
  wired. The pre-commit `unattended skill wiring` leg printed `in sync` at this commit. The arm, `fragment(s)
  wired` and `the gate-guard hook is UNWIRED` over a scratch target, is owed: `tools/unattended/adopt-unattended.test.sh`.
- AC19 — `measure_hook_entries` printed `PostToolUse 1 SessionStart 1` over this tree, the same over the base's
  settings alone, and `PostToolUse 0` with the `procmon-report` row removed. The arm is owed:
  `tools/process-monitor/adopt-process-monitor.test.sh`.
