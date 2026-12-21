# TOOL-dWellOiledMachine-1004 — `record find --all`, the uncapped find, and the two act-record readers moved to it

**Status:** CLOSED · rev-1 · 2026-12-19 · node a · Tier-2 · base ce47cf6a0 · streams tooling · order 98 · closes TOOL-dTotalRecall-128 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1004-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1004-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1004-deviation-1641.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1004-deviation-1641.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-1004-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-1004-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

`gov_record.py find` prints at most 40 rows, so a program that reads a population through it reads
short. The owner-approved ask fold gave this build the uncapped mode as spec 32's S12 and AC10
(`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-32.md@15834136:131`),
and no unit built it. This unit adds `find --all` and moves both code readers of `find` to it. One of
them drops act records without a word today (§4 "Evidence").

## 2. Scope (IN)

- **S1** — The flag. `tools/memory-tree/gov_record.py#run_read_verb` gains `--all` on `find`, a switch
  passed to `tools/memory-tree/record_find.py#run_find` as the keyword `uncapped`, default `False`.
  Under it `run_find` prints every matching row and no `<total> rows match` line. The rows, their six
  fields with `origin` among them, their order, the filters and the hidden superseded records are
  unchanged. Without it `FIND_CAP`'s 40 rows and the total line stand, so an agent's read is unchanged.
  Observed by AC1.
- **S2** — `--all` with a question is refused before any index is read: `refused find: --all lists every
  record its filters match, and a question ranks its nearest 200; give one or the other`, exit 2,
  the 200 printed from `QUESTION_DEPTH` (§8 F1). Observed by AC2.
- **S3** — The plant `cap-all` in `tools/memory-tree/record_find.py`: `cap`'s 41 records, one past
  `FIND_CAP`, read through `find --build bFix --all`. It joins `PLANTS`, shares `cap`'s record loop in
  `build_fixture`, and has its argv row in `run_fixture`. Observed by AC1.
- **S4** — The node ledgers' reader, `tools/runtime/ledgers.py#read_act_records`, which spend and the
  admission estimate read through.
  - It makes one call, `find --kind act --all`, with `--build <build>` where a build is given. The split
    by `--paths` glob, its loop and `ACT_HEX_DIGITS` are deleted.
  - An answer whose last line still matches `TOTAL_RE` raises ValueError, `record find stopped at its
    total line: <that line>`. A caller then fails as it does on any refused read: the estimate falls to
    its ceiling and spend refuses.
  - The `estimate` case's stub, `build_record_stub`, names its records as the door mints them,
    `<date>-build-TOOL-fx-<k>-act-1.md`, one unit each. It prints every row under `--all`, and its
    capped rows and total line without it. Its `--paths` arm goes with the split.
  - The docstrings of `read_act_records` and of `tools/runtime/spend.py` stop describing the split.

  **Readers:** by name: `tools/runtime/ledgers.py` alone spells `ACT_HEX_DIGITS`, at its definition and
  in the loop deleted here. by value: NO VALUE READERS, because the constant feeds that loop's glob and
  is neither printed nor stored.
  Observed by AC3.
- **S5** — The run log's reader, `tools/runlog/record.py#read_run_acts`, passes `--all` on its `find`.
  Its refusal stays, as the fold's S10 rules: an answer still ending in the total line is never read as
  a whole population, so `capped` is true, no table renders and the `acts` fact names the total. The
  fact's second template in `RECORD_SCHEMA` stays too. The docstring and the comment over the `acts`
  fact say the read is uncapped. Observed by AC4.
- **S6** — The pages. `tools/memory-tree/README.md`'s read-verb usage line and paragraph, the docstrings
  of `gov_record.py` and `record_find.py`, and `help/record-origin.md`, where `find`'s row is described,
  gain the flag, the 40-row default and S2's refusal. `help/runtime.md`'s mirror bullet on
  `find --build <slug>` reads that the mirror's rows sit inside the 40-row cap unless `--all` is given.
  Observed by AC5.

## 3. Non-goals (OUT)

- No change to `FIND_CAP`, to the total line's words, or to what an agent's `find` prints.
- No uncapped question, and no change to `QUESTION_DEPTH`.
- No filter on the mirror's rows. `run_find` adds them under `--build` whatever `--kind` says, and
  `--all` prints them as they are (§5, risks).
- No edit to the CLOSED specs 32, 51 and 53, which describe the capped read.
- No change to a reader that never called `find`: `tools/runtime/session_node.py#read_act_records`
  lists the act records with one `git grep`, which has no cap.
- No other folded item.

### Edges

- **consumes-from** external — built and CLOSED: `run_find` and its cap (TOOL-dTotalRecall-9),
  `read_run_acts` (TOOL-dWellOiledMachine-32) and `read_act_records` (TOOL-dWellOiledMachine-53)
- **hands-off** external — dCalibratedLens's acts listing reads through `read_act_records`, and gets a
  whole population or a refusal naming the total line

## 4. Design

### The folded rulings, carried as settled

Both are read at the fold's blob, and neither is re-opened here:

- §8 F6 (`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-32.md@15834136:328`):
  the owner picked (b) on 2026-10-29, an uncapped `find --all` with the 40-row default kept for agents.
  A reader that meets the total line refuses, naming it.
- §8 F8 (the same blob): the ask fold of 2026-12-04 answered that this build builds the flag itself.

The run had meanwhile filed the ask as TOOL-dTotalRecall-128
(`memory/builds/dTotalRecall/BACKLOG.md@6e44cd408306:29`). Its accept line is S1, so the header closes it.

### What is built already

At the base, `run_read_verb` parses `find` with a question, `--terms`, `--kind`, `--tag`, `--build` and
`--paths` only, and `run_find` slices `rows[:FIND_CAP]` with no bypass
(`tools/memory-tree/record_find.py@55e9d90f3060:486`). Nothing of S12 is built. The `origin` column is:
the merge added it to each row, and both readers already split a row from its ends.

### Evidence

The readers of `find` at the base, from a search of `tools/`, `help/`, `skills/` and `.claude/` for
`"find"`, `find --` and `rows match`, 2026-12-19. These two are all of them outside fixtures:

| Reader | Past 40 rows today |
|---|---|
| `tools/runlog/record.py#read_run_acts` | refuses: `capped`, no `Acts` table |
| `tools/runtime/ledgers.py#read_act_records` | splits by `--paths *-act-<hex>*.md`, and loses records |

The second reader's split assumes the act id's hex digits are in the file name. The door names an act
record `<date>-build-<unit id>-act-<n>.md`, `<n>` a counter (`tools/memory-tree/record-kinds.toml`, the
`act` row's `id-rule`). So `-act-1.md` matches the glob for `1` and none of the sixteen longer ones.

A probe ran the base `read_act_records` over a 40-row stub with one `-act-1.md` record per unit
(PINNED 2026-12-19): 40 records read 40 in one `find`; 41 records read 0 in 33 calls, with no error; 60
read 0 in 33 calls. A build past 40 acts would so report a spend of nothing. No act record is tracked
at the base, so no past figure is wrong.

The same probe of `read_run_acts`, over 41 records committed inside a planted window, answers
`total 41`, `capped True` and no row.

### The change

```python
def run_find(root, question=None, terms=None, uncapped=False, **filters) -> list[str]:
    ...
    shown = rows if uncapped else rows[:FIND_CAP]
    ...
    if len(rows) > len(shown):   # the total line, as today
```

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `--all` | flag of `gov_record.py find` | none |
| `uncapped` | keyword of `run_find` | none |
| `cap-all` | plant of `record_find.py` | none |
| `test_run_acts_uncapped` | Python function, `tools/runlog/selftest.py` | `py.function`, as its `test_` siblings |

### Files touched (estimate)

- S1, S2, S3: `tools/memory-tree/gov_record.py`, `tools/memory-tree/record_find.py`
- S3, the arm: `tools/memory-tree/check-memory-hygiene.test.sh`
- S4: `tools/runtime/ledgers.py`, `tools/runtime/spend.py`
- S5: `tools/runlog/record.py`, `tools/runlog/selftest.py`
- S6: `tools/memory-tree/README.md`, `help/record-origin.md`, `help/runtime.md`
- the map's render of the new function: `memory/map/generated/symbols.json`, by the map
  generator's `--write`

No leg row moves, so the leg manifest is not rendered. No path the kickoff manifest watches is edited,
so its `last-audit` line is not re-stamped.

### Alternatives rejected

- **The split repaired to the minted names.** `<n>` is a decimal counter per unit, so a glob split on it
  has no bound: 41 units each holding `-act-1.md` never separate.
- **The act records listed by `git ls-files` in each reader.** The owner's pick on F6 rules it out: it is
  a second reader of the records beside the index.
- **`FIND_CAP` raised.** A larger cap truncates later, and an agent's read grows with it.

## 5. Production-readiness checklist

- security — N/A — a read verb prints rows it already counted; no write path and no new content.
- perf / scale — one `find` in place of up to 33 for the ledgers. Each row costs one blob read for its
  size and origin, so a bare `find --all` reads every record; the two callers pass `--kind act`.
- error / empty / loading states — no match prints nothing, exit 0, as today. A memory-tree kit older
  than the flag exits 2 on it: the run log then renders its total as `-`, and the ledgers raise.
- observability — a reader that meets a total line names that line.
- risks — under a registered mirror, `find --build` appends each mirrored record the clone lacks,
  whatever its kind. Uncapped, the ledgers' reader would then show each of them. The mirror is `none` by
  default, and the rows reach both readers today; narrowing them by kind is a discovery for its own unit.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — the flag is additive and the default is unchanged.
- user docs — `help/record-origin.md` and `help/runtime.md`, S6.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/record_find.py --fixture --plant cap-all` runs, it prints 41
  rows holding ` · deviation · bFix · `, no line holding `rows match`, and
  `record-find: fixture cap-all · exit 0`. `--plant cap` still prints 40 such rows and
  `41 rows match; narrow with --kind, --build or --paths`.
  Red when: `--all` stops short of a matching row, or the default loses its cap.
  figure: 41 is DERIVED by the plant as one past `FIND_CAP`.
- **AC2** — When `python tools/memory-tree/gov_record.py find "a question" --all` runs, it prints one
  `refused find: --all` line naming 200 and exits 2.
  Red when: a ranked list cut at `QUESTION_DEPTH` is printed as every match.
- **AC3** — When `python tools/runtime/ledgers.py fixture --case estimate` runs, it prints
  `ledgers: PASS — 0 failed`. With `"--all"` removed from the reader's call in the working tree it prints
  `ledgers: FAIL · estimate`, and `git checkout -- tools/runtime/ledgers.py` restores it.
  `grep -c 'ACT_HEX_DIGITS' tools/runtime/ledgers.py` prints 0.
  Red when: ten act records named as the door mints them size no estimate.
- **AC4** — When a probe calls `read_run_acts` in `tools/runlog/record.py` over 41 act records committed
  inside the model's window, with `ex.run_kit_verb` stubbed to print every row under `--all` and 40 rows
  with the total line without it, the answer's `total` is 41, `capped` is `False` and it holds 41 rows.
  With the stub printing the total line under `--all` too, `capped` is `True` and it holds no row.
  Red when: the read passes no `--all`, or a total line is read as a whole population.
- **AC5** — When `grep -c -- '--all'` runs over `help/record-origin.md` and over `help/runtime.md`, each
  prints 1 or more, and `grep -n 'gov_record.py find' tools/memory-tree/README.md` prints a usage line
  holding `[--all]`.
  Red when: the flag ships with a page that still says `find` stops at 40 rows.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `recall floor` · `recall floor arms` · `policy fixtures`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 · the `cap-all` plant beside `cap`'s lines, staged against a `run_find` that keeps `FIND_CAP` under `--all` · none
New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC2 · `find` with a question and `--all`, staged with S2's refusal removed · none
New arm: tools/runtime/ledgers.py · covers AC3 · the `estimate` case over minted record names, staged with `--all` dropped from the reader's call · none
New arm: tools/runlog/selftest.py · covers AC4 · `test_run_acts_uncapped`, both stub answers, staged with `--all` dropped from `read_run_acts` · none

What these gates do not check. Nothing reds a third program that reads a population through a capped
`find`: the readers above were found by search. The ledgers and run-log arms stub the door, so only the
`cap-all` plant runs the real one.

## 8. Open questions

- **F1 — What does `--all` do beside a question?** A question is ranked over its nearest 200 hits
  (`QUESTION_DEPTH`), so lifting `FIND_CAP` alone would print a cut list as every match.
  (a) Refuse the pair, exit 2, naming the depth. (b) Print up to 200 rows and document the bound.
  (c) Rank every record. (b) is a silently short answer under a flag that promises every row, the defect
  this unit closes. (c) has no reader, since both callers pass filters alone.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-19, delegated): (a), under the run's M3 mandate.
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-1004-adopt-brief:
  the folded spec 32's S12 and AC10 at blob 15834136, with S10's refusal kept. The ledgers' reader, which
  the fold's table names through units 51 and 53, is S4; each symbol was read at base ce47cf6a0.

## 10. Reuse audit

The seams extended are `tools/memory-tree/record_find.py#run_find` and its `cap` plant,
`tools/memory-tree/gov_record.py#run_read_verb`, and the two readers
`tools/runtime/ledgers.py#read_act_records` and `tools/runlog/record.py#read_run_acts`. The scout record
`2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md` names `record find` in `record_find.py` as the read to
extend. The folded text's own section 10 names no other uncapped reader, and none exists at the base.
The recall probe returned TOOL-dTotalRecall-128 first, the ask this unit closes, then the ask fold's
table and TOOL-dCalibratedLens-28, which routes its own reads round the cap.

Recall terms used: `python tools/memory-recall/query.py "how does a code reader read every record find row past the 40-row cap" --terms "record find uncapped all FIND_CAP total line code reader act records spend ledgers run log Acts table"`
