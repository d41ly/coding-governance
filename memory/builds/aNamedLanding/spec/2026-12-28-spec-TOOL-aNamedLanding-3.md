# TOOL-aNamedLanding-3 — the pre-push hook refuses a push that changes the landing declaration on the remote's default branch

**Status:** CLOSED · rev-3 · 2026-12-29 · node a · Tier-2 · base b917efc7 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-29-build-TOOL-aNamedLanding-3-1-acceptance-ledger.md](../build/2026-12-29-build-TOOL-aNamedLanding-3-1-acceptance-ledger.md) | journal | — |
| [2026-12-29-build-TOOL-aNamedLanding-3-deviation-1.md](../build/2026-12-29-build-TOOL-aNamedLanding-3-deviation-1.md) | deviation | — |
| [2026-12-29-build-TOOL-aNamedLanding-3-widen-5.md](../build/2026-12-29-build-TOOL-aNamedLanding-3-widen-5.md) | widen | — |
| [2026-12-29-build-TOOL-aNamedLanding-3-widen-9.md](../build/2026-12-29-build-TOOL-aNamedLanding-3-widen-9.md) | widen | — |
| [2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md](../prompts/2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md) | research | TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 |
| [2026-12-28-prompt-TOOL-aNamedLanding-3-1-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aNamedLanding-3-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aNamedLanding-3-2-spec-writer.md](../prompts/2026-12-28-prompt-TOOL-aNamedLanding-3-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-3-1-prompt-writer.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-3-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-3-2-builder.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-3-2-builder.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-3-3-prompt-writer.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-3-3-prompt-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aNamedLanding-3-4-spec-writer.md](../prompts/2026-12-29-prompt-TOOL-aNamedLanding-3-4-spec-writer.md) | log | — |
| [2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round1.md](../reviews/2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round1.md) | diff-review | TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 |
| [2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round2.md](../reviews/2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round2.md) | diff-review | TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 TOOL-aNamedLanding-4 |

<!-- /gen:spec-records -->

## 1. Goal

`.governance/landing-branch` on the remote's default branch D names the branch X that builds land on. Once X is declared, the
hook treats a push to D as a push to any other branch, so no bar and no lander lock stands before it. After this unit the hook
refuses a push to D that adds, changes or removes that file, so a run cannot choose its own anchor by an ordinary push.

## 2. Scope (IN)

- **S1** — For each pushed branch the remote already holds, the hook compares the declaration at the pushed commit with the one
  at the remote tip git hands it. Where this clone lacks that tip, the branch's tracking ref stands in for it. Observed by
  AC1, AC2, AC5 and AC9.
- **S2** — Where they differ or cannot be compared, the hook asks the remote once for its default branch, and refuses when a
  differing branch is that one. Observed by AC1, AC2 and AC3.
- **S3** — An ask with no usable answer refuses the push. Observed by AC4.
- **S4** — The refusal names the file, says that a person changes it on the remote, and says that the hook is local and
  `--no-verify` skips it. It leaves the token `landing-declaration` and the run-log decision `refuse-landing-declaration`.
  Observed by AC1 and AC5.
- **S5** — `--decide` skips the guard, and the hook's header lists it among what that mode does not check. Observed by AC6.
- **S6** — The bounded remote read inside `read_post_merge_red` becomes one function, `read_remote_ref`, which both callers use.
  Observed by AC7.
- **S7** — `help/landing.md` tells a user about the refusal and its limit. Observed by AC8.

## 3. Non-goals (OUT)

- A check of what the file says. A push that leaves a malformed file alone passes this guard.
- A guard on X's own copy of the file, which no reader follows.
- Any change to `tools/push-main.sh`: `derive_push_failure` already prints an unknown token with its message.
- Any server-side protection, and any message that proposes changing the remote's default branch.
- The reuse probe's own `ls-remote --heads`, which has other bounds and reads another thing.

### Edges

- **consumes-from** `TOOL-aNamedLanding-1` — two things. The hook's `def` is X once X is declared; without it a push to D is
  refused earlier, for other reasons. And the table of the remote-literals gate, which names each file that may hold
  `ls-remote --symref` with its count of lines; without a row for `.githooks/pre-push` the gate goes red on S6. The row, count 1,
  a live read, lands in this unit's commit, since the gate calls a row stale while its file holds fewer lines than it counts.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| The default branch comes from the clone's `<remote>/HEAD`, else from `GOV_DEFAULT_BRANCH` | `.githooks/pre-push`, where it sets `obs` and `def` |
| A push to another branch leaves by `skip-nondefault`, with no bar and no lander marker asked for | `.githooks/pre-push`, below the branch bar |
| `write_refusal` pairs a token with a run-log decision, and writes no pair for a token it does not list | `.githooks/pre-push#write_refusal` |
| The bounded `ls-remote`, with a wall-clock bound and no prompt, written to a file | `.githooks/pre-push#read_post_merge_red` |

### Where the guard stands

It stands directly below the EXIT trap that follows the ref loop. There the run log has its START line, and
`.githooks/gate-env.sh`, a file of the repository that could end the hook, has not been sourced yet. It reads `push_refs`, and it
runs only where `DECIDE` is empty.

### The comparison

A line of `push_refs` is a candidate where its remote ref is under `refs/heads/` and its remote sha is not all zeros. A branch
the remote does not hold yet is not its default branch. With no candidate, as on a claim push, nothing is spawned.

One `git cat-file --batch-check` answers every candidate from four lines on its stdin: `<new>:.governance/landing-branch`,
`<old>^{commit}`, `<old>:.governance/landing-branch` and `refs/remotes/<remote>/<branch>:.governance/landing-branch`. Where the
push names no remote, the fourth line repeats the third. Names on stdin are not rewritten by a POSIX-emulation shell, as an
argument holding `:.` can be. The object ids are compared:

| At the old tip | At the pushed commit | Verdict |
|---|---|---|
| the same id, or missing on both sides | | the same, not this guard's business |
| missing | an id | `adds` |
| an id | another id | `changes` |
| an id | missing, a deleted branch included | `removes` |
| this clone lacks the old commit, and the pushed commit or the tracking ref holds the file | | `may change` |
| this clone lacks the old commit, and neither holds the file | | the same, not this guard's business |

A tracking ref that does not exist reads as one without the file, so then the pushed commit alone decides. The residual: a clone
that never fetched a declaration cannot tell that a forced push removes one, and lets it through.

A batch that fails, or answers with another number of lines, gives every candidate `may change`. When every verdict is
"the same", the guard prints nothing and asks nothing.

### The ask

Otherwise the hook asks once per push, whatever the number of candidates: `read_remote_ref` for `HEAD`, at the push URL git hands
the hook, or its first argument where there is none. The answer's `ref: refs/heads/<D>` line names D.

| Answer | Result |
|---|---|
| names D, and a differing candidate is `refs/heads/<D>` | refused |
| names D, and no differing candidate is D | the push goes on, and nothing is printed |
| none, the bound fired, or no `ref:` line | refused, because the hook cannot tell which branch is D |

So the first landing that brings D's file into X costs one read and passes.

### The refusal

One exit site, `write_refusal landing-declaration "$why"; RUNLOG_CLEAN=1; exit 1`, serves both reasons. `<who>` is the remote's
name or "the push URL", never the URL itself:

```text
pre-push: REFUSING — this push <verdict> .governance/landing-branch on refs/heads/<D>, the default branch of <who>. That file names the branch builds land on, and a person changes it on the remote (TOOL-aNamedLanding-3).
pre-push: REFUSING — this push <verdict> .governance/landing-branch on <ref>, and <who> did not say which branch is its default (<reason>), so this hook cannot tell whether that is the one. Push again when it answers.
  This hook is local and `git push --no-verify` skips it. Only branch protection on the remote holds the file against that.
```

The last line follows either message. For `may change`, one more line says that this clone lacks the remote's tip, and that a
fetch comes first.

### The shared read

`read_remote_ref <label> <url> <ref>` holds the bounded call of `read_post_merge_red`, moved above the ref loop, with `--symref`
added. The git command is one array, spelled once and run with or without `timeout`, so the file holds one line of that shape. It sets `REMOTE_STATE` to `present`, `absent` or `unreadable`, and `REMOTE_SHA`, `REMOTE_SYMREF` and `REMOTE_WHY`.
`read_post_merge_red` calls it with the label `post-merge bar` and maps the answer to its three `PM_` values. Every line that
caller prints today stays as it is. Its text `answered 0 with no sha for refs/gov/bar-red` takes the ref from the argument.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `read_remote_ref` | function in `.githooks/pre-push` | `sh.function` |
| `landing-declaration` | refusal token | none |
| `refuse-landing-declaration` | run-log decision | none |

### Rollout

The hook that runs is the trusted copy, so the guard is live in a clone once this change has landed and a session has refreshed
that copy.

### Files touched (estimate)

- `.githooks/pre-push`
- `.githooks/pre-push.test.sh`
- `.githooks/pre-push.runlog.test.sh`
- `tools/check-remote-literals.sh`
- `help/landing.md`
- `memory/project/shell-role.txt`
- `memory/map/generated/symbols.json`

`tools/check-remote-literals.sh` gains the one row of section 3, with a count of 1, so a read of `<remote>/HEAD` added to the hook
still goes red. The last two files follow the code.

### Bug classes

- `fixture-passes-by-finding-nothing` — a push refused as `raw-push` looks refused. Each arm reads the token.
- `one-unreadable-item-voids-the-batch-verdict` — one batch answers for every pushed branch, so a missing commit is a verdict of
  its own row.
- `bounded-through-a-pipe-is-unbounded` — the ask writes to a file and never through a substitution.
- `two-answers-to-one-question` — the clone's pointer and the remote can name different branches. Only the remote decides here.

### Alternatives rejected

- **Compare the parsed names with `read_landing_sh`.** Two different malformed files both answer a refusal, and a rewrite that
  keeps the name reads as no change. The design refuses a changed file, so the ids decide and this unit calls no parser.
- **Ask the remote on every push.** It spends a network read on each build branch and claim.
- **Refuse the change on every branch but X.** A build branch that merges D would be refused.

## 5. Production-readiness checklist

- security: deny by default. Once a branch differs, no answer and no scratch file each refuse. A remote tip this clone lacks
  counts as differing where the pushed commit or the tracking ref holds the file. The limit is said in the message, the header
  and the help page: `--no-verify` skips the hook, and only protection on the remote stops that.
- perf / scale: one local spawn on a push of an existing branch. One remote read, only where the
  file differs, under the wall-clock bound that `read_post_merge_red` holds today.
- error / empty / loading states: the three answers of the ask, and the failed batch, are in section 4.
- observability: the token, the END line's decision, and the message `push-main.sh` repeats.
- risks: two things pass unseen. One is the residual of section 4, a forced push from a clone that never fetched the
  declaration. The other is a change of the file's mode alone, such as to a symbolic link with the same bytes: the ids are equal,
  and the ladder then refuses to read the file, so it stops readers and never names another branch.
- testing: AC1 to AC9, and the two arms of section 7.
- migration: none. With no file on either side, nothing is asked and nothing is printed.
- user docs: `help/landing.md`.

## 6. Acceptance criteria

The fixture for AC1 to AC6 and AC9: a scratch clone, and a bare remote whose HEAD is `main`, with a second branch `land` and
`GOV_DEFAULT_BRANCH` unset. `main` holds the file naming `land`, unless a criterion says otherwise. The clone's `core.hooksPath`
holds a two-line hook that puts a `git` shim first on `PATH` and then runs a copy of the hook with the same arguments and stdin.
The shim logs the arguments of each call and passes it on, and the pushes stay real pushes. Git runs a hook with its own
directories first on `PATH`, so a shim set outside the push never sees a call of the hook, and a count of no `ls-remote` would
pass by finding nothing. Each token is read from `pre-push-refusal` in the clone's git directory.

- **AC1** — When `git push origin HEAD:refs/heads/main` carries a commit that adds the file to a `main` without it, changes it,
  or removes it, and when `git push origin :refs/heads/main` deletes the branch, each push exits non-zero, `main` does not move,
  the token is `landing-declaration`, and the output names `.governance/landing-branch` and `--no-verify`. The END line of
  the push journal reads `decision=refuse-landing-declaration`. The clone's `origin/HEAD` names `land`.
  Red when: the guard is absent, as at 374a6d4f, the commit the build started from, where the first three pushes land.
- **AC2** — When the change and the removal of AC1 are pushed after `git remote set-head origin main`, the token is again
  `landing-declaration`.
  Red when: the guard skips the branch the clone's pointer names, or takes D from that pointer.
- **AC3** — When a commit that leaves the file alone is pushed to `main`, and when a build branch the remote holds gains the file,
  `git push` exits 0 and both branches move. The fixture's `git` shim logs no `ls-remote` for the first push and one for the
  second.
  Red when: the guard refuses by the file alone, or asks the remote on every push.
- **AC4** — When the remote's HEAD is detached by `git update-ref --no-deref HEAD <sha>` and the change of AC1 is pushed, the push
  is refused with `landing-declaration`, and the output says that the remote did not name its default branch. The same holds
  where the fixture's `git` shim makes `ls-remote` exit 128.
  Red when: an unanswered ask lets the push through.
- **AC5** — When `git push --force origin HEAD:refs/heads/main` runs for a commit without the file, over a remote tip this
  clone does not hold, while `refs/remotes/origin/main` holds the file, the token is `landing-declaration` and the output names a
  fetch. The same holds with no such tracking ref, for a pushed commit that holds the file.
  Red when: a missing old commit is read as a missing file, or the tracking ref is not read.
- **AC6** — When `pre-push --decide <tip> <remote-sha> origin` runs with a stub bar in a clone whose landing branch is `main`, for
  a tip that adds the file, it exits 0 with one decision line, and the `git` shim logs no `ls-remote` for `HEAD`.
  Red when: the guard runs in that mode.
- **AC7** — When `read_remote_ref` and `read_post_merge_red` are sourced from the hook and run over a bare remote with
  `refs/gov/bar-red`, one without it and a path that is no repository, `PM_STATE` reads `present`, `absent` and `unreadable`, and
  `PM_RED` and `PM_WHY` equal what the function of 47e25dab gives. `bash tools/check-remote-literals.sh` exits 0.
  Red when: the moved read drops a state, or the gate does not name the hook for the shape.
- **AC8** — When `grep -n 'landing-declaration' help/landing.md` runs, it prints the entry for this refusal, which names the file,
  the person's way to change it and the `--no-verify` limit.
  Red when: the page is not updated.
- **AC9** — When no branch holds the file and `git push --force origin HEAD:refs/heads/main` runs over a remote tip this clone
  does not hold, the push exits 0 and `main` moves, once with `refs/remotes/origin/main` present and once without it. The output
  equals that of the hook of 47e25dab over the same push, and the fixture's `git` shim logs no `ls-remote`.
  Red when: an unknown tip alone makes the case one that cannot be compared, as rev-1 had it.

## 7. Gates

The held suites run only on the owner's typed opt-in. Each new arm is observed red and green by a direct run of its commands.

`memory hygiene` · `codebase-map coverage + freshness` · `pre-push self-test` · `pre-push run-log line` · `pre-push bar self-test` · `lexicon naming predicates` · `remote literals (kit code names no remote)` · `remote literals self-test` · `python resolver (behaviour + inline parity + idiom ban)` · `govkit selftest` · `run-gates gov canary` · `measure-legs selftest` · `straggler-guard arms` · `docs` · `recall floor` · `recall floor arms`

New arm: .githooks/pre-push.test.sh · covers AC1 AC2 AC3 AC4 AC5 AC6 AC9 · one block with its own bare remote and clone, holding the pushes of section 6; staged by the hook of 374a6d4f, for AC3 by the test for equal ids cut, for AC6 by the guard run in that mode, and for AC9 by the tracking-ref test cut, so that an unknown tip always asks · none
New arm: .githooks/pre-push.runlog.test.sh · covers none · one row of `exits.tsv` for the new exit site, count 1, exempt because this suite builds no declaration and `pre-push.test.sh` arms it; staged by the table without the row, which reads the site as unknown · none

## 8. Open questions

- **FACT-QUESTION · F1 — Can the hook learn D from this clone alone?** The brief compares "the remote's own default branch", and
  it also allows a clone whose pointer names X. The hook reads only that pointer and `GOV_DEFAULT_BRANCH`.
  - Probe: `git for-each-ref` with symrefs, the local config and `packed-refs` of a scratch clone, filtered for `HEAD`, once with
    the pointer on `main` and once on `land`. Read 2026-12-28.
  - Observation: with the pointer on `land`, nothing in the clone names `main` as the default. Liveness: with the pointer on
    `main`, the same probe prints it.
  - (a) Ask the remote, only where the file differs. (b) Trust the pointer, which misses every such push in a clone that points
    at X, and so fails AC1.
  - RESOLVED (agent, 2026-12-28): (a), since the probe leaves no other source.
    options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-28 · initial draft.
- rev-2 · 2026-12-28 · S1 · §3 · §4 · §5 · AC5 · AC9 · §7 · the coordinator's correction: over a remote tip this clone lacks, the
  tracking ref stands in, so an undeclared repository keeps today's behaviour. The residual is stated. The remote-literals row is
  named on the edge to TOOL-aNamedLanding-1, and the shared read spells its command once.
- rev-3 · 2026-12-29 · §5 · §6 · §7 · the build's departure folded, from 2026-12-29-build-TOOL-aNamedLanding-3-deviation-1: the
  fixture's hook puts the `git` shim on `PATH` itself, in the fixture paragraph, AC3, AC4 and AC9. The base is b917efc7, over
  which the unit was laid; AC1 and §7 name the hook and the staged breaks the reds ran over, and §5 says when a missing tip refuses.

## 10. Reuse audit

- No scout record names this unit, so the seams were read in the code. The unit extends three in `.githooks/pre-push`:
  `write_refusal` for the token, the layer pattern of the policy push arm for the block, and the bounded read of
  `read_post_merge_red`, which becomes `read_remote_ref` at its second use. For the comparison no existing seam fits:
  `check_reviewed_file` compares one path with the working copy, and `read_landing_sh` answers a name and not a file.
- Recall terms used: `pre-push refusal token default-branch symref ls-remote declaration landing-branch run-log decide straggler
  policy-unrecorded bounded`
