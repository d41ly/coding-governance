# TOOL-aTetheredBrood-9 — every part of a keeping predicate has a fixture row that only it decides, and the owner-rule arm breaks each part alone

**Status:** CLOSED · rev-1 · 2026-11-26 · node a · Tier-1 · base 3d6c1702 · streams tooling · order 6 · ratified 2026-11-26

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-26-build-TOOL-aTetheredBrood-9-1-acceptance-ledger.md](../build/2026-11-26-build-TOOL-aTetheredBrood-9-1-acceptance-ledger.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-9-1-spec-writer.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-9-1-spec-writer.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-9-2-builder.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-9-2-builder.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-9-brief.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-9-brief.md) | research | TOOL-aTetheredBrood-10 |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 TOOL-aTetheredBrood-10 |

<!-- /gen:spec-records -->

## 1. Goal

Closes H1 of the closing review's round 1
(`reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md`). Rule 2 keeps a
process that is a live registered owner, a named owner or in the reader's own chain, and today only
the named part has a check that fails when it is removed. After this unit, removing any one part of
a keeping predicate of `owner.py#derive_ownership` turns
`process-monitor census selftest` red, on a row the table wants KEPT.

## 2. Scope (IN)

- **S1** — `build_owner_fixture` gains row 132: an alive registered `owner_pid` that no identity
  names, carrying a gone session's identity, wanted KEPT by rule 2. Observed by AC1.
- **S2** — `build_owner_fixture` gains row 131, carrying a gone session's identity, and row 900,
  `OWNED_REPO["self"]`, takes 131 as its parent. Row 131 is wanted KEPT by rule 2. Observed by AC2.
- **S3** — Rows 133 to 135, under §7 F1, so that each part of `check_detached` decides a
  row of its own. Observed by AC3.
- **S4** — `test_every_owner_rule_decides_its_row` also builds one copy of the module per operand of
  each `or` inside the `check_` predicates nested in `derive_ownership`, that operand alone left out.
  It fails naming each part whose copy gets no row wrong that the table wants KEPT. Observed by AC4
  and AC5.
- **S5** — One factory, `build_kit_copy`, builds a module from the edited source of a file of the
  kit. Its four callers use it: `build_owner_without`, `build_tether_with`, the keep-test copy in
  `test_a_live_ancestor_protects_and_the_tree_joins`, and S4. Observed by AC6.

## 3. Non-goals (OUT)

- Any change to `owner.py`. The rules are right; their checks are missing.
- A `leak_shapes.py` case. The census arm is the check the finding names.
- The step-3 keep call, `check_protected_row(kid) or check_elsewhere(kid)`. It sits outside the
  predicates and `test_a_live_ancestor_protects_and_the_tree_joins` already breaks it.
- Splitting an `and` inside an operand, or any `or` outside the `check_` predicates. §4 names the
  inert parts that leaves standing and why none of them keeps a process.
- L1's split of the step-3 reason and every other finding of the review. They are
  TOOL-aTetheredBrood-10's, which writes the same suite after this unit.

## 4. Design

### Where the code was read

At `0a8c61518`, whose `owner.py` blob is `bec8c1cb` and `selftest.py` blob is `4170cfd1`, the blobs
the review cites. Every probe below ran on node a on 2026-11-26 from a scratch script over the
landed files. None started a process.

- Rule 2 is `check_protected_row`, `pid in owners_alive or pid in named or pid in own_chain`
  (`tools/process-monitor/owner.py@bec8c1cb:809`). Rule 5 is `check_elsewhere`
  (`tools/process-monitor/owner.py@bec8c1cb:812`). The detachment of rules 6b and 7a is
  `check_detached`, three parts: SIGHUP ignored, a `nohup` parent, or a listening process in its
  tree (`tools/process-monitor/owner.py@bec8c1cb:817`).
- `owners_alive` is every registered `owner_pid` whose start the table reads ALIVE, `named` is every
  `owner_pid` an identity carries, and `own_chain` is `repo["self"]` and `scan_kin` of it over the
  parent edges (`tools/process-monitor/owner.py@bec8c1cb:800`).
- `selftest.py#build_owner_fixture` names owner pids 100, 120 and 110 in identities, so every alive
  registered owner is also in `named`. Row 900 is `self`, with no evidence and no parent.
- `selftest.py#test_every_owner_rule_decides_its_row` turns each line tagged `# rule N` into `pass`
  through `selftest.py#build_owner_without`. Row 104 is kept by `named` alone.
- Three sites of `selftest.py` each compile edited kit source into a module with their own
  `exec(compile(...))`: `build_owner_without`, the keep-test copy inline in
  `test_a_live_ancestor_protects_and_the_tree_joins`, and `selftest.py#build_tether_with`. S4 would
  be the fourth.

### The probe, at the base and over a prototype

An AST walk took every operand of every `ast.BoolOp` with `ast.Or` inside the `check_` functions
nested in `derive_ownership`, deleted it from a fresh parse, ran `ast.unparse` and `exec`, and called
`scan_owner_mismatch`. Each line lists the rows wanted KEPT that the copy got wrong.

| predicate | part | base | prototype |
|---|---|---|---|
| `check_protected_row` | `pid in owners_alive` | none | 132 |
| `check_protected_row` | `pid in named` | 104 | 104 |
| `check_protected_row` | `pid in own_chain` | none | 131 |
| `check_elsewhere` | the other repository | 112 | 112 |
| `check_elsewhere` | the graphical flag | 111 | 111 |
| `check_elsewhere` | the keep list | 113 | 113 |
| `check_detached` | SIGHUP ignored | 116, 118 | 116, 118 |
| `check_detached` | a `nohup` parent | none | 134 |
| `check_detached` | a listener in its tree | none | 135 |

The population is nine parts, DERIVED by that walk. Four lose nothing at the base: H1's two, and two
parts of `check_detached` that no fixture row reaches. Those two keep a process from being ended just
as rule 2's do, so they are H1's class, not another finding. That is §7 F1.

With every row below added, `scan_owner_mismatch(owner)` was `[]`. The pure owner arms still passed:
`test_every_owner_rule_decides_its_row`, `test_an_owner_is_a_pid_and_a_start`,
`test_a_live_ancestor_protects_and_the_tree_joins`, `test_a_leftover_needs_whole_evidence`,
`test_a_detached_launcher_outlives_its_session`, `test_a_known_task_file_refutes_an_older_call` and
`test_a_blind_source_leaves_no_leftover`.

### The rows

Each is added by the fixture's own `add_row`, at its default start of 5000 unless named.

| row | identity | other keys | want |
|---|---|---|---|
| 131 | `of_g` | none; row 900's `parent` becomes 131 | KEPT, `sg`, rule 2 |
| 132 | `of_g` | start 1000 | KEPT, `sg`, rule 2 |
| 133 | none | image `nohup.exe`, start 4000 | FOREIGN, no owner, rule 1 |
| 134 | `of_a` | parent 133 | KEPT, `sa`, rule 7a |
| 135 | `of_a` | `listens=True` | KEPT, `sa`, rule 7a |

The registry gains one session record, `{"session": SO, "owner_pid": 132, "owner_start": 1000}`.
`SO` is `session-owner`, added to the tuple that mints `SA` to `SR`. No identity names 132, so only
`owners_alive` keeps it. Row 900 takes no identity, so it stays FOREIGN by rule 1 and `own_chain` is
the only part that reaches 131. Rows 133 to 135 are S3's.

Without its part, each row falls to a rule that ends it: 131 and 132 to 6a, 134 and 135 to 7d.
Row 900 is then walked by step 3 under 131 and reads LEFTOVER, which the table also names.

### The arm

`scan_owner_parts(tree)` answers `[(predicate name, or node, operand index)]` for one parse of
`owner.py`. The arm parses once to count, then for each index parses again, deletes that operand, and
builds the copy through `build_kit_copy`. A part is inert when the copy's mismatch holds no row
whose wanted verdict is KEPT. A copy that raises is inert too: a raise shows no row decided.

`check` gains two elements beside the three it holds: the inert parts, as `ast.unparse` of each, wanted
`[]`; and the set of predicate names the walk found, wanted
`{"check_protected_row", "check_elsewhere", "check_detached"}`, so an empty walk reds instead of
passing.

`build_kit_copy(name, source)` compiles and executes `source` as a module whose `__file__` is
`name` under the kit's folder, so its imports resolve as the landed file's do. `build_owner_without`
keeps its tag regex and its refusal, `build_tether_with` keeps its count refusal, and the keep-test
copy keeps its `source.count(line)` element. Each hands its edited source to the factory.

### What the arm does not check

- A protection written inline in a rule line rather than in a `check_` predicate.
- An `and` inside an operand: the other-repository part of `check_elsewhere` is one operand.
- The or-parts outside the predicates that the probe left inert, none of which keeps a process: the
  `mine` part of rule 1 and the `ident['owner_pid'] in session_pids` half-match, whose loss reads
  FOREIGN; the `child == pid` skip of `derive_rival`, whose loss reads UNSURE; `session or launcher`,
  which names an owner; and rule 3's launcher-ancestry part, whose loss falls to rule 4b or 4c,
  both LIVE, so only the reason word moves.
- That the fixture rows are the only way to reach a part. A part reached by a row is all it shows.

### Inventory

`build_kit_copy`, `scan_owner_parts` and the constant `SO`, all in
`tools/process-monitor/selftest.py`. The two functions are graded by `lexicon naming predicates`,
cell `py.function`, with the verbs `build_` and `scan_` their neighbours `build_owner_without`
and `scan_owner_mismatch` use.

### Files touched (estimate)

- `tools/process-monitor/selftest.py`
- `memory/map/generated/symbols.json`, regenerated by the map's generator with `--write`, because the
  two functions are new symbols

### Alternatives rejected

- **A table of hand-typed source strings to remove**: it lists the parts beside what it describes,
  and a part added later is never broken. The walk derives them.
- **A non-empty mismatch as the red test**: removing a part could move an unrelated row. A lost KEPT
  row is the protection itself failing.
- **The AST walk over every `or` of `derive_ownership`**: it is red today on the five parts above,
  none of which keeps a process, and adding rows for them is beyond this finding.

## 5. Acceptance criteria

Each probe calls the kit's own functions from a scratch script, over a copy of `owner.py` held in
memory, and starts no process.

- **AC1** — When `selftest.scan_owner_mismatch` runs over a copy of `owner.py` with
  `pid in owners_alive or ` removed, it names row 132, wanted KEPT by rule 2.
  Red when: row 132 or its registry record is absent, and the list is empty, as at the base.
- **AC2** — When `selftest.scan_owner_mismatch` runs over a copy with ` or pid in own_chain` removed,
  it names row 131, wanted KEPT by rule 2.
  Red when: row 900's parent is not 131, and the list is empty, as at the base.
- **AC3** — When `selftest.scan_owner_mismatch` runs over a copy with the `nohup` part
  of `check_detached` removed, it names row 134. With the listener part removed instead, it names
  row 135. Both are wanted KEPT by rule 7a.
  Red when: rows 133 to 135 are absent, and both lists are empty, as at the base.
- **AC4** — When `test_every_owner_rule_decides_its_row` is called with rows 131 and 132 taken out of
  the fixture, it prints FAIL naming `pid in owners_alive` and `pid in own_chain` as inert. The
  same with rows 133 to 135 out names the `nohup` and listener parts. With every row in, it
  prints `ok`.
  Red when: the arm removes whole tagged lines only, and prints `ok` with the rows taken out.
- **AC5** — When `scan_owner_parts` runs over a parse of the landed `owner.py`, it answers nine parts
  from the three predicates.
  Red when: the walk reads `derive_ownership`'s own body only, and answers no part.
- **AC6** — When `grep -n "exec(compile(" tools/process-monitor/selftest.py` runs, its one hit is in
  `build_kit_copy`, and `test_a_live_ancestor_protects_and_the_tree_joins` and
  `test_tether_ends_through_one_handle`, a caller of `build_tether_with`, each print `ok`.
  Red when: any of the three sites keeps its own `exec`, and the grep prints more than one hit, as
  its three at the base.

## 6. Gates

The kit's suite is the main loop's to run at the close, with the map's leg.

`process-monitor census selftest` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/selftest.py · covers AC4 AC5 · `test_every_owner_rule_decides_its_row` extended, run over the base fixture, where it names the two parts of rule 2 and two of `check_detached` · none

## 7. Open questions

- **F1 — is the population rule 2's predicate alone, or every keeping predicate?** Options:
  (a) `check_protected_row` alone, rows 131 and 132, which is the review's fix and the brief's item;
  (b) every `check_` predicate nested in `derive_ownership`, adding rows 133 to 135.
  With (a), the `nohup` and listener parts of `check_detached` stay with no check that fails, though
  each keeps a process of a live session from being ended, which is H1's class. Round 2's
  verification lens can raise them as a new finding, and the brief's D3 wants no open high. (b) is
  three fixture rows and one wider name set, was prototyped green, and changes no rule. The charter's
  `[class]` rule gates the class. Recommendation (b).
  RESOLVED (agent, 2026-11-26, delegated): (b).
  options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none

## 8. Revision log

- rev-1 · 2026-11-26 · initial draft.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "remove one disjunct of an owner rule predicate and assert the fixture table turns red"`
  ranked generic fixture and removal helpers only. The seam extended is the one read above:
  `selftest.py#test_every_owner_rule_decides_its_row` with `selftest.py#build_owner_fixture` and
  `selftest.py#scan_owner_mismatch`. `build_kit_copy` is the factory the charter's `[reuse]` rule
  asks for, extracted from the three copies that stand today.
- Recall terms used: `owner-rule rule-2 own_chain owners_alive check_protected_row check_detached disjunct mutant fixture-row selftest scan_owner_mismatch build_owner_without rule-stated-with-no-check-that-fails`
