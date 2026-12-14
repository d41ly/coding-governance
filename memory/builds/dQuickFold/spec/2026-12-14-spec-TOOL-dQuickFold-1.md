# TOOL-dQuickFold-1 — `build_records.py fold`: an editorial or additive deviation fold as one deterministic verb

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base dccec423 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dQuickFold-1-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dQuickFold-1-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dQuickFold-1-deviation-1.md](../build/2026-12-14-build-TOOL-dQuickFold-1-deviation-1.md) | deviation | — |
| [2026-12-14-build-TOOL-dQuickFold-1-disposition-1.md](../build/2026-12-14-build-TOOL-dQuickFold-1-disposition-1.md) | disposition | — |
| [2026-12-14-build-TOOL-dQuickFold-1-flake-1.md](../build/2026-12-14-build-TOOL-dQuickFold-1-flake-1.md) | flake | — |
| [2026-12-14-build-TOOL-dQuickFold-1-flake-2.md](../build/2026-12-14-build-TOOL-dQuickFold-1-flake-2.md) | flake | — |
| [2026-12-14-build-TOOL-dQuickFold-1-leg-tail-1.md](../build/2026-12-14-build-TOOL-dQuickFold-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-14-build-TOOL-dQuickFold-1-leg-tail-2.md](../build/2026-12-14-build-TOOL-dQuickFold-1-leg-tail-2.md) | leg-tail | — |
| [2026-12-14-build-TOOL-dQuickFold-1-leg-tail-3.md](../build/2026-12-14-build-TOOL-dQuickFold-1-leg-tail-3.md) | leg-tail | — |
| [2026-12-14-build-TOOL-dQuickFold-1-leg-tail-4.md](../build/2026-12-14-build-TOOL-dQuickFold-1-leg-tail-4.md) | leg-tail | — |
| [2026-12-14-build-TOOL-dQuickFold-1-leg-tail-5.md](../build/2026-12-14-build-TOOL-dQuickFold-1-leg-tail-5.md) | leg-tail | — |
| [2026-12-14-build-TOOL-dQuickFold-1-leg-tail-6.md](../build/2026-12-14-build-TOOL-dQuickFold-1-leg-tail-6.md) | leg-tail | — |
| [2026-12-14-build-TOOL-dQuickFold-1-leg-tail-7.md](../build/2026-12-14-build-TOOL-dQuickFold-1-leg-tail-7.md) | leg-tail | — |
| [2026-12-14-build-TOOL-dQuickFold-1-leg-tail-8.md](../build/2026-12-14-build-TOOL-dQuickFold-1-leg-tail-8.md) | leg-tail | — |
| [2026-12-14-build-TOOL-dQuickFold-1-leg-tail-9.md](../build/2026-12-14-build-TOOL-dQuickFold-1-leg-tail-9.md) | leg-tail | — |
| [2026-12-14-prompt-TOOL-dQuickFold-1-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dQuickFold-1-2-orienter.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-2-orienter.md) | log | — |
| [2026-12-14-prompt-TOOL-dQuickFold-1-3-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dQuickFold-1-4-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-4-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dQuickFold-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-brief.md) | research | TOOL-dQuickFold-2 TOOL-dQuickFold-3 TOOL-dQuickFold-4 |
| [2026-12-14-prompt-TOOL-dQuickFold-1-fold.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-fold.md) | research | — |
| [2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md) | research | TOOL-dQuickFold-2 TOOL-dQuickFold-3 TOOL-dQuickFold-4 |
| [2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1.md) | diff-review | TOOL-dQuickFold-2 TOOL-dQuickFold-3 TOOL-dQuickFold-4 |

<!-- /gen:spec-records -->

## 1. Goal

Folding one editorial deviation record into a CLOSED spec took dFreeFlow a fold record, a prompt
writer, a spec writer and a retry, for a rev bump and one section 9 line. This unit adds a verb to the
memory-tree kit's record factory that makes that fold with no agent. It bumps the spec's header rev
and appends one section 9 line naming each record by its file stem. It refuses every record whose
fold would rewrite a section body, saying in one stable line that the spec writer folds it. This unit
carries D1, D2 and the memory-tree half of D6 of the build's brief.

## 2. Scope (IN)

- **S1** — A verb `fold` in `tools/memory-tree/build_records.py`, beside `new`, `read` and `join`:
  `build_records.py fold <record> [<record> ...] [--says <text>] [--root <dir>]`. It reads each
  record through the deviation kind's own reader, finds the one spec of the records' unit under
  their build's `spec/` folder, and writes that spec's header rev bump and one section 9 entry. It
  writes no other byte, commits nothing and regenerates no index. Observed by AC1 and AC2.
- **S2** — The admission predicate: every record reads `Hand-off: spec-revised` and a `Risk` of
  `editorial` or `additive`. Any other record makes the whole call exit 1 with one
  `the spec writer folds it` line naming that record, and nothing is written. Observed by AC2.
- **S3** — The refusals that are not routing: an unreadable or malformed record, a `Departs from`
  that names no `<unit>@rev-<N>`, records of two units, two builds or two departed revisions, no
  spec or two specs carrying the unit, no status header, no Revision log heading, a header rev other
  than the departed rev, a section 9 naming some of the stems already, and a `--says` that is blank
  or spans lines. Each exits 2 naming the record or the spec, and nothing is written. Observed by AC3.
- **S4** — Idempotence: a call whose every stem the spec's section 9 already names exits 3 with one
  `already folded` line per record and writes nothing. Observed by AC4.
- **S5** — The entry's text and wrap, derived from the records and the spec alone, so a fold run on
  any later day writes the same bytes: the date is the newest record's filename date, the scope the
  section tokens of the records' `Departs from` tails, and the clause `--says` or a fixed default.
  Observed by AC1 and AC5.
- **S6** — The fixture plant `fold`, `build_records.py --fixture --plant fold`, replays dFreeFlow's
  fold of deviation 15 from the repository's own objects and stages every refusal, and the memory
  hygiene self-test runs it. Observed by AC1, AC2, AC3, AC4 and AC5.
- **S7** — The docs: the module docstring's `THE SPEC FOLD` paragraph, a `build_records.py` row in
  the memory-tree README's file table, and a `## The fold verb` section in `help/deviation-close.md`.
  Observed by AC6.

## 3. Non-goals (OUT)

- The deviation record grammar, its closed sets and the deviation join, which the build's brief
  names as non-goals. The verb reads records through the existing reader and writes none.
- A fold that rewrites a section body. That fold stays the spec writer's, and the verb refuses it.
- The unit harness's fold order, which calls this verb first. That is `TOOL-dQuickFold-2`.
- Committing the spec, or rendering its `gen:spec-records` region. The caller commits, and
  `gen_build_index.py --write` renders the region, as today.
- A status change. A fold changes no status token, as the spec writer's fold rule already says.
- Grading the record's approval, or whether its `After` is already true of the spec. Both are read
  as the record states them.

### Edges

- **hands-off** `TOOL-dQuickFold-2` — the unit harness's fold order runs this verb over a pass's
  records first and commits the spec alone on exit 0, keying on the exit codes and lines of S2 to
  S4; that unit also brings the fold-order paragraph of `help/deviation-close.md` in line with the
  verb-first order.

## 4. Design

### Where the code was read

The code was read at BASE `dccec423`. The dFreeFlow history it cites is an ancestor of BASE.

| Fact | Where |
|---|---|
| The verbs are argparse subparsers of `main`; `read` and `join` sit after `new` | `tools/memory-tree/build_records.py#main`, `tools/memory-tree/build_records.py@588abac6:2314` |
| The deviation kind's closed sets: `Hand-off` and `Risk` | `tools/memory-tree/build_records.py@588abac6:234`, `tools/memory-tree/build_records.py@588abac6:237` |
| The plant tuple the `--fixture` route reads | `tools/memory-tree/build_records.py@588abac6:323` |
| The deviation kind's own reader, returning `address`, `hand`, `risk`, `departs` and `malformed` | `tools/memory-tree/deviation_join.py#read_record` |
| A record's `<unit>@rev-<N>` address, read whole | `tools/memory-tree/deviation_join.py@6d1fff4c:872` |
| The status header grammar, its `rev` and `date` groups | `tools/memory-tree/tree_lib.py@c9a2a7e8:636` |
| The one predicate for which id a spec file defines | `tools/memory-tree/tree_lib.py#parse_spec_h1` |
| The generated region's two marker lines | `tools/memory-tree/tree_lib.py@c9a2a7e8:64`, `tools/memory-tree/tree_lib.py@c9a2a7e8:65` |
| The kit's one temp-file-and-replace write | `tools/memory-tree/legacy_ledger.py#_write_atomic` |
| The memory hygiene self-test runs the factory's plants one `hit` each | `tools/memory-tree/check-memory-hygiene.test.sh@cbd2451a:3622`, `tools/memory-tree/check-memory-hygiene.test.sh@cbd2451a:6019` |
| dFreeFlow's fold-3 commit and the spec blobs either side of it | commit `103e3e831`: blob `daea43fe` at rev-4, blob `c6984824` at rev-5; record 15 is blob `e8247a81` |

### Which folds the verb takes, measured

The probe read dFreeFlow's fifteen deviation records (PINNED, 2026-12-14, the build's `build/` folder
at `dccec423`) and the spec diffs of the folds made of them. Fourteen read `Hand-off: spec-to-code`
(PINNED, same probe), across `Risk` editorial, additive, stricter and loosening, and every fold of
those rewrote the section the record names. Two examples: `8c2b62ca4` rewrote §4's Files touched for
deviation 1, which is editorial, and `582c51095` rewrote §5 for deviation 13. The one
`Hand-off: spec-revised` record, deviation 15, recorded a revision already made in place at
`b0faefd01`. Its fold, `103e3e831`, changed only the header and one section 9 entry. So `Risk` does
not decide whether a section body must move, and `Hand-off` does. A `spec-revised` record says the
spec's text already moved; any other hand-off says the spec still owes its `After`.

The admitted `Risk` values are the brief's editorial and additive. A stricter, loosening or breaking
record goes to the spec writer even when its hand-off is `spec-revised`, because the brief scopes the
verb to the two lightest classes.

Over the whole tree, `git ls-files` lists 2480 deviation records (PINNED, 2026-12-14, at
`dccec423`); 1177 of them read `spec-revised` with `editorial` or `additive` (PINNED, same
measurement). Of the `spec-revised` records, 1208 name no section tail (PINNED, same measurement),
which is why S5's scope falls back to the Revision log's own section number.

### The verb (S1 to S5)

One new function, `write_spec_fold(root, paths, says=None)`, returns `(exit, lines)`; `main` prints
the lines to stdout and returns the exit. Its steps, in order, each refusal writing nothing:

1. `says`, when given, is stripped of whitespace and one trailing period. Blank, or holding a line
   break, exits 2.
2. Each path is read as bytes and decoded as UTF-8, its `rel` the posix path under `root`. It is read
   by `deviation_join.read_record(rel, text)`. A read error, a name outside
   `derive_record_name("deviation")`, or a non-empty `malformed` exits 2 naming the first
   malformation.
3. `ADDRESS_REV.fullmatch(record["address"])` gives the unit and the departed `N`; no match exits 2.
   Records naming two units, two builds or two values of `N` exit 2, naming both.
4. The spec is every `*.md` at any depth under `<MEMORY_ROOT>/builds/<build>/spec/` whose
   `tree_lib.parse_spec_h1` id is the unit, with `MEMORY_ROOT` and `FAMILIES` read by
   `read_design_conf(root)`. None, or two, exits 2.
5. The header is the first line `tree_lib.HDR_RE` matches; none exits 2. The Revision log is the
   `## ` heading matching `^## (?:(\d+)\. )?Revision log\s*$`, its section running to the next `## `
   line or the end; none exits 2.
6. Each record's stem is matched in that section's text only where no digit precedes or follows
   it, so deviation-1 is not read as named inside deviation-15. Every stem found exits 3, one
   `already folded` line per record. Some found exits 2, naming the folded and the unfolded stems.
7. A record whose `hand` is not `spec-revised`, or whose `risk` is not `editorial` or `additive`,
   exits 1 with the `the spec writer folds it` line, naming its hand-off and risk.
8. A header `rev` other than `N` exits 2, naming both revisions.
9. The entry is composed, wrapped and inserted, the header rewritten, and the file written through
   `legacy_ledger._write_atomic` in its own line ending, LF or CRLF, with its final newline as read.

The four outcomes, every line opening `build-records: fold · `:

| Exit | Line after the prefix | Meaning |
|---|---|---|
| 0 | `<spec rel> · rev-<N> -> rev-<N+1> · per <stem>[, <stem>]` | folded |
| 1 | `<record rel> · the spec writer folds it · Hand-off <h>, Risk <r>: the fold rewrites a section` | route to the spec writer |
| 2 | `<record or spec rel> · refused · <why>` | the call or the tree is wrong |
| 3 | `<record rel> · already folded · <spec rel> section <n> names <stem>` | a retry; nothing to do |

`the spec writer folds it` is the one stable key `TOOL-dQuickFold-2` keys on.

### The entry (S5)

```text
- rev-<N+1> · <date> · <scope> · fold: <clause>, per <stem>[, <stem>]; no design change.
```

- `<date>`: the newest date prefix among the records' stems, never the clock. The header's
  date field is set to the same value, and its rev to `N+1`, by the `HDR_RE` match's group spans.
- `<scope>`: the tokens matching `§\d+`, `AC\d+` or `S\d+` inside each record's `Departs from` tail,
  `[ ... ]`, in first-seen order without repeats, joined by one space. Where no record's tail holds
  one, the token is `§<n>`, `<n>` the Revision log heading's number; an unnumbered heading then exits
  2. Every token satisfies the hygiene gate's `REV_SCOPE_CUTOFF` scope rule.
- `<clause>`: `--says`, else the fixed `FOLD_CLAUSE`, `the spec already carries each record's After`.
  The record's own `After` is never copied: deviation 15's `After` quotes an unpinned byte figure,
  and the pinned-facts arm reds such a figure wherever it lands.
- The wrap is `textwrap.wrap` at `FOLD_WIDTH` 98 with a two-space continuation indent,
  `break_long_words` and `break_on_hyphens` both false, so a stem never splits. Width 98 is the one
  width that reproduces all four multi-line entries of spec 3's section 9 at `103e3e831` (PINNED,
  2026-12-14, a probe wrapping each entry's joined text at every width from 80 to 109); widths 95 to
  98 reproduce the rev-5 entry, and only 98 the rev-3 one.
- The entry is inserted after the last non-blank line of the Revision log section, never after an
  anchor line, the class `TOOL-dUnstalledConvoy-14` records.

A probe applying exactly these rules to blob `daea43fe` with deviation 15 and the fold-3 clause gave
bytes equal to blob `c6984824` outside the generated region (PINNED, 2026-12-14).

### The plant (S6)

`PLANTS` gains `fold`, and `run_fixture` routes it to `check_fold_plant()`, which builds a scratch git
repository under the host temp directory, `MEMORY_ROOT=memory` and `FAMILIES="tooling:TOOL"`, and
runs `main(["fold", ...])` in process. Its cases:

| Case | Staged | Asserted |
|---|---|---|
| replay | blobs `daea43fe` and `e8247a81` at dFreeFlow's spec and record paths, committed; `fold` with `--says` set to the fold-3 clause, then `git commit -- <spec>` | exit 0, and the committed blob equals blob `c6984824` once each blob's lines between the two marker lines are dropped |
| default | the same, with no `--says` | exit 0, and the appended entry is the `FOLD_CLAUSE` entry, byte for byte |
| retry | `fold` again over the replay's result | exit 3, one `already folded` line, spec bytes unchanged |
| spec-writer | a synthetic record reading `spec-to-code`, then one reading `spec-revised` and `loosening` | exit 1, the `the spec writer folds it` line naming the record, spec bytes unchanged |
| rev | a synthetic record departing from rev-3 against a rev-4 spec | exit 2 naming both revisions |
| two-units | two synthetic records of two units | exit 2 naming both |
| not-deviation | a `red-fix` record's file | exit 2 |
| says | `--says` holding a line break | exit 2 |
| body | the replay's diff | every changed line is the header or an appended entry line |

The two blobs are read with `git cat-file blob` from the repository holding the kit. Where either is
absent, as in an adopter's copy, the replay, default, retry and body cases print one
`SKIP fold replay — ... UNEXERCISED here` line, and the synthetic cases still run against a small
spec and records the plant writes from constants. The plant prints `build-records: PASS fold` with
its case count, or one `FAIL fold · <why>` line per failure and exit 1.

`tools/memory-tree/check-memory-hygiene.test.sh` gains one call beside the other factory plants,
`out=$("$_PY" "$HERE/build_records.py" --fixture --plant fold 2>&1)`, and one
`hit 'build-records: PASS fold'`; its `FLOOR_ASSERTIONS` rises by that one hit. §8 F1 records why
that file is in this unit's write set.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `fold` | `build_records.py` verb, and a `PLANTS` member | none |
| `write_spec_fold` | python function | the lexicon's `py.function` cell, `write` verb (checked with `--suggest`, OK) |
| `derive_fold_line` | python function, the entry composer and wrapper | the lexicon's `py.function` cell, `derive` verb (OK) |
| `read_fold_spec` | python function, the spec finder of step 4 | the lexicon's `py.function` cell, `read` verb (OK) |
| `check_fold_plant` | python function, the plant | the lexicon's `py.function` cell, `check` verb (OK) |
| `FOLD_WIDTH`, `FOLD_CLAUSE`, `FOLD_KEY` | module constants; `FOLD_KEY` is `the spec writer folds it` | none |
| `--says` | flag of `fold` | none |

### Files touched (estimate)

- `tools/memory-tree/build_records.py`
- `tools/memory-tree/check-memory-hygiene.test.sh`
- `tools/memory-tree/README.md`
- `help/deviation-close.md`

### Alternatives rejected

- **Copy the record's `After` into the entry.** It is deterministic, but it does not reproduce
  `103e3e831`, whose entry paraphrases the `After`, and deviation 15's `After` carries a byte figure
  with no pin, which the pinned-facts arm reds.
- **Read the date from the clock, or take `--date`.** The clock breaks D1's replay on any later day.
  A flag is a second input for a value every record already carries in its name.
- **Admit by `Risk` alone.** Deviation 1 is editorial and its fold rewrote §4; the probe above.
- **Write each record's `After` into the sections it names.** That is the section rewrite the brief
  keeps with the spec writer, and D2 forbids the verb.
- **A new script beside the factory.** The factory already owns the deviation kind's name grammar and
  its fixture route, and its plants already run under the memory hygiene self-test.

## 5. Production-readiness checklist

- **security** — The verb writes one file, the spec the record's own build folder holds, found by the
  id predicate the index generator uses. It reads no network and runs no subprocess. A `--says` with
  a line break is refused, so no caller can forge a second entry or a heading.
- **perf / scale** — One read per record, one walk of one build's `spec/` folder and one write. The
  plant builds one scratch repository and a handful of commits.
- **error / empty / loading states** — Every refusal of S3 and S4 names what it read and writes
  nothing. A record with no section tail takes the Revision log's own number as its scope.
- **observability** — One stdout line per outcome, each opening `build-records: fold · `, and the
  exit code of the table in §4.
- **risks** — The admitted population is narrow by design: one of dFreeFlow's fifteen records
  (PINNED, 2026-12-14, the probe in §4) is foldable by the verb. A `spec-revised` record whose
  `After` the spec does not yet carry would be folded as if it did; the verb does not check that, and
  says so in its docstring. A Revision log whose last entry is not the highest rev still takes the
  new entry last, which the hygiene gate's header-rev check reads as before.
- **testing** — The plant's cases in §4, wired into the memory hygiene self-test as a New arm, seen
  red on main by a direct run, where `fold` is no plant choice.
- **migration** — None. No record, spec or conf key changes shape. The memory-tree kit version is
  minted at landing by the lander, as for every kit edit.
- **user docs** — `help/deviation-close.md` gains `## The fold verb`; the memory-tree README gains its
  `build_records.py` row (S7).

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/build_records.py --fixture --plant fold` runs in this
  repository, it prints `build-records: PASS fold`, and its replay case reports the committed spec
  equal to blob `c6984824` outside the `gen:spec-records` region.
  Red when: the entry is wrapped at another width, lands after another line, or the header's date is
  read from the clock.
  fixture: the blobs `daea43fe` and `e8247a81` are in this repository's history at BASE.
- **AC2** — When the same plant runs its spec-writer case, `fold` exits 1 printing
  `the spec writer folds it` and the record's path, for a `spec-to-code` record and for a
  `spec-revised` loosening one, and `cmp` finds the spec unchanged. Its body case finds no changed
  line in the replay's diff outside the header and the appended entry.
  Red when: the predicate admits a `spec-to-code` record, or the verb writes before it routes.
- **AC3** — When the same plant runs its rev, two-units, not-deviation and says cases, each `fold`
  call exits 2 with a `refused` line naming the record or the spec, and writes nothing.
  Red when: a refusal exits 0 or 1, or leaves the spec changed.
- **AC4** — When the plant's retry case runs `fold` over the replay's folded spec, it exits 3 with
  one `already folded` line, and the spec's bytes are those the replay committed.
  Red when: a retry appends a second entry naming the same stem.
- **AC5** — When the plant's default case runs `fold` with no `--says`, the appended entry reads
  `fold: the spec already carries each record's After, per 2026-12-14-build-TOOL-dFreeFlow-3-deviation-15; no design change.`,
  wrapped as S5 states.
  Red when: the default clause copies the record's `After`.
- **AC6** — When `grep` reads the three docs, `tools/memory-tree/build_records.py`'s docstring holds
  `THE SPEC FOLD`, `tools/memory-tree/README.md` holds a `build_records.py` row naming `fold`, and
  `help/deviation-close.md` holds `## The fold verb` naming `build_records.py fold`,
  `the spec writer folds it` and the four exits.
  Red when: a doc is missing the verb.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `memory-hygiene self-test` · `policy fixtures` · `docs`

New arm: `tools/memory-tree/check-memory-hygiene.test.sh` · covers AC1 AC2 AC3 AC4 AC5 · the plant `fold` run by `build_records.py --fixture`; red on main, where `fold` is no plant choice, then with `FOLD_WIDTH` set to 100 · `FLOOR_ASSERTIONS`, by the one hit added

The memory hygiene self-test is slow and runs only on the owner's typed opt-in; its new arm is seen
red by the direct run of the plant on main. The close runs the merge bar once, after every unit is
terminal.

## 8. Open questions

- **F1** — Where does the `fold` plant run? The build README's rules list five files and their kits'
  READMEs, `help/` pages and the build folder, and the one suite that runs the factory's plants,
  `tools/memory-tree/check-memory-hygiene.test.sh`, is none of them.
  (a) Add one call and one `hit` beside the six factory plants that suite runs, under the
  `memory-hygiene self-test` leg. No sibling session owns the file, so the owner's exclusivity rule
  holds; the README rule is read as that rule.
  (b) Ship the plant unwired, run only by the main loop's direct check at the close. No leg would
  ever run it again, so a later edit that breaks the fold reds nothing.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-14, delegated): (a), the plant runs under the memory hygiene self-test.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the shared spec brief
  `2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief`, its unit 1, grounded at `dccec423`.
- rev-2 · 2026-12-14 · §4 · fold: step 6 matches a stem only where no digit precedes or follows it,
  so deviation-1 is not read as named inside deviation-15, per
  2026-12-14-build-TOOL-dQuickFold-1-deviation-1; no design change.

## 10. Reuse audit

The seam extended is `tools/memory-tree/build_records.py#main`, the record factory's verb table: the
verb sits beside `read` and reads records through `tools/memory-tree/deviation_join.py#read_record`
and its `ADDRESS_REV`. The spec is found by `tools/memory-tree/tree_lib.py#parse_spec_h1` and its
header read by `tree_lib.HDR_RE`, the grammar the generator and the join share. The write is
`tools/memory-tree/legacy_ledger.py#_write_atomic`, and the plant follows the factory's
`--fixture --plant` route. `reuse_lookup.py "fold a deviation record into its spec with a rev bump
and a revision log line"` ranked `write_record`, `read_records`, `read_record` and `parse_spec_h1`
of this kit, and no function that bumps a spec's rev or appends a revision entry; a `grep` for one
over `tools/` found only the hygiene suite's fixture writer `write_rev_spec`. The recall query's
top hits were the spec writer's `FOLD:` paragraph in dFreeFlow's handoffs, `TOOL-dUnstalledConvoy-14`,
whose batch fold anchored its entry on the wrong line and which S5's insertion rule answers, and
`TOOL-dFoldedAudit-11`, the join of a fold to its header rev.

Recall terms used: fold deviation record spec rev bump section 9 revision log spec writer FOLD Departs After
