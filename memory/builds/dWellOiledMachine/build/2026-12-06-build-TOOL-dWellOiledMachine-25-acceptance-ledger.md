# TOOL-dWellOiledMachine-25 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-25
**Caused-by:** TOOL-dWellOiledMachine-25

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py`, `lexicon OK`, no offender in a file this pass wrote). Each criterion was
observed with the unit's own CLI: `run.py --fixture` plants over the supervisor's scratch install (a bare remote and
a clone under `%TEMP%`, the driver's lease verbs stubbed, the real node tick, a stubbed position engine and planted
capability rows), on node a (win32), from base `42d6e1f17` on 2026-12-16. (PINNED 2026-12-16)

Built from spec rev-4 as committed; its §8 forks F1 to F3 were already RESOLVED and were built as resolved. The one
deviation record, `2026-10-28-build-TOOL-dWellOiledMachine-25-deviation-251.md`, departs from rev-1 and is answered
by rev-2's §9 line, which rev-4 carries: the policy read and the position engine are bounded subprocesses here.

Folded by M3:

- `check_pid_alive` sits at `tools/unattended/lib-unattended.sh@1c541bc2:1247` at this base, not `:660`; `run.py` calls it
  through bash as `hosts.py` calls the library, so its image and stamp checks hold.
- The closed actor set is the loop kit's `ACTOR_KINDS` (`loop_lib.py`), which no kit may import: the
  `point.actor-kinds` row carries it as `kinds`, the field `--check-actors` reads, so the fixture plants a sixth kind
  in a planted registry.
- A supervisor's act is headless and its named call names no Workflow; a hosted act's named call must name the
  Workflow the owner's session calls, or rule 4 denies every hosted call. `write_act_binding` takes `hosted=True`,
  which adds the item's `script` and `workflow` to the work order, and passes the kit directory to
  `write_named_call`, so its stage-row read is the same install's.
- `write_binding_sh` handed bindings.sh a `\`-separated path, so on Windows bindings.sh found no directory of its
  own and its remote ladder refused; it now passes the `/`-separated path. AC5 observes the real binding write.
- The fixture starts the real supervisor through the real tick, as the supervisor's own AC1 plant does, and counts
  its starts by the tick's `<slug>.starts` record, rather than a stubbed start.
- `run.py --host-act` refuses too where no hosted marker names an epoch, and prints the terminal `next —` line for
  an answer other than `act`.

## Observations

**Evidences:** TOOL-dWellOiledMachine-25
- AC1 — `python run.py fx`, run twice by `python run.py --fixture --plant start`: each run printed `run — fx · supervisor · epoch 1` and ended with a `next —` line, the first run's tick `started` and the second's `live`, and the tick's start record held 1 start. (PINNED 2026-12-16)
- AC2 — `python run.py fx` under `--plant spike-failed` printed `run — fx · hosted in session · schema-return no`, the marker held `epoch 1`, the tick printed `supervisor — fx · hosted in session` and started 0; with `subagent-start` `unmeasured` it printed `hosted in session · subagent-start unmeasured`. (PINNED 2026-12-16)
- AC3 — `python run.py fx --follow` under `--plant follow` printed its controls line, the 2 announce lines appended while it ran, in order, then `next — none · terminal · every unit is terminal`, and exited 0. (PINNED 2026-12-16)
- AC4 — `python run.py --host-act fx` under `--plant two-drivers`, the slug's supervisor started by the tick and a stale marker planted beside it, exited 2 printing `supervisor <pid> drives it` for a live pid, and 0 named calls naming a Workflow were written. (PINNED 2026-12-16)
- AC5 — `python run.py --host-act fx` under `--plant hosted-act` printed args carrying `act`; the act's named call (tool `Workflow`) and its binding (epoch `1`, the marker's) exist; `resolveActCall` by `node -e` allowed the main-loop `Workflow` payload, denied it `stale-epoch` after `python run.py fx` moved the marker to epoch 2, and gave no decision to the payload carrying no `act`. (PINNED 2026-12-16)
- AC6 — `grep -n "run.py" .claude/skills/build/SKILL.md` printed 11 lines naming `run.py <slug>`, `run.py <slug> --follow` and `run.py --host-act <slug>`; `grep -c "^## Stage " .claude/skills/build/SKILL.md` printed 7, the stage entries above 0 the render's stage check found in `tools/roles/workflows.toml` (DERIVED). (PINNED 2026-12-16)
- AC7 — `python supervise.py --check-actors` printed a handler for each of the 5 kinds and exited 0; under `--plant actors` a planted sixth kind `broker` exited 1 printing `supervisor: actor broker · no handler`. (PINNED 2026-12-16)
- AC8 — `grep -n "run.py\|hosted in session" runtime.md` in `help/` printed 9 lines, naming both. (PINNED 2026-12-16)

## Owed to the close

- The new arm `tools/runtime/run.py` (AC1 AC2 AC3 AC4 AC5 AC7): its RED-first observation against a
  `derive_driver_host` answering `supervisor` for every row and a `run_supervisors` ignoring the hosted marker is
  the main loop's.
- The legs §7 names and the change trips, each refused to this role: `runtime points registry`
  (`points.py check` over the new `point.actor-kinds` row), `roles render wiring`, `runtime selftest`, `unattended
  kit gate`, `check-wiring self-test`, `spec tokens`, `memory hygiene`, and `next-laggards` through the new `run`
  command row.
- `python tools/runtime/supervise.py --fixture --plant one-act` printed `PASS` over the extracted
  `write_act_binding`; the supervisor's other plants are its suite's, owed. (PINNED 2026-12-16)
