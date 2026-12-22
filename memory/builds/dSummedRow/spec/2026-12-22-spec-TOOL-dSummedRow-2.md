# TOOL-dSummedRow-2 — `merge-rows.py --check` grades every `merge=rows` path's reconcile rule, and the rule table against the factory's directions

**Status:** CLOSED · rev-2 · 2026-12-22 · node d · Tier-2 · base 83efb38c · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-dSummedRow-1-reuse-scout.md](../build/2026-12-22-build-TOOL-dSummedRow-1-reuse-scout.md) | research | TOOL-dSummedRow-1 |
| [2026-12-22-build-TOOL-dSummedRow-1-runlog-a52346be.md](../build/2026-12-22-build-TOOL-dSummedRow-1-runlog-a52346be.md) | log | TOOL-dSummedRow-1 |
| [2026-12-22-build-TOOL-dSummedRow-2-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-dSummedRow-2-1-acceptance-ledger.md) | journal | — |
| [2026-12-22-build-TOOL-dSummedRow-2-deviation-3.md](../build/2026-12-22-build-TOOL-dSummedRow-2-deviation-3.md) | deviation | — |
| [2026-12-22-build-TOOL-dSummedRow-2-deviation-4.md](../build/2026-12-22-build-TOOL-dSummedRow-2-deviation-4.md) | deviation | — |
| [2026-12-22-build-TOOL-dSummedRow-2-deviation-5.md](../build/2026-12-22-build-TOOL-dSummedRow-2-deviation-5.md) | deviation | — |
| [2026-12-22-build-TOOL-dSummedRow-2-red-fix-1.md](../build/2026-12-22-build-TOOL-dSummedRow-2-red-fix-1.md) | red-fix | — |
| [2026-12-22-build-TOOL-dSummedRow-2-widen-2.md](../build/2026-12-22-build-TOOL-dSummedRow-2-widen-2.md) | widen | — |
| [2026-12-22-prompt-TOOL-dSummedRow-1-brief.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-1-brief.md) | research | TOOL-dSummedRow-1 |
| [2026-12-22-prompt-TOOL-dSummedRow-1-spec-brief.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-1-spec-brief.md) | research | TOOL-dSummedRow-1 |
| [2026-12-22-prompt-TOOL-dSummedRow-2-1-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-2-1-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dSummedRow-2-2-spec-writer.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-2-2-spec-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dSummedRow-2-build-brief.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-2-build-brief.md) | research | — |
| [2026-12-22-prompt-TOOL-dSummedRow-2-fold.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-2-fold.md) | research | — |
| [2026-12-22-review-TOOL-dSummedRow-1-closing-diff-round1.md](../reviews/2026-12-22-review-TOOL-dSummedRow-1-closing-diff-round1.md) | diff-review | TOOL-dSummedRow-1 |

<!-- /gen:spec-records -->

## 1. Goal

The row-merge driver's `--check` leg reds a ledger direction with no reconcile rule, a rule for no
direction, and a `merge=rows` path the driver would merge by no declared rule. The next direction or
registry added without a rule then reds at the bar, not at a landing.

## 2. Scope (IN)

- **S1** — `check_rule_table(rules, directions)` in `tools/memory-tree/merge-rows.py` grades the
  rule table TOOL-dSummedRow-1 adds against the ledger factory's `DIRECTIONS`, both ways. It returns
  one finding per direction with no rule and one per rule keyed by no direction. Observed by AC1.
- **S2** — `read_reconcile_class(path, lines, rules)` classes one side as the driver does: an
  instruction manifest, a ledger with its rule, or the generic bullet plane. It raises `ValueError`
  for a first line opening `# ledger` that does not parse, and for a parsed direction with no rule.
  Observed by AC2.
- **S3** — `check_reconcile_rules(root, tracked, rules)` classes every tracked path whose
  `git check-attr merge` reads `rows`, and returns its findings with a tally by class and by rule.
  `read_merge_attrs(root, paths)` is the one `check-attr` read, extracted from `cmd_check`, which
  then reads the governed paths' attributes from it. Observed by AC3.
- **S4** — `cmd_check` runs both grades after the view-refusal probe. A finding exits 1 and names
  each finding on stderr. Observed by AC4.
- **S5** — A green `cmd_check` prints one more stdout line counting the paths graded per class and
  the ledger homes per rule, every class and every rule of the table at zero included. Observed by
  AC5.
- **S6** — The `cmd_check` docstring and the module docstring's `--check` paragraph name the grade
  and what it does not check. Observed by AC6.
- **S7** — The arms of §7 in `tools/memory-tree/merge-rows.test.sh` group 53. Observed by AC1, AC2,
  AC4 and AC5, whose probes make the same observations directly.

## 3. Non-goals (OUT)

- The rule table itself, its rule words and the driver's merge behaviour: TOOL-dSummedRow-1's.
- Whether a rule is RIGHT for a population. This build decided one rule per direction; the leg
  grades that a rule exists.
- A path routed to another driver, `merge=ours` included, and an untracked path.
- Grading an instruction manifest's entries, or the generic plane's both-changed rule, already a row
  conflict.
- The ledger header grammar and the `[[ledger]]` registration fields.
- The leg's name, tag or purpose in `tools/gate-legs.json` and `tools/govkit/registry.toml`.
- `memory/project/code-purpose-pending.txt` and `tools/push-main.sh`, a sibling build's.

### Edges

- **consumes-from** `TOOL-dSummedRow-1` — the direction-keyed rule table in `merge-rows.py`, a
  mapping from each direction to its rule word. Without it S1 has nothing to grade and S2 no rule to
  name.

## 4. Design

### What the code does today

| Fact | Where |
|---|---|
| `--check` asks `git check-attr` only of the paths the conf derives: `DECISIONS.md`, the family shards and, under `builds`, each build's `BACKLOG.md` | `tools/memory-tree/merge-rows.py#derive_governed_paths` |
| It parses the `check-attr -z` triples inline, keyed back by path | `tools/memory-tree/merge-rows.py@71062f47:1710` |
| Its green line names the governed count, the mode and the armed refusal | `tools/memory-tree/merge-rows.py@71062f47:1746` |
| `merge` classes a manifest by its basename before anything else | `tools/memory-tree/merge-rows.py@71062f47:1458` |
| `merge` then asks `check_ledger` of the three sides, and a parse selects the ledger plane | `tools/memory-tree/merge-rows.py@71062f47:1485` |
| A `%A` or `%B` header that does not parse keeps the generic plane, with no word said | `tools/memory-tree/merge-rows.py@71062f47:861` |
| The driver reads the factory from its own kit directory | `tools/memory-tree/merge-rows.py#resolve_ledger_factory` |
| The factory's directions | `tools/memory-tree/legacy_ledger.py@af0f4873:134` |
| A header parses with ANY direction word, since the pattern reads it as `\S+` | `tools/memory-tree/legacy_ledger.py@af0f4873:141` |

Measured at BASE `83efb38c` (PINNED 2026-12-22, `git ls-files -z | git check-attr -z --stdin merge`
and the driver's own `check_manifest` and `check_ledger` over each path):

- 239 tracked paths read `merge: rows` (PINNED 2026-12-22).
- Of those, 3 are manifests, 47 are ledgers and 189 are generic (PINNED 2026-12-22).
- The ledgers' directions: shrink-only 37, declared-set 5, ceiling 3, append-only 2 (PINNED 2026-12-22).
- 47 paths open `# ledger`, and every one of them parses (PINNED 2026-12-22).
- The `check-attr` read over all 19887 tracked paths took 0.15 seconds (PINNED 2026-12-22).

### The two grades

`check_rule_table(rules, directions)` returns, in `directions` order, `direction <d> has no reconcile
rule` for each direction absent from `rules`. It then returns, in sorted order, `rule for <k> names
no direction legacy_ledger declares` for each key of `rules` absent from `directions`. `cmd_check`
calls it with the table and `resolve_ledger_factory().DIRECTIONS`.

`read_reconcile_class(path, lines, rules)` decides in the order `merge` does, through the driver's own
predicates:

1. `check_manifest(path)` true: `("manifest", "")`.
2. `check_ledger(path, [lines, lines, lines])` true: the direction is `parse_header` of the first
   line's body. A direction in `rules` gives `("ledger", rules[direction])`. Any other raises
   `ValueError` naming the path and the direction.
3. Else, a first line whose body opens `# ledger` raises `ValueError` naming the path and saying the
   header does not parse, so the driver would merge it on the generic plane.
4. Else `("generic", "")`.

`check_reconcile_rules(root, tracked, rules, *, attrs=None)` takes the paths `attrs` answers `rows`
for, where `attrs` is a `read_merge_attrs(root, tracked)` answer the caller already holds. With
`attrs` absent it reads that answer itself, so the three-argument form AC3's probe calls still holds
(`tools/memory-tree/merge-rows.py#check_reconcile_rules`). It reads each path with `read`, the
driver's own reader, from the working tree under `root`, and classes it. A path that cannot be read
is a finding naming it. It returns `(findings, tally)`, where `tally` maps each class to its count
and `"rules"` to a map from every rule word of `rules` to its count of ledger homes.

`read_merge_attrs(root, paths)` runs `git check-attr -z merge --stdin` once through `_git` and returns
`{path: value}`, keyed by each triple's own path field as today. `cmd_check` calls it once over every
tracked path, its governed half reads its paths' values from that map, and it passes the same map to
`check_reconcile_rules` as `attrs`, so the leg makes one `check-attr` call.

### Output

A finding of either grade prints, on stderr, one line
`merge-rows: check FAILED — <n> reconcile-rule finding(s): a merge=rows path or a ledger direction
has no declared rule`, then each finding indented, and `cmd_check` returns 1. Both grades run before
it returns, so a run names the findings of both.

A green run prints, after the existing green line, on stdout:

```
merge-rows: check · <n> merge=rows path(s) graded: <a> manifest, <b> ledger, <c> generic · ledger rules: <word> <k>, <word> <k>
```

The rule words are sorted, and each word of the table appears once whatever its count. Over this
tree it reads 239 paths, 3, 47 and 189 by class (PINNED 2026-12-22, a DERIVED figure at each run).

The rows population cannot be empty when the grade runs. The governed half refuses an empty governed
population first, and every governed path must already read `rows`. A tree with no ledger home prints
`0 ledger` and every rule at 0, which an adopter's tree legitimately does.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `check_rule_table` | function, `merge-rows.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `read_reconcile_class` | function, `merge-rows.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `check_reconcile_rules` | function, `merge-rows.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `read_merge_attrs` | function, `merge-rows.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `write_staged_driver` | shell function, `merge-rows.test.sh` | the lexicon's `sh.function` cell (`--suggest --as sh.function`: OK) |
| `write_ledger_home` | shell function, `merge-rows.test.sh` | the lexicon's `sh.function` cell (`--suggest --as sh.function`: OK) |

Group 53 of `merge-rows.test.sh` defines the two shell helpers, each with a purpose comment.
`write_staged_driver` is the `cmp`-guarded `sed` rewrite of a fixture's driver copy, which arm (g)
stages twice over the real table (`tools/memory-tree/merge-rows.test.sh#write_staged_driver`).
`write_ledger_home` plants and commits `memory/project/zprobe.txt` with a given first line, which arms
(h) and (i) plant three times in one repository
(`tools/memory-tree/merge-rows.test.sh#write_ledger_home`).

### Files touched (estimate)

- `tools/memory-tree/merge-rows.py`
- `tools/memory-tree/merge-rows.test.sh`
- `memory/map/generated/symbols.json`, re-rendered for the four new functions
- `memory/project/shell-role.txt`, its `tools/memory-tree/merge-rows.test.sh` row: §7's arms land in
  the suite over the count that row held, so the portability leg owes a widening. The pass leaves the
  shrink-only ledger, shared across builds and outside its write set, as it stands; the main loop
  widens the row, recorded as `2026-12-22-build-TOOL-dSummedRow-2-widen-2`
  (`memory/project/shell-role.txt@2c5dc7d725:84`).

### Rollout

One commit, after TOOL-dSummedRow-1 is CLOSED. The prompt record's limitation that each unit bumps
the kit's version does not hold here: the lander mints kit versions at the landing
(`tools/push-main.sh@a9970088:27`, TOOL-aMendedFleet-65), so this unit writes no version.

### Alternatives rejected

- **Grade only the 47 ledger homes, found by their header.** A home whose header stopped parsing is
  exactly the one that header search misses, and the generic count is what shows the population was
  read whole.
- **Take the population from `derive_governed_paths`.** It holds no ledger home and no manifest, so
  the grade would pass by finding nothing.
- **Have `merge` call `read_reconcile_class`.** `merge` classes three sides and refuses disagreeing
  headers; the grade classes one. Both call the same `check_manifest` and `check_ledger`, so each
  class is decided once, and the edit would rewrite lines TOOL-dSummedRow-1 owns.
- **Widen the leg's purpose to name the rule grade.** The purpose is declared in
  `tools/govkit/registry.toml` and rendered into `tools/gate-legs.json`, so the edit reaches the
  deployer kit for no change of behaviour. The present purpose names its subject, `merge=rows`
  paths, which the new grades also grade.
- **Red a tree with no ledger home.** An adopter with no ledger is legal; the green line's `0 ledger`
  states it.

## 5. Production-readiness checklist

- **security** — No new write path. The grade reads tracked files and git attributes only.
- **perf / scale** — One `check-attr` call over the tracked tree replaces the call over the governed
  paths, and 239 small files are read (PINNED 2026-12-22). The leg's ceiling of 300 is not approached.
- **error / empty / loading states** — An unreadable path is a finding. A ledger-less tree prints its
  zeros. The rows population is non-empty whenever the grade runs, as §4 says.
- **observability** — Each finding names its path or direction. The green line counts every class and
  every rule.
- **risks** — A file whose first line opens `# ledger` only by chance reds; none exists today, and
  such a file is better renamed than merged as a broken ledger. A rule table spelled as a non-mapping
  breaks S1; TOOL-dSummedRow-1 declares it a mapping.
- **testing** — The arms in §7, each seen red first, and the probes of §6.
- **migration** — None. No file format moves.
- **user docs** — N/A — no `help/` page documents the row-merge driver's `--check`; its docstrings are
  its documentation, and S6 updates them.

## 6. Acceptance criteria

The probes are Python run with `python -B` from the worktree root. `mr` is
`tools/memory-tree/merge-rows.py` loaded by path through `importlib.util.spec_from_file_location`,
`ll` is `mr.resolve_ledger_factory()`, and `T` is the rule table TOOL-dSummedRow-1's §4 Inventory
names. A fixture repository sits under the system temp folder: `git init`, this worktree's
`.memory-tree.conf`, a copy of every `tools/memory-tree/*.py` and `merge-rows.sh` under
`tools/memory-tree/`, `memory/DECISIONS.md` and `memory/backlog/TOOL.md`, and a `.gitattributes`
routing both to `merge=rows`, committed, as group 53's `mkcheckrepo` builds one. `fx` is the
fixture's own `tools/memory-tree/merge-rows.py` loaded by path the same way, so its anchor root is the
fixture, and a call of `fx.cmd_check([])` is read with stdout and stderr captured.

- **AC1** — When a probe calls `mr.check_rule_table(T, ll.DIRECTIONS)`, it returns an empty list.
  With `ceiling` taken out of a copy of `T` it returns one finding naming `ceiling`, and with a key
  `widening` added it returns one finding naming `widening`.
  Red when: the grade compares one way only, so the added key passes.
- **AC2** — When a probe calls `mr.read_reconcile_class` with lines whose first line is
  `# ledger · zprobe · key site path · direction shrink-only · drain hunk`, it returns `("ledger",
  T["shrink-only"])`. The same header naming `direction widening` raises `ValueError` naming
  `widening`. The first line `# ledger · zprobe · direction shrink-only` raises `ValueError` naming the
  path. A path whose basename is `instructions.toml` returns `("manifest", "")`, and a bullet file returns
  `("generic", "")`.
  Red when: the unparseable header falls to the generic plane, as `check_ledger` alone lets it.
- **AC3** — When a probe calls `mr.check_reconcile_rules` over this repository with its tracked paths
  and `T`, the findings are empty. The class counts sum to the number of tracked paths that
  `git check-attr merge` answers `rows` for, re-derived in the probe, and the ledger count equals how
  many of those paths open `# ledger`.
  Red when: the population is the governed paths, or a ledger home is counted generic.
  - figure: DERIVED at the probe. At BASE the counts read 239 paths, 47 of them ledgers (PINNED
    2026-12-22).
- **AC4** — When a probe calls `fx.cmd_check([])` in the fixture holding a committed ledger home
  `zprobe.txt` in its memory root's `project` folder, routed `merge=rows`, whose header names
  `direction widening`, it returns 1 and its stderr names that path and `widening`. With the header
  replaced by one that does not parse it returns 1 naming the path. With the fixture's driver copy
  holding a table with no `ceiling` row it returns 1 naming `ceiling`.
  Red when: `cmd_check` computes the findings and still returns 0.
- **AC5** — When a probe calls `fx.cmd_check([])` in the fixture with a valid `shrink-only` home at
  that path, it returns 0 and its stdout carries `merge=rows path(s) graded:` with `1 ledger` and
  `T["shrink-only"]` counted 1. The fixture with no ledger home returns 0 and prints `0 ledger`, each
  rule word at 0.
  Red when: the line is printed only where a ledger was graded.
- **AC6** — When a probe reads `mr.cmd_check.__doc__`, it names the reconcile-rule grade and states that
  it does not check a path another driver merges or whether a rule is right for its population, and
  `mr.__doc__`'s `--check` paragraph names the grade.
  Red when: the grade lands with no statement of what it cannot see.

## 7. Gates

`row-driver view refusal` · `row-keyed merge driver replay` · `memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

The spec-token checker names any further leg a path under §4 trips; the main loop owes those as
listed there.

New arm: tools/memory-tree/merge-rows.test.sh · covers AC1 AC4 · group 53 copies the fixture's driver and deletes the `ceiling` row of the rule table, then adds a `widening` row, each copy `cmp`-guarded as arm (e) is, each `--check` red naming the direction · none
New arm: tools/memory-tree/merge-rows.test.sh · covers AC2 AC4 · group 53 plants a `merge=rows` ledger home whose header names `widening`, then one whose `# ledger` header does not parse, each `--check` red naming the path · none
New arm: tools/memory-tree/merge-rows.test.sh · covers AC5 · group 53's valid `shrink-only` home is green with `1 ledger`, and `mkcheckrepo`'s plain tree green with `0 ledger` · none

No pass runs the replay suite. The main loop sees each arm red, on its staged break, and green by a
direct `--check` in the arm's fixture; the suite itself waits for the owner's typed `slow suites:`
line and is named owed until then.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft, from `2026-12-22-prompt-TOOL-dSummedRow-1-spec-brief` unit 2 and
  the prompt record's A4, grounded at `83efb38c`.
- rev-2 · 2026-12-22 · §4 · fold: §4 The two grades gives `check_reconcile_rules` its keyword-only
  `attrs`, §4 Inventory names the suite's `write_staged_driver` and `write_ledger_home` helpers, and
  §4 Files touched names the `shell-role.txt` row the main loop widens, as commit `7bf7ca3ea8` built
  them, per 2026-12-22-build-TOOL-dSummedRow-2-deviation-3,
  2026-12-22-build-TOOL-dSummedRow-2-deviation-4, 2026-12-22-build-TOOL-dSummedRow-2-deviation-5.

## 10. Reuse audit

The seams extended are `cmd_check`, `check_manifest`, `check_ledger`, `read`, `_git` and
`resolve_ledger_factory` in `tools/memory-tree/merge-rows.py`, and `DIRECTIONS` and `parse_header` in
`tools/memory-tree/legacy_ledger.py`, named in the prompt record's Reuse section. The classing calls
the driver's own predicates, so no class is decided twice. The `check-attr` triple parse is extracted
at its second use into `read_merge_attrs`. The scout record behind the ledger class is
`2026-10-25-build-TOOL-dWitnessedBar-1-reuse-scout-c`; the recall probe's top hit is that record's
note that nothing tracked a ledger's direction, which this unit's grade now does.

`gotchas.py --for-paths` over the two kit files selects `fixture-passes-by-finding-nothing`, answered
by the green line's counts and AC3's re-derivation, and `staged-break-substitutes-a-synthetic-value`,
answered by AC4's break of the driver's real table. `gen_build_index.py --asks --path` names no open ask
for the driver's `--check`.

Recall terms used: merge-rows check-attr merge=rows ledger direction DIRECTIONS cmd_check reconcile
rule vacuous population governed paths
