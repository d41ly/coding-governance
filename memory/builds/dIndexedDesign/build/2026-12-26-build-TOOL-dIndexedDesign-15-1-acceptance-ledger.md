# TOOL-dIndexedDesign-15 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-15
**Caused-by:** TOOL-dIndexedDesign-15

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `c96c633e02` with the pass's edits in
place. Each `--plant` case ran through `python tools/memory-tree/plan_streams.py --fixture`, over a scratch repository
it builds and removes, and printed its `PASS` line.

**Evidences:** TOOL-dIndexedDesign-15
- AC1 — `--plant pair-same-order` — `write` exited 1 with one `pairing —` line naming both units, their stream `left` and
  `kits/a/one.py`, and the build folder held no plan; with no plant it exited 0 and printed the record's path.
- AC2 — `--plant pair-cross-stream` — the same line naming `left` and `right`, over units of declared orders 1 and 2.
- AC3 — `--plant foreign-row` — `context` printed the `foreign` line with both units and the path, and `write` and `check`
  each printed `foreign overlap —` with the unit's stream and exited 0.
- AC4 — `--plant order-reversed`, `unit-missing`, `unit-twice`, `unit-foreign`, `unknown-writes` — each `write` exited 1
  with exactly the one finding its arm owes: `order`, `coverage`, `coverage`, `coverage`, `unknown`.
- AC5 — `--plant when-off`, `when-always`, `when-opt-in-asked`, `when-opt-in-silent` — `skip —`, `run —`, `run —` and
  `skip —`, exiting 1, 0, 0 and 1; the last two hold no policy file and read `opt-in`.
- AC6 — `--plant harness-skip`, `harness-run` — under node and the stub the skip recorded no spawn and returned `skipped`;
  the run recorded one, `tPlan · streams · planner`, typed `gov-planner`, at `high`, its prompt naming
  `plan_streams.py context`.
- AC7 — `--plant write`, `recheck` — two records, `-stream-plan-1.md` and `-stream-plan-2.md`, each with its H1 first, every
  planned id on its Serves line and one fence `check_stream_plan` passes; `check` exited 0, then 1 naming the revised unit.
- AC8 — `--plant parallel-step` — `no`, `yes` and `unknown`, and `derive_write_meet` returned the meeting pair.
  Note `TOOL-dIndexedDesign-37 S3`: the verdicts are no longer unchanged, since `derive_write_meet` filters by `check_meet_path` and a step meeting on a root file alone reads `no`.
- AC9 — `python tools/policy/policy.py get design.streams-when` — `opt-in`; the row is out of `unsummarised-keys.txt`, and
  `plan_streams.py` holds the literal call.
- AC10 — `grep -A12 'tag = "item.design.streams"'` — over `tools/loop/loop.toml` it printed `item.design.overlaps` as the
  need and `record-kind.stream-plan` as the return.
- AC11 — `python tools/roles/handoff.py stage-efforts plan` — `{"planner":"medium"}`; `check_roles.py --write`, which grades
  before it writes, exited 0 with no defect over the entry; the `harness-run` case's call with no `roles` threw naming
  `roles` and spawned nothing. The driver ran `check_roles.py` with no flag at the merge: exit 0.

The staged break the spec names was seen by the builder: with the pairing arm asking only two units of one order,
`pair-cross-stream` printed `FAIL` and `pair-same-order` still passed.

Owed to the close: the legs of the spec's Gates section, the RED-first reading of the new `--selftest` arm, and the
harness's first live run, which follows the landing that carries its blob.
