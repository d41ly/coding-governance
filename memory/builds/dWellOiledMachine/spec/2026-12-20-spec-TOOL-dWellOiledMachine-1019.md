# TOOL-dWellOiledMachine-1019 — the two upgrade steps that stop this build's own landing

**Status:** CLOSED · rev-1 · 2026-12-20 · node a · Tier-2 · base 8226281ba · streams tooling · order 107 · advances TOOL-dWellOiledMachine-62 · ratified 2026-12-20
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1019-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1019-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1019-deviation-1653.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1019-deviation-1653.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1019-widen-103.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1019-widen-103.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1019-widen-104.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1019-widen-104.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1019-widen-107.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1019-widen-107.md) | widen | — |
| [2026-12-20-prompt-TOOL-dWellOiledMachine-1019-adopt-brief.md](../prompts/2026-12-20-prompt-TOOL-dWellOiledMachine-1019-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

`push-main.sh --prepare` walks every upgrade step over gov's own tree, and two steps stop it: the resume tick's
witness never ends, and the spawn guard's witness reads a wired guard as missing. This unit repairs both, and the
defects found beside them: a bound that does not end what it started, and two ups that write the pack table unimaged.

## 2. Scope (IN)

- **S1** — `cmd_u2_witness` in `tools/govkit/steps/unattended_dissolve.py` runs the target's two ticks over a scratch
  repository of its own, with one run record in it, so equal output is never two empty ones. Observed by AC1.
- **S2** — The same module gains `run_bounded`, a runner whose bound ends all that its command started, and returns.
  `run_tick` and `run_git` go through it. `run_merges` keeps its own call. Observed by AC2 and AC3.
- **S3** — `cmd_witness` in `tools/govkit/steps/spawn_guard_pack.py` reads the settings file and the pack table, each
  row held to its event and its matcher. Observed by AC4.
- **S4** — The same step's up works against this tree's `settings-merge.py`, and its before-image covers the pack
  table as well, so its down restores both files. Observed by AC5 and AC6.
- **S5** — A merge over a scratch copy writes the scratch copy's pack table, never the target's. One helper in
  `tools/govkit/upgrade_steps.py` serves this step and the up of `runtime/unattended-hooks-to-packs`, which crashes
  today. Observed by AC5 and AC7.
- **S6** — The landed row `agent-cap/spawn-guard-to-roles-pack` retires to `agent-cap/spawn-guard-to-roles-pack-2`,
  since the program of a landed row is frozen (§8 F1). Observed by AC8, AC9 and AC10.
  **Readers:** by name: `tools/hooks/kit.toml`, `tools/hooks/README.md`, `tools/roles/README.md`,
  `WIRE-INTO-PROJECT.md`, `memory/project/landed-steps.txt`, `.governance/install.json` and
  `tools/govkit/steps/spawn_guard_pack.py`. by value: `tools/govkit/upgrade_steps.py`, whose `check_frozen`,
  `check_gov_first` and `derive_reverse_steps` accept an id a `[[retired]]` row names.
- **S7** — The two steps' cases in `tools/govkit/selftest.py` plant what the steps now need, and gain the arms of §7.
  NOT OBSERVED by a criterion: the main loop observes each arm at the close.

## 3. Non-goals (OUT)

- The time one resume tick takes, which main has too and TOOL-dWellOiledMachine-1020 records.
- Every other step's id, row and order. S6 moves one id, against the brief's own non-goal, and §8 F1 says why.
- No edit to `tools/lib/run_tree_kill.py`, to `tools/settings-merge.py` or to either tick.
- `settings.json.bak`, which settings-merge writes beside the file. No image covers it and no down removes it, as today.
- Whether the dispatcher is itself wired for a pack row's event. `check-wiring.sh` grades that, and neither witness does.

### Edges

- **consumes-from** external — the two stops the main loop met in `govkit.py update` on 2026-12-20
- **hands-off** external — the new step's row in gov's receipt, which the landing's own `update` writes

## 4. Design

Every cause was reproduced, and every fix tried, in scratch copies and scratch targets on node a on 2026-12-20.

| item | cause | fix |
|---|---|---|
| S1 | both ticks run with `--repo <target>`, and a tick walks every worktree and every run record of it | a scratch repository |
| S2 | on expiry `subprocess.run` kills Git's outer bash alone, then reads the pipe its inner shell holds | output to a file, the tree kill, a kill-on-close job |
| S3 | the witness reads `.claude/settings.json` alone, and the guard is a row of `.claude/hook-packs.json` | read both |
| S4 | the fragment the up writes for the old hook lacks the five pack fields `check_pack_fields` in settings-merge demands | the fields |
| S5 | `resolve_pack_table` in settings-merge names the cwd's table whatever the settings path, and the scratch merge runs from the target | the table keyed on the scratch settings file |

**S1.** Inside `STEPS.build_scratch_dir`, the witness writes the record with `write_record`, the conf from
`FX_CONF`, and runs `git init`. The folder goes when the block ends. It commits nothing: an untracked record is
enough, since the tick prints one line naming it and probes no liveness. The scripts stay the target's. Over the
`pre-image` fixture with the forwarder in, both ticks printed the same 5 lines, the first naming `tRun`, and the
witness took 12 s (PINNED 2026-12-20).

**S2.** `run_bounded(argv, cwd, env, stderr)` returns the exit and the output, or 124 and no output past `TICK_BOUND_S`.

1. Standard output goes to a temporary file, never a pipe.
2. On Windows `build_kill_job` makes a job object with the kill-on-close limit, and the child joins it at its start.
   A job that cannot be made or joined is a Refusal, so no tick runs unbounded.
3. On expiry the inline `run_tree_kill` block runs, then the job closes. The child leads its own session on POSIX.

The block is `tools/lib/run_tree_kill.py`'s, byte-identical between its markers. The parity table of
`tools/lib/resolve-python.test.sh` finds a copy by its marker, so no row is added. The host must import `signal`.

| a tick that sleeps 23 s, under a bound of 2 s (PINNED 2026-12-20) | returned after | left running |
|---|---|---|
| today | 23.1 s | nothing, the sleep being over |
| the tree kill alone, over a longer sleep | at once | every sleep the shell started |
| the tree kill and the job | 2.1 s | nothing |

The module's other bounded calls:

- `run_merges` cannot hang this way. The merger gives each child pipes of its own, so its death closes the pipe the
  step reads: a merger whose child slept 20 s returned at its bound of 2 s (PINNED 2026-12-20). It is left alone.
- `run_git` can. Git for Windows starts git through a wrapper, and a git that slept 15 s held a bound of 2 s for
  15.1 s (PINNED 2026-12-20). It goes through `run_bounded`, and still raises `CalledProcessError` on a non-zero exit.

**S3.** `read_wired(target, marker)` gives each event and matcher whose command names the marker, in either file. It
hands `read_groups` the table's rows in the shape of settings groups. The up and the witness both ask it, for the old
marker and the new, and a table that does not parse refuses as the settings file does, named.

**S4.** Item 5 of the brief asks what the image covers. Run over a scratch target with this tree's settings-merge,
today's up wires the pack first, over a scratch copy of the settings. That merge writes the target's real pack table.
The unwire is then refused for the missing field `owner`, and the up exits 1 before it writes any image. So the table
is written and not imaged, and the down restores nothing. The repair has three parts.

- The old hook's fragment carries `owner` `agent-cap`, `class` `record`, `failure` `open`, `budget-ms` 1000 and `key`
  `none`. The unwire reads the name and the marker alone, and a `record` pack owes no refusal list.
- `derive_after` copies both files into the scratch folder and returns both after-states, None for an absent table.
- The closing compare reads both files. The wire still runs before the unwire.

A merger older than the pack table still works: the image then records the table absent before and after. The row keeps
`needs-target = true`, so a person runs this up from the attended order, and the walk runs its witness alone.

**S5.** `build_merge_argv(merger, settings, scratch)` in `tools/govkit/upgrade_steps.py` gives the argv both steps run.
For the target it is today's. For a scratch copy it is `-I -X utf8 -c` and a short program that loads the merger by its
path, writes no bytecode, points `resolve_pack_table` at the settings file's own folder, and calls `main`. The merger's
own self-test swaps the same name.

`cmd_u1_up` has the same cause. Over its own `pre-image` fixture it writes the target's table, then dies on a
`FileNotFoundError` with no image written. With the helper it exits 0, its witness holds and its down restores.

**S6.** The order of the edits:

1. `tools/hooks/kit.toml`: the row's `id` gains `-2`, its other fields stay, and its comment says the down
   restores both files.
2. `tools/govkit/registry.toml`: a `[[retired]]` row, with the old id, the new one as `successor`, and `surfaces = []`.
3. `STEP_ID` and the prose that names the id, in the step, both READMEs and `WIRE-INTO-PROJECT.md`.
4. `memory/project/landed-steps.txt`: a row for the new id, `carried` by this unit. It names the commit that adds the
   step, so it goes in the commit after.

In the step's docstring the four lines that hold `agent-cap.js` keep their bytes, since
`memory/project/dead-path-waivers.txt` waives each by its text.

### Inventory

In `unattended_dissolve.py`: `run_bounded` and `build_kill_job`. In `spawn_guard_pack.py`: `PACKS`, `OLD_PACK`,
`read_wired` and `read_file`. In `upgrade_steps.py`: `SCRATCH_MERGE` and `build_merge_argv`. Each function is a
`py.function` cell. The step id `agent-cap/spawn-guard-to-roles-pack-2`.

### Files touched (estimate)

- S1, S2, S5: `tools/govkit/steps/unattended_dissolve.py`
- S3, S4, S5, S6: `tools/govkit/steps/spawn_guard_pack.py`
- S5: `tools/govkit/upgrade_steps.py`
- S6: `tools/hooks/kit.toml`, `tools/govkit/registry.toml`, `tools/hooks/README.md`, `tools/roles/README.md`,
  `WIRE-INTO-PROJECT.md`, `memory/project/landed-steps.txt`
- S7: `tools/govkit/selftest.py`
- Rendered by the codebase map's generator with `--write`: `memory/map/generated/symbols.json`

### Alternatives rejected

- A longer `TICK_BOUND_S`. The tick's time grows with the node's worktrees, so no figure holds.
- The tree kill alone. Tried: it returns at once and leaves the shell's children running, as its docstring warns.
- `run_shell` of `tools/process-monitor/owner.py`, the seam the job follows. It takes no cwd and no environment, runs
  on Windows alone, and the deployer imports no other kit.
- A new settings-merge flag for the table's path. An adopter's older merger would refuse it.

## 5. Production-readiness checklist

- security — no new write path. The scratch merge runs the target's merger, as today, and writes less of the target.
- perf / scale — the tick's witness costs two ticks over one record, whatever the node holds.
- error / empty / loading states — an absent pack table reads as no rows, and an unreadable one refuses, named.
- observability — each witness line names both files it read.
- risks — a rollback to before the old step landed refuses on a receipt that records the retired id, as every retired
  step does. A process that starts between the launch and the job's join would escape the job; 16 of 16 tries left
  none (PINNED 2026-12-20).
- testing — the criteria in §6 and the arms in §7.
- migration — an adopter's receipt keeps the old id, and the next update records the new one by its witness.
- user docs — the two READMEs and the runbook line of S6. No page under `help/` names either step.

## 6. Acceptance criteria

Each probe runs over a scratch target under `%TEMP%`, never over this checkout.

- **AC1** — When `python tools/govkit/steps/unattended_dissolve.py fixture pre-image <dir>` has run, `U2 witness <dir> tools`
  exits 1, and 0 once `tools/unattended/resume-tick.sh` is copied over the fixture's. A probe that wraps `run_tick`
  shows each tick's first line naming `tRun` and no line naming `<dir>`, and no `ud-tick-` folder stays in the temp root.
  Red when: the ticks run over the target, so their lines name `<dir>`.
- **AC2** — When a probe loads the module, sets `TICK_BOUND_S` to 2 and calls `run_tick` on a planted tick whose shell
  starts `sleep 23`, once directly and once behind a forwarder that uses `exec`, each call returns 124 in under 10 s
  and no `sleep 23` is left. `run_git` with an alias that sleeps 15 s raises in under 10 s.
  Red when: the base module is loaded, which takes 23 s and 15 s, or the job is taken out, which leaves a `sleep`.
- **AC3** — When a probe cuts the text between the `run_tree_kill_py` markers from `tools/lib/run_tree_kill.py` and from
  the step, the two are equal.
  Red when: a byte of the copy moves.
- **AC4** — When `python tools/govkit/steps/spawn_guard_pack.py witness <dir> tools` runs over a target holding gov's own
  `.claude/settings.json`, `.claude/hook-packs.json` and roles kit, it exits 0. With that row's matcher cut to
  `Workflow`, or the row moved to `PostToolUse`, it exits 1.
  Red when: the base step runs, which exits 1 on the first.
- **AC5** — When the step's `up` runs over a target that wires `agent-cap.js` and holds settings-merge, the roles pack and
  the runtime kit's `dispatch.js`, it exits 0 and the witness then exits 0. The image lists both files, and the `down`
  leaves both as they were, once with no table before the up and once with an empty one.
  Red when: the base step runs, which exits 1, leaves a changed table and restores nothing.
- **AC6** — When the same up runs with a merger that exits on its first `--unwire` of the real settings file, both hooks
  are left wired, and a re-run with the merger restored exits 0. After a byte is added to `.claude/hook-packs.json`,
  the `down` exits 1 naming it, and both files keep their bytes.
  Red when: the unwire runs first, or the table is not in the image.
- **AC7** — When `U1 up`, `U1 witness` and `U1 down` run in turn over a fresh `pre-image` fixture, each exits 0,
  `git diff --exit-code` then exits 0 and no `.claude/hook-packs.json` is left.
  Red when: the base step runs, whose up dies on `FileNotFoundError` and leaves the table.
- **AC8** — When a probe calls `check_frozen` of `tools/govkit/upgrade_steps.py` with `origin/main` and the unit's commit,
  it returns no problem.
  Red when: the old row is kept over the edited program, which returns one problem naming `spawn_guard_pack.py`.
- **AC9** — When a probe in a scratch clone of the unit's commit calls `run_step_isolated` for the witness of
  `agent-cap/spawn-guard-to-roles-pack-2` and of `runtime/resume-tick-to-runtime`, the clone as target and as gov root,
  each verdict is `ok`.
  Red when: either witness is the base's and the clone has this node's worktree count, or the new row is missing.
- **AC10** — When `git grep -nE 'spawn-guard-to-roles-pack($|[^-])' -- tools WIRE-INTO-PROJECT.md memory/project` runs, it
  prints the `[[retired]]` row's `id` and the old row of `memory/project/landed-steps.txt`, and nothing else. And
  `python tools/govkit/upgrade_steps.py list --ids > "$SCRATCH/ids.tsv"`, then
  `python tools/lib/legacy_ledger.py compare landed-steps --measured "$SCRATCH/ids.tsv"`, prints nothing and exits 0.
  Red when: a carrier still names the retired id, or the new id has no row.

## 7. Gates

`govkit selftest` · `step-rows-frozen` · `step-gate` · `upgrade-walk` · `govkit refusal join` · `govkit acceptance matrix` · `python resolver (behaviour + inline parity + idiom ban)` · `adopt instructions selftest` · `hook destinations self-test` · `scratch-guard self-test` · `verifier fan-out self-test` · `review-join self-test` · `policy fixtures` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates`

New arm: tools/govkit/selftest.py · covers AC5 AC6 · the `spawn-step-` fixture gains the runtime kit's dispatcher, its reads take in the pack table, and its killed merger is settings-merge's own text with one exit line put in; red today, since the up refuses · none
New arm: tools/govkit/selftest.py · covers AC4 · a guard wired as a pack row passes the witness, and the same row under another matcher fails it; red against the base witness · none
New arm: tools/govkit/selftest.py · covers AC7 · the U1 case that stands today is red on the base up and needs no edit · none
New arm: tools/govkit/selftest.py · covers AC2 · a planted tick that sleeps past a small bound, red on the base runner by its time · none

What these gates do not check: no arm runs a tick over a node with many worktrees, and none loads a merger older than
the pack table. The AC11 case of the spawn step runs settings-merge with no fragment and needs the dispatcher too.

## 8. Open questions

- **F1 — How is a landed step's program corrected?** The `step-rows-frozen` leg refuses a moved byte in it, and main
  holds this row at `4ee3c0113`. (a) Retire the id to a successor whose row names the same program, edited. (b) Edit
  the program under the landed id, as the brief reads. (c) Retire the id to a successor with a new program, the old
  file kept. A probe of `check_frozen` gave one problem for (b) and none for (a). Option (c) passes too and leaves a
  dead program. The adopter-rules step took the same road on the owner's ruling, TOOL-dWitnessedBar-111. Option (a)
  crosses the brief's non-goal on step ids, and the goal cannot be met without it.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (c) · pick: (a) · admitted-by: principle.p18
- **F2 — Does the unit repair the up of `runtime/unattended-hooks-to-packs` too?** The brief does not name it. (a)
  Repair it with the same helper, two call sites. (b) File it as an ask. Its cause is S5's, the file is open here, and
  under (b) every adopter's update would stop on a traceback with its pack table changed.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, by the brief 2026-12-20-prompt-TOOL-dWellOiledMachine-1019-adopt-brief.

## 10. Reuse audit

The seams are `tools/govkit/steps/unattended_dissolve.py#write_record` and its `FX_CONF` for the scratch repository,
`tools/lib/run_tree_kill.py#run_tree_kill` for the kill, the job of `tools/process-monitor/owner.py#run_shell`, and
`tools/govkit/steps/unattended_dissolve.py#read_commands` for reading both files. Output to a file follows
`tools/run-gates/regen.py#run_command`. The successor follows the `[[retired]]` row of
`playbook/adopter-rules-to-overlay`. The build's reuse scout is
`memory/builds/dWellOiledMachine/build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md`.

Recall terms used: `python tools/memory-recall/query.py "the upgrade step's witness runs the resume tick past its bound and a merge over a scratch copy writes the target's real pack table" --terms "unattended_dissolve spawn_guard_pack run_tick TICK_BOUND_S run_tree_kill hook-packs.json resolve_pack_table before-image settings-merge witness resume-tick forwarder taskkill"`

It answered spec TOOL-dWellOiledMachine-993, which met the same table moved to the target root in `check-wiring.sh`,
and spec TOOL-dWellOiledMachine-28, whose U1 copied the scratch merge from the spawn guard's step. Unit 94 moved the
table afterwards, and neither step followed. The bug class is `memory/gotchas/bounded-through-a-pipe-is-unbounded.md`.
