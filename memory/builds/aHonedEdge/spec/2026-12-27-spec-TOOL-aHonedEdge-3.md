# TOOL-aHonedEdge-3 — the improvement unit: one look at the end of a build, and only what is proved lands with it

**Status:** CLOSED · rev-2 · 2026-12-27 · node a · Tier-2 · base a030d58b · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-build-TOOL-aHonedEdge-1-dossier-improve.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-dossier-improve.md) | research | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 |
| [2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md) | research | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-4 |
| [2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv](../build/2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-build-TOOL-aHonedEdge-3-acceptance-ledger.md](../build/2026-12-27-build-TOOL-aHonedEdge-3-acceptance-ledger.md) | log | — |
| [2026-12-27-build-TOOL-aHonedEdge-3-deviation-10.md](../build/2026-12-27-build-TOOL-aHonedEdge-3-deviation-10.md) | deviation | — |
| [2026-12-27-build-TOOL-aHonedEdge-3-deviation-11.md](../build/2026-12-27-build-TOOL-aHonedEdge-3-deviation-11.md) | deviation | — |
| [2026-12-27-build-TOOL-aHonedEdge-3-deviation-8.md](../build/2026-12-27-build-TOOL-aHonedEdge-3-deviation-8.md) | deviation | — |
| [2026-12-27-build-TOOL-aHonedEdge-3-deviation-9.md](../build/2026-12-27-build-TOOL-aHonedEdge-3-deviation-9.md) | deviation | — |
| [2026-12-27-build-TOOL-aHonedEdge-3-red-fix-1.md](../build/2026-12-27-build-TOOL-aHonedEdge-3-red-fix-1.md) | red-fix | — |
| [2026-12-27-build-TOOL-aHonedEdge-3-widen-1.md](../build/2026-12-27-build-TOOL-aHonedEdge-3-widen-1.md) | widen | — |
| [2026-12-27-build-TOOL-aHonedEdge-3-widen-2.md](../build/2026-12-27-build-TOOL-aHonedEdge-3-widen-2.md) | widen | — |
| [2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md](../build/2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-prompt-TOOL-aHonedEdge-1-brief.md](../prompts/2026-12-27-prompt-TOOL-aHonedEdge-1-brief.md) | research | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-4 |
| [2026-12-27-prompt-TOOL-aHonedEdge-3-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aHonedEdge-3-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aHonedEdge-3-2-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-aHonedEdge-3-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aHonedEdge-3-fold.md](../prompts/2026-12-27-prompt-TOOL-aHonedEdge-3-fold.md) | research | — |
| [2026-12-27-prompt-TOOL-aHonedEdge-3-spec-brief.md](../prompts/2026-12-27-prompt-TOOL-aHonedEdge-3-spec-brief.md) | research | — |
| [2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md](../reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md) | diff-review | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 |

<!-- /gen:spec-records -->

## 1. Goal

A build that asks for it gets one improvement step before its closing review. One agent looks once, in a scratch clone,
at the files `measure.py` picked. `prove.py` grades what it returns, and only proven commits reach the branch: the
ordinary ones in one commit, the gate changes in another. A build that does not ask closes as it does today.

## 2. Scope (IN)

- **S1** — The policy keys `improve.close` and `improve.gates`, with summary, usage, preset values and a reader in the
  kit. Observed by AC1 and AC14.
- **S2** — The build README's key `improve: <date>`, admitted by the front-matter schema and read at the run's base. It
  counts only where the owner asked. Observed by AC1 and AC14.
- **S3** — `improve.py owed`, which answers `not owed`, `owed` or `done`. Observed by AC1.
- **S4** — The driver asks it in `verb_review`, for the build's own slug alone, and refuses the round while the answer is
  `owed`. Observed by AC2 and AC3.
- **S5** — `improve.py open`: the measurements, the record, the clone, the unit's micro-spec and the improver's task.
  Observed by AC4, AC5 and AC12.
- **S6** — The improver's task text, for a pick with measurements and for one without. Observed by AC6.
- **S7** — `improve.py settle`: each commit graded, the kept ones put into two batches, each batch graded as a whole.
  Observed by AC7, AC9 and AC10.
- **S8** — `settle --apply <unit>`, which puts one batch on the branch, and the gate batch as a unit of its own.
  Observed by AC7 and AC11.
- **S9** — Under `improve.gates` at `owner`, the gate batch stays off the branch as a patch file, and one ask names it.
  Observed by AC8.
- **S10** — The record, one per build, and the ways the step ends early. Observed by AC4, AC5, AC9 and AC10.
- **S11** — The self-test's planted builds and the stand-ins that break its rules. Observed by AC13.
- **S12** — The help page, the verbs guide, the usage rows, the runbook step, the README, the dossier and the kit
  descriptors. Observed by AC14.
- **S13** — One ask in this build's `BACKLOG.md` that names what each unbuilt dClosedLoop part takes over. Observed by
  AC15.

## 3. Non-goals (OUT)

- An edit to `tools/loop/loop.toml`, to a chain build's spec or to a role definition.
- A value in `.governance/policy.toml`, or a new key in a root conf file, which
  `tools/policy/policy.py#check_legacy_homes` refuses.
- Starting the agent, filing a rescope row, dispatching or committing. The command prints those lines and the main loop
  acts on them.
- A change to what `prove.py` accepts or to what `measure.py` picks.
- A second session, a retry of a dropped commit, or a look at each pass.
- Running a suite that a proof names as owed.

### Edges

- **consumes-from** `TOOL-aHonedEdge-1` — `measure_commit`, `build_bench`, `check_judging_file` and the object they
  return; without them nothing can be kept
- **consumes-from** `TOOL-aHonedEdge-2` — `measure_range` and `render_table`; without them there is no pick
- **hands-off** `TOOL-aHonedEdge-4` — `render_task`, `build_clone`, `build_planted_commit` and `LIMITS`, so that both of
  its looks run as the shipped step runs; the task is one text for both, and the measurements stand in it only for an
  aimed pick
- **hands-off** external — the parts of dScopedBuild, dTendedCadence and dCalibratedLens that S13's ask names

## 4. Design

One new module, `tools/improve/improve.py`, beside `prove.py` and `measure.py`, which it imports as modules of the same
directory. DESIGN below is the trial design,
`memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-2-trial-design.md`.

### Command line

```
python tools/improve/improve.py owed <slug> [--base <sha>] [--anchor <kind>] [--repo <dir>]
python tools/improve/improve.py open <slug> [--base <sha>] [--work <dir>] [--budget <seconds>] [--repo <dir>]
python tools/improve/improve.py settle <slug> [--work <dir>] [--apply <unit> | --drop <why>] [--repo <dir>]
```

`--repo` is the current directory by default. `--work` is `improve-<slug>` in the system temp directory, so `settle`
finds what `open` made without being told. `open` and `settle` exit 0 when done and 2 on a refusal,
`improve: REFUSING · <why>`, having written nothing. Each refusal names `settle <slug> --drop <why>`, the way out that
always works.

### The policy keys and the README key

| Key | Allowed | Default | Meaning |
|---|---|---|---|
| `improve.close` | `off`, `opt-in`, `every` | `opt-in` | whether a build owes the step: never, by its README key, or always |
| `improve.gates` | `auto`, `owner` | `auto` | whether a proven gate batch lands by itself or waits for the owner |

Each shipped preset assigns both keys their default. The owner's rule is that approval is needed only where a project
opts in to it, and choosing a preset is not that. The namespace `improve` gets its `[[namespace]]` row. The owner of
both rows is `aHonedEdge`, which is no build of the design view, so the two names join the `unnamed-keys` population by
a widen record, as TOOL-dFreeFlow-4 did for its key.

The keys are read through the policy kit's `resolve`, found by the inline `resolve_kit_dir` block. Where no policy kit
resolves, the module's own defaults hold, and the self-test compares them with the catalogue.

`improve` joins `FRONT_MATTER_KEYS` as `("authored", "date", False)` and the `build-readme` row of the record kinds.

### Whether the step is owed

`owed` prints one line and answers by the first row that applies.

| Line | Exit | When |
|---|---|---|
| `improve: not owed` | 0 | the policy says `off`; or it says `opt-in` and the README at the base has no `improve:` key |
| `improve: not owed · <why>` | 0 | under `opt-in` the key is there and does not count |
| `improve: done · <record>` | 0 | the record is settled, and each unit it names is CLOSED or WONTDO |
| `improve: owed · <what is missing> · next: <command>` | 1 | in every other case |
| `improve: REFUSING · <why>` | 2 | the policy or the repository does not read |

The key counts when its value is a date and one of these holds. The README's mode is `slug` and the anchor is
`default-branch`. Or its mode is `prompt` and a prompt record at the same base quotes the owner asking for it. That is
check 89's rule for `spec-audit:`. The quote is the `> ` lines under `## The prompt`, joined, as `read_audit_ask_record`
reads them. The ask is `improve:` followed by a date, or "opt in", "opt-in" or "optin", then "in", "into" or "to", an
optional "the", "improvement step" or "improvement unit", and "for this build".

With no `--base` the README of the working tree is read. A key found there exits 2, since the base decides whether it
counts. No key there reads `not owed`.

### The driver

`resolve_position_engine` takes an optional second argument, the kit's home, `loop` by default. A new function
`check_improvement` stands beside `run_loop_verb`:

1. It returns at once and in silence where `improve.py` or python does not resolve.
2. In one command substitution it calls `observe_anchor` and `trusted_base <run-state file> allow-degenerate`, their
   output dropped, and takes `TB` and `ANCHOR_KIND`. A refusal there changes no global of the caller. It leaves the base
   out of the next call.
3. It runs `owed` through `run_bounded` under a constant of its own, `IMPROVE_BOUND`, 120 seconds, PINNED here as a
   choice. The driver's `PROGRESS_BOUND` is 10, too short for a python start and three git reads on a busy node.
4. Exit 1 hands the line back as the reason to refuse. The bare `improve: not owed` prints nothing. Any other answer, a
   crash and a fired bound included, prints one `unattended:` line and lets the round go on.

`verb_review` calls it only where the subject is the slug, after `check_review_ended` and before `load_review_bounds`. So
a refused round draws on no budget and writes no row. The refusal and the one for unread review bounds share one
`fail 37`. It opens with the first line below, and the sentence of the refusal that applies follows in full. The second
line is this step's sentence, before the relayed line:

```
--review records no round here:
the improvement step this build asked for is still owed, so its closing review waits and nothing is recorded:
```

`check-arms.py --report` listed 352 sites of the driver on 2026-12-27, PINNED, and `REFUSAL_CEILINGS` allows 352, PINNED.
A new site would pass that ceiling, which is the owner's to raise, so the refusal joins a standing site and no refusal
ceiling moves.

The driver's edge to the kit gets its own `optional` row in `tools/unattended/kit.toml`, at `point.runtime.cadence`,
whose fallback is that no step is owed.

### Opening

1. Where the build has a record already, print its next lines again and stop.
2. Derive the range. Its head is `HEAD`. Its base is `git merge-base` of the remote's default branch and `HEAD` where that
   commit descends from `--base`, else `--base`. After a merge of the default branch the first leaves the merged files
   out. With neither, refuse.
3. Call `measure_range` with order `aimed`.
4. **An empty pick.** Write a settled record with the reason, no unit and no clone.
5. **A pick.** Make `<work>/clone`, a local clone with no remote, on a branch `improve` at the head. Write the record,
   the micro-spec and the task, then print the steps below.

The unit's id takes the family of the build's highest unit and the next free number in the build's folder, `RUN.md` and
`BACKLOG.md` included. Its `order` is one past the highest order in use. The printed steps are the `--rescope --act add`
line, the roster row, the records commit, the `--brief` line with the task as its file, and the start of one `gov-builder`
on that task. The improve kit's own path in them is derived from the tool root, and the driver's comes from
`resolve_driver`.

### The micro-spec

`render_unit_spec` writes a Tier-1 spec with the eight sections of `memory/TEMPLATE-SPEC.md`. The header copies `node`
and `streams` from the build's newest spec, and `base` is the range's base.

- **Goal** and **Scope** name the batch, ordinary or gate, and the record.
- **Files touched** lists the picked files at `open`, and the batch's real files after `settle`.
- **Acceptance** is one criterion: `git show <pass commit> -- <files> | git patch-id --stable` prints the patch id that
  the record gives for the batch. Anyone can check it later, with no clone and no second proof.
- **Gates** lists each leg of the manifest whose guard covers one of the files. Where none does, it names the first leg
  that has no guard.

`settle` writes the text again. Where it differs, the revision rises by one with its line, and the status stays.

### The improver's task

`render_task(clone, result)` returns DESIGN's common text, then arm M's insert where the result's order is `aimed` and
arm W's where it is `plain`. The text changes only where this build changed a rule:

| Passage of DESIGN | Text here |
|---|---|
| "It is a scratch copy: nothing you commit here lands." | It is a scratch copy. A command grades each commit, and only what it proves is carried to the real branch. |
| "a gate or its threshold" | a gate's rule or its threshold |
| "Do not edit a test, a fixture, a waiver list or a gate file." | Do not edit a file that judges a change: a test, a fixture, a waiver or baseline list, a limit, a policy or conf file, the leg manifest, or anything under {kit}. A commit that does is dropped. A file marked `gate` below may be edited, in a commit that touches no unmarked file. |
| "A changed line that no command reaches counts as not proven." | A changed or added line that no command reaches counts as not proven. For a file marked `gate`, one altered copy also has to make the old and the new file fail in the same way. |
| "Below is a measurement of each command: its time, the processes it starts, the files it opens and its dearest functions." | Below is what a command read about each file: lines gained, launches added and names nobody uses. For each of its commands it gives the processes started, the files opened and the files opened more than once, before and after this build. |

Each listed file carries its commands, and `gate` where the pick says so. The measurements are `render_table`'s output.
The task is written to the build's `prompts/` folder as `<date>-prompt-<unit>-improver.md`, with its binding lines.

### Settling

The commits are those between the clone's start and its `HEAD`, oldest first.

1. **Limits.** Commits past the eighth are dropped, and so is one that has not exactly one parent.
2. **Each commit alone.** The improver commits one after another on one branch, while `prove.py` grades against a
   parent. So each commit is planted on the start: `git merge-tree --write-tree --merge-base=<its parent> <start>
   <commit>`, then `git commit-tree` with its message. One that conflicts does not stand alone and is dropped.
3. **Grades.** One bench at the start serves all of them, through `measure_commit(..., bench=...)`. Each result goes to
   `<work>/state.json` as soon as it exists, with the seconds it took, so a stopped `settle` goes on where it was. A
   `Refused` drops that commit with its reason. The rest are still graded.
4. **Batches.** A proven commit whose `gate` list is empty goes to the ordinary batch, any other proven one to the gate
   batch. Each batch is built by the same `merge-tree` call, in the improver's order. A commit that conflicts inside its
   batch is dropped and named. The gate batch stands on the ordinary one, so either can be reverted last-in first-out.
5. **Each batch once more.** `measure_commit` grades the batch's one commit against its parent. A batch of one commit
   that stands on the start is that commit, already graded, and is not run again. A batch that is not proven is dropped
   whole, and the gate batch then stands on the start.
6. **The result.** The record and the micro-specs are written and the next steps printed: for each unit its `--dispatch`
   line with the batch's files, a records commit of the run-state file, its `settle --apply` line and the subject and
   trailers its commit needs. The records commit stands between the two because `--dispatch` stages its row and `--apply`
   refuses an index that holds anything. For the second unit a `--brief` line that names the improver's task is printed
   too, since the brief-recorded leg refuses a CLOSED unit with no brief row.

The unit of `open` carries the first batch that is kept. The second batch, always the gate one, gets the next id, its
own micro-spec, `--rescope` line and next `order`. Where no batch lands, the unit's spec turns WONTDO with a `retired:`
tail that names the record, and the line `--rescope --act retire` is printed.

`settle` can take hours. The page says to run it in the background, and stderr names what is being graded.

### Putting a batch on the branch

`settle --apply <unit>` refuses unless the record is settled and names the unit, the index holds nothing, and each file
of the batch at `HEAD` equals that file at the batch's parent in the clone. So nothing lands on code that moved after it
was graded. It then pipes the batch's binary diff into `git apply --index`, compares the patch id of what is staged with
the record's, and prints the commit's subject and trailers. The main loop commits, under the pass rules as they stand.

### Gate batches that wait

Under `owner` the gate batch is graded as always and gets no unit. Its diff is written to the build's `build/` folder as
`<date>-build-<unit>-improvement-gate.patch`, binding lines first, which `git apply` skips. `settle` files one ask
through the memory-tree kit's `gov_record.py new ask`, which names the patch, the files and the proof. A second run
answers `exists`. Where that kit does not resolve, the ask's text is printed instead.

### The record

`<date>-build-<unit>-improvement.md` in the build's `build/` folder. With no unit, the id is the build's highest one.

| Part | Holds |
|---|---|
| head | the binding lines; `State:` `open` or `settled`; `Units:`; `Range:`; `Outcome:` in one sentence |
| the pick | `render_table`'s output |
| the commits | for each: sha, subject, kept or dropped, verdicts, reason, gate files, `Class`, `Claims`, `Predicted`, counts old and new, code lines, what it owes |
| the batches | kind, unit, commits, verdict, files, patch id, and where it went |
| the session | the improver's time and output tokens, and whether it passed its limit |
| owed | the suites and timings the kept commits owe, each once |

A dropped commit has the same line as a kept one. Time and tokens come from the build's agent ledger: the last
`gov-builder` row that names the unit, joined by its run to its `returned` row. With no such row the record says `not
read` and why. Each measured figure is marked PINNED with its date and node.

### Limits

One table, `LIMITS`, in the module.

| Key | Figure | Source |
|---|---|---|
| `session_minutes` | 45 | DESIGN's session |
| `commits` | 8 | DESIGN's number of improvements |
| `grading_seconds` | 14400 | an estimate. The brief gives 46 minutes for one commit here, PINNED on 2026-12-27; seven more fit at up to 27 each, since they share the old side |

The main loop holds the session limit: it stops the agent at 45 minutes and settles what the clone holds. The record
says when a session ran longer. `grading_seconds` counts over all runs of `settle` and is looked at before each commit.
Past it, the commits left are dropped as `not graded: the budget was spent`. The batches are still graded.

### How the step ends early

| What happens | The record's outcome | What follows |
|---|---|---|
| the range has no provable code | the reason `measure.py` gives | no agent, no unit |
| the clone holds no new commit | the improver returned no commit | the unit is retired |
| no commit is proven | each one with its reason | the unit is retired |
| a batch fails its second grading | the batch and its reason | the other batch goes on |
| `settle --drop <why>`, at any time | `<why>` | nothing is graded; each open unit is retired |

`--drop` works with no record, no clone and no measurement, and writes the record it needs. It refuses only a unit that
is CLOSED. So a lost clone, another machine or a refused measurement never keeps a build from closing.

### Inventory

The module `tools/improve/improve.py`. Its functions `resolve_policy_value`, `check_opt_in`, `derive_answer`,
`read_record`, `write_record`, `derive_range`, `derive_unit_id`, `build_clone`, `render_task`, `render_unit_spec`,
`build_planted_commit`, `build_batch`, `read_session`, `run_open`, `run_settle`, `run_apply`, `run_drop` and `main`, led
by verbs of `.lexicon.conf`'s `VERBS` and graded by its `py.function` cell. Beside them stand `resolve_build`,
`read_header`, `read_specs`, `derive_number`, `read_units`, `write_text`, `derive_mark`, `render_steps`, `derive_work`,
`build_merge`, `build_commit`, `derive_patch_id`, `measure_commits`, `measure_batches`, `render_row`, `render_parts`,
`write_retired` and `write_waiting_batch`. Each holds one step that two of the first list share, or one part of
`run_settle`. `resolve_driver` finds this install's driver through the inline `resolve_kit_dir` block. In the self-test,
`run_step`, with `build_folder` and `build_step_repository`. In the driver, `check_improvement`. The
policy keys `improve.close` and `improve.gates`, the namespace `improve` and the README key
`improve`. The usage rows `script:{prefix}/improve/improve.py#owed`, `#open` and `#settle`. The kit's descriptor
declares its `policy` and `memory-tree` edges as `requires_if` rows, which select no kit. No leg, kit or conf key is
added, and the lander mints the versions.

### The self-test

`selftest.py` gains planted builds: a repository with a build folder, a README and a prompt record, a manifest with one
gate, and an improver played by a list of commits. `run_step(case, broken=None, **options)` runs one case through the
commands and returns the answers, the record, the printed lines and the branch's log, which is the direct check a builder
uses. By default a stand-in for `measure_commit` gives each planted commit the verdict its case names. The case
`real` uses the shipped one.

### Files touched (estimate)

`tools/improve/improve.py` · `tools/improve/selftest.py` · `tools/improve/README.md` · `tools/improve/kit.toml`

`tools/unattended/unattended.sh` · `tools/unattended/unattended.test.sh` · `tools/unattended/kit.toml` ·
`tools/unattended/VERBS.template.md` · `memory/guides/UNATTENDED-VERBS.md` · `memory/project/shell-role.txt`, with its
widen record in this build's `build/` folder, since the driver and its suite grew

`tools/policy/catalogue.toml` · `tools/policy/presets.toml` · `help/reference/policy.md` ·
`memory/project/unnamed-keys.txt`, with its widen record in this build's `build/` folder

`tools/memory-tree/gen_build_index.py` · `tools/memory-tree/record-kinds.toml`

`tools/govkit/usage.toml` · `tools/run-gates/selftest-budgets.txt` · `tools/govkit/registry.toml` and
`tools/gate-legs.json`, for the ceiling of the leg `improve selftest`

`help/improve.md` · `help/README.md` · `help/policy.md`, for its list of keys with a consumer · `WIRE-INTO-PROJECT.md` ·
`memory/map/features/improve.md`, with the map's generated files · `memory/builds/aHonedEdge/BACKLOG.md`

`memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-dossier-improve.md`, the dossier's prose record ·
`memory/guides/SESSION-KICKOFF.md`, for its last-audit stamp, since the leg manifest is a path it watches

### Bug classes

- `inputs-inside-the-subjects-reach` — a run can write the key that opts it in, so the base and the quoted prompt decide
- `status-set-in-a-subshell` — the driver's base is derived in a substitution, on purpose, and must not be read outside
- `advisory-line-no-caller-relays` — a key that does not count is said by the command and has to reach the driver's output
- `destructive-step-before-its-precondition` — `--apply` has to compare the files before it stages one
- `append-without-an-idempotence-key` — a second `open` or `settle` must add no second record, unit or ask
- `id-matched-as-a-substring` — unit 1 of a build must not match unit 10 in a record, a ledger or a spec header
- `degradation-known-but-unreported` — a spent budget, a missing ledger row and an unread policy change what a reader sees
- `refusal-branch-with-no-arm` — the driver gains one refusal
- `two-answers-to-one-question` — the verdict is `prove.py`'s and the pick `measure.py`'s; the defaults stand twice

### Alternatives rejected

- Asking for the step at the start of the closing review and not when its round is recorded. The driver has no verb
  there, and a verb nobody must call holds nobody.
- Giving the unit its id only when something is kept. It would spare the retired unit. But the agent's session and its
  ledger row would then name no unit, and a run that stops in between would show nothing left to do.
- `git cherry-pick` in the clone. It needs a checkout for each commit and a clean-up after each conflict.
- A JSON record beside the page. The two would state one fact twice.

## 5. Production-readiness checklist

- security — the improver's code runs as the caller, in copies, as under `prove.py`. The clone has no remote. The record
  and the task hold local paths and no secret. The opt-in is read from bytes the run could not have written, or from the
  owner's quoted prompt.
- perf / scale — each round of a closing review pays one remote observation and one python start. A build that asked pays
  up to half an hour of measuring, 45 minutes of an agent and four hours of grading, plus the batches.
- error / empty / loading states — the early ends of §4 each leave a record; each refusal names `--drop`; stderr names
  the commit being graded.
- observability — the record holds each verdict with its reason, and the driver's refusal names the next command.
- risks — with the remote out of reach, a key cannot be read at the base and the round is let through with a line. A
  proof can miss a change of behaviour that no altered tree shows, which is why the step comes before the review.
- testing — the planted builds of AC1 to AC11, a scratch clone of this repository in AC2, AC3 and AC12.
- migration — both keys and the README key are new and have defaults. An install with no improve kit is unchanged.
- user docs — a section of `help/improve.md` with the rule for gates, the policy reference, the verbs guide, and a step
  in the runbook section.

## 6. Acceptance criteria

- **AC1** — When `run_step("owed")` runs, the answer is `not owed` and nothing more with no key, and with the key under
  `off`. It is `owed` with the key in an owner's `slug` README, with the key in a `prompt` README whose record quotes the
  ask, and with no key under `every`. It is `not owed` with a reason for the key in a `prompt` README with no such quote,
  in a `recipe` one, in a `slug` one on the anchor `local`, and for a value that is no date. A key in the working tree
  alone reads `not owed` when `--base` is given and exits 2 when it is not.
  Red when: the key is read from the working tree, or a self-written key counts.
- **AC2** — When `bash tools/unattended/unattended.sh --review` records a closing round in a scratch clone whose README
  has no key, its output, exit code and new run-state row equal those of the driver of this commit's parent, the
  timestamp aside. The same holds with `tools/improve/` moved away and the key present.
  Red when: the bare answer is printed, or a missing kit is reported.
- **AC3** — When the same command runs in a clone whose README at the base has the key and whose prompt record quotes the
  ask, it fails with check 37, names `improve.py open` and leaves the run-state file byte for byte. A round for another
  subject is recorded. After `improve.py settle <slug> --drop probe` the closing round is recorded.
  Red when: `check_improvement` is called after the budget's draw, or for every subject.
- **AC4** — When `run_step("open")` runs, the record reads `open` and holds the pick; the clone is at the head with no
  remote; the micro-spec and the task stand in the build's folder; and the output holds the `--rescope --act add` line
  with the next free id. `owed` then names `settle`. A second `open` changes no file and prints the same lines.
  Red when: the id comes from the count of units, or a second record is written.
- **AC5** — When `run_step("bare")` runs, over a range that changes a page alone, the record is settled with `the range
  changed no code file`, there is no clone and no unit, and `owed` answers `done`. After a merge of the default branch,
  the range of `run_step("merged")` leaves the merged files out.
  Red when: an empty pick opens a unit, or the pinned base is measured after a merge.
- **AC6** — When `render_task` renders an `aimed` and a `plain` result of one pick, both hold each new passage of §4's
  table and none of the old ones. The first holds the measurements. The second holds none and forbids taking any. The two
  are the same up to the insert.
  Red when: the old rule on gate files is still in the text.
- **AC7** — When `run_step("two")` runs with two proven ordinary commits, two proven gate commits and one unproven, the
  record keeps four and drops one with its reason and its counts. Two units exist. Each `--apply` followed by a commit
  adds one commit to the branch, the first with the ordinary files alone and the second with the gate files. Reverting
  the second leaves the tree of the first. `owed` reads `owed` until both units are CLOSED. The case `real` gives the
  same two commits with the shipped `measure_commit`.
  Red when: the batches are one commit, or a commit is graded against the one before it.
- **AC8** — When `run_step("two", gates="owner")` runs, the branch gains the ordinary commit alone, the patch file applies
  to it, and `BACKLOG.md` holds one ask that names the patch, also after a second `settle`. With gate commits alone the
  unit is retired.
  Red when: the gate batch gets a unit under `owner`, or a second run files a second ask.
- **AC9** — When `run_step` runs the cases `none`, `unproven`, `conflict`, `ninth`, `spent` and `failed-batch`, each
  record is settled, says what happened, and `settle` exits 0. In the first two, `owed` answers `done` once the unit
  reads WONTDO, which `settle` has written. `conflict` and `ninth` drop one commit each, `spent` those the budget did not
  reach, and `failed-batch` the ordinary batch while the gate one is kept.
  Red when: an empty clone is a refusal, or a dropped commit is missing from the record.
- **AC10** — When `settle` is stopped after its first verdict in `run_step("two")` and run again, the first commit is not
  graded a second time, and the record equals that of an unbroken run, times aside. `settle --drop` with the clone
  deleted, and with no record at all, leaves a settled record.
  Red when: the verdicts are written at the end alone, or `--drop` asks for the clone.
- **AC11** — When a file of the batch changes on the branch after `open`, or the index holds a change, `settle --apply`
  exits 2, names it and stages nothing.
  Red when: `git apply` alone decides.
- **AC12** — When `improve.py open` and `settle` run with a planted range and one planted commit in a scratch clone of
  this repository, `check-spec-tokens.py --run-checks` over the micro-spec and `writing_practice.py check pinned-facts`
  over the record and the task exit 0 after each of the two. `unattended.sh --check-specs` for the unit exits 0 after
  `open`.
  Red when: the Gates line leaves out a leg whose guard covers a file, or a figure has no mark.
  cost: one clone; `open --budget 0` starts no run, and the commit touches a file with no command.
- **AC13** — When `run_step` runs with one rule broken by a stand-in, the outcome its row names moves: `check_opt_in`
  that says yes, `build_planted_commit` that returns the commit as it was, `build_batch` that puts all commits in one
  batch, and `derive_range` that returns `--base`. The module's defaults equal those of `tools/policy/catalogue.toml`.
  Red when: a stand-in is replaced by the function it stands for.
- **AC14** — When `python tools/policy/policy.py get improve.close --rev HEAD` and the same for `improve.gates` run after
  the commit, they print `opt-in` and `auto`. `check_policy.py`, `presets.py check`, `check_layers.py`, `docs_leg.py`,
  `gen_map.py --check` and `gen_build_index.py --check` exit 0, and a README with `improve: yes` is refused by the last.
  `check-arms.py --report` lists no more driver sites than the ceiling allows.
  Red when: a key has no reader or no summary, or the usage row and its anchor differ.
  permission: a role that may not run these returns the need, and the main loop observes them at the close.
- **AC15** — When `gen_build_index.py --asks --build aHonedEdge --all` runs after the commit, one ask names dScopedBuild with the proof as a
  unit's acceptance, dTendedCadence with the readings and the ask filing, and dCalibratedLens with the ledger and the
  lens. `git diff --name-only` over the unit's commit lists no file of those three builds.
  Red when: a part has no build named beside it.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `recall floor` · `recall floor arms` · `improve selftest` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `branch-guard self-test` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `scratch-guard self-test` · `tier2-review self-test` · `policy fixtures` · `adopt instructions selftest` · `run-gates gov canary` · `measure-legs selftest` · `run-gates canary`

The close runs these. A held suite runs only on the owner's typed opt-in, so each arm is observed RED and then GREEN by a
direct call of `run_step`, and the driver's by the commands of AC2 and AC3. The budget row of `improve selftest` is
written again from direct calls of the new parts and says that it is an estimate.

New arm: tools/improve/selftest.py · covers AC1 AC4 AC5 AC6 AC7 AC8 AC9 AC10 AC11 AC13 · each planted build run again under the stand-in that breaks its rule · none
New arm: tools/unattended/unattended.test.sh · covers AC2 AC3 · the refusal taken out, and the bare answer printed · none

## 8. Open questions

- **F1 — What does a key do that the owner did not write, or that is no date?** Check 89 refuses the whole run for a
  self-written `spec-audit:`, at preflight, where the run can still delete the line. This key is read at the closing
  review, when the base can no longer change.
  - (a) It does not count. The command says why and the driver prints it at each closing round.
  - (b) It refuses the round. A run could then never close, which breaks the rule that an improvement never blocks a
    landing.
  - (c) A second refusal at preflight. It needs a driver site that the ceiling does not have.

  Recommendation: (a).
  RESOLVED (agent, 2026-12-27, delegated): (a).
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — What falls when a batch fails its second grading?** The brief says that it ends the step with a record.
  - (a) That batch alone. The other one is graded and lands if it is proven.
  - (b) The whole step. Proven gate changes would be lost because two ordinary ones do not go together.

  Either way the record says so and the build closes. In this repository most changes are gate changes, so (b) would cost
  the larger part.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-27, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — When does the closing review stop waiting?** The brief says when the record exists.
  - (a) When the record is settled and each unit it names is CLOSED or WONTDO. The one review then reads the improvements
    with the rest.
  - (b) When a record file exists. A record is there from `open` on, so a build could be reviewed first and improved
    after, with nobody reading the change.

  Recommendation: (a).
  RESOLVED (agent, 2026-12-27, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-27 · initial draft.
- rev-2 · 2026-12-27 · §3 §4 §7 · folds `2026-12-27-build-TOOL-aHonedEdge-3-deviation-8`,
  `2026-12-27-build-TOOL-aHonedEdge-3-deviation-9`, `2026-12-27-build-TOOL-aHonedEdge-3-deviation-10` and
  `2026-12-27-build-TOOL-aHonedEdge-3-deviation-11`; the §3 edge to `TOOL-aHonedEdge-4` names all
  that unit consumes. The leg line of §7 also names the four legs whose guards the added files trip.
  `resolve_driver` came with the red fix for the leg `install-prefix (shipped surface)`, and §4 names
  `memory/project/shell-role.txt`.

## 10. Reuse audit

The seams are cited by the scout record
`memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md`. This unit extends
`tools/unattended/unattended.sh#verb_review` and `tools/unattended/unattended.sh#resolve_position_engine`, reads the keys
as `tools/loop/claim.py#read_claim_policy` does, and files its ask through `tools/memory-tree/gov_record.py`. The
verdicts, benches and picks are `prove.py`'s and `measure.py`'s, imported.

The scout left open whether the layer leg admits the driver's edge to this kit. `tools/playbook/check_layers.py`, read
here, allows an edge from a core kit where an `optional` row of its descriptor names the file, and §4 adds one.

Read by probe on 2026-12-27, in a scratch repository with git 2.56: `git merge-tree --write-tree --merge-base` planted a
second commit on the start with exit 0, and gave exit 1 for one that changed a line the first had changed. So a commit
that does not stand alone is told apart with no checkout.

The recall query found the precedent for the two keys together: `memory/builds/dDeclaredLoop/spec/2026-10-24-spec-TOOL-dDeclaredLoop-19.md`
has the policy decide first and the README key only under `opt-in`, as §4 does here.

Recall terms used: opt-in closing review owed refuse README key BASE policy key patch.ratify batch rescope micro-spec
scratch clone.
