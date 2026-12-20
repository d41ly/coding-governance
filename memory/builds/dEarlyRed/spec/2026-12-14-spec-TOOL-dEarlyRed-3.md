# TOOL-dEarlyRed-3 — kit suites swept for literal counts of tree facts, each derived or filed, and the class left-shifted as a gotcha

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base 0ce348c9 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyRed-3-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyRed-3-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyRed-3-deviation-15.md](../build/2026-12-14-build-TOOL-dEarlyRed-3-deviation-15.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-3-deviation-16.md](../build/2026-12-14-build-TOOL-dEarlyRed-3-deviation-16.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-3-literal-sweep.md](../build/2026-12-14-build-TOOL-dEarlyRed-3-literal-sweep.md) | research | — |
| [2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md](../build/2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md](../build/2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 |
| [2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 |
| [2026-12-19-prompt-TOOL-dEarlyRed-1-fold.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-1-fold.md) | research | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-4 |
| [2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1.md) | diff-review | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 |
| [2026-12-14-review-TOOL-dEarlyRed-8-landing-diff-review-round2.md](../reviews/2026-12-14-review-TOOL-dEarlyRed-8-landing-diff-review-round2.md) | diff-review | TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 |

<!-- /gen:spec-records -->

## 1. Goal

A suite that asserts a typed count of something the shipped tree holds, such as roles, tags, legs,
files or rows, reds the day the tree grows by one, whatever the change was. Arm 31's `ac6b` of the
roles suite is the measured case. This unit sweeps every kit suite for the class, derives each count
from its source in the suites no sibling session owns, files an ask for each one a sibling owns, and
records the class where the next author of a suite is handed it.

## 2. Scope (IN)

- **S1** — The sweep: predicate P of §4 run over the population of §4 at the unit's base, every hit
  classified by §4's rule, and the result written as the record
  `memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-literal-sweep.md`, its
  `**Serves:**` line `research TOOL-dEarlyRed-3`. It holds P verbatim, the population and hit counts,
  and one row per class member: suite, line, the literal, its source, and its disposition `fixed` or
  `ask <id>`. Observed by AC1 and AC2.
- **S2** — Each member in a suite no sibling owns is rewritten to derive its count at run time from
  the source it counts, read by the suite itself and never through the code under test, and asserts
  the derived count is above zero. Arm 31's `ac6b` is unit 2's and is listed, not edited, here.
  Observed by AC3.
- **S3** — Each member in a suite a sibling owns becomes one ask in
  `memory/builds/dEarlyRed/BACKLOG.md`, filed through `gov_record.py new ask`, naming the suite, the
  line and the source to derive from. Observed by AC2.
- **S4** — The class is left-shifted as `memory/gotchas/a-suite-types-a-count-the-tree-grows.md`,
  `kind: class`, in the catalogue's five sections, its body naming each member suite's path so the
  derived anchors select it, and `memory/gotchas/INDEX.md` re-rendered by `gotchas.py --write`.
  Observed by AC4.

## 3. Non-goals (OUT)

- No gate. §4 "The gate decision" says why; the class is a gotcha.
- No change to a count the suite's own fixture plants: that literal is the fixture's fact, not the
  tree's.
- No `--selftest` mode embedded in a module that is not a suite file: those are outside the
  population, and the as-built render's own counts are unit 6's.
- No edit of a sibling-owned suite, of `tools/roles/adopt-roles.test.sh`'s arm 31, or of any arm
  this build's other units add or move.
- No floor change: a rewritten assertion is still one assertion.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

- **consumes-from** `TOOL-dEarlyRed-2` — arm 31's tag count, derived there; this unit's sweep lists
  it as fixed by that unit, and without it the list holds one member still red.

## 4. Design

### The population

Every tracked `*.test.sh` and every tracked `*selftest.py`, at the commit the pass starts from:
`git ls-files '*.test.sh' '*selftest.py'`. At `0ce348c9` that is 72 suite files and 9 selftest
modules, PINNED; the record states the figures its own run measured.

### Predicate P

A line of a population file, outside a `#` comment line, matching

```text
['"*][^'"]{0,40}\b[0-9]+ (unit tag|role|leg|file|row|tag|kit|workflow|entry|entries|record|spec|key|unit|harness|page|carrier|stage)(s|\(s\))?\b
```

and not carrying `FLOOR`. It is recall-biased: a quoted number beside a noun of the tree's kinds.
Run at `0ce348c9` over the `*.test.sh` files alone it prints 160 lines in 21 suites, PINNED, by
python `re` and by `git grep -E` alike; the largest share sits in `tools/run-gates/run-gates.test.sh`,
counting legs of fixture manifests. The sweep record states its own run's figures at the pass's
commit, over the whole population: 222 hits in 29 files, PINNED.

### The classification rule

A hit is a CLASS MEMBER when the population its number counts is read at run time from a tracked
file of the repository the suite ships in: the kit's own catalogue, role files, leg manifest, a
ledger, or the repository itself, read in place or copied into a fixture. It is NOT a member when the
arm builds that population itself, a fixture manifest of three legs typed in the arm, say. A hit the
rule cannot place from the arm's own text is listed as `undecided`, with the reason, and is filed as
an ask rather than edited.

At writing, reading the lines P's run printed, one member is confirmed: arm 31's `ac6b`
(`tools/roles/adopt-roles.test.sh@4fe02356:1731`), unit 2's. The spec read looked at each hit's
line and not its arm, so no other hit was placed; the pass reads each arm whole.

### Sibling ownership

A suite is sibling-owned when it sits under a directory the build README's rules never edit
(`skills/session-kickoff/`, `tools/drift-audit/`, `tools/lexicon/`), or when its file name stem
names a never-edited file: `tools/hooks/scratch-guard.test.sh` for `scratch-guard.js`, and
`.githooks/pre-commit.test.sh` for the pre-commit hook. Two more suites are sibling-owned because the
build README cedes them to the spec-writer session (`memory/builds/dEarlyRed/README.md@cfd99f58:47`):
`tools/workflows/unattended-build.test.sh` and `tools/memory-tree/check-memory-hygiene.test.sh`.
Neither holds a member, so no edit and no ask follows. Every other suite is this build's to edit.

### The derivation

A member's literal becomes a count the arm computes from the same file the code under test reads,
by its own reader: `tomllib` or `json` for a catalogue or manifest, a line count for a ledger, a
`git ls-files` count for a tree population. It never imports or calls the checker it asserts, so
the guard shares no state with what it guards. The arm also asserts the count is above zero, so an
empty source reds instead of agreeing at zero.

### The gate decision

A gate needs a predicate that separates members from fixture-planted counts. P cannot: of the
lines it found at writing, nearly all count populations their own arm built. The rule above reads
where an arm's population comes from, which is data flow across an arm's lines, not a line
predicate. A gate on P would red hundreds of correct literals or be waived into silence. So the
class is a gotcha, selected for a reviewer by `gotchas.py --for-diff` on any diff touching a member
suite, and named in the Tier-2 checklist, the charter's `[left-shift]` route for a class that
cannot be gated.

### Files touched (estimate)

- `memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-3-literal-sweep.md` (new)
- `memory/builds/dEarlyRed/BACKLOG.md`, where an ask is filed
- `memory/gotchas/a-suite-types-a-count-the-tree-grows.md` (new)
- `memory/gotchas/INDEX.md`
- each member suite the sweep names and no sibling owns, listed in the record

### Alternatives rejected

- A gate leg over P. §4 "The gate decision".
- Deriving a member through the checker's own output. A guard that reads what it guards passes
  whatever the checker counts.
- Fixing a sibling-owned suite here. The build README's rules forbid it; the ask carries it.

## 5. Production-readiness checklist

- security — no new write path or surface: suite assertions and memory records.
- perf / scale — a derived count reads one file the arm already copies or reads.
- error / empty / loading states — every derived count asserts it is above zero; an undecided hit
  is an ask, never an edit.
- observability — the sweep record lists every member with its disposition.
- risks — a rewritten assertion that reads the wrong source passes against it. AC3 holds each
  rewritten arm to the file its subject reads.
- testing — each rewritten arm is observed red at BASE and green at the close, the `New arm:` line.
- migration — none.
- user docs — none: suites and records only.

## 6. Acceptance criteria

`R` is the sweep record named in S1.

- **AC1** — When P runs again over `git ls-files '*.test.sh' '*selftest.py'` at the commit `R`
  names, its hit count equals the count `R` states, and every hit is a row of `R` or is covered by
  `R`'s stated count of non-members.
  Red when: the record lists a subset the predicate does not reproduce.
  figure: the counts are DERIVED by re-running P at the commit the record names.
- **AC2** — When `python tools/memory-tree/gen_build_index.py --asks --build dEarlyRed --all` runs,
  every id a member row of `R` disposes `ask <id>` is printed, and every member row in a
  sibling-owned suite is disposed `ask`.
  Red when: a sibling-owned member is edited, or is left with no ask.
- **AC3** — When `git diff 0ce348c9 -- <each suite R marks fixed>` runs, each member's literal is
  gone and its replacement reads the source `R` names, asserting a count above zero; and
  `git grep -n 'tomllib\|json.load\|ls-files' --` over those suites prints a line in each
  rewritten arm.
  Red when: a member keeps its literal, or derives through the code under test.
- **AC4** — When `python tools/memory-tree/gotchas.py --for-paths` runs over each member suite `R`
  lists, its checklist names `a-suite-types-a-count-the-tree-grows`, and over the roles kit's suite
  path it names it too.
  Red when: the class is written but its anchors select no member suite, so no reviewer is handed it.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `record-kinds` · `writing practice (records and units)` · `recall floor` · `recall floor arms`

Each rewritten suite is a held self-test the close runs directly, as the brief's gates say, the slow
ones only on the owner's typed opt-in. Their legs are named in `R` per suite, since the member list
is the sweep's output.

New arm: each suite R marks fixed · covers AC3 · the member's arm seen red at BASE by its literal against the grown tree, green at the unit's commit · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the shared spec brief
  `2026-12-14-prompt-TOOL-dEarlyRed-1-spec-brief`, unit 3, grounded at `0ce348c9`.
- rev-2 · 2026-12-19 · §4 · folds two deviation records:
  `2026-12-14-build-TOOL-dEarlyRed-3-deviation-15` (§4 "Predicate P": the figure P prints at the
  base, and the sweep's own) and `2026-12-14-build-TOOL-dEarlyRed-3-deviation-16` (§4 "Sibling
  ownership": the two suites ceded to the spec-writer session). No criterion moves.

## 10. Reuse audit

The seams: `tools/memory-tree/gotchas.py`, the class catalogue and its derived-anchor checklist;
`tools/memory-tree/gov_record.py`, the ask door; and the census-record shape of dFreeFlow's drag
census, `2026-12-14-build-TOOL-dFreeFlow-1-drag-census`, for a measured list with its predicate kept
beside it. `python tools/codebase-map/reuse_lookup.py "a suite asserts a literal count of tree
facts"` ranked generic `tree`, `counts`, `remove_tree` and `fact` names, none a count-deriving
helper a suite could share; no existing seam fits a suite-side derivation, which is why each arm
derives with its own reader. The brief offered a gate or a gotcha; P's measured hit mix decides it.
Recall terms used: literal count tree fact kit suite derive catalogue fixture assertion gotcha class
left-shift.
