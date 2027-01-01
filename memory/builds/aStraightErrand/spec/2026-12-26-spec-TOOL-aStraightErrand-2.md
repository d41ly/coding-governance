# TOOL-aStraightErrand-2 — a record door's help says what the kind wants

**Status:** CLOSED · rev-3 · 2026-12-26 · node a · Tier-1 · base 04dc1950 · streams tooling · order 3 · ratified 2026-12-26

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-TOOL-aStraightErrand-1-design.md](../build/2026-12-26-build-TOOL-aStraightErrand-1-design.md) | research | TOOL-aStraightErrand-1 TOOL-aStraightErrand-3 |
| [2026-12-26-build-TOOL-aStraightErrand-2-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-aStraightErrand-2-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-TOOL-aStraightErrand-2-deviation-6.md](../build/2026-12-26-build-TOOL-aStraightErrand-2-deviation-6.md) | deviation | — |
| [2026-12-26-build-TOOL-aStraightErrand-2-deviation-7.md](../build/2026-12-26-build-TOOL-aStraightErrand-2-deviation-7.md) | deviation | — |
| [2026-12-26-build-TOOL-aStraightErrand-2-widen-3.md](../build/2026-12-26-build-TOOL-aStraightErrand-2-widen-3.md) | widen | — |
| [2027-01-01-build-TOOL-aStraightErrand-1-runlog-6787f76a.md](../build/2027-01-01-build-TOOL-aStraightErrand-1-runlog-6787f76a.md) | log | TOOL-aStraightErrand-1 TOOL-aStraightErrand-3 TOOL-aStraightErrand-8 |
| [2026-12-26-prompt-TOOL-aStraightErrand-2-1-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aStraightErrand-2-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aStraightErrand-2-2-builder.md](../prompts/2026-12-26-prompt-TOOL-aStraightErrand-2-2-builder.md) | log | — |
| [2026-12-26-review-TOOL-aStraightErrand-1-closing-diff-round1.md](../reviews/2026-12-26-review-TOOL-aStraightErrand-1-closing-diff-round1.md) | diff-review | TOOL-aStraightErrand-1 TOOL-aStraightErrand-3 |

<!-- /gen:spec-records -->

## 1. Goal

`gov_record.py new <kind> --help` prints ten generic flags and none of the fields the kind demands, so agents
open the program's source to learn them. The help names the kind's fields, its closed sets and one command
line that passes.

## 2. Scope (IN)

- **S1** — For every kind the generic door writes, `new <kind> --help` also prints the kind's required
  fields in order and each closed set with its values. Observed by AC1.
- **S2** — It prints one command line that passes once `<slug>` and `<unit id>` are filled in. For `log`,
  `research` and `design-record`, whose rows have an empty `id-rule`, the line also holds `--name "<stem>"`, a
  third value to fill in, and the help says so and names the home the path must match. Observed by AC2.
- **S3** — A kind with no row, or another door's, is refused under `--help` as it is without it. Observed by AC3.
- **S4** — `tools/memory-tree/README.md` and `help/record-origin.md` say that the help names the fields.
  Observed by AC4.

## 3. Non-goals (OUT)

- The kinds with a handler of their own, `build-readme`, `spec`, `ask` and `shape-run`, whose parsers name their flags.
- The factory door `build_records.py new <kind>`, and any change to what a door accepts or refuses.
- A field list typed in the help.

### Edges

none

## 4. Design

`gov_record.py#main` reads the row with `build_records.read_kind_row` before it builds the parser, inside the
`try` that prints a refusal. A new `render_kind_help(row)` returns the text, passed as the parser's `epilog`
with `argparse.RawDescriptionHelpFormatter`:

- the row's `schema.fields`, without `Serves`, which the door writes itself;
- per closed set of `build_records.KINDS[<kind>]["closed"]`, the field and its values;
- for a row with an empty `id-rule`, that `--name <stem>` is needed, and the row's `home`, which it must match;
- the command line, with `--caused-by` for the cause and one `--field` for each other field.

In that line a closed field takes the first value of its set and any other field takes `<text>`. Two fields of
the deviation kind have a shape `deviation_join.py` holds as a pattern, which no text can be derived from. So
the kind's entry in `KINDS` gains an optional `example` map beside `required` and `closed`: `Departs from`
as `<unit id>@rev-1` and `Follow-through` as `usage spec-revised`. No other kind the generic door writes needs one:
`act`, `quiesce`, `census` and `ruling` pass `build_records.check_typed_record` with the two rules alone, as a
probe at writing time showed. The arm below holds that for a kind added later.

Names minted: `render_kind_help`, graded by the lexicon cell `py.function`.

### Files touched (estimate)

- `tools/memory-tree/gov_record.py`
- `tools/memory-tree/build_records.py`
- `tools/memory-tree/check-memory-hygiene.test.sh`
- `tools/memory-tree/README.md`
- `help/record-origin.md`
- `memory/project/shell-role.txt`, the row the grown suite needs, with its record
  `memory/builds/aStraightErrand/build/2026-12-26-build-TOOL-aStraightErrand-2-widen-3.md`

### Bug classes

- `two-answers-to-one-question` — a field or a set typed in the help would drift from the kind's row.

## 5. Acceptance criteria

- **AC1** — When `gov_record.py new deviation --help` runs, it exits 0 and prints each field of
  `KINDS["deviation"]["required"]` and each value of its three closed sets.
  Red when: a field added to the kind's row does not reach the help.
- **AC2** — When the command line that `gov_record.py new deviation --help` prints is run in a scratch clone,
  its `<slug>` and `<unit id>` filled in, it exits 0 and prints `wrote`. The same holds for `act`, `quiesce`,
  `census` and `ruling`.
  Red when: the `example` map is dropped, and the door refuses `Departs from`.
- **AC3** — When `gov_record.py new exception --help` runs, it exits 2 and names the door that writes the kind.
  Red when: it prints a usage for a call that is always refused.
- **AC4** — When `grep -e --help` runs over `help/record-origin.md` and the record door's section of
  `tools/memory-tree/README.md`, each names `new <kind> --help`.
  Red when: a page leaves the reader to open the source.

## 6. Gates

`record-kinds` · `memory hygiene` · `memory-hygiene self-test` · `record door fixtures` · `lexicon naming predicates` · `policy fixtures` · `recall floor` · `recall floor arms`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 AC2 AC3 · every typed kind of the generic door, its printed line run in the record-door clone, with the `example` map cut · the suite's assertion floor

## 7. Open questions

- **F1 — Where does the example of a field with a pattern of its own come from?** (a) An optional `example` map
  in the kind's `KINDS` entry, the one source the help reads. (b) A placeholder, which leaves the printed
  line refused. RESOLVED (agent, 2026-12-26, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by:
  principle.p18

## 8. Revision log

- rev-1 · 2026-12-26 · initial draft, from the design record of `TOOL-aStraightErrand-1`.
- rev-2 · 2026-12-26 · the header's order moves from 2 to 3, since unit 3 now builds first; §3 Edges stay none.
- rev-3 · 2026-12-26 · §2 S2 · §4 · §6 · fold: S2 states the name three kinds need, §4 lists the suite's size row,
  and §6 the two legs that row trips, per
  `2026-12-26-build-TOOL-aStraightErrand-2-deviation-6`,
  `2026-12-26-build-TOOL-aStraightErrand-2-deviation-7`.
