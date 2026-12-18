# TOOL-dLinkedLibrary-117 — the ci-census plant's cases read in process over one adopter, and the adopt program row from one reading

**Status:** CLOSED · rev-1 · 2026-12-14 · node a · Tier-2 · base 6e6e5f18 · streams tooling · order 4 · ratified 2026-12-14

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dLinkedLibrary-117-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-117-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-117-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-117-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-117-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-117-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-117-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-117-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-117-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-117-spec-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The `adopt program selftest` leg is projected above its ceiling, because each case of the `ci-census` plant
builds its own scratch adopter and runs one `adopt census` through the record door. This unit reads those
cases in process over one adopter, keeping each case's assertion, so the leg fits its ceiling with
headroom. It then re-declares the leg's budget row from one reading of every plant.

## 2. Scope (IN)

- **S1** — The case loop of `tools/memory-tree/adopt_program.py#check_ci_census_plant` stops building a
  scratch adopter and running `adopt census` per case. It builds one seed-only adopter, and gives each
  case one commit over it, read by `tools/memory-tree/adopt_program.py#scan_practices` in process, then
  resets to the seed. Each case keeps its label and its equality between the rows read and the rows
  wanted. The plant's first `adopt census` over `FX_CI_TREE` and its in-process reads are unchanged.
  Observed by AC1 and AC2.
- **S2** — The plant's docstring, and the comments above the six case constants, describe the new shape.
  The docstring gains a "NOT CHECKED" sentence naming what the cases no longer run. The module gains no
  module-level definition. Observed by AC3.
- **S3** — After S1, the pass reads each of the nine plants once, one at a time, by direct
  `--fixture --plant` under `python3`. It rewrites the `adopt program selftest` row of
  `tools/run-gates/selftest-budgets.txt` whole, as one ESTIMATE naming each plant's seconds, the
  interpreter and its version, the node, the date and the base. The budget is the sum x 1.5, rounded up
  and floored at 60, by the file's header rule. The row replaces the TOOL-dLinkedLibrary-47 reading and
  the proxies of TOOL-dLinkedLibrary-71 and TOOL-dLinkedLibrary-72. Observed by AC4 and AC5.
- **S4** — The class record `memory/gotchas/budget-row-not-remeasured-after-added-arms.md` gains this
  instance under "Where it bit", the in-process remedy under "The fix", and one sentence under its check
  section: the `plants=` token counts plants, not the cases inside one. `memory/gotchas/INDEX.md` is
  re-rendered by `gotchas.py --write`. Observed by AC6.

## 3. Non-goals (OUT)

- No change to `tools/gate-legs.json`. The leg's ceiling is the owner's to move
  (TOOL-dLinkedLibrary-116 section 8 F6, option (b), veto 2), and this unit needs no move.
- No change to the record door, `tools/memory-tree/build_records.py#write_new_record`, its authority
  read or its cause resolution, though section 4 shows they carry most of a tree's cost (section 8 F1).
- No change to any other plant, to the plant set `tools/memory-tree/adopt_program.py#PLANTS`, or to the
  case constants' contents. No case is added, dropped or merged.
- No stale-row arm and no case-count token in `tools/run-gates/run-selftests.sh` (section 8 F2).
- No re-reading of any other budget row.
- No `help/` page: the change is to a self-test fixture and a budget declaration, and no user-facing
  surface moves.

### Edges

- **consumes-from** external — `tools/memory-tree/adopt_program.py#scan_practices`, the census's one
  reading of a tree, as it stands at the base. S1 calls it unchanged, and without it the cases read nothing.
- **hands-off** external — the main loop's close of this build. Its bar runs the `adopt program selftest`
  leg whole, which this unit never does, and the reading of S3 is what that run is priced against.

## 4. Design

### Where a tree's cost goes

The probe built one tree as the plant does, the first case of `FX_CI_DEFAULT_LINES`, and profiled one
`adopt_program.py census` over it. It ran on node a, 2026-12-14, under `python` 3.12.10, over
`e6534da85`, whose `tools/` tree equals the base's (DERIVED, `git diff --stat 6e6e5f183 e6534da85 -- tools/`
prints nothing). The case writes 2 census records (PINNED, the probe's output).

| Part of one tree | Seconds | How it was read |
|---|---|---|
| `write_fixture`, the scratch adopter | 1.24 | PINNED, the probe, timed in process |
| the whole `census` process | 17.5 | PINNED, the probe, `cProfile` |
| `read_mint_authority`, both records | 9.0 | PINNED, the same profile |
| of which `read_lease_class`'s `run_sourced` | 7.9 | PINNED, the same profile |
| `check_cause_target`, both records | 5.8 | PINNED, the same profile |
| of which the `corpus_ids` walk of `read_defined_ids` | 4.3 | PINNED, the same profile |
| `scan_practices` alone, in process | 0.41 | PINNED, the probe, timed in process |

The 44 s a tree that TOOL-dLinkedLibrary-116's fifth builder read under `python3` 3.15 (PINNED, its
return) is this shape, about 2.3 times slower (DERIVED, 44 / (17.5 + 1.24)). The probe did not time the
`core.py` interpreter that wraps the census in the plant.

Nearly all of it is fixed per tree and per record. Each record pays the door's authority, which sources
`tools/unattended/unattended.sh` and runs `--lease status`, whose `read_claims` fetches the claim and
lease refs from the scratch remote. Each record also pays the cause's resolution, a walk of the corpus's
defined ids. Each tree pays a fresh adopter, a push, a clone and two interpreters. None of it varies with
the case. What a case varies is `tools/memory-tree/adopt_program.py#read_ci_jobs`'s rows, which
`scan_practices` returns in under half a second (PINNED, the table above).

### The cut

`check_ci_census_plant` keeps everything above its case loop: the first `adopt census` over `FX_CI_TREE`
through `core.py`, its record read-back, and the in-process reads of `FX_CI_DEFAULT`, `FX_CI_INCLUDE`,
`FX_CI_AZURE_TEMPLATES` and `FX_CI_GITLAB_DEFAULTS`. It keeps the `trees` map built from the six case
constants as it is. The loop over `trees` becomes:

1. Once, before the loop: `b = write_fixture(top / "cases", {})`, a seed-only adopter, which is what every
   per-case tree held before its one file. Its `HEAD` is read as `seed`.
2. For each case `(path, text, states)`: write `text.encode("utf-8")` at `b / path`, its parent folders
   made, as `tools/memory-tree/adopt_program.py#write_fixture` writes a file. Then `run_fixture_git(b, "add", "--", path)`,
   `run_fixture_git(b, "commit", "-qm", case)`, and the new `HEAD` read as `sha`.
3. `said = {p["practice"]: p["state"] for p in scan_practices(b, sha)}`, then
   `check(case, said == {f"{path}#{job}": s for job, s in states.items()}, str(said))`.
4. `run_fixture_git(b, "reset", "-q", "--hard", seed)`, so the next case's commit holds the seed and its
   own file alone. No push: nothing reads the remote after the seed.

`scan_practices` is the function `tools/memory-tree/adopt_program.py#run_census` takes every row from,
and each record's `State` is its `state`, verbatim. So `said` holds the rows a census at `sha` would hand
the door.

What the case no longer runs is the door and the census's exit. Two facts keep the assertion whole
without them. Every want is one line, opens no `**<Word>:**` and reads back unchanged through
`tools/memory-tree/build_records.py#FIELD` (DERIVED, 89 of 89 wants at `e6534da85`, in process). So a
`said` state equal to its want is one the door admits and reads back as written. And every case wants at
least one row (DERIVED, the minimum is 1 over the 51 cases at `e6534da85`). So a scan of the seed commit,
or of another case's commit, misses rather than passing on an empty compare.

The docstring's sentences that say "a scratch tree of its own", and the six constants' comments that say
it, say instead "a commit of its own over one scratch adopter, read by `scan_practices` in process". The
docstring gains: NOT CHECKED, the 51 cases run neither `adopt census`, its exit, the record door, its
authority nor its mint; the plant's first census over `FX_CI_TREE` and the `census` plant observe those.
The loop is written inline, so the module gains no definition and
`memory/map/generated/symbols.json` does not move.

### The projection

The commit, scan and reset of one case took 0.91 s on node a under `python` 3.12.10 (PINNED, the probe,
the mean of five cycles over the scratch adopter). The 51 cases (DERIVED, the six constants' keys at
`e6534da85`) then cost about 46 s there (DERIVED, 51 x 0.91). At the builder's ratio of 2.3 that is about
107 s under `python3` (DERIVED). The plant's setup was about 200 s (PINNED, TOOL-dLinkedLibrary-116's
fifth builder), so the plant projects to about 310 s (DERIVED, 200 + 107). The other eight plants read
311.7 s (PINNED, the same builder over `e8319f496`). The leg projects to about 620 s (DERIVED), its budget
to about 930 s (DERIVED, x 1.5), against the ceiling of 1672 s (PINNED, `tools/gate-legs.json`). That is
the headroom this unit claims: the budget the reading derives stays at or under the ceiling. S3's reading
replaces the projection.

### The reading

After S1 is committed, the pass runs each plant once, in `PLANTS` order, one at a time:

```bash
python3 --version
time python3 tools/memory-tree/adopt_program.py --fixture --plant <plant>
```

Each run is one command under the pass's bound of 600000 ms (PINNED, the brief's R2). Each must end
`held`. The pass takes the wall seconds `time` prints, to one decimal.

The row is rewritten whole, its four tab-separated fields being the name, the budget, an empty argv and
the note. The note reads, with the values filled:

```text
ESTIMATE, not a --selftest reading: the pass that re-declared the leg may not run it. Its nine plants run one at a time by direct --fixture --plant under python3 <version> on node <tag> <date> over base <sha9>: census <s> s, practices <s> s, split <s> s, floor <s> s, decline <s> s, trailers <s> s, reconstruct <s> s, origin <s> s, ci-census <s> s; r <sum> s, x1.5 is <product>, rounded up, above the 60 s floor. TOOL-dLinkedLibrary-117; it replaces the TOOL-dLinkedLibrary-47 reading and the proxies of TOOL-dLinkedLibrary-71 and TOOL-dLinkedLibrary-72.
```

The budget is `ceil(sum x 1.5)`, or 60 where that is less. `<sha9>` is the commit the plants ran over.

Where a plant's run is cut by the bound, or a plant ends `MISSED`, or the budget comes out above
1672 s (PINNED, `tools/gate-legs.json`), the pass writes no row. It hands back to the main loop with the readings
it took, and the ceiling question goes to the owner as `handoff.py owner-question --kind fork`
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`).

### The class

`memory/gotchas/budget-row-not-remeasured-after-added-arms.md` stays a checklist class (section 8 F2).
The one gated shape of it is `tools/run-gates/run-selftests.sh#check_plant_tokens`, whose `plants=` token
counts a loop-kit module's plants. That token would not have seen this instance: `PLANTS` held the same
nine plants at `b0836ca38` and at `e8319f496` (DERIVED, `git show <sha>:tools/memory-tree/adopt_program.py`),
while units 86 to 102 grew the cases inside one of them (DERIVED, the brief's `git log` range).

What S1 changes is the growth rate rather than the check. After the cut a new CI case costs about one
second (PINNED, the projection's per-case probe) instead of a scratch adopter and a door run per record.
S4 writes the instance, the remedy and the token's blind spot into the class record, which
`gotchas.py --for-paths` selects for a diff touching the budgets file.

### Inventory

No identifier is minted: no plant, no function, no constant, no budget row name. The plant names and
case labels printed are unchanged.

### Migration

N/A for data: no tracked data and no record moves. Reverting the pass's commits restores the per-case
trees, the old row and the class record as they were.

### Rollout

One pass, after TOOL-dLinkedLibrary-116 (`order 4` against its `order 3`). S1, S2 and S4 land in the
pass's first commit, and S3's row in a second commit over it, so the row's base names the cut it measured.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1, S2
- `tools/run-gates/selftest-budgets.txt`: S3, the `adopt program selftest` row alone
- `memory/gotchas/budget-row-not-remeasured-after-added-arms.md`: S4
- `memory/gotchas/INDEX.md`: S4, re-rendered by `gotchas.py --write`; it moves only where the record's
  derived anchors move

### Alternatives rejected

Section 8 F1 holds the cuts weighed, and F2 the class mechanisms.

## 5. Production-readiness checklist

- security — N/A: the change is to a self-test's scratch fixture and a cost declaration. No write path,
  input or grant moves.
- perf / scale — the subject of the unit: the plant projects from about 40 minutes to about
  310 s on node a (DERIVED, section 4, "The projection"), and each later case adds about one second (PINNED, the probe).
- error / empty / loading states — a fixture git command that fails raises, and `run_fixture` already
  reports that as `not built`, exit 2. An empty scan misses, since every want names a row (section 4).
- observability — each case still prints its own `held` or `MISSED` line under its unchanged label.
- risks — The 51 cases no longer observe the door per case. The two facts of section 4, "The cut", are
  what keep each assertion whole, and the docstring's NOT CHECKED sentence names the rest. The reading may
  land above the projection on a busy node; the hand-back rule of section 4, "The reading", holds it.
- testing — the plant itself: AC1 green and AC2's staged red, each by one direct `--fixture --plant`.
- migration — N/A: no data moves (section 4, "Migration").
- user docs — N/A: no user-facing surface moves (section 3).

## 6. Acceptance criteria

- **AC1** — When `python3 tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs after S1,
  it exits 0 and its last line is `adopt: fixture · ci-census · held`. Each of the 51 tree-case labels
  prints exactly one `adopt: fixture · ci-census · <case> · held` line.
  Red when: a case is skipped, scanned at the seed or at another case's commit, or reads a `State` other
  than its want.
  cost: one plant run, about 310 s on node a (DERIVED, section 4, "The projection").
  figure: the 51 is DERIVED at observation from the six constants' keys, as `check_ci_census_plant`
  builds `trees`.
- **AC2** — When the one want of the case `TOOL-dLinkedLibrary-102 AC3 only` of `FX_CI_BREAK_TREES` is
  changed in the worktree and the AC1 command runs, it exits 1. It prints that case `MISSED` and every
  other tree case `held`, and the change is reverted after the run.
  Red when: the loop compares nothing or ignores the want, so the changed case still prints `held`.
  cost: one plant run, as AC1.
- **AC3** — When `git grep -n "scratch tree of its own" -- tools/memory-tree/adopt_program.py` runs after
  S2, it prints nothing, and `git grep -n "NOT CHECKED" -- tools/memory-tree/adopt_program.py` prints the
  plant docstring's line. `git diff <base> -- memory/map/generated/symbols.json` prints nothing.
  Red when: a comment still describes a scratch tree per case, or the loop added a definition.
- **AC4** — When the `adopt program selftest` row of `tools/run-gates/selftest-budgets.txt` is read after
  S3, its note names all nine plants with their seconds, `python3` with its version, the node, the date
  and the base. A probe re-sums the nine seconds, and the budget column equals `ceil(sum x 1.5)` floored
  at 60. The budget is at most 1672 (PINNED, `tools/gate-legs.json`).
  Red when: the row keeps any text of the TOOL-dLinkedLibrary-47 reading or the TOOL-dLinkedLibrary-71 or
  TOOL-dLinkedLibrary-72 proxies, or its budget is not the stated arithmetic.
  figure: each plant's seconds is PINNED at the pass's reading, and the budget is DERIVED from them.
- **AC5** — When `git diff --stat <base> -- tools/gate-legs.json` runs at the pass's head, it prints
  nothing.
  Red when: the pass moved the leg's ceiling or any other manifest row.
- **AC6** — When `python tools/memory-tree/gotchas.py --check` runs after S4, it exits 0, and
  `git grep -n "TOOL-dLinkedLibrary-117" -- memory/gotchas/budget-row-not-remeasured-after-added-arms.md`
  prints the instance and the remedy lines.
  Red when: the record fails checks 17 to 19, or `memory/gotchas/INDEX.md` is stale against it.

## 7. Gates

`adopt program selftest` · `every held leg is budgeted, every budget row resolves` · `gotchas selftest` · `recall floor` · `recall floor arms` · `memory hygiene` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

The main loop runs these at the close. This unit adds no gate arm: its observations are the plant's own
direct runs in AC1 and AC2.

## 8. Open questions

- **F1 — How is the `ci-census` plant's wall clock cut?** Options:
  (a) section 4, "The cut": one seed-only adopter, a commit per case, `scan_practices` in process. It keeps
  each case's equality, and section 4's two facts carry the door's admission. It projects the leg to about
  620 s (DERIVED, section 4), under the ceiling with its budget;
  (b) read the door's authority and the corpus's defined ids once per `adopt census` rather than once per
  record, in `tools/memory-tree/build_records.py#write_new_record`. Each tree still pays a fresh adopter,
  two interpreters, one lease read and one id walk, about 11 s on node a under `python` 3.12 (DERIVED,
  section 4's table less one record's authority and cause). At the 2.3 ratio over 51 trees that is about
  1290 s (DERIVED), and with the setup and the other eight plants the leg passes the 1672 s ceiling
  (PINNED, `tools/gate-legs.json`). It also changes every record write for a fixture's sake. It fails R1's
  goal (veto 1);
  (c) plant several cases in one tree at distinct paths. `tools/memory-tree/adopt_program.py#CI_WORKFLOWS`
  admits one `.gitlab-ci.yml` and one `azure-pipelines.yml` per tree, and most cases are whole files at
  those two paths, so it reaches only the GitHub-path cases and cannot fit the ceiling (veto 1);
  (d) move the cases behind a leg of their own, the class record's remedy. The cost moves rather than
  falls, and the new leg's ceiling is a declared ceiling the mandate may not set
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, veto 2).
  (a) is the one survivor.
  RESOLVED (agent, 2026-12-14, delegated): (a).
  options: (a) one adopter, a commit per case, read in process · pick: (a) one adopter, a commit per case, read in process · admitted-by: principle.p18
  widens: none · relaxes: none
- **F2 — Does a mechanism stop a plant's cost growing past its leg's ceiling unseen?** Options:
  (a) no new mechanism; the class stays the checklist class
  `budget-row-not-remeasured-after-added-arms`, S4 records this instance, its remedy and the `plants=`
  token's blind spot, and S1 cuts this plant's per-case cost to about a second (PINNED, section 4);
  (b) a case-count token on the `adopt program selftest` row, beside `plants=`. A "case" has no common
  declaration across the suites, so it grades one row: an instance, which the charter's `[class]` rule
  refuses (veto 1);
  (c) the stale-row arm. TOOL-dLinkedLibrary-116 section 8 F2 ruled it out on its candidate predicate, 16
  rows red outside any one unit's write set and 124 graded for nothing (PINNED, that probe at `0305f1b7e`),
  an empty population read as coverage (veto 1).
  (a) is the one survivor.
  RESOLVED (agent, 2026-12-14, delegated): (a).
  options: (a) the checklist class, recorded with its remedy · pick: (a) the checklist class, recorded with its remedy · admitted-by: principle.p18
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft, from the spec brief
  2026-12-14-prompt-TOOL-dLinkedLibrary-117-spec-brief, items R1 to R3, on TOOL-dLinkedLibrary-116's rev-4
  pick F6, which moved that unit's S8 here. It carries the round 1 finding M3 (id 5) of the review record
  2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1. Written against `6e6e5f183`.

## 10. Reuse audit

No existing seam fits a case committed over a shared adopter and read back without a push:
`tools/memory-tree/adopt_program.py#write_fixture_files` pushes every commit, and S1's reset would make
that push non-fast-forward. So the four steps of section 4, "The cut", are written inline from
`run_fixture_git` calls. `python tools/codebase-map/house_index.py`, run at `e6534da85`, listed no
primitive that commits a fixture file and reads it back (PINNED, 2026-12-14). No reuse scout record of
dLinkedLibrary names unit 117, so this probe is the section's own. The seams extended are:

- `tools/memory-tree/adopt_program.py#check_ci_census_plant`, whose case loop is replaced in place;
- `tools/memory-tree/adopt_program.py#write_fixture`, called once for the seed-only adopter;
- `tools/memory-tree/adopt_program.py#run_fixture_git`, for each case's commit and reset;
- `tools/memory-tree/adopt_program.py#scan_practices`, the census's own reading of a tree, called unchanged;
- the budget row grammar of `tools/run-gates/selftest-budgets.txt`, rewritten by its header rule;
- the catalogue record `memory/gotchas/budget-row-not-remeasured-after-added-arms.md`.

`python tools/memory-tree/gotchas.py --for-paths` over the three authored paths selected
`budget-row-not-remeasured-after-added-arms`, which S4 extends, and `staged-break-substitutes-a-synthetic-value`,
which AC2 answers by changing a real case's want rather than a synthetic one (PINNED, 2026-12-14).
`gen_build_index.py --asks --path` over the two product paths listed no ask of this build.

The recall probe answered nothing: `python tools/memory-recall/query.py` outran a 220-second bound and
printed no line (PINNED, 2026-12-14), as it outran 400 seconds twice for TOOL-dLinkedLibrary-116.

Recall terms used: `--terms "plant scratch adopter fixture census in-process scan_practices budget row ceiling reading wall clock"`
