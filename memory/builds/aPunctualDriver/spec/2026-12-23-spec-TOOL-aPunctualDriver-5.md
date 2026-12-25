# TOOL-aPunctualDriver-5 — `--settle` takes a hand-off whose product is on main, though the record's own commit is not

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base 2199c446a0 · streams tooling · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aPunctualDriver-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aPunctualDriver-1-agent-ledger.md) | log | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-6 |
| [2026-12-23-build-TOOL-aPunctualDriver-4-research-owner-only-keys.md](../build/2026-12-23-build-TOOL-aPunctualDriver-4-research-owner-only-keys.md) | research | TOOL-aPunctualDriver-4 |
| [2026-12-23-build-TOOL-aPunctualDriver-5-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aPunctualDriver-5-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aPunctualDriver-5-deviation-9.md](../build/2026-12-23-build-TOOL-aPunctualDriver-5-deviation-9.md) | deviation | — |
| [2026-12-23-build-TOOL-aPunctualDriver-5-widen-5.md](../build/2026-12-23-build-TOOL-aPunctualDriver-5-widen-5.md) | widen | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md) | research | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-6 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-fold.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-fold.md) | research | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-4-question.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-4-question.md) | research | TOOL-aPunctualDriver-4 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-5-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-5-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-5-2-builder.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-5-2-builder.md) | log | — |
| [2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md) | diff-review | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-6 |
| [2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md) | diff-review | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-6 |

<!-- /gen:spec-records -->

## 1. Goal

A run that hands off after its product merge cannot settle until a later landing carries the hand-off commit. In dLinkedLibrary that
landing waited for a policy value only the owner may write. This unit lets `--settle` ask whether the product itself is on main.

## 2. Scope (IN)

- **S1** — `--settle` settles a hand-off whose own commit is not on the advertised tip, where `check_work_landed` reads the run's work
  landed there and nothing outside the build folder is left behind. Observed by AC1.
- **S2** — Every other hand-off is refused as today, by the one refusal that stands there, with the reason added. Nothing is written.
  Observed by AC2 and AC3.
- **S3** — The record it writes passes check 15 of `check-unattended.sh` with no change to that check. Observed by AC4.
- **S4** — The stops guide and the verbs guide state the new case, and say how an owed owner value is carried. Observed by AC5.

## 3. Non-goals (OUT)

- Any write of an owner-only value, and any reading of a bar's result. A red leg stays red until its cause is gone.
- `read_derived_phase`. `--status`, `--resume`, `--liveness` and `--preflight` read such a record as HELD until it is settled.
- `check_work_landed` and check 15. Both stay as they are.
- A new refusal in `tools/unattended/unattended.sh`.
- A hold under any other code, and the `ABORTED` and dead-lease branches of `--settle`.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| The `handed` branch settles only where `DP_BY` is `attended`, else it fails 100 | `tools/unattended/unattended.sh#run_settle` |
| `DP_BY` is `attended` only where the commit carrying the HELD record is on the advertised tip | `tools/unattended/unattended.sh#read_derived_phase` |
| The content predicate asks for the run's own commits in `base..witness`, each on the tip and none reverted | `tools/unattended/lib-unattended.sh#check_work_landed` |
| It does not ask whether the witness itself is on the tip, and it reads nothing after the witness | `tools/unattended/lib-unattended.sh#check_work_landed` |
| Check 15 reds a LANDED record whose witness, or whose `landed-derived` commit, is not on the tip | `tools/unattended/check-unattended.sh` |
| An `attended` record owes `units-at-landing`, `landed-derived` and `landed-by` | `tools/unattended/lib-unattended.sh#read_missing_landed_facts` |
| `--handoff` writes `units-at-landing` | `tools/unattended/unattended.sh#run_handoff` |

In the case, the hand-off commit `b632733a` stood on top of the landed product `1cea4b4b`, which was also its witness.

### The rule

`check_handoff_product <record>` stands beside `run_settle`. It answers 0, with `DP_LANDING` set to the witness and `DP_TIP` to
`ADVQ_SHA`, where all of these hold. Otherwise it answers 1 with the reason in `WL_WHY`. The cheap tests come first:

1. The witness resolves and is an ancestor of the advertised tip. Without this check 15 would red the record.
2. No commit that HEAD holds and the tip does not changes a path outside `memory/builds/<slug>/`. The read is
   `rev-list HEAD ^<tip>` into `diff-tree --stdin --root -r -c --name-only --no-renames`, the form `check-unattended.sh` uses with
   `--root` added. With `-c` a merge of main counts only the paths that differ from every parent. With `--root` a commit with no
   parent lists its paths too, so product work of an unrelated history merged into the branch is seen. A path is printed as it is,
   not escaped.
3. `check_work_landed <record> <tip>` answers 0. Its 1 and its 2 both refuse.

A git read that fails refuses too. The function holds no `fail` call.

In the `handed` branch the condition becomes: `DP_BY` is not `attended`, and `check_handoff_product` does not answer 0. Then the one
`fail 100` runs. Its text keeps every byte it has, and `; and its product is not read there either: <WL_WHY>` is added at the end.
The writes below stay as they are, since they already use `DP_LANDING` and `DP_TIP`. So the record reads `phase: LANDED`,
`witness: <witness>`, `landed-derived: <witness> <tip>` and `landed-by: attended`. It is staged and not committed, as today.

A record whose commit is on the tip never reaches the new function, so its settle costs and writes what it does today.

### What it does not check

- Whether every unit of the build is closed. A landing that carries the hand-off commit does not ask that today either.
- Whether a decision the run handed over is answered. Its row stays in the record.
- Who runs the verb.
- A path outside the build folder that is changed and not committed.

### The guide

`STOPS.template.md` section 12 gains the case, and one paragraph on an owed value:

> A value only the owner may write holds no landing. The run files an open ask that names the key, the file `.governance/policy.toml` and
> the command the owner runs at a terminal, `policy_edit.py set <key> <value>` of the loop kit. The key ships with its reader and its
> default, so the bar is green without the value. No run writes the value, and no red is waived for it.

The `--settle` bullet of `VERBS.template.md` states the case in one sentence and points to that section. The comment over `run_settle`
states the new condition of its `handed` branch. `memory/guides/UNATTENDED-STOPS.md` and `memory/guides/UNATTENDED-VERBS.md` are
rendered from the templates.

### Why this holds the line

The verb writes facts of the run record and touches no policy file. It reads commits and never a bar result, so it cannot turn a red into
a green. The leg that is red on main stays red for every later landing.

### Inventory

| Name | Kind | Cell | Lexicon answer |
|---|---|---|---|
| `check_handoff_product` | function in `tools/unattended/unattended.sh` | `sh.function` | OK |

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/STOPS.template.md`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-STOPS.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `memory/project/shell-role.txt`
- `memory/project/code-purpose-pending.txt`
- `memory/map/generated/symbols.json`

### Alternatives rejected

- **Teach `read_derived_phase` the same rule.** Every reader of a phase would pay the predicate, and a paused run could read as ended.
- **Read the commits after the record's commit alone.** A product commit made after the hand-off would be missed.
- **Waive the red leg while a value is owed.** It could pass a red of another cause.

## 5. Production-readiness checklist

- security — No new write path and no wider grant. The guard over the policy file does not change.
- perf / scale — The predicate runs one git call per commit of the run. Over the 771 commits of dLinkedLibrary (PINNED 2026-12-23)
  one settle took about 3 minutes on a loaded machine. The two cheap tests refuse before it.
- error / empty / loading states — An unanswered remote refuses at check 99, as today. An unreadable range refuses at check 100.
- observability — The refusal names the hand-off commit's reason and the product's reason.
- risks — A hand-off made while units are open settles once all its commits are on main. The owner sees `units-at-landing`.
- testing — New arms in the settle block of the driver suite, and a replay of the real record.
- migration — N/A: no stored shape changes, and an older record is read as before.
- user docs — The two guides. No page under `help/` names `--settle`.

## 6. Acceptance criteria

The probes run `unattended.sh --settle <slug>` in a scratch repository under `%TEMP%` with a short path and a bare remote of its own.

- **AC1** — When the product is pushed to the remote's main, the hand-off is then committed on the branch alone, and `--settle` runs, it
  exits 0. The staged record holds `phase: LANDED`, the witness as it was, `landed-derived: <witness> <tip>` and
  `landed-by: attended`. HEAD does not move.
  Red when: the verb still asks for the record's own commit alone.
- **AC2** — When the fixture is changed as each row below says, `--settle` prints `UNATTENDED check 100 FAILED` with the reason, and
  `git status --porcelain` prints nothing.
  Red when: any one test of the rule is cut.

| Change | The reason names |
|---|---|
| Main stands before the product merge | the witness, not on the tip |
| A commit after the hand-off changes a file outside the build folder | that file |
| Main holds a later commit that reverts the product's merge | the revert |
| The run committed nothing of its own | the witness and the base |

- **AC3** — When the record is HELD under `host-degraded`, `--settle` fails 96 and writes nothing. When the hand-off commit itself is on
  main, `landed-derived` names that commit, as today.
  Red when: the new case takes another hold, or takes over the old one.
- **AC4** — When `read_missing_landed_facts <record> attended` reads the record of AC1 it prints nothing, and
  `git merge-base --is-ancestor <witness> <tip>` exits 0. `git diff --name-only` over this unit's commit does not name
  `tools/unattended/check-unattended.sh`.
  Red when: the verb writes a pair that check 15 would red.
- **AC5** — When `grep -c "policy_edit.py set"` runs over `tools/unattended/STOPS.template.md` and `memory/guides/UNATTENDED-STOPS.md`, each
  prints at least 1, and the paragraph names the ask, the key, the file and the command. `grep -c "check_handoff_product"` over
  `tools/unattended/unattended.sh` prints at least 2, and the count of its `fail <n>` lines is the one before this unit.
  Red when: the guide leaves the owed value unsaid, or the unit adds a refusal site.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `lexicon naming predicates` · `docs` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test`

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 AC3 AC4 · the settle block's fixture with the product pushed before the hand-off, each test of the rule cut in turn, and the leg's check 15 over the settled record · FLOOR_ASSERTIONS up by the added assertions

## 8. Open questions

- **F1 — which commits after the witness must stay inside the build folder?** (a) Every commit HEAD holds and the tip does not. (b) Those up
  to the record's own commit.
  RESOLVED (agent, 2026-12-23, delegated): (a). It also catches product work committed after the hand-off, and it refuses more, never less.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-build-TOOL-aPunctualDriver-4-research-owner-only-keys`.
- rev-2 · 2026-12-23 · §4 The rule · folds one deviation record, with no design change:
  `2026-12-23-build-TOOL-aPunctualDriver-5-deviation-9` (the read of paths lists a commit with no parent, and escapes no path).

## 10. Reuse audit

No reuse scout record names this unit. The seam is the `handed` branch of `run_settle` in `tools/unattended/unattended.sh`, and the question
is asked of `check_work_landed`, which its two other branches ask already. No existing seam fits the commits after the witness: the
predicate stops there, and `check_lease_only_diff` compares one file. The read of merges is the one
`tools/unattended/check-unattended.sh#scan_round_writes` makes, `diff-tree --stdin -r -c`.

A replay ran a prototype over the real hand-off `b632733a`. With main at `1cea4b4b` it settled. With main at `57c61cf9`, and with a
product commit left on the branch, it refused and wrote nothing (PINNED 2026-12-23). The prototype asked the predicate
first. The order above is this spec's, and no probe ran it.

`gotchas.py --for-paths` over the touched files selects `two-answers-to-one-question`, answered by the shared predicate. It selects
`destructive-step-before-its-precondition`, answered by the refusal that precedes every write. It selects
`a-merge-of-the-default-branch-read-as-additions`, answered by `-c` and the tip taken off the range.

Recall terms used: reader coverage catalogue key owner-only policy.toml unscanned-readers DEFERRED carrier settle handoff landed-derived attended work-landed
