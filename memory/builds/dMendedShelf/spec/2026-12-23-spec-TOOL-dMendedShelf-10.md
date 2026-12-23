# TOOL-dMendedShelf-10 — the tier2-review prompts keep the tokens their readers join on, and the suite reaches its floor

**Status:** CLOSED · rev-4 · 2026-12-24 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes TOOL-aTetheredBrood-32 TOOL-dBoundRoles-105

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedShelf-10-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedShelf-10-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dMendedShelf-10-deviation-21.md](../build/2026-12-23-build-TOOL-dMendedShelf-10-deviation-21.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-10-deviation-22.md](../build/2026-12-23-build-TOOL-dMendedShelf-10-deviation-22.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-10-deviation-23.md](../build/2026-12-23-build-TOOL-dMendedShelf-10-deviation-23.md) | deviation | — |
| [2026-12-24-build-TOOL-dMendedShelf-10-change-1.md](../build/2026-12-24-build-TOOL-dMendedShelf-10-change-1.md) | change | — |
| [2026-12-24-build-TOOL-dMendedShelf-10-change-2.md](../build/2026-12-24-build-TOOL-dMendedShelf-10-change-2.md) | change | — |
| [2026-12-24-build-TOOL-dMendedShelf-10-change-3.md](../build/2026-12-24-build-TOOL-dMendedShelf-10-change-3.md) | change | — |
| [2026-12-24-build-TOOL-dMendedShelf-10-change-4.md](../build/2026-12-24-build-TOOL-dMendedShelf-10-change-4.md) | change | — |
| [2026-12-24-build-TOOL-dMendedShelf-10-deviation-31.md](../build/2026-12-24-build-TOOL-dMendedShelf-10-deviation-31.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-11 |
| [2026-12-23-prompt-TOOL-dMendedShelf-10-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-10-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-10-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-10-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-10-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-10-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-10-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-10-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-10-bar-fix-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-10-bar-fix-brief.md) | research | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-10-fold.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-10-fold.md) | research | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-10-revision.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-10-revision.md) | research | — |
| [2026-12-24-prompt-TOOL-dMendedShelf-10-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dMendedShelf-10-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dMendedShelf-10-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dMendedShelf-10-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dMendedShelf-10-fold-2.md](../prompts/2026-12-24-prompt-TOOL-dMendedShelf-10-fold-2.md) | research | — |
| [2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-11 |
| [2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The tier2-review self-test fails 18 arms and runs 632 assertions under a floor of 640, PINNED to held
run 51049694464. The largest cause read so far is in the shipped prompts. `TOOL-dWellOiledMachine-968`
moved every agent prompt into rendered rows and gave many rows a code span around one word, and one
of those spans splits the `C<n>` label the harness parses back out of a finding. This unit restores
the tokens the harness and its arms read, documents the one undocumented argument, and brings the passed
count to the floor.

## 2. Scope (IN)

- **S0** — The pass runs §8 F1's probe first, before any edit, and records each failing arm's class
  and each missing block's location in the unit's acceptance ledger. S1 and S3 then take each arm by
  the class the probe printed for it: span-caused, another cause, or a block stranded. Observed by
  AC4.
- **S1** — Every rendered prompt row whose code span splits or wraps a token a reader joins on renders
  that token whole, as §8 F2's answer (a) says. The token set is the checklist label `C<n>`, the RUN
  INTEGRITY lead words `Intensity`, `optIn` and `preset`, and the token of each further arm F1
  classes span-caused. This unit's edit is the re-worded rows §4 "The re-worded rows" names. Each
  row that holds another word moves its span to that word. The checklist item row holds no other
  word, and a span on any word of the three fold-subject rows breaks the fold line. So those four
  rows leave the rows, as §8 F3 decides and §4 "The re-worded rows" names, and the template composes
  their lines. Observed by AC1, AC2 and AC5.
- **S2** — The args header of `tools/workflows/tier2-review.template.js` documents `returns` as a
  `name:` key, the field `readKeptReturn` reads off `a` since `TOOL-dWellOiledMachine-8`. Observed by
  AC3.
- **S3** — Each arm F1 classes as another cause is fixed at the value F1 locates. No block or exit
  moves, because no block is stranded. The held run printed 632 passed and 18 failed, 650 run,
  PINNED to held run 51049694464. The floor reads the passed figure off the summary line
  (`tools/workflows/tier2-review.test.sh@2e7126e6:4175`), so an arm that runs and fails counts as
  missing, and the 18 arms passing bring the count to 650. A cause F1 locates outside
  `tools/workflows/` and `tools/playbook/` is not fixed here: the pass hands back naming the file.
  Where F1 classes no arm as another cause, S3 holds S2 alone. Observed by AC4.
- **S4** — The render `tools/workflows/tier2-review.js` is re-rendered from the template and the rows,
  as the kit's render does. Observed by AC1.

## 3. Non-goals (OUT)

- Lowering the floor `FLOOR_ASSERTIONS=640`, or rewriting an arm's needle to the spanned text where
  the span breaks a reader. An arm moves only where a recorded unit changed what it pins on purpose.
- The instruction-unit grammar of `tools/playbook/`. F2's answer (a) keeps it.
- Spans that sit on prose no reader or arm joins on; they stay as `TOOL-dWellOiledMachine-968` placed
  them.
- The arms `TOOL-dWellOiledMachine-968` re-pointed to spanned text. They stay as they are.
- The playbook kit's render. It stays as it is, and it gains no strip of an F3 span from the harness
  prompts it writes: F2's (c) is declined.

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
preset arms read those lines. F1's probe says whether each is red for the span alone.

### The re-worded rows

F2 is resolved as (a). This unit re-words the rows of `tools/workflows/instructions.toml` that hold a
reader's token, and moves no arm. A row with another word moves its code span off the token, onto
the first other word whose span leaves every arm green. That is R4's own rule, with the reader's
tokens and the arms' needles left out of the words it may pick. No word changes, the row keeps its
type `constraint`, and the moved span is still the value `#VALUE_RE` reads
(`tools/playbook/instruction_units.py@3fd0c973:193`).

- `unit.harness.tier2-review.synth-light.p1`, `` `Intensity`: light `` at
  `tools/workflows/instructions.toml@74f0549d:1955`.
- `unit.harness.tier2-review.synth-optin.p1`, `` `optIn`: `` at `:1944`.
- `unit.harness.tier2-review.synth-preset.p1`, `` `preset`: `` at `:1900`.
- Each further row whose token F1 classes span-caused, moved the same way and named in the ledger.
  The exception is a row where a span on any word reds an arm. It leaves the rows instead, as the
  fold-subject rows below do.

The checklist item row `unit.harness.tier2-review.checklist-item.p1` (`:848`) holds no word but `C`,
so (a) would re-type it, but no statement type admits its text with no span. A `constraint` needs a
digit or a code span by `#VALUE_RE`, and a `definition` needs ` — ` by `#DEFINITION_RE`
(`tools/playbook/instruction_units.py@3fd0c973:192`). A `directive` opens with a modal, a `pointer`
with a trigger, and a `fact` or `policy-value` carries no text
(`tools/playbook/instruction_units.py#check_statement`). An `adopter-rule` holds only at level 0 or
the role level (`tools/playbook/instruction_units.py@3fd0c973:225`), and the row is level 6. §8 F3
decides it as (a): the row leaves the rows. The pass deletes the row and its section
`## harness.tier2-review.checklist-item` of the harness-prompt template
(`tools/playbook/templates/harness-prompt.template.md@eb84e9eb:232`). The template composes each
item line as `C` and its number, a space and its text, into the `share-items` slot of
`harness.tier2-review.checklist-share`. That is the slot its call at
`tools/workflows/tier2-review.template.js@9dddcdce:3017` already fills. Each item renders as the
one line `C<n> <text>`. The BASE section also rendered the item's `n` and `text` slots on two
lines after it (`tools/workflows/tier2-review.template.js@9dddcdce:139`), so a finder prompt held
each item's text twice. Those lines go with the section. The arms that read `C<n> `
(`tools/workflows/tier2-review.test.sh@2e7126e6:1418` and `:1594`) read the label whole. The
checklist-split arms and the intensity checklist arm, which count each item exactly once in a finder
prompt, now find it once.

The three fold-subject rows go the same way, F3's (a) applied to three more rows. They are
`unit.harness.tier2-review.fold-subject-none.p1`, `unit.harness.tier2-review.fold-subject-same.p1`
and `unit.harness.tier2-review.fold-subject-diff.p1`
(`tools/workflows/instructions.toml@74f0549d:451`, `:462` and `:473`). F1 classes the fold arm
span-caused, and the arm compares each subject line byte for byte
(`tools/workflows/tier2-review.test.sh@2e7126e6:2307`), so a span on any of the rows' words reds it.
With no span the rows carry no digit, no em dash, no modal and no trigger, so no statement type
admits them. That is the case F3 decided for the checklist item row. The pass deletes the three rows
and their sections of the harness-prompt template
(`tools/playbook/templates/harness-prompt.template.md@eb84e9eb:87`, `:91` and `:95`). The template
composes each subject line into the `subjects` slot of `harness.tier2-review.round-fold`, the slot
its call at `tools/workflows/tier2-review.template.js@9dddcdce:3270` already fills from those rows.

### The other causes

The args-header arm names `returns` missing. Its read is `readKeptReturn`
(`tools/workflows/tier2-review.template.js@9dddcdce:2039`). The spec-evidence, fold and lens-yield
arms are not yet traced to a cause. F1's probe traces them first, and each holds one of its
classes. A span-caused arm joins "The re-worded rows". An arm of another cause is fixed at the value
the probe locates. The eight missing assertions are no stranded block, as S3 says: they are the
eighteen reds, read against a floor of passed assertions. The ledger records each class before the
fix that follows it.

### Files touched (estimate)

- `tools/workflows/instructions.toml` — the re-worded rows §4 names, and the deletion of the
  checklist item row and the three fold-subject rows
- `tools/playbook/templates/harness-prompt.template.md` — the deletion of those four rows' sections
- `tools/workflows/tier2-review.template.js` — the composed item and subject lines, S2, S3's fixes,
  and its `version:` as the kit epoch leg asks
- `tools/workflows/tier2-review.js` — S4's render
- `tools/workflows/tier2-review.test.sh` — only where F1 finds a block stranded by the suite itself
- any other file of the workflows or playbook kit that holds a cause F1 locates, named in the
  ledger with the legs that guard it
- the unit's change records 1 to 4, one per instruction unit S1 deletes: the checklist item row and
  the three fold-subject rows. They are build records, not shipped files. Each has Action `remove`
  and Successor `none`. They are the witness the step gate's unit class reads
  (`tools/playbook/pins.py#read_change_successors`). A `[[retired]]` row admits only an entry or
  step id, so it cannot name a unit tag.

## 5. Production-readiness checklist

- security — N/A: prompt text and an argument's documentation; no write path or surface.
- perf / scale — N/A: no spawn is added.
- error / empty / loading states — an unrendered row reds the kit's render check as today.
- observability — the review key moves for every spec-kind and diff-kind run whose prompt text moves,
  so the first review after the unit re-runs rather than resuming.
- risks — a moved span may red `#check_statement` or `#check_one_fact` of the playbook kit, which AC5
  observes. Composing the item line in the template puts a line outside the rows. If a playbook kit
  check reds that line, or reds the deleted row's tag, the pass hands back naming the check.
- testing — AC1, AC2 and AC4 run the failing arms through the suite's own harness loader, seen red at
  BASE.
- migration — N/A: no stored shape moves.
- user docs — N/A: no page names the prompt bytes.

## 6. Acceptance criteria

- **AC1** — When a probe runs a review through the suite's `runReview` loader with the checklist
  `- CLA1X`, each `find:` prompt holding the item has a line that opens `C1 CLA1X`. At BASE it opens
  `` `C`1 CLA1X ``. When `grep -c "checklist-item"` runs over `tools/workflows/instructions.toml`,
  `tools/playbook/templates/harness-prompt.template.md`, `tools/workflows/tier2-review.template.js`
  and `tools/workflows/tier2-review.js`, each prints `0`.
  Red when: the label is still split by a span, or the deleted key still stands in a file.
- **AC2** — When the checklist, intensity, optIn and preset arms of the suite run alone through its
  `runReview` loader under a probe, each prints `ok`, and so does each further arm F1 classes
  span-caused. At BASE each prints `FAIL`.
  Red when: a reader's token is still rendered with a span inside or around it.
- **AC3** — When `grep -n "returns:" tools/workflows/tier2-review.template.js` runs, the args header
  holds a `returns:` key naming the kept-return map.
  Red when: the arm still names `returns` missing.
- **AC4** — When the unit's acceptance ledger is read, it names each of the 18 arms with the class
  F1's probe printed for it, recorded before the fix's commit, and the probe that observed it pass. It
  names each stranded block with the exit or throw it was located at. For each class, an arm of that
  class passes, whether span-caused, another cause, or stranded, and it names the blocks that now
  reach the count `FLOOR_ASSERTIONS` holds. A cause located outside the kits S3 names is listed with
  its hand-back.
  Red when: an arm is closed with no observed pass or no recorded class, or the count is met by
  lowering the floor.
  permission: the whole suite's count is observed at the close, not in the pass.
- **AC5** — When `python3 tools/playbook/instruction_units.py grammar` and
  `python3 tools/playbook/instruction_units.py one-fact` run, each red line count is `0`, and no line
  names a re-worded row's tag. At BASE with the checklist item's span removed and no other edit,
  its row reds `a constraint carries no value`.
  Red when: a re-worded row reds the statement grammar or one-fact.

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
  - RESOLVED (agent, 2026-12-23, delegated): as recommended. The probe runs first in the pass, and each
    arm's class goes to the acceptance ledger. §2 S0, S1 and S3, §4 and §6 AC2 and AC4 hold for each
    of its three classes.
    options: (probe-first) · pick: (probe-first) · admitted-by: principle.p18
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
  - RESOLVED (agent, 2026-12-23, delegated): (a). It keeps R4's grammar and moves no arm and no second
    kit's render. (b) teaches every reader a split label, and (c) moves every harness's prompt bytes.
    §4 "The re-worded rows" is the design, and §3 keeps the re-pointed arms and the render as they are.
    options: (a) · pick: (a) · admitted-by: principle.p18
- **F3** — How does (a) re-type the checklist item row, whose only word is the label, when no
  statement type admits its text with no span (§4 "The re-worded rows")?
  - (a) Delete the row and its harness-prompt section, and have the template compose each item line
    into the `share-items` slot it already fills. The line keeps BASE's bytes less the span, so no
    arm and no reader moves, and every remaining row keeps R4's grammar.
  - (b) Re-word the row as a `definition`, `C{n} — {text}`. The class reader still joins, but the
    arms that read `C<n> ` followed by the item's text move, which F2's (a) was picked to avoid.
  - Recommendation: (a). It is the only option that holds every reason F2's (a) was picked for.
  - RESOLVED (agent, 2026-12-23, delegated): (a), under F2's delegated pick, whose stated reasons only
    it keeps.
    options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §2 §3 §4 §5 §6 §8 §10 · revised by `2026-12-23-prompt-TOOL-dMendedShelf-10-revision`.
  F1 is resolved as recommended. Its probe runs first and its classes go to the ledger, as S0 says,
  and S1, S3, §4, AC2 and AC4 now hold for each class. F2 is resolved as (a). §2 and §4 name the
  re-worded rows and §4 lists their files. §3 keeps the arms 968 re-pointed and the render as they
  are. F3 is added and resolved as (a), because no statement type admits the checklist item row with
  no span. AC1 now observes the composed line, and AC5 observes the playbook kit's grammar.
- rev-3 · 2026-12-23 · §1 · §2 S1 · S3 · §4 The re-worded rows · §4 The other causes · §4 Files
  touched · folds `2026-12-23-build-TOOL-dMendedShelf-10-deviation-21`,
  `2026-12-23-build-TOOL-dMendedShelf-10-deviation-22` and
  `2026-12-23-build-TOOL-dMendedShelf-10-deviation-23`. The three fold-subject rows leave the rows
  with their sections, and the template composes each subject line into the `subjects` slot of
  `harness.tier2-review.round-fold`. The composed checklist item is the one line `C<n> <text>`, and
  the slot lines that repeated its text are gone. No block is stranded: the floor reads the passed
  count, so the 18 reds are the 8 missing, and S3 moves no exit. §1, S1, "The other causes" and Files
  touched restate the same facts.
- rev-4 · 2026-12-24 · §4 Files touched · folds `2026-12-24-build-TOOL-dMendedShelf-10-deviation-31`.
  Files touched now names the four change records, Action `remove` and Successor `none`, one per
  deleted unit, that witness those units for the step gate's unit class.

## 10. Reuse audit

No existing seam fits beyond the rows and the template this unit re-spells. The render is the kit's
own render, and the label reader at the template's class join is read and left unchanged under F2's
answer. The checklist item line reuses the `share-items` slot of
`harness.tier2-review.checklist-share`, which already carries the joined item lines. No reuse scout
record exists for this build, and the recall probe returned only the held-red ask filings, which is
the evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`
