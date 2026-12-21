# TOOL-dWellOiledMachine-995 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-995
**Caused-by:** TOOL-dWellOiledMachine-995

No merge bar and no self-test suite ran in this pass. A hook refused `leg_factory.py --conform`, the argv of the
`gate-leg conformance` leg, so no criterion below rests on that command over the live tree. What was observed was
observed on 2026-12-19 at base `123feedca` with this pass's change applied.

**Evidences:** TOOL-dWellOiledMachine-995
- AC1 — the criterion's `git grep` over `tools/gate-legs.json`, sorted, de-duplicated and with `{prefix}/` read
  as `tools/`, and `git ls-files -- 'tools/*_fixture.py'` gave identical lists of seven paths (PINNED 2026-12-19).
  The kickoff manifest's re-stamp, rev-2's addition, was made and observed by the main loop when it landed this
  pass: `git diff -U0 710b9f0c0 -- memory/guides/SESSION-KICKOFF.md` printed one removed and one added
  `last-audit` line and no other changed line (PINNED 2026-12-19).
- AC2 — owed: `python tools/run-gates/leg_factory.py --conform` is a gate leg, so it is the close's. In its place a
  probe calling `check_fixture_population` directly over the rendered `tools/gate-legs.json` rows returned no finding, 7 tracked and 7 named (PINNED 2026-12-19).
- AC3 — owed: `python tools/run-gates/leg_factory.py --write` with the row deleted, then the `--conform` run, is the
  close's. In its place the same probe with the `runtime waits fixtures` row left
  out of the rows returned one finding, naming `tools/runtime/waits_fixture.py`, 7 tracked and 6 named (PINNED
  2026-12-19). It read a filtered copy of the rows: no registry row was deleted and nothing was re-rendered.
- AC4 — owed: `python tools/run-gates/leg_factory.py --selftest` is a suite, so it is the close's. In its place a
  scratch probe built the selftest's fixture tree with
  `write_fixture` and ran `run_conform` over it. The tracked file gave exit 1 and the finding; the untracked file,
  the file a registry row names, and the plain fixture gave exit 0 and no finding. With the function replaced by
  one returning nothing, the tracked file gave exit 0, so the red case depends on the arm (PINNED 2026-12-19).
  The case table itself has not run.
- AC5 — `door_fixture.py --list` printed 38 names, and the real case `host-parity` held, exit 0 (PINNED
  2026-12-19). The bare loop was read with `check_case` STUBBED: all held gave `38 case(s) · 0 missed`, exit 0;
  two missed gave `38 case(s) · 2 missed`, exit 1. The bare run over the real cases is OWED to the close (§7).
- AC6 — the greps printed 7 budget rows, 7 holding `MEASUREMENT OWED`, 6 names in `runtime.md` and 1 in
  `memory-tree-hygiene.md` (PINNED 2026-12-19).
- AC7 — `py_reads.py --guards` over each of the seven names printed no gap and exited 0 (PINNED 2026-12-19),
  after the widening recorded below.
- AC8 — `grep -c 'fixture population' tools/run-gates/README.md` printed 2, and the sentence names
  `*_fixture.py` (PINNED 2026-12-19).

**Owed to the close (M6):** AC2, AC3 and AC4 by their own commands; the RED-first observation of the four arms §7
declares; the first run of the seven fixture legs, AC5's bare run among them; and each leg's reading, which
replaces the 800 ESTIMATE in `selftest-budgets.txt`. No runtime fixture ran in this pass, so whether any case is
red is unknown.

## Deviation — the runtime guards name the kickoff skill beyond what the import walk reads

S1 widens each guard to what `py_reads.py --guards` walks. That walk added the loop, playbook, roles, runlog and
memory-recall kits to the six runtime rows, and policy, playbook, roles, runlog and memory-recall to the door row.
`lifecycle_fixture.py#write_kit_copies` also copies the kickoff engine's folder, which the walk does not read, and
the graph, lifecycle and progress fixtures build worlds with it. Those three rows add `skills/session-kickoff/`.
The guard is wider than S1 asks and no criterion moves.

## Deviation — the arm drops a caller's `GIT_` variables

S3 spells the population command as `git -C <root> ls-files`. Under a hook, an exported `GIT_DIR` overrides `-C`
and would answer for another repository, so `check_fixture_population` runs it with `GIT_*` removed, as this
file's trigger arm does.
