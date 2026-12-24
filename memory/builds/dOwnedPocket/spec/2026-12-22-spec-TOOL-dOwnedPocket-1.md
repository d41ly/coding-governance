# TOOL-dOwnedPocket-1 — the pocket arm reads a common-dir entry another local branch adds a row for as that branch's

**Status:** CLOSED · rev-2 · 2026-12-22 · node d · Tier-2 · base 70e4d30f · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-dOwnedPocket-1-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-dOwnedPocket-1-1-acceptance-ledger.md) | log | — |
| [2026-12-22-build-TOOL-dOwnedPocket-1-deviation-1.md](../build/2026-12-22-build-TOOL-dOwnedPocket-1-deviation-1.md) | deviation | — |
| [2026-12-22-build-TOOL-dOwnedPocket-1-deviation-2.md](../build/2026-12-22-build-TOOL-dOwnedPocket-1-deviation-2.md) | deviation | — |
| [2026-12-22-build-TOOL-dOwnedPocket-1-deviation-3.md](../build/2026-12-22-build-TOOL-dOwnedPocket-1-deviation-3.md) | deviation | — |
| [2026-12-22-build-TOOL-dOwnedPocket-1-disposition-1.md](../build/2026-12-22-build-TOOL-dOwnedPocket-1-disposition-1.md) | disposition | — |
| [2026-12-22-build-TOOL-dOwnedPocket-1-flake-1.md](../build/2026-12-22-build-TOOL-dOwnedPocket-1-flake-1.md) | flake | — |
| [2026-12-22-build-TOOL-dOwnedPocket-1-flake-2.md](../build/2026-12-22-build-TOOL-dOwnedPocket-1-flake-2.md) | flake | — |
| [2026-12-22-build-TOOL-dOwnedPocket-1-leg-tail-1.md](../build/2026-12-22-build-TOOL-dOwnedPocket-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-22-build-TOOL-dOwnedPocket-1-reuse-scout.md](../build/2026-12-22-build-TOOL-dOwnedPocket-1-reuse-scout.md) | research | — |
| [2026-12-22-build-TOOL-dOwnedPocket-1-runlog-b96f47dc.md](../build/2026-12-22-build-TOOL-dOwnedPocket-1-runlog-b96f47dc.md) | log | TOOL-dOwnedPocket-2 |
| [2026-12-22-prompt-TOOL-dOwnedPocket-1-1-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-1-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-1-2-orienter.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-2-orienter.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-1-3-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-3-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-1-4-reuse-scout.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-4-reuse-scout.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-1-5-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-5-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-1-6-spec-writer.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-6-spec-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-1-7-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-7-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-1-8-builder.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-8-builder.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-1-brief.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-brief.md) | research | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-1-fold-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-fold-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-1-fold-spec-writer.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-fold-spec-writer.md) | log | — |
| [2026-12-22-review-TOOL-dOwnedPocket-1-diff-review-round1.md](../reviews/2026-12-22-review-TOOL-dOwnedPocket-1-diff-review-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

Every worktree shares one git common dir, and `tools/memory-tree/record_kinds.py#check_pockets` grades
each of its entries against the registry of the branch the bar runs on alone. So a home one branch's
code writes reds every other branch whose registry lacks that row, as dLightToll's
`.git/annotations/` cache red dGradedGrowth's close on 2026-12-20. This unit reads an entry that a
local branch's committed registry newly declares as that branch's. It keeps redding an entry no
branch declares, which includes an undeclared home this branch's own code writes and the lingering
pocket of a deleted row.

## 2. Scope (IN)

- **S1** — The judging rule in `tools/memory-tree/record_kinds.py#check_pockets`. Section 4 gives
  the full rule. An entry no working-tree row matches is another branch's when some local branch's
  committed registry declares a matching `<git-common-dir>/` home segment that its merge-base with
  HEAD does not declare. Every other such entry stays red. The branch read runs only when at least
  one entry is unmatched, so a tree whose every entry matches reads no branch. Observed by AC1, AC2,
  AC3 and AC4.
- **S2** — The fail-closed path. A branch read that git refuses, or a merge-base registry that does
  not parse, counts as no exemption, so the arm reds as BASE's body does. NOT OBSERVED: no fixture
  makes `git for-each-ref` or `git merge-base` fail, and the path reduces to BASE's red, which AC4's
  `pocket-stray` already observes.
- **S3** — Two helpers split out of existing code, each with two callers. `parse_record_kinds` is the
  parse-and-shape body of `tools/memory-tree/record_kinds.py#read_record_kinds`. It is fed the
  working tree's text and each branch's blob. `derive_pocket_segments` is the first-segment
  extraction `check_pockets` performs inline today. It runs over HEAD's rows and each branch's rows.
  Observed by AC4 and AC8.
- **S4** — Three fixture plants, `pocket-foreign`, `pocket-owned` and `pocket-lingering`, each a
  repository with a second branch. The plants join `tools/memory-tree/record_kinds.py#PLANTS` and the
  `want` and `shows` tables of `tools/memory-tree/record_kinds.py#run_selftest`, and each fixture
  commit after the first goes through one extracted helper, `write_fixture_commit`. Observed by AC1,
  AC2, AC3 and AC5.
- **S5** — The new rule and its limits, written in the module docstring's pocket-arm sentence, in its
  WHAT IT DOES NOT CHECK paragraph, and in the `check_pockets` docstring. They are written again in
  the memory-tree README's `--check` row and in its "What it does not check" sentence. Observed by
  AC6.
- **S6** — The memory-tree kit version moves above its BASE value. The lander's mint writes it at the
  push boundary, and the build pass leaves it alone. Observed by AC7.
- **S7** — This repository's own common dir still passes the arm at the build tip. Observed by AC8.

## 3. Non-goals (OUT)

- Moving, deleting or rewriting any file under the shared `.git` dir that this run did not create.
- `tools/memory-tree/merge-rows.sh` and the re-dating of code-purpose rows, which sibling builds own.
- Any change to which homes `tools/memory-tree/record-kinds.toml` declares. The fixture's rows live in
  the fixture's own registry only.
- Any record-kinds arm other than the pocket arm. The homeless arm's reading of `<git-common-dir>/`
  homes, and the `refs/gov/` homes, stay as they are.
- Attributing an entry to the code that writes it. The reuse audit section records why that candidate lost.
- Reading a detached worktree HEAD, a remote-tracking ref or a worktree's uncommitted registry edits.
  Section 4 says why, and the docstring states it as a limit.
- Editing `KIT_MEMORY_TREE_VERSION` by hand. A branch owes no bump, and the lander mints it
  (`tools/push-main.sh@a997008885a5:27`).
- A `help/` page. No page under `help/` describes the record-kinds pocket arm. `help/orientation-card.md`
  uses "pockets" for a different concept, the card's orientation facts.

### Edges

- **consumes-from** external — the lander's mint, run by `tools/push-main.sh` at the push boundary,
  writes the memory-tree kit version AC7 observes. Without it AC7 stays owed.

## 4. Design

### The rule

`check_pockets` keeps every step it takes today. It lists the top-level entries of the common dir,
skips `tools/memory-tree/record_kinds.py#GIT_OWN`, and matches each entry on its first segment against
the working tree's `<git-common-dir>/` home globs. Those are the rows the caller already passes, read
by `tools/memory-tree/record_kinds.py#check_record_kinds`. A matched entry prints as today.

The change concerns an entry no working-tree row matches, an unmatched entry. When at least one
exists, the arm reads the local branches, once per run:

1. `git for-each-ref --format=%(refname) refs/heads`, through
   `tools/memory-tree/record_kinds.py#run_git`.
2. One batch read of `<branch>:<kit_rel>/record-kinds.toml` for every branch, through
   `tools/memory-tree/tree_lib.py#read_blobs_at`, the kit's one `<rev>:<path>` reader.
   `record_kinds.py` already imports `tree_lib`. Each text is parsed by `parse_record_kinds`. Its home
   segments come from `derive_pocket_segments`. A branch whose registry is absent or does not parse
   declares nothing.
3. A branch none of whose segments matches an unmatched entry is dropped here. Every other branch
   costs one `git merge-base HEAD <branch>`.
4. One more `read_blobs_at` batch reads the registry at each merge-base, and each is parsed as in
   step 2. A branch's ADDED segments are the segment strings its registry declares that its
   merge-base's registry does not. A registry absent at the merge-base declares no segment, so every
   segment the branch declares is added. A branch sharing no history with HEAD, where
   `git merge-base` exits 1, has every segment added too. A merge-base registry that does not parse,
   or a `git merge-base` exiting otherwise, leaves that branch with no added segment.
5. An unmatched entry that some branch's added segment matches under `fnmatch.fnmatchcase` is another
   branch's. An unmatched entry no added segment matches is red, as today.

HEAD's own branch is in the population and adds nothing, since its merge-base with HEAD is HEAD. A
branch already merged into HEAD adds nothing either, for the same reason. So a one-branch adopter's
arm and a tree whose every entry matches both run BASE's arm exactly, the first through an empty
added set and the second through no branch read at all (scenario 4).

What `kit_rel` is: `check_pockets` gains a `kit_rel` parameter. `check_record_kinds` passes the one it
already holds, so the registry path at a branch is the same path the working-tree read uses.

### Why the merge-base subtraction

A branch's registry carries every row its history ever held. Read whole, any branch older than a row's
deletion keeps that row's pocket exempt on every branch, and this repository keeps old `backup/` and
`land/` branches. The deleted row's pocket is the case `TOOL-dLinkedLibrary-116` relied on the arm
redding (`memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-116.md@16a2a36a9aa7:80`).
Subtracting the merge-base keeps only what the branch declared after it diverged from HEAD's line,
which is exactly what HEAD has not seen.

### Output

The `pocket` lines keep their shape. One entry form, two branch lines and one count field are added:

```
record-kinds: pocket · <entry> · <row>[, <row>]...                         (matched, unchanged)
record-kinds: pocket · <entry> · another branch's · <branch> row <row>[, <branch> row <row>]...
record-kinds: pocket · <entry> · no row                                    (unchanged)
record-kinds: pocket · branches · <r> read · <k> merge-base(s)             (only where branches were read)
record-kinds: pocket · branches unread: <why>                              (only where the read failed)
record-kinds: pocket · <n> entries of <dir> · <g> git's own · <m> matched · <f> another branch's · <u> unmatched
```

`<branch>` is the ref with `refs/heads/` removed. The branch-and-row pairs are sorted. The red keeps its
opening, ``pocket <entry>: no row's `<git-common-dir>/` home matches this entry of <dir>``. It then
adds `, and no local branch adds one since its merge-base with HEAD`, and the remedy gains one
option: `commit the row on the branch whose code writes it`.

### Inventory

| Identifier | Kind | Cell | Lexicon answer |
|---|---|---|---|
| `parse_record_kinds(text) -> list[dict]` | function | `py.function` | OK, leads with `parse` |
| `derive_pocket_segments(rows) -> list[tuple]` | function | `py.function` | OK, leads with `derive` |
| `read_branch_pockets(root, kit_rel, entries)` | function | `py.function` | OK, leads with `read` |
| `write_fixture_commit(tmp, message)` | function | `py.function` | OK, leads with `write` |
| `derive_blob_segments(kind, body)`, nested in `read_branch_pockets` | function | `py.function` | OK, leads with `derive` |
| `FIXTURE_POCKETS` | module constant | none declared | not graded |
| `pocket-foreign`, `pocket-owned`, `pocket-lingering` | fixture plants | none declared | not graded |

Each lexicon answer is `python tools/lexicon/lexicon.py --suggest <name> --as py.function`, run on
2026-12-22. `FIXTURE_POCKETS` is each pocket plant's common-dir entries, one table that replaces the
two-plant tuple test of `build_fixture`, since five plants now make common-dir entries.
`derive_blob_segments` is the one parse of a batch's registry blob, and both blob batches of
`read_branch_pockets` call it rather than each carrying a copy ([reuse]). `read_branch_pockets` returns, for each unmatched entry, the sorted branch-and-row pairs
whose added segments match it, plus the two `branches` lines. `read_record_kinds` keeps its signature
and its absent-registry `None`, decodes the bytes and calls `parse_record_kinds`, whose
`RecordKindsError` texts are the ones `read_record_kinds` raises today.

### The fixture plants

Each plant builds the green fixture of `tools/memory-tree/record_kinds.py#build_fixture`, committed
on `main` as today. It then makes the commits below and returns with `main` checked out. The registry
row each plant adds has the shape of `pocket-registered`'s `stray` row, its home
`<git-common-dir>/<name>/*`. Each plant then creates its entries as directories of the fixture's
common dir, as `pocket-stray` does.

| Plant | Commits after the green one | Common-dir entries | Expected |
|---|---|---|---|
| `pocket-foreign` | branch `b` from `main`, adding row `foreign` | `foreign` | exit 0, `pocket · foreign · another branch's · b row foreign` |
| `pocket-owned` | as `pocket-foreign` | `foreign`, `owned` | exit 1, a red naming `pocket owned` |
| `pocket-lingering` | `main` adds row `gone`; branch `b` forks there and commits one unrelated file; `main` removes the row, restoring the green registry bytes | `gone` | exit 1, a red naming `pocket gone` |

`pocket-owned`'s `owned` entry stands for a home A's code writes that no registry on any branch
declares (brief A2). The rule reads no code, so the plant commits none. `pocket-lingering` is scenario 3.
Its branch `b` has diverged, so a rule that skips only branches already merged into HEAD would still
exempt `gone`.

The commit helper: the green commit in `build_fixture` and every later fixture commit
call `write_fixture_commit`, which carries the existing commit's `-c` flags, its hooks path and
`--no-verify`. That is the commit's second site, so it is extracted, never copied ([reuse]).

The tables: `run_selftest`'s `want` gains `"pocket-owned": ("pocket owned",)` and
`"pocket-lingering": ("pocket gone",)`. Its `shows` gains `pocket-foreign`, a test for the exact line in
the table above. `PLANTS` gains the three names, so the existing "a PLANTS member in no table" check
covers them.

### Rollout

One pass commit holds the three plants, their table rows and the rule, as the builder dispatch
orders. Before the rule was written, `pocket-foreign`, `pocket-owned` and `pocket-lingering` were each
run red in the working tree against BASE's `check_pockets`, and `pocket-foreign` exited 1 with
`record-kinds: RED pocket foreign`. So AC1's red-at-BASE half is a working-tree observation, and no
commit holds the plants beside BASE's body for AC5's red sha. Nothing else changes in rollout. The rule lands live, because it only removes a false red and keeps
every red BASE raises for an entry no branch declares.

### Migration

N/A — the arm reads and stores nothing new, and no registry row or record changes shape.

### Files touched (estimate)

- `tools/memory-tree/record_kinds.py`, which holds the rule, the two helpers, the fixture plants, the
  selftest tables and the docstrings.
- `tools/memory-tree/README.md`, which holds the `--check` row and the "What it does not check"
  sentence of the record-kind registry section.

The kit version line is minted by the lander and is not in this estimate (section 3). Generated outputs
that read the touched file are regenerated by the run-gates kit's `regen.py --write`, which the lander
also runs (`tools/push-main.sh@a997008885a5:36`).

### The docstring text

The module docstring's sentence on THE POCKET ARM (`tools/memory-tree/record_kinds.py@88adb94dab72:88`)
is rewritten to state the rule in section 4. Its WHAT IT DOES NOT CHECK paragraph
(`tools/memory-tree/record_kinds.py@88adb94dab72:158`) keeps "A pocket's contents, which it never
reads." and gains this:

> The pocket arm reads only local branches' committed registries, so it does not see a row another
> branch has not committed, a detached HEAD's rows or a remote-tracking ref's: an entry another
> branch's code writes before that branch commits its row reds every branch until it does. It does
> not see which code writes an entry, so an entry this branch's code writes and another branch adds a
> row for reads as that branch's, and a local branch made only to add a row exempts the entry
> everywhere, printed under that branch's name.

The README's `--check` row (`tools/memory-tree/README.md@a42944323424:369`) changes its pocket clause
from "each matched by a witness row's home" to the rule. Its "What it does not check" sentence
(`tools/memory-tree/README.md@a42944323424:397`) gains the same limits in one clause. Each of the five
places AC6 names holds the phrase `another branch` unbroken on one line, wrapped around rather than
through, so a line grep finds it.

### Alternatives rejected

Section 10 holds the M12 record: each candidate, the test written before it ran, the observation and
the test that rejected each loser. The detail variant the main rule leaves out is reading every
worktree's HEAD beside the local branches. At 1c84be33 the repository had 19 worktrees, 3 of them
detached (PINNED, 2026-12-22, `git worktree list --porcelain`). A detached HEAD's row then still reds
other branches, as at BASE, so leaving it out is no regression. Adding it costs a worktree in the
fixture to stay seen red, so it is left out ([yagni]) and stated as a limit.

## 5. Production-readiness checklist

- security — No new write path. The arm stays read-only over the common dir: it lists entries and
  never reads their contents. It reads other branches only through git's object store and fetches
  nothing. Every git call is an argv list, and each branch name comes from `git for-each-ref`, which
  never yields a name opening with `-`. Each read that fails denies the exemption (S2). The widened
  surface is that a row committed on any local branch now exempts an entry on every branch without
  appearing in this branch's diff. The exemption prints under the branch's name, so the bar's output
  shows it.
- perf / scale — The bound is one `git for-each-ref`, two `read_blobs_at` batches, and one
  `git merge-base` per local branch whose added candidate matches an unmatched entry, so at most one
  per local branch, run serially. None of it runs while every entry matches. Measured on 2026-12-22
  at 1c84be33, PINNED: 24 local branches; the batch read of their registries took 0.08 s; one
  `git merge-base` took 0.026 s. The leg's ceiling of 122 s (DERIVED, `tools/gate-legs.json`, the
  `record-kinds` row) is not approached.
- error / empty / loading states — An empty common dir and an absent registry behave as today. An
  absent or unparseable registry at a branch declares nothing. A failed branch read prints
  `branches unread: <why>` and reds as BASE does (S2).
- observability — Each exempted entry prints its branch and row. A run that read branches prints the
  counts it read, and the count line carries `another branch's`.
- risks — An entry another branch's code writes before that branch commits its row still reds every
  branch (scenario 1). The measured incident was not that case (section 10). A coincident row on
  another branch hides an undeclared home this branch's code writes. Both are stated limits.
- testing — Three new plants plus the two kept pocket plants. The suite
  `tools/memory-tree/check-memory-hygiene.test.sh` runs them through `record_kinds.py --selftest`, a
  held suite this run does not execute without the owner's `slow suites:`. Each plant is also run
  directly in AC1 to AC4. One fixture run of `pocket-stray` took 2.87 s (PINNED, 2026-12-22, at
  1c84be33).
- migration — N/A: no stored shape changes.
- user docs — The memory-tree README (AC6). There is no `help/` page for the arm (section 3).

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/record_kinds.py --fixture --plant pocket-foreign` runs at
  the build tip, it exits 0 and prints
  `record-kinds: pocket · foreign · another branch's · b row foreign`.
  When it runs at the first pass's commit, where `check_pockets` still holds BASE's body, it exits 1
  with a line opening `record-kinds: RED pocket foreign`.
  Red when: the arm grades the entry against the working tree's rows alone, or branch `b` is the
  default branch, so a rule unioning only the default branch's rows would pass it.
  fixture: built in a temp directory by `build_fixture`; the tree holds none today.
- **AC2** — When `python tools/memory-tree/record_kinds.py --fixture --plant pocket-owned` runs, it
  exits 1 with a red naming `pocket owned`, and it still prints the `another branch's` line for
  `foreign`.
  Red when: the arm treats every entry no working-tree row matches as another branch's.
- **AC3** — When `python tools/memory-tree/record_kinds.py --fixture --plant pocket-lingering` runs, it
  exits 1 with a red naming `pocket gone`.
  Red when: a branch's rows are counted whole, without subtracting its merge-base's, or only
  branches already merged into HEAD are skipped.
- **AC4** — When `python tools/memory-tree/record_kinds.py --fixture --plant pocket-stray` runs, it
  exits 1 with a red naming `pocket stray`. When `--fixture --plant pocket-registered` runs, it exits
  0 and prints `record-kinds: pocket · stray · stray`. When `--fixture` runs with no plant, its count
  line reads `0 another branch's` and it prints no `pocket · branches` line.
  Red when: the lone branch of a one-branch fixture exempts its own entry, or the arm reads branches
  while every entry matches.
- **AC5** — When `python tools/memory-tree/seen_red.py --build dOwnedPocket` runs at the close, it
  reads one seen-red line for `memory-hygiene self-test`. That line's red sha is the commit holding the
  plants with BASE's `check_pockets`, and its green sha is the commit holding the rule.
  Red when: no line is recorded, or its red sha is a commit where `pocket-foreign` was not observed red.
- **AC6** — When
  `grep -n "another branch" tools/memory-tree/record_kinds.py tools/memory-tree/README.md` runs, it
  shows the module docstring's pocket-arm sentence, its WHAT IT DOES NOT CHECK paragraph naming
  a row another branch has not committed, the `check_pockets` docstring, the README's `--check` row and
  its "What it does not check" sentence.
  Red when: any of the five still describes an entry as matched by this branch's witness rows alone.
- **AC7** — When the landing's mint has run and the local `main` holds the landed tip,
  `git grep -n KIT_MEMORY_TREE_VERSION= main -- tools/memory-tree/check-memory-hygiene.sh` prints a value
  above 2.202.
  Red when: the mint does not count the landed range as touching the memory-tree kit.
  permission: the lander's mint writes the value at the push boundary (`tools/push-main.sh`); the
  build pass may not, since a branch owes no bump.
  figure: 2.202 is PINNED, read at `tools/memory-tree/check-memory-hygiene.sh@02a725d2b3f9:85`, the line
  at the run branch's merge of main, af391894. That merge moved the line from BASE's 2.201 before the
  build pass, so only a value above 2.202 shows the mint counted this run's landed range.
- **AC8** — When `python tools/memory-tree/record_kinds.py --check` runs in this repository at the
  build tip, it exits 0 and its `pocket` count line reads `0 unmatched`.
  Red when: an entry of this repository's common dir that no row or branch declares appears, or the
  refactor through `parse_record_kinds` changes a row the arm reads.
  fixture: the live common dir, shared by every worktree on node d, so its entries can change while
  the run is underway.

## 7. Gates

`record-kinds` · `memory hygiene` · `kit/dogfood doc parity` · `lexicon naming predicates` · `memory-hygiene self-test`

The `memory-hygiene self-test` leg is held: it runs only on the owner's typed `slow suites:` opt-in, so
it stays owed at this run's close. The plants it would run are observed directly by AC1 to AC4.

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 AC2 AC3 AC4 · `record_kinds.py --selftest` runs the three new plants; the staged break is `check_pockets` with the branch read returning no pair · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft.
- rev-2 · 2026-12-22 · §4 · AC7 · folds three deviation records; no status, criterion label or number moves:
  `2026-12-22-build-TOOL-dOwnedPocket-1-deviation-1` (§4 Rollout: one pass commit holds plants and rule, AC1's red-at-BASE half observed in the working tree).
  `2026-12-22-build-TOOL-dOwnedPocket-1-deviation-2` (AC7: the pinned figure is 2.202, the value at af391894).
  `2026-12-22-build-TOOL-dOwnedPocket-1-deviation-3` (§4 Inventory: `FIXTURE_POCKETS` and the nested `derive_blob_segments`).

## 10. Reuse audit

The reuse scout's record `memory/builds/dOwnedPocket/build/2026-12-22-build-TOOL-dOwnedPocket-1-reuse-scout.md`
names the seam: `tools/memory-tree/record_kinds.py#check_pockets` is extended in place. Its seams (a),
(c) and (d) are used as the scout states them. (a) is `read_record_kinds`'s parse body split so it reads
a blob. (c) is that no attributor fits. (d) is the plants beside `pocket-stray` and `pocket-registered`.
Two places where source and record disagreed:

- The scout proposed `run_git(root, 'show', ...)` per branch. The kit's one `<rev>:<path>` batch reader,
  `tools/memory-tree/tree_lib.py#read_blobs_at`, reads every branch in one call, so it is the seam used.
- The scout's (b), `tools/memory-tree/coverage_join.py#resolve_compare_base`, serves candidate (A)
  only, and (A) lost. It is not used.

### M12 — the candidates, the tests that discriminate, and the losses

The scenarios are the framing's S1 to S4, numbered 1 to 4 here so they never read as scope items,
plus A1 and a variant 2d. Each rule was tested by a scratch probe before the pick, never by argument.
Each scenario was a throwaway git repository holding a registry stand-in, one home segment per line,
and a code stand-in of quoted literals, run under each rule on 2026-12-22. "Wins" means the rule
produced the wanted red set.

| Scenario | Wanted red | BASE | (A) HEAD ∪ default | (B) HEAD ∪ every branch | (C) HEAD's code names it | (D) HEAD ∪ branches' added rows | (E) D, then C on other branches |
|---|---|---|---|---|---|---|---|
| A1, branch `b` (not default) adds `foreign` | none | loses | loses | wins | wins | wins | wins |
| 1, branch `w`'s code writes `ann`, no row on any ref | none | loses | loses | loses | wins | loses | wins |
| 2, HEAD's code writes `own` as a literal | `own` | wins | wins | wins | wins | wins | wins |
| 2d, HEAD's code computes `own`; diverged `t`'s diff names it | `own` | wins | wins | wins | loses | wins | loses |
| 3, base declares `old`; HEAD deletes it; diverged `s` keeps it | `old` | wins | wins | loses | loses | wins | wins |
| 4, one branch; third-party `third`, no row, no code | `third` | wins | wins | wins | loses | wins | wins |

What would make each lose, written before the run: (A) loses where the declaring branch is not the
default branch. (B) loses where a branch older than a deletion keeps the row. (C) loses where the
writer builds the name at runtime, or nothing in the tree writes the entry. (D) loses where no ref
carries the row yet. (E) loses where another branch's diff names the literal of an entry HEAD builds
at runtime.

The rejecting tests:

- **(A) rejected by A1**, the brief's own criterion. A row on a branch that is not the default branch
  stays red, which is the incident itself: at the hold, dLightToll's row was on dLightToll's branch
  and not on `main`, which gained it at 7103401700. This is M3 veto 1.
- **(B) rejected by scenario 3.** A diverged branch that keeps a deleted row exempts that row's
  pocket on every branch, which removes the red `TOOL-dLinkedLibrary-116` relied on. This is veto 1
  against AC3.
- **(C) rejected by scenarios 2d and 4**, and by the real tree. At 1c84be33, 30 of the 60 non-git
  entries of this repository's common dir are named by no quoted literal in HEAD's tracked `*.py`,
  `*.sh` or `*.js` (PINNED, 2026-12-22). Their writers build the name at runtime, for example the
  `runlog-stamp-<slug>` entries. The real incident fails C the other way. At the hold commit
  09d6cbc3, `tools/hooks/annotations-read.js` already names `'annotations'` under the common dir, a
  writer since fa38844d gated on the policy value `annotations.grammar`. So C reds the incident it
  exists to clear. A word-level predicate is wider still: 144 tracked code files at 09d6cbc3 carry
  the word `annotations` (PINNED, `git grep -l -w`). C also fails scenario 4: a third-party file
  such as `sourcetreeconfig.json`, which the `git-client-state` row declares, would never red if
  undeclared. This is veto 1 against AC2 and AC4.
- **(E) rejected by scenario 2d.** An entry HEAD's code builds at runtime is exempted when a diverged
  branch's diff names its literal, so an undeclared home this branch writes goes green. This is veto
  1 against brief A2 and this spec's AC2. E also keeps C's red on the real incident, since HEAD
  named the literal, and it reads every diverged branch's diff, a cost D does not have.
- **(D) picked.** It is the only candidate surviving veto 1. It loses scenario 1 alone. The only
  rules that win scenario 1 are C and E, and both fail veto 1. The docstring states scenario 1 as a
  limit.

Scenario 1 against the measured incident. The framing placed `6ee2c098`, the commit adding the
`annotations` row, after dGradedGrowth's hold. Measured, it came before: the commit is dated
2026-12-20T23:44:12+02:00, which is 21:44:12Z. The hold's decision line is 2026-12-20T23:01:12Z
(`memory/builds/dGradedGrowth/RUN.md@79928022bd22:112`), and its commit `09d6cbc3` is dated
23:02:09Z. So the row existed 77 minutes before the red, and the incident belongs to A1's class, not
scenario 1's. Under D the red would have printed as another branch's, provided a local branch's tip
held `6ee2c098` at 23:01Z. That last point is UNVERIFIED: that branch's reflog no longer exists, and
today the commit is reachable from `land/dLightToll` and `main`. Because dGradedGrowth's own code
could also write that home, D's exemption there is the docstring's coincident-row limit at work.

Recall terms used: `pocket common dir git-common-dir witness row record-kinds home glob stray worktree`
