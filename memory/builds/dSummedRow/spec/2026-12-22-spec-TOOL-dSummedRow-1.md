# TOOL-dSummedRow-1 — a ledger row both sides changed merges by its direction's reconcile rule, or conflicts

**Status:** CLOSED · rev-2 · 2026-12-22 · node d · Tier-2 · base 83efb38c · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-dSummedRow-1-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-dSummedRow-1-1-acceptance-ledger.md) | journal | — |
| [2026-12-22-build-TOOL-dSummedRow-1-deviation-1.md](../build/2026-12-22-build-TOOL-dSummedRow-1-deviation-1.md) | deviation | — |
| [2026-12-22-build-TOOL-dSummedRow-1-deviation-2.md](../build/2026-12-22-build-TOOL-dSummedRow-1-deviation-2.md) | deviation | — |
| [2026-12-22-build-TOOL-dSummedRow-1-disposition-1.md](../build/2026-12-22-build-TOOL-dSummedRow-1-disposition-1.md) | disposition | — |
| [2026-12-22-build-TOOL-dSummedRow-1-flake-1.md](../build/2026-12-22-build-TOOL-dSummedRow-1-flake-1.md) | flake | — |
| [2026-12-22-build-TOOL-dSummedRow-1-flake-2.md](../build/2026-12-22-build-TOOL-dSummedRow-1-flake-2.md) | flake | — |
| [2026-12-22-build-TOOL-dSummedRow-1-leg-tail-1.md](../build/2026-12-22-build-TOOL-dSummedRow-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-22-build-TOOL-dSummedRow-1-leg-tail-2.md](../build/2026-12-22-build-TOOL-dSummedRow-1-leg-tail-2.md) | leg-tail | — |
| [2026-12-22-build-TOOL-dSummedRow-1-leg-tail-3.md](../build/2026-12-22-build-TOOL-dSummedRow-1-leg-tail-3.md) | leg-tail | — |
| [2026-12-22-build-TOOL-dSummedRow-1-leg-tail-4.md](../build/2026-12-22-build-TOOL-dSummedRow-1-leg-tail-4.md) | leg-tail | — |
| [2026-12-22-build-TOOL-dSummedRow-1-leg-tail-5.md](../build/2026-12-22-build-TOOL-dSummedRow-1-leg-tail-5.md) | leg-tail | — |
| [2026-12-22-build-TOOL-dSummedRow-1-reuse-scout.md](../build/2026-12-22-build-TOOL-dSummedRow-1-reuse-scout.md) | research | TOOL-dSummedRow-2 |
| [2026-12-22-build-TOOL-dSummedRow-1-runlog-a52346be.md](../build/2026-12-22-build-TOOL-dSummedRow-1-runlog-a52346be.md) | log | TOOL-dSummedRow-2 |
| [2026-12-22-build-TOOL-dSummedRow-1-widen-1.md](../build/2026-12-22-build-TOOL-dSummedRow-1-widen-1.md) | widen | — |
| [2026-12-22-prompt-TOOL-dSummedRow-1-1-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-1-1-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dSummedRow-1-2-orienter.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-1-2-orienter.md) | log | — |
| [2026-12-22-prompt-TOOL-dSummedRow-1-4-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-1-4-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dSummedRow-1-5-spec-writer.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-1-5-spec-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dSummedRow-1-6-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-1-6-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dSummedRow-1-7-reuse-scout.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-1-7-reuse-scout.md) | log | — |
| [2026-12-22-prompt-TOOL-dSummedRow-1-brief.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-1-brief.md) | research | TOOL-dSummedRow-2 |
| [2026-12-22-prompt-TOOL-dSummedRow-1-build-brief.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-1-build-brief.md) | research | — |
| [2026-12-22-prompt-TOOL-dSummedRow-1-fold.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-1-fold.md) | research | — |
| [2026-12-22-prompt-TOOL-dSummedRow-1-spec-brief.md](../prompts/2026-12-22-prompt-TOOL-dSummedRow-1-spec-brief.md) | research | TOOL-dSummedRow-2 |
| [2026-12-22-review-TOOL-dSummedRow-1-closing-diff-round1.md](../reviews/2026-12-22-review-TOOL-dSummedRow-1-closing-diff-round1.md) | diff-review | TOOL-dSummedRow-2 |

<!-- /gen:spec-records -->

## 1. Goal

The row-merge driver settles a baseline ledger key both sides changed by keeping the side with the
lower count, whatever the ledger's direction, so two concurrent widens of one measured row lose one
of them silently. Each direction gets one declared reconcile rule in the driver: sum, lower or
conflict. A row no rule can settle is a row conflict, and the audit line counts every row a rule
settled.

## 2. Scope (IN)

- **S1** — One table, `RECONCILE_RULES`, at module scope in `tools/memory-tree/merge-rows.py`. It
  maps each direction of the factory's `DIRECTIONS` to one rule word: `shrink-only` and
  `declared-set` to `sum`, `ceiling` to `lower`, `append-only` to `conflict`. No other file spells
  the mapping. Observed by AC9.
- **S2** — `merge` reads the direction from the header `parse_header` already returns and looks it
  up in `RECONCILE_RULES`. A direction the table lacks fails the merge closed, a whole-file conflict
  naming the direction, and no default rule applies. Observed by AC6.
- **S3** — The `sum` rule. A key both sides changed, present in `%O`, merges to the count
  `%A + %B − %O`, its other fields from the side the rule names in §4. A net change of zero, a
  negative sum, a key absent from `%O`, or a side that is not one row with an all-digit count is a
  row conflict. A sum of zero writes no row. Observed by AC1, AC2, AC3 and AC5.
- **S4** — The `lower` rule. Both sides at or below `%O` keep the lower count with its fields, and
  equal counts with different fields conflict. Either side above `%O` is a row conflict. A key both
  sides added keeps the lower count. Observed by AC4.
- **S5** — The `conflict` rule. A key both sides changed, or both added differently, is a row
  conflict. Observed by AC5.
- **S6** — One-sided changes, identical changes and one-sided drains merge as at BASE, on every
  plane. Observed by AC7.
- **S7** — The audit line gains the field `<n> reconciled by <rule>` after the structure-conflict
  count and before the census field, derived after the fact as §4 states. A key a rule settled is
  counted there and not under deletes honoured. Observed by AC1, AC2 and AC7.
- **S8** — The module docstring's ledger paragraph, the ledger paragraph of `resolve_rows`'
  docstring and the ledger sentence of `tools/memory-tree/README.md` state the table and its three
  rules. Observed by AC8.
- **S9** — The arms of §7 in `tools/memory-tree/merge-rows.test.sh`. Arm 1l's concurrent drain and
  arm 1m's add/add are rewritten to the new rules, each arm comment saying why. Observed by AC1 to
  AC7, whose probes make the same observations directly.
- **S10** — The pending-purpose population over the three merge-rows files is unmoved: no
  definition is renamed or taken out, and each one added carries a purpose. Observed by AC10.

## 3. Non-goals (OUT)

- The generic bullet plane's both-changed rule, already a row conflict, and the instruction-manifest
  table envelope `TABLE_ENVELOPE`.
- The `--check` mode. Grading `RECONCILE_RULES` against `DIRECTIONS` and every `merge=rows`
  registry is TOOL-dSummedRow-2's.
- Re-measuring a ledger inside the driver. A merge driver reads three blobs and writes one, so a sum
  is exact only where the measured file merged cleanly; the bar's exact count compare reds a wrong
  one.
- The ledger header grammar, the `[[ledger]]` registration fields and `tools/lib/legacy_ledger.py`.
- `memory/project/code-purpose-pending.txt`, its `merge=ours` driver and `tools/push-main.sh`, which
  a sibling build owns. S10 is how this unit leaves the first unmoved.
- A hand edit of `KIT_MEMORY_TREE_VERSION`. The lander mints kit versions at the landing and never on
  a branch (`tools/push-main.sh#run_minter`, TOOL-aMendedFleet-65), so the version the prompt record
  asks for is written there.
- A help page. No page under `help/` describes the merge driver; the kit README is its user doc.

### Edges

- **hands-off** `TOOL-dSummedRow-2` — the `--check` grade of the rule table against the factory's
  `DIRECTIONS` both ways, and of every tracked `merge=rows` path's class and rule. That unit reads
  the table this unit declares, by the name §4 Inventory gives it.
- **hands-off** external — the landing through the lander with one bar running, and its report
  (prompt record item 3), which the main loop runs at the close.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| A key both sides changed, in `%O` or not, goes to `_resolve_lower_count` under a ledger | `tools/memory-tree/merge-rows.py#resolve_rows` |
| The lower count wins with its fields; equal counts, or a side not one row with a digit count, return None, which is a conflict | `tools/memory-tree/merge-rows.py#_resolve_lower_count` |
| `merge` passes only the key arity, `len(parse_header(...)["fields"])`, and drops the direction | `tools/memory-tree/merge-rows.py#merge` |
| The header grammar accepts any direction token, and `parse_header` returns it | `tools/lib/legacy_ledger.py#parse_header` |
| `DIRECTIONS` is `shrink-only`, `append-only`, `declared-set`, `ceiling` | `tools/lib/legacy_ledger.py#DIRECTIONS` |
| Every direction but `ceiling` reds `count rose` and `count fell`; `ceiling` reds a rise alone | `tools/lib/legacy_ledger.py#compare_counts` |
| A ledger row with a count below 1 is malformed | `tools/lib/legacy_ledger.py#_parse_rows` |
| Any exception from `merge` becomes a whole-file conflict with a `FAILED (<class>: <text>)` line | `tools/memory-tree/merge-rows.py#main` |
| The suite reads the audit line's counts by sed, each off its left neighbour, and the verdict off the end | `tools/memory-tree/merge-rows.test.sh#audit` |

The defect reproduced on 2026-12-22 at a52346be, whose `tools/` tree equals BASE's
(`git diff --stat 83efb38c74 HEAD -- tools` is empty). A shrink-only fixture with `%O` 17889, `%A`
18422 and `%B` 17914 merged to 17914 at exit 0. Its audit line read `0 row conflicts` and ended
`census ledger-keyed, clean` (PINNED, 2026-12-22, the fixture of §6 run on the driver at BASE).

Ledger homes routed `merge=rows` at BASE, by direction (PINNED, 2026-12-22, `git ls-files | git
check-attr --stdin merge` with each `merge: rows` path's first line read by `parse_header`):

| Direction | Ledgers | Rule |
|---|---|---|
| `shrink-only` | 37 | `sum` |
| `declared-set` | 5 | `sum` |
| `ceiling` | 3 | `lower` |
| `append-only` | 2 | `conflict` |

### Why each rule

A `shrink-only`, `declared-set` or `append-only` row is an exact pin of a measured population, since
`compare_counts` reds both a rise and a fall. Two branches changing one population add their deltas,
so `%O + (%A − %O) + (%B − %O)` is the merged population wherever the two changes are disjoint.
Picking a side loses the other side's delta. The probe above shows the lower side losing, and the
higher side loses the same way: 18422 against the true 18447
(`memory/builds/dLightToll/build/2026-12-21-build-TOOL-dLightToll-5-widen-11.md`).

`append-only` keeps `conflict` because its rows record history a branch appends, and a count both
branches moved has no sum the prompt record or the factory states. A `ceiling` row is a cap: a
lower measured value is no finding and `compare_to_base` reds any raise. So the lower cap is the one
both branches satisfy, and a raised cap is a decision neither branch can make for the other.

### The rules

`resolve_rows(O, A, B, *, ledger_arity=None, ledger_rule=None)` keeps every branch it has for a key
one side changed, both sides changed identically, or one side drained. Where a ledger key is in both
`%A` and `%B`, differs between them, and differs from `%O` on both sides or is absent from `%O`, it
returns `resolve_ledger_row(O.get(k), A[k], B[k], arity=ledger_arity, rule=ledger_rule)`. The
generic plane keeps its conflict.

`resolve_ledger_row(o, a, b, *, arity, rule)` returns the key's entries: one row, none, or one
conflict block. It reads each count with `read_row_count(bodies, arity)`, which answers the count of
a side holding exactly one row whose field `arity` is all ASCII digits, else None.

| Rule | Key in `%O` | Key absent from `%O` |
|---|---|---|
| `sum` | `s = a + b − o`. `s < 0`, `s == o`, or any count None: conflict. `s == 0`: no row. Else one row | conflict |
| `lower` | either count above `o`, or any count None: conflict. Equal counts: conflict. Else the lower side's row | the lower side's row; equal counts or a count None: conflict |
| `conflict` | conflict | conflict |

Under `sum` the written row is one side's body with field `arity` replaced by `str(s)`. The side is
the one whose count moved the way the net change did: the higher count when `s > o`, the lower when
`s < o`. On equal counts it is `%A`. A sum of zero writes no row because the factory refuses a count
below 1, and an absent key is how a ledger spells a drained population.

`_resolve_lower_count` stays the `lower` rule's body for the two counts it compares, and its inner
`read_count` becomes a call of `read_row_count`. The inner definition stays so the pending-purpose
population of S10 keeps its key, and the count is read in one place.

### The direction

`merge` reads `parse_header` once into `head`. `ledger_arity` is `len(head["fields"])` as today, and
`ledger_rule` is `RECONCILE_RULES.get(head["direction"])`. When that is None it raises
`StructureDrift` with the text `<path>: the ledger header names direction <d>, which
RECONCILE_RULES holds no rule for`, before the skeleton is built. `check_ledger` already raises
`StructureDrift` for disagreeing headers, so `main` writes the whole-file conflict it writes there.

### The audit line

After the merge, `rule_keys` is every key in both `A` and `B` whose lists differ, whose `O` list is
neither of them or absent, and whose resolved entries hold no conflict block. That count is printed
as `<n> reconciled by <rule>`, `<rule>` being `ledger_rule` on a ledger and `none` on any other
plane. `honoured` counts keys resolved to no entries that are not in `rule_keys`. The field follows
`<s> structure conflicts`, because `audit` reads each count off its left neighbour and the verdict
off the end. The A1 line reads:

```
merge-rows: rows O/A/B 1/1/1 -> 1 written (1 keyed, 0 hashed), 0 deletes honoured, 0 row conflicts, 0 structure conflicts, 1 reconciled by sum, census ledger-keyed, clean
```

The count is derived from the inputs and the resolved map after the fact, as every other number on
the line is, and never from a counter at the rule's call site.

### The postconditions

A summed row is a body no input carries. `no_new_duplicates` caps a line at the most any one input
carried only when it is written more than once, so a summed row written once passes. `no_row_loss`
compares a key's written lines with its resolved entries, so a sum of zero writes none and passes.
None of the four postconditions changes.

A summed drain also needs one branch in `reconcile`'s `take`
(`tools/memory-tree/merge-rows.py#reconcile`). The key's token survives in all three skeletons, and
`take` read an empty resolution outside a region as a row one side moved and the other deleted, a
scoped conflict (TOOL-aMendedLedger-9). So `take` returns no line for a key both `%A` and `%B` carry
that the row plane resolved to none, before that moved-against-deleted branch. Only a reconcile rule
resolves a key both sides carry to none, so the branch moves no other merge.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `RECONCILE_RULES` | dict constant, `merge-rows.py` | none: the lexicon declares no `py.constant` cell |
| `resolve_ledger_row` | function, `merge-rows.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `read_row_count` | function, `merge-rows.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `ledger_rule` | keyword parameter of `resolve_rows` | none |
| `sum`, `lower`, `conflict` | rule words, values of `RECONCILE_RULES` | none |
| `read_ledger_audit` | shell function, `merge-rows.test.sh` | the lexicon's `sh.function` cell (`--suggest --as sh.function`: OK) |

`read_ledger_audit` merges the three fixture files into a copy of `%A` and prints the driver's last
`merge-rows:` stderr line, so arms 1l and 1n read the audit line and the `run` that follows merges
the same inputs (`tools/memory-tree/merge-rows.test.sh#read_ledger_audit`).

Each new Python function carries a docstring whose first sentence is its purpose, and
`read_ledger_audit` a purpose comment, so `tools/playbook/code_enrich.py --measure` lists none of
the three.

### What it does not check

- Whether a sum is TRUE. A sum is exact for a measured line count only where the measured file
  merged cleanly, and for offences only where the two sides' fixes are disjoint. Two sides draining
  one offence sum one too low. The bar's exact compare reds that loudly at the push boundary, and the
  driver cannot see it.
- A branch that predates this unit. Git runs the driver of the checked-out tree, so a straggler
  merging main into itself runs its own old rule until it takes this commit.
- Whether `RECONCILE_RULES` covers every direction. TOOL-dSummedRow-2 grades that; until it lands
  an unknown direction fails closed at the merge, never silently.

### Files touched (estimate)

- `tools/memory-tree/merge-rows.py`
- `tools/memory-tree/merge-rows.test.sh`
- `tools/memory-tree/README.md`

### Alternatives rejected

- **Keep one side, by max or by min.** The A1 probe keeps 17914 by min, and max keeps 18422; the
  true count is 18447. Rejected by that probe.
- **Sum every direction.** A `ceiling` row is a cap, and a summed cap rises with neither branch
  raising it past its own value.
- **A default rule for a direction the table lacks.** A new direction would then merge by a rule
  nobody chose, which is the class this unit closes.
- **Count reconciled rows at the rule's call site.** The audit line's other counts are derived from
  the written bytes and inputs after the fact, which is what lets it describe the file it wrote.
- **Place the new field beside the row-conflict count.** The suite's `audit` sed for the structure
  count reads its left neighbour `conflicts,`, so a field between the two counts empties it.
- **Write a summed zero as a row with count 0.** The factory's reader marks it malformed, and the
  ledger's own leg would red on the merge's output.

## 5. Production-readiness checklist

- **security** — No new write path. The driver still reads three blobs and writes `%A`.
- **perf / scale** — One dict lookup per merge and one integer sum per both-changed ledger key.
- **error / empty / loading states** — A malformed count, a key absent from `%O` under `sum`, a
  negative or net-zero sum, and an unknown direction each conflict. None writes a guessed row.
- **observability** — The audit line names the count and the rule, so a reconciled row is never
  silent.
- **risks** — A sum over overlapping edits is wrong, and §4 "What it does not check" states where it
  is caught. Arms 1l and 1m change their expected values; their comments say why.
- **testing** — The arms in §7, each seen red first by the main loop.
- **migration** — None. No ledger file changes, and a node's `merge.rows.driver` config is unchanged.
- **user docs** — `tools/memory-tree/README.md`'s ledger sentence. No `help/` page covers the driver.

## 6. Acceptance criteria

Each probe writes three files `o`, `a` and `b` under the run's scratch folder and calls the driver
from the worktree root as `python tools/memory-tree/merge-rows.py o a b memory/project/shell-role.txt`,
reading its exit code, its stderr audit line and the rewritten `a`. The fixture builders are:

```bash
H() { printf '# ledger · fx · key site path · direction %s · drain hunk\n' "$1"; }
R() { printf 'x.sh\t%s\t%s\t%s\n' "$1" "$2" "$3"; }   # count · sha · disposition
```

The counts below are fixture literals chosen by this spec, not measurements.

- **AC1** — When `merge-rows.py` merges `H shrink-only` with `R 17889 aaaaaaaa seeded` as `%O`,
  `R 18422 bbbbbbbb widened:w-1` as `%A` and `R 17914 cccccccc widened:w-2` as `%B`, it exits 0.
  The `x.sh` row of `a` reads `18447`, `bbbbbbbb` and `widened:w-1`, and the audit line holds
  `1 reconciled by sum` and ends `census ledger-keyed, clean`.
  Red when: the lower count wins, as at BASE, where the row reads `17914 cccccccc` and the line
  reads `0 row conflicts`.
- **AC2** — When `merge-rows.py` merges a shrink-only row at 5 to 2 on `%A` and to 3 on `%B`, it
  exits 0, `a` holds no `x.sh` row, and the audit line holds `1 reconciled by sum` and
  `0 deletes honoured`. With 5 to 4 on `%A` and to 3 on `%B` the row reads `2` with `%B`'s sha.
  Red when: the lower count 2 is kept, a row with count 0 is written, or the summed drain is counted
  as an honoured delete.
- **AC3** — When `merge-rows.py` merges a shrink-only row at 5 to 6 on `%A` and to 4 on `%B` with
  different shas, it exits 1 with markers in `a` and `1 row conflicts` on the audit line. A row at 5
  to 1 on both sides with different shas, and a key absent from `%O` added at 4 and at 2, each exit 1
  the same way.
  Red when: a net-zero, negative or add/add row is written without markers.
- **AC4** — When `merge-rows.py` merges `H ceiling` rows at 10 to 8 on `%A` and to 9 on `%B`, it exits
  0 with the row at `8` and `%A`'s sha, and the line holds `1 reconciled by lower`. At 10 to 12 on
  `%A` and to 9 on `%B` it exits 1 with markers. A key absent from `%O` added at 7 and 5 merges to `5`.
  Red when: a raised ceiling merges, or the lower cap is not kept.
- **AC5** — When `merge-rows.py` merges `H append-only` rows at 5 to 6 on `%A` and to 7 on `%B`, it
  exits 1 with markers and the line holds `0 reconciled by conflict`. The same counts under
  `H declared-set` exit 0 with the row at `8` and `%B`'s sha, and `1 reconciled by sum`.
  Red when: an append-only row is reconciled, or declared-set is not summed.
- **AC6** — When `merge-rows.py` merges three sides whose header reads `direction widening`, it exits
  1, `a` is the whole-file conflict holding both sides, and stderr holds a line opening
  `merge-rows: FAILED (StructureDrift:` that names `widening`.
  Red when: the merge picks a default rule or exits 0.
- **AC7** — When `merge-rows.py` merges a shrink-only fixture where `%A` drains the row and `%B`
  leaves it as at `%O`, it exits 0 with no `x.sh` row and the line holds `1 deletes honoured` and
  `0 reconciled by sum`. A change on `%B` alone, and one change made identically on both sides,
  each write the changed row, and a bullet-plane merge of two disjoint appends prints `0 reconciled by none`.
  Red when: a one-sided case moves, or the field is absent off the ledger plane.
- **AC8** — When `grep -n "lower count wins" tools/memory-tree/merge-rows.py tools/memory-tree/README.md`
  runs it prints nothing, and `grep -c RECONCILE_RULES tools/memory-tree/README.md` prints at least 1.
  Red when: either docstring or the README still states the lower-count rule for every ledger.
- **AC9** — When a probe loads `tools/memory-tree/merge-rows.py` with `importlib` and compares
  `RECONCILE_RULES` with `resolve_ledger_factory().DIRECTIONS`, the key sets are equal and the values
  are `sum`, `sum`, `lower` and `conflict` for `shrink-only`, `declared-set`, `ceiling` and
  `append-only`.
  Red when: a direction has no rule, or a rule names a direction the factory lacks.
- **AC10** — When `python tools/playbook/code_enrich.py --measure` runs, its lines naming a
  merge-rows file equal the 34 such lines it printed at BASE.
  Red when: a definition is renamed or taken out, or an added one carries no purpose.
  figure: 34, PINNED 2026-12-22 by the same command over the tree at a52346be.

## 7. Gates

`memory hygiene` · `row-driver view refusal` · `row-keyed merge driver replay` · `lexicon naming predicates`

New arm: tools/memory-tree/merge-rows.test.sh · covers AC1 · arm 1n, the both-raised shrink-only row 17889, 18422 and 17914 asserting 18447 with `%A`'s fields and `1 reconciled by sum`; red on the driver at BASE · none
New arm: tools/memory-tree/merge-rows.test.sh · covers AC2 · arm 1l's concurrent drain rewritten to the sum, no row at 5 to 2 and 3, and a row at 2 with `%B`'s sha at 5 to 4 and 3; red on the driver at BASE, which keeps 2 · none
New arm: tools/memory-tree/merge-rows.test.sh · covers AC3 · arm 1n's net-zero, negative-sum and add/add conflicts, and arm 1m's add/add rewritten to a conflict; staged by summing a key absent from `%O` · none
New arm: tools/memory-tree/merge-rows.test.sh · covers AC4 AC5 · arm 1n's ceiling-lower, ceiling-raise, append-only and declared-set cases, `render_ledger_head` taking the direction as an optional argument; staged by mapping `ceiling` to `sum` · none
New arm: tools/memory-tree/merge-rows.test.sh · covers AC6 · arm 1n's unknown-direction header; staged by a default rule for a direction the table lacks · none

No pass runs the suite. The main loop observes each arm red on its staged break and green restored
by a direct call of the driver on the arm's fixture. The suite's run at the bar is named owed until
the owner's typed opt-in where it is held.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft, from `2026-12-22-prompt-TOOL-dSummedRow-1-brief` A1 to A3 and
  `2026-12-22-prompt-TOOL-dSummedRow-1-spec-brief` unit 1, grounded at `83efb38c`.
- rev-2 · 2026-12-22 · §4 · fold: §4 The postconditions names `reconcile`'s `take` branch for a key
  both sides carry that a reconcile rule resolved to none, and §4 Inventory names the suite's
  `read_ledger_audit` helper, as commit `e424d79c08` built them, per
  2026-12-22-build-TOOL-dSummedRow-1-deviation-1, 2026-12-22-build-TOOL-dSummedRow-1-deviation-2.

## 10. Reuse audit

The seams extended are `resolve_rows` and `_resolve_lower_count` in
`tools/memory-tree/merge-rows.py`, the ledger rule this unit splits by direction, and `merge`'s ledger
class, whose `parse_header` read already holds the direction. `tools/lib/legacy_ledger.py`'s
`DIRECTIONS` keys the table and `compare_counts` is the evidence for each rule. The prompt record's
Reuse section names these seams. No reuse scout record of dSummedRow exists; the precedent is
`2026-10-25-build-TOOL-dWitnessedBar-1-reuse-scout-c`, which led TOOL-dWitnessedBar-13 to the ledger
class and its "drained beats carried, the lower count wins" rule.

`gen_build_index.py --asks --path tools/memory-tree/merge-rows.py` lists no open ask for the driver.
`gotchas.py --for-paths` over the three files selects `fixture-passes-by-finding-nothing` and
`staged-break-substitutes-a-synthetic-value`, which the §7 staged breaks answer: each arm reds on a
named break of the shipped rule, and AC1 uses the dLightToll counts themselves.

Recall terms used: merge-rows ledger lower count wins drained beats carried widen shell-role row conflict
