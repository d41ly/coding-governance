# TOOL-dIndexedDesign-16 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-16
**Caused-by:** TOOL-dIndexedDesign-16

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `e21eee3d24` with the pass's edits
and renders in place. The fixtures stood outside the tree. The chain repository of AC2 is the one
`design_lib.write_design_fixture` writes, with `dFixA` for the criteria's `tFixA`, since a chain build's name opens on
a lower-case `d`.

**Evidences:** TOOL-dIndexedDesign-16
- AC1 — `python -c "import design_lib; print(design_lib.read_design_policy('design.coverage', r))"` — `refuse` with the
  key unset, `warn` once the policy file setting it was committed, and still the committed value over an uncommitted
  edit; `design.nope` raised naming the key and the seven it takes.
- AC2 — `python tools/check-spec-tokens.py` — over one stale pin: exit 1 naming `stale` under `refuse`; exit 0 under
  `warn`, `--list` printing the finding `NEAR`; exit 0 under `off`, the join's line saying `design.coverage off`.
- AC3 — `gen_build_index.py --check-coverage` — over the same repository with that spec `INPROGRESS`: exit 1, then 0
  with a `coverage WARN` line, then 0 with `design.coverage is off`.
- AC4 — `gen_build_index.py --design-exit` — a clause dropped from every spec printed `design-exit: build · uncarried`
  with its id and exited 1; carried, with a current reading beside it, it exited 0.
- AC5 — `since` — the view row naming a deviation and holding the amended text: a spec pinning that text's hash drew no
  finding, and one pinning the baseline text's drew `stale`, exit 1.
- AC6 — `derive_ready_state` — over a READY spec the lines name: `UNCARRIED` under `refuse`, `READY` under `warn` and
  `off`; over a FORKED one, `FORKED`; given no lines, it read its own unit. The `plan_state` slice is the same bytes in
  this pass's driver and in its parent's.
  Note, TOOL-dIndexedDesign-38 S1: `plan_state` is compared across this unit's own pass commit and its first parent, never against the base, since
  TOOL-dIndexedDesign-9 S5 moved the slice before it. The two are the same bytes.
- AC7 — `bash tools/unattended/unattended.sh --phase` — into `BUILDING` with an uncarried clause it was refused naming
  the clause and `design.coverage refuse`, the phase unmoved; `--dispatch` of a READY unit with a stale pin was refused
  at check 49; under `warn` both admitted, each finding a `WARN` line naming the ask's file. A design view that was not
  there refused the dispatch as unread, and a blank cutoff printed that nothing is read.
  Note, TOOL-dIndexedDesign-49 S3: `design.coverage refuse holds the Design exit` is armed by its own words, in the `hit` on the
  stale pin at `--dispatch` and the `hit` on the uncarried clause at `--phase`; `design.coverage could not be read` by the `hit`
  after the design view is pointed at a missing file; `whose spec grades THIN` by the THIN arms at `--dispatch`.
- AC8 — `--design-exit` — a clause carried by `implements=` alone read carried whole; a `**Carries:**` line at the same
  hash beside it, one carrier; at another hash, `ambiguous`. An edge dropped in a later revision read `stopped`.
- AC9 — `tier2-review.js` — under a stub runtime: `only` handed the coverage agent alone, its synthesis prompt carrying
  `**Serves:** coverage-lens` and its shape line `coverage=only`, which `shape_run.py --parse-line` read; `skip` handed
  none; `all` was refused naming the three values, and `with` beside `design-audit` naming `unit-spec`.
  `unattended-build.js` under `every-exit` with no `specAudit` scheduled one `only` review.
  Note, TOOL-dIndexedDesign-38 S38: the coverage brief reads a spec's sections by `design_lib.py --section`, the verb TOOL-dIndexedDesign-9 landed.
- AC10 — `coverage: 'only'` — OWED to the main loop: a live run over the planted carrier and its twin. The spawn guard
  admits the harness only at its landed blob, so no run of this branch can make it before the landing.
- AC11 — `--design-exit` — `none` for a unit no reading pins, exit 1; cleared by a `coverage-lens` record at the header
  revision; `past` and the older revision once the spec moved; `blocked` at `## Verdict: BLOCKED`; no lens line under
  `with-spec-audit` with no declared audit, nor under `off`.
- AC12 — `gen_build_index.py --write` — the region headed `design.coverage refuse` and `uncarried units:` named the
  stale spec's unit.
- AC13 — `python tools/policy/policy.py lists --check` — exit 0; neither key stands in the unsummarised list, and
  `derive_carries_coverage` holds the literal read of each, the one value the exit reads.
- AC14 — `grep -n "design.coverage" help/policy.md memory/guides/UNATTENDED-VERBS.md` — both keys and the two refusals;
  `coverage-lens` stands in the closed kind list of `memory/HYGIENE.md`. Each render was written by its kit's renderer
  from its template.
- AC15 — `python -c` — `read_policy_value` with `many` returned the catalogue default's members as a list,
  `read_design_policy` the same list, and without `many` it raised naming the key.

Landed in this commit for other units, as this unit's Edges say. `TOOL-dIndexedDesign-35` S1 to S4: `check-verifier-fanout.js
--slots` admitted the rendered unit-spec literal, no lens literal and no catalogue row holds `coverage`, the agent's finding
reached the skeptics tagged `coverage`, and no checklist share names it. `TOOL-dIndexedDesign-44` S1 to S4: a dead coverage
agent deferred with `find:coverage` pending under both values, an `only` run's note read `(1/1 died)`, and
`find-coverage.json` was reused under its key and dispatched under a stale one. `TOOL-dIndexedDesign-41` S1: the driver's
refusal sites, read by `tools/memory-tree/check-arms.py#branches`, are as many as its parent's. `TOOL-dIndexedDesign-48` S1 and S2: the shared
site's own run stands once in the driver and on the two THIN arms alone. `TOOL-dIndexedDesign-49` S1: each `_d_why` and
`_dx_msg` cause has an arm asserting its own words.

Each new arm ran alone from its suite's own bytes, every assertion of it ok. Their RED readings and the suites that hold
them are owed to the close.
