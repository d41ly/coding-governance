# Brief — dFreeFlow: builders that record a spec mismatch and keep building, and handoffs that point instead of copy

**Serves:** research TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4
**Caused-by:** TOOL-dFreeFlow-1

## The prompt

> Two serious issues exist in coding governance's workflow:
>
> * Builders must stop and hand back for any spec mismatch, even a typo or a count
> * the builder role's rules 600–900-line handoffs, rebuilt whenever the build's status card changes
>
> These two processes slow down almost every build for unclear benefit. Potentially more issues may exist that slow down the spec-builder-review flow from promptly delivering their work. Understand what the flaw is and architect an improvement that'll serve the same purpose but will not be a blocker or a build slowdown and will allow work to progress freely. Take into full account the changes that in-progress dClosedLoop build is bringing. Ask any number of questions to improve the outcome right now, at the start of this unattended build. Ensure this task is unambiguous, has clear definitions of done, set clear testing criteria, and out of scope items.

The prompt arrived as the `--prompt` value of `/unattended`; a trailing tab on its third line is dropped.

## Placement

request: 84197c0c612e
placed-utc: 2026-12-13T22:58:21Z
disposition: new
build: dFreeFlow
playbook: none
reason: A new tooling build. The request asks to fix the builder's hand-back and the size of its handoffs. The owner kept this separate from dClosedLoop. The words key to 84197c0c612e, and dFreeFlow is not at HEAD c9e179d5.
evidence: requests/84197c0c612e.md:1-6; memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md:8-35; memory/builds/dFreeFlow/README.md:32-40; tools/loop/scenarios.toml@b1d4f7a4:10-48
observations: 3
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
A builder that meets a mismatch with its spec records it as a typed deviation record in its own commit and keeps building, the owner reviewing the loosening and breaking ones at the close; a builder handoff names its spec by pinned blob instead of copying it, and neither copies nor pins the session card; and every further drag in the spec, build and review flow is measured from history, the clear ones fixed here.

### Items
1. Builders stop and hand back for any spec mismatch, even a typo or a count: every mismatch now proceeds under a recorded deviation, behind a new policy key `build.divergence` whose values keep today's hand-back reachable [planned TOOL-dFreeFlow-2 TOOL-dFreeFlow-3]
2. Builder handoffs of 500 to 840 lines, re-rendered whenever the session card changes: the spec handed by pinned reference, the card neither copied nor pinned [planned TOOL-dFreeFlow-4] (DERIVED: the census)
3. Other drags that may slow the spec, build and review flow: measured from history first, each with clear evidence and a contained fix added to this build as a unit, the rest filed as asks [planned TOOL-dFreeFlow-1]

### Acceptance
Definition of done:
- D1 Under `build.divergence: proceed-recorded`, the default, a builder handed a spec that misstates a path, a symbol, a count or a line commits its unit with one deviation record per mismatch, in dTrueNorth's record grammar, and returns `committed`; no spec revision and no re-dispatch happens before the commit.
- D2 Under `build.divergence: hand-back`, the same fixture returns `returned` as the base does, so today's behaviour stays one key away.
- D3 The deviation join covers every build's units, not only dClosedLoop's chain: a pass that departs from its spec with no deviation record reds at the close.
- D4 The close lists every deviation record whose Risk is loosening or breaking and files one ask per record naming the unit, the record and a revert recipe; it never refuses the landing for them. The spec writer folds the recorded deviations into the spec after the pass, as a records commit that blocks no builder.
- D5 A builder handoff carries its spec as a fact line naming `path@blob` and no spec content; the card's body is not copied in and its sha is not pinned; the spawn guard still refuses a spec blob that moved and a card that does not route the unit.
- D6 The drag census is a committed instrument under `build/` with its numbers and the sha it ran at; each further drag it ranks is a unit of this build or an ask, none unaccounted.
- D7 Docs under `help/`, the roles, hooks, unattended and memory-tree kit READMEs and the `gov-builder` role text state the new behaviour and its limits; the full bar is green and the work is on `origin/main` through `tools/push-main.sh`.

Testing criteria, each observed red on the base first where the base can show it, then green:
- T1 A fixture unit whose spec names a renamed path and a wrong criterion count: the base's builder contract allows only a hand-back; the new one commits with two deviation records, and `--check-commit` grades the commit.
- T2 The same fixture under `build.divergence: hand-back` returns `returned`, identical to the base.
- T3 A planted pass that departs from a non-chain build's spec with no deviation record: the base's join reports nothing; the new join reds it at the close, and the same pass with its record is green.
- T4 A planted loosening deviation: the close's wrap-up names it and files its ask, and the landing proceeds.
- T5 The largest recorded builder handoff's unit, `TOOL-aTetheredBrood-46`, re-rendered: its `## Task` section is at most 150 lines, against 793 today. (DERIVED: the census)
- T6 A rendered builder handoff, then a card append: the base's spawn guard refuses the spawn as moved; the new one admits it. Moving the spec's blob still refuses it.
- T7 The drag census re-run at its recorded sha prints identical numbers.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suites of every kit touched, each run directly as its kit documents and outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`).

### Non-goals
- The `deviation.approval` and `deviation.gate` policy keys, dDeclaredLoop, and every other deferred chain build's roster or design.
- Any dClosedLoop design record, its spec, or its clause ids.
- The deviation record's grammar, fields and closed sets, which dTrueNorth owns.
- Removing the hand-back route: it stays reachable under `build.divergence: hand-back`.
- The spec audit, the closing review protocol and the prompt-writer cycle, except where unit 1 measures a clear drag and the build adds a unit for it.
- Gate ceilings, held self-tests, Claude Code itself, and other repositories.

### Limitations
- dClosedLoop is the frame: the deviation record and its join are dTrueNorth's landed kind and module, extended here and never forked; dDeclaredLoop later inherits `build.divergence` as a separate key and owes nothing to this build.
- A builder still never edits a spec beyond its status header; a deviation is a record beside the spec, and the spec writer folds it after.
- The owner is absent during the run: a loosening or breaking deviation lands with its ask filed, and the owner's later review approves it or reverts the unit.
- Every unit editing a shipped kit is Tier-2, with its spec audited per the build method.
- No foreign build is counted on: a live build sharing a file is reconciled at the merge.

### Reuse
- The seams: `tools/memory-tree/deviation_join.py` and `build_records.py` (the record kind and its population), `tools/roles/handoff.py` (`derive_fact_key`, the `input:spec` and `card:` keys), `tools/roles/spawn-guard.js` (the moved-key re-derivation and the route rule), `tools/workflows/unattended-unit.js` (the `DIVERGENCE:` hand-back), `tools/roles/agents/gov-builder.agent.md`, `tools/policy/catalogue.toml`.
- Records: `TOOL-dTrueNorth-4`, `TOOL-dTrueNorth-6`, `TOOL-dBoundRoles-13`, `TOOL-dBoundRoles-17`, and the dClosedLoop research record `2026-10-19-build-PLAY-dClosedLoop-1-research-final-deviation.md`.
- Recall terms used: `divergence hand-back builder deviation record risk approval handoff card pin re-render spawn guard`.

## Drawn from the session

> Editorial (typo, count, moved line/path, missing files-touched record) and additive/stricter fixes proceed with a record; the spec writer re-audits changed sections after the build, never blocking. Loosening and breaking still hand back.
— agent, 2026-12-14, the first option of the question the owner answered "All proceed, owner reviews"

> No hand-back at all: every class proceeds with a record; loosening/breaking ones are surfaced to the owner at close for approval or revert.
— agent, 2026-12-14, the option the owner chose

> Hand the spec as path@blob (builder reads it; spawn guard still refuses a moved spec); drop the card body and its sha pin, keeping only the existing 'card routes this unit' check. Target: task section under ~150 lines, zero re-renders on card-only changes. (DERIVED: the census)
— agent, 2026-12-14, the option the owner chose

> Unit 1 measures from history (hand-backs by class, re-renders, spec-audit rounds, prompt-writer cycles, wait time per stage); any further drag with clear evidence and a contained fix joins the build as a unit; the rest are filed as asks.
— agent, 2026-12-14, the option the owner chose

> Add a builder-specific switch independent of `deviation.approval`, leaving dDeclaredLoop's design untouched.
— agent, 2026-12-14, the option the owner chose

## Owner confirmation

Asked: Builders currently hand back on ANY spec mismatch (247 divergence commits since Oct). dTrueNorth already landed a typed deviation record with a Risk field (Editorial / Additive-stricter / Loosening / Breaking). Which mismatches should a builder resolve itself, recording a deviation record in the same commit, instead of stopping?
Answer: All proceed, owner reviews

Asked: Builder handoffs reach 500-840 lines because the whole spec (~700 lines) and the whole session card are copied in as content and pinned by sha, so any card change forces a re-render (17 of 75 units re-rendered). How should the spec and card reach the builder? (DERIVED: the census)
Answer: Pin by reference (Recommended)

Asked: You suspect more slowdowns in the spec→build→review flow. How far should this build go beyond the two named issues?
Answer: Measure, then fix clear ones (Recommended)

Asked: The by-risk deviation policy key `deviation.approval` exists but is owned by deferred dDeclaredLoop, and dClosedLoop's rule is that no build waits on another. How should this build relate to it?
Answer: Separate mechanism
