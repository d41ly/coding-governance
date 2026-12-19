# TOOL-dWellOiledMachine-30 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-30
**Caused-by:** TOOL-dWellOiledMachine-30

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py`, exit 0, and `--offenders` naming none of this pass's names). The criteria were
observed on 2026-12-14 at base `8ac4ed394` with this pass's change applied, from the worktree root, by
`python tools/runtime/shape.py --fixture --plant <case>`, whose experiment plants build a scratch repository under
the temp dir: the role kits copied, their `workflows.toml` given an `experiment` entry with the spec's worked table
over a stub harness, a tracked cases file, the anchor unit's spec and the stubbed record door.

Folded by M3, no design change:
- S1's `experiment` part comes from the named call, not the call's args, so `act-binding.js#checkShapeCall` hashes
  it as named: without it every experiment act's Workflow call differs in `shape` and is denied under `refuse`.
  The one line was declared by `--dispatch --writes` and probed with `node -e`: the call matching the named parts
  answered `[]`, the same named call with the part dropped answered `["shape"]`.
- S4's moved corpus reads the cases path from the kit's `workflows.toml` through `shape.py#read_declared_workflows`,
  which now carries each entry's `[workflow.experiment]` table, and the blob at HEAD of the repository.
- S4's causes are held like the shape parts: `void` under `refuse`, `, recorded` under `record`, and the row's
  `Shape-match` names `experiment`.
- S5's rows carry `Variant`, `Effort`, `Rerun`, `Agents` and `Out-tokens` in place of `Efforts`; an agent whose
  label does not parse is in no row. An experiment run with no parsed label writes no row and no marker.
- The fixture's build is `tFx`, anchor `TOOL-tFx-1`: the anchor walk parses no spec H1 of the slug `fx`.

**Evidences:** TOOL-dWellOiledMachine-30
- AC1 — the `experiment-digest` plant's `shape-digest experiment-stub fx-experiment --json` held an `experiment` part
  of the cases blob, `fan` 4, the worked `reruns` and `variants`; one edited line of the committed cases file
  printed another shape, and `base.medium` set to 2 another again, 3 ok.
- AC2 — the `done` plant's first act, with no rows, carried `done` `{}`; with one row of `Rerun` 2 for
  `base.medium` the named call's args carried `done` `{"base.medium": 2}` and its `args-sha`, which differs from the
  same args with `done` empty; with rows summing 3 for both keys `write_named_call` raised
  `NamedCallRefused` code 3, `experiment — fx-experiment · reruns spent`, and wrote no named call, 3 ok.
- AC3 — the `experiment-rows` plant's `shape.py --check-rows --points <doctored>` over the experiment harness row
  with no `labels` exited 1 naming `row fx-experiment serves an experiment entry and has no labels` and
  `1 finding(s)`; with `labels = "variant.level#n"` it exited 0, `4 row(s) · 0 finding(s)`, 2 ok.
- AC4 — the `reconcile-experiment` plant, at `done` `{"base.medium": 2}`, reconciled `base.medium#3` `clean`; a
  `base.medium#4`, a `base.high#1`, a `base.medium#1` at effort `high` and a cases file committed changed after
  the named call each reconciled `void`, naming `past the 3 reruns of base.medium`,
  `names base.high, no reruns key`, `ran at effort high, not medium` and `the cases cases/fx.jsonl moved`, 5 ok.
- AC5 — the `rows` plant reconciled two `base.medium` and one `house-index.medium` agents `clean`, ending
  `shape-run written · 2 row(s)`; the stubbed door received two `new shape-run --act <act>` calls, `Variant`
  `base`, `Effort` `medium`, `Rerun` 2, and `house-index`, `medium`, 1; written as tracked records,
  `measure_experiment_runs` returned `{"base.medium": 2, "house-index.medium": 1}`, 2 ok.
- AC6 — `grep -n "experiment" runtime.md` in `help/` matched lines naming the bound corpus and `done`.
- Beside them: `shape.py --fixture --plant` `digest`, `check-rows`, `builder-as-reviewer`, `reconcile-shape` and
  `row`, and `act_binding.py --fixture --plant` `named` and `reconcile`, passed over the changed code;
  `shape.py --check-rows` over the tree printed `3 row(s) · 0 finding(s)`;
  `python tools/roles/handoff.py shape-digest tier2-review closing-review` still printed `be20315b828b`
  (PINNED 2026-12-14), unit 19's figure, so a non-experiment entry's shape did not move.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: the experiment plants staged against a digest without the
  experiment part (AC1 red) and a reconcile that reads no label (AC4 red).
- the legs §7 names, `runtime points registry` and `runtime selftest` among them, at the bar; the
  `runtime points registry` leg was refused to this pass by scratch-guard, and `points.toml` was read back
  through `tomllib` only.
