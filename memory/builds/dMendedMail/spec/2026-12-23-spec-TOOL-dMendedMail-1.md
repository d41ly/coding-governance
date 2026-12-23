# TOOL-dMendedMail-1 — the loop fixtures' foreign builds take grammar slugs from one source

**Status:** CLOSED · rev-4 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · order 1 · closes TOOL-dWellOiledMachine-1018 TOOL-aTetheredBrood-30 TOOL-dBoundRoles-102 · advances TOOL-aTetheredBrood-27 TOOL-dBoundRoles-98 TOOL-aTetheredBrood-31

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-build-TOOL-dMendedMail-1-deviation-9.md](../build/2026-12-23-build-TOOL-dMendedMail-1-deviation-9.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-6-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-6-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

The loop kit's mail fixtures name their foreign builds `fy`, `fz`, `dA` and `dB`, and none of them
is a slug under the derived slug grammar. So the driver's mailbox reader drops every ref those
builds sit on, and the recipient check refuses `build:dA`. This unit renames the four to grammar
slugs, declared once in `tools/loop/loop_transition.py`. The position, transition and claim mail
plants then read the mail they plant.

## 2. Scope (IN)

- **S1** — `tools/loop/loop_transition.py` declares the fixtures' foreign builds once, in the
  constant block beside `FX_BUILD`. `FX_SENDER = "fYew"` replaces `fy` and `FX_SECOND_SENDER = "fZed"`
  replaces `fz`. `FX_DEPENDENTS` becomes `("dAnt", "dBee")` in place of `("dA", "dB")`. No other
  line in the loop kit spells any of these slugs. Observed by AC2, AC3 and AC24.
- **S2** — `tools/loop/position.py` imports `FX_SENDER` and `FX_SECOND_SENDER` from
  `loop_transition`, on the import it already makes from that module. `FX_OPEN_MAIL`, `FX_FORGED_MAIL`,
  `FX_MAIL`, `FX_OPEN_LINES`, the `mail-amendments` line in `check_mail_plant` and the `PLANTS`
  descriptions derive the sender from those constants. The ref, the record's `build` and each owed
  line all derive it. `9x` stays a literal. Observed by AC1, AC4, AC5, AC6 and AC7.
- **S3** — In `tools/loop/loop_transition.py` every code use of the old four derives from S1's
  constants. That covers `FX_QUESTION` and `FX_ACK` and the parent spec path the `acks-confirmed`,
  `acks-takeover` and `chain-two-dependents` plants commit. It also covers the interface listing
  path, every `write_notice` call, `check_stood_in`, and the `ids` keys, which spell the second
  sender's messages `second confirmed`, `second changed` and `second question`. It covers the case
  table's owed lines and the `PLANTS` descriptions too. Observed by AC1, AC8 through AC24.
- **S4** — `tools/loop/claim.py`'s `mail-held` plant imports `FX_SENDER` beside the
  `render_fixture_mail` it already imports from `loop_transition`. It writes its question on
  `refs/gov/mail/<FX_SENDER>/z/s-other` from that build. Observed by AC1, AC3 and AC25.
- **S5** — The prose that names these builds gives their role, not their slug. That covers the
  module docstring of `tools/loop/loop_transition.py`, the comments of the three files and the
  `tools/loop/README.md` row about the sent read. The role words are the sender, the second sender
  and the first and second dependents. Observed by AC1 and AC2.

## 3. Non-goals (OUT)

- Any change to the slug grammar, to `tools/memory-tree/id_grammar.py`, or to the reader
  `tools/unattended/unattended.sh#read_mailbox` and its `check_slug_shape`. The fixture is the
  cause, and the grammar is the fact it conforms to. The brief excludes the grammar.
- The fixtures under `tools/unattended/` and `tools/runtime/` that also plant `fy`, which the brief
  names as non-goals.
- `skills/session-kickoff/card-store.fixture.sh`, which writes refs under `refs/gov/mail/fy/` too.
  It is a kickoff fixture outside the brief's items, and it is handed off below.
- The fixtures' own builds `tPos`, `tPar`, `tFix`, `tTwo`, `tDep` and `dRunAgain`, which already
  match the grammar.
- A plant-time check that every fixture slug matches the grammar. The plants already red when the
  reader drops their mail, as AC4 through AC23 observe at BASE, so the drop is not silent.
- The `render_edges` build dict of the notices plants, which is `TOOL-dMendedMail-2`. Also the
  session binding that a fixture's door writes need, which is `TOOL-dMendedMail-3`.
- A new suite arm, or a page under `help/`. The suites' own case tables already name every plant
  below, and no user-facing behaviour moves.

### Edges

- **hands-off** `TOOL-dMendedMail-2` — the four `notices-` plants raise `KeyError: 'relations'`
  before their first move, so this unit observes the renamed dependents only by AC2 and AC24. Those
  plants reaching the recipient check, and the renamed dependents passing it, are observed after
  that unit's `render_child_edges` lands.
- **hands-off** `TOOL-dMendedMail-3` — the claim fixture's lease write is refused `no-binding`
  before its mail read, so this unit observes the claim sender only by AC1, AC3 and AC25. Its AC11
  observes `mail-held` held over this rename, and its AC16 observes the four `notices-` plants held
  over this rename and unit 2's render. Once this rename lets each read its rows, the real ack post
  of `acks-landed`, `acks-confirmed`, `acks-superseded`, `acks-failed`, `acks-takeover`,
  `acks-withdrawn` and `chain-two-dependents` is refused `no-binding` at the door. So AC14 to AC18,
  AC20 and AC23 observe the read here. That unit's S4 binds `FX_SESSION` for the ack plants, and its
  AC17 to AC23 observe the seven held.
- **hands-off** external — `skills/session-kickoff/card-store.fixture.sh` plants `fy` on
  `refs/gov/mail/fy/z/s-other`. If its card suite reads that mail through the driver, it meets the
  same drop. No item of this build names it.

## 4. Design

### Evidence

Read at `e63f57de`. `tools/loop/position.py` is blob `b2a0028fabea`, `tools/loop/loop_transition.py`
is `548c1061a17c`, `tools/loop/claim.py` is `d1f131332ae4`, `tools/loop/README.md` is `17337a0e04ee`,
and `tools/unattended/unattended.sh` is `7de7ef2f72af`.

- `python tools/memory-tree/id_grammar.py --print slug-re` prints
  `^([a-z][A-Za-z]{2,}|[a-z]([A-Z][a-z]+){1,3})$`. `fy`, `fz`, `9x`, `dA` and `dB` fail it.
  `fYew`, `fZed`, `dAnt` and `dBee` match it, and no build folder under `memory/builds/` holds any
  of the four.
- `tools/unattended/unattended.sh#read_mailbox` keeps a cached ref only where the ref's slug segment
  passes `check_slug_shape`. It prints a row only where the record's `build` equals that segment.
  It applies no shape check of its own to the record's `build`.
- `tools/unattended/unattended.sh#check_mail_recipient` refuses `build:<x>` unless `x` passes
  `check_slug_shape`. That is the `'dA' is neither a build's slug nor a recipient` answer that
  `TOOL-dMendedMail-2`'s F1 records.
- `tools/loop/loop_transition.py#write_transition_plant` plants each foreign build's message on
  `refs/gov/mail/<build>/z/s-<n>`, through `write_fixture_gov_ref` and `render_fixture_mail`.
  `position.py` and `claim.py` import `render_fixture_mail` from it, so this module is the fixtures'
  shared source already.
- Each plant was run alone at `e63f57de` on node d. The four position mail plants exited 1 with
  `--mail-interrupts printed []`. Transition `mail-open` exited 0 and recorded, where its case row
  owes exit 1 and a refusal. Every `acks-` plant printed `state <id> · none` and MISSED.
  `chain-two-dependents` raised `'fy' is no build's slug`. Claim `mail-held` exited 1 on
  `lease not written — door — refused · ... · no-binding`, before any mail read.
- The rename was then tried on a scratch copy of `e63f57de`, with the four slugs replaced word for
  word in the four files, and each plant run alone (PINNED, node d, 2026-12-23). All four position
  mail plants held. Transition `mail-open`, `mail-disposed` and `mail-expired` printed their owed
  lines. `acks-later-key`, `acks-withdrawn-question`, `acks-no-session` and the three
  `acks-refused-` plants held. `acks-landed`, `acks-confirmed`, `acks-superseded`, `acks-failed`,
  `acks-takeover` and `acks-withdrawn` read their rows `open`, then exited 1, because each real ack
  post printed `door — refused · refs/gov/mail/tFix/a/s-notice · no-binding`.
  `chain-two-dependents` printed its sent read of 4 rows (PINNED, node d, 2026-12-23) and its
  refused `build:` read, then exited 1 on four acks exiting 2. `notices-two-dependents` still raised
  `KeyError: 'relations'`.

### The forged build, and `9x`

`mail-forged`'s record `s-6` carries the build `FX_SECOND_SENDER` on the sender's ref, so it fails
the check that compares a record's `build` with its ref. That build is a grammar slug, `fZed`. The
comment on `FX_FORGED_MAIL` says each record fails "one check of the driver's reader and no other".
Today a non-slug `fz` also fails only that check, because the reader never checks the shape of a
record's `build`. A grammar slug keeps that true if a later reader adds such a check. One constant
then serves both kits. In the transition plants the second sender writes refs of its own, and
those must pass `check_slug_shape` to be read at all. `9x` stays a literal: its ref segment fails
`check_slug_shape`, the one check that record exists for, and its `build` equals its segment.

### One source

S1's three constants live in the constant block that already holds `FX_BUILD`, `FX_DEPENDENT` and
`FX_DEPENDENTS`. That block becomes the one declaration of the loop fixtures' foreign builds.
`position.py` and `claim.py` already import from `loop_transition`, so they read the senders from
there and copy nothing. Every string that holds a slug is formed from the constant with `%`, the
style the case table already uses for `FX_BUILD` and `FX_DEPENDENTS`. Prose names a role so that
it cannot drift from the value.

### Alternatives rejected

- A literal rename across the three files. The new names would then sit in many places, and the
  next grammar change would strand them the way this one stranded `fy`.
- Keeping `fz` as a non-slug in `mail-forged`. It passes today, but the record would then fail two
  of the predicates the reader could grade, not one.

### Files touched (estimate)

- `tools/loop/loop_transition.py`
- `tools/loop/position.py`
- `tools/loop/claim.py`
- `tools/loop/README.md`

## 5. Acceptance criteria

Every command runs from the repository root, and each plant runs alone.

- **AC1** — When `git grep -nwE 'fy|fz|dA|dB' -- tools/loop/position.py tools/loop/loop_transition.py tools/loop/claim.py tools/loop/README.md`
  runs, it prints no line.
  Red when: any old slug survives, in code, a docstring, a comment or the README row.
- **AC2** — When `git grep -nwE 'fYew|fZed|dAnt|dBee' -- tools/loop` runs, it prints the
  `FX_SENDER`, `FX_SECOND_SENDER` and `FX_DEPENDENTS` lines of `tools/loop/loop_transition.py` and no
  others.
  Red when: a new slug is copied as a literal anywhere outside its one declaration.
- **AC3** — When
  `python -c "import re, subprocess, sys; sys.path.insert(0, sys.argv[1]); import loop_transition as t; r = subprocess.run([sys.executable, sys.argv[2], '--print', 'slug-re'], capture_output=True, text=True).stdout.strip(); print([s for s in (t.FX_SENDER, t.FX_SECOND_SENDER) if not re.fullmatch(r, s)])" tools/loop tools/memory-tree/id_grammar.py`
  runs, it prints `[]`.
  Red when: a sender fails the grammar `read_mailbox` reads its ref segment by. At BASE the command
  raises `AttributeError`, since no `FX_SENDER` is declared.
- **AC4** — When `python tools/loop/position.py --fixture --plant mail-open` runs, it exits 0 and
  prints `position: fixture · mail-open · held`, after `interrupt — mailbox · a1b2c3d4e5f6 question from fYew`.
  Red when: the sender's refs are dropped, as at BASE: exit 1, `--mail-interrupts printed []`.
- **AC5** — When `python tools/loop/position.py --fixture --plant mail-amendments` runs, it exits 0
  and prints `position: fixture · mail-amendments · held`.
  Red when: the `changed` row goes unread, as at BASE.
- **AC6** — When `python tools/loop/position.py --fixture --plant mail-refused` runs, it exits 0 and
  prints `position: fixture · mail-refused · held`.
  Red when: only the refused line prints and the two open lines are missing, as at BASE.
- **AC7** — When `python tools/loop/position.py --fixture --plant mail-forged` runs, it exits 0,
  prints `position: fixture · mail-forged · held`, and prints none of the forged ids `0a0b0c0d0e0f`,
  `1a1b1c1d1e1f` and `2a2b2c2d2e2f`.
  Red when: the open lines are missing, as at BASE, or a forged record passes the reader.
- **AC8** — When `python tools/loop/loop_transition.py --fixture --plant mail-open` runs, it exits 1
  and prints `refused — tFix · mail open a1b2c3d4e5f6` and `loop: fixture · commits unchanged`.
  Red when: B4 records past the open question, as at BASE: exit 0 and `commits changed`.
- **AC9** — When `python tools/loop/loop_transition.py --fixture --plant mail-disposed` runs, it
  exits 0 and prints `loop: fixture · record transition-1 · disposed a1b2c3d4e5f6` and a record line
  ending `State acked`.
  Red when: the question goes unread and the move disposes nothing.
- **AC10** — When `python tools/loop/loop_transition.py --fixture --plant mail-expired` runs, it
  exits 0 and prints a record line ending `State expired` and a trailer holding
  `disposed=a1b2c3d4e5f6`.
  Red when: the question goes unread, as at BASE: `disposed none`.
- **AC11** — When `python tools/loop/loop_transition.py --fixture --plant acks-refused-witness` runs,
  it exits 0 and prints `loop: fixture · acks-refused-witness · held` and
  `loop: fixture · state a1a2a3a4a5a6 · open`.
  Red when: the landed is unread, as at BASE: `state a1a2a3a4a5a6 · none`.
- **AC12** — When `python tools/loop/loop_transition.py --fixture --plant acks-refused-field` runs,
  it exits 0 and prints `loop: fixture · acks-refused-field · held` and
  `loop: fixture · state a1a2a3a4a5a6 · open`.
  Red when: the landed is unread, as at BASE.
- **AC13** — When `python tools/loop/loop_transition.py --fixture --plant acks-refused-scenario`
  runs, it exits 0 and prints `loop: fixture · acks-refused-scenario · held` and
  `loop: fixture · state a1a2a3a4a5a6 · open`.
  Red when: the landed is unread, as at BASE.
- **AC14** — When `python tools/loop/loop_transition.py --fixture --plant acks-landed` runs, it
  prints `loop: fixture · state a1a2a3a4a5a6 · open`: the driver reads the sender's landed.
  Red when: the sender's ref is dropped, as at BASE: `state a1a2a3a4a5a6 · none`.
  fixture: the plant's real ack is refused `no-binding` at the door, so it still exits 1 on this
  unit alone. Its held line is handed off, under section 3's Edges.
- **AC15** — When `python tools/loop/loop_transition.py --fixture --plant acks-confirmed` runs, it
  prints `loop: fixture · state c1c2c3c4c5c6 · open`.
  Red when: the sender's spec path or its `confirmed` ref is dropped, as at BASE: `· none`.
  fixture: as AC14.
- **AC16** — When `python tools/loop/loop_transition.py --fixture --plant acks-superseded` runs, it
  prints `loop: fixture · state f1f2f3f4f5f6 · open` and `refused — tFix · mail open `, and its
  miss line names the check run for the second sender, `fZed`.
  Red when: the check stood in runs for neither sender, as at BASE: `the check ran for []`.
  fixture: as AC14.
- **AC17** — When `python tools/loop/loop_transition.py --fixture --plant acks-failed` runs, it
  prints `loop: fixture · state b7b8b9b0b1b2 · open` and a `refused — tFix · mail ack not posted: `
  line naming the plant's `LookupError`.
  Red when: no landed is read, so no ack is called, as at BASE: `stderr read ''`.
  fixture: as AC14.
- **AC18** — When `python tools/loop/loop_transition.py --fixture --plant acks-takeover` runs, it
  prints `loop: fixture · chain · a precedes b · yes · first-seen swapped · yes`.
  Red when: the chain reads no row, as at BASE: `the chain read ['no', 'no']`.
  fixture: as AC14.
- **AC19** — When `python tools/loop/loop_transition.py --fixture --plant acks-later-key` runs, it
  exits 0 and prints `loop: fixture · acks-later-key · held` and `loop: fixture · acks none`.
  Red when: B4 is not refused, as at BASE: `the moves exited [0], owed [1]`.
- **AC20** — When `python tools/loop/loop_transition.py --fixture --plant acks-withdrawn` runs, it
  prints `refused — tFix · mail ack not posted: 9a9b9c9d9e9f`: the withdrawn is read and its ack
  called.
  Red when: the withdrawn is unread, as at BASE: `the acks are []`.
  fixture: as AC14.
- **AC21** — When `python tools/loop/loop_transition.py --fixture --plant acks-withdrawn-question`
  runs, it exits 0 and prints `loop: fixture · acks-withdrawn-question · held` and
  `loop: fixture · state 8a8b8c8d8e8f · open`.
  Red when: the second sender's question is unread, as at BASE: `state 8a8b8c8d8e8f · none`.
- **AC22** — When `python tools/loop/loop_transition.py --fixture --plant acks-no-session` runs, it
  exits 0 and prints `loop: fixture · acks-no-session · held` and a refusal naming `no session id`.
  Red when: the landed is unread, as at BASE: `the moves exited [0], owed [1]`.
- **AC23** — When `python tools/loop/loop_transition.py --fixture --plant chain-two-dependents` runs,
  it prints `loop: fixture · sent fYew · 4 row(s) · seq and after on 4` and a
  `loop: fixture · sent build:fYew · refused · ` line naming `'build:fYew' is no build's slug`.
  Red when: the sent read refuses the sender's slug, as at BASE: `ValueError` naming
  `'fy' is no build's slug`.
  fixture: as AC14; the four acks exit 2 at the door, so the plant exits 1 on this unit alone.
- **AC24** — When
  `python -c "import re, subprocess, sys; sys.path.insert(0, sys.argv[1]); import loop_transition as t; r = subprocess.run([sys.executable, sys.argv[2], '--print', 'slug-re'], capture_output=True, text=True).stdout.strip(); print(t.FX_DEPENDENTS, [s for s in t.FX_DEPENDENTS if not re.fullmatch(r, s)])" tools/loop tools/memory-tree/id_grammar.py`
  runs, it prints `('dAnt', 'dBee') []`.
  Red when: a dependent fails the grammar the driver's `check_mail_recipient` reads. At BASE it
  prints `('dA', 'dB') ['dA', 'dB']`.
- **AC25** — When `git grep -n 'FX_SENDER' -- tools/loop/claim.py` runs, it prints the import from
  `loop_transition` and the `mail-held` lines that form `refs/gov/mail/%s/z/s-other` and the
  record's build from `FX_SENDER`.
  Red when: the claim plant keeps its own literal sender, which AC2 also reds on.

## 6. Gates

`loop position fixtures` · `loop transition record` · `loop claim fixtures`

These three legs are held suites. They run only on the owner's typed `slow suites:` line, and
otherwise they are OWED. Their case tables already name every plant above, so no arm is added or
moved.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft, folding the driver's ruling on `TOOL-dMendedMail-2` F1
  option (b): `FX_DEPENDENTS` joins the rename, and AC24 to AC27 name the four `notices-` plants.
- rev-2 · 2026-12-23 · §3 · §4 · S1 S4 · AC3 AC14 AC15 AC16 AC17 AC18 AC19 AC20 AC23 AC24 AC25 ·
  the driver's correction for the check 49 cycle with `TOOL-dMendedMail-3`. Both consumes-from edges
  become hands-off edges. The old AC24 to AC28, which needed units 2 and 3, are removed; unit 3's
  AC11 and AC16 observe those plants. AC24 and AC25 are now observable on this unit alone. A
  scratch trial of the rename settled the door question: seven ack plants are refused `no-binding`,
  so their criteria observe the read and their held lines are handed to unit 3.
- rev-3 · 2026-12-23 · §3 · the external hand-off for the seven ack plants folds into the hands-off
  edge to `TOOL-dMendedMail-3`, whose rev-3 S4 binds their session and whose AC17 to AC23 observe
  them held.
- rev-4 · 2026-12-23 · §4 · folds `2026-12-23-build-TOOL-dMendedMail-1-deviation-9`, the pin on the
  row count of the sent read `chain-two-dependents` printed.

## 9. Reuse audit

The seam is the constant block of `tools/loop/loop_transition.py` that holds `FX_BUILD`,
`FX_DEPENDENT` and `FX_DEPENDENTS`, together with that module's `render_fixture_mail`. `position.py`
and `claim.py` already import from that module. The card's reuse field names `write_fixture_gov_ref`,
`run_fixture_git` and `render_fixture_mail`, and this unit keeps all three unchanged. No reuse scout
record of dMendedMail names this unit.

Recall terms used: fixture sender slug grammar mail ref read_mailbox check_slug_shape FX_DEPENDENTS
render_fixture_mail forged build recipient
