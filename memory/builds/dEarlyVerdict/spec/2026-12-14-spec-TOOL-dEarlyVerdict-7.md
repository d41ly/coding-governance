# TOOL-dEarlyVerdict-7 — `ratchet.py widen` on a measured population sets the row to its measured value

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base 527e0c25 · streams tooling · order 7 · closes TOOL-aHonedLegs-10

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-8 |
| [2026-12-14-build-TOOL-dEarlyVerdict-7-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-7-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-7-deviation-11.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-7-deviation-11.md) | deviation | — |
| [2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-8 TOOL-dEarlyVerdict-10 |
| [2026-12-20-build-TOOL-dEarlyVerdict-7-red-fix-4.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-7-red-fix-4.md) | red-fix | — |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md) | research | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-8 |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-7-fold.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-7-fold.md) | research | — |
| [2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md) | diff-review | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-8 |

<!-- /gen:spec-records -->

## 1. Goal

A population whose rows hold a measured quantity, such as a shell file's code lines or a cutoff's date,
declares so in its `[[ledger]]` table, and `ratchet.py widen` then writes the row its seed measures
instead of the old value plus one. dFreeFlow's widen-7 had its `shell-role` rows set to the measured
line counts by hand, and widen-3 wrote `1` as a cutoff's date; an offence-count population keeps
today's plus one.

## 2. Scope (IN)

- **S1** — One optional `[[ledger]]` key, `count`, with the values `offences` and `measured` and the
  default `offences`, read by one new function in `tools/memory-tree/ratchet.py`, `read_count_kind(root,
  reg)`. A value outside the two is a refusal naming the descriptor, the population and the value.
  Observed by AC2 and AC3.
- **S2** — Under `measured`, `run_widen` sets each widened key's row to the count the registration's
  seed measures for it, through one new function, `measure_widened_rows(root, reg, keys, rows)`, which
  runs the seed once through `read_seed_rows`. It refuses, writing neither record nor row, when the
  seed fails, measures no row for a key, or measures a held key at or below its row. Observed by AC1,
  AC3 and AC4.
- **S3** — Under `offences`, `run_widen` writes what it writes today: 1 for a new key, one above the
  row for a held key. Observed by AC2.
- **S4** — Two registrations declare `count = "measured"`: `shell-role` in `tools/gate-lint/kit.toml`
  and `date-cutoffs` in `tools/memory-tree/kit.toml`. Observed by AC5.
- **S5** — A `widen-measured` plant in `ratchet.py --fixture`, §7's `New arm:` line. Observed by AC1,
  AC2, AC3 and AC4, and by the arm at the close.
- **S6** — The docs: the docstring's widen paragraph and WHAT IT DOES NOT CHECK in `ratchet.py`, and
  "The widen route" in `tools/memory-tree/README.md`, state the key, both values and the refusals.
  Observed by AC6.

## 3. Non-goals (OUT)

- No change to the widen record's fields (`Population`, `Keys`, `Reason`, `Caused-by`), to
  `retrofit.widen`, or to how `ratchet (never gains)` grades a `widened:` row.
- No change to the ledger factory, `legacy_ledger.py`, whose `[[ledger]]` block is inlined
  byte-identically from `tools/lib/` into two kits; the key is read by the ratchet pack alone (§4,
  Alternatives rejected).
- No `count = "measured"` on a population whose seed reads its own ledger back
  (`convert_registry.py read-back`), `spawn-idiom-sites` among them: such a seed measures nothing new,
  so a measured widen there refuses (§4). dFreeFlow's widen-8 on `spawn-idiom-sites` stays an offence
  count.
- No change to `legacy_ledger.py seed --widen`, which appends missing keys at their measured counts and
  never raises a held row.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### What widen writes today

`run_widen` parses the keys, checks the home is armed and the policy admits a widen, writes the widen
record, then writes each key's row as `out[key][0] + 1` for a held key and `1` for a new one, its
disposition `widened:<record stem>` at HEAD's sha (`tools/memory-tree/ratchet.py#run_widen`). The
registration carries no word on what its count measures: its fields are `population`, `seed`, `key`,
`fields`, `drain`, `direction`, `home`, `leg` and an optional `verbatim`
(`tools/memory-tree/legacy_ledger.py#Registration`), and `_check_table` reads only those, so an extra
key registers unchanged (`tools/memory-tree/legacy_ledger.py#_check_table`).

`shell-role` is seeded by `sh_hygiene.py --shell-role --measure . :!memory/`
(`tools/gate-lint/kit.toml@33e21a34:523`), whose count is a file's code lines, and its leg compares the
same measurement. dFreeFlow's widen-7 named seven of its keys, and their rows were then set to the
measured values by hand (`memory/project/shell-role.txt`, the rows carrying
`widened:2026-12-14-build-TOOL-dFreeFlow-2-widen-7`; commit beca153eb). `date-cutoffs` is seeded by
`ratchet.py measure-cutoffs` (`tools/memory-tree/kit.toml@9089ba0b:970`), whose count is a date, and
widen-3 wrote its new key's row as `1` (commit aff1e0cdc corrected it). The ask TOOL-aHonedLegs-10
records the same defect from 2026-12-03, a widen of a grown shell file writing a value below what the
leg measures.

### The key

```toml
[[ledger]]
population = "shell-role"
# ...the existing fields...
count = "measured"
```

```python
COUNT_KEY = "count"
COUNT_KINDS = ("offences", "measured")
COUNT_DEFAULT = "offences"

def read_count_kind(root, reg):
    """-> the `count` its `[[ledger]]` table declares, COUNT_DEFAULT where it declares none."""
```

`read_count_kind` reads `reg.source`, the descriptor the registration was read from, with `tomllib`,
takes the one `[[ledger]]` table whose `home` is `reg.home`, the factory's own uniqueness key, and
returns its `count` or the default. A value outside `COUNT_KINDS`, or a table it cannot find, raises
`ValueError`, which `main` prints and exits 2 on.

### The measured widen

`run_widen` calls `read_count_kind` once, after the home and policy checks and BEFORE
`write_record`. Under `measured` it calls `measure_widened_rows(root, reg, parsed, rows)`, which:

1. Runs `read_seed_rows(root, reg)` (`tools/memory-tree/ratchet.py#read_seed_rows`), the seed run
   `ratchet (both ways)` already makes. A non-empty reason raises `ValueError("<population>: seed
   <reason>; a measured widen writes nothing")`.
2. For each key: absent from the measurement raises `ValueError` naming the key and the seed; a held
   key whose measured count is at or below its row raises `ValueError` naming both counts, since a
   widen raises a row and a lower count is a drain.
3. Returns `{key: measured count}`.

`run_widen` then writes the record and each row at that count, its disposition and sha as today.
Under `offences` the count line is today's. A refusal therefore leaves no record and no row, where
today a failure after `write_record` could leave a record with no row.

A `read-back` seed prints the ledger's own rows, so a measured widen on such a population measures
each held key at its row and refuses: the declaration is wrong there, and the refusal says so.

### What it does not check

- That the declared kind is true of the population: a measured offence count would widen to the
  measured count, admitting every offence the seed sees under one record.
- That the seed and the population's leg measure alike: `shell-role`'s seed and its leg run one
  measurement over one pathspec (`tools/gate-lint/kit.toml@33e21a34:525`), and nothing compares the two
  argv lists.
- The widened row's count, which the record does not name, as today.

### Inventory

| Minted | Kind | Graded by |
|---|---|---|
| `count` | `[[ledger]]` key | `read_count_kind`'s refusal |
| `read_count_kind` | `py.function` | lexicon, answered OK on 2026-12-14 |
| `measure_widened_rows` | `py.function` | lexicon, answered OK on 2026-12-14 |
| `COUNT_KEY`, `COUNT_KINDS`, `COUNT_DEFAULT` | module constants | none declared |
| `widen-measured` | `--fixture` plant | the plant table |
| `check_widened_rows` | `py.function`, the plant's row check | lexicon, answered OK on 2026-12-14 |

`check_widened_rows` sits beside `check_plant_case` and holds each widened row of the fixture's ledger
at its count with its `widened:` disposition; four of the plant's checks read a row back by key, so
one helper serves all four. `write_cutoff_fixture` takes the same optional `count` as `render_table`,
so the measured-cutoff case reuses the cutoff fixture rather than copying it.

### Files touched (estimate)

- `tools/memory-tree/ratchet.py` — the constants, the three functions of the Inventory, `run_widen`,
  the docstring, and the `widen-measured` plant; `render_table` and `write_cutoff_fixture` take an
  optional `count` for it.
- `tools/memory-tree/kit.toml` — `count = "measured"` on `date-cutoffs`.
- `tools/gate-lint/kit.toml` — `count = "measured"` on `shell-role`.
- `tools/memory-tree/README.md` — "The widen route".

### Alternatives rejected

- A `count` field on the factory's `Registration`: the block is canonical in `tools/lib/legacy_ledger.py`
  and inlined into `tools/gate-lint/legacy_ledger.py` and `tools/memory-tree/legacy_ledger.py`, held
  byte-identical by the resolver parity leg; two of the three files lie outside this build's declared
  write set (`memory/builds/dEarlyVerdict/README.md`, "Build-level rules"). A later unit that owns
  `tools/lib/` may move the read into the block; this unit's reader is its one reader today.
- Deriving the kind from the seed's shape, a live measurer against a read-back: `path-literal-sites`,
  `quoting-sites` and the encoding populations run live measurers over offence counts, so the derivation
  would change their widen, against the brief's rule that an offence count keeps plus one.
- Measured for every population: the same objection, and a read-back seed cannot measure.
- `legacy_ledger.py seed --widen`: appends missing keys at their measured counts and never raises a held
  row, which is widen-7's case.

## 5. Production-readiness checklist

- security — no new write path: the widen door writes the same record and the same rows, at another
  count. The key is read from a tracked descriptor.
- perf / scale — a measured widen runs the population's seed once; `shell-role`'s seed took 0.18 s
  (PINNED, 2026-12-14, at the base on this node). An offence widen spawns nothing new.
- error / empty / loading states — a failed seed, an unmeasured key, a measured count at or below the
  row, an unknown `count` value: each exits 2 naming its cause, writing nothing.
- observability — the `widened` line is unchanged; each refusal names the population, the key and the
  counts.
- risks — a population declared `measured` wrongly admits every offence its seed sees under one record
  (§4).
- testing — the `widen-measured` plant, §7.
- migration — additive: a table without the key keeps today's widen.
- user docs — `tools/memory-tree/README.md`. No page under `help/` states widen's count; `help/tags.md`
  names the verb and its flags only, which do not change.

## 6. Acceptance criteria

The probes run from the repository root at the unit's commit unless a criterion names a fixture.

- **AC1** — When `python tools/memory-tree/ratchet.py --fixture --plant widen-measured` runs, it exits
  0, and its measured case shows a `count = "measured"` site population, its seed printing `a.sh 7`
  and `b.sh 12` and its row `a.sh 5`, widened with `--key a.sh --key b.sh`, holding `a.sh 7` and
  `b.sh 12`, each `widened:`, and `never-gains` admitting both.
  Red when: the widen writes `a.sh 6` and `b.sh 1`, today's counts.
  figure: every count here is the plant's own literal, PINNED.
- **AC2** — When the same plant runs, its offence case shows a table with no `count` key, its row
  `a 1`, widened with `--key a --key b`, holding `a 2` and `b 1`.
  figure: every count here is the plant's own literal, PINNED.
  Red when: an offence population takes the measured count.
- **AC3** — When the same plant runs, its refusal cases each exit 2 and leave no widen record and the
  rows unchanged: a seed that exits non-zero, a key the seed does not measure, a held key measured at
  its row, and a table declaring `count = "bogus"`, whose output names `bogus`.
  Red when: a refusal writes a record, as a failure after `write_record` can today.
- **AC4** — When the same plant runs, its cutoff case shows a `count = "measured"` cutoff population
  seeded by `measure-cutoffs`, a conf gaining `NEW_CUTOFF="2026-12-14"`, widened with that key,
  holding `20261214` for it.
  Red when: the row holds `1`, dFreeFlow's widen-3 value.
- **AC5** — When, in a scratch clone of the unit's commit, three code lines are appended to
  `.githooks/commit-msg` and `python tools/memory-tree/ratchet.py widen shell-role --key
  .githooks/commit-msg --reason probe --unit TOOL-dEarlyVerdict-7` runs, the row it writes equals the
  count `python tools/gate-lint/sh_hygiene.py --shell-role --measure . ':!memory/'` prints for that
  file, and `python tools/gate-lint/sh_hygiene.py --shell-role memory/project/shell-role.txt .
  ':!memory/'` reports no finding for it.
  Red when: the row is one above the base's, which leaves the leg red, the case of TOOL-aHonedLegs-10.
  fixture: a scratch clone; the commit-msg row is 51 at the base (DERIVED, `memory/project/shell-role.txt`).
- **AC6** — When `git grep -n 'count = "measured"' -- tools/memory-tree/README.md
  tools/memory-tree/kit.toml tools/gate-lint/kit.toml` runs, each file prints one line, and `git grep -n
  'COUNT_KINDS' -- tools/memory-tree/ratchet.py` prints at least two.
  Red when: a registration or the README does not carry the key.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `ratchet selftest` · `ratchet (never gains)` · `ratchet (both ways)` · `portability (shell lines only shrink)` · `shell-hygiene selftest` · `policy fixtures` · `docs`

`ratchet selftest` holds the plant and runs directly at the close. `ratchet (both ways)` and
`portability (shell lines only shrink)` are the legs of the two registrations whose table gains the key.
`shell-hygiene selftest` and `policy fixtures` are the legs whose guards name the two descriptors;
`policy fixtures` is a slow suite, run only on the owner's typed opt-in.

New arm: tools/memory-tree/ratchet.py --fixture · covers AC1 AC2 AC3 AC4 · plant `widen-measured` widens a measured site population, an offence population, four refusal cases and a measured cutoff; red on the base, where the plant does not exist and the widen writes the old count plus one · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the work order
  `2026-12-14-prompt-TOOL-dEarlyVerdict-1-6-spec-writer`, grounded at `527e0c25`.
- rev-2 · 2026-12-14 · §4 Inventory · folds `2026-12-14-build-TOOL-dEarlyVerdict-7-deviation-11`
  (additive): the `widen-measured` plant also mints `check_widened_rows`, which holds each widened row
  at its count, and `write_cutoff_fixture` takes the same optional `count` as `render_table`.

## 10. Reuse audit

The seams are `tools/memory-tree/ratchet.py#run_widen`, the one widen door, and
`tools/memory-tree/ratchet.py#read_seed_rows`, the seed run `ratchet (both ways)` already reads its
measurement through, so the measured count is the one the both-ways leg compares. The registration is
read where it was read from, `reg.source`, keyed by `reg.home` as `read_registrations` keys it.
`python tools/codebase-map/reuse_lookup.py "widen a ratchet population row to its measured value"`
ranked `read_rows`, `read_ledger` and catalogue readers, and no measured widen; the factory's
`seed_population` reads measured counts only for keys a ledger lacks. The recall query found the ask
TOOL-aHonedLegs-10, which this unit closes, and dFreeFlow's widen records 3, 7 and 8.

Recall terms used, through `python tools/memory-recall/query.py "how does ratchet widen choose the count it writes" --terms "ratchet widen widened row count measured shell-role line count offence seed registration"`:
ratchet widen widened row count measured shell-role line count offence seed registration
