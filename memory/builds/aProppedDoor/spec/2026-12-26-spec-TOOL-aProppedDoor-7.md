# TOOL-aProppedDoor-7 — `run.py` says who drives, and names the session where no supervisor starts

**Status:** CLOSED · rev-3 · 2026-12-26 · node a · Tier-1 · base bafb40d4 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-TOOL-aProppedDoor-7-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-aProppedDoor-7-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-TOOL-aProppedDoor-7-deviation-2.md](../build/2026-12-26-build-TOOL-aProppedDoor-7-deviation-2.md) | deviation | — |
| [2026-12-26-build-TOOL-aProppedDoor-7-deviation-28.md](../build/2026-12-26-build-TOOL-aProppedDoor-7-deviation-28.md) | deviation | — |
| [2026-12-26-build-TOOL-aProppedDoor-7-deviation-37.md](../build/2026-12-26-build-TOOL-aProppedDoor-7-deviation-37.md) | deviation | — |
| [2026-12-26-build-TOOL-aProppedDoor-7-red-fix-6.md](../build/2026-12-26-build-TOOL-aProppedDoor-7-red-fix-6.md) | red-fix | — |
| [2026-12-27-build-TOOL-aProppedDoor-1-runlog-b6a97039.md](../build/2026-12-27-build-TOOL-aProppedDoor-1-runlog-b6a97039.md) | log | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-8 |
| [2026-12-26-prompt-TOOL-aProppedDoor-1-brief.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-brief.md) | research | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-8 |
| [2026-12-26-prompt-TOOL-aProppedDoor-1-fold.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-fold.md) | research | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 |
| [2026-12-26-prompt-TOOL-aProppedDoor-1-spec-brief.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-spec-brief.md) | research | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-8 |
| [2026-12-26-prompt-TOOL-aProppedDoor-2-fold.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-2-fold.md) | research | TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-5 |
| [2026-12-26-prompt-TOOL-aProppedDoor-7-build-brief.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-7-build-brief.md) | journal | — |
| [2026-12-26-prompt-TOOL-aProppedDoor-7-fix-round1.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-7-fix-round1.md) | journal | — |
| [2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round1.md](../reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round1.md) | diff-review | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-8 |
| [2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round2.md](../reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round2.md) | diff-review | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-8 |
| [2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round3.md](../reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round3.md) | diff-review | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-8 |

<!-- /gen:spec-records -->

## 1. Goal

On a node where the tick starts no supervisor, `run.py <slug>` prints `not started` and then
`run — <slug> · supervisor · epoch 1`. The session that started the build reads that a supervisor drives it, and
waits for one that never comes. After this unit the verb prints one `run —` line that is true, and where the session
drives, the line names the next command.

## 2. Scope (IN)

- **S1** — `derive_driver` in `tools/runtime/run.py` reads what the tick printed and answers `supervisor`, `session`
  or `unknown`, with the reason. Observed by AC1, AC2 and AC3.
- **S2** — `run_build` prints one `run —` line from that answer. The line for `session` holds the reason and the
  `next.py` command. Observed by AC1, AC2, AC3 and AC5.
- **S3** — Where the session drives, `run_build` writes a marker with no epoch, so no later tick starts a second
  driver and `--host-act` mints nothing. Observed by AC4.
- **S4** — The module's docstring and `help/runtime.md` say the same. Observed by AC6.
- **S5** — Step 5 of the `/build` Skill and step 7 of the `/unattended` Skill name each answer that `run_build` prints and
  what to do on it. The plant `skill-answers` compares both installed Skills with those answers. NOT OBSERVED by a criterion.
  The plant observes it, inside the leg `runtime selftest`, which also runs when either Skill changes.

## 3. Non-goals (OUT)

- Any change to the tick, to the supervisor or to what an act needs to start. The repair of the supervisor is the
  second build of the plan.
- The path where the act harness fails its two spike rows. `hosted in session` keeps its line, its marker with an
  epoch and its acts.
- The rest of the text of the two Skills. Unit 4 edits the file of `/build`, and this unit only the steps that S5 names.
- A probe of whether a started supervisor could launch an act. What is read is the tick's own word and, where that names no
  supervisor, whether one is alive.

## 4. Design

The host decision, the build lease and the tick stay as they are. The change starts where the tick has answered.

`derive_driver(slug, said)` takes the tick's text and returns the driver and why. The first matching row decides, and
only the lines that `run_build` prints today are read:

| The tick printed | Driver | Why |
|---|---|---|
| a `supervisor — <slug> ·` line reading `started`, `live` or `starting elsewhere` | supervisor | none |
| `liveness unknown`, or a `resume-tick: timed out` line | unknown | that line's own words |
| anything else, nothing at all included | session | the last such line's words, else `the tick printed no line for this build` |

`started` and `live` are matched as the field after the slug, so `not started` is never read as `started`. This is the
reading that `help/runtime.md` asks a person to make today, done once in code.

Where the answer is `session`, `run_build` asks `read_live_supervisor` too. A tick that refuses before it looks, as over a
conf it cannot read, prints no supervisor line while the supervisor may be alive. The line would then name the session as a
second driver. So a live supervisor keeps the supervisor line, and no marker is written. The plant `session-drives` holds a
case for it.

`run_build` then prints one line:

```text
run — aFoo · supervisor · epoch 1
run — aFoo · this session drives · not started: run.host requesting-node not registered · next: python <path>/next.py aFoo
run — aFoo · driver not known · resume-tick: timed out after 600 s · next: python <path>/run.py aFoo
```

`<path>` is this kit's folder, absolute with forward slashes, as `--follow` prints its controls. The first line
keeps its bytes. The `next —` tail stays last, and the exit codes do not move.

### The marker

`<git-common-dir>/gov/supervisors/<slug>.hosted` exists today to say that a session drives. The tick skips a build
that has one. Where the session drives after a tick and no supervisor is alive, `run_build` writes it with the one
line `driver session`. That line names no epoch. So a tick registered later does not start a supervisor beside the
session, and `--host-act` refuses, exit 2, with a line that names `next.py`:

```text
run — refused · aFoo · this session drives the build, so no hosted act is minted · next: python <path>/next.py aFoo
```

`read_held_epoch` in `tools/runtime/act_binding.py` reads `none` from such a marker, as it does from no marker. The
next `run.py <slug>` removes it and asks the tick again, as it does now, so a repaired node takes the build over with
one command. An unknown driver writes no marker.

The unattended Skill runs `run.py` once after preflight. On this node it now reads that the session goes on, with the
command its stop guard also names.

### The two Skills

A session that reads `this session drives` needs its next act from the Skill that made the call. So step 5 of `/build` and
step 7 of `/unattended` each name every answer of the `run —` line, with the act for each:

| The answer | What the session does |
|---|---|
| `supervisor` | drives nothing, and watches the build |
| `this session drives` | goes on from the `next.py` command that the line prints |
| `driver not known` | runs the verb again |
| `hosted in session` | follows the hosted section of the `/build` Skill |
| `refused`, or exit 1 | acts on the reason given, then runs the verb again |

The plant `skill-answers` keeps the two in step. `read_run_answers` reads the answers from the source of `run_build`, so
no second list exists, and `check_skill_answers` asks for all of them within one step of each Skill. `read_owed_skills` asks
which of the roles kit and the unattended kit is installed. Each one installed owes its Skill, and a missing Skill fails by
name. The passing line names the Skills it read. The plant does not judge whether the act beside an answer is right.

The guard of the leg `runtime selftest` gains the template of the `/unattended` Skill and `.claude/skills/`, so a change to
either Skill alone starts the leg that reads it. The template of `/build` lies in the roles kit, which the guard names already.

### What the recall found

The recall query of `2026-12-26-spec-TOOL-aProppedDoor-8.md` covered this unit. It
found `TOOL-dWellOiledMachine-25`, which wrote the verb, and `TOOL-aCountedHours-28`, which narrowed the tick; both
agree with the code read here.

### Files touched (estimate)

- `tools/runtime/run.py`
- `help/runtime.md`
- `memory/map/generated/symbols.json`
- `tools/roles/SKILL.template.md`
- `.claude/skills/build/SKILL.md`
- `tools/unattended/SKILL.template.md`
- `.claude/skills/unattended/SKILL.md`
- `tools/gate-legs.json`
- `tools/govkit/registry.toml`
- `memory/guides/SESSION-KICKOFF.md`

The two Skills are rendered from their templates. The guard of a leg stands in the manifest and in the registry, and the
kickoff manifest watches the first, so its `last-audit` stamp moves in the same commit.

The page mark of `run.py` in `help/runtime.md` keeps its fingerprint, since no flag changes. An adopter with a blank
conf gets the same lines. The one new refusal is `--host-act` where it could mint nothing useful, and it was already
refused there for want of a marker.

### Bug classes

- `a-grep-for-a-word-is-a-presence-probe` — `not started` holds the word `started`
- `advisory-line-no-caller-relays` — the line is worth having only if the session that ran the verb reads it, and the Skill
  that told it to run the verb says what to do on each answer

## 5. Acceptance criteria

- **AC1** — When `python tools/runtime/run.py --fixture --plant session-drives` runs the verb with both spike rows `yes`
  and a host that is not registered, the output holds one line opening `run —`. It reads `this session drives`, holds
  the tick's reason and ends with a `next.py` command, and the last line of all opens `next —`.
  Red when: the line is chosen by the host decision alone, as it is now.
- **AC2** — When the plant `start` runs the verb twice, each run still prints `run — fx · supervisor · epoch 1`.
  Red when: the reading takes `live` for no start and `run_build` does not ask whether a supervisor is alive. Under the
  first break alone this plant stays green, and the AC3 case of the plant `session-drives` goes red.
- **AC3** — When `derive_driver` is handed `supervisor — fx · liveness unknown · not started`, a `resume-tick: timed out`
  line, an empty text and `supervisor — fx · not started: run.host x not registered`, it answers `unknown`, `unknown`,
  `session` and `session`.
  Red when: `not started` is read as `started`.
- **AC4** — When `run.py --host-act fx` follows the verb of AC1, it exits 2 naming `next.py`, and no file is added under
  the acts folder. A tick with a registered host then prints `supervisor — fx · hosted in session` and starts none. A
  second `run.py fx` prints the supervisor line.
  Red when: no marker is written, and the tick starts a second driver.
- **AC5** — When `python tools/runtime/run.py aProppedDoor` runs on node a, its one `run —` line reads
  `this session drives`.
  Red when: the node's tick starts no supervisor and the line still names one.
  permission: it takes the build lease, so the main loop runs it, never a builder.
- **AC6** — When `grep -c 'this session drives' help/runtime.md` runs, it prints at least 1, and the paragraph that told
  the reader to weigh the lines above against the last one is gone.
  Red when: the page still says that the line never says whether a supervisor started.

## 6. Gates

The pass legs run after the unit, and the bar once at the close. The new plants run inside the leg that runs each
module's fixture.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `docs` · `runtime next tails` · `runtime selftest` · `recall floor` · `recall floor arms` · `check-wiring self-test` · `adopt instructions selftest` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `run-gates gov canary` · `run-gates canary` · `measure-legs selftest` · `policy fixtures`

New arm: tools/runtime/run.py · covers AC1 AC3 AC4 · the plant `session-drives`, with a case for a tick refused over a live supervisor; staged by the line taken from the host decision, by a test for the bare word, by the marker left out, and by the liveness read taken out · none
New arm: tools/runtime/run.py · covers none · the plant `skill-answers`; staged by a Skill whose step leaves one answer out, and by a Skill home without the Skill of an installed kit · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-26 · initial draft.
- rev-2 · 2026-12-26 · §3 §4 §5 AC2 §6 · fold: a live supervisor keeps its line where the tick was refused, and AC2
  names the break that turns its plant red, as built, per 2026-12-26-build-TOOL-aProppedDoor-7-deviation-2.
- rev-3 · 2026-12-26 · §2 §3 §4 §6 · fold: both Skills name every answer of the `run —` line and the plant `skill-answers`
  compares them, a missing Skill of an installed kit fails by name, the leg `runtime selftest` starts when either Skill
  changes, and the legs the added paths trip, as built, per 2026-12-26-build-TOOL-aProppedDoor-7-deviation-28,
  2026-12-26-build-TOOL-aProppedDoor-7-deviation-37.
