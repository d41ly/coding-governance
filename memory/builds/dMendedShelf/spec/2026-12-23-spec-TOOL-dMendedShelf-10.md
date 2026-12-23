# TOOL-dMendedShelf-10 — the tier2-review prompts keep the tokens their readers join on, and the suite reaches its floor

**Status:** SPECCED · rev-1 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes TOOL-aTetheredBrood-32 TOOL-dBoundRoles-105

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The tier2-review self-test fails 18 arms and runs 632 assertions under a floor of 640, PINNED to held
run 51049694464. The largest cause read so far is in the shipped prompts. `TOOL-dWellOiledMachine-968`
moved every agent prompt into rendered rows and gave many rows a code span around one word, and one
of those spans splits the `C<n>` label the harness parses back out of a finding. This unit restores
the tokens the harness and its arms read, documents the one undocumented argument, and finds what
strands the missing assertions.

## 2. Scope (IN)

- **S1** — Every rendered prompt row whose code span splits or wraps a token a reader joins on renders
  that token whole. The token set is the checklist label `C<n>` and the RUN INTEGRITY lead words
  `Intensity`, `optIn` and `preset`, plus any F1 adds. How each row is re-spelled is §8 F2's answer.
  Observed by AC1 and AC2.
- **S2** — The args header of `tools/workflows/tier2-review.template.js` documents `returns` as a
  `name:` key, the field `readKeptReturn` reads off `a` since `TOOL-dWellOiledMachine-8`. Observed by
  AC3.
- **S3** — Each of the 18 arms F1 classes as caused elsewhere is fixed where F1 finds the cause, and
  each block F1 finds stranded past an early exit runs again, so the count reaches the floor. Observed
  by AC4.
- **S4** — The render `tools/workflows/tier2-review.js` is re-rendered from the template and the rows,
  as the kit's render does. Observed by AC1.

## 3. Non-goals (OUT)

- Lowering the floor `FLOOR_ASSERTIONS=640`, or rewriting an arm's needle to the spanned text where
  the span breaks a reader. An arm moves only where a recorded unit changed what it pins on purpose.
- The instruction-unit grammar of `tools/playbook/`, except as F2's answer takes it.
- Spans that sit on prose no reader or arm joins on; they stay as `TOOL-dWellOiledMachine-968` placed
  them.

### Edges

none

## 4. Design

### The spans

`TOOL-dWellOiledMachine-968` (commit `b774bfa3`, 2026-12-18) moved tier2-review's prompts into the
playbook kit's harness-prompt rows of `tools/workflows/instructions.toml`. Its rule R4 puts a code
span around the first word whose span leaves every arm green, and hands the unit back where none does
(`memory/builds/dWellOiledMachine/spec/2026-12-06-spec-TOOL-dWellOiledMachine-968.md`, R4). At BASE,
91 of the 185 `PROMPTS` texts in the template open with a spanned word, PINNED to blob `9dddcdce`.

The checklist item row reads `` `C`{n} {text} `` (`tools/workflows/instructions.toml@74f0549d:848`).
Its only word is `C`, so the span lands inside the label, and a finder reads `` `C`1 ``. The harness
reads a finding's class back with `/^\s*(?:\[C(\d+)\]|C(\d+))/`
(`tools/workflows/tier2-review.template.js@9dddcdce:3876`). A finding citing the label as the prompt
spells it is joined to no class. The checklist arms test the same `C<n> ` shape, so they red for the
reason a live review loses its class join.

The RUN INTEGRITY rows read `` `Intensity`: light ``, `` `optIn`: `` and `` `preset`: ``
(`tools/workflows/tier2-review.template.js@9dddcdce:937`, `:964` and `:986`). The intensity, optIn and
preset arms read those lines. Whether each is red for the span alone is F1's question.

### The other causes

The args-header arm names `returns` missing. Its read is `readKeptReturn`
(`tools/workflows/tier2-review.template.js@9dddcdce:2039`). The spec-evidence, fold and lens-yield
arms are not yet traced to a cause, and neither are the eight missing assertions. F1 traces them.

### Files touched (estimate)

- `tools/workflows/instructions.toml` — each row S1 re-spells
- `tools/workflows/tier2-review.template.js` — S2, S3's fixes, and its `version:` as the kit epoch leg
  asks
- `tools/workflows/tier2-review.js` — S4's render
- `tools/workflows/tier2-review.test.sh` — only where F1 finds a block stranded by the suite itself

## 5. Production-readiness checklist

- security — N/A: prompt text and an argument's documentation; no write path or surface.
- perf / scale — N/A: no spawn is added.
- error / empty / loading states — an unrendered row reds the kit's render check as today.
- observability — the review key moves for every spec-kind and diff-kind run whose prompt text moves,
  so the first review after the unit re-runs rather than resuming.
- risks — re-spelling a row may red `#check_statement` or `#check_one_fact` of the playbook kit, which
  is why F2 is the owner's.
- testing — AC1, AC2 and AC4 run the failing arms through the suite's own harness loader, seen red at
  BASE.
- migration — N/A: no stored shape moves.
- user docs — N/A: no page names the prompt bytes.

## 6. Acceptance criteria

- **AC1** — When a node probe loads the re-rendered `tools/workflows/tier2-review.js` and renders
  `harness.tier2-review.checklist-item` with `n` 1 and `text` `CLA1X`, the result opens `C1 CLA1X`. At
  BASE it opens `` `C`1 CLA1X ``.
  Red when: the label is still split by a span.
- **AC2** — When the checklist, intensity, optIn and preset arms of the suite run alone through its
  `runReview` loader under a probe, each prints `ok`. At BASE each prints `FAIL`.
  Red when: a reader's token is still rendered with a span inside or around it.
- **AC3** — When `grep -n "returns:" tools/workflows/tier2-review.template.js` runs, the args header
  holds a `returns:` key naming the kept-return map.
  Red when: the arm still names `returns` missing.
- **AC4** — When the unit's acceptance ledger is read, it names each of the 18 arms with its class
  from F1 and the probe that observed it pass, and names the blocks that now reach the count
  `FLOOR_ASSERTIONS` holds.
  Red when: an arm is closed with no observed pass, or the count is met by lowering the floor.
  permission: the whole suite's count is observed at the close, not in the pass.

## 7. Gates

`tier2-review self-test` · `spawn-guard self-test` · `verifier fan-out self-test` · `unattended-build self-test` · `review-join self-test` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `memory hygiene` · `writing practice (records and units)`

New arm: tools/workflows/tier2-review.test.sh · covers AC1 AC2 AC3 · the BASE rows and template, under which each listed arm prints FAIL · none

## 8. Open questions

- **FACT-QUESTION · F1** — For each of the 18 failing arms and the 8 missing assertions, is the cause a
  span from `TOOL-dWellOiledMachine-968`, an undocumented argument, or something else, and where?
  - Probe: run each failing arm alone through the suite's `runReview` loader at BASE, then again over
    a copy of the render with every F3 span removed from `PROMPTS`, and compare.
  - Decides: an arm green over the span-free copy is span-caused and joins S1; an arm red over both is
    another cause, located at the first value that differs from the arm's expectation. A block whose
    arms never print is stranded, located at the exit or throw before it.
  - Liveness: the span-free copy turns the checklist arms green, as AC1's BASE reading predicts, so
    the probe can split the population.
  - Recommendation: run it first in the pass and record each arm's class in the acceptance ledger.
- **F2** — How does a row render a reader's token whole, where `TOOL-dWellOiledMachine-968`'s R4 put a
  span on or around it?
  - (a) Re-word each such row so its span sits on another word, and re-type a row with no other word,
    the checklist item among them, so the playbook kit's statement checks pass with no span. This
    keeps R4's grammar and restores each token.
  - (b) Keep the spans, re-point the arms to the spanned text, and widen the harness's class reader to
    accept `` `C`<n> ``. The agent then still reads a split label, and every other reader of these
    lines has to learn it too.
  - (c) Have the playbook kit's render strip an F3 span from every harness prompt it writes. This
    restores the tokens everywhere, and it moves every harness's prompt bytes and review keys, and
    the arms `TOOL-dWellOiledMachine-968` re-pointed to spanned text.
  - Recommendation: (a). It satisfies S1 without moving any arm or a second kit's render, and it leaves
    the fewest follow-ups. It edits rows another build typed, so it is the owner's call.

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.

## 10. Reuse audit

No existing seam fits beyond the rows and the template this unit re-spells. The render is the kit's
own render, and the label reader at the template's class join is read and left unchanged under F2's
recommendation. No reuse scout record exists for this build, and the recall probe returned only the
held-red ask filings, which is the evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`
