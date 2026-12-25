# TOOL-aBusyIdler-5 — retired: sibling pass trees are not merged under one run of the hooks

**Status:** WONTDO · rev-1 · 2026-12-24 · node a · Tier-1 · base c98353bda3 · streams tooling · order 5 · retired: the siblings conflict, and one merge would land without its hooks (section 4)

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aBusyIdler-5-research-merges-and-load.md](../build/2026-12-23-build-TOOL-aBusyIdler-5-research-merges-and-load.md) | research | — |
| [2026-12-24-build-TOOL-aBusyIdler-1-research-stage-1-report.md](../build/2026-12-24-build-TOOL-aBusyIdler-1-research-stage-1-report.md) | research | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 |
| [2026-12-25-build-TOOL-aBusyIdler-1-agent-ledger.md](../build/2026-12-25-build-TOOL-aBusyIdler-1-agent-ledger.md) | log | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 |
| [2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md) | research | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 |
| [2026-12-23-prompt-TOOL-aBusyIdler-5-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aBusyIdler-5-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aBusyIdler-5-2-researcher.md](../prompts/2026-12-23-prompt-TOOL-aBusyIdler-5-2-researcher.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-5-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-5-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-5-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-5-2-spec-writer.md) | log | — |

<!-- /gen:spec-records -->

## 1. Goal

None is left. The unit was opened to merge sibling pass trees with disjoint write sets under one run of
the hooks. Research found that such siblings still conflict, that one merge commit would land without its
hooks, and that the saving is small.

## 2. Scope (IN)

- **S1** — This unit builds nothing. `tools/unattended/pass-tree.sh` keeps one `--no-ff` merge per pass,
  each with its own regeneration and its own hook run. Observed by AC1 and AC2.
- **S2** — Section 4 names the condition under which the unit is opened again. Observed by AC3.

## 3. Non-goals (OUT)

- Any change to `tools/unattended/pass-tree.sh`, `tools/run-gates/regen.py` or
  `tools/run-gates/precommit.py`.
- The queue by processor load. That is TOOL-aBusyIdler-6, which got no spec. Its answer is in the same
  research record.

## 4. Design

No change. The evidence is `2026-12-23-build-TOOL-aBusyIdler-5-research-merges-and-load.md`, under its
unit 5 candidates A to D. The merge code it read is the same blob at the base and at `d936222f8b`.

### What a merge costs today

- Regeneration and hooks took a median of about 207 s over 14 merges of `dFurnishedOrders` (PINNED 2026-12-23).
- The same steps took 96 s on a quiet machine and 634 s on a loaded one (PINNED 2026-12-23).
- So load explains the long merges better than the number of steps does.

### Alternatives rejected

- **A, one octopus commit for both siblings.** Lost. All four real pairs that could have been batched
  conflict in the README of their build, and git's octopus strategy refuses a merge that needs conflict
  resolution.
- **B, two chained merges with the hooks on the last only.** Lost. The first merge commit would land with
  stale generated files and no hook run, against the promise at
  `tools/unattended/pass-tree.sh@9db328f6:50`. A red would also name two siblings instead of one. The
  saving was about 1.5 min per unit under load and 28 s when quiet (PINNED 2026-12-23).
- **C, skip the stage 1 renders whose inputs did not move.** Not buildable yet. No stage 1 row declares its
  inputs, so a wrong guess would leave a stale render in the merge.
  The estimated saving is 0.3 min per unit when quiet and 0.7 min at the median (PINNED 2026-12-23).
- **D, run the derived pre-commit legs side by side.** Not settled, and small.
  The estimate is 6 to 10 s per commit when quiet (PINNED 2026-12-23).
  Nobody has timed each commit-time leg alone.

### When to open it again

Open the unit again when every stage 1 row that `tools/run-gates/regen.py` reads from the `kit.toml` files
declares its inputs. Candidate C is then the design to spec, not batching. Its first test changes each real
input of each row in turn and sees that row's render run. The check before the bar must still cover every
row.

### Files touched (estimate)

None.

## 5. Acceptance criteria

- **AC1** — When `grep -n "GIT merge --no-ff --no-commit" tools/unattended/pass-tree.sh` runs, it prints
  one line, inside `cmd_merge_tree`, which takes one pass branch per call.
  Red when: a merge of several siblings is added, or the join stops being `--no-ff`.
- **AC2** — When `git merge-tree --write-tree --name-only 6c1536c463 725fc625b4` runs, it exits 1 and names
  `memory/builds/dFurnishedOrders/README.md` as a content conflict. The two commits are the pass tips of
  units 52 and 57 of that build.
  Red when: siblings with disjoint write sets merge without a conflict, so candidate A lost for no reason.
  fixture: both commits are in this object database, on the branch of `dFurnishedOrders` and not on main.
- **AC3** — When `python tools/run-gates/regen.py --list` runs, each stage 1 item prints its write and its
  check and no inputs.
  Red when: the rows declare inputs, which is the condition for opening the unit again.

## 6. Gates

`memory hygiene`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-24 · initial draft, written as a retired unit.
