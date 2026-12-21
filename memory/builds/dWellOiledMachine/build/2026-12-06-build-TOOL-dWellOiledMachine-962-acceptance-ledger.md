# TOOL-dWellOiledMachine-962 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-962
**Caused-by:** TOOL-dWellOiledMachine-962

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --check`, OK, and `--suggest` OK for each new function name). The criteria were
observed on 2026-12-13 (PINNED 2026-12-13) at base `bc3333206` with this pass's change applied, from the worktree
root, by the unit's own fixture (`shape_run.py --fixture --plant <case>`, scratch repositories under the host temp
directory) and by direct `python` and `grep` probes.

Folded by M3, no design change:
- S2 closes an act form's fields to `SHAPE_ACT_FIELDS`, but the record door writes `- **Made-by:**` as the last field
  of every typed record, so AC1's door write could not pass a literal reading. `check_shape_run_fields` leaves
  `Made-by` out of the closed set, as the door's content key already does: it is the door's, never the caller's.
- The act plants' scratch repository carries an empty `.unattended.conf`: the door's authority reads the build lease
  through the unattended driver, which refuses a repository with none.
- The plant table's row for `act-equal` asserts exit 0, red on a join, and hits the door's `exists` line, red on a
  second call writing `-shape-run-2.md`; `shape-run: green` stands in its output beside it.
- The row for `act-door-refused` asserts exit 0 and hits the door's `Round is outside the act form's fields`
  refusal, not `shape-run: unarmed`: a door that refuses before its form check (an unreadable build lease, as this
  pass's first fixture run met) also leaves the check unarmed, so `unarmed` alone would pass vacuously
  (fixture-passes-by-finding-nothing). A call that writes is red by the exit, since the check grades the written
  form by the door's own predicate.

**Evidences:** TOOL-dWellOiledMachine-962
- AC1 — `--plant act-equal`: `wrote memory/builds/bFix/build/<date>-build-TOOL-bFix-1-shape-run-1.md key …`, the
  same call again `exists` that path and key, then `shape-run: 1 shape-run record(s) graded`, `shape-run: green`,
  `shape-run: fixture act-equal · exit 0`.
- AC2 — `--plant act-shape-absent`: `shape-run: RED …-shape-run-1.md · Shape is missing`, `shape-run: red`,
  `exit 1`.
- AC3 — `--plant act-door-refused`: `refused shape-run: Shape is missing`, `refused shape-run: Rerun two is not
  \d+`, `refused shape-run: Round is outside the act form's fields, …`, then `shape-run: unarmed — 0 shape-run
  record(s), …`, `exit 0`.
- AC4 — `shape_run.py --parse-line "review-shape kind=act round=1 …"` printed `shape-run: refused · kind`, exit 2.
- AC5 — the `python -c` probe printed `('Kind', 'Agents', 'Out-tokens', 'Caused-by') ('diff-review', 'spec-audit',
  'act')`; the `grep` printed line 823 of `record-kinds.toml` with `fields = ["Kind", "Agents", "Out-tokens",
  "Caused-by"]`, and `record_kinds.read_schema_source` over the row's `source` read the same four.
- The review form beside it: the eight existing plants keep their exits (`equal` 0, the seven red 1), and a scratch
  probe of `new shape-run --review` wrote the review form core-first, `exists` on the second call, `green` under
  the check; `--review` with `--act` is argparse's usage refusal, exit 2.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation in `check-memory-hygiene.test.sh`: each act plant against a check that
  joins an act form to a review, a form check that grades no `Shape`, and a door that admits a field outside the act
  form; its no-git skip count is 33 and its floor 912.
- the legs §7 names: `memory hygiene`, `tier2-review self-test`, `policy fixtures`, and `record_kinds.py --check`
  against the narrowed row.
