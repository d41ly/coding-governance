# TOOL-aNarrowedTick-1 — the node tick takes a build to serve, and `run.py` passes the one it was given

**Status:** CLOSED · rev-3 · 2026-12-23 · node a · Tier-2 · base 2199c446a025 · streams tooling · order 1 · closes TOOL-aCountedHours-28

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aNarrowedTick-1-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aNarrowedTick-1-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aNarrowedTick-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aNarrowedTick-1-agent-ledger.md) | log | TOOL-aNarrowedTick-2 |
| [2026-12-23-build-TOOL-aNarrowedTick-1-deviation-1.md](../build/2026-12-23-build-TOOL-aNarrowedTick-1-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-aNarrowedTick-1-deviation-2.md](../build/2026-12-23-build-TOOL-aNarrowedTick-1-deviation-2.md) | deviation | — |
| [2026-12-23-build-TOOL-aNarrowedTick-1-widen-1.md](../build/2026-12-23-build-TOOL-aNarrowedTick-1-widen-1.md) | widen | — |
| [2026-12-23-build-TOOL-aNarrowedTick-1-widen-2.md](../build/2026-12-23-build-TOOL-aNarrowedTick-1-widen-2.md) | widen | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-1-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-1-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-1-4-builder.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-1-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-1-6-builder.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-6-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-1-7-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-7-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-1-8-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-8-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aNarrowedTick-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-brief.md) | research | TOOL-aNarrowedTick-2 |
| [2026-12-23-prompt-TOOL-aNarrowedTick-1-fold.md](../prompts/2026-12-23-prompt-TOOL-aNarrowedTick-1-fold.md) | research | — |
| [2026-12-23-review-TOOL-aNarrowedTick-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-aNarrowedTick-1-closing-diff-round1.md) | diff-review | TOOL-aNarrowedTick-2 |
| [2026-12-24-review-TOOL-aNarrowedTick-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-aNarrowedTick-1-closing-diff-round2.md) | diff-review | TOOL-aNarrowedTick-2 |

<!-- /gen:spec-records -->

## 1. Goal

`run.py <slug>` starts one build by running the whole node tick, which walks every worktree and starts a supervisor
for every live build lease of the node. This unit gives the tick a `--build <slug>` argument that serves that one
lease and nothing else, and makes `run.py` pass it. Starting a build then cannot put a second driver over a build
another session is building.

## 2. Scope (IN)

- **S1** — `resume-tick.sh --build <slug>` runs `run_supervisors` alone, for that slug's lease alone, and exits 0. It
  composes with `--dry-run` and `--repo`. Observed by AC2.
- **S2** — Without `--build` the tick runs every step it ran before, over every lease. Observed by AC3.
- **S3** — An absent, empty or non-slug value of `--build` is refused with exit 2 and starts nothing. Observed by AC4.
- **S4** — Where no live or held build lease of this node matches the slug, the tick prints one line that says nothing
  was started and why. Observed by AC4.
- **S5** — `run.py <slug>` runs the tick with `--build <slug>`. Observed by AC1 and AC7.
- **S6** — `run.py` prints every line of that tick that explains why no supervisor started, a refusal and a timeout
  included. Observed by AC5.
- **S7** — The help page, the kit's README, the tick's usage line and the docstring of `run.py` say what now runs.
  Observed by AC6.

## 3. Non-goals (OUT)

- A faster whole tick. `TOOL-dWellOiledMachine-1020` holds that ask.
- Which leases the scheduled tick serves, and how it resumes a stalled run.
- `TICK_BOUND` in `run.py`. It stays as it is. It bounds this one call and the fixture, never the scheduled tick.
- The hosted path of `run.py`, which runs no tick.
- The last lines and the exit code of `run.py` when the tick started nothing. The line `run — <slug> · supervisor ·
  epoch <n>` says who drives, and the reason stands above it, as it does today for `not started: run.host ...`.
- The report of a run stopped by its login, which is `TOOL-aNarrowedTick-2`. It belongs to the whole tick.
- The forwarder `tools/unattended/resume-tick.sh`. Its last line passes every argument on, so it needs no change. The
  usage comment in its header will not name `--build`, and that file is outside the paths this build may edit.

### Edges

- **hands-off** `TOOL-aNarrowedTick-2` — the report of a run stopped by its login, which the `--build` early exit must skip

## 4. Design

### Current code

| Fact | Where |
|---|---|
| `run_tick(here, repo)` runs the tick with `--repo` alone. Its one caller is `run_build` | `tools/runtime/run.py#run_tick` |
| `run_build` prints a tick line that opens `supervisor — <slug> ·`, or holds both `resume-tick:` and `supervisor` | `tools/runtime/run.py#run_build` |
| The tick ends with eight step calls, `run_supervisors` the fourth, then `exit 0` | `tools/runtime/resume-tick.sh` |
| `run_supervisors` reads `--claims` once, then decides one row at a time | `tools/runtime/resume-tick.sh#run_supervisors` |
| An unread fleet tag prints a `not started` line for the row and goes on | `tools/runtime/resume-tick.sh#run_supervisors` |
| `run.py` finds the tick through the unattended kit, so it runs the forwarder | `tools/unattended/resume-tick.sh` |
| `run.py` admits a slug by `SLUG_RE` | `tools/runtime/run.py#SLUG_RE` |

### The tick

The argument loop gains one arm beside `--dry-run`. The value goes to a global, `ONLY_BUILD`, set empty on the line
that sets `ROOT` and `DRY_RUN`, so an exported variable of that name counts for nothing.

```bash
--build) [[ ${2:-} =~ ^[A-Za-z0-9][A-Za-z0-9_.-]*$ ]] \
  || { echo "resume-tick: REFUSED — --build takes a build slug, not '${2:-}'" >&2; exit 2; }
  ONLY_BUILD="$2"; shift 2 ;;
```

The pattern is the one `SLUG_RE` holds. It admits no leading dash, so `--build --dry-run` is refused and never read as
a build. The refusal of an unknown argument and the usage line in the header both name `[--build <slug>]`.

Above the eight step calls stands one line:

```bash
if [ -n "$ONLY_BUILD" ]; then run_supervisors; exit 0; fi
```

`run_supervisors` changes in four places.

1. Where `ONLY_BUILD` is set, it asks the driver for `--lease status build <slug>` once, in place of `--claims`. It
   takes the fleet tag, the status and the epoch from that one row. With no `--build` it reads `--claims`, as before.
2. Right after the test that skips a row whose name is no build, it skips a row whose name is not `ONLY_BUILD`, where
   that is set. Nothing of another build is read: no status, fleet tag, marker, pid file or claim.
3. A local, `seen`, is set where the row passes the fleet test, and where the fleet tag is unread. The second place
   keeps the tick from printing two reasons for one build.
4. After the loop, where `ONLY_BUILD` is set and `seen` is empty, it prints this line on standard output:

```text
supervisor — <slug> · not started: this node holds no live or held build lease of it
```

`run_supervisor_start` takes that epoch as its fourth argument, and under `--build` it makes no second lease read. With
no `--build` it still reads the lease for its epoch, so both reads of the scheduled tick stay. The second read guards
nothing: a lease that moves after the first one has a higher epoch, on which the supervisor's first beat ends it
through `run_fence` of `tools/runtime/supervise.py`.

The early returns of `run_supervisors` stay. Each names its cause on standard error as `resume-tick: supervisor — not
checked · ...`. An unanswered read is one of them, and its line names the call that did not answer:
`--lease status build <slug>` under `--build`, and `--claims` without it. So the new line never claims an absent lease
where the read did not answer.

The `.starting` claim still stands between two ticks, so a scheduled tick that runs beside this one cannot start a
second supervisor. The restart cap, `run.host` and the reconcile stay inside `run_supervisor_start`.

The new comment is a short block of its own above the step calls. The long block above `run_supervisors` stays true of
the scheduled tick.

### `run.py`

- `run_tick(here, repo, slug)` adds `--build` and the slug to the argument list.
- The filter in `run_build` prints a line that opens `supervisor — <slug> ·` or `resume-tick:`. Today it hides
  `resume-tick: REFUSED — ...` and its own `resume-tick: not run · TimeoutExpired`, and then says `supervisor` over a
  build nobody drives. A tick with `--build` prints no decision line about another run, so the wider test names none.
- The docstring's THE VERB paragraph says that the tick runs with `--build <slug>` and serves that lease alone.

`Fixture.run_tick` in `tools/runtime/supervise.py` is the fixture's ordinary tick and is not touched.

### What a start no longer does

`run.py` used to run the worktree walk, the owner items, the waits, the cadence items, the mirror, the pick and the
journal prune once, as a side effect. They are the scheduled tick's work. A node with no registered tick loses nothing
by it, since `check_run_host` starts no supervisor there.

### The fixture

`run.py --fixture` gains two plants, each over its own scratch install. A second lease is one more row in the
fixture's `claims.tsv` and one more in its `lease.tsv`, both appended after `set_acquire`, which writes the two files
anew. The fixture's driver answers `--lease status` for the slug it is given.

- `one-build`: first the refused values, the slug with no lease and the dry run, then `run.py fx`, then the same verb
  in an install whose `.unattended.conf` is gone.
- `whole-tick`: one `fx.run_tick()` over the two leases of a fresh install.

`Fixture.remove` of `supervise.py` ends the supervisor of `fx` alone. The fixture class of `run.py` ends the second
build's supervisor first, so a plant run over a staged break leaves no process behind.

### Inventory

| Name | Where | Graded by |
|---|---|---|
| `--build` | `tools/runtime/resume-tick.sh` | the tick's argument loop |
| `ONLY_BUILD`, and the local `seen` | `tools/runtime/resume-tick.sh` | variables, which the lexicon leg does not grade |
| `FX_OTHER`, the second build `gx` | `tools/runtime/run.py` | a constant |
| `START_BOUND`, the 60 seconds (PINNED 2026-12-23) of AC1 | `tools/runtime/run.py` | a constant |
| `Fixture.add_other_lease`, `Fixture.run_build_tick`, `Fixture.read_build_files`, `Fixture.remove` | `tools/runtime/run.py` | `lexicon naming predicates` |
| `run_plant_one_build`, `run_plant_whole_tick` | `tools/runtime/run.py` | `lexicon naming predicates` |

### Rollout

Live at the merge, with no switch. The scheduled tick passes no `--build`, so nothing changes for it. Reverting the
commit restores the old start.

### Files touched (estimate)

- `tools/runtime/resume-tick.sh`
- `tools/runtime/run.py`
- `tools/runtime/README.md`
- `help/runtime.md`
- `memory/project/shell-role.txt`
- `memory/map/generated/symbols.json`

The last two are companions. `tools/runtime/resume-tick.sh` grows past its row in `memory/project/shell-role.txt`, so
the unit writes a widen record. The page mark of `run.py` in `help/runtime.md` keeps its fingerprint, since the
script's own flags do not change.

### Alternatives rejected

- **`run.py` starts the supervisor itself.** The claim, the restart cap, `run.host` and the reconcile would then have
  a second home, in Python.
- **The filter in `run.py` alone.** It already hides the other builds' lines, and their supervisors start all the same.
- **The slug in an environment variable.** A value left exported would narrow the scheduled tick in silence.

## 5. Production-readiness checklist

- security — The slug is checked once, where the tick reads it. It names files under the git common dir, so the
  pattern admits no slash and no leading dot. A bad value refuses and never widens to every build.
- perf / scale — One `--lease status` read and one row. The cost no longer grows with the node's worktrees.
- error / empty / loading states — No matching lease, an unread fleet tag and an unanswered lease read each print
  their own line.
- observability — `run.py` prints every reason the tick gives for starting nothing.
- risks — A caller who relied on `run.py` to run the other steps. The search of section 10 found none.
- testing — Two plants in the fixture of `run.py`, and a dry run on this node.
- migration — N/A: no stored shape changes.
- user docs — `help/runtime.md`, in the section on starting a build and the section on the supervisor.

## 6. Acceptance criteria

Every plant runs over a scratch install under the temp folder. "The other build" is `gx`, a second live lease of the
same node. A break is staged in the scratch copy of the kit, or in the worktree and put back. A prototype of the tick's
half ran in such an install on 2026-12-23. It gave the output AC2 and AC4 name, and no `gx.` file after `--build fx`.

- **AC1** — When `python tools/runtime/run.py --fixture --plant one-build` runs `run.py fx` over the two leases, the
  output holds `supervisor — fx · started`, the folder of `fx.pid` holds no file whose name opens `gx.`, no printed line
  holds `gx` as a whole word, and the call ends inside 60 seconds (PINNED 2026-12-23, the ask's bound). A temp folder's
  random name may hold the two letters, which is why the word is matched whole.
  Red when: `run_tick` in `run.py` leaves `--build` out, and `gx.pid`, `gx.starts` and `gx.log` appear.
  figure: today's `run.py fx`, with `fx` already live, took 30.5 s in that install (PINNED 2026-12-23). So the clock
  alone does not see the break. The files do.
- **AC2** — When that plant runs the tick with `--build fx`, once with `--dry-run` and once without, every line on
  standard output opens `supervisor — fx ·`. The dry run says `would start` and leaves no file that opens `fx.`.
  Red when: the early exit above the step calls is taken out, and the dry run prints lines that open `owner items —`,
  `cadence —` and `journal —`.
- **AC3** — When `python tools/runtime/run.py --fixture --plant whole-tick` runs `fx.run_tick()` over the two leases,
  the output holds `supervisor — fx · started`, `supervisor — gx · started` and a line that opens `cadence —`.
  Red when: the skip in `run_supervisors` does not ask whether `ONLY_BUILD` is set, and neither build is started.
- **AC4** — When the `one-build` plant runs the tick with an empty `--build`, with `--build` as its last word, and with
  `--build --dry-run`, each exits 2, names `--build` on standard error and prints nothing on standard output. With a slug
  no lease names it exits 0 and prints the one line of section 4, and `gx` has no file.
  Red when: the pattern is replaced by a test that a second word exists, and the empty value runs the whole tick; or the
  line after the loop is taken out, and the unknown slug prints nothing.
- **AC5** — When that plant runs `run.py fx` in an install with no `.unattended.conf`, the output holds
  `resume-tick: REFUSED`.
  Red when: the filter in `run_build` still asks for the word `supervisor` in a `resume-tick:` line.
- **AC6** — When `grep -c -e "--build <slug>"` runs over `help/runtime.md`, `tools/runtime/README.md`,
  `tools/runtime/resume-tick.sh` and `tools/runtime/run.py`, each count is above zero, and
  `grep -n "it runs the node tick once" help/runtime.md` prints nothing.
  Red when: a page still says that a start runs the whole tick.
- **AC7** — When `bash tools/unattended/resume-tick.sh --repo . --dry-run --build <slug>` runs on this node, it ends
  inside 60 seconds (PINNED 2026-12-23), prints lines about that slug alone and starts nothing.
  Red when: the forwarder loses the argument, or a step that walks the worktrees runs.
  cost: `--claims` alone took 16 s here (PINNED 2026-12-23).
  permission: the driver runs it. The whole verb is not timed on this node, because it would start a real build. What
  the verb adds to the tick, the lease call and the last `next —` line, is timed in the scratch install only.

## 7. Gates

The pass legs run after the unit, and the bar once at the end of the build. The held suite
`tools/runtime/resume-tick.test.sh` has the changed file as its subject and is owed. It names no supervisor and no
`--build`. The two plants run in the held leg `runtime selftest`, which runs the fixture of each module.

`memory hygiene` · `lexicon naming predicates` · `docs` · `runtime next tails` · `python resolver (behaviour + inline parity + idiom ban)` · `recall floor` · `recall floor arms` · `runtime selftest`

New arm: tools/runtime/run.py · covers AC1 AC2 AC4 AC5 · the `one-build` plant; staged by `run_tick` without `--build`, by the early exit taken out, by a value test that admits an empty word, by the line after the loop taken out, and by the old line filter · none
New arm: tools/runtime/run.py · covers AC3 · the `whole-tick` plant; staged by the row skip made unconditional · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aNarrowedTick-1-brief`.
- rev-2 · 2026-12-23 · §3 · the edge to `TOOL-aNarrowedTick-2`, whose spec declares it from its side.
- rev-3 · 2026-12-23 · §4 The tick, The fixture, Inventory, §5 · folds
  `2026-12-23-build-TOOL-aNarrowedTick-1-deviation-1`: the inventory names `Fixture.read_build_files` and `START_BOUND`;
  and `2026-12-23-build-TOOL-aNarrowedTick-1-deviation-2`: under `--build` the tick reads the one lease once, for its
  epoch too, and the two lines of §5 that named the `--claims` read follow it.

## 10. Reuse audit

The seam is `run_supervisors` in `tools/runtime/resume-tick.sh`, which already decides one lease at a time, and
`run_tick` in `tools/runtime/run.py`, its one caller from a start. No existing seam fits the choice of one build: the
tick took `--repo` and `--dry-run` alone. No reuse scout ran for this unit, so the evidence is a direct search. `git grep`
for `run_tick`, `run_supervisors` and `runtime/run.py` over the tracked tree at the base finds `run_build` as the one
caller, and the `build` and `unattended` Skills and `help/runtime.md` as the texts that name the verb. None of them
relies on the tick's other steps.

`gotchas.py --for-paths` over the touched files selects three classes that bear on this unit.
`vacuous-any-over-an-empty-input` is answered by S3 and S4. `fixture-passes-by-finding-nothing` is answered by the
second lease and by AC3, which shows that the same lease does start. `two-answers-to-one-question` is answered by
leaving the start in one function.

`TOOL-dWellOiledMachine-25` made `run.py` run the tick, and `TOOL-dWellOiledMachine-78` owns the one start per build.
The recall query returned no rows on 2026-12-23. It refused, because the index of this worktree names a prompt file that
is not on disk. These are the terms it was given, to run again.

Recall terms used: run_supervisors run_tick resume-tick supervisor lease run.py node-tick starting-claim two-drivers build-lease dry-run cadence
