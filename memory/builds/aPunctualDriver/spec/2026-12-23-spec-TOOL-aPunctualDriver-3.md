# TOOL-aPunctualDriver-3 — a full resume names what main changed under the build's own folder

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base 2199c446a0 · streams tooling · order 3 · closes TOOL-aCountedHours-19

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aPunctualDriver-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aPunctualDriver-1-agent-ledger.md) | log | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |
| [2026-12-23-build-TOOL-aPunctualDriver-1-research-wake-and-main.md](../build/2026-12-23-build-TOOL-aPunctualDriver-1-research-wake-and-main.md) | research | TOOL-aPunctualDriver-1 |
| [2026-12-23-build-TOOL-aPunctualDriver-3-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aPunctualDriver-3-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aPunctualDriver-3-deviation-6.md](../build/2026-12-23-build-TOOL-aPunctualDriver-3-deviation-6.md) | deviation | — |
| [2026-12-23-build-TOOL-aPunctualDriver-3-widen-3.md](../build/2026-12-23-build-TOOL-aPunctualDriver-3-widen-3.md) | widen | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md) | research | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-fold.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-fold.md) | research | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-question.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-question.md) | research | TOOL-aPunctualDriver-1 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-3-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-3-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-3-2-builder.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-3-2-builder.md) | log | — |
| [2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md) | diff-review | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |
| [2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md) | diff-review | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |

<!-- /gen:spec-records -->

## 1. Goal

A running build does not see that main changed one of its specs, and one build learned of approved items days late. After
this unit every full resume fetches main once and names each such path, so the run can act before its next pass.

## 2. Scope (IN)

- **S1** — `print_resume_orientation` ends by calling one new function, `print_main_changes`, with the run-state file. It
  makes one bounded fetch of the remote's default branch. Observed by AC1.
- **S2** — It names each path of the build's folder that main changed and this branch does not hold, with the newest commit
  that changed it. Observed by AC1 and AC2.
- **S3** — It prints nothing where main changed nothing there, or where main holds only what this branch already held.
  Observed by AC3.
- **S4** — A fetch or a read that fails is said on one line, and the resume goes on. Observed by AC4.
- **S5** — The printed lines and the verbs guide say what the run does: read each diff before the next pass, then merge main
  or amend its spec. Observed by AC1 and AC5.

## 3. Non-goals (OUT)

- A merge, a checkout or an edit by the driver. In the replay below a merge conflicted in 27 specs (PINNED 2026-12-23).
- Main's changes outside the build's own folder.
- A record that a path was read. A path is named at every full resume until the branch holds main's content or merges main.
  So a run that amends its spec in its own words sees the path again, under the same commit.
- `--status`, `--wake`, and each `--resume` row that goes on to no work.
- A new refusal. The driver has one refusal site left under its ceiling, and unit 6 takes it. This unit prints lines only.
- `memory/guides/BUILD-METHOD.md`, which belongs to a sibling session.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| Every `--resume` row that goes on to drive ends here: both ends of a take-over, the holder, and `--replaces` | `tools/unattended/unattended.sh#print_resume_orientation` |
| A git call to the remote is bounded, never prompts, and answers 124 when the bound fires | `tools/unattended/unattended.sh#observe_remote` |
| The remote and its default branch resolve offline, with a refusal in `RR_WHY` and no `fail` | `tools/unattended/unattended.sh#resolve_remote_sh` |
| The anchor of a run's authorization reads no tracking ref | `tools/unattended/unattended.sh#observe_anchor` |
| The run's build folder is the directory of its run-state file | `tools/unattended/unattended.sh#runmd_of` |

### The fetch

`resolve_remote_sh`, called with the pinned `GIT`, gives the remote and the branch. Then `observe_remote` runs one `fetch
--no-tags --no-write-fetch-head --no-auto-maintenance` with the one refspec
`+refs/heads/<branch>:refs/remotes/<remote>/<branch>`. The private `refs/gov/remote/` namespace is not used, because the
claim reader feeds it to the change feed. No authorization reads the tracking ref, so moving it moves no verdict there.

### The list

`<ref>` is that tracking ref, `<base>` is `git merge-base HEAD <ref>`, and `<folder>` is the build's folder. Three git reads
go into one `awk`, each limited to `<folder>`:

| Read | Gives |
|---|---|
| `log -m --raw --no-abbrev --no-renames --format= <base>..HEAD` | each content the branch gave a path since the base |
| `diff --raw --no-abbrev --no-renames <base> <ref>` | each path main changed, with main's content now |
| `log --topo-order --cherry-pick --right-only -c --no-renames --name-only --format='%x01%h %s' HEAD...<ref>` | main's commits, newest first, less copies of the branch's own |

A path of the second read is dropped where the first holds the same content for the same path. A deletion compares the same
way, by its zero id. Each path left is named by the first commit of the third read that lists it. A path that no commit
lists is dropped, since only copies of the branch's own commits touched it.

These reads were run on 2026-12-23. In a scratch repository they named an amended spec, a deleted one, an edit made inside a
merge, and main's own amendment of a landed copy. They left out a cherry-picked copy. Over run commit `2ebfb69673` and main
`1d7a9a1e04` they named 37 paths, 27 of them specs, in about 5 s on node a (PINNED 2026-12-23).

### The lines

```
unattended: main changed <n> path(s) under <folder> that this branch does not hold
unattended:   <path> · <sha> <subject>
unattended: before the next pass read each with git diff HEAD...<remote>/<branch> -- <path>, then merge <remote>/<branch> and run --authorization <slug>, or amend the spec it changes
```

| Case | Line |
|---|---|
| The fetch failed | `unattended: <remote>/<branch> was not fetched, so what main changed under <folder> is as of the last fetch`, then the list if it is not empty |
| No remote, no default branch, no tracking ref or no merge base | `unattended: what main changed under <folder> is unknown — <why>`, and no list |

Every path is printed, with no cap, because the run has to read each one.

### The guide

The `### Resume` path of the verbs guide gains a step. It says what the lines mean, and that the run reads each diff before
its next pass. It says when to merge and when to amend: merge main where the branch can take all of it, and amend the spec
where it cannot. After a merge the run calls `--authorization <slug>`. A merge that changes the README's `asks:` line makes
later resumes refuse at check 73. At phase LANDING the run merges nothing by hand, because the lander's reconcile brings
main in.

The comment in `verb_resume` that says this driver never fetches is corrected: it never fetches the run's own branch.

### Inventory

`print_main_changes`, a function of the driver, graded by the `sh.function` cell of the lexicon.

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/VERBS.template.md` and `memory/guides/UNATTENDED-VERBS.md`
- `help/idle-wake.md` — a short section on what a full resume adds
- `memory/map/generated/symbols.json` — generated
- `memory/project/shell-role.txt` — the driver's line count, with its widening record
- `memory/project/code-purpose-pending.txt` — the new definitions of the suite, rendered again in a records commit after the
  pass commit, because each row names the commit that brought its definition

### Alternatives rejected

The record `2026-12-23-build-TOOL-aPunctualDriver-1-research-wake-and-main` ran each one.

- Read the tracking ref with no fetch. A push from another clone was not seen.
- List `HEAD..<ref>` alone. It named landed copies of the run's own commits.
- Use the third read alone. It missed an edit made inside a merge, and named a squashed copy.

## 5. Production-readiness checklist

- security — The fetch goes to the resolved remote, without a prompt. Subjects and paths from main are printed as data.
- perf / scale — One fetch and a few git reads for each full resume, none per path. Unit 1 makes full resumes rarer.
- error / empty / loading states — Each unanswered read has its own line. An empty list prints nothing.
- observability — The lines are in the resume's output. No fact is recorded.
- risks — A squash landing after main's own amendment of the same path can supply the subject shown. The path is still right.
- testing — Probes over scratch repositories, and arms in the driver's suite.
- migration — N/A: no stored shape changes.
- user docs — `help/idle-wake.md` and the verbs guide.

## 6. Acceptance criteria

The probes run over scratch clones of one bare remote, under `%TEMP%` with short paths. One clone holds a live run on its
branch. Main is pushed from the other.

- **AC1** — When main amends a spec of the build and the holder runs `unattended.sh --resume <slug> --keepalive-id <id>`, the
  output names that path, the amending commit and its subject, then the line that gives `git diff` and both ways out. No
  fetch was made by hand. The exit, the run-state file's hash, `HEAD` and `git status --porcelain` are as without the change.
  Red when: the fetch is left out, or the driver writes to the tree.
- **AC2** — When main deletes one spec, edits a second inside a merge commit, and amends a third after a `git cherry-pick`
  of the run's commit to it, the resume names all three. The third is named by main's own amendment.
  Red when: the third read runs without `-c`, or the landed copy supplies the commit.
- **AC3** — When main changed only files outside the folder, `--resume` prints no `main changed` line. The same holds where
  main holds a cherry-picked or a squashed copy of the run's commits, and after the run merges main.
  Red when: the comparison with the branch's own contents is cut.
- **AC4** — When the bare remote is moved away, `--resume` prints the `was not fetched` line and the list as of the last
  fetch, and exits as before. With `refs/remotes/<remote>/HEAD` unset and no `GOV_DEFAULT_BRANCH` it prints the `is unknown`
  line with its reason.
  Red when: a failed fetch prints nothing, or changes the exit.
- **AC5** — When `grep -n "main changed"` reads both verbs guides and `help/idle-wake.md`, each has the step. In the guides
  the step names `--authorization`, check 73 and the lander's reconcile. `grep -c "this driver never fetches, so"` over the
  driver prints 0.
  Red when: a text is missing, or a guide differs from its template.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test` · `unattended kit gate` · `unattended skill wiring` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `codebase-map coverage + freshness` · `portability (shell lines only shrink)` · `docs`

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 AC3 · a second clone of the fixture's bare origin pushes each change to main, and the holder resumes after it; staged by the driver at the base, then by each of the three reads cut in turn · the assertion floor up by the arms' assertions
New arm: tools/unattended/unattended.test.sh · covers AC4 · the origin's path renamed for one resume, then the remote's HEAD ref unset; staged by the failure lines cut · the assertion floor up by the arm's assertions

## 8. Open questions

- **F1 — what does a resume at LANDING print?** (a) The same lines, and the guide says that the lander's reconcile brings
  main in. (b) Nothing at that phase.
  RESOLVED (agent, 2026-12-23, delegated): (a). The ask wants each full resume to name the change, and a silent phase would
  hide it at the last moment it can matter.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — which of the branch's contents drop a path?** (a) Those since the merge base. (b) Those of its whole history.
  RESOLVED (agent, 2026-12-23, delegated): (a). Under (b) a change on main that restores an older text would go unnamed.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §4 Files touched · folds one deviation record, with no design change:
  `2026-12-23-build-TOOL-aPunctualDriver-3-deviation-6` (the list of pending code purposes).

## 10. Reuse audit

- No reuse scout ran for this unit, and no existing seam fits the list itself. `derive_refreshed_at` in the driver lists
  main's commits over the README and dispatched paths by ancestry alone, and never fetches. The overlap probe reads other
  branches' commits. The unit extends `tools/unattended/unattended.sh#print_resume_orientation`, and calls
  `tools/unattended/unattended.sh#observe_remote` and `tools/unattended/unattended.sh#resolve_remote_sh` as they are.
- Recall terms used: `resume orientation fetch tracking-ref default-branch cherry-pick refreshed-at overlap merge-base spec
  amended`. The hit that bears on it is TOOL-aMooredAnchor-2, which records why no authorization reads a tracking ref.
