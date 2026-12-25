# TOOL-aCountedHours-36 — the open-pass reader asks a unit's status before it walks the history

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base dcfa9270 · streams tooling · order 8 · closes TOOL-aCountedHours-36 TOOL-aCountedHours-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-aCountedHours-36-research-concept-tests.md](../build/2026-12-22-build-TOOL-aCountedHours-36-research-concept-tests.md) | research | TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |
| [2026-12-23-build-TOOL-aCountedHours-36-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aCountedHours-36-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aCountedHours-36-deviation-22.md](../build/2026-12-23-build-TOOL-aCountedHours-36-deviation-22.md) | deviation | — |
| [2026-12-23-build-TOOL-aCountedHours-36-deviation-23.md](../build/2026-12-23-build-TOOL-aCountedHours-36-deviation-23.md) | deviation | — |
| [2026-12-23-build-TOOL-aCountedHours-36-deviation-24.md](../build/2026-12-23-build-TOOL-aCountedHours-36-deviation-24.md) | deviation | — |
| [2026-12-23-build-TOOL-aCountedHours-36-widen-12.md](../build/2026-12-23-build-TOOL-aCountedHours-36-widen-12.md) | widen | — |
| [2026-12-23-build-TOOL-aCountedHours-36-widen-9.md](../build/2026-12-23-build-TOOL-aCountedHours-36-widen-9.md) | widen | — |
| [2026-12-23-prompt-TOOL-aCountedHours-36-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-36-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aCountedHours-36-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-36-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aCountedHours-36-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-36-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aCountedHours-36-4-builder.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-36-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aCountedHours-36-brief.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-36-brief.md) | research | TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |
| [2026-12-23-prompt-TOOL-aCountedHours-39-fold.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-39-fold.md) | research | TOOL-aCountedHours-30 TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |
| [2026-12-23-review-TOOL-aCountedHours-36-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aCountedHours-36-diff-review-round1.md) | diff-review | TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |
| [2026-12-23-review-TOOL-aCountedHours-36-diff-review-round2.md](../reviews/2026-12-23-review-TOOL-aCountedHours-36-diff-review-round2.md) | diff-review | TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |
| [2026-12-23-review-TOOL-aCountedHours-36-diff-review-round3.md](../reviews/2026-12-23-review-TOOL-aCountedHours-36-diff-review-round3.md) | diff-review | TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |

<!-- /gen:spec-records -->

## 1. Goal

`--dispatch` and `--audit` slow down as a build grows. Their shared reader walks the history once for every declaration
ever made, and only then drops the finished units. This unit drops them first, so the cost follows the units still open.

## 2. Scope (IN)

- **S1** — `read_open_passes` asks the terminal skip, then the deferred skip, then `check_pass_open`. The rows it prints
  do not change. Observed by AC1 and AC2.
- **S2** — The two notices, one per key, become one line with two counts. It prints only where a count is above zero.
  Observed by AC3.
  **Readers:** by name: `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`
  by value: NO VALUE READERS — a search for `left out as` over the tracked tree at `dcfa9270` finds the two writers and
  their suite, the summary line of `tools/check-install-prefix.sh`, which is another sentence, and records of earlier
  builds. None of them reads the notice.
- **S3** — The comments that say openness is asked first, or that each released key is named, say what is now true.
  Observed by AC4.
- **S4** — The suite's assertions on the old notices move to the new line. NOT OBSERVED by a pass, since no pass runs a
  suite. The main loop observes them at the close.

## 3. Non-goals (OUT)

- One shared history read, and a remembered answer. The concept test found that neither is needed.
- The spec-token checker, which is most of what a changed dispatch still costs.
- The order of the calls in any other caller of `check_pass_open` or `pass_commit`. Section 4 says why each stays.

### Edges

- **hands-off** `TOOL-aCountedHours-38` — its commit check asks this reader for the open siblings of a pass.
- **hands-off** `TOOL-aCountedHours-39` — its `--plan` line asks this reader for the passes in flight.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| Each key is asked `check_pass_open` first, then the two status skips | `tools/unattended/unattended.sh#read_open_passes` |
| One call is a `git log` walk through `pass_commit`, and a `diff-tree` where a commit is found | `tools/unattended/unattended.sh#check_pass_open` |
| `--dispatch` reads every key, `--audit` each unit's current one | `tools/unattended/unattended.sh#verb_dispatch` |
| Status comes from maps the caller has already filled, so a status skip runs no git | `tools/unattended/unattended.sh#load_spec_facts` |
| `check_unit_deferred` reads the run-state file and walks no history | `tools/unattended/lib-unattended.sh#check_unit_deferred` |

### The order

A row is printed where all three tests pass, and none of them writes anything another one reads. So their order cannot
change which rows are printed. The concept test saw the same: the audit's standard output was equal at the 26 points it
replayed (PINNED 2026-12-22), with a unit open at 15 of them.

The call moves to just before the `printf` of the row. Nothing else in the loop moves.

### The notice

A status skip no longer knows whether the key was open, so it cannot say that it released one. Naming each skipped key
would print 170 lines late in a large build (PINNED 2026-12-22). The loop counts the two skips instead, and prints one
line on standard error after its last row:

```text
unattended: open passes: left out <n> terminal and <m> deferred declaration(s), which reserve nothing
```

- The loop runs in the subshell of a pipe, so the counters and the line stay in one `{ }` group on that side.
- The group ends with a status of 0. No caller reads the status today.
- With both counts at zero it prints nothing.

The line is kept rather than dropped. A dispatch that leaves declarations out and says nothing would be the class
`degradation-known-but-unreported`.

### The comments

- Above `read_open_passes`: status is asked first, because a finished key costs a history walk and the answer cannot
  change the rows. The line counts the keys left out and does not claim that they were open.
- In `verb_dispatch`: the sentence that each released key is named on stderr becomes the count.
- In the suite: the two arm comments that say the released key is named.

### The other callers

| Caller | What it asks | Why it stays |
|---|---|---|
| `check_commit_message` | only the units the message names | It leaves out the status skips on purpose, as its comment says |
| `verb_dispatch`, the rework budget | `pass_commit` once, for one row | One walk for each dispatch |
| Check 23 of `tools/unattended/check-unattended.sh` | `pass_commit` once for each key | It needs the commit of a finished pass to place its window |

### Inventory

No name is minted. The two counters are locals.

### Rollout

Live at the merge, with no switch. The rows are the same, so no caller sees a difference but the time and the notice.

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `memory/project/shell-role.txt`
- `memory/map/generated/symbols.json`

The pass commit also carries the unit's own records and the indexes the pre-commit hook asks for. A shell file that
grows past its row in `memory/project/shell-role.txt` needs a widen record.

### Alternatives rejected

- **Drop the notice.** A reader of a dispatch could then not tell an empty sibling set from a skipped one.
- **Name the units on the one line.** It grows with the build, which is what this unit ends.
- **Keep the notice exact by asking openness of the skipped keys.** That is the cost this unit removes.

## 5. Production-readiness checklist

- security — N/A: no write path and no input changes.
- perf / scale — One history walk for each unfinished key, and none for a finished one.
- error / empty / loading states — A failed status read leaves the maps empty, so every key is asked, as today.
- observability — One line counts what was left out.
- risks — A reader that parsed the old lines would miss them. The search in S2 found none.
- testing — Direct probes here. The suite's moved assertions are seen at the close.
- migration — N/A: no stored shape changes.
- user docs — N/A: no page under `help/` names the notice.

## 6. Acceptance criteria

The probes run in scratch clones and fixture repositories under `%TEMP%`, with short paths. "Before" is the driver at
`dcfa9270` and "after" is the built one.

- **AC1** — When `unattended.sh --audit <slug>` runs before and after over a scratch clone at the points the concept test
  replayed, its standard output is equal at each once the ages are removed. The scripts in
  `2026-12-22-build-TOOL-aCountedHours-2-concept-tests-instruments` derive 22 of the points (PINNED 2026-12-23). Five more
  came from a script and a list left in the scratch folder of node a, and the pass's replay read both lists.
  Red when: a skip drops a key that both tests before it kept.
  cost: the old driver takes minutes at the late points. A pass may take one early, one middle and one late point of
  each build, and name the rest as owed.
  fixture: a clone that holds the history of both builds.
- **AC2** — When a probe sources the built driver, replaces `pass_commit` with a function that logs its arguments, and
  calls `read_open_passes` over a fixture with one open unit, one deferred unit and three CLOSED ones, the log names the
  open unit alone. With thirty CLOSED units it is the same log.
  Red when: the call stands above either skip.
- **AC3** — When that probe reads standard error, it holds exactly one line, `left out 3 terminal and 1 deferred`. Over a
  fixture with no finished unit and no deferred one it is empty.
  Red when: the line is printed inside the loop, or printed at zero.
- **AC4** — When `grep -n "Openness is asked first" tools/unattended/unattended.sh` runs it prints nothing, and
  `grep -rn "left out as" tools/unattended` prints nothing.
  Red when: a comment or an assertion still states the old order or the old notice.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `lexicon naming predicates` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test`

New arm: tools/unattended/unattended.test.sh · covers AC3 · the terminal and the deferred arms of the notice, moved to the one line; staged by the driver at `dcfa9270`, which prints a line for each key · none
New arm: tools/unattended/unattended.test.sh · covers AC2 · a CLOSED unit's key is never asked `check_pass_open`, the reader's only way to `pass_commit`, which the arm replaces with a function that logs its unit; staged by the call moved back above the skips · FLOOR_ASSERTIONS up by the arm's assertions

## 8. Open questions

- **F1 — is the notice cut to one line, or dropped?** (a) One line with two counts. (b) No line.
  RESOLVED (agent, 2026-12-23, delegated): (a). The brief leaves the choice open, and a count costs nothing.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aCountedHours-36-brief`.
- rev-2 · 2026-12-23 · §2 S2, §6 AC1, §7 · folds three deviation records, with no design change:
  `2026-12-23-build-TOOL-aCountedHours-36-deviation-22` (the arm doubles `check_pass_open`),
  `2026-12-23-build-TOOL-aCountedHours-36-deviation-23` (what the search for the old notice finds),
  `2026-12-23-build-TOOL-aCountedHours-36-deviation-24` (where the replayed points are listed).

## 10. Reuse audit

The seam is `read_open_passes` in `tools/unattended/unattended.sh`, the one reader that `--dispatch` and `--audit` share.
The unit moves one call inside it. No existing seam fits a new function, and none is added. `check_pass_open`, `check_unit_deferred` and the status maps are
used as they are. The evidence is `2026-12-22-build-TOOL-aCountedHours-36-research-concept-tests`, claims C5 to C8.

`gotchas.py --for-paths` over the touched files selects `two-answers-to-one-question`, answered by the one reader both
verbs keep, and `fixture-passes-by-finding-nothing`, answered by the open unit AC2 requires in the log. It selects
`bounded-through-a-pipe-is-unbounded`, which does not bite, since the loop reads a finite file as it does today.

Recall terms used: read_open_passes check_pass_open pass_commit dispatch audit terminal deferred open-pass history-walk sibling notice
