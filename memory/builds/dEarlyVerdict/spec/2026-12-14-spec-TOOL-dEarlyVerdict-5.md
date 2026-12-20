# TOOL-dEarlyVerdict-5 — the `cutoff_keys_armed` pin is derived from the date-cutoffs ledger, so a new cutoff key needs no second widen

**Status:** CLOSED · rev-1 · 2026-12-14 · node d · Tier-2 · base 527e0c25 · streams tooling · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |
| [2026-12-14-build-TOOL-dEarlyVerdict-5-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-5-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 TOOL-dEarlyVerdict-10 |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md) | research | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |
| [2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md) | diff-review | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |

<!-- /gen:spec-records -->

## 1. Goal

The `cutoff_keys_armed` drift signal takes its pin from the armed rows of the `date-cutoffs` ledger
instead of a hand-kept `drift-pins` row. A new `*_CUTOFF` key admitted by its one date-cutoffs widen
record then leaves the signal green, while a key armed with no date-cutoffs row still reds it.
dFreeFlow paid for one new key twice, widen-3 on `date-cutoffs` and widen-6 on `drift-pins`
(`memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-2-widen-6.md`).

## 2. Scope (IN)

- **S1** — `tools/drift-audit/drift_report.py#read_drift_populations` derives the signal's pin where
  `drift-pins` holds no `cutoff_keys_armed` row and a `date-cutoffs` registration's home is a file:
  the count of that ledger's rows whose value is not the ratchet pack's blank sentinel, through one
  new function, `derive_cutoff_pin`. A `drift-pins` row for the signal still decides where one
  exists. Observed by AC1, AC2 and AC3.
- **S2** — The blank sentinel is read from the ratchet pack's own declaration, `BLANK_CUTOFF` in
  `tools/memory-tree/ratchet.py`, by `ast` and never by import, through one new function,
  `read_blank_cutoff`. A ratchet file that does not resolve, or a literal it does not find, is a
  `DriftError`, exit 2. Observed by AC4.
- **S3** — The tree's `drift-pins` row for the signal goes: `memory/project/drift-pins.txt` removes
  the `cutoff_keys_armed` row, so this tree takes the derived pin. Observed by AC1.
  **Readers:**
  by name: `tools/drift-audit/drift_report.py`, whose signal function reads the pin by the
  signal's name from `ctx.pins`; `tools/drift-audit/README.md`, the "Armed cutoff keys are a budget"
  paragraph; `tools/drift-audit/selftest.py`, whose arm for the signal writes the row in its fixture.
  by value: `tools/drift-audit/drift_report.py`, the `--check` comparison of `value` against
  `tolerance`; `tools/memory-tree/ratchet.py`, its never-gains leg over `drift-pins`, a `ceiling`
  population, where a removed row is no finding (`tools/memory-tree/legacy_ledger.py#compare_to_base`).
- **S4** — Four checks in `test_cutoff_keys_armed`, §7's `New arm:` line, and the suite's
  `CHECK_FLOOR` raised by four. Observed by AC2 and AC3, and by the arm at the close.
- **S5** — The docs: the signal's row and the budget paragraph of `tools/drift-audit/README.md`, and
  the signal block's comment in `drift_report.py`, state where the pin comes from, what the signal
  still catches and what it no longer prices. Observed by AC5.

## 3. Non-goals (OUT)

- No change to the signal's `value`, `of` or `live`: the population is still the non-blank `*_CUTOFF`
  assignments of the tracked root confs.
- No change to `ratchet.py widen`, `measure-cutoffs` or the `date-cutoffs` registration.
- No edit of another drift signal or of how any other pin is read.
- No refusal where an adopter keeps a `drift-pins` row beside a seeded `date-cutoffs` home: the row
  decides, as it does today, so no adopter's report changes until it removes the row.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### What the signal reads today

`build_cutoff_keys_armed` counts every non-blank `*_CUTOFF` assignment in the tracked root confs as
`value`, every assignment as `of`, and takes `tolerance` from `ctx.pins`; it is gateable only where
`ctx.pins` holds the signal (`tools/drift-audit/drift_report.py#build_cutoff_keys_armed`). `ctx.pins`
is the `drift-pins` ledger, read through the memory-tree kit's ledger factory by
`read_drift_populations` (`tools/drift-audit/drift_report.py#read_drift_populations`). The tree pins
the signal at 41 in `memory/project/drift-pins.txt@725eefa3:6`, a row widened by dFreeFlow's
widen-6. The `date-cutoffs` ledger holds one row per `*_CUTOFF` key of the root confs, its value the
date as eight digits and a blank key `BLANK_CUTOFF`, 99991231
(`tools/memory-tree/ratchet.py#measure_cutoffs`). A new row there is admitted only by a widen record,
`ratchet (never gains)` reading a row the base lacks as a finding unless its `widened:` record names
the population and the key (`tools/memory-tree/ratchet.py#check_widen_admitted`).

### The derivation

```python
CUTOFFS_POPULATION = "date-cutoffs"
CUTOFF_SIGNAL = "cutoff_keys_armed"

def derive_cutoff_pin(rows, blank):
    """The armed rows of the date-cutoffs ledger: those whose value is not the blank sentinel."""
    return sum(1 for count, *_rest in rows.values() if count != blank)
```

In `read_drift_populations`, after `pins` is read:

1. Where `CUTOFF_SIGNAL` is in `pins`, nothing more: the row decides.
2. Else, where `named` holds `CUTOFFS_POPULATION` and its home is a file, `blank =
   read_blank_cutoff(here)` and `pins[CUTOFF_SIGNAL] = derive_cutoff_pin(read_population(...), blank)`.
   A home holding no row derives 0, so every armed key reds.
3. Else the signal is report-only, as today, and its note names both remedies.

`read_blank_cutoff` resolves `ratchet.py` through `resolve_kit_dir("memory-tree", "ratchet.py", here)`,
the resolver the module already uses for the ledger factory, parses its source with `ast`, and returns
the integer a module-level `BLANK_CUTOFF = <int>` assignment holds. It is called only in step 2, so a
tree with no date-cutoffs home reads no ratchet file. A resolve failure or a missing literal raises
`DriftError` naming the file and the constant. The `ast` read is the house's form for a constant of
another kit, never imported (`tools/memory-tree/record_kinds.py`, its chain-registry read); importing
`ratchet.py` would pull its whole import closure into every drift run.

The `no budget declared` note in `build_cutoff_keys_armed` reads `no budget declared: add a
drift-pins row, or register and seed date-cutoffs`.

### What the signal still catches, and what it no longer prices

It still reds `--check` when a tracked conf arms a key the ledger holds no armed row for: a new key
with no date-cutoffs row, a key whose row reads the blank sentinel, and a value the seed reads as blank
because it is no real day while the signal reads it as armed. It still reads DEAD PROBE when no tracked
root conf assigns a cutoff key.

It no longer asks a second record for a key the date-cutoffs widen already admitted, which is the
point. It also no longer prices arming a key seeded blank: lowering that row from 99991231 to the date
is a fall in a `ceiling` population, which `ratchet (never gains)` admits with no record, so the edit
that arms the rule clears the red. The tree holds no blank row today (AC1). Before this unit that edit
still needed a `drift-pins` widen.

### Inventory

| Minted | Kind | Graded by |
|---|---|---|
| `derive_cutoff_pin` | `py.function` | lexicon, answered OK on 2026-12-14 |
| `read_blank_cutoff` | `py.function` | lexicon, answered OK on 2026-12-14 |
| `CUTOFFS_POPULATION`, `CUTOFF_SIGNAL` | module constants | none declared |

### Files touched (estimate)

- `tools/drift-audit/drift_report.py` — the two functions, the two constants, the step in
  `read_drift_populations`, the note, and the signal block's comment.
- `tools/drift-audit/selftest.py` — four checks in `test_cutoff_keys_armed`, a `date-cutoffs` table
  appended to the fixture's registrations for them, `ratchet.py` copied beside the fixture's ledger
  factory, and `CHECK_FLOOR`.
- `tools/drift-audit/README.md` — the signal's row and the budget paragraph.
- `memory/project/drift-pins.txt` — the `cutoff_keys_armed` row removed.

### Alternatives rejected

Three candidates were tested against the arm: a new key admitted by its date-cutoffs widen leaves the
signal green with no second widen record, and a key armed with no date-cutoffs row still reds.

- (a) Derive the pin from the conf walk `ratchet.py measure-cutoffs` makes. Rejected by a probe: at the
  base the walk prints 41 rows and none blank (DERIVED, `python tools/memory-tree/ratchet.py
  measure-cutoffs`, 2026-12-14), and the signal's value is 41 (DERIVED, the in-process probe of AC1 at
  the base, 2026-12-14). The two count the same assignments, so a key armed with no ledger row raises
  value and pin together and the red the arm needs is unreachable.
- (b) Have the verb that adds the key's date-cutoffs row widen the `drift-pins` row in the same call.
  Rejected by reading the admission rule: a `widened:` row is admitted only by a record naming its own
  population and key (`tools/memory-tree/ratchet.py#check_widen_admitted`), so the call writes two
  records and fails "no separate widen record"; it also has the memory-tree kit write a drift-audit
  population.
- (c) Derive the pin from the date-cutoffs ledger's armed rows. Kept: §8 F1.

## 5. Production-readiness checklist

- security — reads two ledgers and one source file; writes nothing new. No new write path.
- perf / scale — one more ledger read and one `ast` parse of `ratchet.py`, in a report that is not on
  the commit path. The in-process probe of AC1 took 0.2 s (PINNED, 2026-12-14, at the base).
- error / empty / loading states — no date-cutoffs home: the row decides, or report-only. A home with no
  row: pin 0. No ratchet file or no literal: `DriftError`, exit 2.
- observability — the signal row's `tolerance` is the derived count; the report-only note names both
  remedies.
- risks — the derivation trusts the ledger's rows; a hand-added date-cutoffs row with no widen record is
  red at `ratchet (never gains)`, not here. The blank-arming path is stated in §4.
- testing — four checks in `test_cutoff_keys_armed`, §7.
- migration — this tree removes one row; an adopter keeping its row is unchanged.
- user docs — `tools/drift-audit/README.md`. No page under `help/` documents the drift signals (`git
  grep -l cutoff_keys_armed -- help/` prints only `help/tags.md`, which does not state the pin).

## 6. Acceptance criteria

`P` is `python -c "import pathlib,sys,types; sys.path.insert(0,'tools/drift-audit'); import
drift_report as d; r=pathlib.Path('.'); p=d.read_drift_populations(r)[2];
s=d.build_cutoff_keys_armed(types.SimpleNamespace(root=r, git=d.Git(r,'HEAD'), pins=p));
print(s['value'], s['tolerance'], s['gateable'])"`, run from a tree's root.

- **AC1** — When `P` runs at the unit's commit, it prints `41 41 True`, `git grep -c
  '^cutoff_keys_armed' -- memory/project/drift-pins.txt` prints nothing, and `grep -c 99991231
  memory/project/date-cutoffs.txt` prints `0`.
  Red when: the pin is still read from a `drift-pins` row, or the derivation counts a row it should not.
  figure: 41 is DERIVED, the armed rows of the ledger and the signal's value at the base.
- **AC2** — When, in a scratch clone of the unit's commit, one line `ZZ_CUTOFF=2026-12-14` is appended
  to `.memory-tree.conf` and the row `.memory-tree.conf` TAB `ZZ_CUTOFF` TAB `20261214` with a sha and a
  `seeded` disposition is appended to `memory/project/date-cutoffs.txt`, `P` prints `42 42 True`.
  Red when: the pin needs a second widen, as at the base, where the same steps print `42 41 True`.
  fixture: a scratch clone; the tree holds no such key today.
  figure: 42 is DERIVED, one above AC1's count.
- **AC3** — When, in AC2's clone, the appended date-cutoffs row is removed and the conf line kept, `P`
  prints `42 41 True`, so `--check` would read the signal over its pin.
  Red when: a key armed with no date-cutoffs row reads green.
- **AC4** — When `P` runs in AC2's clone after `tools/memory-tree/ratchet.py` is deleted, it exits
  non-zero with a `DriftError` naming `ratchet.py`; with `BLANK_CUTOFF` renamed in that file, it names
  `BLANK_CUTOFF`.
  Red when: a missing sentinel reads as a count, or the derivation imports the ratchet module.
- **AC5** — When `git grep -n 'date-cutoffs' -- tools/drift-audit/README.md` runs, its output includes
  the signal's row and the budget paragraph, and the paragraph states the blank-arming path.
  Red when: the README still says only a `drift-pins` row makes the signal gateable.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `drift-audit records` · `drift-audit selftest` · `ratchet (never gains)` · `recall floor` · `recall floor arms` · `docs`

`drift-audit selftest` holds the new checks and is a slow suite: it runs only on the owner's typed
opt-in, and its new arm is observed RED by AC2's direct probe at the base. `drift-audit records` is the
leg the signal gates in; `ratchet (never gains)` grades the removed `drift-pins` row. `recall floor`
and `recall floor arms` are the legs whose guards name `memory/project/drift-pins.txt`.

New arm: tools/drift-audit/selftest.py · covers AC2 AC3 · a fixture registering `date-cutoffs` with two armed rows, a third key armed with and without its row, and a `drift-pins` row beside the home; red on the base, where the pin is never derived · `CHECK_FLOOR` 494 -> 498 (PINNED, `tools/drift-audit/selftest.py@f4b54838:100`)

## 8. Open questions

- **F1** — Where does the signal's pin come from, so a new key needs no second widen and an
  unrecorded key still reds?
  (a) The conf walk `measure-cutoffs` makes: one count of the population the signal counts, so the red
  the arm needs cannot occur (§4, its probe). (b) The verb adding the date-cutoffs row widens the
  `drift-pins` row in the same call: keeps the red, but writes two records, which the arm refuses, and
  couples two kits' populations. (c) The armed rows of the date-cutoffs ledger: one record per key, the
  red kept, and the arming of a blank-seeded key no longer priced (§4). (a) and (b) fail an acceptance
  criterion of the work order and are vetoed by M3's first veto. Recommendation: (c).
  RESOLVED (agent, 2026-12-14, delegated): (c), the armed rows of the date-cutoffs ledger.
  options: (c) · pick: (c) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the work order
  `2026-12-14-prompt-TOOL-dEarlyVerdict-1-6-spec-writer`, grounded at `527e0c25`.

## 10. Reuse audit

The seam is `tools/drift-audit/drift_report.py#read_drift_populations`, whose `read_population`
closure already reads any registered population through the ledger factory; the derivation adds one
call of it and one count. The sentinel is read from `tools/memory-tree/ratchet.py#BLANK_CUTOFF`, its
one declaration, through `resolve_kit_dir`, the resolver the module uses for the ledger factory.
`python tools/codebase-map/reuse_lookup.py "derive a drift signal pin from a ledger population"`
ranked `read_ledger` of the ledger factory and generic `derive_` names, and no pin deriver; no drift
signal derives its pin today. The recall query found TOOL-dFoldedAudit-16 and TOOL-dIndexedDesign-40,
each of which raised or held this pin by hand for a new cutoff key, the cost this unit removes.

Recall terms used, through `python tools/memory-recall/query.py "how does the cutoff_keys_armed drift signal get its pin" --terms "cutoff_keys_armed drift-pins pin widen tolerance gateable armed cutoff keys budget liveness"`:
cutoff_keys_armed drift-pins pin widen tolerance gateable armed cutoff keys budget liveness
