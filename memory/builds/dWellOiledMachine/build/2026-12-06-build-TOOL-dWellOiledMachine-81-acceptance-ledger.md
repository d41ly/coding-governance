# TOOL-dWellOiledMachine-81 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-81
**Caused-by:** TOOL-dWellOiledMachine-81

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --suggest extractPayloadKeys --as js.function`, OK). The criteria were
observed on 2026-12-16 at base `04fbe8cb6` with this pass's change applied, from the worktree root.

Folded by M3, no design change:
- The new arm in `tools/unattended/stall-recorder.test.sh` plants the payload field by copying the fixture
  record's own `quotaLimits`, so AC4's `git grep` names no fourth file.
- `tools/runtime/limits_fixture.py`'s "does not check" paragraph names the stub's transcript beside its payload.

**Evidences:** TOOL-dWellOiledMachine-81
- AC1 — `node -e` over `extractResetUtc({transcript_path: <root>/tools/runtime/fixtures/stall/limit-transcript.jsonl})`
  printed `2026-09-10T00:26:40Z` (PINNED 2026-12-16).
- AC2 — the same call with no `transcript_path`, and with a missing file, printed `none`; a scratch transcript
  whose only limit record sat before a 300-line pad past the 262144-byte tail, one whose last record's `resetsAt`
  was a string, and one at `-5` each printed `none` (PINNED 2026-12-16).
- AC3 — the recorder over a bound scratch `git init` fixture, handed keys `session_id`, `transcript_path`,
  `error` and `bad-key`, then `journal.py read --class stall --last 1` printed
  `payload_keys=error,session_id,transcript_path` and `reset=2026-09-10T00:26:40Z` (PINNED 2026-12-16).
- AC4 — `git grep -n "resetsAt" -- tools/runtime tools/unattended` named three files: `tools/unattended/stall-recorder.js`,
  `tools/runtime/supervise.py` inside `run_stall_recorder`, and `tools/runtime/fixtures/stall/limit-transcript.jsonl`
  (PINNED 2026-12-16).
- AC5 — `python tools/runtime/supervise.py --fixture --plant limit` printed
  `supervise: ok · limit · AC4 limit: the recorder journals one stall line carrying the reset`, the limit-hold
  `ok` line, and ended `supervise: PASS — 0 failed` (PINNED 2026-12-16).

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: `tools/unattended/stall-recorder.test.sh`'s `81 AC1`-`81 AC3`
  checks against the base's `extractResetUtc`, which reads the payload's `quotaLimits`, and a key list carrying
  `bad-key`.
- the legs §7 names at the bar: `unattended kit gate`, `lexicon naming predicates`, `spec tokens`,
  `memory hygiene`, `runtime selftest` (its fixture-list equality over the new `fixtures/stall/` row) and
  `runtime points registry`.
