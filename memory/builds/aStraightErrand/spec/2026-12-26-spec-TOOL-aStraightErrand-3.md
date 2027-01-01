# TOOL-aStraightErrand-3 — the commit hook writes the Gov trailers ahead of the charter's

**Status:** CLOSED · rev-2 · 2026-12-26 · node a · Tier-1 · base 04dc1950 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-TOOL-aStraightErrand-1-design.md](../build/2026-12-26-build-TOOL-aStraightErrand-1-design.md) | research | TOOL-aStraightErrand-1 TOOL-aStraightErrand-2 |
| [2026-12-26-build-TOOL-aStraightErrand-3-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-aStraightErrand-3-1-acceptance-ledger.md) | log | — |
| [2027-01-01-build-TOOL-aStraightErrand-1-runlog-6787f76a.md](../build/2027-01-01-build-TOOL-aStraightErrand-1-runlog-6787f76a.md) | log | TOOL-aStraightErrand-1 TOOL-aStraightErrand-2 TOOL-aStraightErrand-8 |
| [2026-12-26-prompt-TOOL-aStraightErrand-3-1-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aStraightErrand-3-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aStraightErrand-3-2-builder.md](../prompts/2026-12-26-prompt-TOOL-aStraightErrand-3-2-builder.md) | log | — |
| [2026-12-26-review-TOOL-aStraightErrand-1-closing-diff-round1.md](../reviews/2026-12-26-review-TOOL-aStraightErrand-1-closing-diff-round1.md) | diff-review | TOOL-aStraightErrand-1 TOOL-aStraightErrand-2 |

<!-- /gen:spec-records -->

## 1. Goal

`.githooks/prepare-commit-msg` appends its `Gov-*` lines after the charter's trailer, and the run's
`--check-commit` refuses a message whose last line is not the charter's. So a commit made inside a run is
refused unless its author types the `Gov-Session` line. The hook writes its lines at the start of the
trailer block instead.

## 2. Scope (IN)

- **S1** — The hook's `git interpret-trailers` call gains `--where start`. Observed by AC1 and AC2.
- **S2** — The hook's header comment and `help/runtime.md` say where the lines go. Observed by AC3.

## 3. Non-goals (OUT)

- The attribution check in `tools/unattended/unattended.sh`, which is right and stays.
- Which lines are written, for whom, and the messages the hook leaves alone.
- The commit queue and the lander. The queue's `commit_keys.py#derive_trailered_message` already joins the
  lines ahead of the attribution trailer.

### Edges

none

## 4. Design

One option on the call that ends the hook: `git interpret-trailers --in-place --where start --if-exists
doNothing`. It is the form `unattended.sh#check_commit_message` already uses for its `Commit-Checked:` line,
for the same reason. A probe at writing time showed both cases: with a trailer block the new line opens it and
the charter's stays last, and with none the line becomes a block of its own.

Where the binding yields several `Gov-*` lines they come out in reverse order. Their readers go by key.

The edit adds no line of code to the hook, so its row in `memory/project/shell-role.txt` holds.

### Files touched (estimate)

- `.githooks/prepare-commit-msg`
- `tools/runtime/commit_keys.py`
- `help/runtime.md`

### Bug classes

- `trailer-parse-reads-only-the-final-block` — the lines must join the block the charter's trailer is in, not open one after it.

## 5. Acceptance criteria

- **AC1** — When `bash .githooks/prepare-commit-msg <file>` runs in a session bound `owner: yes`, over a message
  ending in `Pass:` and the charter's trailer, the file gains `Gov-Session:` above `Pass:`, and its last line is
  still the charter's.
  Red when: `--where start` is dropped and `Gov-Session:` is the last line.
- **AC2** — When the same `prepare-commit-msg` call reads a message with no trailer, `Gov-Session:` stands in
  a block of its own after the text. Over a message that already carries a `Gov-*` trailer, the file is
  unchanged byte for byte.
  Red when: the line lands inside the body, or a kept message moves.
- **AC3** — When `help/runtime.md` is searched at its `.githooks/prepare-commit-msg` bullet, it says that the
  lines go ahead of the other trailers, so the charter's stays last.
  Red when: the page still says the hook appends.

## 6. Gates

`commit-keys selftest` · `commit keys name their act` · `ratchet (both ways)` · `lexicon naming predicates` · `runtime session-binding fixtures` · `runtime workspace fixtures`

New arm: tools/runtime/commit_keys.py · covers AC1 · the `hooks` plant commits a message ending in the charter's trailer, with the option cut from the hook copy · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-26 · initial draft, from the design record of `TOOL-aStraightErrand-1`.
- rev-2 · 2026-12-26 · the header's order moves from 3 to 1, so that a commit made inside a run is admitted
  before unit 1's command makes one; §3 Edges stay none.
