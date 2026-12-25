# TOOL-dFurnishedOrders-72 — one held owner question stays one row whatever its attendance source reads, every placeholder of a driver usage line is classified, and `--repaired` gains arms

**Status:** CLOSED · rev-2 · 2026-12-24 · node a · Tier-2 · base 5a2644f0 · streams tooling · order 34

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-72-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-72-1-acceptance-ledger.md) | journal | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-72-deviation-880.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-72-deviation-880.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-72-deviation-881.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-72-deviation-881.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-72-deviation-937.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-72-deviation-937.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-72-red-fix-32.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-72-red-fix-32.md) | red-fix | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-72-red-fix-33.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-72-red-fix-33.md) | red-fix | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-72-widen-68.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-72-widen-68.md) | widen | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-72-widen-73.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-72-widen-73.md) | widen | — |
| [2026-12-25-build-TOOL-dFurnishedOrders-72-disposition-1.md](../build/2026-12-25-build-TOOL-dFurnishedOrders-72-disposition-1.md) | disposition | — |
| [2026-12-24-prompt-TOOL-dFurnishedOrders-72-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dFurnishedOrders-72-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dFurnishedOrders-72-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dFurnishedOrders-72-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dFurnishedOrders-72-promoted-fixes.md](../prompts/2026-12-24-prompt-TOOL-dFurnishedOrders-72-promoted-fixes.md) | research | TOOL-dFurnishedOrders-73 |

<!-- /gen:spec-records -->

## 1. Goal

The closing diff review
(`memory/builds/dFurnishedOrders/reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md`)
confirmed three items in the unattended kit. M1: a question held for the owner is written again after
each new owner message, because the duplicate check compares a text that carries a clock. M4: the
populations checker cannot see a free-text verb whose placeholder it does not know. M5: no arm runs
`--repaired`. This unit closes the three inside `tools/unattended/`.

## 2. Scope (IN)

Each item was read at `ea5fdf2bce`, and no item contradicts the code there.

- **S1** — M1, the row. `tools/unattended/unattended.sh#write_owner_hold` appends a decision row only
  where none stands for the same item and the same kind, whatever source the standing row names. The
  asked-live line prints on every call, as today. The compare is one optional third argument of
  `tools/unattended/unattended.sh#check_row_recorded`, the row's tail: with it, a row matches when it
  opens with the second argument and ends with the third. With two arguments the function compares the
  whole row, as its three other callers need: `write_refusal`, and the park-item and park-build arms of
  `verb_dispatch`. Both callers of `write_owner_hold` gain the fix, since neither compares for itself.
  Observed by AC1.
- **S2** — M1, the arms, in region four of `tools/unattended/unattended.test.sh`. NOT OBSERVED by a
  criterion: the kit's suites are waived for this landing, so both are OWED with PLAY-dClosedLoop-18.
  AC1 observes the function they grade.
  - The owner-turn dispatch of the TOOL-dFurnishedOrders-16 block restores the run-state file from
    `_fa_keep` first. Its last-row assertion then reads the row that dispatch wrote.
    The row the stubbed bare `owner` answer writes earlier for the same fork, through
    `run_stub_dispatch`, is removed from the run-state file before the window arms, and so before
    `_fa_keep` is taken. Left standing, it would answer for every later attended dispatch, and the
    announce arm would find no row of its own.
  - A new arm records `session` and `lease-utc` in the run-state file, dispatches the FORKED unit under
    an owner turn of one time, moves that turn's time in the transcript, and dispatches again. It
    expects both asked-live lines, one row more than before the pair, and the first time in that row.
- **S3** — M4, the classes. `tools/unattended/check-driver-populations.sh` reads every `<...>`
  placeholder of each usage line's command part, the text before its ` # ` description, and puts it in
  one of three classes (§4 "The classes"). A free-text placeholder requires the verb in `_rf_matrix`. A
  closed-form one requires nothing. One in neither is a miss that names the verb and the placeholder and
  exits 1. The `--attest` liveness refusal stays. The header's list of what it does not check says what
  the classes leave open. Observed by AC2 and AC3.
- **S4** — M4, the members. The usage line of `--repaired` spells its placeholder `<file>`, as
  `tools/unattended/SKILL.template.md` already does. `_rf_matrix` gains `repaired`, `register-task` and
  `release-task`, the three verbs the classes name and the matrix lacks (§8 F1). Each has its case in
  `run_hostile_verb`:
  - `repaired` passes the value as `--return`. It is exempted, because the roles kit refuses a path it
    cannot read, and a `hit` pins that refusal.
  - `register-task` passes it as `--task`, with an absolute heartbeat path, and `release-task`, next in
    the list, releases the same name. Both store the one-line form, so neither is exempted.

  Observed by AC2 and AC4.
- **S5** — M4, the checker's own arms. `tools/unattended/check-driver-populations.test.sh` gains two: an
  unknown placeholder planted on a usage line, and a newly classed free-text verb left out of the matrix.
  Its `FLOOR_ASSERTIONS` rises by their assertions. NOT OBSERVED by a criterion for the reason of S2;
  AC3 plants the same two breaks.
- **S6** — M5, the arms of `--repaired`. One self-contained block in region eight of
  `tools/unattended/unattended.test.sh`, after the block of `write_deviation_asks`, builds the fixture of
  §4 "The `--repaired` block" and makes five calls:
  1. One repair is filed LOW in the producer's `BACKLOG.md`, under the producer's id, and exits 0.
  2. The same call prints `reused` with that id, and the file's hash does not move.
  3. A return with another `found` for the same `handed` key files one ask whose text holds both found
     lines, and prints `route route-back`.
  4. With `ASKS_CMD` blank the call prints the rows and `DARK`, and the hash does not move.
  5. A malformed repair exits 1, prints that nothing is filed, and moves no hash.

  Observed by AC5.
- **S7** — The floors. `FLOOR_ASSERTIONS` of the driver suite rises by the assertions S2, S4 and S6 add,
  and `FLOOR_SHARD_2`, `FLOOR_SHARD_4` and `FLOOR_SHARD_8` each by its own region's. Each is counted off
  the block's lines, with a comment naming this unit. NOT OBSERVED by a criterion for the reason of S2.
- **S8** — `tools/unattended/README.md` says, where it lists the checker, that a placeholder in neither
  class reds. Observed by AC3.

## 3. Non-goals (OUT)

- The budget rows of the suites these arms grow, and every record under `memory/gotchas/`:
  TOOL-dFurnishedOrders-73.
- A hostile value inside a return file. The review grades that input as read back by `write_ask_rows`,
  and this unit's matrix case drives the path alone.
- `--phase --witness <sha>` in the matrix. The verb stores a witness of any spelling, and `set_fact`
  holds its line ends, which the `attest` case drives. The review names `sha` a closed form.
- The left-shift gate M5 proposes, a call in the suite for each verb that writes a tracked file.
- The door's source text, `tools/roles/roles_lib.py#derive_attended`. The time in it is right for the
  refusal it is printed in.

### Edges

- **consumes-from** external — the review record the Goal names, whose Fix paragraphs of M1, M4 and M5 are what is built

## 4. Design

### The row's key

```
write_owner_hold <run-state file> <item> <kind> <source>
    head = decision · item <item> · reason held for the owner: <kind> raised while the owner attends (
    tail = ) · asked live · withheld policy
    a row standing that opens with head and ends with tail  -> nothing is appended
    otherwise                                               -> park, stage
    either way                                              -> the asked-live line
```

The item and the kind identify the question. The source says only why the owner was read as attending. It
carries a word for how the turn came, a time and a count of unparsed lines, and each can change while the
question stands. The row therefore keeps the source of its first raise, and the refusal line prints the
current one. The item is followed by ` · reason `, so `#F1` never matches `#F10`.

### The classes

Two lists in the checker, each a `|`-joined string read by a `case`, so no process starts per member.
A placeholder is closed where every verb spelling it holds the value to a fixed grammar or a closed set,
or only looks something up by it. Every other one is free, so a doubtful spelling costs a matrix case.

| class | placeholders |
|---|---|
| closed | `slug` `unit` `F-id` `sha` `landed sha` `tip` `rev` `spec` `phase` `c` `cause` `class` `kind` `v` `content key` `leg name` `message file` `held-at` `seq` `utc`, and any that spells its own choices with a `\|` |
| free, read today | `text` `id` `path` `p` `file` `item` `n` `s` |
| free, new | `ids` `name` `absolute path` `a` `m` `r` `b` `h` `N` `body file` `build` `cond` `dir` `fleet tag` `fork` `hashes` `instance key` `key` `node` `pass` `question id` `recipient` `red` `ref` `resolution` `row` `runId` `session` `status` `sub` `subject` `tag` `who` |

Two closed entries need their reason. `leg name` is compared with the legs the run's red-fix records name
and is refused where none matches. `message file` is git's own argument to the `commit-msg` hook.

The lists were run over the usage lines of `ea5fdf2bce` by a probe, not by the checker. They leave one
placeholder in neither, `<return file>`. They name three verbs the matrix lacks, the ones S4 adds, and no
entry of either list is unused.

The probe also shows that no verb is in the matrix today by its description alone, once `name` is free.

What the classes do not check, each stated in the header:

- That a closed-form value is really held by the driver. The list is a declaration.
- A verb with no usage line, or a value the line describes in words only.
- A spelling in both lists, which reads as closed.

### The `--repaired` block

The block opens with the comment line `# ---- BEGIN TOOL-dFurnishedOrders-72: the --repaired arms` and
ends with `# ---- END TOOL-dFurnishedOrders-72`, so AC5 can cut it out and run it alone. It reads nothing of
the suite but `HERE`, `MT_KIT`, `n`, `st`, `hit`, `miss` and `same`.

The fixture is a repository of its own that holds no kit. The driver is run from `HERE` with that
repository as its directory, so the real roles and memory-tree kits answer. It holds:

- `.memory-tree.conf` with `MEMORY_ROOT`, `FAMILIES`, `DISCIPLINES` and `BACKLOG_MODE="builds"`, and an
  empty `memory/project/stale-header-waiver.txt`;
- two builds, `tFix` and `tProd`, each a README with its `ids:` line and one Tier-1 spec, and tProd's
  `BACKLOG.md` with its two headings;
- `.unattended.conf` whose `ASKS_CMD` runs the memory-tree kit's `gen_build_index.py --asks` by its
  absolute path;
- three returns, each one `repair` row whose `handed` key is `record:` over tProd's spec: one, one with
  another `found`, and one whose `found` holds the pointer arrow.

A probe ran these five calls over such a fixture on 2026-12-24 against the driver of `ea5fdf2bce`. Each
answered as S6 lists. After a filing it also prints that the views were not rendered, since the fixture
holds no generator, and the arms do not read that line.

### What the arms cost

Read by direct calls on node a, on a busy machine. They are proxies and no suite ran.

| region | what is added | reading, PINNED 2026-12-24 | times 1.5 |
|---|---|---|---|
| two | four `--repaired` calls at 4.6 s, six task calls at 2.7 s | PINNED 35 s | 53 s |
| four | two dispatches at 4.6 s, the price of one call that starts the driver and one roles-kit program | PINNED 10 s | 15 s |
| eight | the five calls of S6 | PINNED 78 s | 117 s |

TOOL-dFurnishedOrders-73 adds the last column to the rows of shards 2/8, 4/8 and 8/8. The row of the
checker's own suite stands: its two new arms are two runs of a program its row prices at 0.6 s, and the
row sits at the file's floor.

### Inventory

Minted in `tools/unattended/check-driver-populations.sh`: `PH_FREE` and `PH_CLOSED`. No function is
minted. The seams are `check_row_recorded`, the checker's usage read and `run_hostile_verb`.

### Migration

None. A run-state file that already holds two rows for one question keeps both, since the file is a
record. The next raise adds none.

### Rollout

Live at landing. The shell-role rows of the four scripts are the widen door's, which the main loop runs after
the pass commit, as TOOL-dFurnishedOrders-63 states. They are therefore no part of the write set below.

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/check-driver-populations.sh`
- `tools/unattended/check-driver-populations.test.sh`
- `tools/unattended/README.md`

### Bug classes

- `append-without-an-idempotence-key` — S1 is an instance: the key compared held a clock
- `refusal-branch-with-no-arm` — S6 arms the branches of `write_repair_asks` that had none
- `fixture-plants-a-state-no-writer-makes` — S2 moves a transcript's time by hand, so it keeps the shape `write_away_transcript` writes
- `floor-left-below-the-arms-it-guards` — S7 raises four floors with their arms

### Alternatives rejected

- **Leaving only the time out of the compare.** The word for how the turn came and the unparsed count
  change too, as the review's skeptic found.
- **A compare inside `write_owner_hold` alone.** It would be a second reader of the same rows beside
  `check_row_recorded`.
- **Respelling the two usage lines and no more.** It cures two verbs and leaves the next spelling unseen.

## 5. Production-readiness checklist

- security — no surface is added. S3 widens the set of verbs a hostile value must be driven through.
- perf / scale — the checker reads the usage lines in one process, as today. The suites' cost is §4's table.
- error / empty / loading states — a run-state file with no row takes the append. Usage lines that yield no
  `--attest` verb still refuse with exit 2.
- observability — the new miss names the verb and the placeholder.
- risks — a hold raised, answered and raised again later for the same item keeps one row, which the review's
  fix accepts. The arms land unrun and are owed.
- testing — AC1 to AC5 by probes and by the block run alone.
- migration — none, per §4.
- user docs — none under `help/`: no verb changes its form. `tools/unattended/VERBS.template.md` already
  promises that the row is written once.

## 6. Acceptance criteria

- **AC1** — When a scratch script sources `tools/unattended/unattended.sh`, runs `load_driver_conf` and calls
  `write_owner_hold` for the item `TOOL-tFix-1#F1` and the kind `fork` under three sources,
  `owner-turn typed at 2026-01-01T00:05:00Z`, `owner-turn paste at 2026-01-01T00:07:00Z (1 unparsed)` and
  `attendance=announce`, the run-state file holds one ` decision · ` row and it names the first source. The
  asked-live line prints three times. One more call for `TOOL-tFix-1#F10`, and one for `#F1` under the kind
  `owner-gate`, each add a row, so the file ends with three.
  Red when: the source is part of the compare. At `ea5fdf2bce` the same script leaves five rows.
  fixture: a scratch repository whose build `tFix` holds a run-state file with a `## Run facts` and a
  `## Parked` heading.
- **AC2** — When `bash tools/unattended/check-driver-populations.sh` runs over the built tree, it exits 0 and
  its last line counts the free-text verbs, `repaired`, `register-task` and `release-task` among them.
  Red when: a usage line spells a placeholder no list holds, or a free-text verb is not in `_rf_matrix`.
  permission: the command is a gate leg, which the builder's role may not run, so the main loop takes it in
  the pass's tree.
  figure: the count is DERIVED by the checker.
- **AC3** — When the checker and its three inputs are copied to a scratch directory and the usage line of
  `--repaired` spells `<return file>` again, the copy exits 1 and names `--repaired` and `<return file>`. With
  `register-task` taken out of the copy's `_rf_matrix` line instead, it exits 1 and names `--register-task`.
  `grep -n 'neither class' tools/unattended/README.md` prints one line.
  Red when: an unknown placeholder is passed over without a word, as at `ea5fdf2bce`.
  permission: as AC2.
  fixture: the copy, as `seed_kit` of the checker's suite makes it.
- **AC4** — When `--register-task` and `--release-task` take the task name `yes\nphase: LANDED`, in its one-line,
  line-feed and carriage-return forms, over a scratch build with an open run, and `--repaired` takes each as
  its `--return`, the run-state file still holds one line opening `phase: ` and no carriage return. The two task
  verbs exit 0 on the one-line form. `--repaired` exits 1 on each and prints
  `the roles kit refused the return`.
  Red when: a verb stores a line end in the run-state file, or the exemption of `repaired` names a refusal
  the verb does not print.
  fixture: a scratch repository whose build has a run-state file at `phase: RUNNING`.
- **AC5** — When the lines from `# ---- BEGIN TOOL-dFurnishedOrders-72` to `# ---- END TOOL-dFurnishedOrders-72`
  are cut out of the driver suite with `sed` into a scratch script that defines `HERE`,
  `MT_KIT`, `n`, `st`, `hit`, `miss` and `same`, the script prints no `FAIL` and leaves `n` above 10. With `HERE`
  naming the kit of a scratch clone whose `write_repair_asks` skips its `reused` branch, it prints `FAIL` for
  the second call.
  Red when: the reuse test, the blank-`ASKS_CMD` path or the exit status regresses.
  cost: two runs at about 80 s each on a busy node a (PINNED, 2026-12-24).
  fixture: built by the block.

## 7. Gates

`unattended kit gate` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/unattended/unattended.test.sh · covers AC1 · OWED with PLAY-dClosedLoop-18: one hold raised under two owner-turn times expects one row, staged by the whole-row compare put back in `write_owner_hold` · `FLOOR_ASSERTIONS` and `FLOOR_SHARD_4` raised by its assertions
New arm: tools/unattended/unattended.test.sh · covers AC1 · OWED with PLAY-dClosedLoop-18: the owner-turn dispatch restaged over a restored run-state file, staged by the same break as the arm above · none
New arm: tools/unattended/unattended.test.sh · covers AC4 · OWED with PLAY-dClosedLoop-18: `repaired`, `register-task` and `release-task` in the hostile-value matrix, staged by a wrong exemption for `register-task` · `FLOOR_ASSERTIONS` and `FLOOR_SHARD_2` raised by their assertions
New arm: tools/unattended/unattended.test.sh · covers AC5 · OWED with PLAY-dClosedLoop-18: the five `--repaired` calls, staged by skipping the `reused` branch of `write_repair_asks` · `FLOOR_ASSERTIONS` and `FLOOR_SHARD_8` raised by their assertions
New arm: tools/unattended/check-driver-populations.test.sh · covers AC3 · OWED with PLAY-dClosedLoop-18: an unknown placeholder, then a task verb out of the matrix, staged by the two `sed` edits of AC3 · its `FLOOR_ASSERTIONS` raised by their assertions

The kit's own suites are waived for this landing by the build README's rule (owner, 2026-10-20).

## 8. Open questions

- **F1 — Do `register-task` and `release-task` join the matrix?** The review names `repaired` alone, but the
  classes show that both task verbs store a name as typed. Options: (a) `<name>` and `<absolute path>` are
  free, and both verbs join the matrix with a case each; (b) both placeholders are listed as closed and only
  `repaired` joins. (b) would declare a grammar the driver does not hold, since `write_task_register` refuses
  a tab and a line feed and no other byte. RESOLVED (agent, 2026-12-24, delegated): (a), the option that
  leaves no false entry. options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none ·
  relaxes: none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft, promoted from items M1, M4 and M5 of the closing diff review, by the brief 2026-12-24-prompt-TOOL-dFurnishedOrders-72-promoted-fixes.
- rev-2 · 2026-12-24 · §2 S1 S2 · folds the deviation records of the built unit, read at `29dade0ccb`: `2026-12-24-build-TOOL-dFurnishedOrders-72-deviation-880` and `2026-12-24-build-TOOL-dFurnishedOrders-72-deviation-881`; by the brief 2026-12-24-prompt-TOOL-dFurnishedOrders-73-last-folds.

## 10. Reuse audit

The seams extended, each read at `ea5fdf2bce`:

- `tools/unattended/unattended.sh#check_row_recorded`, for S1. It is the one reader of a standing row, and its
  other callers keep the two-argument form.
- `tools/unattended/check-driver-populations.sh`, for S3: its usage read, its miss line and its liveness refusal.
- `run_hostile_verb`, `_rf_matrix` and `_rf_exempt` of `tools/unattended/unattended.test.sh`, for S4.
- `write_away_transcript`, `add_facts` and `measure_decision_rows` of the same suite, for S2.
- The `returned` and `rows` fixture of arm 64 of `tools/roles/adopt-roles.test.sh`, whose build and return
  texts S6 follows.

For the classes no existing seam fits: a search of the kit for a reader of the usage lines found the one
`sed` this unit replaces and the `--help` print, which copies the lines whole. The record search returned
TOOL-aHoistedArms-1, which wrote the checker, TOOL-aHoistedArms-3 and TOOL-aHoistedArms-5, which filled the
matrix, and TOOL-dUnstuckLanding-3 on parked rows. None disagrees with the code as read.

Recall terms used: `python tools/memory-tree/gov_record.py find "owner hold row written twice" --terms "owner
hold decision row idempotence key usage placeholder free-text matrix hostile verb repaired ask backlog"`
