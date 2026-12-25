# TOOL-aLapsedWaiver-1 — the red-fix limits count changed lines, leave a fresh generated file out, and name the way out

**Status:** SPECCED · rev-1 · 2026-12-25 · node a · Tier-2 · base 0639f35227d4b73ccf257317ddffa299c9d5b0c5 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments.md](../build/2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments.md) | research | TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3 |
| [2026-12-25-build-TOOL-aLapsedWaiver-1-research-history-replay.md](../build/2026-12-25-build-TOOL-aLapsedWaiver-1-research-history-replay.md) | research | TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3 |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-1-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-1-prompt-writer.md) | log | TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3 |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-1-2-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-2-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md) | research | TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3 |

<!-- /gen:spec-records -->

## 1. Goal

The red-fix limits refuse a fix for its size or for a hand edit of a guarded file, and no longer for the number of files it
touches or for a generated file that equals its fresh render. An id that no spec defines stops hiding a valid `Red-fix:`
trailer, and a refusal over a limit names both ways out.

## 2. Scope (IN)

- **S1** — L1 reads changed lines alone. The bound of 69 lines (PINNED 2026-12-25, `RED_FIX_MAX_LINES`) and the rule that a
  binary file is over it stay. The constant `RED_FIX_MAX_PATHS` is removed. Observed by AC1.
  **Readers:** by name: `tools/memory-tree/routed_commits.py` and `help/red-fix-lane.md`; by value: the `bound 3 path(s)`
  text in the self-test of `tools/memory-tree/routed_commits.py`, the `L1 size: 4 path(s)` text in
  `.githooks/pre-push.test.sh`, the limits table and samples of `help/red-fix-lane.md`, and the `routed_commits.py` row of
  `tools/memory-tree/README.md`. This unit rewrites each.
- **S2** — `regen.py --fresh <rev>` reads paths on its standard input and says which of them are declared `[[generated]]`
  outputs whose check passes in a checkout of `<rev>`. Observed by AC2 and AC3.
- **S3** — `check_red_fix_limits` leaves such a path out of L1 and L2. A path in any other case counts. L3 and L4 do not
  change. Observed by AC4, AC5 and AC6.
- **S4** — The question of S2 is asked only for a commit that is over L1 or L2 without it, and the checkout is made only
  where one of the counted paths is a declared output. Observed by AC3 and AC6.
- **S5** — A fresh answer is stored for its commit, so a later run of the leg does not make the checkout again (section 8,
  F2). Observed by AC7.
- **S6** — A commit that names only ids no spec defines, and carries a `Red-fix:` trailer, is graded as a red fix. With no
  valid trailer it is refused with the line it gets today. Observed by AC8.
- **S7** — `--red-fix-message` asks the same question of a message, and reads the specs of the named builds alone. Observed
  by AC9.
- **S8** — Each refusal over a limit prints one line that names both ways out. Observed by AC10.
- **S9** — The waiver key `ROUTED_COMMIT_WAIVED` holds thirty rows and not 42 (PINNED 2026-12-25). The twelve that section 4
  lists are no violations any more, and the leg refuses a stale row. Observed by AC11.
- **S10** — The help page, the two kit READMEs and the docstrings of both modules say what the limits count and what they do
  not see. Observed by AC12.

## 3. Non-goals (OUT)

- Any change to L3, to L4 or to the bound of 69 lines (PINNED 2026-12-25).
- Where a commit is refused: no edit of `.githooks/commit-msg` or `.githooks/pre-push`. That is TOOL-aLapsedWaiver-2.
- What a landed commit costs, the end of the waiver key and remote CI. That is TOOL-aLapsedWaiver-3.
- `[[regenerate]]` rows. The brief names `[[generated]]` rows, and a path only a `[[regenerate]]` row writes counts.
- An id whose spec exists at `HEAD` and not at the commit's first parent. It is refused as today, trailer or not.
- A new check for a kit whose row has none, and a repair of a check that compares only a part of its file.
- `tools/policy/guard.py`, which already admits a faithful render at the commit by its own rule.
- `tools/push-main.sh`, the deviation join, and a self-test suite run whole.

### Edges

- **hands-off** `TOOL-aLapsedWaiver-2` — the predicates and exits of section 4, "What the siblings take", called from the
  commit, the merge and the push
- **hands-off** `TOOL-aLapsedWaiver-3` — the shorter waiver list, whose key that unit retires, and a history in which a fresh
  generated file is no violation, so it gets no debt row

## 4. Design

### Current code

Read at the base commit.

| Fact | Where |
|---|---|
| L1 joins a file count, a line count and a binary test in one condition | `tools/memory-tree/routed_commits.py#check_red_fix_limits` |
| L2 lists each changed path the guarded list of the first parent names | the same function |
| A commit with any unit id never becomes a lane candidate, whether or not a spec defines the id | `tools/memory-tree/routed_commits.py#check_routed_commits` |
| The message verb returns early on any unit id | `tools/memory-tree/routed_commits.py#main` |
| A waiver row that matches no violation makes the leg exit 1 | `tools/memory-tree/routed_commits.py#check_routed_commits` |
| A row with no `write`, `check` and `stage` is no item, so the two roles rows are not checked by `regen.py --check` | `tools/run-gates/regen.py#build_items` |
| The descriptor reader lists tracked `kit.toml` files through the index of the tree it is given | `tools/run-gates/regen.py#read_descriptors` |
| A check runs under a bound, its output in a file, `python` and `bash` resolved | `tools/run-gates/regen.py#run_command` |
| The mirror check renders at `HEAD` of its repository | `tools/policy/policy.py#cmd_mirror` |
| The roles render reads some policy keys at the landed revision, not at `HEAD` | `tools/roles/roles_lib.py#read_policy_setting` |

### `regen.py --fresh <rev>`

The reader of `[[generated]]` rows lives in the run-gates kit, so the new question lives there too. The verb is the fourth
mode beside `--list`, `--check` and `--write`. `<rev>` names a commit of the repository the caller stands in. The paths come
on standard input, one per line, relative to the repository root.

1. Make a scratch repository in a temporary folder: `git init` with an empty template and the branch `main`, its
   `objects/info/alternates` naming the caller's object store, and `refs/heads/main` set to the commit. It has no remote
   (section 8, F1).
2. Load the commit's index, and write out only its `kit.toml` descriptors, `.memory-tree.conf` and `.codebase-map.conf`.
   `read_descriptors` then answers for the commit and not for the working tree.
3. Join the asked paths to the `[[generated]]` rows. A row covers a path that equals its `path`, tokens resolved and
   normalised, or that lies under it. With no asked path covered, print the summary and stop. No checkout is made.
4. Check the commit out whole, with `core.longpaths` on, since the clone's own setting does not reach the scratch
   repository. A row whose `when` does not hold there covers nothing.
5. Take each covering row's check: its own `check`, else the `[check]` argv of its kit. A row with neither has no check.
6. Run each distinct check once, by `run_command`, at most `GATE_REGEN_JOBS` at a time and each under `GATE_REGEN_BOUND`.
7. A path is fresh when it has a covering row and the check of every covering row exits 0. Remove the scratch folder.

The checks run with `GOV_DEFAULT_BRANCH=main`, and without `GOV_REMOTE`, `GOV_SETTINGS_JSON` and `GATE_LEGS`, so an
inherited variable cannot point a check at another file or branch. The caller removes git's own variables.

```text
regen: fresh · tools/gate-legs.json
regen: counted · .claude/roles.json · check: bash tools/roles/adopt-roles.sh --check (exit 1, 30s)
regen: --fresh d1df0f2d · 3 asked · 2 declared · 1 fresh
```

| Exit | When |
|---|---|
| 0 | the question was answered, whatever the answer |
| 2 | refused: no such commit, a descriptor that does not parse, a malformed row, no bash that can see the tree, or a git call that fails |

An asked path that no row covers gets no line. The verb writes nothing in the caller's repository: no ref, no worktree entry
and no file.

### What L1 and L2 count

`check_red_fix_limits` keeps its name, its five parameters and its return value. The read of the commits does not change.
Per commit it now does this:

1. Take the lines of each path under `ROUTED_PATHS`, and the guarded paths, as today.
2. If the lines are inside 69 (PINNED 2026-12-25), no counted file is binary and no guarded path is changed, L1 and L2 are
   met. Nothing is asked.
3. Otherwise ask `read_fresh_outputs(repo, sha, paths)` about the changed paths that L1 or L2 counts.
4. Take the fresh paths out of both sets, and grade L1 and L2 on what is left.

`read_fresh_outputs` is new in `routed_commits.py`. It finds `regen.py` with `resolve_kit_dir`, runs the verb from the
repository with the environment of `run_git`, and returns the fresh paths and the counted ones. With no run-gates kit, with
exit 2, which an older kit also gives, or with a run that cannot start, no path is fresh. The commit is then graded on every
path, and one line says that the generated files were not checked and why.

```text
L1 size: 92 line(s) over 2 path(s); the bound is 69 line(s)
L1 size: 12 line(s) over 3 path(s), a binary one; the bound is 69 line(s)
L2 guarded policy file: .claude/agents/gov-planner.md · counted, its check did not pass: .claude/agents/gov-planner.md
routed-commits: red-fix limits · graded <n> · bound 69 line(s) · <w> waived
routed-commits: red-fix limits · <sha8> is inside all four · bound 69 line(s)
```

The part after `counted` stands only where a declared output was counted. It tells the author to render the file again.

### The stored answer

A checkout took 13 s, and a roles check 27 s to 185 s (PINNED 2026-12-25, the replay record). Five landed commits need one,
and the leg grades the whole history on every run. So `read_fresh_outputs` reads and writes the history verdict store,
through `history_store.resolve_store`, under the leg name `red-fix-fresh`, with `regen.py` as its code path.

The fields are the commit id and the sorted asked paths. The body is the fresh paths. An answer is stored only when no
declared path was counted, so a check that timed out or could not run is asked again. The store is opened on the first
commit that needs it and not before. An answer for the message verb's temporary commit is never read again, and the store
removes it by age. A remote CI run starts with no store, and makes the five checkouts each time.

### An id that no spec defines

In `check_routed_commits` the lane test reads the pairs of id and spec, and no longer the ids. A commit with no pair and
with a `Red-fix:` trailer is a candidate, in the history always and in the pushed range where the lane key is on.

| The commit names | Trailer | Verdict |
|---|---|---|
| no id | valid | admitted as a red fix, as today |
| only ids no spec defines | valid | admitted as a red fix. Today it is refused |
| only ids no spec defines | none, or one that names no leg, or the lane is off | refused: `no spec defines it at HEAD`, as today |
| an id a spec defines | any | graded by that spec at the first parent, as today |

The message verb asks the same question at the commit. `load_spec_paths` takes a revision and an index, with today's answer
as the default. The verb hands it the index and the tracked specs of the builds whose slugs the ids carry. It reads the index
because the pushed range reads `HEAD`, which holds what this commit adds. Reading every spec takes 4.7 s (PINNED 2026-12-25),
and every unit's spec lies in the folder of its own build. Where a spec defines one of the ids, the verb prints today's line.
Otherwise it prints the line below and goes on to the trailer:

```text
routed-commits: red-fix message · names TOOL-dLinkedLibrary-109, which no spec defines, so its trailer is read
```

### The way out

One function, `render_limits_remedy`, writes one line. The leg prints it once under each list of commits over a limit. The
verbs `--red-fix-limits` and `--red-fix-message` print it once under their findings, and the message verb keeps its line on
`git reset --soft`. The kit's path is derived from where the module lies.

```text
routed-commits: the way out is a smaller commit, or a unit: `python tools/memory-tree/gov_record.py new spec <ID> --tier 1` writes its micro-spec. Commit the spec first, then this change under that id with no `Red-fix:` trailer
```

The last words matter: a commit that carries the trailer is graded against the limits even when it names a unit.

### The waiver rows that go

Eleven red fixes come inside the limits: `68902cb1866a`, `e5b59e23f17a`, `361aa7ecd482`, `d1df0f2d9ec5`, `1dcad425d4bd`,
`7f69116c7547`, `19b49911888e`, `a28c8c61147b`, `955f0b1ba705`, `f98add18f7a9` and `d6fd2e092274`. The twelfth row is
`9d651247e03a`, whose subject cites an ask and whose trailer is valid. Thirty rows stay until TOOL-aLapsedWaiver-3 retires
the key. The counts are PINNED 2026-12-25; the leg re-derives them.

### What the check no longer catches

- A fix across any number of product files, while it stays inside the line bound.
- A change of any size to a generated file whose check passes. Its source still counts, where the source lies under
  `ROUTED_PATHS` or is a guarded file.
- A fix that changes the generator and the file to match. The generator of the graded commit renders the fresh copy.
- A hand edit that the declared check does not compare. `policy.py settings --check` reads a few values of
  `.claude/settings.json` and not the rest. That file is neither guarded nor under `ROUTED_PATHS` today.
- A hand-made file inside a declared folder that its check does not own, such as an adopter's own file under
  `.claude/agents`, where the guarded list names it.
- A mistyped unit id beside a valid trailer. The commit is counted as a red fix, and nothing says that the id is unknown.
- At the commit alone, an id whose spec lies outside its own build's folder reads as undefined.

What it did not see before stays unseen: whether the change is a fix, and whether the named leg was red.

### What the siblings take

| Name | Contract |
|---|---|
| `check_red_fix_limits(repo, fixes, entries, memory_root, guarded)` | `{sha: [finding]}`, no key for a commit inside the limits. Signature as before |
| `load_spec_paths(repo, tracked, memory_root, families, rev="HEAD", index=None)` | as before by default. `rev=""` reads the index |
| `render_limits_remedy(repo)` | the one line that names both ways out |
| `--red-fix-limits <rev>` | exit 0 inside, 1 over a limit with a line that opens `routed-commits FAILED`, 2 refused |
| `--red-fix-message <file>` | exit 0 admitted or not graded, 1 a finding, 2 refused |

### Inventory

| Minted | Where | Cell |
|---|---|---|
| `read_fresh_outputs`, `render_limits_remedy` | `tools/memory-tree/routed_commits.py` | the verb table of `.lexicon.conf` |
| `run_fresh`, and `build_scratch_tree` for steps 1 and 2 | `tools/run-gates/regen.py` | the verb table of `.lexicon.conf` |
| the mode `--fresh` | `tools/run-gates/regen.py` | none declared |
| the store name `red-fix-fresh` | the history verdict store | none declared |

### Rollout

Live at the merge, with no switch. The unit removes refusals and adds none, apart from the message verb, which now reads the
trailer of a message that cites an unknown id. An adopter whose run-gates kit has no `--fresh` mode keeps every path counted.
The lander mints the kit versions.

### Files touched (estimate)

- `tools/memory-tree/routed_commits.py`
- `tools/memory-tree/README.md`
- `tools/run-gates/regen.py`
- `tools/run-gates/README.md`
- `tools/run-gates/run-gates.test.sh`
- `.githooks/pre-push.test.sh`
- `.memory-tree.conf`
- `memory/guides/SESSION-KICKOFF.md`
- `help/red-fix-lane.md`
- `memory/project/shell-role.txt`
- `memory/project/code-purpose-pending.txt`
- `memory/map/generated/symbols.json`

`memory/guides/SESSION-KICKOFF.md` moves in its `last-audit` stamp alone, because its `watch:` line names
`.memory-tree.conf`. The last three files are ledgers and renders that follow the code.

### Bug classes

- `inherited-env-retargets-a-check` — the checks start under a hook or a bar that exports overrides
- `two-answers-to-one-question` — the message verb and the pushed range both decide whether an id is defined
- `fixture-passes-by-finding-nothing` — a fixture with no declared row never asks the new question
- `commit-time-diff-blind-to-amend` — the message verb grades what the commit adds to `HEAD`

### Alternatives rejected

- **Six or seven files as the bound.** The replay refuses nine and five commits at six files, without and with generated
  files left out (PINNED 2026-12-25). The owner chose no file count.
- **The rows read inside `routed_commits.py`.** The memory-tree kit would hold a second reader of the descriptor tokens and
  of `when`.
- **`regen.py --check` in the checkout.** It skips the roles rows, and it runs every kit's check for one file.
- **A comparison with the default branch's copy of the file.** A render that is fresh on a branch differs from it.
- **`git worktree add` for the checkout.** It writes an entry into the shared git folder from inside a commit hook, and
  runs the repository's checkout hook.

## 5. Production-readiness checklist

- security — A guarded file is left out only when its own check passes. Every failure, an absent kit included, counts the
  path. The checks are the commit's own code, which a bar on that commit runs anyway.
- perf / scale — A commit inside the limits costs nothing new. One over them costs one `regen.py` process, and a checkout
  with its checks only where a declared output is counted. Commits are asked one after another.
- error / empty / loading states — A missing kit, exit 2, a timeout, a row with no check and an empty path list are each
  named in section 4.
- observability — A finding says which generated file was counted. The verb prints one line per declared path.
- risks — A check that passes on one machine and fails on another gives two answers for one commit. On a landed commit a
  failure reds the leg until TOOL-aLapsedWaiver-3 lands, so the three units land together.
- testing — Direct runs over a scratch clone, small fixtures, and new arms in three suites.
- migration — No stored shape changes. Reverting the commit restores the twelve rows and the old answers.
- user docs — `help/red-fix-lane.md`.

## 6. Acceptance criteria

The scratch clone is a clone of this repository with the change committed. `fixes.py` and `limits.py` are the scripts of
`2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments`. The small fixture is a scratch repository with the conf of
`set_fixture_conf`, one spec that defines `TOOL-tFix-1`, and a manifest with the leg `leg one`.

- **AC1** — When `routed_commits.py --red-fix-limits <sha>` runs in the small fixture, it exits 0 for a fix that changes one
  line in each of four product files, and for one of exactly 69 lines (PINNED, `RED_FIX_MAX_LINES`). It exits 1 naming `L1`
  for one line more than that and for a changed binary file. `grep -c RED_FIX_MAX_PATHS tools/memory-tree/routed_commits.py` prints 0.
  Red when: a file count still stands, or the binary test went with it.
- **AC2** — When `printf '%s\n' tools/gate-legs.json tools/memory-tree/kit.toml | python tools/run-gates/regen.py --fresh d1df0f2d9e`
  runs, it exits 0 and prints `regen: fresh · tools/gate-legs.json` and no line for the other path. `git for-each-ref`,
  `git worktree list` and `git status --porcelain` print what they printed before. A revision that names no commit exits 2.
  Red when: the descriptors are read from the working tree, or the checkout is a linked worktree.
- **AC3** — When the same `--fresh` verb is asked about `tools/memory-tree/adopt_program.py` at `a1c58755fb`, it prints
  `0 declared` and makes no checkout: a `git` wrapper first on `PATH` logs none.
  Red when: the checkout stands before the join.
- **AC4** — When `limits.py` runs over the 600 red-fix commits that `fixes.py` lists, it prints four commits over a limit:
  `a1c58755fb`, `9ddbe4f73e`, `a36f7e939f` and `2257751bb1`. At the base commit it prints fifteen.
  Red when: a generated file still counts, or the kit's `[check]` argv is not read for a row with no `check`.
  cost: about five checkouts with their checks, some minutes.
  figure: 600, 15 and 4 are PINNED 2026-12-25, over the history at the base commit.
- **AC5** — When a red-fix commit in the scratch clone adds a line by hand to `.claude/agents/gov-planner.md`,
  `routed_commits.py --red-fix-limits` exits 1 naming `L2`, that path and `its check did not pass`. The same holds for a value
  changed by hand in `.governance/policy.json`.
  Red when: a declared output is left out with no check run.
- **AC6** — When `check_red_fix_limits` runs from `python -c` with `read_fresh_outputs` replaced by a counter, a commit inside
  the limits calls it never and one over L1 calls it once. When `read_fresh_outputs` runs with a `regen.py` that exits 2, and with
  none found, a commit over the bound by `tools/gate-legs.json` alone still exits 1 and one line says why.
  Red when: the question is asked for every commit, or a check that cannot run leaves the path out.
- **AC7** — When `routed_commits.py --red-fix-limits d1df0f2d9e` runs in a scratch clone with no store under
  `GATE_REGEN_BOUND=1`, its check is cut and it exits 1. The next run without that variable asks again and exits 0. The run
  after it starts no `regen.py` and exits 0.
  Red when: a counted answer is stored, or the key leaves the commit id out.
- **AC8** — When the leg's own `check_routed_commits` runs in the small fixture over a commit whose subject names `TOOL-tFix-9`,
  with no spec for it and `Red-fix: leg one`, the summary counts `1 red-fix` and the exit is 0. With `Red-fix: leg nine`, and
  with no trailer, it exits 1 with `no spec defines it at HEAD`. With `TOOL-tFix-1` added to the first subject, the commit is
  graded by the spec.
  Red when: the lane test still reads the ids and not the pairs.
- **AC9** — When `routed_commits.py --red-fix-message <file>` runs over the messages of AC8 with a product file staged, it exits
  0 with `which no spec defines`, and 1 for `leg nine`. With a spec for `TOOL-tFix-9` staged in the index, it prints
  `so its trailer is not read` and exits 0.
  Red when: the verb reads `HEAD` and not the index, or returns early on an unknown id.
- **AC10** — When a commit is over a limit, the output of `routed_commits.py`, of `--red-fix-limits` and of `--red-fix-message`
  each holds `gov_record.py new spec <ID> --tier 1` and `a smaller commit` once. With every commit inside the limits none does.
  Red when: one of the three refusals keeps its own text.
- **AC11** — When `ROUTED_COMMIT_WAIVED` is read from `.memory-tree.conf`, it holds 30 shas. When `whole.py` of the instruments
  record runs over the scratch clone with its line that blanks the key taken out, the exit is 0 and no line says
  `stale waiver`.
  Red when: a row stays that is no violation, or a row went that still is one.
  figure: 30 is PINNED 2026-12-25, 42 rows less the 12 of section 4.
- **AC12** — When `grep -n "3 product paths\|bound 3 path" help/red-fix-lane.md tools/memory-tree/README.md` runs, it prints
  nothing. `help/red-fix-lane.md` holds the line of section 4 that names both ways out, and says that a generated file counts
  unless its check passes. `tools/run-gates/README.md` names `--fresh`.
  Red when: a page still states the file count.

## 7. Gates

The quick checks, `tools/run-gates/pass-legs.sh`, run after this unit. No suite runs whole.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `routed commits name a specced unit` · `routed-commits selftest` · `run-gates canary` · `pre-push self-test` · `govkit selftest` · `policy fixtures` · `kit/dogfood doc parity` · `straggler-guard arms` · `transition-audit arms` · `recall floor` · `recall floor arms` · `docs`

New arm: tools/memory-tree/routed_commits.py · covers AC1 AC6 AC8 AC9 AC10 · in `--selftest`: four files inside the bound, one line over it, a binary file, the counter for the question, the unknown id with a valid, an invalid and no trailer, and the way out in all three outputs; staged by the file count put back, and by the lane test reading the ids · none
New arm: tools/run-gates/run-gates.test.sh · covers AC2 AC3 · beside the `1t` arms: a fixture kit with a row that has a check, a row that takes the kit's `[check]`, and a row with neither; staged by the join cut, and by a check that exits 1 · none
New arm: .githooks/pre-push.test.sh · covers none · the commit of the `rl` block grows past the line bound, since four files with eight lines are no longer over; staged by the old commit, which now lands · none

## 8. Open questions

- **F1 — Which commit does a check read as the default branch?** The roles render reads some policy keys at the landed
  revision. The answer for one commit then depends on what the checkout calls the default branch.
  - (a) The graded commit itself. The scratch repository has no remote and its `main` is that commit. One commit always gets
    one answer. A branch that changes a roles key and renders before it lands reads as not fresh, and needs a unit.
  - (b) The real remote default branch. It is what the author's own check read. The answer for a landed commit can change
    when a later landing moves a roles key, so a commit that was inside the limits can become a violation.
  - Recommendation: (a). TOOL-aLapsedWaiver-3 files landed violations in a file, and an answer that moves would make its rows
    wrong. Under (a) the checks of `e5b59e23f1`, `d1df0f2d9e` and `1dcad425d4` passed (PINNED 2026-12-25). `f98add18f7`,
    `d6fd2e0922` and both hand edits were run only in a clone with the real remote, as (b). AC4 and AC5 observe them.
- **F2 — Is a fresh answer stored?** The brief does not name a store.
  - (a) Yes, in the history verdict store, and only a fresh answer.
  - (b) No. Every run of the leg makes five checkouts and runs their checks, some minutes on each bar. Remote CI pays this
    under either option.
  - Recommendation: (a). The store exists, the leg uses it already, and an answer for one commit does not change under F1 (a).
    Under F1 (b) a stored answer would hide a later change, so (b) is the safe pick there.

## 9. Revision log

- rev-1 · 2026-12-25 · initial draft, from `2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief`.

## 10. Reuse audit

No scout record of this build names the unit. The seams were read in the code, and this unit extends each:

- `check_red_fix_limits`, `check_routed_commits`, `load_spec_paths` and the message arm of `main`, all in
  `tools/memory-tree/routed_commits.py`.
- `read_descriptors`, `resolve_argv`, `check_when`, `resolve_bash` and `run_command` in `tools/run-gates/regen.py`. Its
  `build_items` is left alone, since it drops a row with no `check`.
- `tools/memory-tree/history_store.py`, the store the same leg already keeps its commit records in.
- `resolve_kit_dir` in `tools/memory-tree/backlog.py`, by which the leg already finds the run-gates and policy kits.

For the freshness of one commit's file no existing seam fits. `regen.py --check` answers for a working tree and for every
kit. `tools/policy/guard.py` answers for the staged change alone. `run_witness_commands` in `tools/loop/loop_witness.py` runs
commands in a linked worktree, which section 4 rejects here. `check_generated_output` in
`tools/unattended/lib-unattended.sh` says whether a declared output covers a path, and runs no check.

Recall returned TOOL-aNimbleMend-10, TOOL-aNimbleMend-8, TOOL-aTemperedLane-1 to -3 and the ask TOOL-dLinkedLibrary-120, whose
eight waived commits are among the rows of section 4.

Recall terms used: red-fix limits generated render freshness regen check descriptor guarded-paths waiver checkout
