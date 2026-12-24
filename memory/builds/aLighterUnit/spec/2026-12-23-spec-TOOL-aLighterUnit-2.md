# TOOL-aLighterUnit-2 — a unit's spec is written when its parents are built or being built

**Status:** CLOSED · rev-3 · 2026-12-23 · node a · Tier-2 · base 2199c446a0 · streams tooling · order 2 · closes TOOL-aCountedHours-16

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aLighterUnit-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aLighterUnit-1-agent-ledger.md) | log | TOOL-aLighterUnit-1 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4 |
| [2026-12-23-build-TOOL-aLighterUnit-1-research-four-designs.md](../build/2026-12-23-build-TOOL-aLighterUnit-1-research-four-designs.md) | research | TOOL-aLighterUnit-1 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4 |
| [2026-12-23-build-TOOL-aLighterUnit-2-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aLighterUnit-2-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aLighterUnit-2-deviation-1.md](../build/2026-12-23-build-TOOL-aLighterUnit-2-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-aLighterUnit-2-deviation-2.md](../build/2026-12-23-build-TOOL-aLighterUnit-2-deviation-2.md) | deviation | — |
| [2026-12-23-build-TOOL-aLighterUnit-2-deviation-3.md](../build/2026-12-23-build-TOOL-aLighterUnit-2-deviation-3.md) | deviation | — |
| [2026-12-23-build-TOOL-aLighterUnit-2-deviation-4.md](../build/2026-12-23-build-TOOL-aLighterUnit-2-deviation-4.md) | deviation | — |
| [2026-12-23-build-TOOL-aLighterUnit-2-deviation-5.md](../build/2026-12-23-build-TOOL-aLighterUnit-2-deviation-5.md) | deviation | — |
| [2026-12-23-build-TOOL-aLighterUnit-2-deviation-6.md](../build/2026-12-23-build-TOOL-aLighterUnit-2-deviation-6.md) | deviation | — |
| [2026-12-23-build-TOOL-aLighterUnit-2-deviation-7.md](../build/2026-12-23-build-TOOL-aLighterUnit-2-deviation-7.md) | deviation | — |
| [2026-12-23-build-TOOL-aLighterUnit-2-red-fix-2.md](../build/2026-12-23-build-TOOL-aLighterUnit-2-red-fix-2.md) | red-fix | — |
| [2026-12-23-build-TOOL-aLighterUnit-2-red-fix-3.md](../build/2026-12-23-build-TOOL-aLighterUnit-2-red-fix-3.md) | red-fix | — |
| [2026-12-23-build-TOOL-aLighterUnit-2-widen-1.md](../build/2026-12-23-build-TOOL-aLighterUnit-2-widen-1.md) | widen | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-brief.md) | research | TOOL-aLighterUnit-1 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4 |
| [2026-12-23-prompt-TOOL-aLighterUnit-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-2-2-builder.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-2-2-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-2-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-2-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-2-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-2-4-spec-writer.md) | log | — |
| [2026-12-23-review-TOOL-aLighterUnit-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aLighterUnit-1-diff-review-round1.md) | diff-review | TOOL-aLighterUnit-1 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4 |
| [2026-12-24-review-TOOL-aLighterUnit-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aLighterUnit-1-diff-review-round2.md) | diff-review | TOOL-aLighterUnit-1 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4 |

<!-- /gen:spec-records -->

## 1. Goal

A build writes every spec before its first line of code. The later ones then rest on code that changes under them, and two
builds spent 8.4 and 13.6 hours of agent time realigning them (PINNED 2026-12-22, ask 16's severity row). The owner ruled that
only the next few units are specced. This unit makes the method say so, and makes the build harness order a spec only for a
unit that is due.

## 2. Scope (IN)

- **S1** — The build harness writes specs only for units that are DUE, and holds the others back by name. Observed by AC1, AC2
  and AC3.
- **S2** — Held units come back on the hand-out as `later`, with the units each waits for, and the hand-out says when to call
  again. Observed by AC1 and AC4.
- **S3** — A unit whose `planState` is DONE is left out of the roster in unattended mode too, as in attended mode. Calling
  again is now routine, so the old gap would hand a finished unit out each time. Observed by AC5.
- **S4** — M1, M2, M3, the verbs guide, the build Skill and `help/parallel-passes.md` say when a spec is written, and that a
  later unit is a row of scope until then. Observed by AC6.

## 3. Non-goals (OUT)

- The driver. `--plan` still prints MISSING for a planned unit with no spec, and `--dispatch` still refuses one.
- `build-complete`. It refuses a close while a planned unit has no spec, so a held unit cannot be forgotten.
- Skipping the writers for a unit whose spec is already committed. A repeated call still starts them, and they answer
  `alreadyPresent`. That is a follow-up.
- A policy key for the size of the horizon.

### Edges

- **consumes-from** `TOOL-aLighterUnit-1` — the method's freed bytes, and M2's text as that unit leaves it.
- **hands-off** `TOOL-aLighterUnit-3` — the harness now writes specs in several calls, so its spec commit would recur with each.

## 4. Design

### Which units are due

A unit is started when its `planState` opens with `DONE`, or when its id stands in the new argument `inFlight`.
A unit with a spec, or a started one, is never held. Any other unit is due when each of its parents is started. Its parents
are:

1. the ids of its `parents` entry, where the caller gives one, an empty list included;
2. else every unit of the roster with a lower integer `order`, those in the argument `deferred` left out;
3. else none, for a unit with no `order`.

| Argument | Shape | Where the caller reads it |
|---|---|---|
| `inFlight` | a list of unit ids, optional | the `in flight:` part of the `start:` line; attended, the units whose status is INPROGRESS |
| `deferred` | a list of unit ids, optional | the units whose status column in `--plan` reads DEFERRED; a `parents` entry naming one still holds its unit |
| `units[].parents` | a list of unit ids, optional | the unit's scope row in the build README |
| `units[].planState` | as today | `--plan <slug> --paths` |

Refused by name before any agent starts: an `inFlight`, `deferred` or `parents` that is not a list of ids, one naming an id
the roster does not hold, an `auditIds` entry naming a held unit, and any units whose parents form a cycle, also where another unit is
due.

### In the harness

The sorted list becomes `allUnits`. `deriveLaterUnits(list, started, setAside)` returns one entry `{ id, order, waitsFor }` per held
unit, and `ordered` becomes `allUnits` without them. So the spec stage, the audit's subjects, the plan checks and the roster
follow with no edit of their own. One reader takes the whole list: the check of a disposal's placement, `orderById`
and `maxOrder`, since a repair must not be placed on a held unit's order.

The hand-out, the CONVERGING return and the return for nothing to build each carry `later`. Where it is not empty, the
`nextAction` of a return that hands out a roster, the CONVERGING one under `reviewPolicy.blocks` `no` included, ends:
"Then, each time a unit is dispatched or becomes terminal and nothing is being built in the run's own tree, read
`--plan <slug> --paths` again and call this harness fresh with `inFlight` and `deferred`, so the units of `later` that are
due get their specs." One log line names the held units.

`skippedDone` is filled from `planState` in either mode, and the roster beside a running review leaves those units out too.
The attended refusals of MISSING, THIN and FORKED stay attended. The return for nothing to build is taken in either mode, and
its note names the mode it ran in. Unattended, it is not taken where the audit promoted a unit or a clean round left its
record unwritten: the full hand-out goes out over an empty roster.

With a declared audit, a later call passes the next `round` and the new ids as `auditIds`, as a promotion does today, and
`nextAction` ends: "That call passes as `round` the next round no call of this build has used, as `auditIds` the units of
`later` that are due and get their specs in it, and no `subjectRound` and no `subjects`."

A prototype on 2026-12-23 put this filter into a scratch copy of the harness and ran it under a stub agent:

| Roster, orders 1 to 3 | Specs ordered at base | Specs ordered with the filter | Held |
|---|---|---|---|
| no spec, nothing started | 1, 2, 3 | 1 | 2, 3 |
| 1 has a spec and is in flight | 2, 3 | 2 | 3 |
| 1 is DONE, 2 has a spec and is in flight | 3 | 3 | none |
| 3 names 1 as its one parent, 1 in flight | 3 | 3 | none |
| all have specs | none | none | none |

### The new words

| Text | Before | After |
|---|---|---|
| M1, the loop | "author MISSING, thicken THIN, resolve every fork (M2, M3) → audit the set when" | "author each DUE unit, thicken THIN, resolve its forks (M2, M3) → audit what was authored when" |
| M1, the loop | "Everything before "build in passes" precedes the first line of code, and a reground never re-runs it: re-running re-opens closed forks." | "A unit's steps before "build in passes" precede its first code; a reground re-runs none: that re-opens closed forks." |
| M2, Act | "**MISSING → author the spec, then re-classify.**" | "**MISSING → author the spec once the unit is DUE, its parents built or being built, then re-classify;** until then it is a scope row of the roster naming its parents. A unit `--plan` prints DEFERRED holds back only a unit that names it a parent." |
| M2, Hard floor | "Never build a MISSING or THIN unit; "I will spec it afterwards" is the same act with the record written last." | "Never build a MISSING or THIN unit, nor spec it afterwards." |
| M2, cross-read | "Before the first code pass, cross-read" | "Before a unit's first code pass, cross-read" |
| M2, trim | "a second file for a unit that has one — that is how a spec set stops agreeing with itself." | "a second file for a unit that has one." |
| M2, trim | "same slug and folder; a spec you wrote this run is unreviewed by definition." | "same slug and folder." M4 already says the rest. |
| M3 | "Sweep §8 across the whole set before any code, including forks M2 just created; `forks-resolved` is that sweep and it is discharged here or not at all." | "Sweep §8 of every authored spec before its unit's code, forks M2 just created included; `forks-resolved` is that sweep, discharged here or not at all." |

DERIVED on a scratch copy, before M2 took its sentence on a deferred unit: M1 is 4 bytes shorter, M2 36 and M3 1.

- **The verbs guide**, in "Drive the build as ONE program": "The harness writes a spec only for a unit that is DUE: each of
  its parents is terminal or in flight. A unit's parents are the ids its scope row names, passed as `units[].parents`, else
  every unit of a lower order. Pass `inFlight`, the ids after `in flight:` on the `start:` line, and `deferred`, the ids whose
  status column in that `--plan` reads DEFERRED: a deferred unit does not hold back a unit whose parents come from `order`,
  and one that names it in `parents` stays held. The hand-out's `later` names each unit held back and what it waits for. Call
  the harness again, fresh, once a unit is dispatched or terminal and nothing is being built in the run's own tree. Under a
  declared audit that call also passes as `round` the next round no call of this build has used, and as `auditIds` the due
  units that get their specs in it."
- **The verbs guide**, where `next:` is read: "`(MISSING - spec it first)` on a unit of `later` that is not due yet waits:
  go on with what `start:` names."
- **The build Skill**, hosted spec-write: "`inFlight` is the units whose spec reads INPROGRESS, and `deferred` those whose
  status column in that read is DEFERRED, which hold back no unit whose parents come from `order`; call the harness again as
  the hand-out's `later` says."
- **`help/parallel-passes.md`**, a new section "When a unit's spec is written", with the rule, the scope row, the three
  arguments and what a call under a declared audit adds.

### The scope row

A held unit is one row of the build README's authored table between the `roster:units` markers, as aBatchedArm wrote its
own: `| Order | Unit | Parents | Scope |`, the scope one sentence. The writer of a parent's spec writes the
`hands-off` edge towards it. The unit's own spec answers with `consumes-from` when it is written.

### Inventory

One function, `deriveLaterUnits`, in the build harness. The lexicon admits the name for `js.function`.

### Rollout

The template is edited and its render follows. The builder renders the method, the guide and the Skill. The kickoff note takes
a new `last-audit`. A caller that passes none of the new arguments, over a roster whose units all have specs, sees no change but
the DONE filter. Rollback is a revert of the pass commit.

### Files touched (estimate)

- `tools/workflows/unattended-build.template.js`
- `tools/workflows/unattended-build.js`
- `tools/workflows/unattended-build.test.sh`
- `tools/workflows/README.md`
- `tools/memory-tree/BUILD-METHOD.template.md`
- `memory/guides/BUILD-METHOD.md`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `tools/roles/SKILL.template.md`
- `.claude/skills/build/SKILL.md`
- `help/parallel-passes.md`
- `memory/guides/SESSION-KICKOFF.md`
- `memory/map/generated/symbols.json`
- `memory/builds/aLighterUnit/build/2026-12-23-build-TOOL-aLighterUnit-1-red-fix-1.md`, the record of the red fix before the
  pass, as the main loop left it

### Alternatives rejected

- **A count, the next N units.** Two units with no parent in common are both due, and a chain of three is not.
- **Let the caller pass only the due units.** The harness would not know the rest of the roster, so a placement could collide
  with a held unit, and nothing would say what was held.
- **Read the parents from `consumes-from`.** A held unit has no spec to read them from.

## 5. Production-readiness checklist

- security — N/A: no new write path. The two arguments are checked against the roster's own ids.
- perf / scale — Fewer writers per call. A repeated call still starts writers for the specs already there.
- error / empty / loading states — Every malformed argument, and a roster with nothing due, is refused by name before an agent.
- observability — `later` and one log line name each held unit and what it waits for.
- risks — A caller that leaves `inFlight` out holds a unit longer than needed. It never writes one too early.
- testing — The harness under a stub agent, and new arms in its suite.
- migration — N/A: both arguments are optional.
- user docs — `help/parallel-passes.md`.

## 6. Acceptance criteria

Each probe loads `tools/workflows/unattended-build.js` in node with a stub agent that writes no file, as the prototype did.
The fixture is three units of orders 1, 2 and 3.

- **AC1** — When no unit has a spec and `inFlight` is absent, the spec stage orders the unit of order 1 alone, and the
  hand-out's `later` names the other two with the units each waits for.
  Red when: a unit whose parent is not started gets a spec.
- **AC2** — When the first unit has a spec and stands in `inFlight`, the second is specced and the third is held. When the
  first reads `planState` DONE and the second has a spec and is in flight, the third is specced. Each unit that has its spec
  and is not DONE stands in `roster`.
  Red when: a unit whose parents are built or being built gets no spec, or a ready unit is missing from `roster`.
- **AC3** — When the third unit carries `parents` naming the first alone and the first is in flight, the third is specced
  beside an unstarted second. An `inFlight` naming an id the roster lacks throws before any agent, and so do two units that
  name each other in `parents`.
  Red when: `order` outranks a stated parent, or a bad argument is taken in silence.
- **AC4** — When `later` is not empty, `nextAction` contains `inFlight`. When every unit has a spec, `later` is empty and
  `nextAction` is the sentence of the base.
  Red when: a run is not told to come back, or a full roster is told to.
- **AC5** — When a unit in unattended mode carries `planState` DONE, it stands in `skippedTerminal` and not in `roster`.
  Red when: a finished unit is handed out again.
- **AC6** — When `grep -c "once the unit is DUE" memory/guides/BUILD-METHOD.md` runs it answers 1, and
  `grep -nE "across the whole set before any code|precedes the first line of code"` over that file prints nothing. By
  `wc -c` the file is no larger than unit 1 left it. The verbs guide and the build Skill each name `inFlight`.
  Red when: the method still orders every spec first, or grew.

## 7. Gates

The legs over the touched files run after the pass. The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `lexicon naming predicates` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `check-wiring self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `docs`

New arm: tools/workflows/unattended-build.test.sh · covers AC1 AC2 AC3 AC4 AC5 · the due filter, its refusals, `later`, and the DONE unit in unattended mode, staged by the filter returning no held unit; the five fixtures that order several unspecced units at once (`GH33_U4`, `GH33_U5`, the two after them and the one of `EL5-AC9`) take an empty `parents`, which makes each unit due; the runner of the suite cuts the input print where it stands now, before the stage · FLOOR_ASSERTIONS up by the added assertions

## 8. Open questions

- **F1 — what is a parent where nobody names one?** (a) Every unit of a lower order. (b) The unit before it. (c) Refuse a
  roster that names none.
  RESOLVED (agent, 2026-12-23, delegated): (a). It never writes a spec too early, and a build that wants more writes
  `parents`.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F2 — is the DONE unit in unattended mode handled here?** (a) Yes. (b) Named and left.
  RESOLVED (agent, 2026-12-23, delegated): (a). This unit makes repeated calls the normal case, and the predicate is there.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aLighterUnit-1-brief` and
  `2026-12-23-build-TOOL-aLighterUnit-1-research-four-designs`.
- rev-2 · 2026-12-23 · §4 Which units are due, In the harness, Files touched · §7 the New arm line · folds seven additive
  deviation records: `2026-12-23-build-TOOL-aLighterUnit-2-deviation-1`,
  `2026-12-23-build-TOOL-aLighterUnit-2-deviation-2`, `2026-12-23-build-TOOL-aLighterUnit-2-deviation-3`,
  `2026-12-23-build-TOOL-aLighterUnit-2-deviation-4`, `2026-12-23-build-TOOL-aLighterUnit-2-deviation-5`,
  `2026-12-23-build-TOOL-aLighterUnit-2-deviation-6` and `2026-12-23-build-TOOL-aLighterUnit-2-deviation-7`.
- rev-3 · 2026-12-23 · §4 Which units are due, In the harness, The new words, Rollout · folds one additive deviation record of
  the fix pass, the `deferred` list and the round an audited call names: `2026-12-23-build-TOOL-aLighterUnit-4-deviation-15`.

## 10. Reuse audit

The seam is the harness's own sorted list `ordered`, which every later stage reads, with `checkPlanDone` for a finished unit
and the `start:` line of `--plan` for one in flight. The scope row reuses the authored table M2 already names as the roster.
No existing seam holds a unit back before the spec stage: the `skippedDone` filter runs after it. No scout ran for this build.

Recall terms used: fix pass, promote, minors batch, spec horizon, parents, in flight, MISSING, records commit, fold,
attribution, trailer, status header, hand-back
