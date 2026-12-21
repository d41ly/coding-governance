# TOOL-dWellOiledMachine-32 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-32
**Caused-by:** TOOL-dWellOiledMachine-32

The builder ran no merge bar, no self-test suite and no gate leg in this pass but the naming lexicon, which
answered OK for each new function name (`start_act`, which it refuses, is built as `build_act_launch`). The
criteria were observed on 2026-12-07 at base `f1c904f67`, over the pass's working tree, by running
`tools/runtime/act.py --fixture`, `tools/memory-tree/build_records.py --fixture --plant <case>` and probes of
`tools/runlog/record.py` under the session scratchpad. The arms written into `tools/runtime/selftest.py`,
`tools/runlog/selftest.py` and `tools/memory-tree/check-memory-hygiene.test.sh` were written and not run.

Owed to the main loop at the close:
- the three section 7 `New arm:` lines' RED-first observations;
- AC7, AC11 and AC12 through `runlog.py check-records`, the leg's own command line, which the role's
  scratch-guard refuses; the probe below graded the same function over the same population;
- the record-kind registry's leg (`record_kinds.py --check`) over the new `act` row.

**Evidences:** TOOL-dWellOiledMachine-32
- AC1 — `derive_act_id` — from `tools/runtime/`, `act.py --fixture` exit 0, last line `act: PASS — 14 case(s) · 0 failed` (DERIVED): one input twice gave one `act-` id of 12 hex digits, another launch time a different one.
- AC2 — `--session-id <uuid>` — the same run: the `claude-shaped` table's launch carried it and the pending record held that UUID in `session` before the spawn; the shipped `unmeasured` row was refused `launch — refused · claude-code · no session id it can key`.
- AC3 — `check_act_ready` — the same run: under the `codex-shaped` table the record read `session: pending` and `act.py ready` exited 1 at 0.4s, then held the stub's id and exited 0.
- AC4 — `act — launch failed · <act> · no start event in 2s` — the same run: the silent stub under `GOV_ACT_START_SECONDS=2` printed it, exit 3, its pid gone, `state: failed`, no act record in the build folder.
- AC5 — `write_act_record` — the same run: the record written through `gov_record.py new act`, `Act` the act id, `Caused-by` `EXMP-tAct-1`, `Tokens-in` 123, `Tokens-out` 512, `Wall` `7m47s` from `duration_ms` 467000 (each PINNED 2026-12-07 in the fixture's stub); `Wall: withheld` under `tokens`, all three withheld under `none`; a second call for one act `exists`.
- AC6 — `Transcript` — the same run: `Session` and `Transcript` carried the UUID under `session`, and both read `withheld` under `act-only` and `salted`.
- AC7 — `harness-session` — `record.check_record` over a landed run record with one `acts` fact, table row and `Data` twin added: clean under `session`; under `act-only`, `salted` and an unread key the `session` cell refused by the `harness-session` class and the `uuid` rule on the row and its twin; an act id of 11 hex digits refused naming the `act-id` class under `session` and `act-only`.
- AC8 — `session: pending` — `grep -n "session: pending\|trace.identity\|trace.cost" runtime.md` from `help/` matches each.
- AC9 — `tag = "record.act"` — `build_records.py --fixture --plant typed-kinds` printed the `act` record `bound` and `PASS typed-kinds — 20 typed kinds bound` (DERIVED); `grep -n -A12 'name = "act"' record-kinds.toml` prints the tag, `layer = "layer.runtime"`, `lifecycle = "frozen"`, the `purpose` cell and the factory-sourced `source`; `grep -n '`act`' memory/HYGIENE.md` names the kind.
- AC10 — `lease-xLeased` — `build_records.py --fixture --plant node-writer` exit 0, `PASS node-writer — 5 cases`: another session's lease and another node's lease each refused exit 2 naming the holder, `CLAUDE_CODE_SESSION_ID=s-other` under the `s-run` lease refused, and the sessionless mint under the run's own lease `wrote` with `Made-by` the lease.
- AC11 — `uuid` — the same `record.check_record` probe under `session`: the admitted `session` cell and its twin clean; a UUID in the row's `tokens` cell, in an `Anomalies` row's cell, or in the `units` fact refused by the rule at its line; under `act-only` the `session`-cell UUID refused by it.
- AC12 — `## Coverage` — `record.check_record` over each of the 40 landed run records (PINNED 2026-12-07) refused none; the `acts` fact under it refused; `RECORD_SCHEMA['headings']` prints the base's eight, `Data` last. `runlog.py record dWellOiledMachine` rendered `- acts: - · shown -`, since `gov_record.py find` exits 1 in this tree on an import of the playbook kit's extractor, outside this unit.
