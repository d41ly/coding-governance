# TOOL-aQueuedLanding-2 — an override of the bar files the reds it leaves as one ask of the overriding build

**Status:** CLOSED · rev-1 · 2026-12-24 · node a · Tier-2 · base e0f261ed · streams tooling · order 1 · advances TOOL-aCountedHours-14

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aQueuedLanding-1-research-concept-test.md](../build/2026-12-23-build-TOOL-aQueuedLanding-1-research-concept-test.md) | research | TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-3 |
| [2026-12-23-build-TOOL-aQueuedLanding-1-reuse-scout.md](../build/2026-12-23-build-TOOL-aQueuedLanding-1-reuse-scout.md) | research | TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-3 |
| [2026-12-23-build-TOOL-aQueuedLanding-2-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aQueuedLanding-2-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aQueuedLanding-2-deviation-12.md](../build/2026-12-23-build-TOOL-aQueuedLanding-2-deviation-12.md) | deviation | — |
| [2026-12-23-build-TOOL-aQueuedLanding-2-deviation-13.md](../build/2026-12-23-build-TOOL-aQueuedLanding-2-deviation-13.md) | deviation | — |
| [2026-12-23-build-TOOL-aQueuedLanding-2-deviation-14.md](../build/2026-12-23-build-TOOL-aQueuedLanding-2-deviation-14.md) | deviation | — |
| [2026-12-23-build-TOOL-aQueuedLanding-2-deviation-15.md](../build/2026-12-23-build-TOOL-aQueuedLanding-2-deviation-15.md) | deviation | — |
| [2026-12-23-build-TOOL-aQueuedLanding-2-deviation-16.md](../build/2026-12-23-build-TOOL-aQueuedLanding-2-deviation-16.md) | deviation | — |
| [2026-12-23-build-TOOL-aQueuedLanding-2-deviation-17.md](../build/2026-12-23-build-TOOL-aQueuedLanding-2-deviation-17.md) | deviation | — |
| [2026-12-23-build-TOOL-aQueuedLanding-2-deviation-6.md](../build/2026-12-23-build-TOOL-aQueuedLanding-2-deviation-6.md) | deviation | — |
| [2026-12-23-build-TOOL-aQueuedLanding-2-deviation-7.md](../build/2026-12-23-build-TOOL-aQueuedLanding-2-deviation-7.md) | deviation | — |
| [2026-12-23-build-TOOL-aQueuedLanding-2-widen-2.md](../build/2026-12-23-build-TOOL-aQueuedLanding-2-widen-2.md) | widen | — |
| [2026-12-23-prompt-TOOL-aQueuedLanding-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-1-brief.md) | research | TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-3 |
| [2026-12-23-prompt-TOOL-aQueuedLanding-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aQueuedLanding-2-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-2-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aQueuedLanding-2-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-2-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aQueuedLanding-2-4-builder.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-2-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aQueuedLanding-2-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-2-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aQueuedLanding-2-6-builder.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-2-6-builder.md) | log | — |
| [2026-12-24-prompt-TOOL-aQueuedLanding-1-fold.md](../prompts/2026-12-24-prompt-TOOL-aQueuedLanding-1-fold.md) | research | TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-3 |
| [2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md) | diff-review | TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-3 |

<!-- /gen:spec-records -->

## 1. Goal

A build that lands on an owner override leaves reds that nobody lists, and the next build pays for them. With this
unit, `build_records.py new override` also files one ask in the overriding build's own `BACKLOG.md`. The ask names each
red leg with its sha, and says so where no bar judged HEAD. The unit serves the second half of `TOOL-aCountedHours-14`.

## 2. Scope (IN)

- **S1** — After an override of `practice.bar` or `practice.land` is written, the command files one ask that names the
  red legs of the gate ledger. Observed by AC1.
- **S2** — Where no bar judged HEAD, the ask says that the whole bar is owed. Observed by AC2.
- **S3** — A green ledger at HEAD files nothing and says so. An override of any other rule files nothing and prints
  nothing more than today. Observed by AC3.
- **S4** — The same override recorded twice at one HEAD files one ask. Observed by AC4.
- **S5** — A filing that fails leaves the override record in place and the exit at 0, and is said in one line that
  carries the ask's text. Observed by AC5.
- **S6** — The ask stays one row that parses back whole, however many legs are red. Observed by AC6.
- **S7** — One reader parses the ledger. `read_ledger_row` becomes a lookup in it and answers as before.
  Observed by AC7.
- **S8** — `gov_record.py new ask` takes an optional `--keep <why>` and writes a `KEEP` row beside the `SEV` row.
  Observed by AC1 and AC7.
- **S9** — `help/charter.md` and the kit's README describe the new behaviour. Observed by AC8.

## 3. Non-goals (OUT)

- No filing from the lander. At its exit 4 the landing is over, and the row would dirty the tree.
- No change to the driver. `--close --override gates-green` parks a row in the run record and does not call this
  command. Its reds are already filed: `tools/unattended/unattended.sh#write_inherited_asks` files one ask for each
  inherited red when the bar runs.
- No change to what a bar grades, to how a red is attributed, or to the ledger's writers.
- No list of legs in the override record itself. The ask is the one place that holds it.
- No closing of the ask when a later bar is green. The build closes it, as any ask.
- No backfill for overrides already recorded.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| The command writes the record, then prints `build-records: wrote <path>`. Nothing else calls the writer | `tools/memory-tree/build_records.py#main` |
| The record is written and not staged | `tools/memory-tree/build_records.py#write_record` |
| One leg's row is read as status, run and head. A row short of nine fields, or with no 40-hex head, reads as none | `tools/memory-tree/build_records.py#read_ledger_row` |
| The ask is keyed by its text, unit marker, pointer and clauses. A second filing of that key answers `exists` | `tools/memory-tree/gov_record.py#derive_ask_key` |
| The ask door writes one ask row and one `SEV` row, and refuses any other count | `tools/memory-tree/gov_record.py#check_rows_added` |
| An open ask of a finished build with no `KEEP` row is verdict V10, a red of memory hygiene | `tools/memory-tree/backlog.py#derive_verdicts` |

### Which rules trigger it

The committed override records name these rules (PINNED 2026-12-23, 47 records): `practice.bar` 32 times,
`practice.spec` 5, `practice.tools` 4, `practice.land` 3, `practice.roles` 2 and `practice.class` 1. Two of the three
`practice.land` records say "no-verify", so they skipped the bar too. The third only allows the landing. The trigger is
the two tags `practice.bar` and `practice.land`, as one constant. For either, the ledger decides what is filed.

### Reading the ledger

`read_ledger_rows(root)` holds the body of `read_ledger_row`. It returns a map of leg name to that same row, or to None
where the row does not read. The first row of a name decides. No file gives an empty map. `read_ledger_row(root, leg)`
returns `read_ledger_rows(root).get(leg)`.

- **Red** is a row whose status is neither `ok` nor `retried`, the test `derive_rerun` already makes.
- **A bar judged HEAD** where some row's head is HEAD and its run id opens with neither `pass-` nor `pay-`. Those two are
  the quick checks of a pass and a single paid leg. The runner's own constant is
  `tools/run-gates/pass_legs.py#PASS_RUN_PREFIX`, and the driver writes the other in `write_ledger_row`.
- **A row at another head is stale, and is still listed when it is red.** The ledger holds one row for each leg, so that
  row is the leg's last known answer. Its sha beside HEAD's shows the reader that it is stale.

A probe over the ledgers of this clone's worktrees read 23 red rows (PINNED 2026-12-23). Each one named a leg of today's
manifest and a commit on its HEAD's history. So neither is checked. Nine more red rows, in the main checkout, are too
short to hold a sha. They are counted and not listed.

### The ask

`write_owed_ask(root, build, unit, rule)` returns one line, or an empty string for another rule. `main` calls it after it
has printed the `wrote` line, so the record is on disk and named before the filing starts. It calls
`gov_record.write_new_ask` in process, with that function's own output captured.

| Part | Value |
|---|---|
| family | the unit id's first part |
| text | `OWED REDS of the override of <rule> for <unit> at <HEAD sha8>.` |
| then, where no bar judged HEAD | `No bar judged that commit, so the whole bar is owed.` |
| then, where a leg is red | `Red at its newest ledger row: <leg> <status> at <sha8>, <leg> <status> at <sha8>` |
| severity | `HIGH`, as the driver files an inherited red |
| accept | `<command> at the landed tip or a descendant is green, and each leg named here reads ok` |
| keep | the reds are this build's own debt, filed with its override |

- The legs are sorted by name, so a ledger rewritten in another order gives the same text and the same key.
- The command is `GATE_FULL=1 bash <path>`, the path the runner's own as `resolve_kit_dir` finds it, relative to the
  checkout. Where no runner resolves it reads "the whole merge bar".
- `asks.acceptance` set to `refuse` is met by the accept clause. The ask door grades it as it does any other.
- The text names HEAD. So a second record at the same HEAD is `exists`, and a later landing files its own ask. Four pairs
  of past records share every field (PINNED 2026-12-23). The aIndexedAnchor pair, read here, is two landings about four
  hours apart, so the record's fields alone could not be the key.
- No leg is cut from the list. Under `BACKLOG_MODE="builds"` a row has no length limit, and the family view cuts its
  excerpt itself. With every leg of the manifest red the row was about 11 thousand characters and parsed back equal
  (PINNED 2026-12-23). The largest real red list was 12 legs.

### What is printed

One line follows the `wrote` line:

```text
build-records: owed reds · <the ask door's last line> · <n> red · <k> unreadable ledger row(s)
build-records: owed reds · none, the bar at <sha8> left no leg red · <k> unreadable ledger row(s)
build-records: owed reds · NOT FILED · <why> · file it with gov_record.py new ask: <text>
```

The third form covers every way the filing can fail: an exception, `SystemExit` from the argument parser, and the exits
3 and 4 of the ask door, 4 being a remote that does not answer. Line breaks in the reason become spaces. It also covers
a tree whose `BACKLOG_MODE` is not `builds`, read by `backlog.read_conf`, where a `BACKLOG.md` would be half a migration
(V18). The exit stays 0, because a caller that retried on a failure would write a second override record.

### The KEEP row

An override often lands a build whose units are all closed. An ask filed there with no `KEEP` row turns memory hygiene
red at the next bar, which is the harm this build removes. The driver writes that row with every ask it files.
`write_new_ask` gains `--keep <why>`, checked by `check_row_value` like its other values. The row follows the `SEV` row,
and `check_rows_added` expects it exactly where it was asked for. It is not in the content key, as the `SEV` row is not.

### Inventory

| Name | Cell |
|---|---|
| `read_ledger_rows`, `write_owed_ask` | function verbs, graded by the lexicon |
| `BAR_RULES`, `PARTIAL_RUNS` | module constants |
| `check_owed_plant`, plant `override-reds` | the fixture |
| `--keep` | a flag of `gov_record.py new ask` |

### Rollout

Live at the merge, with no switch. An adopter whose asks live in shards sees the third line and no file.

### Files touched (estimate)

- `tools/memory-tree/build_records.py`
- `tools/memory-tree/gov_record.py`
- `tools/memory-tree/check-memory-hygiene.test.sh`
- `tools/memory-tree/README.md`
- `help/charter.md`
- `memory/map/generated/symbols.json`

### Alternatives rejected

- **One ask for each red leg.** Each mints an id over the network, and twelve reds would bury the build's own asks.
- **Read the run record or the verdict store.** The run record needs a run id the command does not have, and the store
  names red legs only as text tails.
- **Refuse the override where the filing fails.** The owner's words would then be lost to a network fault.

## 5. Production-readiness checklist

- security — Ledger text reaches a tracked row. `check_row_value` refuses a line break, the row separator and the
  pointer arrow, and the refusal is the NOT FILED line.
- perf / scale — One ask filing for each override of the bar, a few seconds and one counter push to the remote.
- error / empty / loading states — No ledger, an unreadable row, a held index and a dead remote each have their line.
- observability — The line says what was filed, what was not, and how many rows did not read.
- risks — A leg answered from the reuse cache writes no ledger row. Its old red is then still listed, and a bar answered
  wholly from the cache reads as no bar. Both ask for too much and never too little.
- testing — A fixture plant in scratch repositories, each with a scratch remote. The suite runs at the close.
- migration — N/A: no stored shape changes, and `KEEP` is a row the backlog already reads.
- user docs — `help/charter.md`, the section on a conflict between the charter and a live instruction.

## 6. Acceptance criteria

The plant is `python tools/memory-tree/build_records.py --fixture --plant override-reds`. Each case has a scratch
repository, its own bare scratch remote and `BACKLOG_MODE="builds"` unless it says otherwise. The plant prints one line
for each case, and SKIP where a kit the command needs does not resolve.

- **AC1** — When `new override --rule practice.bar` runs over a ledger with two red legs and one green one at HEAD,
  `BACKLOG.md` holds one ask that names both red legs, each with its sha, and not the green one. It has an `accept`
  clause, a `HIGH` row and a `KEEP` row. `backlog.derive_verdicts` over a corpus that calls the build CLOSED names none of
  V10, V12 and V14.
  Red when: only the first red leg is read, or the `KEEP` row is not written.
- **AC2** — When `--rule practice.bar` runs with no ledger, with a green bar at HEAD's parent alone, and with only `pass-`
  and `pay-` rows at HEAD, each ask says `the whole bar is owed`. With a red leg at the parent, it also names that leg
  with the parent's sha. `--rule practice.land` with no ledger files the same ask.
  Red when: any row at HEAD counts as a bar, or a stale red is dropped.
- **AC3** — When `--rule practice.bar` runs over a ledger whose bar at HEAD is green, no `BACKLOG.md` exists and the line
  reads `none`. When `--rule practice.verify` runs with no ledger, no `BACKLOG.md` exists and no `owed reds` line is printed.
  Red when: the rule or the green ledger is not asked.
- **AC4** — When the AC1 command runs twice, with the ledger's rows in another order the second time, `BACKLOG.md` holds
  one ask, two override records exist and the second line reads `exists`.
  Red when: the text carries the record's number, or the legs keep the ledger's order.
- **AC5** — When the AC1 command runs with the git index locked, and again with the remote's directory gone, each exits
  0 with its override record on disk and one `NOT FILED` line that names both red legs, and no `BACKLOG.md`. With
  `BACKLOG_MODE="shards"` it is the same.
  Red when: the filing runs before the record, or its exception reaches `main`.
- **AC6** — When every leg name of `tools/gate-legs.json` is red in the ledger, `backlog.parse_file` reads one ask whose
  text names them all.
  Red when: the list is cut, or a name splits the row.
  figure: the count of legs is DERIVED from the manifest when the plant runs. Where the manifest is absent, as in an
  adopter's tree, the case plants 300 names of its own.
- **AC7** — When `build_records.py --fixture` runs with `--plant red-fix-rerun`, `--plant red-fix-seen` and
  `--plant ask-door`, each prints its PASS line, and `ask-door` prints the case count it prints today.
  Red when: the shared reader changes an answer, or the ask door expects a `KEEP` row nobody asked for.
- **AC8** — When `grep -n "owed reds" help/charter.md` and `grep -n -e "--keep" tools/memory-tree/README.md` run, each
  prints a line.
  Red when: the page still says that an override writes the record alone.

## 7. Gates

No pass runs a suite. The memory-hygiene self-test is owed at the close, and the bar runs once, at the end.

`memory hygiene` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · `help page commands` · `record door fixtures` · `policy fixtures` · `recall floor` · `recall floor arms`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 AC2 AC3 AC4 AC5 AC6 · one call of the plant `override-reds`, its PASS line hit and no FAIL line, or its SKIP counted; staged by the call of `write_owed_ask` cut from `main` · FLOOR_ASSERTIONS up by 2

## 8. Open questions

- **F1 — which rules trigger the filing?** (a) `practice.bar` and `practice.land`. (b) `practice.bar` alone.
  RESOLVED (agent, 2026-12-23, delegated): (a). Two of the three past `practice.land` records skipped the bar, and a green
  ledger files nothing under either rule.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aQueuedLanding-1-brief` and
  `2026-12-23-build-TOOL-aQueuedLanding-1-research-concept-test`.

## 10. Reuse audit

The seams are named by `2026-12-23-build-TOOL-aQueuedLanding-1-reuse-scout.md`, rows C1, C3 and C4. The ledger is read by
the body of `read_ledger_row`, and the ask is filed by `write_new_ask`. No existing seam fits the text of the ask: the
driver's `write_inherited_asks` files one ask for each leg from a bar's attribution, which an override has none of.

`gotchas.py --for-paths` over the touched files selects `append-without-an-idempotence-key`, answered by the ask's content
key, `content-key-omits-a-supplied-input`, answered by HEAD's sha in the text, and `parser-drops-rows-it-cannot-place`,
answered by the count of unreadable rows.

Recall terms used: override owed-reds gate-ledger ask BACKLOG practice.bar no-verify red-fix inherited KEEP content-key write_new_ask
