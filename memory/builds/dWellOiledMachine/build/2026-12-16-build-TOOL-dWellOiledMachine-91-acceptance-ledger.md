# TOOL-dWellOiledMachine-91 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-91
**Caused-by:** TOOL-dWellOiledMachine-91

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py`, `lexicon OK`, no offender in a path this pass touched). The criteria were
observed on 2026-12-16 at base `c2b88904c` with this pass's change applied.

Folded by M3, no design change:
- S4 names the `stall-recorder.test.sh` cases for 81 AC1 and AC2 as `require` calls under a passed clock. The
  two 81 AC2 cases were hook runs too, so all three now call the kit copy's `extractResetUtc`; the 81 AC3 case's
  line count reads the two hook runs left, AC6's and its own, where it read four.
- The fixture's session id is read from the fixture's last line in the suite, never spelled a second time.

**Evidences:** TOOL-dWellOiledMachine-91
- AC1 — `node -e` from `tools/unattended/`, `readLimitRecord` over the fixture payload at
  `2026-09-10T00:25:20Z`, printed `{"reset":"2026-09-10T00:26:40Z","limitRecord":"last"}` (PINNED 2026-12-16).
- AC2 — the same call at `2026-09-10T00:26:41Z` printed `{"reset":"none","limitRecord":"stale"}` (PINNED 2026-12-16).
- AC3 — a scratch copy with `1789003600` at `2026-09-10T00:30:01Z` printed `{"reset":"none","limitRecord":"stale"}`;
  the same copy at `2026-09-10T00:30:00Z`, 300 seconds after the record, printed <!-- PINNED 2026-12-16 -->
  `{"reset":"2026-09-10T01:26:40Z","limitRecord":"last"}`, the bound inclusive (PINNED 2026-12-16).
- AC4 — `session_id: 'other-session'` at the AC1 clock printed `{"reset":"none","limitRecord":"stale"}` (PINNED 2026-12-16).
- AC5 — `readLimitRecord` over a scratch copy with one user line appended, at the AC1 clock, printed
  `{"reset":"2026-09-10T00:26:40Z","limitRecord":"earlier"}`, and `extractResetUtc` on it printed
  `2026-09-10T00:26:40Z` (PINNED 2026-12-16).
- AC6 — `journal.py read --class stall --last 1` printed a line carrying `reset=none` and `limit_record=stale`,
  after the hook ran, exiting 0, on a scratch `git init` fixture under `%TEMP%` binding session `s-91`, the payload
  carrying `cwd`, `hook_event_name`, `session_id`, `error` and the fixture's `transcript_path`, with
  `CLAUDE_PROJECT_DIR` unset; the line's `payload_keys` read `cwd,error,hook_event_name,session_id,transcript_path`
  (PINNED 2026-12-16).
- AC7 — `python tools/runtime/supervise.py --fixture --plant limit` printed
  `supervise: ok · limit · AC4 limit: the recorder journals one stall line carrying the reset`, the check holding
  `reset` and `limit_record` to the planted instant and `last`, and ended `supervise: PASS — 0 failed`
  (PINNED 2026-12-16).

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: `stall-recorder.test.sh`'s 91 AC1 to AC6 cases staged against 81
  S1's reader, which has no `readLimitRecord`, takes the fixture's past reset and writes no `limit_record` key.
- the unattended kit's self-test suites are waived for this landing (README rule 8); the legs §7 names run at the
  bar, `runtime selftest`, `runtime points registry` and `codebase-map coverage + freshness` among them.
- `tools/runtime/limits_fixture.py`, whose stub plants through `run_stall_recorder` a week ahead, was not run here.
