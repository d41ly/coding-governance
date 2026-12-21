# TOOL-dWellOiledMachine-1 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1
**Caused-by:** TOOL-dWellOiledMachine-1

No merge bar, no self-test suite and no gate leg ran in this pass, the naming lexicon's own run
excepted. The criteria were observed on node d, 2026-12-04, at base `438d78cc9`, by the unit's own
CLIs over its fixtures, by probe scripts over scratch repositories under `%TEMP%`, and by one live run
of the spike against `claude` 2.1.332. The suite `tools/runtime/selftest.py`, the `New arm:` of spec
section 7, was not run: its RED-first observation and the legs section 7 lists are owed to the main
loop at the close.

**Evidences:** TOOL-dWellOiledMachine-1
- AC1 — `python spike.py --transcript green` from `tools/runtime/fixtures/spike/` printed
  `spike — subagent-start · yes`, `spike — subagent-stop · yes`, `spike — return-byte-match · yes` and
  `spike — schema-return · yes` and exited 0; the red side, a case with no SubagentStop, read `no` below.
- AC2 — `spike.py --transcript` over `red-stop-workflow`, `red-stop-owner`, `red-stop-stalled` and
  `red-stop-killed` each printed its row `· no` and `spike — red · <case> · <row> reads no`, exit 1.
- AC3 — `spike.py --transcript red-bytes` printed `spike — return-byte-match · no`, exit 1; over
  `red-no-structured` it printed `spike — schema-return · no`, exit 1.
- AC4 — `spike.py --transcript hold` printed `spike — hook-hold-seconds · 120` and
  `spike — hook-hold-timeout · deny`, the planted `hold-300` not counted as held.
- AC5 — a probe running `launch.launch_act` from a scratch repository's `tools/runtime/`, its committed
  policy `runtime.spawn-backend = "headless"`, printed an argv with `-p`, `--output-format json`,
  `--json-schema`, `--agent spike-role` and one `--settings` parsing to
  `{"permissions": {"allow": ["Workflow"]}}`, no `--dangerously-skip-permissions`,
  `--allow-dangerously-skip-permissions` or `--permission-mode`; without `permissions`, no `--settings`.
- AC6 — the same probe under `in-session` returned backend `in-session`, no `--agent`, one
  `--settings`, an argv other than headless's; `'fan': 3` was `in-session` under both values; a fresh
  history committing `"remote"` raised `launch — refused · runtime.spawn-backend "remote" · policy: refused`.
- AC7 — `python spike.py --live` ran every case on node d (about 40 minutes), and
  `spike.py --transcript <cases> --write` over its kept case directories wrote all eleven rows to
  `claude-code.toml` with `binary-version` `2.1.332`, the `claude --version` the run read; `owner-stopped`
  and `stalled`, untriggered, were written `unmeasured`. Record: `2026-12-04-build-TOOL-dWellOiledMachine-1-spike.md`.
- AC8 — `bash adopt-runtime.sh --check` exited 0 here; in a scratch git copy of `tools/runtime/` with no
  policy kit beside it, it exited 2 printing `runtime: refused · the policy kit does not resolve`.
- AC9 — `python spike.py --check` exited 0 (`single-agent-backend headless · runtime.spawn-backend
  default headless`); with `--catalogue` naming a copy whose default is `in-session` it exited 1 naming both.
- AC10 — a probe replacing `check_policy.subprocess.run` with a recorder that runs the `launch.py` call
  recorded the argv `["claude", "-p", "p", "--output-format", "stream-json", "--settings", <LIVE_GRANT>,
  "--verbose"]`, equal to the verb's array plus `--verbose`, its one `--settings` allowing exactly
  `Bash(python stamp.py *)`, `Workflow` and `Agent`, no `bypassPermissions`, and `launch` absent from
  `sys.modules`.
- AC11 — `python tools/policy/presets.py check` printed `presets: check · green · 0 finding(s)` on the
  moved default, and `git grep -c '"runtime.spawn-backend" = "headless"' tools/policy/presets.toml` printed
  4. `policy.py mirror --check` refuses an uncommitted catalogue, so it is read after this commit, beside
  the mirror's own commit, and reported in the pass's return.
