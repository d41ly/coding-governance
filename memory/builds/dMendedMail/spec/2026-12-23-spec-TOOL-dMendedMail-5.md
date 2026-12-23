# TOOL-dMendedMail-5 — the `repo-input-produced` plant owes the one join its own row adds

**Status:** CLOSED · rev-1 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · order 1 · closes TOOL-dQuietDisk-45

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-build-TOOL-dMendedMail-5-red-fix-1.md](../build/2026-12-23-build-TOOL-dMendedMail-5-red-fix-1.md) | red-fix | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-5-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-5-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-5-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-5-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-5-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-5-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-5-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-5-4-builder.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

The item-kind self-test case `repo-input-produced` owes the literal `1 joined`, but the counter
counts every record input of the whole composition, gov's own rows included. Gov's three joined
inputs make the plant print `4 joined`. The plant instead owes the difference its own repository
row makes, read from the same check with that row present and then removed, so gov's rows can never
move its verdict again.

## 2. Scope (IN)

- **S1** — In `tools/loop/loop_items.py#run_fixture`, a join case re-runs the scratch's `check` after
  its plant's check, at one more scratch commit whose tree holds no overlay file. It prints one
  `loop: fixture · join` line holding both figures and their difference. It appends a miss to `bad`
  unless both checks exit 0, both print a record-inputs line, and the difference is exactly 1. The
  `CASES` row of `repo-input-produced` owes that join line. Observed by AC1.
- **S2** — A new plant `repo-input-produced-gov-row` writes the same repository row, and beside it
  one more gov item in the scratch definition that reads the same input and needs the same producer.
  It is a join case, and its `CASES` row owes the same join line. The definition append that the
  `role-layer` and `role-core` branches already spell becomes one local helper of
  `tools/loop/loop_items.py#write_fixture_plant`, used by those branches and this one. Observed by
  AC2 and AC3.
- **S3** — The plant list in `help/loop.md` names the new case and says what the two join cases print
  and owe. Observed by AC4.

## 3. Non-goals (OUT)

- The counter in `tools/loop/loop_items.py#check_item_composition`, and the
  `loop: record inputs · <n> joined` line that `check` prints. Gov's composition is right to count
  all of its rows. Only the plant's owed figure moves.
- The `repo-input-unproduced`, `version-bumped` and `version-stale-input` cases. None of them owes a
  joined count.
- The substring needle of `tools/loop/loop_lib.py#run_selftest_cases`, which every loop self-test
  shares.
- Any other held red of run 51049694464, as the brief's non-goals list them.

### Edges

none

## 4. Design

### The cause, as observed

`CASES` owes `("repo-input-produced", 0, "loop: record inputs", "1 joined")` at
`tools/loop/loop_items.py@20c70eb78057:153`. The counter at
`tools/loop/loop_items.py@20c70eb78057:481` adds one for each record input of each composed row
whose needs closure returns that kind at that version. It prints the total at
`tools/loop/loop_items.py@20c70eb78057:502`, so the figure is the whole composition's.
`tools/loop/loop_lib.py#run_selftest_cases` holds a case when the exit matches and a line opening
with the owed text contains the needle. `4 joined` does not contain `1 joined`, so the case is red.

Three gov rows of `tools/loop/loop.toml` carry a record input that joins:
`item.adopt.practices` and `item.adopt.reconstruct` read `record-kind.census@1`, and
`item.adopt.decisions-ratify` reads `record-kind.research@1`. This was read from the definition at
`e63f57de` on 2026-12-23, and that figure is PINNED: a gov row added later moves it. On the same day,
the plant re-run alone exited 0 and printed `loop: record inputs · 4 joined`. `e63f57de` carries the
same `tools/loop/loop_items.py` blob as base `e0f261ed`.

### The route: derive the owed figure from the same check

The brief offers two routes. This unit takes route (b): the owed figure comes from the same
composition the counter reads. The plant still plants a repository input, the gov item
`item.build.acceptance` still produces it, and `check` still joins it. What changes is the
observation. The plant owes the difference between two runs of the scratch's own `check`: one at
the plant commit, and one at a commit where only the overlay file is removed. Gov's rows are
byte-identical in both runs, so whatever they join cancels out. The difference is what the planted
repository row adds.

A scratch probe on 2026-12-23 at `e63f57de` read these figures, all PINNED:

| scratch state | `check` exit | record inputs joined |
| --- | --- | --- |
| the base, gov's rows alone | 0 | 3 |
| one gov item reading `record-kind.acceptance@1` added | 0 | 4 |
| that gov item and the repository row | 0 | 5 |
| the overlay file then removed and committed | 0 | 4 |

The last row shows that removing the overlay leaves the gov-side count standing, the extra gov item
included.

### The join step

After `code, _payload, said = run_scratch_check(top)` in `tools/loop/loop_items.py#run_fixture`, a
case of the join set does four things:

1. It deletes `OVERLAY` under `top`, then commits through `run_fixture_git` with `add -A` and a
   commit whose message names the plant's repository row as removed. `check` reads HEAD, so the
   commit is what makes the removal visible.
2. It runs `run_scratch_check(top)` again.
3. It reads the figure from each run's lines. The figure is the integer of the one line that matches
   `loop: record inputs · <n> joined` whole.
4. It prints the join line, then appends a miss to `bad` unless both runs exited 0, both printed the
   line, and the plant's figure minus the removal's figure is 1. The miss names the two exits and the
   two figures.

The join line is
`loop: fixture · join · <with> joined with the plant · <without> without its repository row · <d> planted`.
Both join cases' `CASES` rows owe exit 0, the opening `loop: fixture · join` and the needle
`· 1 planted`. That needle is no substring of `· 11 planted`, and the plant's own miss also exits 1
whenever the difference is not 1. So the selftest verdict and the plant's exit agree. A figure that
cannot be read is a miss, never a 0, so an empty population cannot pass.

The join set holds `repo-input-produced` and `repo-input-produced-gov-row`. It is one tuple beside
`CASES`, and `run_fixture` reads it.

### The gov-row case

`repo-input-produced-gov-row` writes the same overlay as `repo-input-produced`, its row from
`tools/loop/loop_items.py#derive_repo_item` with the same need and input. It also appends one gov row
to the scratch definition. That row is the same row retagged `item.test.fx-reader`, which sits in
gov's namespace and so composes with origin gov. The `fx-` segment follows the `role-layer` plant's
`item.build.fx-deploy`.

The append is the shape the `role-layer` and `role-core` branch spells at
`tools/loop/loop_items.py@20c70eb78057:935`: read the definition, strip its trailing newlines, then
write it back with a blank line and the rendered rows. This case is that shape's second instance, so
it is extracted, per `[reuse]`. It becomes one local function inside `write_fixture_plant` beside
`render_patch_row` and `write_record_bump`, taking the rows to append. Both branches call it, and the
two role plants' behaviour does not change.

The case fixes the class the framing named: whatever gov's composition joins, the verdict holds.
Without it, a regression to a literal or to a base figure taken from a fixed count would pass while
gov's rows still happened to join three.

### What this does not check

- **The absolute count.** A counter wrong by a constant on every run, starting at 1 for example,
  gives the same difference. Neither plant sees it.
- **Gov's own joins.** The `check` case over the real tree refuses a gov input that does not join,
  but it owes no count. This unit leaves that as it is.
- **Which input joined.** The difference is a count, not a name. An unjoined planted input is still
  refused, and the `repo-input-unproduced` case shows that refusal, so the plant then exits 1 from
  `check` itself.
- **The overlay's other rows.** The removal drops the whole overlay file, so the difference covers
  every repository row the plant writes. Each join case writes exactly one.

### Seam

This extends the plant runner's existing post-check step in `tools/loop/loop_items.py#run_fixture`,
where `factory`, `schema-absent` and `definition-uncommitted` already run more scratch steps and
append to `bad`. It reuses `run_scratch_check`, `run_fixture_git` and `derive_repo_item` unchanged.
It follows the precedent of the `declaration-join` plant (TOOL-dBoundRoles-91 AC4), which reads two
counts from the scratch at observation time and compares them. No new module, flag or option is
added.

The recall query was `python tools/memory-recall/query.py` with terms "plant fixture joined record
inputs composition gov rows derived owed figure delta selftest". Its second hit was that
declaration-join criterion. `tools/memory-tree/gotchas.py --for-paths` over the two touched paths
selected fixture-passes-by-finding-nothing, which the unreadable-figure miss answers. No reuse scout
record of dMendedMail names this unit.

### Alternatives rejected

- **Route (a): compose only the planted rows.** The planted row needs gov's `item.build.acceptance`,
  and `build_scratch_tree` copies the loop kit's definition whole as the base every plant shares.
  Pruning that base changes every other plant. Excluding the three joining gov rows by policy names
  them, a list kept beside the definition. That list reds again when gov adds a joining row, which is
  how this ask was filed in the first place: the figure went from 1 to 4.
- **Read the figure at the reset base before the plant.** The gov-row case writes its gov row as part
  of the plant, so a reading taken before the plant misses that row. Reading after the overlay is
  removed holds both cases.
- **Count joins in process from the composition payload.** That would call the counter's own loop to
  derive the figure it is checked against, a guard sharing state with what it guards (`[class]`).
  Two runs of the scratch's `check` read only its printed output.

### Files touched (estimate)

- `tools/loop/loop_items.py`
- `help/loop.md`

## 5. Acceptance criteria

- **AC1** — When `python tools/loop/loop_items.py --fixture --plant repo-input-produced` runs, it
  prints `loop: fixture · join · 4 joined with the plant · 3 without its repository row · 1 planted`
  and exits 0, and no line holds `FAIL`.
  Red when: the case still owes the literal, as at base, where the plant prints `4 joined` and no
  join line. Also red when the figure without the row is read before the commit, so both runs print
  the same figure and the line says `0 planted`.
  cost: two scratch checks, about 4 seconds each, PINNED when measured on 2026-12-23 at `e63f57de`.
  figure: the 4 and 3 are PINNED to gov's definition at `e63f57de`. Only `1 planted` is owed, and it
  is DERIVED as the difference of two readings taken at the observation.
- **AC2** — When `python tools/loop/loop_items.py --fixture --plant repo-input-produced-gov-row`
  runs, it prints `loop: fixture · join · 5 joined with the plant · 4 without its repository row · 1 planted`
  and exits 0.
  Red when: the owed figure is the composition's total, so the extra gov row's join changes the
  verdict. Also red when the removal step drops the gov row too, so the line says `2 planted`.
  figure: the 5 and 4 are PINNED as in AC1, and `1 planted` is DERIVED.
- **AC3** — When `python tools/loop/loop_items.py --fixture --plant role-core` runs, it prints
  `loop: item roles` naming `role item(s) graded` and exits 0. When
  `python tools/loop/loop_items.py --fixture --plant role-layer` runs, it prints a `loop: refused`
  line naming `layer.distribution` and exits 1.
  Red when: the extracted definition helper drops or reorders the two role plants' rows, so
  `role-core` refuses or `role-layer` names no layer.
- **AC4** — When `grep -n "repo-input-produced-gov-row" help/loop.md` runs, it prints the plant-list
  line, and the words beside it say that both join cases print the joined count with and without the
  repository row and exit 1 unless the row adds exactly one.
  Red when: the page still lists only the old case, or describes the case as relaying `check` alone.

## 6. Gates

`memory hygiene` · `lexicon naming predicates` · `loop item kind` · `docs`

`loop item kind` runs `check --selftest`, and it is held: it runs only on the owner's typed
`slow suites:` line, and is named OWED otherwise.

New arm: tools/loop/loop_items.py · covers AC1 AC2 · at base the moved `repo-input-produced` row owes `1 joined` and the plant prints `4 joined`, and the new `repo-input-produced-gov-row` row names a plant `main` does not know · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft.
