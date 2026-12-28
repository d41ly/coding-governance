# TOOL-dIndexedDesign-20 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-20
**Caused-by:** TOOL-dIndexedDesign-20

Every observation is the builder's, on 2026-12-27, node d, over this tree at base `29d9babef5` with the pass's edits in
place. Each plant is a scratch repository `--decompose-fixture` wrote; the verbs were run there, and then the new arm's own
block, `test_reentry_joins`, was run alone outside its suite and every arm of it held.

**Evidences:** TOOL-dIndexedDesign-20
- AC1 — `design_lib.py --reentry tFix --base HEAD~1` — over `--plant reentry-additive` it printed `close record · interface
  added · additive`, level `unit` and route `item.design.unit-spec`, exit 0.
- AC2 — `--reentry tFix --base HEAD~1` — over `--plant reentry-breaking` it printed each of the three changes `breaking`,
  `affected TOOL-tFix-1 TOOL-tFix-2`, level `feature` and route `item.design.decompose`; over `--plant reentry-consumer` one
  `additive` change and `affected TOOL-tFix-3`.
- AC3 — `--reentry` — with `["interface-change"]` committed, `feature` over `reentry-breaking` and `unit` over
  `reentry-additive`; with `["two-plus-units"]`, `feature` over `reentry-additive` and `unit` over `reentry-consumer`.
- AC4 — `--reentry` — with `["review-cross-unit-flaw"]`, `unit` over `reentry-breaking`, `feature` over `reentry-consumer`
  with `--flag review-cross-unit-flaw` and `unit` with `--flag planner-or-owner-flag`; with `["planner-or-owner-flag"]` the
  latter `feature`; with `[]`, no valid revision before it, exit 2 naming `design.reentry`; `--flag interface-change` exit 1.
- AC5 — `--reentry tFix --base HEAD~1 --write` — two runs over `reentry-breaking` wrote `-TOOL-tFix-1-diff-1.md` and
  `-diff-2.md`, each bound `diff TOOL-tFix-1 TOOL-tFix-2`, its `Change`, `Triggers`, `Level` and `Route` as printed.
  Note, TOOL-dIndexedDesign-46 S6: the `<n>` of a `diff` record is the next number free within the build, not within the unit.
- AC6 — `python design_lib.py --input tFix --kind amendment <path>` — over `--plant input` it printed the kind, the path at the
  head's sha8 and route `item.design.reentry`; `--kind plan-revision` printed `item.design.inventory`; `--kind patch` exit 1
  naming the two outcomes; a path the head does not hold exit 1; over a plant with no loop row exit 2.
- AC7 — `python gen_build_index.py --inventory tFix` — with the `inventory` token lent to the bindings reader in process, exit
  0 over `inventory`, and exit 1 over `inventory-missing`, `inventory-unbuilt` and `inventory-amender`, each naming the unit
  and the token. OWED to TOOL-dIndexedDesign-34's pass tip: the same reading by the verb alone, which here exits 2 naming the
  record.
- AC8 — `--inventory tFix` — over `inventory-of`, the token lent, exit 1 naming `TOOL-tOld-1`, exit 0 with a `Verdict` for it,
  and exit 2 with an `Of` revision naming no commit. OWED to TOOL-dIndexedDesign-34's pass tip, as AC7 is.
- AC9 — `record-kinds.toml` — read through `read_record_kinds`, it holds both rows with the tags, form, writers, check, purposes,
  layer, homes, lifecycle, `readers-none` and `unarmed` the spec names, and no tracked record matches either home; `loop.toml`
  holds no `[[stand-in]]` row for the three items, whose `by` and `returns` read as the criterion states, `WITNESS_READERS`
  holds the second's reader, and `check_record_versions` and `check_witness_readers` over this tree refuse nothing. The reader
  answered unheld over a committed `diff` record, and held, with its commit, once the token was lent. OWED to the close:
  `python record_kinds.py --check` and `python tools/loop/loop_items.py check`, each a gate leg.
- AC10 — `python policy.py get design.reentry` — printed the three default members; `python policy.py lists --write` drained the
  key from the unsummarised list; `run_reentry_verb` holds the one literal `read_design_policy("design.reentry", root)` call.
- AC11 — `grep -n "re-design inventory" BUILD-METHOD.md BUILD-METHOD.template.md` — both print the clause naming
  `design.reentry`; `adopt-memory-tree.sh --render` wrote the render, and `wc -c` of it is under its count at the base.
- AC12 — `python tools/loop/loop_table.py move --level feature --from designed --item item.design.reentry --outcome feature` —
  printed `move — feature · designed → decomposed · item.design.reentry` with no `stand-in` part, and `refused —` for `unit`;
  over `--plant reentry-held` the diff printed `level feature` and route `item.design.decompose`. `check_transition_tables` over
  this tree refused nothing. OWED to the close: `python tools/loop/loop_table.py check`, a gate leg.

The plants of `TOOL-dIndexedDesign-8` were written by the module before and after this pass, and each pair is one tree id, so
the one feature-record builder both writers now share moved none of them.

Owed to the close: the legs of the spec's Gates section, and the RED-first reading of the two arms of `test_reentry_joins`: the
first staged by `INTERFACE_CLASSES` giving a removed interface `additive`, the second by row F6 keeping `outcome = "breaking"`.
The first was seen here to fail its arm.
