# TOOL-aSingleRefusal-3 — the build index is graded and rendered from the index git hands the hook

**Status:** CLOSED · rev-2 · 2026-12-24 · node a · Tier-2 · base e0f261ed · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md) | log | TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-5 TOOL-aSingleRefusal-7 |
| [2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md](../build/2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md) | log | TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-5 TOOL-aSingleRefusal-7 |
| [2026-12-24-build-TOOL-aSingleRefusal-3-deviation-1.md](../build/2026-12-24-build-TOOL-aSingleRefusal-3-deviation-1.md) | deviation | — |
| [2026-12-24-build-TOOL-aSingleRefusal-3-widen-3.md](../build/2026-12-24-build-TOOL-aSingleRefusal-3-widen-3.md) | widen | — |
| [2026-12-24-prompt-TOOL-aSingleRefusal-3-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aSingleRefusal-3-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aSingleRefusal-3-2-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aSingleRefusal-3-2-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aSingleRefusal-3-3-builder.md](../prompts/2026-12-24-prompt-TOOL-aSingleRefusal-3-3-builder.md) | log | — |
| [2026-12-24-review-TOOL-aSingleRefusal-3-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-aSingleRefusal-3-closing-diff-round2.md) | diff-review | TOOL-aSingleRefusal-4 |

<!-- /gen:spec-records -->

## 1. Goal

The build index inside a commit names only what that commit holds, and a commit is not refused for a file it does not
hold. This answers H1 (ids 2, 4 and 12) of `2026-12-24-review-TOOL-aSingleRefusal-1-closing-diff-round1`.

## 2. Scope (IN)

- **S1** — The hook hands `GOV_HOOK_INDEX`, the path of the index git gave it, to the staged hygiene leg, to the two calls
  of the index generator and to the red-fix join. Observed by AC1, AC2 and AC5.
- **S2** — `GIT_ENV_LEAKS` in `tree_lib.py` leaves `GIT_INDEX_FILE` out where `GOV_HOOK_INDEX` holds the same path. Every
  reader that takes the tuple then lists that index. Observed by AC1 and AC2.
- **S3** — Without the variable, or with one that names another path, `GIT_INDEX_FILE` stays on the list for every reader,
  as today. Observed by AC4.
- **S4** — The red-fix join of a commit that stages no memory path runs under the handed index. Observed by AC5.
- **S5** — A correct commit given paths lands beside a staged record that it does not name. Observed by AC3.
- **S6** — A clean commit starts no process it did not start before. Observed by AC6.
- **S7** — Four arms with the real generator stand in the hook's suite. Observed by AC7.

## 3. Non-goals (OUT)

- An edit of `tools/memory-tree/gen_build_index.py`. Spec 1 bars one, and this unit needs none. It goes on top of spec 1,
  whose text stays as it is.
- The derived legs, the policy guard, the frozen-spec check, the date-cutoffs check and the lexicon do not get the
  variable. The frozen-spec check still lists its records from the repository's own index.
- The copies of the tuple in `commit_trailers.py` and `history_store.py`. They read commits and never an index.
- `gen_build_index.py --print-bindings`. The staged leg does not run it.
- A suite run whole. Each new arm runs by itself.

### Edges

- **hands-off** `TOOL-aSingleRefusal-4` — the entries for `tree_lib.py` and `gen_build_index.py` in the guard of the
  `branch-guard self-test` leg, so that row is edited once.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| Under `-a` or given paths, git hands the hook a separate index. The hook keeps its absolute path | `.githooks/pre-commit@16f2b4c4:60` |
| `with_hook_index` puts it back as `GIT_INDEX_FILE` for one command | `.githooks/pre-commit@16f2b4c4:62` |
| The one list of what a git reader of the kit drops, `GIT_INDEX_FILE` among it | `tools/memory-tree/tree_lib.py@8ab7c7ad:663` |
| The generator lists files through `run`, which drops the whole list | `tools/memory-tree/gen_build_index.py@e4d9ed8c:457` |
| Four places in the generator put `GIT_INDEX_FILE` back by hand, for the staged paths and the final add | `tools/memory-tree/gen_build_index.py#read_staged_paths` |
| The red-fix join runs outside `with_hook_index` | `.githooks/pre-commit@16f2b4c4:481` |

The readers that take the tuple of `tree_lib.py`, and so follow it without an edit:

| Reader | Where |
|---|---|
| the generator's `run` and its render state | `tools/memory-tree/gen_build_index.py#_build_git_env` |
| the shared byte reader | `tools/memory-tree/tree_lib.py#read_git_output` |
| the as-built view, and the record list of `build_records.py` | `tools/memory-tree/design_lib.py#run_git` |
| the library views and the research returns | `tools/memory-tree/research_returns.py#run_git` |
| the origin of a record | `tools/memory-tree/record_origin.py#run_git` |
| the commits that `build_records.py join red-fix --staged` reads | `tools/memory-tree/routed_commits.py#run_git` |

`commit_trailers.py` and `history_store.py` hold the list as a literal of their own. A trace of every git child of
`gen_build_index.py --check --staged`, with S1 and S2 applied, shows two calls that still drop the index: the `git log` of
the first and the `git rev-parse` of the second (PINNED 2026-12-24, node a).

### The change

In `tools/memory-tree/tree_lib.py`, directly after the tuple:

```python
if os.environ.get("GIT_INDEX_FILE") and os.environ.get("GOV_HOOK_INDEX") == os.environ["GIT_INDEX_FILE"]:
    GIT_ENV_LEAKS = tuple(name for name in GIT_ENV_LEAKS if name != "GIT_INDEX_FILE")
```

The comment above the tuple gains the reason in one sentence. In `.githooks/pre-commit`, the prefix
`GOV_HOOK_INDEX=$hook_index` stands before five calls:

1. the staged hygiene leg, at its first grading;
2. the same leg, at its second grading;
3. `write_commit_render` with the index generator's `--write`, and not its call with `gen_map.py`;
4. the generator's `--write-staged`;
5. `join red-fix --staged`, which also gains `with_hook_index`.

This is shorter than the report's fix. The report passes an opt-in through five readers, and all five take one tuple.

### Why a stray index cannot use it

- The value is a path and not a switch. It vouches for the one index it names, so a `GIT_INDEX_FILE` that points elsewhere
  is dropped as today.
- Where git hands the hook no index, `hook_index` is empty and nothing is vouched for.
- The derived legs make scratch repositories. They never see the variable, so none of them reads this repository's index.
- One reader on the hygiene leg's path makes a scratch repository, `asbuilt_view.py#read_info_merge`. It reads attributes
  there and lists no file.

The knob class `a-runner-knob-owes-a-push-class` asks which push class a new variable has. This one owes none, for two
reasons. The bar's runner does not read it. A caller who exports it on a push changes nothing, because `.githooks/pre-push`
unsets `GIT_INDEX_FILE` and the two must be equal.

### What each case gives

| Case | Before | After |
|---|---|---|
| A record is taken out with plain `rm`, then `git commit -a` or by path | the README in the commit still names it | the README does not name it |
| A record is staged, the index is rendered, and only the rendered files are committed by path | passes, with an index that names a file the commit lacks | refused, and the entry names the record |
| A commit given paths changes the prose of a build README, beside a staged record it does not name | refused as stale | lands |

In the second case the render is owed and declined, because the record is untracked in the index this commit holds. All
three were replayed under both hooks on the fixture below (PINNED 2026-12-24, node a), with the results of the table.
On a clone of this repository, the first and the third landed in one try under the new hook, with the README right.

### The parity checks over the tuple

Three checks compare or export the whole list: the self-tests of `routed_commits.py` and `gen_build_index.py`, and
`tools/check-spec-tokens.test.sh`. None runs from this hook, and none sets the two names to one path, so each still sees the
whole list. `build_records.py` sets the list aside only in `run_fixture`, which the staged join does not reach.

`check-memory-hygiene.test.sh` keeps `_pyexempt`, the list of environment names that the kit's python reads. The new name
joins it with its reason, as `GOV_INDEX_SET_STDIN` did.

### The arms

They stand in `.githooks/pre-commit.test.sh`, on the fixture `init_refusal_repo` makes, with three changes to it:

- the kit's python is copied over the stand-in generator, and a small memory tree with one build and one prompt record is
  rendered and committed;
- the hygiene stand-in calls the real `gen_build_index.py --check --staged`, and prints the build-index refusal line when it
  fails;
- the policy stand-in answers `on` for `memory.staged-render`, `stored` for `tests.history-verdicts` and nothing for any
  other key.

A prototype of these arms ran against both hooks. Its commits took 6 to 53 s each on a loaded machine (PINNED 2026-12-24,
node a). The suite's ceiling is 300 s, and its reading in `tools/run-gates/ceiling-evidence.txt` is 28.6 s (PINNED
2026-09-24). Its row in `tools/run-gates/selftest-budgets.txt` allows 60 s (PINNED 2026-12-24), so the close reads the suite's
time again.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `GOV_HOOK_INDEX` | environment variable, set by `.githooks/pre-commit` and read by `tree_lib.py` | none declared |

No function is minted.

### Rollout

Live at the merge, with no switch. A new hook beside an older kit sets a variable nobody reads, and an older hook beside a
new kit sets none. Both behave as before this unit. The lander mints the memory-tree kit's version.

### Files touched (estimate)

- `.githooks/pre-commit`
- `.githooks/pre-commit.test.sh`
- `tools/memory-tree/tree_lib.py`
- `tools/memory-tree/check-memory-hygiene.test.sh`
- `memory/project/shell-role.txt`

`memory/project/shell-role.txt` takes the suite's grown row through `ratchet.py widen`.

### Alternatives rejected

- **An opt-in in each reader.** Five edits that must stay alike, where one tuple already feeds them all.
- **Keep `GIT_INDEX_FILE` always.** A hook of another repository would then steer a reader, which the list exists to stop.
- **A plain `1` as the value.** It would vouch for whatever `GIT_INDEX_FILE` holds.
- **Correct the help pages instead.** The commit would still carry an index that names a file it lacks.

## 5. Production-readiness checklist

- security — The value names one path, and any other index is dropped as before.
- perf / scale — One comparison of two strings at import. No process is added. Four clean commits on the fixture
  under each hook had a median of 12.7 s with the old one and 12.7 s with the new (PINNED 2026-12-24, node a, loaded).
- error / empty / loading states — No handed index, an empty value and a value that names another path are S3.
- observability — The refusal's entry names the record that is staged and not in the commit.
- risks — A reader that takes the tuple and works in another repository would list this one's index. The trace found none.
- testing — Four arms with the real generator, a trace by hand, and a replay on a clone of this repository.
- migration — N/A: no stored shape changes, and reverting the commit restores the old answers.
- user docs — No page changes. `help/commit-checks.md` and `help/commit-render.md` say that every check reads what the commit
  holds, and this unit makes that true.

## 6. Acceptance criteria

The fixture is the one section 4 describes. The clone is a scratch clone of this repository with the changed hook and kit.

- **AC1** — When a prompt record is taken out with plain `rm` and committed beside another changed memory file, by
  `git commit -a` and again by `git commit -- <paths>`, each lands in one try. `git show HEAD:<build README>` does not name
  the record, and a full `gen_build_index.py --check` exits 0.
  Red when: the two lines of `tree_lib.py` are cut.
- **AC2** — When a second record is staged, the index rendered with `--write`, and only the rendered files are given to
  `git commit -- <paths>`, the commit is refused and `git rev-parse HEAD` is unchanged. The line under the build-index entry
  names the record.
  Red when: the prefix is cut from the hygiene leg's calls.
- **AC3** — When the same record is staged, a line of prose is added to the build README and `git commit -- <build README>`
  runs, the commit lands in one try. `git status --short` still shows the record as staged.
  Red when: the two lines of `tree_lib.py` are cut.
- **AC4** — When `python -c "import tree_lib; print('GIT_INDEX_FILE' in tree_lib.GIT_ENV_LEAKS)"` runs in the kit, it prints
  `True` with neither variable set, with `GIT_INDEX_FILE` alone, and with the two naming different paths. It prints `False`
  with the two naming one path.
  Red when: any set value of `GOV_HOOK_INDEX` is taken as consent.
- **AC5** — When `grep -c 'GOV_HOOK_INDEX=\$hook_index' .githooks/pre-commit` runs, it prints 5. The line of
  `join red-fix --staged` holds `with_hook_index`, and no line of the derived legs holds the variable.
  Red when: a derived leg is given the variable, or a call of section 4 is not.
- **AC6** — When a commit that changes one memory file and leaves nothing stale runs in the clone under `bash -x`, the trace
  starts the same commands under the old hook and the new one.
  Red when: a second grading or a new process is added.
- **AC7** — When the block of the new arms runs by itself, with the helpers it calls, each arm prints its `ok` line. The
  hygiene stand-in of that block runs the kit's own `gen_build_index.py --check --staged`.
  Red when: the stand-in answers from its own text and never asks the generator.

## 7. Gates

The bar runs once, at the end of the build. The pass legs run after this unit. No suite runs whole.

These suites stay owed to the bar, since a unit does not run them: branch-guard self-test, memory-hygiene self-test,
build-index selftest, routed-commits selftest and policy fixtures.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `branch-guard self-test` · `memory-hygiene self-test` · `recall floor` · `recall floor arms`

New arm: .githooks/pre-commit.test.sh · covers AC1 AC2 AC3 · one record taken out and committed by `-a` and by path, one staged and not named, and a correct commit beside it; staged by the two lines of `tree_lib.py` cut, and by the prefix cut from the hygiene leg · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft, from H1 of `2026-12-24-review-TOOL-aSingleRefusal-1-closing-diff-round1`.
- rev-2 · 2026-12-24 · §4 · fold: the table of readers names the red-fix join's own git runner, per
  `2026-12-24-build-TOOL-aSingleRefusal-3-deviation-1`; no design change.

## 10. Reuse audit

No scout record of this build exists. The seams were read in the code:

- `GIT_ENV_LEAKS` of `tree_lib.py`, the one list that every reader on the render path takes.
- `hook_index` and `with_hook_index` of `TOOL-aSingleRefusal-1`, which hold the path and hand it on.
- `init_refusal_repo`, `run_form_commit` and `check_reason_line` in the hook's suite.
- The `_pyexempt` row of `GOV_INDEX_SET_STDIN`, the precedent for a variable that a shell hands to the kit's python.

No existing seam fits the consent itself: no variable of the hook or the kit names the index a caller vouches for.

`gotchas.py --for-paths` over the touched files selects `decision-re-derived-by-a-second-process`, answered by one index for
the grading, the render and the commit. It selects `index-derivation-reads-a-half-staged-move-as-a-deletion`: a new half of a
move that the commit does not name is refused by name in AC2. It selects `held-suite-guard-misses-a-sibling-kit`, answered by the
hand-off of section 3, and `a-runner-knob-owes-a-push-class`, answered in section 4. It selects
`fixture-plants-a-state-no-writer-makes`, answered by the real generator in the arms.

Recall terms used: GIT_INDEX_FILE GIT_ENV_LEAKS handed-index next-index partial-commit opt-in run_git _build_git_env staged-listing false-stale render-key hook-index red-fix-limits
