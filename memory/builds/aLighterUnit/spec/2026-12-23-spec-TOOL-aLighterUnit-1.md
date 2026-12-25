# TOOL-aLighterUnit-1 — a finding below a blocker, and a repair of a just-built unit, is a fix pass

**Status:** CLOSED · rev-3 · 2026-12-23 · node a · Tier-2 · base 2199c446a0 · streams tooling · order 1 · closes TOOL-aCountedHours-17

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aLighterUnit-1-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aLighterUnit-1-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aLighterUnit-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aLighterUnit-1-agent-ledger.md) | log | TOOL-aLighterUnit-2 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4 |
| [2026-12-23-build-TOOL-aLighterUnit-1-deviation-1.md](../build/2026-12-23-build-TOOL-aLighterUnit-1-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-aLighterUnit-1-deviation-2.md](../build/2026-12-23-build-TOOL-aLighterUnit-1-deviation-2.md) | deviation | — |
| [2026-12-23-build-TOOL-aLighterUnit-1-red-fix-1.md](../build/2026-12-23-build-TOOL-aLighterUnit-1-red-fix-1.md) | red-fix | — |
| [2026-12-23-build-TOOL-aLighterUnit-1-research-four-designs.md](../build/2026-12-23-build-TOOL-aLighterUnit-1-research-four-designs.md) | research | TOOL-aLighterUnit-2 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4 |
| [2026-12-23-prompt-TOOL-aLighterUnit-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-1-2-researcher.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-2-researcher.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-1-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-1-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-1-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-1-6-builder.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-6-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-1-7-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-7-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-1-8-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-8-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-brief.md) | research | TOOL-aLighterUnit-2 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4 |
| [2026-12-23-review-TOOL-aLighterUnit-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aLighterUnit-1-diff-review-round1.md) | diff-review | TOOL-aLighterUnit-2 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4 |
| [2026-12-24-review-TOOL-aLighterUnit-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aLighterUnit-1-diff-review-round2.md) | diff-review | TOOL-aLighterUnit-2 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4 |

<!-- /gen:spec-records -->

## 1. Goal

Today every confirmed finding of a closing review becomes a unit, with a spec, a brief, a dispatch and records of its own.
The owner ruled on 2026-12-22 that a repair is lighter: a fix pass with a short record and no spec. This unit makes every live
text say that one thing. Only a blocker becomes a unit, and scope that lands on main later joins a later build.

## 2. Scope (IN)

- **S1** — The charter's `[spec]` practice says that a fix pass commits no spec and owes its record. Observed by AC1.
- **S2** — The method's M2, M4 and M8 define the fix pass, give a blocker alone a unit, and send later scope to a later build.
  M4 states the spec audit's split itself, which it now borrows from the closing review. Observed by AC2 and AC3.
- **S3** — The verbs guide says the same, with the counts a round records. Observed by AC2 and AC4.
- **S4** — The build Skill, `help/spec-audit.md`, `help/loop.md` and the witness text of the loop's B10 transition say the
  same. Observed by AC2 and AC6.
- **S5** — A decision row records the ruling and supersedes TOOL-aBatchedMinors-5. Observed by AC5.

## 3. Non-goals (OUT)

- The ruling itself, and the SPEC-audit disposal by nature. A spec audit still promotes a finding that needs a new mechanism.
- `tools/unattended/unattended.sh`. Its refusals keep their words, and the guide's quotes of them stay.
- The keys `review.findings` and `review.follow-up`, and any new key, gate or record kind.
- The words of the unattended protocol, which has 1 byte free (PINNED 2026-12-23).

### Edges

- **hands-off** `TOOL-aLighterUnit-2` — the method's freed bytes, and M2's text as this unit leaves it.
- **hands-off** `TOOL-aLighterUnit-3` — M8's text as this unit leaves it, and the fix pass as the exception to two commits.
- **hands-off** external — session fix-driver: `--review` on the build slug demands `--disposition promote` at a flat, bounded
  or ceiling exit whose highs are all repaired, and then refuses it.

## 4. Design

### The rule, once

| What | Route | Record |
|---|---|---|
| A closing-review finding below a blocker | one fix pass, before the round is recorded | the brief, and a deviation record where the repair departs from the spec |
| A repair of a unit this build has just built | a fix pass of that unit | the same |
| A blocker | a unit of its own, specced | its spec |
| A finding a fix pass cannot repair, because it needs a mechanism no unit's Scope names | an ask in the build's `BACKLOG.md`, with its severity | the ask |
| Scope that lands on main during the build | a later build | the ask or ruling that brought it |

A fix pass is M6's "a review's fixes folded in", so no pass kind is added. Its deviation record takes the cause
`review finding`, which the record factory already has. The unit goes back to INPROGRESS, takes a commit with its `Pass:`
trailer, and is CLOSED again as after any pass. The findings go to one pass of the unit most of them land in, and to two only
over disjoint write sets.

### The order inside a round, and its counts

1. The review returns. Its report holds every finding.
2. The fix pass repairs what stands below a blocker, or the run files the ask.
3. The run records the round with `--review`.
4. Each blocker is added as a unit, specced and built.
5. Where the loop is still armed, the next round reads from the recorded tip of the round before, so it reviews the fixes.

`--round-highs` and `--round-minors` are what the round CONFIRMED, so `review.follow-up` still sees a high and asks for
another round. `--highs` and `--minors` are what STANDS at the exit. After step 2 that is 0 and 0.
`--disposition promote` is passed only when a blocker stands.

### The one exit where the driver does not follow

`review_state` answers NON-CONVERGENT, BOUNDED or CEILING from blockers plus round-highs
(`tools/unattended/unattended.sh#review_state`). With no blocker left and the highs repaired, `verb_review` first demands
`--disposition promote` for that state and then refuses it as promoting nothing. Both refusals write nothing.

A probe on 2026-12-23 cut `review_state` out and ran it with a bound of 3. A third round with 1 high, after counts of 3 and 2,
printed `BOUNDED`. The same round without `--round-highs` printed `CONVERGED`. So the guide tells the run to record that round
without `--round-highs`, and under a `review.follow-up` of `while-finding` without `--round-minors` too, because that value
makes the target every finding. The row then loses those counts, which the review report keeps. The driver's own repair is
handed off.

### The new words

The charter line. It grows by 5 bytes, and the tightest role that carries it has 17 free (DERIVED: the byte length of both
spellings, and each role file against its budget).

| Text | Before | After |
|---|---|---|
| `[spec]` | "an inline red fix commits none and owes its typed record." | "a fix pass or inline red fix commits none and owes its record." |

The method. Rendered it holds 31649 of 31744 bytes (PINNED 2026-12-23), so each section pays for its own additions.

| Section | Before | After |
|---|---|---|
| M2 | "a review's minors batch (M4) excepted" | "a spec audit's minors batch (M4) excepted" |
| M2, trim | "so this needs no slot of its own." | "so this needs no slot." |
| M4, SPEC exit | "A NEW MECHANISM finding is PROMOTED as at a DIFF exit." | "A NEW MECHANISM finding is PROMOTED: a BLOCKER or HIGH to its own unit, the rest batched into ONE, TWO over disjoint write sets (`review.findings` can change that count)." |
| M4, trim | "three specs audited directly exhaust it mid-set and the rest are refused with nobody reading." | "three direct audits exhaust it mid-set." |
| M4, trim | "Shape and caps: {{REVIEW_PROTOCOL}}, **read there.**" | "Shape and caps: {{REVIEW_PROTOCOL}}." |
| M4, trim | "Older records lack it; write it, M9 derives from it." | "M9 derives from it." |
| M4, trim | "so calling a spec reviewed by that run is false." | "so no spec is reviewed by it." |
| M4, trim | "a blocker confirmed on it afterwards — in the fold text, say — takes" | "a blocker confirmed on it afterwards takes" |
| M8 | "Fix every blocker, and ONLY blockers: highs, mediums and lows carry to the exit, where M4 promotes them." | "Below a blocker, fix in one pass, then record the round; a blocker is a unit, built where M4 promotes them." |
| M8, trim | "they re-scan overlapping code and never see the seam" | "they never see the seam" |

M4's DIFF text, from "a BLOCKER or HIGH is PROMOTED" to "the fold is what the next round measures.", becomes:

> a BLOCKER is PROMOTED to a unit whose mechanism closes it; everything below it is repaired in ONE fix pass before the round
> is recorded (owner, 2026-12-22). **A FIX PASS**, also the route of any repair of a just-built unit, takes no spec: a brief
> naming each finding, the unit back at INPROGRESS, a commit with its `Pass:` trailer, a deviation record where the repair
> departs from the spec. What it cannot repair is an ask in the build's `BACKLOG.md`; `review.unverified` routes an unverified
> finding. None is parked, waived or retired; the verbs guide states the counts. Scope that lands on main later joins a later
> build. **A fix does not re-arm the loop** — the next round measures it.

DERIVED on a scratch copy: M2 is 7 bytes shorter, M4 10 and M8 26. The phrases the parity suite pins in M4 and M8
(`NEEDS A NEW MECHANISM`, `derived verdict`, `HOLD for the owner`, `DISPOSED BY SEVERITY, on CONVERGED too`,
`where M4 promotes them`) all stay, so no arm there moves.

The verbs guide:

| Place | New words |
|---|---|
| `--review` entry, from "Owner rulings of" to "such an exit can record." | "On the closing diff review, the build-slug subject, a BLOCKER alone is promoted (owner, 2026-12-22): one fix pass repairs everything below it, or the run files it as an ask, before this call, so what stands is `--highs 0 --minors 0`. On a spec subject before that cutoff every finding is promoted (owner, 2026-10-05), one unit per BLOCKER and HIGH and the MEDIUMs and LOWs batched into one unit, two only across disjoint write sets. `promote` is the ONLY value either exit can record." |
| CONVERGING, its last clause | "on the closing diff review one fix pass repairs everything below a BLOCKER before the round is recorded, each BLOCKER is built as a unit of its own, and the next round reads both (M8)." |
| CONVERGED, its first sentence | "zero blockers. On the closing diff review its highs, mediums and lows are already repaired or filed. On a spec subject they are still disposed, by severity before `SPEC_FOLD_CUTOFF` and by nature past it, as **BOUNDED** states." The sentence on what the round records stays. |
| NON-CONVERGENT, up to "RETIRED or re-reviewed" | "the count did not shrink, and the loop STOPS. On the closing diff review each BLOCKER still standing becomes a UNIT whose mechanism closes it, specced, built and closed. On a spec subject before `SPEC_FOLD_CUTOFF` every CONFIRMED finding is DISPOSED BY SEVERITY: a BLOCKER or HIGH becomes such a UNIT, audited as a SPEC; a MEDIUM or LOW is PROMOTED too, batched. A promoted finding is never parked, waived, RETIRED or re-reviewed". The rest stays. |
| The paragraph "The closing diff review's exit promotes EVERY confirmed finding", up to "with no summing" and its reason | the text below |
| After the bullet on a strictly beneficial discovery | "Scope that lands on the default branch during the build, an ask or a ruling, is no discovery: it joins a later build. A repair of a unit this build has just built is a fix pass of that unit, not a new one (M4)." |

> **The closing diff review's exit promotes its BLOCKERS alone, and COUNTS what stands** (owner, 2026-12-22). Below a
> BLOCKER, one fix pass repairs the round's findings before the round is recorded: a pass of the unit most of them land in,
> two only across disjoint write sets by M6. Set that unit back to INPROGRESS and dispatch it with a brief naming each
> finding. One that needs a mechanism no unit's Scope names is filed as an ask in the build's `BACKLOG.md`, with its severity.
> Record every round with what it CONFIRMED: `--round-highs` its `highs`, `--round-minors` its `confirmed - blockers - highs`.
> The terminal round carries `--highs 0 --minors 0`, and `--disposition promote` where a BLOCKER stands, each then a unit
> added with `--rescope --act add`. Where a round with no BLOCKER is refused as a flat, bounded or ceiling exit that requires
> `--disposition promote`, record it again without `--round-highs`, and under a `review.follow-up` of `while-finding` without
> `--round-minors` too: it reads CONVERGED, and the review report keeps the count.
> On a spec subject before `SPEC_FOLD_CUTOFF` the rule of 2026-10-05 stands: a unit per BLOCKER and HIGH, the rest batched
> into ONE, TWO only across disjoint write sets. There `<H>` is that exit round's `highs`, and `<M>` its
> `confirmed - blockers - highs` plus every UNVERIFIED finding the disposal promoted, with no summing.

The build Skill, the help pages and the loop:

| Place | New words |
|---|---|
| Stage 6 | "The supervisor runs the closing review as M8 composes it, one fix pass for everything below a blocker, and a unit for each blocker" |
| Hosted closing review | "One fix pass repairs everything below a blocker: write the findings into a fix record under `prompts/`, set the unit most of them land in back to INPROGRESS by the same status-only edit, and dispatch it with that record as `briefPath`. Once it returns committed, close that unit again as step 5 of the build says. Each blocker becomes a unit of its own, specced and built as any other. Then re-review the fix (M8)." |
| `help/spec-audit.md`, "What it does not change" | "A closing diff review still disposes by severity: a BLOCKER becomes a unit whose mechanism closes it, and one fix pass with a short record and no spec repairs everything below it. What that pass cannot repair is filed as an ask. None is parked, waived or retired." |
| `help/loop.md`, `findings=` | "how many units the promoted findings of a spec audit become. A closing review promotes its blockers alone, each to its own unit." The three values stay. |
| `tools/loop/loop.toml`, B10 witness | "the review disposition promoting a blocker to a unit" |

The decision row, in the TOOL section:

> - **TOOL-aLighterUnit-1** - **a closing-review finding below a blocker, or a repair of a just-built unit, is a fix pass**:
>   owner, 2026-12-22. A short record and no spec; a blocker is a unit; what a fix pass cannot repair is an ask; scope landed
>   on main later joins a later build. Supersedes TOOL-aBatchedMinors-5. Detail `builds/aLighterUnit/`.

### What stays, and why

- M4's last SPEC sentence and the spec writer's "its correction is a new unit" speak of a CLOSED spec under a spec audit.
- The guide's `--fix-of` route sends a code miss of the tester to a new unit. The driver enforces that, and this unit leaves
  the driver alone. It is a tester's finding on a criterion, not a review's.
- The disposal prompts of the build harness serve a spec audit alone.

### Inventory

No function, key or flag is added.

### Rollout

The builder renders every copy: the parity suite's `--render` for the method, the unattended kit's adopter for the guide, the
roles kit's `render_agents.py --write` and its Skill render, and the playbook render for the charter.
`memory/guides/SESSION-KICKOFF.md` takes a new `last-audit`, since the method is on its watch line. Session dFurnishedOrders
edits the same files, so each edit stays inside the sentences named here. Rollback is a revert of the pass commit.

### Files touched (estimate)

- `tools/playbook/practices.toml`
- `AGENTS.md`
- `.governance/instructions.lock`, one blob value, which the playbook render moves
- `.claude/agents/gov-reviewer.md`
- `.claude/agents/gov-spec-writer.md`
- `.claude/agents/gov-tester.md`
- `tools/memory-tree/BUILD-METHOD.template.md`
- `memory/guides/BUILD-METHOD.md`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `tools/roles/SKILL.template.md`
- `.claude/skills/build/SKILL.md`
- `tools/loop/loop.toml`
- `help/loop.md`
- `help/spec-audit.md`
- `memory/DECISIONS.md`
- `memory/guides/SESSION-KICKOFF.md`

### Alternatives rejected

- **Reuse the `red-fix` record.** Its lane serves a leg recorded red, and its trailer is graded as such.
- **Record the round first and repair after.** The highs would then stand in the row, and check 2 of the unattended gate would
  owe a unit for each.
- **Fix the driver here.** Session fix-driver holds that file.

## 5. Production-readiness checklist

- security — N/A: text alone. No gate, hook or refusal changes.
- perf / scale — N/A: no code runs.
- error / empty / loading states — A finding a fix pass cannot repair has a named home, and so has the exit the driver refuses.
- observability — The round's row keeps its confirmed counts, except at the one exit above, where the report holds them.
- risks — A fix pass on the last round is reviewed by no later round. The review report and the pass commit both name it.
- testing — Greps over the rendered texts, and one probe of `review_state`.
- migration — N/A: rows already written keep their reading.
- user docs — `help/spec-audit.md` and `help/loop.md`.

## 6. Acceptance criteria

- **AC1** — When `grep -c "a fix pass or inline red fix commits none"` runs over `AGENTS.md` and the agent files of the
  reviewer, the spec writer and the tester under `.claude/agents/`, each answers 1.
  Red when: one render was not run.
- **AC2** — When `grep -rnE "and ONLY blockers|BLOCKERS only|promotes EVERY confirmed|DIFF exit every.*BLOCKER or HIGH is PROMOTED|severity: every confirmed finding is promoted|blocker's fix (as|is) a pass"`
  runs over the method, the verbs guide and the build Skill, source and render, and over `help/`, it prints nothing. At base
  it prints at least one line for each of the four.
  Red when: one live text still orders a unit for a finding below a blocker.
- **AC3** — When `wc -c memory/guides/BUILD-METHOD.md` runs after the render, it answers no more than at
  the base, 31649 bytes (PINNED 2026-12-23), and `grep -c "A FIX PASS"` over that file answers 1.
  Red when: a sentence was added with no trim.
- **AC4** — When `review_state` is cut from `tools/unattended/unattended.sh` into a scratch file and called for the third round
  with prior counts 3 and 2, it prints `BOUNDED` with one high and `CONVERGED` with none, as the guide's sentence says.
  Red when: the guide's route does not reach a state the driver records.
- **AC5** — When `grep -n "Supersedes TOOL-aBatchedMinors-5" memory/DECISIONS.md` runs, it prints one row, which opens with
  TOOL-aLighterUnit-1.
  Red when: the old ruling is the only one on record.
- **AC6** — When `grep -c "promoting a blocker to a unit" tools/loop/loop.toml` runs, it answers 1.
  Red when: the loop's table still says any finding becomes a unit.

## 7. Gates

The legs over the touched files run after the pass. The bar runs once, at the close. No arm moves.

`memory hygiene` · `lexicon naming predicates` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `check-wiring self-test` · `govkit selftest` · `policy fixtures` · `docs`

## 8. Open questions

- **F1 — where does a finding go that a fix pass cannot repair?** (a) An ask in the build's `BACKLOG.md`, with its severity.
  (b) A unit of this build.
  RESOLVED (agent, 2026-12-23, delegated): (a). The ruling gives a unit to a blocker alone, and an ask loses nothing.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — how is a flat or bounded round recorded when only repaired highs made it so?** (a) Without `--round-highs`, which
  reads CONVERGED. (b) With the highs as standing, and a unit for each.
  RESOLVED (agent, 2026-12-23, delegated): (a). (b) breaks the ruling. The report keeps the count (a) leaves out.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aLighterUnit-1-brief` and
  `2026-12-23-build-TOOL-aLighterUnit-1-research-four-designs`.
- rev-2 · 2026-12-23 · §4 The one exit where the driver does not follow, The new words, Files touched · folds two deviation
  records, with no design change: `2026-12-23-build-TOOL-aLighterUnit-1-deviation-1` and
  `2026-12-23-build-TOOL-aLighterUnit-1-deviation-2`.
- rev-3 · 2026-12-23 · §4 The new words · folds one additive deviation record of the fix pass, the build Skill's order to
  close a reopened unit: `2026-12-23-build-TOOL-aLighterUnit-4-deviation-17`.

## 10. Reuse audit

The seam is the pass kind M6 already has, "a review's fixes folded in", with the deviation record and its cause
`review finding`. The hosted closing review of the build Skill already runs a blocker's fix as such a pass. No new record,
flag or key is needed. For the one exit named in section 4 no existing seam fits: every route of `verb_review` there refuses, and the driver's repair is
handed off. No scout ran
for this build. The recall query of 2026-12-23 returned TOOL-aCountedHours-1 and TOOL-aCountedHours-17, which hold the ruling,
and an older proposal to fold the minors in the aMeasuredDrag performance review.

Recall terms used: fix pass, promote, minors batch, spec horizon, parents, in flight, MISSING, records commit, fold,
attribution, trailer, status header, hand-back
