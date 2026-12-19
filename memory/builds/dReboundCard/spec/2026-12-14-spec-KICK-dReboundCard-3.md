# KICK-dReboundCard-3 — route R5 names the staging remedy for an untracked brief, and an arm pins that a staged one appends

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base 8eb20618 · streams kickoff · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-KICK-dReboundCard-3-1-acceptance-ledger.md](../build/2026-12-14-build-KICK-dReboundCard-3-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-KICK-dReboundCard-3-deviation-5.md](../build/2026-12-14-build-KICK-dReboundCard-3-deviation-5.md) | deviation | — |
| [2026-12-14-build-KICK-dReboundCard-3-deviation-6.md](../build/2026-12-14-build-KICK-dReboundCard-3-deviation-6.md) | deviation | — |
| [2026-12-14-build-KICK-dReboundCard-3-widen-2.md](../build/2026-12-14-build-KICK-dReboundCard-3-widen-2.md) | widen | — |
| [2026-12-19-build-KICK-dReboundCard-1-runlog-325e112e.md](../build/2026-12-19-build-KICK-dReboundCard-1-runlog-325e112e.md) | log | KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-4 KICK-dReboundCard-5 |
| [2026-12-14-prompt-KICK-dReboundCard-1-brief.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-brief.md) | research | KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-4 |
| [2026-12-14-prompt-KICK-dReboundCard-1-spec-brief.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-spec-brief.md) | research | KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-4 |
| [2026-12-14-prompt-KICK-dReboundCard-3-1-prompt-writer.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-3-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-3-2-builder.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-3-2-builder.md) | log | — |
| [2026-12-19-prompt-KICK-dReboundCard-3-1-spec-writer.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-3-1-spec-writer.md) | log | — |
| [2026-12-19-prompt-KICK-dReboundCard-3-fold.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-3-fold.md) | research | — |
| [2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1.md](../reviews/2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1.md) | diff-review | KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-4 |

<!-- /gen:spec-records -->

## 1. Goal

A route whose brief is written but not in the index is refused by R5 with the command that admits
it, `git add -- <path>`, instead of a bare "is not a tracked file". A staged brief already appends,
and an arm pins that, so a later change cannot quietly demand a commit. This is item 2 of the brief
and acceptance A3.

## 2. Scope (IN)

- **S1** — R5's untracked arm in `check_card_route`: where the brief's path opens as a file in the
  tree the append runs in, the reason adds that it is there untracked and that `git add -- <path>`
  admits it. A path that opens as no file keeps BASE's words. Observed by AC1 and AC3.
- **S2** — R5's verdict is unchanged: a brief outside the index is still refused, exit 1, and the
  card is byte-identical. Observed by AC1.
- **S3** — A staged brief appends, as it does at BASE. Observed by AC2.
- **S4** — The comment above `check_card_route` says R5 opens the brief's path when it is untracked,
  and `help/orientation-card.md` gains one sentence saying a route's brief must be in the index,
  staged or committed, and that the refusal names the `git add` that admits an untracked one.
  Observed by AC4.
- **S5** — Two new arms in `skills/session-kickoff/manifest-check.test.sh`, the `New arm:` lines of
  §7. NOT OBSERVED by a criterion of §6: they are suite arms, observed by the main loop at the close.

## 3. Non-goals (OUT)

- No admission of an untracked brief. A route is read by the write gate and handed to subagents, so
  every line it names resolves in the index or nothing lands.
- No change to R4, which refuses an untracked spec the same way; its remedy is a separate unit if
  wanted.
- No change to what the tracked set is: `git ls-files` over the cited paths, which reads the index.
- No change to the brief skeleton `--brief-skeleton` prints.
- No edit of `tools/hooks/scratch-guard.js`, which a sibling session owns.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### What R5 reads today

`check_card_citations` builds the tracked set once per append with one `git ls-files -- <paths>`
into `$CARD_TMP/tracked` (`skills/session-kickoff/manifest-check.sh@3863d647:2317-2318`). With no
mode flag `git ls-files` lists the index, so a brief staged by `git add` is in the set and a brief
merely written is not. `check_card_route` reads that set as `T` in one awk over the body
(`skills/session-kickoff/manifest-check.sh#check_card_route`), and R5's two arms are
`if (!(brief in T)) out("R5", …, brief " is not a tracked file")` and the arm refusing a brief
outside the build's `prompts/` and `README.md`
(`skills/session-kickoff/manifest-check.sh@3863d647:2443-2444`). The refusal line is
`MANIFEST route R5 REFUSED — line <n>: - brief: <path> — <path> is not a tracked file; the shape is
what manifest-check.sh --brief-skeleton prints, and nothing was appended`, exit 1.

The orientation probed both cases at BASE in a scratch clone: a route naming an untracked brief
exited 1 with R5, and after `git add` the same route exited 0. So item 2's "staged in the same
commit" is admitted already, and what dFreeFlow's run lacked was the remedy.

### The change

R5's first arm reads, in the same awk:

1. `why` is `brief " is not a tracked file"`. The variable is not named `w`: awk variables are global
   to the program, and R4's H1 scan in the same `END` block splits a spec's line into an array `w`,
   so a string assigned to that name is fatal in GNU Awk.
2. `f` is `root "/" brief`, the path R4 already opens for a spec
   (`skills/session-kickoff/manifest-check.sh@3863d647:2424`). Where `(getline l < f) >= 0`, the
   path opens as a file: `close(f)`, and `why` gains `": it is in this tree untracked, and git add
   -- " brief " admits it"`.
3. `out("R5", bn, bs, why)`.

The refusal for a present, untracked brief therefore reads `… — <path> is not a tracked file: it is
in this tree untracked, and git add -- <path> admits it; the shape is what manifest-check.sh
--brief-skeleton prints, and nothing was appended`. It spawns nothing: awk opens one file, as R4
does for each unit's spec.

### What this does not check

- An ignored brief: `git add` refuses it without `-f`, and the remedy does not say so.
- A path naming a directory under an awk whose `getline` reads one. GNU Awk 5.4.0 on node d returns
  -1 for a directory and for a missing path and 0 for an empty file (PINNED, probed 2026-12-14), so
  there a directory keeps BASE's words; another awk is not promised to.
- That the staged brief is the one the session meant, or that it is committed before the push; the
  routed-commit limits are the push's question.

### Inventory

No identifier is minted.

### Files touched (estimate)

- `skills/session-kickoff/manifest-check.sh`
- `skills/session-kickoff/manifest-check.test.sh`
- `help/orientation-card.md`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp alone, since its `watch:` line names
  `skills/session-kickoff/manifest-check.sh`
- what `gen_build_index.py --write` re-renders, carried in the same pass commit because the
  pre-commit hygiene leg's check 9 refuses it without them: the units table, record count and records
  table of `memory/builds/dReboundCard/README.md`; this spec's generated records block; and the
  deviation-record count of
  `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md`

### Alternatives rejected

- Admitting a brief present in the worktree but outside the index. The write gate and the subagents
  read the route as naming tracked records, and a brief that is never staged would ride the card
  unrecorded.
- A shell `[ -f ]` test after the awk, keyed on R5's reason text. It couples a second reader to the
  wording of the first, where the awk already opens files for R4 (`[core]`).
- The append staging the brief itself. A checker that changes the index behind the session's back is
  a write the session did not ask for (`[security]`).

## 5. Production-readiness checklist

- security — no new write path. The arm opens a file under the tree's root by a path the route
  names; it reads nothing from it, and the path is already joined to `root` by R4 for specs.
- perf / scale — one file open on the refusal path only; an admitted route does no more work.
- error / empty / loading states — a path naming no file keeps BASE's words; an empty brief opens
  and gets the remedy.
- observability — the refusal names the path and the command that admits it.
- risks — a caller matching the refusal's exact BASE text past `tracked file` sees the new tail.
  The suite's R4 arm greps `is not a tracked file`, which still prints.
- testing — two new suite arms in `skills/session-kickoff/manifest-check.test.sh`; the criteria of §6
  run the unit's own checker over a scratch clone.
- migration — none.
- user docs — `help/orientation-card.md`.

## 6. Acceptance criteria

The fixture `F` is a scratch clone of this repository at the unit's commit, `A`. `MC` is `bash
skills/session-kickoff/manifest-check.sh`, run in `A`. A card is written by `MC --card --write
--session rb3 </dev/null`, and its `READY — none yet` line replaced by `sed -i` with `READY — dFreeFlow ·
node d · rb · base <A's HEAD> · Tier-2 · gates run-gates`, so R6 passes. `P` is the probe brief
`memory/builds/dFreeFlow/prompts/2026-12-14-prompt-rb3-probe.md`, written with one line and not
added. The body `R` is the four lines `## route`, `- build: dFreeFlow`, `- unit: TOOL-dFreeFlow-13 ·
spec memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-13.md` and `- brief: ` followed by
`P`. The build, the unit and its spec are tracked at both `8eb20618` and the unit's commit, so the
same fixture runs at BASE.

- **AC1** — When `MC --card --append --session rb3` reads `R` on stdin, it exits 1 and prints one
  line holding `route R5 REFUSED`, `is not a tracked file: it is in this tree untracked` and
  `git add -- ` followed by `P`; and the stored card is byte-identical by `cmp` with its copy taken
  before.
  Red when: the refusal names no remedy, which the same fixture at `8eb20618` prints.
  fixture: `F`, which the tree does not hold; the run builds it.
  cost: one local clone, one card write and one append, about a minute on node d.
- **AC2** — When `git -C A add -- P` has run and `MC --card --append --session rb3` reads `R`, it
  exits 0, prints a line opening `appended — `, and the stored card holds `- brief: ` followed by
  `P` once.
  Red when: R5 demands a committed brief, so the staged one is refused. The same fixture at
  `8eb20618` appends, so this criterion is a pin, green at BASE and at the tip, never red-first.
  fixture: `F`.
- **AC3** — When `P` is removed before AC1's append, the refusal line holds `is not a tracked file;`
  and does not hold `git add`.
  Red when: the remedy is printed for a path that names no file.
  fixture: `F`.
- **AC4** — When `git grep -n 'staged' -- help/orientation-card.md` runs, it prints the sentence
  saying a route's brief must be in the index, staged or committed; and `git grep -n 'git add --'
  -- skills/session-kickoff/manifest-check.sh` prints a line inside `check_card_route`.
  Red when: the page or the rule does not state the staging remedy.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `manifest-check self-test` · `scratch-guard self-test` · `kickoff-manifest ratchet` · `docs` · `recall floor` · `recall floor arms` · `chain-packet self-test`

`manifest-check self-test` holds the new arms. It is a slow suite, run only on the owner's typed
`slow suites:` opt-in, and warned owed without it; each new arm is observed by the direct check its
line names. `scratch-guard self-test` is the other suite whose guard names
`skills/session-kickoff/`, held alike. `kickoff-manifest ratchet` grades the re-stamped manifest.
`docs` grades the page. `recall floor` and `recall floor arms` are the legs whose guards name
`memory/`, which the re-stamp and the index re-renders touch. `chain-packet self-test` is the leg
whose guard names `memory/builds/dClosedLoop/build/`, where the as-built view is re-rendered.

New arm: skills/session-kickoff/manifest-check.test.sh · covers AC1 · in the KQ route block, a route over the clone's second worktree naming a brief written under the fixture build's `prompts/` and not added: refused by R5 naming `git add -- <path>`, the card byte-identical; red at `8eb20618`, whose refusal names no remedy · none
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC2 · the same brief after `git add` in that worktree: the route appends and the card names it; a pin, green at `8eb20618` and at the tip, never red-first, placed after the last arm that compares the card with its earlier copy, and unstaging and removing the brief after · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the spec brief
  `2026-12-14-prompt-KICK-dReboundCard-1-spec-brief`, unit 3, and the prompt record
  `2026-12-14-prompt-KICK-dReboundCard-1-brief`, acceptance A3, grounded at `8eb20618`.
- rev-2 · 2026-12-19 · §4 · §7 · folded the pass's deviation records: The change holds R5's reason in
  `why`, per `2026-12-14-build-KICK-dReboundCard-3-deviation-5`, and Files touched names the index
  re-renders the pass commit carries, per `2026-12-14-build-KICK-dReboundCard-3-deviation-6`;
  §7 gains `chain-packet self-test`, the leg whose guard one of those paths trips.

## 10. Reuse audit

The seams this unit extends: `skills/session-kickoff/manifest-check.sh#check_card_route`, whose R5
arm gains its remedy in the awk that already holds the tracked set; the file open R4 runs over
`root "/" <spec>` in the same awk, reused for the brief; and the tracked set
`skills/session-kickoff/manifest-check.sh#check_card_citations` builds, which already reads the
index. `python tools/codebase-map/reuse_lookup.py "route brief untracked refusal names git add
staging remedy"` ranked generic `git`, `refusal` and `remedy` names in other kits, none of them a
route rule; no existing seam fits beyond R5's own arm.
Recall terms used: route brief untracked refusal names git add staging remedy.
