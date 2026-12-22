---
name: a-gate-that-walks-the-repo-root-reads-other-worktrees
description: a gate that lists its files by walking the disk from the repo root also reads every untracked worktree an adopter parks inside the tree, so it reds on files the commit does not hold, and an attribution re-run in a fresh worktree calls that red OWN
kind: class
cause: paths
language: python
platform: any
from: none — filed from an incident, not a review finding
---

# A gate that walks the repo root reads other worktrees

## Symptom

A scanner builds its population with `rglob`, `os.walk` or `find` from the repository root. Some
adopters keep their linked worktrees INSIDE the primary tree, at .claude/worktrees/<name>/, untracked.
The walk descends into each one, so the gate grades one copy of every file per live worktree, each at
another commit. It reds on findings the commit under test does not contain.

The red cannot be reproduced where it was written. A gate is developed in a worktree, and a worktree
holds no nested worktrees, so it is green there for its whole life. It reds only in the primary tree,
which is where landings run, so it surfaces at the worst moment and looks like the landing broke it.
The run-gates red-leg attribution re-runs a red leg in a fresh worktree too, so it saw green and
labelled the red OWN. Since `TOOL-cFencedWalk-1` it also runs the leg at the run's own commit in a
clean checkout, and green there reads ENVIRONMENT, which passes where INHERITED does. It still reads
OWN when the diff touches the leg's comparator or the tracked tree differs from HEAD, so an OWN
verdict on a walking leg is still not evidence.

## Where it bit

`tools/gate-lint/ps-hygiene.py` walked the root with `root.rglob("*.ps1")` and a `SKIP_DIRS` prune.
On 2026-10-11 NicoCares' lander went red on 6 findings, every one in an untracked worktree copy of a
script, and the attribution called it OWN. nc's first local fix, `PKG-bStitchedFerry-3`, pruned
`worktrees` from the walk; a govkit pull overwrote it with gov's bytes, because the file is gov's.
nc's second fix, `PKG-bIndexedHarrow-1`, is the one gov took as `TOOL-cListedCensus-1`.

## The fix

When the question is about the COMMIT, take the population from the index: `git ls-files -z` with
`cwd` at the root, as `tools/gate-lint/sh_hygiene.py`, `encoding_posture.py` and now `ps-hygiene.py`
do. Pruning one directory name from the walk fixes one adopter's layout and still grades every other
untracked file.

The listing must be at least as wide as the walk it replaces. A git pathspec glob is case-sensitive
even under `core.ignorecase`, so `-- '*.ps1'` dropped a tracked `Deploy.PS1` that `rglob` graded on
Windows, and the scanner certified the narrower population clean. List with no pathspec and match
the suffix case-insensitively. `sh_hygiene.py` (`*.sh`) and `encoding_posture.py` (`.endswith(".py")`)
still match case-sensitively; that is `TOOL-cListedCensus-2`.

Converting a walk brings new failure modes, and each needs a refusal rather than a green: a dead
`git ls-files`, a listing that does not decode, and an empty listing each yield zero files. Observe
four cases: a tracked violation reds, the same bytes untracked do not, an upper-case suffix reds,
and an empty tracked set refuses.

A walk is still right when the question is about the disk, such as a generated artifact that is
never committed. Say which question the gate asks.

## Gated by

The instance has a check and no gate. `ps-hygiene.py --selftest` stages a BOM-less copy untracked
under a nested worktree path and asserts it is not graded, with the same bytes staged as the red
control, and tracks a sub/ü.PS1 that must red. No leg runs it, held or otherwise, because the kit
declares no ps-hygiene leg and wiring one is a later unit. Run it by hand after editing the scanner.

The class: no machine gate, because a walk is legitimate wherever the question is about the disk. The
documented check is a survey. Its predicate, run with `git grep -nE` over `tools` and `skills` with
the pathspecs `*.test.*`, `*selftest*`, `*_test.py` and `*test_*` excluded, is any one of:
`os\.walk\(` · `\.rglob\(` · `glob\([^)]*\*\*` · `recursive=True` · `find \.( |$|;)` ·
`find "?\$\{?(ROOT|root|top|TOP|REPO|repo|TARGET|target)\b`. For each hit, read where it starts,
whether it can reach a nested checkout, and whether its question is about the commit.

The survey at `e5a3c791` (`TOOL-cFencedWalk-4`), 66 hits:

| Hit | Starts at | Reaches a nested checkout | Question |
|---|---|---|---|
| `tools/codebase-map/map_extractors.py@65684817:345` | each declared shell-extractor root | only if a root holds one | commit |
| `tools/codebase-map/map_lib.py@7a00bd27:266`, `:284` | an inventory's declared base | only if the base holds one | commit |
| `tools/codebase-map/map_lib.py@7a00bd27:350`, `:476`, `:551` | a symbol layer's declared base | only if the base holds one | commit |
| `tools/codebase-map/map_lib.py@7a00bd27:682` | the root, on the fallback when `git ls-files` fails | yes, outside `.claude/`, which it prunes | commit: `TOOL-cFencedWalk-5` |
| `tools/codebase-map/map_lib.py@7a00bd27:769` | each top-level directory the symbol list names | only if one is `.claude/` | commit, for a ranking |
| `tools/playbook/check_layers.py@ba8f4093:189` | the root, only where it holds no `.git` | no linked worktree: an export has none | the disk, there being no commit |
| `tools/memory-tree/adopt-memory-tree.sh@8e76db98:846`, `:849` | the root, at scaffold time | no: nested checkouts are cut since `TOOL-cFencedWalk-3` | the tree before its first commit |
| `tools/check-spec-tokens.py@1b87dc32:2512` | one build's `spec/` | no | disk: uncommitted siblings |
| `tools/drift-audit/drift_report.py@929b016e:1034`, `:1479` | `<memory root>/builds/*/spec/` | no | commit |
| `tools/govkit/docs_leg.py@fe1c6faf:486`, `:575`, `:987` | `help/` | no | commit |
| `tools/loop/loop_lib.py@4381a69d:1971` | one build's records | no | disk |
| `tools/memory-tree/build_records.py@d031be55:2639` | one build's `spec/` | no | disk |
| `tools/playbook/render_playbook.py@b03663a7:4493` | `help/reference/` | no | disk: orphan pages |
| `tools/roles/handoff.py@f1dfa650:2760` | one build's `spec/` | no | disk |
| `tools/run-gates/measure_legs.py@c08ffb26:1304` | the legs' scratch directory | no | disk |
| `tools/govkit/upgrade_walk.py@bf1ca7c3:453`, `:531` | a generated scratch target | no | disk |
| `tools/workflows/check_by_design_parity.py@ecca2c63:203` | two kit directories | no | commit |
| `tools/workflows/review_replay.py@9b75a42f:169` | the directories `--corpus` names | only if one holds one | commit |
| `tools/codebase-map/dossier_move.py@7ac271ff:359`, `:437`, `:479` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/gate-lint/sh_hygiene.py@90d0bc1f:2467`, `:2469` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/govkit/upgrade_steps.py@8fbdc4c6:3794`, `:4093` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/lib/history_store.py@40eeb4d4:779` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/loop/budget.py@255b7cc0:1790` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/memory-tree/history_store.py@40eeb4d4:779` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/memory-tree/ratchet.py@6d6364e5:1182` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/memory-tree/reuse_entries.py@449ad324:526` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/memory-tree/routed_commits.py@34ef7a82:2187`, `:2210` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/policy/check_policy.py@14bfeabb:2131`, `:2301`, `:5236`, `:5447`, `:8018`, `:8038` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/roles/render_agents.py@dd696425:1440`, `:1452`, `:1597`, `:1652` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/run-gates/measure_legs.py@c08ffb26:2651`, `:3272`, `:3291`, `:3293`, `:3639`, `:3737`, `:3867` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/runlog/extract.py@35e4a391:333` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/runtime/act.py@ed828124:566` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/runtime/commit_keys.py@ec2c6cc8:510` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/runtime/intake.py@21982ed0:439` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/unattended/history_store.py@40eeb4d4:779` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/unattended/landing_run.py@71e526f5:404` | a self-test's own fixture, or a string it feeds a scanner | no | disk |
| `tools/workflows/replay_scorer.py@5633e5eb:2858`, `:2859`, `:2860` | a self-test's own fixture, or a string it feeds a scanner | no | disk |

The one root walk that asks about the commit and can still reach a nested checkout is the
`tools/codebase-map/map_lib.py@7a00bd27:682` fallback. It runs only when git fails, and it prunes `.claude/`, so nc's layout is
safe; a checkout parked anywhere else is counted. That is `TOOL-cFencedWalk-5`. The subtree walks
reach a nested checkout only where an adopter declares a root that holds one, which no recorded
adopter does.
