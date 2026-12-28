# TOOL-aHonedEdge-12 — what lands is what was graded, under the policy that stands when it lands

**Status:** CLOSED · rev-2 · 2026-12-28 · node a · Tier-2 · base a030d58b · streams tooling · order 8

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv](../build/2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md](../build/2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-28-build-TOOL-aHonedEdge-12-acceptance-ledger.md](../build/2026-12-28-build-TOOL-aHonedEdge-12-acceptance-ledger.md) | log | — |
| [2026-12-28-build-TOOL-aHonedEdge-12-deviation-21.md](../build/2026-12-28-build-TOOL-aHonedEdge-12-deviation-21.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-12-deviation-22.md](../build/2026-12-28-build-TOOL-aHonedEdge-12-deviation-22.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-12-deviation-23.md](../build/2026-12-28-build-TOOL-aHonedEdge-12-deviation-23.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-12-red-fix-2.md](../build/2026-12-28-build-TOOL-aHonedEdge-12-red-fix-2.md) | red-fix | — |
| [2026-12-28-build-TOOL-aHonedEdge-12-widen-3.md](../build/2026-12-28-build-TOOL-aHonedEdge-12-widen-3.md) | widen | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-12-1-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-12-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-12-2-spec-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-12-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-12-fold.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-12-fold.md) | research | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-12-spec-brief.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-12-spec-brief.md) | research | — |
| [2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.md](../reviews/2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.md) | diff-review | TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 |

<!-- /gen:spec-records -->

## 1. Goal

The improvement step can stage a commit nobody graded, a gate change the owner has reserved, a batch without the one
below it, and a batch that was dropped. After this unit `settle --apply` asks each of those questions before it stages
anything, `settle --drop` ends the step from any state, and the driver asks for the step before a closing review is
fired. This repairs items H7, H8, H9, M1, M2, M4 and M5 of the closing review, round 1.

## 2. Scope (IN)

- **S1** — The state of a settling lies under the repository's common git folder. `open` writes it fresh, `settle` and
  `--apply` read it there, and a file beside the clone is not read. Observed by AC1 and AC2.
- **S2** — `settle` reads `improve.gates` after the grading. Observed by AC4.
- **S3** — `--apply` reads the key again for a gate batch. Where it reads `owner`, nothing is staged and the batch
  becomes a waiting one: patch, ask, a unit that reads WONTDO, and the record saying where it went. Observed by AC3.
- **S4** — A batch graded on top of another is staged only where the other one stands on the branch as it was graded.
  Observed by AC5.
- **S5** — A batch is staged only where the spec of its unit is readable and open. Observed by AC6.
- **S6** — Ending the step by hand says in the record where each batch went, and works where a unit has no readable spec.
  Observed by AC6 and AC7.
- **S7** — `--trigger` on the build's own slug asks for the step before it fires the review. The refusal of `--review`
  says that the review has to run again over the improved head. Observed by AC8, AC9 and AC10.
- **S8** — Arms in the driver's suite for the opt-in at the derived base, for the three ways the call can fail, and for
  S7. Observed by AC8, AC10 and AC11.
- **S9** — Arms in `tools/improve/selftest.py` for S1 to S6. Observed by AC1 to AC7.
- **S10** — The module head, the README, the help pages and the verbs guide state the changed rules. Observed by AC12.

## 3. Non-goals (OUT)

- What `prove.py` accepts, and which files count as gate files. TOOL-aHonedEdge-10 and TOOL-aHonedEdge-11 have them.
- A lock on the state file. The improver runs as the same user, so the place is out of its hands and not out of its reach.
- A new policy key, flag, verb or refusal site of the driver.
- A fetch before the policy is read. The policy kit's rule for the landed revision stands.
- An edit of a closed spec of this build.
- A return of a waiting batch to the branch by the step. The ask's own line does that.

### Edges

- **consumes-from** external — `tools/improve/improve.py` and its self-test as the unit of order 7 leaves them, with the
  memory root read by one function and the case `helper` in `EDITS`

## 4. Design

Every function named here without a file is in `tools/improve/improve.py`. REVIEW is
`memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md`.

### Where the state lies (H7)

`derive_state_file(top, slug)` returns `<common git folder>/gov/improve/<slug>.json`. The folder comes from
`git rev-parse --path-format=absolute --git-common-dir`, as `prove.py#check_work` reads it. Every worktree of the
repository gives the same path.

`write_state(file, state)` is the nested function of `run_settle`, moved to module level. It makes the folder where it is
missing, and still writes aside and replaces. It has two callers:

- `run_open` writes the empty state of the range, after `build_clone` and before the record. So nothing an earlier step
  of that slug left is taken over, its spent budget included. An empty pick writes none.
- `run_settle` writes as today. A file that is missing, does not parse or names another start gives an empty state, and
  each commit is graded.

Nothing reads `<work>/state.json` any more. `<work>` keeps the clone, the scratch copies and `apply.patch`. What
`--apply` puts there is written after every check, and the patch id is compared after staging, as today.

### The order of `--apply` (H8, H9, M1)

`run_apply` asks these in order. Each one that fails refuses with exit 2, and none of them stands after `git apply`.

| Order | Asked | Words where it fails |
|---|---|---|
| 1 | the record is settled, names the unit in `Units` and gives it a batch | as today |
| 2 | the unit's spec is readable and its status is not in `DONE` | `<unit> reads <status, or no spec>, so its batch is not staged` |
| 3 | the index is empty | as today |
| 4 | the clone stands | `there is no clone at <clone>`, in the words of `settle` |
| 5 | the state file holds batches, one of them with the record's patch id | `<file> holds no graded batch`; the second keeps its words and opens with the path of the state file |
| 6 | for a gate batch, `improve.gates` does not read `owner` | the text of the next section |
| 7 | each file the graded parent changed stands at `HEAD` as in that parent | `the ordinary batch of <unit> does not stand on the branch as it was graded: <path>` |
| 8 | each file of the batch stands at `HEAD` as in that parent, with no uncommitted change | as today |

Row 7 applies where the parent of the batch commit is not the start of the record's `Range`. The files are those of
`prove.read_commit(clone, parent)`, and rows 7 and 8 compare blobs in one loop. The unit named is the one of the record's
ordinary batch. A batch that was never applied, was reverted, or was edited after it landed is refused alike.

### A gate batch whose policy has moved (H8)

`run_settle` calls `resolve_policy_value` for the key once, after `measure_batches`. A key that does not read refuses
there, and the grades are kept, so the next `settle` grades nothing twice.

At row 6 of `--apply` the answer `owner` runs these steps:

1. `write_waiting_batch` gets the files and the patch id of the record's batch, with the graded commit and its parent. It
   writes the patch and files the ask, as `settle` does under `owner`. Run again it writes the same bytes, and the ask's
   door answers `exists`. After it `run_apply` takes the build's `BACKLOG.md` out of the index again, since the ask's door
   stages the file it writes.
2. `write_batch_end(record, unit, went, held)` rewrites one row of the part `The batches`: its unit cell becomes `held`
   and its last cell `went`. Here `held` is `none`, so `read_record` lists no batch for the unit any more. The `Outcome`
   gains `; the gate batch waits for the owner` before its PINNED mark. Then `write_record` runs.
3. `write_retired` sets the unit's spec to WONTDO. It comes last, so a stop before it leaves `owed` answering `owed`,
   which is loud, and never `done` over a record that is wrong.
4. It refuses: `improve.gates reads owner now, so nothing is staged and the gate batch of <unit> waits for the owner:
   <path> · ask <id> · next: commit the record, the spec, the patch and the ask in a records commit, Pass: none, then
   run settle <slug> for the lines that remain`.

The unit stays in `Units`, as the opening unit does today where a step lands nothing. So a later `settle` prints its
`--rescope --act retire` line again, and `owed` answers `done` once the ordinary unit is CLOSED. The reason in that line
becomes `this unit of the improvement step lands nothing`, which holds for a waiting batch as well.

A waiting batch can also stand on an ordinary one. Where the parent is not the start, the ask's text gains one sentence:
`It was graded on top of the ordinary batch, so it is applied only where that one stands on the branch.`

### Dropping (M1, M2)

`run_drop` changes in three places:

- **Its refusal.** It refuses where every unit of the record is in `DONE` and one is CLOSED, and names that one. Today it
  asks that all are CLOSED, so it would call a landed step dropped whose gate batch waits. The question is asked of all
  units, before the next change, so a unit with no spec never makes it refuse.
- **`Units`.** It then holds only the units with a readable spec, or `none`. `derive_answer` has nothing else to wait
  for, and row 1 of `--apply` refuses the unit that went, also when its spec comes back.
- **The batches.** Each batch whose unit is not CLOSED gets `dropped: <why>` as its last cell, by `write_batch_end` with
  its own unit as `held`.

### The driver (M4)

In `run_trigger` of `tools/unattended/unattended.sh` the subject that equals the slug calls `check_improvement` first in
the chain that sets `_tr_why`, before `load_review_bounds`, which sets `PE_PATH` again. It stands after the test for an
ended loop. The call sends its stdout to stderr on the call itself and not in a subshell, so `_im_why` reaches the
caller and stdout holds JSON lines alone.

The ask and the reads share the one site, `fail 37 "--trigger fires no review here: $_tr_why"`. Each cause has a whole
sentence:

| Cause | Sentence |
|---|---|
| the step is owed | `the improvement step this build asked for is still owed, and it comes before the closing review: <the kit's line>` |
| the bounds, the pin flags or the pin itself do not read | `the review policy or the pin does not read: <the module's first line>` |
| the loop kit or the workflows kit does not resolve | as today |

In `verb_review` the call stays where it is. Its sentence becomes:

```
the improvement step this build asked for is still owed, so nothing is recorded: finish it, then run the closing review again over the head that holds its commits:
```

No site is added. `REFUSAL_CEILINGS` of `.memory-tree.conf` allows the driver 352, PINNED at `8f3fbd1e36`, and it stands
there.

What a build sees that owes nothing:

- For the bare `improve: not owed`, no byte differs on stdout or stderr where a review is fired.
- Any other answer than `owed` puts its one `unattended:` line on stderr and the review is fired. `--review` prints that
  line today. Only a build that asked, or a call that failed, meets it.
- The refusal of a policy that does not read has new words for every build, by the corrected fix of M4. Its exit does not
  change.

### Arms of the improve self-test

`EDITS` gains the case `forged`, whose one commit is that of `unproven`. After the improver's commit `run_step` writes a
`state.json` beside the clone that calls it proven, with the right start. `STEP_BREAKS` gains the row `derive_state_file`,
whose stand-in returns that path. The outcome read is the number of kept rows.

The other arms run on the case `two` with `land=False`, in this order over one repository where they can:

1. The second unit is applied first. Then the ordinary batch lands, is reverted, and the second is applied again. Both
   times it is refused in the words of row 7.
2. The ordinary batch stands again and its unit is CLOSED. A commit on `main` sets `improve.gates` to `owner`, and the
   second unit is applied, twice.
3. Over a fresh repository a wrapper of `measure_batches` lands that same commit before it returns.
4. Over a fresh repository: a drop, then an apply of each unit.
5. Over a fresh repository: the spec of the first unit is deleted, then a drop, then `derive_answer`.

Two rows of `check_refusals` move. `holds no graded batch` is asked of an open unit whose state file was removed, since a
CLOSED unit now refuses earlier. `there is no clone at` is asked of `run_apply` too.

A probe on 2026-12-28 made four runs over the `improve.py` of `8f3fbd1e36`, PINNED. The forged commit was kept with
nothing graded. The second unit was staged with the first absent and `owner` landed, both in one run. A dropped ordinary
batch was staged. After a drop with the spec deleted `derive_answer` gave exit 1.

### Arms of the driver's suite (M5)

They stand in the block of the improvement step in `tools/unattended/unattended.test.sh`, and so in its region four and
under its skip branch, whose count moves with them.

- **The opt-in at the base.** `improve: 2026-08-20` joins the front matter of tRun's README in a commit on `main`, which
  is pushed to the fixture's origin and merged into `unit`, and `BCP` names that merge for the arm. No policy file is
  landed. A round on the slug is refused with check 37 and names `improve.py open tRun --base`. Origin, `main` and `BCP`
  are put back.
- **The three failures.** Inside one subshell, after `load_driver_conf`, `resolve_position_engine` is kept under another
  name and a double calls it, then puts a stub's path into `PE_PATH` for `improve.py` alone. `IMPROVE_BOUND` is
  1 there for the stub that sleeps and 120 for the crash and the refusal.
  Three stubs: one dies with a traceback and exit 1, one prints a refusal and exits 2, one sleeps for five seconds. Each
  gives one line that opens with `unattended: improve`, and a recorded round.
- **The trigger.** Under a landed `improve.close = "every"` it is refused with check 37 and names `improve.py open`, and a
  subject that is not the slug is fired. With no key, stdout holds one JSON line and stderr no line of the step. With the
  traceback stub stdout holds one JSON line, and stderr the one line of the step.

The arms that quote a moved sentence move with it: one of `--review` and the two of the policy file under `--trigger`.

### What stays unseen

The module head gains these lines, and the README the first:

- the state lies outside what the improver is handed, and not outside what its user can write; the log of the clone names
  the repository it came from;
- the policy is the landed one this clone knows, so an owner's change that was not fetched is not seen, and neither is
  one that lands between the staging and the commit.

### Inventory

New functions of `improve.py`: `derive_state_file`, `write_state` and `write_batch_end`, graded by the `py.function` cell
of `.lexicon.conf`. In `selftest.py`: the case `forged` and its row of `STEP_BREAKS`. The folder `gov/improve/` under the
common git folder. No function, conf key or refusal site joins the driver.

- **Readers:** by name: `tools/improve/selftest.py`, for the state file and the words of the refusals;
  `tools/unattended/unattended.test.sh`, for the two sentences of the driver. by value: `help/improve.md`, which says where
  the grades are kept.

### Migration

A step that was opened before this unit has its state beside the clone. `settle` grades its commits again, and `--apply` of
a batch it had settled refuses with `holds no graded batch`. `--drop` ends such a step. The kit has not landed on the
default branch, so no other repository holds one.

### Files touched (estimate)

`tools/improve/improve.py` · `tools/improve/selftest.py` · `tools/improve/README.md` · `help/improve.md` · `help/loop.md` ·
`memory/map/generated/symbols.json`

`tools/unattended/unattended.sh` · `tools/unattended/unattended.test.sh` · `tools/unattended/VERBS.template.md` ·
`memory/guides/UNATTENDED-VERBS.md`, rendered from it · `memory/project/shell-role.txt`, with its widen record in this
build's `build/` folder, since both shell files stand at their count and grow

### Bug classes

- `inputs-inside-the-subjects-reach` — the class of H7; the state leaves the folder the improver is handed
- `policy-answer-frozen-at-an-earlier-step` — the class of H8; the key is read where the batch is staged
- `batch-staged-without-its-graded-base` — the class of H9; row 7 asks for the parent's files
- `invariant-held-on-one-admission-path` — the class of M1 and M4; a waiting batch and a fired review are such paths too
- `retired-escape-leaves-a-state-with-no-remedy` — the class of M2; a plain refusal at row 6 would make another one
- `refusal-branch-with-no-arm` — the class of M5; each row of the order that is new has an arm
- `destructive-step-before-its-precondition` — every row stands before `git apply`
- `append-without-an-idempotence-key` — a second `--apply` under `owner` must file no second ask
- `advisory-line-no-caller-relays` — the trigger has to put the kit's line on stderr and not swallow it
- `status-set-in-a-subshell` — `_im_why` is lost if the call is put into a pipe to move its output

### Alternatives rejected

- Refusing a `state.json` that stands before the first `settle`. REVIEW rejects it: a stopped `settle` has to go on from
  its own file and cannot tell it from a planted one.
- A signature over the state. The key would lie where the same user reads it.
- A plain refusal at row 6. There is then no patch and no ask, and the unit stays open until a `--drop` loses the change.
- `derive_answer` that treats a dropped record as done, the other fix of M2. REVIEW wants one of the two, and this one
  would leave a unit in `Units` that nobody can land.
- `fail 37 "--trigger $_tr_why"`, which would keep the old words of the policy refusal byte for byte. The signature that
  `tools/memory-tree/check-arms.py#signature` takes from it is `--trigger`, which many lines of the suite hold, so the
  site would read as armed with no arm of its own.

## 5. Production-readiness checklist

- security — the write surface gains one folder under the common git folder, which holds grades and no secret. Four
  checks stand before a batch is staged that did not stand there.
- perf / scale — `--trigger` on a slug pays one remote observation and one python start, bounded by `IMPROVE_BOUND`, as
  `--review` does. `--apply` pays one policy read for a gate batch.
- error / empty / loading states — an unreadable state is graded anew; an unreadable policy refuses and keeps the grades;
  each refusal still names `--drop`.
- observability — the record says where each batch went after a drop and after a moved policy.
- risks — a small edit of a landed ordinary batch now holds back the gate batch above it. That tree was not graded.
- testing — AC1 to AC11.
- migration — the paragraph of §4.
- user docs — `help/improve.md`, `help/loop.md`.

## 6. Acceptance criteria

The builder observes AC1 to AC7 from `tools/improve`, by `python -B -c "import selftest; ..."` with `run_step` and direct
calls of the functions of `improve.py`. One case took 8 to 10 seconds on node a on 2026-12-28, PINNED. AC8 to AC11 run
the driver in a scratch clone of this repository.

- **AC1** — When `run_step("forged", land=False)` runs, `graded` holds the commit's subject, the record keeps no commit and
  the unit reads WONTDO. Under `broken='derive_state_file'` the record keeps one.
  Red when: `settle` reads a file beside the clone.
- **AC2** — When `run_step("open")` runs, tOne.json stands in gov/improve of the common git folder with an empty `grades`,
  and `<work>` holds no `state.json`. A file planted at that path before `open` is replaced. `derive_state_file` gives
  one path for the repository and for a second worktree of it. `run_step("two", stop=True, land=False)` grades no commit
  twice.
  Red when: the folder of a worktree is used, or `open` takes over an earlier state.
- **AC3** — When `improve.gates` lands as `owner` after `settle` and `run_apply` runs for the gate unit, it refuses with
  `improve.gates reads owner now`, and `git diff --cached --name-only` prints nothing. The patch file stands and applies
  with `git apply --index`, `BACKLOG.md` holds one ask that names it, the unit reads WONTDO, and the row of the gate
  batch has the unit `none` and `waits for the owner:`. `owed` answers `done`, since the ordinary unit is CLOSED, and
  `settle` prints the `--act retire` line of the gate unit. A second `run_apply` refuses and files no second ask.
  Red when: the key is read in `settle` alone, or the refusal leaves no patch.
- **AC4** — When a wrapper of `measure_batches` lands `owner` before it returns, `settle` gives the gate batch no unit, and
  one ask names its patch.
  Red when: the key is read before the grading.
- **AC5** — When `run_apply` runs for the second unit of `two` before the first has landed, and again after the first was
  landed and reverted, each call refuses, names `TOOL-tOne-11` and `list.py`, and stages nothing. With the first
  landed it stages the gate batch.
  Red when: only the batch's own files are compared.
- **AC6** — When `run_drop` and then `run_apply` run for each unit of `two`, each apply refuses with `reads WONTDO` and stages
  nothing, and both rows of the record's batches end in `dropped: ` and the reason. `run_apply` for a unit that was
  landed and CLOSED refuses with `reads CLOSED`.
  Red when: the record's table alone decides.
- **AC7** — When the spec of the first unit is deleted and `run_drop` runs, the record's `Units` holds the second unit alone,
  `derive_answer` gives exit 0 with `improve: done`, and with the spec put back `run_apply` refuses. The same holds with
  the first spec's status line made unreadable. With one unit CLOSED and the other's spec deleted, `run_drop` still ends
  the step.
  Red when: `Units` keeps a unit that nothing can close.
- **AC8** — When `bash tools/unattended/unattended.sh --trigger <slug> --subject <slug> --cause owed` runs in a clone whose
  build owes the step, it exits 1 with check 37 and `--trigger fires no review here: the improvement step`, names
  `improve.py open`, prints no JSON and leaves the run-state file byte for byte. The same call for `<slug>-specs` prints
  its JSON line. After `improve.py settle <slug> --drop probe` the first call prints one JSON line on stdout, and
  `unattended: improve: done` on stderr.
  Red when: the step is asked for after the bounds are read, for every subject, or on stdout.
- **AC9** — When the same call runs for a build with no key, with the driver of this commit's parent and with the new one,
  the two stdout files are equal and so are the two stderr files. The same holds with `tools/improve/` moved away.
  Red when: the bare answer or a missing kit is reported.
- **AC10** — When `--review` runs on the slug of the build that owes the step, its refusal says `run the closing review again
  over the head that holds its commits` and nothing is recorded.
  Red when: the check was moved to the trigger and not kept.
- **AC11** — When the arms of §4 for the opt-in and the three failures run by hand over the new driver, the first is refused
  with check 37 and each of the others prints one line of the step and records its round. With `--anchor=` taken out of
  `check_improvement` the first is recorded. With its test for `improve: owed` taken out the traceback stub is refused.
  Red when: a stub is not reached, so its arm passes for another reason.
- **AC12** — When a reader opens the module head of `tools/improve/improve.py`, the two lines of "What stays unseen" are
  there. The README names gov/improve of the common git folder as the place of the grades, the second read of
  `improve.gates` and the rule of row 7.
  `help/improve.md` says where the grades are kept, that the key counts when the change lands, and that the driver asks
  before a review is fired. `help/loop.md` and the verbs guide name the step under `--trigger`.
  `git grep -n "state.json" -- "*improve/improve.py" "*improve/README.md" help/improve.md` prints nothing.
  Red when: a page keeps the old place, or says that the step is asked for only when a round is recorded.
- **AC13** — When `python tools/memory-tree/check-arms.py --report` runs after the commit, it lists as many sites of the
  driver as at the commit's parent.
  Red when: the ask takes a site of its own.
  figure: DERIVED at both commits.
  permission: a role that may not run it returns the need, and the main loop observes it at the close.

## 7. Gates

`improve selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `recall floor` · `recall floor arms` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test`

The close runs these. The leg `improve selftest` and the driver's suite wait for the owner's typed opt-in, so each arm is
observed RED and then GREEN by a direct call. The new cases add about a minute, an estimate, to a suite whose budget row
leaves more than that, so that row stays.

New arm: tools/improve/selftest.py · covers AC1 AC2 · the row `derive_state_file` of `STEP_BREAKS`, the old place · none
New arm: tools/improve/selftest.py · covers AC3 AC4 AC5 AC6 AC7 · each arm of §4 over `improve.py` of `8f3fbd1e36` · none
New arm: tools/unattended/unattended.test.sh · covers AC8 AC10 · the call taken out of `run_trigger`, and the old sentence of `--review` · `FLOOR_ASSERTIONS` and `FLOOR_SHARD_4`, each by the assertions the block gains
New arm: tools/unattended/unattended.test.sh · covers AC11 · `--anchor=` and the prefix test taken out of `check_improvement` in turn · the same two floors

## 8. Open questions

- **F1 — Does the unit of a gate batch that turns into a waiting one stay in the record's `Units`?** The fix of H8 takes it
  out of `Units` and out of its row.
  - (a) Out of its row alone. The unit reads WONTDO, so `owed` does not wait for it, and each later `settle` prints its
    `--act retire` line. The opening unit is kept the same way today where only gate changes were proven under `owner`.
  - (b) Out of both, to the letter of the fix. The line that retires the unit is then printed once, by a refusal, and a
    session that lost that output has nothing that names it again.

  Recommendation: (a). It gives everything the fix asks for and keeps the last step readable from the record.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — What does `--trigger` print for an answer that is neither `owed` nor the bare `not owed`?** The brief says that a
  build which owes no step sees no other byte, and the corrected fix of M4 sends the line to stderr.
  - (a) The one line, on stderr. A build that never asked gets the bare answer and so no byte.
  - (b) Nothing. A key that does not count and a call that ran past its bound are then first heard of when the round is
    recorded, after the review was paid for.

  Recommendation: (a). It reads the limit as the closed spec of TOOL-aHonedEdge-3 does, for a build that did not ask.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-28 · initial draft, from H7, H8, H9, M1, M2, M4 and M5 of
  2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.
- rev-2 · 2026-12-28 · §4 · folds `2026-12-28-build-TOOL-aHonedEdge-12-deviation-21`,
  `2026-12-28-build-TOOL-aHonedEdge-12-deviation-22` and `2026-12-28-build-TOOL-aHonedEdge-12-deviation-23`. `BACKLOG.md`
  leaves the index again after the ask is filed. The bound of 1 is the sleeping stub's alone. The refusal of a missing
  patch id opens with the path of the state file.

## 10. Reuse audit

The scout record `memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md` covers the kit, and
the step now stands in `improve.py`. This unit extends `improve.py#run_apply`, `improve.py#run_settle`,
`improve.py#run_drop` and `improve.py#run_open`, and calls `improve.py#write_waiting_batch` and
`improve.py#write_retired` from a second place. The state goes under `gov/` of the common git folder, where the hooks,
the session bindings and the recall index of this repository already lie. In the driver it reuses `check_improvement` and
the standing refusal site of `run_trigger`. In the self-test it extends `EDITS`, `STEP_BREAKS` and `run_step`.

The recall query found the class records of H8 and H9, filed with the review, and the ask TOOL-dEarlyRed-11, which says
that verdict stores under the common git folder are open to an agent's write. That limit holds here too, and §4 states it.

Recall terms used: improve settle apply state.json gate batch policy owner landed trigger closing review owed drop
retired common git dir stale verdict.
