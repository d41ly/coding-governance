# DEPL-dShippedRelease-179 — the imported-CI leg, its probe and its plan say only what the host finished saying about that commit and that job, and print no credential

**Status:** CLOSED · rev-3 · 2026-12-30 · node d · Tier-2 · base 3b68c1862b · streams deployer · order 39 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 |
| [2026-12-30-build-DEPL-dShippedRelease-179-1-acceptance-ledger.md](../build/2026-12-30-build-DEPL-dShippedRelease-179-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-179-deviation-1504.md](../build/2026-12-30-build-DEPL-dShippedRelease-179-deviation-1504.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-179-deviation-1505.md](../build/2026-12-30-build-DEPL-dShippedRelease-179-deviation-1505.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-179-deviation-1506.md](../build/2026-12-30-build-DEPL-dShippedRelease-179-deviation-1506.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-179-deviation-1507.md](../build/2026-12-30-build-DEPL-dShippedRelease-179-deviation-1507.md) | deviation | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-179-1-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-179-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-179-2-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-179-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-179-3-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-179-3-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-179-4-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-179-4-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-179-5-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-179-5-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-179-6-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-179-6-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-179-adopt-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-179-adopt-brief.md) | journal | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-179-build-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-179-build-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-179-fold.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-179-fold.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-179-legs-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-179-legs-brief.md) | journal | — |
| [2026-12-30-review-DEPL-dShippedRelease-22-closing-diff-review-round2.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-22-closing-diff-review-round2.md) | diff-review | DEPL-dShippedRelease-22 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-78 DEPL-dShippedRelease-125 DEPL-dShippedRelease-144 DEPL-dShippedRelease-178 |

<!-- /gen:spec-records -->

## 1. Goal

The closing review's round 1 over area C,
`reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md`, found a BLOCKER, B1. The leg of an
imported CI job passes the merge bar on an older commit's green while the run at HEAD is unfinished or never started. Items
H1, H2 and H3 of that review sit in the same functions. This unit makes `tools/integrations/ci_import.py` answer from what
the host finished saying about one commit and one job, and keeps the credential of a git remote out of every line.

## 2. Scope (IN)

- **S1** — B1, the run's status. `read_job_conclusion` reads each run's own `status` before it asks for the run's jobs. A run
  whose status is not `completed` answers `NONE`, `run <id> has not ended, its status is <status>`, whatever a row of its jobs
  says already (§8 F1). `read_job_runs` raises a `DeadProbe` over a run with no `status`, as it does over one with no number.
  Observed by AC1.
- **S2** — B1, a completed run that holds no verdict of the job. `read_job_conclusion` reads the run's `conclusion` and the
  job's block at that sha, and answers by the table of §4 "One run, read in order". `read_walk` goes on to the parent only
  where that table says `walk on`. The conclusions that allow it are a closed tuple, `RUN_PASSED`, so a conclusion this
  reader does not know stops the walk. Observed by AC2.
- **S3** — H2, whose row it is. `derive_row_forms(text, job)` returns the names that GitHub can show for the rows of one job of
  a workflow's text, and a row is the job's only where one of its forms takes it and the job's own name is text. The form with
  ` (` behind the name is there only where the job's block declares a matrix. Observed by AC3 and AC4.
- **S4** — H2, the ambiguous sibling. `derive_shared_job(text, job)` returns the id of the first other job of the workflow with
  a form that could show a name the imported job's forms take, or None. The leg answers `DEAD PROBE` naming that job.
  `derive_skip` tests it last, so `plan` prints `skipped · the job <id> may show the same name` and `import` refuses. `check`
  reds an import that has become ambiguous, because it reads the plan. Observed by AC3 and AC4.
- **S5** — H3, the whole list. `read_listing(read, path, key)` moves into `tools/run-gates/remote_verdict.py` and reads page
  after page until it holds as many rows as the host's `total_count`. It raises a `DeadProbe` where the two differ at the
  end, or where `total_count` is no number. The runs and the jobs of an imported job and the jobs of `read_held_runs` all go
  through it, so there is one paging loop. Observed by AC5 and AC6.
- **S6** — H1, at the source. `read_anchor` never repeats the URL. It says that the address is not a github.com repository, or
  that it holds user information and how to take it out. `read_remote_repo(root)`, new beside it, resolves the remote, raises
  the ladder's own refusal, or a fixed line in place of one that holds a credential, and serves `build_host` and
  `read_remote_verdict`, which each spelled those steps.
  Observed by AC7 and AC8.
- **S7** — H1, at the printers. `print_said`, the stderr line of `run_probe`, and `print_platform` of
  `tools/run-gates/platform_matrix.py` pass their text through the runtime kit's `render_redacted`. Observed by AC9.
- **S8** — The answers that stay. A run that ended green at HEAD reads `GREEN` at HEAD, and a job that was truly skipped at
  HEAD sends the walk to the parent. The plants of the cases `leg`, `walk` and `secret` state each run's `status` and
  `conclusion` and each list's `total_count`, as the host does, so no kept answer rests on a missing field. Observed by AC10.
- **S9** — The page and the module's text. `help/ci-import.md` says in its own words what the leg answers for each state of
  S1, S2, S4 and S5, why `plan` skips an ambiguous job, and what to do about a remote address that holds a credential. The
  docstring of `ci_import.py` says the same of the walk. Observed by AC11.

## 3. Non-goals (OUT)

- Findings H4 to H7, M1 to M8 and L1 to L4 of the same review. Fix passes take them.
- Reading a repository through an address that holds a credential. The leg refuses it as today, without repeating it.
- A new verdict word. `GREEN`, `RED`, `NONE` and `DEAD PROBE` serve each state.
- Paging or a total for the two lists `read_remote_verdict` reads. A row missing there reads `NONE` and never green.
- The text of any CLOSED spec. §4 names the sentence of unit 19 that this unit narrows.

### Edges

- **consumes-from** external — the reader, the plan and the fixture that DEPL-dShippedRelease-19, -78 and -144 built, all in the tree at `3b68c1862b`
- **hands-off** external — items H4 to L4 of the same review, which the fix passes of this build take
- **overlaps** `TOOL-aGradedDoorway-7` — it declares the whole folder `tools/run-gates/` for a shard ceiling, and moves no line of the two modules this unit edits there

## 4. Design

### One run, read in order

`read_job_conclusion(row, sha, host)` keeps its signature and its three kinds of answer: a `Verdict`, None for `walk on`, or a
raised `DeadProbe`. It takes the runs at `sha` newest first, as today. For each run the first line that holds decides:

| The run | Answer |
|---|---|
| its `status` is not `completed` | `NONE`, and no jobs are asked for |
| the workflow's text at `sha` does not read from this clone, or holds no `jobs:` key | `DEAD PROBE` naming the file and the sha |
| another job of that text may show the job's name (S4) | `DEAD PROBE` naming that job |
| the job has rows, and one of them was not skipped | as today: `RED`, `NONE` or `GREEN` from those rows |
| `conclusion` is outside `RUN_PASSED`, and the job has no row | `RED`, `run <id> ended <conclusion> and never ran <job>` |
| `conclusion` is outside `RUN_PASSED`, every row was skipped, and the job's block has a `needs:` key or a line no key is read from | `RED`, the same line |
| every row was skipped | the next run at `sha`, then `walk on` |
| the text at `sha` holds no such job | the next run at `sha`, then `walk on` |
| the text at `sha` holds the job, and the run lists no row of it | `DEAD PROBE`, `run <id> lists no <job>, and the file at <sha> holds it` |

`RUN_PASSED` is `success`, `neutral` and `skipped`. So `startup_failure`, `failure`, `cancelled` and `timed_out` stop the walk,
and so do `action_required`, `stale`, an empty conclusion and any word GitHub adds later.

The last line is a contradiction and no skip. GitHub lists a skipped job as a row, so a completed list without the job means
that this reader does not know the name. That includes an older commit where the job's own name holds an expression: no row is
taken for such a job, so a run of it that ended well is a `DEAD PROBE`.

### Whose row it is

A form is a text in which each `${{ }}` stands for any text, and `check_row_name` says whether it takes a shown name. A row is
the job's where one of its forms takes the row's name and `<name>` is text. Where `<name>` holds an expression no row is the
job's, since such a form also takes rows of other names, and the job's forms then serve only the comparison with its siblings. The
matrix form and the workflow form still take the rows behind a name that is text. `derive_row_forms` gives a job these forms,
where `<name>` is what `read_job_name` returns:

| The job's block | Its forms |
|---|---|
| any | `<name>` |
| declares a matrix | also `<name> (${{ }}` |
| calls a reusable workflow, by `uses:` | also `<name> / ${{ }}` |

A job declares a matrix where the mapping under its `strategy:` key has the key `matrix`, or where the text on the line of
`strategy:` holds the word `matrix`, the flow form. A matrix this reader does not recognise leaves the job with no row, which
is the table's last line and no green.

`read_job_name` gains one rule. A `name:` whose value goes on below its own line, starts with one of `|`, `>`, `*`, `&` and
`!`, or holds an escape is a name this reader cannot read, and it returns `${{ }}` for it. Today it falls back to the job's id,
which is a guess. `derive_skip` refuses such a job already, by its test for an expression.

`read_unread_lines` finds the lines at a mapping's own indent that `read_keys` reads no key from, such as a quoted key, an alias
or a mapping on one line. An item of a list and a closing bracket are none of them. Inside a job such a line may be the key that
is asked for, so it is never read as an absent one:

- A job with such a line and no `name:` key that is read has the name `${{ }}`, and not its id.
- A job with such a line counts as one that has a `needs:` key, in the table of "One run, read in order".

`read_jobs_block` reads a `jobs:` key with a comment behind it too. `read_run_text` reads the workflow at the sha for the leg,
and raises the `DeadProbe` of a text with no `jobs:` key and the one that names a sibling.

`derive_shared_job` compares the imported job's forms with the forms of every other job of the same `jobs:` block, and returns
the first job that has one in common:

- Against the plain `<name>`, a sibling's form collides where it matches the whole of it.
- Against `<name> (`, a sibling's form with no wildcard collides where it starts with that text. One with a wildcard collides
  where the text ahead of the wildcard and `<name> (` are equal as far as the shorter of the two goes.
- A line at the job ids' own indent that `read_unread_lines` finds, as a quoted id is, stands for a job with the form `${{ }}`.

So a sibling called `${{ matrix.suite }}` collides with every job of its workflow. `test (docs only)` collides with `test` only
where `test` has a matrix: without one, S3 never reads that row as the job's (§8 F4).

### The whole list

`read_listing(read, path, key)` asks `read(path + "&page=<n>")` from page 1, where `read` is any one-argument read over
`read_api`. It stops at the total, at an empty page, or after `LIST_PAGES` pages. `LIST_PAGES` is 50, PINNED: it is the bound the
loop inside `read_held_runs` has at `3b68c1862b`. A list that is longer is a `DeadProbe`, `GET <path> declares <total> <key> and
<n> were read`. The check that each row is an object, which `ci_import.py#read_listing` holds today, goes with it.

`read_held_runs` asks for its first page with `&page=1` already, so its saved answers keep their names. The saved answers of the
cases in `ci_import.py` take the page into their names.

### The credential

`tools/run-gates/receipt_fields.py#test_remote_userinfo` is in the same kit and imports nothing but `re`. `check_userinfo(text)`,
new in `remote_verdict.py`, asks it about the whole text and about each word of it. `read_anchor` uses `check_userinfo` to choose
between two fixed messages. Both keep the words `is not a github.com repository`, which a case reads today. The second
adds that the address holds a user name, a token or a password ahead of its host, and `git remote set-url <remote> <address
without it>`.

`read_remote_repo(root)` runs `resolve_remote`, then `git remote get-url`, then `read_anchor`. Each stop is a `DeadProbe` of its
own: the ladder's refusal, no remote at all, or a remote with no address. The ladder can quote an address itself, because
`GOV_REMOTE` or `branch.<name>.remote` may hold one. So a refusal for which `check_userinfo` answers True is replaced by a
fixed line, which asks for a remote's name in place of an address. It has to ask word by word: the pattern for an address of the
form `user:<secret>@host:path` is anchored at the start of its text, and the ladder puts words ahead of the address, so the whole
refusal alone would answer False. Every other refusal is raised as it stands. Today
`read_remote_verdict` loses the refusal, since it hands `read_anchor` an empty string.

`print_platform` gets `render_redacted` through `resolve_kit_dir("runtime", ...)`, as `read_platform_runners` gets its rows.
Where no runtime kit resolves the text goes out as it is, and `read_anchor` has already kept the address out of it.

### What this narrows in unit 19

DEPL-dShippedRelease-19 S6 sends the walk past a skipped job without condition, and reads a job that has not ended by its row.
Here the run's end comes first, and a job skipped behind a job it needs is no true skip (§8 F3). That spec is CLOSED and its
text stays as written.

### Evidence

Today's answers were read over a scratch project at `3b68c1862b`, with a green run at the parent and one push run at HEAD.
Each line is PINNED there.

| The run at HEAD | The leg today |
|---|---|
| `in_progress`, listing only `build` | `GREEN`, 1 behind, PINNED |
| `queued`, no jobs | `GREEN`, 1 behind, PINNED |
| `startup_failure`, no jobs | `GREEN`, 1 behind, PINNED |
| `failure`: `build` failed, and the job that needs it was skipped | `GREEN`, 1 behind, PINNED |
| `success`, the job in the file and in no row | `GREEN`, 1 behind, PINNED |
| the job skipped, `Unit tests (docs only)` a success | `GREEN` at HEAD, PINNED |
| a total of 101 over one row | `GREEN`, 1 behind, PINNED |

With a token in the remote's address, `leg` and `probe` print it. With an address in `branch.main.remote`, `leg` prints that
address through the ladder's refusal, a second way to the same leak that the review does not name. With two remotes and none
chosen, `leg` blames the anchor URL and puts the ladder's reason behind it.

### Inventory

| Minted | Kind | Home |
|---|---|---|
| `read_listing`, `read_remote_repo`, `check_userinfo` | functions | `tools/run-gates/remote_verdict.py` |
| `LIST_PAGES` | constant | `tools/run-gates/remote_verdict.py` |
| `derive_row_forms`, `derive_shared_job`, `read_unread_lines`, `read_jobs_block`, `read_run_text`, `check_row_name` | functions | `tools/integrations/ci_import.py` |
| `RUN_PASSED`, `UNREAD_NAME`, `EXPRESSION` | constants | `tools/integrations/ci_import.py` |
| `load_redactor` | function | `tools/run-gates/platform_matrix.py` |

`lexicon.py --suggest <name> --as py.function` printed OK at `3b68c1862b` for each function of rev-1. It printed OK at `598c1a667a`
for those that the build added: `check_userinfo`, `read_unread_lines`, `read_jobs_block`, `read_run_text` and `check_row_name`.

### Files touched (estimate)

- `tools/integrations/ci_import.py`
- `tools/run-gates/remote_verdict.py`
- `tools/run-gates/platform_matrix.py`
- `help/ci-import.md`
- `tools/runtime/dispatch.js`: the inner function of `#checkFileHeld` is renamed `resolveReal`, and nothing else of the file moves
- `memory/map/generated/symbols.json`, rendered again, and the other files that are generated of these

The rename clears a red of the leg `lexicon naming predicates` that the fix pass of DEPL-dShippedRelease-24 left, since no open
unit holds that file.

### Bug classes

- `one-row-of-a-partial-run-read-as-the-whole-run` — a missing row of an unfinished run, or of a cut list, is taken for a fact
- `name-search-resolves-a-namesake` — a row is found by a shown name that another job may show too
- `invariant-held-on-one-admission-path` — a credential reaches a line through the address, the ladder's refusal, or another printer
- `fixture-passes-by-finding-nothing` — a plant with no `status` or `total_count` passes for the wrong reason

### Alternatives rejected

- Asking `read_remote_verdict` for an imported job — lost to fit: it demands a bar step, a check suite and a pin that a project's job has none of · `tools/run-gates/remote_verdict.py`
- Asking the host for `event=push` runs alone — lost to coverage: a scheduled, queued or hand-started run counts too, and a cut list stays possible · `tools/integrations/ci_import.py`
- Redacting at the printers alone — lost to reach: the slot's own `read` verb and the landing check print the same text · `tools/run-gates/remote_verdict.py`

## 5. Production-readiness checklist

- security — each new test denies by default: an unknown status, conclusion, name or total is no green. No message repeats a remote's address, and the printers redact behind that. The token still goes to the one host alone. The workflow stays untrusted text that nothing runs.
- perf / scale — a leg asks one read less where a run has not ended, and one more for each full page beyond the first. `LIST_PAGES` bounds a list, `JOB_WALK` the commits, and the leg's ceiling the whole.
- error / empty / loading states — the two tables of §4 name each one.
- observability — each line names the run and its status or conclusion, or the job that shares the name.
- risks — a workflow with a job named by an expression alone refuses the import of every other job in it until that name has a fixed part. A later scheduled run at HEAD that fails before the job reds the leg until it is run again. Both stop loudly, and the page says so.
- testing — the arms of §7, in the cases `leg`, `plan` and `secret`, and the case `ci` of the platform matrix.
- migration — none. No row, file or key changes shape. An import that has become ambiguous reds `check`, which names the job.
- user docs — `help/ci-import.md`, S9.

## 6. Acceptance criteria

- **AC1** — When `python tools/integrations/ci_import.py --fixture --case leg` runs with a green run at the parent, a run at HEAD that is `in_progress` and lists only another job reads `NONE` naming run 7 at HEAD. So does one that is `queued` with no jobs, and one that is `in_progress` with a success of the job itself.
  Red when: the run's `status` is not read, and each of the three exits 0, as at `3b68c1862b`.
  figure: the run number is the plant's own, PINNED in the case.
- **AC2** — When `python tools/integrations/ci_import.py --fixture --case leg` runs with a green run at the parent, a run at HEAD that ended `startup_failure` with no jobs reads `RED` naming the run and that word. One that ended `failure` where the job was skipped and its block has `needs:` reads `RED` too. One that ended `success` and lists no row of a job the file holds reads `DEAD PROBE`.
  Red when: a missing or skipped row alone sends the walk on, and each of the three exits 0 at 1 behind, as at `3b68c1862b`.
- **AC3** — When `python tools/integrations/ci_import.py --fixture --case leg` runs with a red run at the parent, the job skipped at HEAD beside a success of the separate job `Unit tests (docs only)` reads `RED`, 1 behind. With a sibling whose `name:` is `${{ matrix.suite }}`, the leg reads `DEAD PROBE` naming the sibling's id. A job whose block declares a matrix still reads `GREEN` from its ` (` rows.
  Red when: the ` (` form is taken with no matrix, or a sibling's expression is compared as plain text, and either leg exits 0, as at `3b68c1862b`.
- **AC4** — When `python tools/integrations/ci_import.py --fixture --case plan` runs, a job ruled `import` beside a sibling whose name is an expression prints `skipped · the job <id> may show the same name`, and `import` of it exits 1 with nothing written. A job with a matrix beside a sibling that is named with its name and ` (` prints the same, and one with no matrix beside that sibling prints `import`.
  Red when: `derive_skip` does not ask about the siblings, and the plan prints `import` for all of them, as at `3b68c1862b`.
- **AC5** — When `python tools/integrations/ci_import.py --fixture --case leg` runs with a list of runs whose total is above its rows, no later page saved and a green run at the parent, the leg and the probe each read `DEAD PROBE`. With the second page saved and a failed push run of the job on it, the leg reads `RED` at HEAD.
  Red when: the total is not compared, and the leg exits 0 on the parent's green, as at `3b68c1862b`.
- **AC6** — When `git grep -n "&page=" -- tools/run-gates/remote_verdict.py tools/integrations/ci_import.py` runs, the one line outside the fixtures is in `read_listing` of `remote_verdict.py`, and `python tools/run-gates/verdict_backends.py --fixture --plant held` still prints `all held`.
  Red when: the held reader keeps a loop of its own beside the shared one, or its saved answers no longer resolve.
- **AC7** — When `python tools/integrations/ci_import.py --fixture --case secret` runs with a planted token in the remote's address, no output of `leg`, `probe` or `platform_matrix.py verify` holds the token or the address. The token stands once as a password and once alone as the user, where `leg` and `probe` name `git remote set-url`, and once in an address that `branch.main.remote` holds, where they ask for a remote's name.
  Red when: a message repeats the address, as `read_anchor` and the ladder's refusal do at `3b68c1862b`.
  fixture: `verify` is asked in process under `platforms.verify = ci` and `verdict.remote.trust = app-only`, its policy reader stood in for as `MatrixWorld` does, since a check with no pin stops before the remote is read.
- **AC8** — When `python tools/integrations/ci_import.py --fixture --case secret` and `python tools/run-gates/platform_matrix.py bar --fixture --case ci` run over a repository with two remotes and none chosen, each prints the ladder's `cannot choose a remote` with `GOV_REMOTE`, and neither says `not a github.com repository`.
  Red when: the refusal goes through `read_anchor`, so that `verify` prints `(none)`, as at `3b68c1862b`.
- **AC9** — When `python tools/integrations/ci_import.py --fixture --case secret` runs with `read_anchor` stood in for by one that raises the address with its password, `leg`, `probe` and `platform_matrix.py verify` each print `<redacted:url-userinfo>` in its place.
  Red when: a printer writes the text as it came, as each of the three does at `3b68c1862b`.
- **AC10** — When `python tools/integrations/ci_import.py --fixture --case leg` runs over plants that state `status`, `conclusion` and `total_count`, a run that ended `success` at HEAD reads `GREEN` at HEAD, and a job skipped in a run that ended `success` or `skipped` reads the parent's verdict, 1 behind. A run that ended `failure` where the job itself succeeded reads `GREEN`. The cases `walk` and `secret` print `0 missed` over plants of the same shape.
  Red when: the new reads stop a true skip or a true green, or a plant still leaves a field out, as `write_answers` does at `3b68c1862b`.
- **AC11** — When `grep -n -e "needs:" -e "may show the same name" -e "git remote set-url" -e "never started" help/ci-import.md` runs, it prints a line for each of the four, and the page's sentence about landing twice still says that the leg reads `NONE` until the run has ended.
  Red when: the page leaves out a state the leg now answers. It holds none of the four at `3b68c1862b`.

## 7. Gates

`integrations adapters` · `integrations release` · `run-gates adopter e2e` · `ci import registration` · `ci import fixtures` · `platform matrix` · `help page commands` · `help reference pages` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `install-prefix self-test` · `check-wiring self-test` · `push-main self-test` · `settings-merge selftest` · `lexicon naming predicates` · `spec-tokens self-test` · `chain-packet self-test` · `dead-path carriers self-test` · `python resolver (behaviour + inline parity + idiom ban)` · `run-gates gov canary` · `kit-placeholders self-test` · `foreign-prefix parity (every self-test at three prefixes)` · `leak shapes (every leftover ends within its bound)` · `run-gates canary` · `run-gates evidence` · `govkit selftest` · `govkit acceptance matrix` · `profile-bar selftest` · `measure-legs selftest` · `run-gates turnstile` · `run-gates run-log line` · `pre-push run-log line` · `policy fixtures` · `record door fixtures`

The arms join the cases `leg`, `plan` and `secret` behind `ci import fixtures`, so no leg, case or budget row is new.

New arm: tools/integrations/ci_import.py · covers AC1 · a run in progress with only a sibling job, its failing case the status left unread · none

New arm: tools/integrations/ci_import.py · covers AC1 · a run queued with no jobs, its failing case the same · none

New arm: tools/integrations/ci_import.py · covers AC1 · a run in progress whose own job is a success already, its failing case the row read ahead of the status · none

New arm: tools/integrations/ci_import.py · covers AC2 · a run that ended `startup_failure`, its failing case the conclusion left unread · none

New arm: tools/integrations/ci_import.py · covers AC2 · a job skipped behind a failed job it needs, and a completed run with no row of a job the file holds, their failing case `walk on` for each · none

New arm: tools/integrations/ci_import.py · covers AC3 · the skipped job beside `Unit tests (docs only)`, its failing case the ` (` form taken with no matrix · none

New arm: tools/integrations/ci_import.py · covers AC3 AC4 · a sibling whose name is an expression, in the leg and in the plan, its failing case `derive_shared_job` answering None · none

New arm: tools/integrations/ci_import.py · covers AC5 · a total above its rows, with and without the second page, its failing case the total left uncompared · none

New arm: tools/integrations/ci_import.py · covers AC7 AC8 AC9 · a planted token in each place of the address, the ladder's refusal, and a source that repeats the address, their failing case the message or the printer restored · none

New arm: tools/run-gates/platform_matrix.py · covers AC8 · two remotes and none chosen in the case `ci`, its failing case the empty string handed to `read_anchor` · none

New arm: tools/integrations/ci_import.py · covers AC10 · green at HEAD and a true skip at HEAD over plants that state every field, its failing case a skip that stops the walk · none

What these do not check: that GitHub's own total is true; that a commit with no run at all has none coming, since a run the host
has not created yet and a commit nobody pushed look alike, and the leg then says how far behind its verdict sits; or a
credential in an address of a shape `test_remote_userinfo` states that it does not see.

## 8. Open questions

- **F1 — What does a run that has not ended say where the job's own row already concluded?** Options: (a) `NONE` until the run
  ends; (b) the row's conclusion. (b) lands sooner, but a list that is still filling can hold one part of a matrix and not the
  next. The page already promises `NONE` until the run has ended. RESOLVED (agent, 2026-12-30, delegated): (a), one rule for
  every unended run, as item 2 of the brief states it. options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — Which word does a run get that ended badly and never ran the job?** Options: (a) `RED`; (b) `NONE`. Each fails the leg.
  `NONE` tells the reader to wait, and no wait changes a run that has ended. RESOLVED (agent, 2026-12-30, delegated): (a), the
  word whose remedy is true. options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — Is a job truly skipped where a job it needs failed?** GitHub marks it `skipped`, as it marks one that its own `if:` left
  out. Options: (a) no, where the run ended outside `RUN_PASSED` and the job's block has `needs:`; (b) yes, every skipped row
  walks on; (c) no, in any run that ended badly. (b) leaves B1's consequence standing: a HEAD whose build broke passes on the
  parent's green, seen in §4 "Evidence". (c) reds the leg for a job that a condition left out, because an unrelated job
  failed. RESOLVED (agent, 2026-12-30, delegated): (a). It can still red a job that a condition left out, where that job also
  has `needs:` and the run failed, and that is the loud direction. options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — Which sibling is ambiguous?** Options: (a) one that could show a name the job's own forms take; (b) any whose name
  could start with the job's name and ` (`, matrix or none, as the review words it. (b) refuses `test` beside `test (docs only)`
  though S3 never mixes the two. RESOLVED (agent, 2026-12-30, delegated): (a), one rule for whose row it is, read twice. The
  imports of (a) hold each one of (b) and more. options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F5 — What happens to a list longer than one page?** Options: (a) read on to the total, and a dead probe where it is not
  reached; (b) a dead probe at once. (b) leaves a commit with a full page of runs red for good. RESOLVED (agent, 2026-12-30,
  delegated): (a), through the loop the held reader has already. options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-30 · initial draft, promoted from item B1 of the closing review's round 1 over area C, with its items H1, H2 and H3.
- rev-2 · 2026-12-30 · section 7 names the leg `govkit acceptance matrix`: the merge `41b32cc438`, the fix pass of DEPL-dShippedRelease-78, widened that leg's guard to `tools/integrations/`, where this unit writes `ci_import.py`.
- rev-3 · 2026-12-30 · §2 S3 and S6, §4 One run, read in order, Whose row it is, The credential, Inventory and Files touched · the built unit's deviation records folded, each checked against the pass commit `59cf70fbf2`: 2026-12-30-build-DEPL-dShippedRelease-179-deviation-1504 (a refusal of the remote ladder is asked for a credential word by word too, by `check_userinfo`), 2026-12-30-build-DEPL-dShippedRelease-179-deviation-1505 (inside a job a line no key is read from leaves the name unknown and counts as `needs:`, a `jobs:` key with a comment is read, and a text with none is a dead probe), 2026-12-30-build-DEPL-dShippedRelease-179-deviation-1506 (a job whose own name holds an expression has no row in the leg) and 2026-12-30-build-DEPL-dShippedRelease-179-deviation-1507 (a rename in `tools/runtime/dispatch.js` repairs a red of DEPL-dShippedRelease-24, and the symbol map is rendered again); by the brief 2026-12-30-prompt-DEPL-dShippedRelease-179-fold. No status and no criterion's label or number moved.

## 10. Reuse audit

No reuse scout of this build names this unit, so the seams were read from source at `3b68c1862b`, and each is extended in place:

- `tools/run-gates/remote_verdict.py#read_held_runs` holds the one paging loop, and S5 makes it the shared `read_listing`. Its
  sibling `read_remote_verdict` tests a run's `status` already, and S1 follows it.
- `tools/run-gates/receipt_fields.py#test_remote_userinfo` tells an address with a credential, and `check_release_field` there is
  the refusal that repeats none. S6 follows both.
- `tools/runtime/redaction.py#render_redacted` is the redactor of `tools/integrations/release.py`, and S7 calls it.
- `tools/integrations/ci_import.py#read_keys` and `#read_block` read a workflow by indentation, and S3 and S4 ask them.
- No existing seam fits the question of whose row a shown name is. A grep of `tools/` for `strategy` and `matrix.` beside a job's
  name finds `read_job_name` alone.

The recall probe surfaced unit 19's spec and deviation 1246, which match a job by its shown name, and the review itself. They
agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "how does the imported CI leg read a run that has not ended and which job of it is the imported one" --terms "imported ci job run conclusion status completed walk first-parent total_count pagination matrix job name remote url credential redact dead probe"`
