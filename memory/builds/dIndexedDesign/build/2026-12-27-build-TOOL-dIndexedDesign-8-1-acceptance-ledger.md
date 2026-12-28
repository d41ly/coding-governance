# TOOL-dIndexedDesign-8 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-8
**Caused-by:** TOOL-dIndexedDesign-8

Every observation is the builder's, on 2026-12-27, node d, over this tree at base `b582462e51` with the pass's edits in
place. The fixture criteria were observed by the command each names over a scratch repository `--decompose-fixture` wrote,
and then by the new arm's own block, run alone outside its suite.

**Evidences:** TOOL-dIndexedDesign-8
- AC1 — `python design_lib.py --decompose-fixture <dir> --plant feature` — then `read_feature_designs` returned
  `feature.record-door` with its two units, the interface `record door` with its producer, its one consumer and
  `open_record`, and the boundary `tools/fix/`; a second record naming the feature was refused naming both files.
- AC2 — `python design_lib.py --decompose tFix` — exit 0 and no finding over the clean fixture; `--plant unknown-unit` exit
  1 naming the record and `TOOL-tFix-9`; `--plant undesigned` exit 1 naming the spec that implements `feature.ghost`.
- AC3 — `design_lib.py --decompose tFix` — over `--plant undeclared-interface` exit 1 naming the bullet and `close_record`;
  over `--plant undeclared-interface-row` exit 1 naming the row; over `--plant boundary` exit 1 naming `tools/other/use.py`.
  Note, TOOL-dIndexedDesign-38 S32: the row of `--plant undeclared-interface-row` is read through `read_spec_section(text, "section.design")`, so the
  check owes no `sections` column.
- AC4 — `design_lib.py --decompose tFix` — over `--plant fork-unrecorded` exit 1 naming `TOOL-tFix-1` and `F1`; over the
  plants `fork-recorded`, `fork-resolver` and `fork-pick` exit 0, exit 1 naming the two resolvers, and exit 1 naming both
  picks.
- AC5 — `python -c` — `read_fork_items` gave, over every row of the marker-contract table dated at or after its
  `FORK_ITEM_CUTOFF`, the verdict the table states; a reader that kept quoted text missed two of them. The two awk
  readers' own half is that suite's, owed to the close.
- AC6 — `design_lib.py --decompose tFix` — over `--plant fork-classes` exit 0 with no policy file; under
  `preference-forks-park` exit 1 naming `F1`, the preference fork, alone; under `owner-decides-all` exit 1 naming both, and
  exit 0 with both marks the owner's. The values are the plants `fork-classes-park`, `fork-classes-held` and
  `fork-classes-owner`.
- AC7 — `python policy.py get design.forks` — printed `agents-feature-rich-expandable` with no value set for the key; after
  `python policy.py lists --write` the unsummarised list no longer names it, and `run_decompose_verb` holds the one literal
  `read_design_policy("design.forks", root)` call.
- AC8 — `record-kinds.toml` — loaded with `tomllib`, it holds the three rows, each clean under `check_row`, the two `fields`
  rows with their keys and no record under either home; `loop.toml` holds no `[[stand-in]]` row for the item, and its row
  names `--decompose` and returns `record-kind.feature-design@1`; `check_witness_readers` admits the reader, which answered
  held over a clean fixture and unheld over a faulty one. The plant `unarmed-untyped-empty` printed the unarmed line and no
  red, and one red naming its home with the key out. OWED to the close: `python record_kinds.py --check`, a gate leg.
- AC9 — `grep -n "SPEC_FORK_RECORD_CUTOFF" TEMPLATE-SPEC.md .memory-tree.conf.example` — a line in each, and
  `grep -n "feature design" BUILD-METHOD.md` found the clause, the render inside the byte figure its M1 declares.
  Note, TOOL-dIndexedDesign-38 S16: `SPEC_FORK_RECORD_CUTOFF` ships blank in `.memory-tree.conf`; an owner-attended landing arms it.
- AC10 — `python tools/loop/loop_items.py check` — `check_record_versions` over this tree gave the
  `record-version record-kind.feature-design · 1 ·` line and no refusal naming that kind; `--fixture --plant untyped-version`
  and `--fixture --plant untyped-unregistered` each exited 1 naming its kind. OWED to the close: the verb itself, a gate leg.

The fork reader was also run over every spec of this tree dated on or after `FORK_ITEM_CUTOFF`: none read as anything but
F-item shaped, and no agent-resolved item past `FORK_RECORD_CUTOFF` read as carrying no record that holds.

`TOOL-dIndexedDesign-40` S2 and its S5 for this key: `SPEC_FORK_RECORD_CUTOFF` is blank in `.memory-tree.conf`, with its
blank row in `memory/project/date-cutoffs.txt` and the widen record beside this file.

Owed to the close: the legs of the spec's Gates section, and the RED-first reading of the four new arms, each of whose
staged breaks is named in the comment or the plant beside it. `loop item kind` is red at this pass's base for a reason that
is not this unit's: `item.design.streams` returns `record-kind.stream-plan`, a typed kind no `[[record-version]]` row pins.
