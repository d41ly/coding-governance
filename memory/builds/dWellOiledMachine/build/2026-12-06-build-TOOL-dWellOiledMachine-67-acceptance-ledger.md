# TOOL-dWellOiledMachine-67 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-67
**Caused-by:** TOOL-dWellOiledMachine-67

The builder ran no merge bar, no self-test suite and no gate leg in this pass but the naming lexicon, which
answered OK for the one new function name, `run_shipped_table`. The criteria were observed on 2026-12-07 at base
`5aa2bf7aa`, over the pass's working tree, by running `tools/runtime/act.py --fixture`, its
`--case shipped-table`, `tools/runtime/conformance.py run --replay` and `tools/runtime/harness.py --check`, the
scratch copies under the session scratchpad. The `67 AC3` arm written into `tools/runtime/selftest.py` and the
re-counted `test_act` arm were written and not run.

Owed to the main loop at the close:
- the two section 7 `New arm:` lines' RED-first observations;
- the `runtime selftest` leg over `test_act`'s new count, `act: PASS — 18 case(s) · 0 failed` (DERIVED from the
  fixture run below), and the `67 AC3` arm.

**Evidences:** TOOL-dWellOiledMachine-67
- AC1 — `launch — refused · preset-session-id` — from `tools/runtime/`, `python act.py --fixture --case shipped-table` printed `launch — refused · preset-session-id unmeasured · the act's session cannot be known`, exit 0, the shipped claude-code table holding `unmeasured` (PINNED 2026-12-07); a probe with `harness.read_capability` stubbed to `yes`, then `returned` beside `system:session_id`, printed `launch — branch preset · preset-session-id yes` and `launch — branch returned · preset-session-id returned`.
- AC2 — `--session-id` — `python act.py --fixture` exit 0, last line `act: PASS — 18 case(s) · 0 failed` (DERIVED): the `yes` table's argv carried `--session-id <uuid>`, the `returned` table's record took the stub's start-event id, and planted `unmeasured`, `no` and an eventless `returned` were refused `launch — refused · preset-session-id unmeasured`, `· preset-session-id no` and `· start-event unmeasured`, each `· the act's session cannot be known`.
- AC3 — `start-event · system:session_id` — `python conformance.py run --replay` over a scratchpad copy of `claude-code-2.1.332` whose `main/stream.jsonl` gained the planted `system` `init` line printed `conformance — claude-code 2.1.332 · start-event · system:session_id`; over the shipped record it printed `start-event · unmeasured`, exit 0; `python harness.py --check` printed `harness: 2 table(s), 0 refusal(s)`, exit 0. A `write_capability_rows` probe over scratch table copies replaced the seeded `unmeasured` row in place, one `start-event` row after.
- AC4 — `start-event` — `grep -n "start-event" help/runtime.md` prints the rows table's line and the refusal's in "What a launch is granted".
