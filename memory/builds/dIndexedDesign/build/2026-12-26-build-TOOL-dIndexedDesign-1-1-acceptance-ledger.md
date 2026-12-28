# TOOL-dIndexedDesign-1 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-1
**Caused-by:** TOOL-dIndexedDesign-1

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `9172f8981c` with the pass's edits in
place. The fixture repository of AC6 to AC9 is the suite arm's own, a build `tHand` no design view names, with one
FORKED and one READY unit, both Tier-2; each policy value was committed in it.

**Evidences:** TOOL-dIndexedDesign-1
- AC1 — `check_handoff_unit` — sliced out of the driver, under `derived-ready`: a `FORKED` unit gave one `hand-off
  refused` line naming `FORKED` and returned 1; a `READY` one printed nothing and returned 0.
- AC2 — `check_handoff_unit` — `UNCARRIED` was refused by name under `derived-ready`; `FORKED` and `UNCARRIED` were
  admitted under `status-and-tier`; `THIN` was refused under each of the three values, and `MISSING` with it.
- AC3 — `check_handoff_unit` — under `ready-plus-audit` over a Tier-2 header at `READY`: refused at `none`, at `past 1`
  and at `unread`, each line naming the value and the verdict, admitted at `current`; a Tier-1 header was admitted at
  `none`.
- AC4 — `check_handoff_unit` — the value `ready` was refused by name over a `READY` unit.
- AC5 — `python tools/memory-tree/gen_build_index.py --audit-pins` — over the selftest arm's own repository, its build
  spelled `tOne`: `current`, `past 1` and `none` in unit order, exit 0, the third unit unpinned beside a coverage-lens
  record that pins it; a unit only its audit's own fold moved read `current`; an unknown slug exited 2, naming it.
- AC6 — `bash tools/unattended/unattended.sh --dispatch` — with no policy file the FORKED unit was refused by the hold,
  exit 1, with no `hand-off refused` line; its fork resolved, under a committed `derived-ready` it was declared.
- AC7 — `bash tools/unattended/unattended.sh --dispatch` — under a committed `ready-plus-audit` the READY Tier-2 unit was
  refused naming the value and `audit none`; once a record pinned it at its revision, the dispatch was declared. With
  the index generator refusing, the verdict read `audit unread` and refused.
- AC8 — `bash tools/unattended/unattended.sh --phase` — under `status-and-tier` the move into `BUILDING` was admitted with
  the FORKED unit in the roster; its dispatch was refused by the hold alone, and a THIN unit's by the THIN line.
- AC9 — `bash tools/unattended/unattended.sh --phase` — with no policy file the FORKED unit refused the move by name and
  the phase stayed as it was; with every unit READY the run moved.
- AC10 — `python tools/policy/policy.py get design.handoff` — `derived-ready` with no value set; after `lists --write` the
  key left `tools/policy/unsummarised-keys.txt`, `lists --check` exited 0, and the literal read stands in the driver.
- AC11 — `plan_state` — run over every non-terminal spec at the base: the FORKED ones are the rows of
  `memory/builds/dIndexedDesign/build/2026-12-26-build-TOOL-dIndexedDesign-1-forked-units.md`.
- AC12 — `grep -n design.handoff memory/guides/UNATTENDED-VERBS.md` — the `--dispatch` entry's line names the three
  values, and `cmp` found the guide and its template the same bytes.
- AC13 — `python tools/loop/position.py --fixture --plant witness-armed` — `item.build.resolve` read `unread` with no
  entry and `held` with one, its `[[stand-in]]` row deleted, and the case held; `witness-armed-stand-in` answered
  `invalid-input`, exit 2, naming the item and the row's owner. The loop readme's sentence names `WITNESS_READERS`.

Landed in this commit for other units, as this unit's Edges say. `TOOL-dIndexedDesign-41` S2: the policy-read refusal and
the per-unit one set `_dx_msg`, and the driver's refusal sites, read by `tools/memory-tree/check-arms.py#FAIL_RE`, are as
many as its parent's. `TOOL-dIndexedDesign-49` S2: read by `tools/memory-tree/check-arms.py#signature`, each `_d_why` and
`_dx_msg` cause, this unit's two among them, sits in a test line that asserts its own words.

Each new arm ran alone from its suite's own bytes, every assertion of it ok, and so did the Design exit's arm of
`TOOL-dIndexedDesign-16`, whose function this unit extends. Their RED readings and the suites that hold them are owed to
the close.
