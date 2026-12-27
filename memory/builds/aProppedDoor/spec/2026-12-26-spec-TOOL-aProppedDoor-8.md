# TOOL-aProppedDoor-8 — the stop guard's refusals start again when the run makes a commit

**Status:** CLOSED · rev-2 · 2026-12-26 · node a · Tier-1 · base bafb40d4 · streams tooling · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-TOOL-aProppedDoor-8-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-aProppedDoor-8-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-TOOL-aProppedDoor-8-deviation-26.md](../build/2026-12-26-build-TOOL-aProppedDoor-8-deviation-26.md) | deviation | — |
| [2026-12-26-build-TOOL-aProppedDoor-8-deviation-27.md](../build/2026-12-26-build-TOOL-aProppedDoor-8-deviation-27.md) | deviation | — |
| [2026-12-26-build-TOOL-aProppedDoor-8-widen-7.md](../build/2026-12-26-build-TOOL-aProppedDoor-8-widen-7.md) | widen | — |
| [2026-12-27-build-TOOL-aProppedDoor-1-runlog-b6a97039.md](../build/2026-12-27-build-TOOL-aProppedDoor-1-runlog-b6a97039.md) | log | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 |
| [2026-12-26-prompt-TOOL-aProppedDoor-1-brief.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-brief.md) | research | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 |
| [2026-12-26-prompt-TOOL-aProppedDoor-1-spec-brief.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-1-spec-brief.md) | research | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 |
| [2026-12-26-prompt-TOOL-aProppedDoor-4-fold.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-4-fold.md) | research | TOOL-aProppedDoor-4 |
| [2026-12-26-prompt-TOOL-aProppedDoor-8-build-brief.md](../prompts/2026-12-26-prompt-TOOL-aProppedDoor-8-build-brief.md) | journal | — |
| [2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round1.md](../reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round1.md) | diff-review | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 |
| [2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round2.md](../reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round2.md) | diff-review | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 |
| [2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round3.md](../reviews/2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round3.md) | diff-review | TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 |

<!-- /gen:spec-records -->

## 1. Goal

The stop guard refuses a turn end six times per run and session, and then allows every one. A run that lasts weeks in
one session spends the six in its first hours and has no guard after that. This unit counts the refusals since the
run's last commit, so a run that goes on working keeps its guard, and a session that commits nothing still gets out.

## 2. Scope (IN)

- **S1** — `measureBlocks` in `tools/runtime/stop-guard.js` counts the session's refusals back to the last one made at
  another commit. Observed by AC1, AC2 and AC3.
- **S2** — Each line the guard writes to its log gains `head`, the commit the worktree stood on. Observed by AC1 and AC4.
- **S3** — Where the commit cannot be read, every refusal of the session counts, as today. Observed by AC4.
- **S4** — The texts that say "per run and session" say what is counted. Observed by AC5.

## 3. Non-goals (OUT)

- The bound, `STOP_GUARD_BLOCKS`: its value, its key and its default stay.
- The renewal in a new session, which stays.
- A stop while a background task runs, a held run and every other allowed stop. Their order in `checkStop` stays.
- The harness's own end of a turn after eight refusals in a row, which no hook can move.
- Any judgement of whether the commit was worth making.

## 4. Design

`checkSession` reads the worktree's commit once per bound stop, with
`git --git-dir=<the worktree's git dir> rev-parse --verify --quiet HEAD`, and gets an empty string where that fails. A
new `readHead(gitDir)` holds the call. The value goes into the log line as `head` and into the count.

`measureBlocks(sidecar, sessionId, head)` walks the session's `block` lines from the newest to the oldest. It stops at
the first whose `head` is a non-empty string other than the current one, and returns how many it passed. With an empty
`head` it never stops early and counts them all. A line written before this unit has no `head` and is counted, so a
session in flight at the change keeps its count until its next refusal after a commit.

| The session's refusals, oldest first | Commit now | Count |
|---|---|---|
| six at A | A | 6, so the stop is allowed |
| six at A | B | 0, so the stop is refused as 1 of 6 |
| six at A, two at B | B | 2 |
| six with no `head` | B | 6, as today |
| six with no `head`, one at A | B | 0 |

The commit is read, and not who made it. A merge into the run's branch renews the count too, and so does a reset, which
only a session trying to be refused longer would use. A worktree that is not on the run's branch never gets this far,
because its verdict is `ELSEWHERE` and the stop is allowed.

The guard cannot trap a dead session. A session that commits nothing stays at one commit, so it is let out after the
bound, as now. One that commits is not dead.

The seam is `measureBlocks`, the one place the count is derived, and the log it already reads. No other code reads the
count: the two readers of `blocks-exhausted` are arms of the guard's own suite.

### Texts

- the two comments in `tools/runtime/stop-guard.js` and its `NOTE` line on an undeclared key;
- the row of the key in `tools/unattended/PROTOCOL.template.md`, rendered into `memory/guides/UNATTENDED-PROTOCOL.md`,
  where "per run and session" becomes "between two commits". That has the same length, so the render keeps its size,
  and its size row stays, with 26 bytes free (PINNED 2026-12-26) before and after;
- the comment over the key in `tools/unattended/.unattended.conf.example` and in `.unattended.conf`;
- `help/runtime.md`, whose passage on the four packs gains one sentence on the bound and what renews it.

### Files touched (estimate)

- `tools/runtime/stop-guard.js`
- `tools/runtime/stop-guard.test.sh`
- `tools/unattended/PROTOCOL.template.md`
- `tools/unattended/.unattended.conf.example`
- `memory/guides/UNATTENDED-PROTOCOL.md`
- `memory/guides/SESSION-KICKOFF.md`
- `.unattended.conf`
- `help/runtime.md`
- `memory/project/shell-role.txt`
- `memory/map/generated/symbols.json`

`memory/guides/SESSION-KICKOFF.md` moves in its `last-audit` stamp alone, since its `watch:` line names
`.unattended.conf`. `help/runtime.md` is also in unit 7, and `memory/project/shell-role.txt` in unit 1, so a pass of
this unit does not run beside either of them.

The pass commit also holds records that the list leaves out: the widen record that the raised row of
`memory/project/shell-role.txt` names, the acceptance ledger that the brief asks for, the two deviation records, and
what the index generator renders from them.

An adopter with a blank conf gets the kit's bound of six, counted the new way. The kind of refusal is not new,
and at most six of them fall between two commits.

### Alternatives rejected

- **A higher bound.** A session that has died would be refused that many times more.
- **A renewal by the clock.** A session that waits on nothing would be refused for ever, a few times each hour.
- **The run record's `witness` fact.** It moves only when a verb of the driver records it, so a unit's own commit
  would not renew the count.

Recall terms used: stop-guard STOP_GUARD_BLOCKS blocks-exhausted sidecar measureBlocks run.py supervisor hosted-in-session host-act attended-judge owner-turn derive_attended app-notice

### Bug classes

- `staged-break-substitutes-a-synthetic-value` — a fixture whose `.git` holds no commit reads no `head`, so it tests
  the old count and not the new one
- `two-answers-to-one-question` — four texts state what the bound counts

## 5. Acceptance criteria

Each runs the hook by hand in a scratch repository with a real commit and a run record naming the session, as the
arms of its suite do.

- **AC1** — When six stops of one session are refused with `STOP_GUARD_BLOCKS="6"`, one commit is made, and a seventh
  stop comes, `stop-guard.js` refuses it, and its text reads `block 1/6`. The guard at `bafb40d4` allows that stop with
  `blocks-exhausted`.
  Red when: the count ignores `head`.
- **AC2** — When the six are refused and no commit follows, the seventh stop is allowed and its log line reads
  `blocks-exhausted`. So is every later one at that commit.
  Red when: an allowed stop resets the count.
- **AC3** — When `measureBlocks` is handed the five rows of section 4's table as log files, it returns 6, 0, 2, 6 and 0.
  Red when: lines at an older commit are summed with those at the current one.
- **AC4** — When the fixture's `.git` holds no commit, the log line's `head` is empty, and the stop after the bound is
  allowed.
  Red when: an unreadable commit is taken for a new one, and the guard never lets go.
- **AC5** — When `git grep -n 'per run and session' -- tools .unattended.conf memory/guides help` runs, it prints
  nothing, and `memory/guides/UNATTENDED-PROTOCOL.md` is no larger than its row in
  `tools/template-size-limits.txt`.
  Red when: the template is edited and its render or the conf comment is left.

## 6. Gates

The pass legs run after the unit, and the bar once at the close. The suite of the guard is held from the bar, and its
arm is observed by feeding the hook the same payloads.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `docs` · `kit/dogfood doc parity` · `kickoff-manifest ratchet` · `unattended protocol size` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `runtime selftest` · `recall floor` · `recall floor arms`

New arm: tools/runtime/stop-guard.test.sh · covers AC1 AC2 AC3 AC4 · beside its arm on the bound; staged by the count that ignores `head`, and by an empty `head` read as a new commit · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-26 · initial draft.
- rev-2 · 2026-12-26 · §4 Texts · §4 Files touched · fold: the room that the protocol's size row leaves, and the records
  and generated rows of the pass commit, as built, per 2026-12-26-build-TOOL-aProppedDoor-8-deviation-26,
  2026-12-26-build-TOOL-aProppedDoor-8-deviation-27.
