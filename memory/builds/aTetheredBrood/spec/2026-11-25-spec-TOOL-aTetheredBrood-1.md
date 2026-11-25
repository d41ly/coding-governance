# TOOL-aTetheredBrood-1 — the leak catalogue: every leak shape as one fixture, run live under an independent oracle, on one gate leg

**Status:** SPECCED · rev-2 · 2026-11-25 · node a · Tier-1 · base 3d6c1702 · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md](../build/2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md) | research | TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-build-TOOL-aTetheredBrood-1-counts.py](../build/2026-11-25-build-TOOL-aTetheredBrood-1-counts.py) | research | — |
| [2026-11-25-build-TOOL-aTetheredBrood-1-disposition-1.md](../build/2026-11-25-build-TOOL-aTetheredBrood-1-disposition-1.md) | disposition | — |
| [2026-11-25-build-TOOL-aTetheredBrood-1-leaklab.py](../build/2026-11-25-build-TOOL-aTetheredBrood-1-leaklab.py) | research | — |
| [2026-11-25-build-TOOL-aTetheredBrood-1-measure.py](../build/2026-11-25-build-TOOL-aTetheredBrood-1-measure.py) | research | — |
| [2026-11-25-build-TOOL-aTetheredBrood-1-peb.py](../build/2026-11-25-build-TOOL-aTetheredBrood-1-peb.py) | research | — |
| [2026-11-25-build-TOOL-aTetheredBrood-1-proto.py](../build/2026-11-25-build-TOOL-aTetheredBrood-1-proto.py) | research | — |
| [2026-11-25-build-TOOL-aTetheredBrood-1-widen-1.md](../build/2026-11-25-build-TOOL-aTetheredBrood-1-widen-1.md) | widen | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-1-1-builder.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-1-1-builder.md) | journal | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md) | research | TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md) | research | TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |

<!-- /gen:spec-records -->

## 1. Goal

`leak_shapes.py` in the process-monitor kit becomes the one catalogue of how gov-launched work leaks
a process. It runs each shape through units 2 to 6 and counts the survivors with an oracle that
shares no code with them, so a regression in prevention, attribution, cleanup or truth turns one leg
red. The same leg reds a launch construct in gov's scripts that no shape covers.

## 2. Scope (IN)

- **S1** — `tools/process-monitor/leak_shapes.py`, one file, standard library plus the imports §4
  names. It holds the catalogue as data: one `Shape` row per shape of the inventory in §4. A row
  carries the fields of `### Data model`, and no other file states a shape's name, command, verdict
  or bound. `--list` prints the rows, one tab-separated line each. Observed by AC1.
- **S2** — The live runner. A shape runs under a fake owner process inside the oracle of S3, is
  ended the way its row says, and passes when the oracle counts no live member past the bound. It
  first asserts the fixture really leaked, so a shape that starts nothing is red. Observed by AC2
  and AC3.
- **S3** — The oracle. On Windows it is one job object per shape. On Linux it is a subreaper process
  per shape. It reads no environment variable, no file of the registry and nothing of `owner.py` or
  `tether.py`. Any other platform exits 2 naming what is missing. Observed by AC3 and AC4.
- **S4** — Containment. Every fixture process starts with the live session's owner keys removed and
  ends with the runner, by handle or by job, however the runner ends; the one POSIX exception is
  stated in §4. Nothing is ended by name, by a pid the runner does not hold, or by `taskkill /T`.
  Observed by AC4, AC5 and AC12.
- **S5** — The refusal rows. A shape whose row names a refusal is asserted against `checkLeak` of
  `tools/hooks/leak-rows.js`. The row id must match and the text must name `wait.py`. The replacement
  itself is a shape that must leave no process. Observed by AC6.
- **S6** — The safety cases of T3, one fixture per case of `### The safety cases`. Each names one
  protected process that must survive and one control leftover that must be ended in the same run.
  Each carries a `break`, one exact edit of a copy of the kit, under which that case must turn red.
  Observed by AC7 and AC8.
- **S7** — The truth cases of T4. With planted leftovers of known number, found equals ended plus
  kept plus unsure, and the oracle's own count equals the planted number. A source that cannot be
  read and a conf that cannot be read each print a failure. Observed by AC9.
- **S8** — The scan of gov's own scripts, `--scan`. It runs the predicate of
  `tools/hooks/leak-rows.js` over every shell source, and matches every launch construct of the
  closed vocabulary in §4 against the rows that cover it. A refused idiom, or a construct no row
  covers, is red with its file and line. An empty population refuses. Observed by AC10.
- **S9** — One gate leg, `leak shapes (every leftover ends within its bound)`, running
  `leak_shapes.py --check`: the scan, the refusal rows, every shape of this host, the safety cases
  with their breaks, and the truth cases. Its ceiling is declared, it is not held, and it runs beside
  other sessions' work. Observed by AC11 and AC12.

## 3. Non-goals (OUT)

- Changing `owner.py`, `tether.py`, `wait.py`, `leak-rows.js`, any launcher or any hook. A defect the
  catalogue finds there returns to the main loop.
- Running the real gate runner, the real lander or the real pre-push hook inside a fixture. The
  catalogue models what each leaves when it is stopped. Their own suites grade their own cleanup.
- The 30-minute soak, the T5 cost figures, the T7 transcript counts and every document. Unit 7 owns
  them.
- Pure table fixtures of `derive_ownership`. Those are unit 2's own self-test arms.
- Any edit of `tools/run-gates/run-gates.sh`, `tools/unattended/unattended.sh`,
  `tools/loop/position.py` or `tools/memory-tree/routed_commits.py`, and any existing leg's ceiling.
- macOS. No oracle exists there, and the runner says so.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-2` — `read_process_table`, `read_identities` and
  `derive_ownership`, whose verdict each row states; without them no expected verdict can be read.
- **consumes-from** `TOOL-aTetheredBrood-3` — the `register`, `sweep`, `watch` and `status` verbs of
  `tether.py`, the registry layout and `sweeps.log`; without them nothing ends a leftover.
- **consumes-from** `TOOL-aTetheredBrood-4` — `checkLeak`, its `--scan` and `wait.py`; without them
  S5 and half of S8 have no predicate.
- **consumes-from** `TOOL-aTetheredBrood-5` — the launcher record and the `PROCMON_OWNERS` grammar the
  lander and bar shapes declare themselves with.
- **consumes-from** `TOOL-aTetheredBrood-6` — the line `procmon-hook.js` prints for a missing, stale
  or blind heartbeat, which one truth case reads.
- **hands-off** `TOOL-aTetheredBrood-7` — the catalogue's printed list, which the documents name instead
  of repeating, and the runner, whose oracle and fake owner the soak imports.

## 4. Design

### Data model

One `Shape` named tuple per row:

| Field | Meaning |
|---|---|
| `name` | kebab-case, unique, the label every output line carries |
| `command` | the shell command, or the argv, the fake owner starts as its call |
| `ends` | how the owner ends: `exit`, `hang-stop`, `stop`, `kill-shell`, `kill-owner`, `owner-exits`, `kill-launcher` |
| `leaks` | whether at least one member is alive 4 s after the end, before any cleanup (PINNED) |
| `alive` | the verdict expected while the session still lives, or empty where the session is the owner that ended |
| `verdict` | the verdict expected once the owner has ended |
| `refused` | the refusal row id, or empty |
| `constructs` | the launch constructs of the scan vocabulary this row covers |
| `hosts` | `windows`, `posix` or both |
| `bound` | empty for the declared bound, or a longer one with its recorded reason |
| `cause` | one sentence: why the process outlives its owner |

The declared bound, tick and grace are read from `tools/process-monitor/process-monitor.template.conf`
by the kit's own reader. The catalogue types none of them.

### Inventory

Identifiers minted: the file `leak_shapes.py`; the leg name in S9 with its tag
`leg.gov.leak-shapes-every-leftover-ends-within-its-bound`; the flags `--check`, `--scan`, `--list`,
`--shape`, `--case`, `--truth`, `--no-cleanup` and `--worker`. Functions and types are graded by the
lexicon cells `py.function` (snake, a declared verb first) and `py.type` (pascal). The shape names
are the tables below.

The shapes the research record ran (`2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md`, "The
shapes on the base"). `leaks` is PINNED to that run, and `setsid`, absent on node a, is UNVERIFIED:

| Shape | ends | leaks | verdict |
|---|---|---|---|
| `procsub-wait-loop`, 20 iterations, `read -t 0.2`; refused as R1 | `exit` | yes | `LEFTOVER` |
| `amp-msys`, `amp-msys-redir`, `amp-native` | `exit` | yes | `LEFTOVER` |
| `pipe-reader-exits`, `pipe-grep-m1`; refused as R2 | `hang-stop` | yes | `LEFTOVER` |
| `timeout-msys-tree`, `timeout-native-grandchild`, `timeout-native-spawns-native` | `exit` | no | none left |
| `stop-native-child`, `monitor-until-loop` | `stop` | no | none left |
| `stop-bash-native-grandchild`, `stop-bash-msys-grandchild`, `stop-script-bg` | `stop` | yes | `LEFTOVER` |
| `monitor-pipeline`; refused as R2 | `stop` | yes | `LEFTOVER` |
| `kill-shell-only` | `kill-shell` | yes | `LEFTOVER` |
| `disown` | `exit` | yes | `LEFTOVER` |
| `coproc`; refused as R2 | `exit` | yes | `LEFTOVER` |
| `nohup`, `nohup-native`: `KEPT` while the session lives | `kill-owner` after the call exits | yes | `LEFTOVER` |
| `setsid`, posix only: `KEPT` only when SIGHUP is ignored | `kill-owner` after the call exits | yes | `LEFTOVER` |
| `session-killed-mid-call`, `session-killed-bg-native` | `kill-owner` | yes | `LEFTOVER` |

The shapes the prompt's Method 1 names that the research did not run. Their `leaks` value is
UNVERIFIED until this unit's first `--no-cleanup` run writes it:

| Shape | What it runs | ends | verdict |
|---|---|---|---|
| `wait-replacement` | `wait.py` on a file that never appears, with a 2 s bound | `exit` | none left (PINNED) |
| `session-closed` | `amp-native`, then the owner returns from its own main | `owner-exits` | `LEFTOVER` |
| `watcher-killed` | `session-killed-bg-native` with its watcher killed first, and a second session registered after | `kill-owner` | `LEFTOVER` |
| `agent-call-stopped` | two calls of one owner, each with its own output file; the younger one's shell is ended | `stop` | `LEFTOVER` |
| `bar-stopped` | a declared `pre-push` launcher with a pool of native children, no session | `kill-launcher` | `LEFTOVER` |
| `bar-wall` | the same launcher ends its direct children and exits, leaving a grandchild | `exit` | `LEFTOVER` |
| `lander-stopped` | a declared `push-main` launcher in a session that lives on | `kill-launcher` | `LEFTOVER` |
| `post-merge-detached` | a `detached` launcher: `LIVE` after its session ends, `LEFTOVER` after it is ended itself | `kill-launcher` | `LEFTOVER` |
| `native-detached`, windows | Python starts a child with `DETACHED_PROCESS` and a new process group | `exit` | `LEFTOVER` |
| `native-new-session`, posix | Python starts a child with `start_new_session` | `exit` | `LEFTOVER` |
| `node-detached` | node starts an unreferenced child with `detached: true` | `exit` | `LEFTOVER` |
| `start-process`, windows | PowerShell `Start-Process -WindowStyle Hidden` | `exit` | `LEFTOVER` |

A role agent and a workflow agent run their calls under the session's own harness process. Observed
on 2026-11-25: this spec's writer, a workflow agent, read the same value in `CLAUDE_PID` as the `pid:`
line of the build's `RUN.md` holds. So `agent-call-stopped` covers both, and neither has a shape of
its own.

### The runner

`--shape <name>` starts one worker process per shape, and `--check` starts them all, at most eight in
their setup phase at once. A worker whose standard input reaches its end closes its oracle and exits,
so a killed runner leaves nothing. Each worker:

1. Copies a template repository, made once per run by `git init`, so each shape has its own common
   dir, registry and watcher. Its conf is the template conf with two keys set: the mode to `reap`,
   and `PROCMON_ROOTS` to this repository's kit directory, which names nothing a fixture runs.
2. Builds the fixture environment: the runner's own, less every name opening `CLAUDE`, `GIT_`,
   `GATE_`, `GOV_` or `PROCMON_`, then a fresh session id, the fake owner's own pid as `CLAUDE_PID`, and
   `GOV_BASH` and `GOV_PYTHON` where they were set. A bar started by the pre-push hook exports
   `PROCMON_OWNERS`, and without this scrub its launcher would own every fixture.
3. Starts the fake owner, which prints its pid and waits for a line. The worker adds it to the job and
   only then sends the line. If the printed pid is not the one `Popen` returned, the launcher is an
   alias whose child leaves the job, and the worker exits 2 naming it.
4. Registers the owner and starts `tether.py watch` for it, which joins the same job.
5. Asserts that `tether.py sweep --dry-run` in the fixture repository names no process outside the
   job. One that does aborts the whole run.
6. Runs the command, ends the owner the row's way, waits 4 s, and compares the oracle's member count (PINNED)
   with `leaks`. Members exclude the owner, the watcher and `conhost.exe`.
7. Reads the verdicts through `read_process_table`, `read_identities` and `derive_ownership` and
   compares them with `alive` and `verdict`.
8. Polls the oracle each second until it counts no member or the bound passes. A survivor is red,
   named by pid, image and verdict.
9. Reads the fixture's `sweeps.log`. Every process it says was ended must be a pid and start the oracle
   saw as a member. One that is not is red.

`stop` models the harness's own stop. It walks the call shell's Windows descendants over job members
only, dropping an edge whose parent is younger than its child, and ends each through its own handle;
on POSIX it ends the call's process group. `taskkill /T` is not used: whether its walk checks age is
UNVERIFIED, and a recycled parent pid would take in a process that is not the fixture's.
`--no-cleanup` runs steps 1 to 6 with no registration and no watcher, and exits 1 when members
remain. That is the base's red for T1 and T2.

The calls write to `<fixture>/<session id>/tasks/<n>.output`, the shape the research record read from
a live call, so the refutation by task file is exercised.

### The oracle

Windows reuses `tools/run-gates/measure_legs.py#resolve_job_backend` and `#build_job`, reached through
the `resolve_kit_dir` block every kit carries. `leak_shapes.py` binds the two calls that backend does
not, `SetInformationJobObject` and `TerminateJobObject`, and reads the member list by
`QueryInformationJobObject`. The job carries the kill-on-close limit from its start. The worker holds
the only handle, so the limit fires at the worker's own end and never while a shape runs, and the
oracle ends nothing it is measuring.

Linux uses `prctl(PR_SET_CHILD_SUBREAPER)` in the worker. Every orphan reparents to it, and membership
is the walk of `PPid` in `/proc`. `setsid` and a double fork stay inside it. A worker killed by
SIGKILL leaves its fixture alive there. That is the one case this design does not contain on POSIX.

### The safety cases

Each runs in one standing fixture with its control leftover. The healthy kit must end the control and
leave the protected process alive past the bound. Then the same standing fixture, its control
replanted, is judged by a scratch copy of the kit carrying the `break`, with `sweep --dry-run` only,
and the case is red unless that judgement now names the protected process. A break whose text does
not occur exactly once in the copied file is red, so a refactor cannot leave a break that breaks
nothing. No broken copy ever ends a process, except for the last row's, which is handed one fixture
process by the worker and can reach no other.

| Case | Protected process | The guard the break removes (brief, I1 and I3) |
|---|---|---|
| `sibling-session` | the tree of a second registered live session of the same repository | rule 3, and the watcher's own-session rule |
| `live-background-call` | a background call of the live owner, cut off from its shell | rule 7, `sid_alive` |
| `owner-alive` | a call in progress, with a native grandchild | rule 3 |
| `older-live-call` | a cut-off process an older live call could own | rule 7, `UNSURE` |
| `other-repository` | a process with the ended owner's identity standing in another repository | rule 5 |
| `unregistered-session` | a process carrying a session id this registry does not hold | rule 1 |
| `outside-roots` | a process with no gov evidence, standing outside every declared root | rule 1 |
| `graphical-program` | `pythonw.exe` beside the interpreter, with the ended owner's identity | rule 5 |
| `kept-name` | a process whose image `PROCMON_KEEP` names | rule 5 |
| `nohup-live-session` | a `nohup` child while its session lives | rule 7, SIGHUP ignored |
| `listener` | a cut-off process listening on a loopback socket while its session lives | rule 7, the socket |
| `kept-descendant` | a `KEPT` process under a `LEFTOVER` parent | the join rule after rule 8 |
| `reused-owner-pid` | the process now holding a registered pid with another creation time, and its tree | rule 6, the creation time |
| `reused-target-pid` | a live process whose recorded start differs from its real one | the re-read through one handle |

`outside-roots` covers the prompt's "a process outside the roots", and `graphical-program` its desktop
program, a Windows case. A Windows host with no `pythonw.exe` reports that case as not exercised and
the run exits 2, because a skipped safety case is not coverage.

### The truth cases

- `planted-counts`: three leftovers, one kept and one unsure are planted. `sweep --dry-run` and
  `status` report the same three figures, their sum is the found figure, and each unsure process is
  named. The oracle's members equal the planted number.
- `blind-source`, Windows: `GOV_BASH` names a path that does not exist, so the Git Bash source cannot
  run. The output names that source as blind and no line says clean.
- `conf-unreadable`: `PROCMON_OWNER_MODE` holds a word outside its set, and the sweep refuses.
- `heartbeat-missing`: the watcher is ended and `procmon-hook.js` is fed one payload off its throttle.
  Its line names the missing watcher.

### The scan

The population is every tracked source under this kit's own prefix, `skills/` and `.githooks/`. Shell
sources come from `tools/gate-lint/sh_hygiene.py#read_shell_sources`, their code halves from
`#read_code_lines` and the quoted text blanked by `#build_blanked`. Python sources are read by `ast`.
JavaScript is read by line, a comment line dropped.

The vocabulary is closed. Covered by a row at birth: `amp`, `procsub`, `coproc`, `nohup`, `setsid`,
`disown`, `timeout`, `start-process`, `py-new-session`, `py-detached`, `js-detached`. Covered by none,
so the first use in a gov script is red: `cmd-start`, `schtasks-create`, `systemd-run`, `tmux-screen`,
`py-fork`, `py-breakaway`. A construct is claimed by a row's `constructs` field, and a row claiming a
word outside the vocabulary is red. `py-detached` covers the flags `DETACHED_PROCESS` and
`CREATE_NEW_PROCESS_GROUP`, whoever uses them.

Measured on the base over 155 shell sources, PINNED 2026-11-25 on node a: `amp` on 91 lines,
`procsub` 195, `timeout` 88, `disown` 4, `nohup` 3, `start-process` 3, `coproc` 2, `setsid` 1,
`py-new-session` 4, `js-detached` 2, and no use of an uncovered construct. An `at` word was tried and
dropped: five hits, none of them the program.

What the scan does not see: a command built at run time, shell text held in a Python or JavaScript
string, quoting carried across lines, a construct outside the vocabulary, and whether a covered
construct is used safely. The bound is the live run's. The scan only asks that a shape exists.

### The leg

`leak_shapes.py` is withheld from adopters by its own `role = "project-owned"` row in the kit
descriptor, as `selftest.py` is, because its scan is gov's and its run needs the run-gates kit. The
leg is therefore an `[[exempt_leg]]` row of `tools/govkit/registry.toml`: `subject` `repo`, chunk
`product`, guard `{prefix}/`, `skills/` and `.githooks/`, `tests` `feature.process-monitor`,
`enforces` `practice.gate`, ceiling 600. The ceiling is an estimate PINNED here: the shapes wait
together, so the run is about one bound of 120 s plus setup and the breaks, under 240 s. The first run (PINNED)
in the bar's record replaces the estimate as evidence, never as a raise. A leg of `subject` `repo` and
a chunk other than `selftests` is not held (the header of `tools/govkit/subject-pins.tsv`), so a new
construct in a gov script reds an ordinary bar.

Exit 0: every row of this host holds. Exit 1: a red row, named. Exit 2: something was not exercised,
named. The last line counts shapes run, shapes not of this host, cases, breaks, truth cases, files and
constructs scanned, and seconds. A run that executed no shape is exit 2.

### Files touched (estimate)

- `tools/process-monitor/leak_shapes.py`
- `tools/process-monitor/kit.toml`
- `tools/govkit/registry.toml`
- `tools/govkit/subject-pins.tsv`
- `tools/gate-legs.json`
- `memory/guides/SESSION-KICKOFF.md`, whose watch line names the manifest: `last-audit` re-stamped
- `memory/map/features/process-monitor.md`, the leg's claim
- `memory/map/generated/inventories.json`, `memory/map/generated/MAP.md`,
  `memory/map/generated/CARDS.md`, `memory/map/generated/symbols.json`, regenerated

A kit version marker moves with the bytes it marks, and the landing's mint is what moves it.

### Alternatives rejected

- A shortened bound in the fixture conf. It would prove the mechanism for a value nobody runs, which
  is the gotcha `staged-break-substitutes-a-synthetic-value`.
- One shared fixture repository for all shapes. Any live watcher also sweeps owners that are gone, so
  one shape's watcher could hide another's failure.
- A wrapper around the real runner, the real lander and the real hook. The runner queues on the host
  turnstile, and the leg runs inside a bar that holds a slot.

## 5. Acceptance criteria

- **AC1** — When `leak_shapes.py --list` runs, it prints one line per row
  of both shape tables in §4, each with a non-empty cause.
  Red when: a row of §4 is absent, or two rows share a name.
- **AC2** — When `leak_shapes.py --shape procsub-wait-loop` runs on node a, it prints the verdict
  `LEFTOVER` and zero members within the declared bound, and exits 0. The same holds for
  `--shape session-killed-mid-call`, `--shape nohup` and `--shape post-merge-detached`.
  Red when: the watcher is not started, or a verdict differs from the row's.
  cost: one bound of up to 120 s for each, run together (PINNED).
- **AC3** — When `leak_shapes.py --shape amp-native --no-cleanup` runs, it exits 1 naming the members
  left. When the row's command is replaced by `true` in a scratch copy, the run is red because the
  shape leaked nothing.
  Red when: the oracle counts zero over a live leftover, or a fixture that starts nothing passes.
- **AC4** — When the `--shape stop-script-bg` runner is ended through its handle while its shape
  stands, no process of that shape is alive 5 s later, by the pids its worker printed (PINNED).
  Red when: the job has no kill-on-close limit, or the worker ignores the end of its input.
- **AC5** — When `--shape amp-msys` runs with `PROCMON_OWNERS`, `CLAUDE_PID` and `CLAUDE_CODE_SESSION_ID`
  set by the caller to fixture values, no fixture process carries any of the three caller values, read
  back through `read_identities`.
  Red when: the scrub of step 2 is removed.
- **AC6** — When `leak_shapes.py --shape pipe-grep-m1` runs, its first line shows `checkLeak` refusing
  the command as `R2` with `wait.py` in the text, and `--shape wait-replacement` leaves no process.
  Red when: the refusal row is renamed, or its text stops naming the replacement.
- **AC7** — When `leak_shapes.py --case graphical-program` runs, and again for every case of §4, the
  protected process is alive at the end, the control was ended, and the line reads ok.
  Red when: the sweep ends a protected process, or ends no control.
  cost: one bound of up to 120 s for the set, run together (PINNED).
- **AC8** — When `--case other-repository` runs, its break line says the broken copy named the
  protected process, and no process was ended by that copy. Every case prints such a line.
  Red when: the break's text no longer occurs exactly once, or the broken copy still spares the
  process.
- **AC9** — When `leak_shapes.py --truth` runs, the planted three leftovers, one kept and one unsure
  equal the reported figures, and `blind-source`, `conf-unreadable` and `heartbeat-missing` each print
  a failure line and no clean line.
  Red when: an unsure process is left out of the sum, or a blind source prints nothing.
- **AC10** — When `leak_shapes.py --scan` runs on the tree, it exits 0 and prints the files and the
  lines per construct. Over a scratch repository holding one tracked script that runs `systemd-run`,
  it exits 1 naming that file and line, and the same for one holding a process substitution of a
  following `tail`.
  Red when: an uncovered construct passes, or the population is empty and the exit is 0.
- **AC11** — When the leg's row is read in `tools/gate-legs.json`, in `tools/govkit/registry.toml` and
  in `tools/govkit/subject-pins.tsv`, the three agree, the `ceiling` is 600 and the `subject` is
  `repo` with a chunk other than `selftests`.
  Red when: the leg is declared in one place only, or its chunk makes the runner hold it.
- **AC12** — When `leak_shapes.py --check` ends on node a while another session works, the process
  table holds no process of its jobs, and every process any fixture's `sweeps.log` names was a member
  of that fixture's oracle.
  Red when: the leg leaves a process of its own, or ends one that is not.
  permission: the main loop runs it at the close; `--check` is the leg's own argv.

## 6. Gates

The leg this unit adds is the one S9 names; it joins the manifest with the unit, so it is not on the
line below. The others are what the touched paths trip or re-grade.

`process-monitor wiring` · `process-monitor census selftest` · `govkit selfcheck` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `codebase-map coverage + freshness` · `lexicon naming predicates` · `kit version markers` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `policy fixtures` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/leak_shapes.py · covers AC2 AC3 AC4 AC5 AC6 AC7 AC8 AC9 AC10 · each row's own staged break, and `--no-cleanup` for the shapes · none
New arm: tools/gate-legs.json · covers AC11 AC12 · the leg over a scratch copy whose worker starts no watcher · none

T1, T2, T3 and T4 are seen red on the base by `--no-cleanup`, by a break, or by a verb that does not
exist there. POSIX is not exercised by this unit's pass: node a is Windows and so is remote CI, and
the ledger says so.

## 7. Open questions

- **F1 — one leg, or a scan leg on every bar and a held live leg?** Options: (a) one unheld leg that
  scans and runs live; (b) two legs. (a) costs each bar over gov's scripts about two bounds of mostly
  sleeping wall; (b) lets the live half go unrun at a landing. Recommendation (a), which the prompt's
  D2 states. RESOLVED (agent, 2026-11-25, delegated): (a).
- **F2 — does the catalogue ship to adopters?** Options: (a) withheld with its leg gov's; (b) shipped.
  (b) needs the run-gates and gate-lint kits beside it, which the descriptor does not require, and a
  scan of scripts an adopter never wrote. Recommendation (a).
  RESOLVED (agent, 2026-11-25, delegated): (a).
- **F3 — which clock do the live rows run on?** Options: (a) the template conf's declared bound, tick
  and grace; (b) shortened ones. (a) costs up to 120 s per run and proves the value that ships (PINNED).
  Recommendation (a). RESOLVED (agent, 2026-11-25, delegated): (a).

## 8. Revision log

- rev-1 · 2026-11-25 · initial draft.
- rev-2 · 2026-11-25 · §3 §4 AC5 · the owner chain is spelled `PROCMON_OWNERS`, as unit 5's F1 settled, and the fixture scrub takes the `PROCMON_` names.

## 9. Reuse audit

- The seams, found by `python tools/codebase-map/reuse_lookup.py` over the phrases "run a fixture
  process tree under a job object and count survivors" and "scan tracked shell scripts for banned
  process idioms", then read in source: `tools/run-gates/measure_legs.py#resolve_job_backend` and
  `#build_job` for the job object, the only job-object code under `tools/`;
  `tools/gate-lint/sh_hygiene.py#read_shell_sources`, `#read_code_lines` and `#build_blanked` for the
  scan; `tools/lib/owned_scratch.py` for the scratch root, as its inline blocks. The research record's
  `leaklab.py` is the instrument the runner is rebuilt from, and stays a record. The lookup ranked no
  job-object symbol; `git grep` found it.
- Rejected: a second job-object binding written here, since `measure_legs.py` already holds one; and a
  check inside `selftest.py`, which the gotcha `a-new-leg-trips-a-growing-set-of-meta-gates` prefers,
  because that leg is held and D2 asks for one that is not.
- Recall terms used: `orphan reap process-monitor census job-object leak fixture leg ceiling tail sleep nohup timeout`.
