# TOOL-dMendedShelf-8 — the annotations and review-replay fixture repositories open on `main`

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes DEPL-dBlankedReceipt-11 DEPL-dBlankedReceipt-7

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedShelf-8-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedShelf-8-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dMendedShelf-8-deviation-11.md](../build/2026-12-23-build-TOOL-dMendedShelf-8-deviation-11.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-23-prompt-TOOL-dMendedShelf-8-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-8-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-8-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-8-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-8-fold.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-8-fold.md) | research | — |
| [2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The annotations self-test reds all 20 of its plants and the review-replay self-test 5 of its 39 arms,
PINNED to held run 51049694464, for one reason. Each fixture repository is made with a bare
`git init`, so its branch is whatever the machine's `init.defaultBranch` says. On the runner that is
`master`, and the policy reader then finds no `main` to fall back to. This unit makes every fixture
repository of the two suites open on `main`, so neither reads the machine's git configuration.

## 2. Scope (IN)

- **S1** — `tools/memory-tree/annotations.py#build_scratch_tree` initialises its repository on `main`.
  Observed by AC1.
- **S2** — Every `git init` that `tools/workflows/replay_scorer.py`'s self-test runs initialises on
  `main`: the one in `check_code_plant`, and the ones in `derive_git_tree` and `derive_frozen_repo`.
  Observed by AC2.
- **S3** — A `grep` over both files finds no `git init` left without a branch. Observed by AC3.

## 3. Non-goals (OUT)

- `tools/policy/policy.py#derive_landed_revision`, whose `main` fallback and its refusal are
  `TOOL-dGroundRules-73`'s, read and left as they are.
- Setting `GOV_DEFAULT_BRANCH` in a fixture's environment. The reader would then answer from the
  variable rather than from a branch the repository holds, which is not what an adopter's clone does.
- Other suites whose fixtures run a bare `git init`. The class is named in §5 risks for the closing
  review's bug-class checklist.

### Edges

none

## 4. Design

The held log reads `refs/heads/main names no commit in this repository, and main is only the
fallback: this clone has no remote and GOV_DEFAULT_BRANCH is unset` on every red arm of both suites.
The fixture is the class `fixture-inherits-ambient-machine-state`: the runner's git leaves
`init.defaultBranch` unset, so it names `master`. This node's git also reads `master`, so the reds
reproduce here.

Each init gains `-b main`, which git has taken since 2.28. With the branch named, the reader's
fallback names a commit as soon as the fixture commits, and nothing reads the machine's setting.

On 2026-12-23 both suites' red arms were reproduced on this node under
`GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=init.defaultBranch GIT_CONFIG_VALUE_0=master`. The
`check_code_plant` cases `counts`, `slot`, `verdict`, `unpaired` and `corpus` refused at blob
`5633e5eb`, and passed with the init on `main`. The annotations plants `span-definition` and
`legacy-held` exited 2 at blob `26f2d4e9`, and exited 0 with the init on `main`. Each reading is
PINNED to its blob.

### Files touched (estimate)

- `tools/memory-tree/annotations.py` — S1, at `tools/memory-tree/annotations.py@26f2d4e9:1099`
- `tools/workflows/replay_scorer.py` — S2, at `tools/workflows/replay_scorer.py@5633e5eb:1889`,
  `:2252` and `:2316`
- no version constant moves on the branch: `KIT_MEMORY_TREE_VERSION` and the review-harness version
  line stay as BASE holds them, and the lander mints both at landing (`tools/push-main.sh@fab863cb:27`)

### Alternatives rejected

- `tools/lib/compare_base.py`, which the brief named as a seam. It reads the observed remote branch
  and never `GOV_DEFAULT_BRANCH`, and these fixtures have no remote, so it answers nothing here.

## 5. Production-readiness checklist

- security — N/A: fixture repositories under the suites' own temp folders.
- perf / scale — N/A: the init is the same call with one flag.
- error / empty / loading states — a git older than 2.28 refuses `-b`; the suites then fail at the
  init, naming it, rather than at the policy reader.
- observability — the arm labels are unchanged.
- risks — the same bare-init class may sit in other suites; the closing review's checklist selects
  `fixture-inherits-ambient-machine-state` over these paths.
- testing — AC1 and AC2 run each suite's failing arms under a forced `master` default, seen red at
  BASE.
- migration — N/A: no stored shape moves.
- user docs — N/A: no user-facing behaviour moves.

## 6. Acceptance criteria

- **AC1** — When a probe calls `annotations.run_plant` for each plant of `derive_plants` under
  `GIT_CONFIG_VALUE_0=master` as §4 sets it, every variant exits with the code its row wants. At BASE
  the `span-definition` variant exits 2 naming `main is only the fallback`.
  Red when: `build_scratch_tree` initialises without naming a branch.
- **AC2** — When a probe calls `replay_scorer.check_code_plant` for each case of `CODE_PLANTS` under the
  same forced default, each returns `why` of `None`. At BASE each raises `Refusal` naming the fallback.
  Red when: any `git init` of the scorer's self-test names no branch.
- **AC3** — When `grep -n "\"init\"" tools/memory-tree/annotations.py tools/workflows/replay_scorer.py`
  runs, every hit carries `-b` and `main` on its line.
  Red when: a fixture init is left bare.

## 7. Gates

`annotations selftest` · `review-replay selftest` · `annotations-read self-test` · `spawn-guard self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `kit epoch (shipped bytes move, the version moves)` · `memory hygiene` · `writing practice (records and units)`

New arm: tools/memory-tree/annotations.py · covers AC1 · the BASE bare init under a forced master default · none
New arm: tools/workflows/replay_scorer.py · covers AC2 · the BASE bare init under a forced master default · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §4 Files touched · folds `2026-12-23-build-TOOL-dMendedShelf-8-deviation-11`;
  no kit version constant moves on the branch, because the lander mints both at landing.

## 10. Reuse audit

No existing seam fits: the brief named `tools/lib/compare_base.py`, and §4's alternatives say why it
answers nothing for a fixture with no remote. Each init is extended in place. No reuse scout record
exists for this build, and the recall probe returned only the held-red ask filings, which is the
evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`
