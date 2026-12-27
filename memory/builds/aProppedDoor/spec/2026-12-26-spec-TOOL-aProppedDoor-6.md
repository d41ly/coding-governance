# TOOL-aProppedDoor-6 — a transcript line that is only an app notice is no owner turn

**Status:** CLOSED · rev-2 · 2026-12-26 · node a · Tier-1 · base bafb40d4 · streams tooling · order 1 · closes TOOL-dFurnishedOrders-74

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-TOOL-aProppedDoor-6-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-aProppedDoor-6-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-TOOL-aProppedDoor-6-deviation-1.md](../build/2026-12-26-build-TOOL-aProppedDoor-6-deviation-1.md) | deviation | — |
| [2026-12-27-build-TOOL-aProppedDoor-1-runlog-b6a97039.md](../build/2026-12-27-build-TOOL-aProppedDoor-1-runlog-b6a97039.md) | log | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8 |
| [2026-12-27-build-TOOL-aProppedDoor-1-seen-red.md](../build/2026-12-27-build-TOOL-aProppedDoor-1-seen-red.md) | journal | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-5 |
| [2026-12-26-prompt-TOOL-aProppedDoor-1-brief.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-brief.md) | research | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8 |
| [2026-12-26-prompt-TOOL-aProppedDoor-1-fold.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-fold.md) | research | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-5 TOOL-aProppedDoor-7 |
| [2026-12-26-prompt-TOOL-aProppedDoor-1-spec-brief.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-spec-brief.md) | research | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8 |
| [2026-12-26-prompt-TOOL-aProppedDoor-6-build-brief.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-6-build-brief.md) | journal | — |
| [2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round1.md](../reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round1.md) | diff-review | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8 |
| [2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round2.md](../reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round2.md) | diff-review | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8 |
| [2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round3.md](../reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round3.md) | diff-review | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8 |

<!-- /gen:spec-records -->

## 1. Goal

The desktop app writes a line into a session's transcript when a session it started ends a turn. The run-log
extractor reads that line as a turn the owner typed, so a run believes the owner is present and holds its questions
for him. This unit teaches the one classifier that a line made only of app notices is no owner turn.

## 2. Scope (IN)

- **S1** — `_derive_owner_class` in `tools/runlog/extract.py` answers None for a record with no origin whose whole
  text is app notices. A new `_check_app_notice` holds the rule. Observed by AC1, AC2 and AC3.
- **S2** — The rule of the README's section "How it reads" and the sentence in `help/roles.md` on when you attend
  name the app notice. Observed by AC5.
- **S3** — Every reader of the answer changes with it and none is edited; section 4 lists them. Observed by AC4.

## 3. Non-goals (OUT)

- The opening prompt that one session writes for another. It carries the agent's own words after the notice and no
  origin, and it still reads as a turn. Inside a run `--since` already leaves out the prompt that launched it.
- The two readers that split a transcript into turns, `scan_turns` in `tools/runlog/prose.py` and `scanTurnRecords`
  in `tools/hooks/format-guard.js`. They ask where a turn opens, and a notice does open one.
- Committed run logs. A landed record keeps the counts it was written with.
- `derive_attended` in `tools/roles/roles_lib.py`, whose rule is right once the turns it reads are.

## 4. Design

An app notice is a block `<system-reminder>…</system-reminder>` or `<side-sessions-event>…</side-sessions-event>`,
its opening tag with or without attributes. `_check_app_notice(text)` returns True when the text is one or more such
blocks with nothing but white space between, before and after them. It matches block after block from the start, and
returns False at the first character outside one. An empty text is no notice.

`_derive_owner_class` asks it last, where it would answer `candidate`. A record of human origin returns `human`
earlier, so the owner's words after a notice stay an owner turn. A block whose quoted text holds its own closing tag
ends early and leaves a rest, so that line stays an owner turn. This errs toward holding a question, never toward
deciding one for an owner who spoke.

Measured on node a over the transcripts of this repository's sessions, 480 records (PINNED 2026-12-26) carried no
origin and no meta flag. Of them 432 were notices whole. The 48 others were 40 openings that hold a notice and then
text, most of them the opening prompts of side sessions, and 8 slash commands or other text. None of the records of
human origin, 360 of them (PINNED 2026-12-26), was a notice whole. In the three sessions the
plan's report counts, the rule finds 110, 61 and 35 notices, which are its 206.

### Who reads the answer

| Reader | What changes |
|---|---|
| `scan_owner_turns` and `runlog.py turns` | a notice prints no line |
| `derive_attended`, and through it `handoff.py owner-question`, the driver's `--park`, `--dispatch` and `--close`, and `owner_items.py` | a notice no longer attends, so a run away from its owner answers by `run.on-owner-question` |
| the run model's turn positions and its idle gaps, in `tools/runlog/model.py` | a notice is not counted as an owner turn, and a gap beside one is judged |
| a run log written after this unit, by `tools/runlog/record.py` | its owner-turn counts fall |
| `extract_narration` | a notice is no longer printed as `owner` |

What this does not check: a keepalive whose own prompt is nothing but such a block, which would read as no turn. No
keepalive prompt here has that shape.

The seam is `_derive_owner_class`, the one classifier behind all five. The recall query of
`2026-12-26-spec-TOOL-aProppedDoor-8.md` covered this unit too and returned the ask as its first hit.

### Files touched (estimate)

- `tools/runlog/extract.py`
- `tools/runlog/selftest.py`
- `tools/runlog/README.md`
- `help/roles.md`

The symbol map needs no change. It was regenerated with `gen_map.py --write` and came out byte for byte the same, because
the one new function, `_check_app_notice`, is private and the map lists no private name. The pass commit does not hold it.

An adopter with a blank conf gets the same reading. The unit adds no refusal and no key.

### Bug classes

- `fixture-passes-by-finding-nothing` — a fixture whose notice carries an origin never reaches the new rule
- `inline-fence-swallows-the-rest-of-the-file` — the same shape in a regular expression: an open tag matched
  greedily would swallow the owner's words up to a later block

## 5. Acceptance criteria

- **AC1** — When `runlog.py turns` reads a transcript of three lines with no origin, a typed `go`, a line of one
  `<system-reminder>` block followed by one `<side-sessions-event>` block, and a line of two such pairs, it prints one
  `owner typed` line and `untimed 0`.
  Red when: the rule tests the first block alone, so the line of two pairs reads as a turn.
- **AC2** — When a line holds a notice and then the words `hold on`, `runlog.py turns` prints `owner typed` for it,
  with human origin and with none.
  Red when: a line that opens with the tag is a notice whatever follows it.
- **AC3** — When `runlog.py turns --session` reads the sessions `a0aa0907-f6ff-46c6-9278-55f9fa2d2160`,
  `05c6d9b7-85ad-490e-8e43-808b7607394e` and `3590dc8b-dbe1-4ae6-a729-bd2101afed30`, it prints 110, 61 and 35 fewer
  `owner` lines than the extractor of `bafb40d4` prints over the same files.
  Red when: the closing block of the app's line is not in the rule, and then nothing falls.
  fixture: the three transcripts are on node a only.
  figure: PINNED 2026-12-26, the notices each file held.
- **AC4** — When `handoff.py owner-question --kind fork --session <sid> --since <utc>` reads a transcript whose only
  line after `<utc>` is a notice, its source opens `away:`. With a typed line after that notice it reads
  `owner-turn typed at` that line's time.
  Red when: the notice still derives a turn, and the source names it.
- **AC5** — When `grep -n 'app notice' tools/runlog/README.md help/roles.md` runs, each file has a hit in the passage
  that says what counts as an owner turn.
  Red when: a page still says that any line without an origin is a turn.

## 6. Gates

The pass legs run after the unit, and the bar once at the close.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `docs` · `format-guard self-test` · `policy fixtures` · `recall floor` · `recall floor arms`

New arm: tools/runlog/selftest.py · covers AC1 AC2 · in `test_extract_turns`; staged by the rule taken out, and by a rule that reads the first tag alone · none
New arm: tools/runlog/selftest.py · covers none · in `test_extract_ac6_narration`, a notice line that the narration leaves out; staged by the rule taken out · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-26 · initial draft.
- rev-2 · 2026-12-26 · §4 Files touched · fold: the symbol map leaves the list, as built, per
  2026-12-26-build-TOOL-aProppedDoor-6-deviation-1.
