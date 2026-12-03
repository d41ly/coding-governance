# TOOL-aMendedHold-6 — the branch-guard suite's derived-leg fixture carries the runner kit's python files

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aMendedHold-6-widen-1.md](../build/2026-12-03-build-TOOL-aMendedHold-6-widen-1.md) | widen | — |
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `branch-guard self-test` fails alone at 41554698 on four arms over the derived pre-commit
legs. The suite's fixture copies two files of the runner's kit, and the commit-time list program
has imported two more since. The fixture changes to carry what a root install carries, so the four
arms read the hook again and not an import error.

## 2. Scope (IN)

- **S1** — The derived-legs block of `.githooks/pre-commit.test.sh` copies the runner and every
  tracked python file directly in the runner's kit directory into the fixture's `run-gates/`, in
  place of the runner and `precommit.py` alone. Observed by AC1 and AC2.
- **S2** — The block refuses with exit 2, as its missing-runner line does, when the copied set
  holds no `precommit.py`. Observed by AC1.
- **S3** — The leg is green alone at the fix commit with no arm removed or loosened. Observed by
  AC3.

## 3. Non-goals (OUT)

- No edit to `tools/run-gates/precommit.py`, `tools/run-gates/held_halves.py` or
  `.githooks/pre-commit`. The defect is in the suite, and section 4 says why.
- No edit to an arm's expectation. The four `ck` lines and their `case` patterns stay byte-identical.
- No new path on the leg's `guard` in `tools/gate-legs.json`. The leg's guard does not name the
  runner's kit, which is why the import landed without tripping it. Widening a guard is a change
  the brief reserves for the owner, so it is named in this unit's return and not built.
- No copy of the kit's self-test suites, shell libraries or data files into the fixture.

## 4. Design

### The reading, diagnosed

The block builds a throwaway repository with a root install: the runner and `precommit.py` copied
into `run-gates/`, and a two-row `gate-legs.json` at the root
(`.githooks/pre-commit.test.sh@250015c6:302`). The hook calls the runner with `--precommit`
(`.githooks/pre-commit@2f5585c7:334`), and the runner hands over to `precommit.py` beside it
(`tools/run-gates/run-gates.sh@4d214623:399`).

`precommit.py` imports its sibling `held_halves` at load
(`tools/run-gates/precommit.py@245c835e:46`), for `held_halves.py#load_manifest`. That sibling
imports `profile_bar` at load in turn (`tools/run-gates/held_halves.py@396b210f:46`). Commit
`55e427e66` added the first import, as TOOL-dWitnessedBar-51 S47, and did not touch the suite. In
the fixture neither sibling exists, so `precommit.py` dies on `ModuleNotFoundError`, prints no
`pre-commit:` line, and exits 1. The hook then refuses every commit that reaches the derived call.

| Arm at the base | What the import error does to it |
|---|---|
| AC2, a staged `a/` path | no `A RAN` and no `pre-commit: A ok`, so the arm reads 1 |
| AC3, leg A failing | no `pre-commit: A FAILED (rc 1)`, so the `case` falls to 0 where 1 is wanted |
| AC3, A restored | the hook exits 1 and the commit is refused |
| AC2, an unrelated path | no `pre-commit: A not tripped`, so the arm reads 1 |

The fifth arm of the block removes `run-gates/` first, so it never reaches the import and stays
green. That matches the base reading: four arms red and one green.

A probe on 2026-12-02 reproduced it outside the suite. A hand-built fixture with the same manifest
and only `precommit.py` copied printed `ModuleNotFoundError: No module named 'held_halves'`. With
`held_halves.py` added it named `profile_bar`. With both it printed `A RAN` and
`pre-commit: A ok` and exited 0.

### Product or suite

The defect is in the suite. The run-gates kit ships whole: its descriptor's first file rule is
`include = "**"` (`tools/run-gates/kit.toml@e2563356:28`), so every install that holds
`precommit.py` holds both siblings beside it. One manifest reader for the kit was a deliberate
product change. The fixture went stale against it by modelling an install no adopter has.

### The fix

The block already resolves the tracked runner into `rg_src`. It lists the tracked python files
directly in that file's directory, with one `git ls-files` over a `:(glob)` pathspec ending in
`/*.py`, and copies them beside the runner in one `cp`. PINNED 2026-12-02: that pathspec lists 16
files at 41554698. The list is read from the index at run time, so a later sibling import needs
no edit here. A set that lacks `precommit.py` exits 2 with a `FAIL` line naming it.

The arms then assert the same contract against the same fixture manifest. The count the suite
prints on its `passed, failed` line does not move.

### Alternatives rejected

- Naming `held_halves.py` and `profile_bar.py` on the `cp` line. It closes today's reading and
  reds again, unseen in the held tier, at the next sibling import.
- Copying the whole kit directory. It adds the kit's suites and data to every run and observes
  nothing more.
- Giving `precommit.py` its own inline manifest reader again. It undoes a deliberate product
  change to satisfy a fixture.

### Files touched (estimate)

- `.githooks/pre-commit.test.sh`

## 5. Acceptance criteria

- **AC1** — When `git grep -n -e 'ls-files' -e 'precommit.py' -- .githooks/pre-commit.test.sh` runs
  at the fix commit, the derived-legs block shows one tracked-file listing of the runner's kit
  directory feeding the copy, and one exit-2 refusal naming `precommit.py`.
  Red when: the `cp` line still names `precommit.py` as its only python file.
- **AC2** — When a hand-built repository holds the block's two-row `gate-legs.json`, an `a.sh`
  that prints `A RAN`, a staged `a/x`, and the files the block's listing names copied into a
  root-install kit directory, the copied `precommit.py` run from the repository root prints
  `pre-commit: A ok` and exits 0.
  Red when: only `precommit.py` is copied, which prints `ModuleNotFoundError` and exits 1.
  - `fixture:` a repository under `%TEMP%`, at a short path; the tree holds none.
- **AC3** — When the leg `branch-guard self-test` runs alone, it exits 1 at 41554698 and 0 at the
  fix commit, and the sum on its `passed, failed` line at the fix commit is not below the base's.
  Red when: any of the four arms section 4 tabulates still reads the wrong exit.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `figure:` DERIVED, both sums read from the two runs' own last lines.

## 6. Gates

`branch-guard self-test` · `lexicon naming predicates` · `straggler-guard arms` · `transition-audit arms`

The main loop observes the first leg red at the base and green at the fix commit, alone, and
records both readings under `build/`. This unit adds and moves no arm.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 9. Reuse audit

The seam is the suite's own derived-legs block and its `rg_src` resolution, in
`.githooks/pre-commit.test.sh`; the fix extends that one `cp`. `tools/codebase-map/reuse_lookup.py`
was asked "pre-commit hook fixture copies the runner kit files into a throwaway repo" and ranked
`resolve_kit_dir` and `run_fixture_git` first. Neither is used: the block is shell, it already
holds the kit directory in `rg_src`, and it runs git directly throughout.

Recall terms used: precommit derived legs fixture held_halves load_manifest branch-guard self-test
hook runner sibling import
