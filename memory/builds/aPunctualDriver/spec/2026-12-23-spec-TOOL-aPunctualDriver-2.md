# TOOL-aPunctualDriver-2 — a dispatch writes the orientation card's route where the card does not route its build

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base 2199c446a0 · streams tooling · order 2 · closes TOOL-aCountedHours-7

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aPunctualDriver-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aPunctualDriver-1-agent-ledger.md) | log | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |
| [2026-12-23-build-TOOL-aPunctualDriver-2-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aPunctualDriver-2-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aPunctualDriver-2-deviation-2.md](../build/2026-12-23-build-TOOL-aPunctualDriver-2-deviation-2.md) | deviation | — |
| [2026-12-23-build-TOOL-aPunctualDriver-2-deviation-3.md](../build/2026-12-23-build-TOOL-aPunctualDriver-2-deviation-3.md) | deviation | — |
| [2026-12-23-build-TOOL-aPunctualDriver-2-deviation-4.md](../build/2026-12-23-build-TOOL-aPunctualDriver-2-deviation-4.md) | deviation | — |
| [2026-12-23-build-TOOL-aPunctualDriver-2-deviation-5.md](../build/2026-12-23-build-TOOL-aPunctualDriver-2-deviation-5.md) | deviation | — |
| [2026-12-23-build-TOOL-aPunctualDriver-2-research-card-and-deferred.md](../build/2026-12-23-build-TOOL-aPunctualDriver-2-research-card-and-deferred.md) | research | TOOL-aPunctualDriver-6 |
| [2026-12-23-build-TOOL-aPunctualDriver-2-widen-2.md](../build/2026-12-23-build-TOOL-aPunctualDriver-2-widen-2.md) | widen | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md) | research | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-fold.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-fold.md) | research | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-2-2-researcher.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-2-researcher.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-2-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-2-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-2-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-2-6-builder.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-6-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-2-7-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-7-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-2-8-builder.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-8-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-2-question.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-question.md) | research | TOOL-aPunctualDriver-6 |
| [2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md) | diff-review | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |
| [2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md) | diff-review | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |

<!-- /gen:spec-records -->

## 1. Goal

A run appends a route to the orientation card for every unit, though the write gate needs only one route per build. After
this unit `--dispatch` writes that one route itself, and a unit is built with no separate append.

## 2. Scope (IN)

- **S1** — A successful `--dispatch` ends by calling one new function, `write_card_route`. Where this tree's card does not
  route the build, it runs the kickoff check script's `--card --append` once, bounded. Observed by AC1.
- **S2** — Where the card routes the build already, nothing is run and nothing is printed. Observed by AC2.
- **S3** — A route that cannot be written costs one line. The dispatch stands and exits 0. Observed by AC3.
- **S4** — The brief skeleton, the verbs guide and the help page say when an append by hand is still owed. Observed by AC4.

## 3. Non-goals (OUT)

- A route line for each unit. The write gate admits a dispatched unit that the card does not list.
- Any change to the write gate, to the route rules or to the writer of the card.
- Step 2 of the build Skill's hosted build. An attended build has no run-state file, so it still appends for each unit.
- A spawn whose marker names an `item=` tag. Its unit must stand on the card, so that append stays by hand.
- A new refusal. The driver has one refusal site left under its ceiling, and unit 6 takes it. This unit adds none.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| A write is refused where the card's route names no unit. Past that, a buildable unit with a dispatch row in the routed build's run-state file is admitted | `tools/hooks/scratch-guard.js#checkRouted` |
| The route section ends at the next `## ` heading or at the READY line | `tools/hooks/scratch-guard.js#extractRouteUnits` |
| The card file's second line is `card-owner — <session> · <transcript>` | `skills/session-kickoff/manifest-check.sh#write_card_file` |
| A route needs a tracked spec, and a tracked brief that may be the build's README. A card that reads `READY — none yet` refuses it | `skills/session-kickoff/manifest-check.sh#check_card_route` |
| An appended route takes the place of the stored one | `skills/session-kickoff/manifest-check.sh#write_session_card` |
| The check script's path in this install, or the reason there is none | `tools/unattended/unattended.sh#resolve_kickoff_checker` |
| A bounded command gets no standard input | `tools/unattended/unattended.sh#init_bounded` |

### The function

`write_card_route <slug> <unit> <spec>` always returns 0. `verb_dispatch` calls it after its `dispatch effective` line, so
the row is staged first and a refused dispatch never reaches it.

1. **The test.** It reads `.claude/orientation-card.md` at the repository root in plain bash, with a CR stripped from each
   line. The card routes the build where line 2 names this session and the `## route` section holds `- build: <slug>` and
   at least one `- unit: ` line. Then the function returns at once and starts no process.
2. **The body**, written to a temporary file that is removed afterwards:

   ```text
   ## route
   - build: <slug>
   - unit: <unit> · spec <spec>
   - brief: <the build's README>
   ```

   The README stands as the brief because the unit's own brief usually comes after the dispatch.
3. **The call.** `RB_BOUND=120 run_bounded` runs a `bash -c` whose only work is to `exec` the check script with
   `--card --append --session <sid>` and that file as its standard input. The session is `CLAUDE_CODE_SESSION_ID`.
4. **The line**, on stderr like the verb's other notes:

| Outcome | Line |
|---|---|
| Exit 0 | `unattended: dispatch — the orientation card now routes <slug>, by <unit>` |
| Anything else | `unattended: dispatch — the orientation card was not given a route to <slug>, so the write gate may refuse this unit's product writes: <why>` |

`<why>` is one of these: no session id, which is an unset, empty or `absent` variable, asked before anything is resolved;
the reason `resolve_kickoff_checker` printed; no temporary file; the bound passed; the first line of the output that starts
with `MANIFEST `; or, with none, the exit status.

A failed write is tried again at the next dispatch of the build, since the card still does not route it. In a tree whose card
file another live session owns, the script stores the route and leaves that file alone. Each dispatch there appends again.

The mechanics were run on 2026-12-23 in a scratch repository, with standard input closed as `run_bounded` closes it. No card
gave exit 2, a `READY — none yet` card gave exit 1, and a kicked-off card took the route.

### The texts

- The comment above `## route` in `BRIEF_SKELETON` ends "append again when that set changes". It becomes: append again when
  the build changes, or, in a build with no run-state file, when that set changes.
- The `--dispatch` entry of the verbs guide says that the verb writes the route once for each build, that a failure costs one
  line, and that a later unit is admitted by its dispatch row.
- `help/parallel-passes.md` says the same in the passage on `--dispatch` and `--brief`.

### The suite's fixture

The driver's suite exports a session id, and its base fixture tracks no check script. So each dispatch arm that stands today
would start the path resolver and print the failure line. The fixture gains a card file that routes its build for that
session, listed in the clone's `info/exclude`. The arms that dispatch `tRun` as the fixture session in the fixture tree then
start nothing and print what they print today.

One card routes one build for one session. So a dispatch of `tAskA`, one by another session and one in a linked worktree
each add the one line that the card was not given a route. Those arms look for a named text in the output, and the added line leaves it in place.

### Inventory

`write_card_route`, a function of the driver, graded by the `sh.function` cell of the lexicon.

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/VERBS.template.md` and `memory/guides/UNATTENDED-VERBS.md`
- `skills/session-kickoff/manifest-check.sh` — the one comment line of the skeleton
- `memory/guides/SESSION-KICKOFF.md` — its `last-audit` re-stamp, since the check script is a watched path
- `help/parallel-passes.md`
- `memory/map/generated/symbols.json` — generated
- `memory/project/shell-role.txt` — the driver's line count, with its widening record
- `memory/project/code-purpose-pending.txt` — the new definitions of the suite, rendered again in a records commit after the
  pass commit, because each row names the commit that brought its definition

### Alternatives rejected

The record `2026-12-23-build-TOOL-aPunctualDriver-2-research-card-and-deferred` tested or read each one.

- Change the texts alone. With no route on the card the write was denied.
- Append at every dispatch. It costs what the hand append costs, and drops a sibling in flight from the route.
- Let the driver write the card. The lock, the cap and the route rules have one owner, the check script.

## 5. Production-readiness checklist

- security — The route passes the script's own rules. The gate still asks for a buildable spec at each write.
- perf / scale — One append for each build and session, 67 s on a busy node (PINNED 2026-12-23), bounded at 120 s. Every
  later dispatch reads one small file.
- error / empty / loading states — Each failure is the one line, with its reason.
- observability — The line says that the route was written, or why it was not.
- risks — The card lists the first unit alone. A reader of the card sees that unit, and the dispatch rows hold the rest.
- testing — Probes over a scratch repository, and arms in the driver's suite.
- migration — N/A: no stored shape changes.
- user docs — `help/parallel-passes.md` and the verbs guide.

## 6. Acceptance criteria

The probes run in a scratch repository under `%TEMP%` with a short path. It holds the kits, a live run with two units at
INPROGRESS, and a kicked-off card of the session that `CLAUDE_CODE_SESSION_ID` names, with no route.

- **AC1** — When `unattended.sh --dispatch <slug> --pass <unit 1> --writes <path>` runs, it exits 0 and prints the `now routes`
  line. The card holds one `## route` with the build, unit 1, its spec and the README. `checkRouted` in
  `tools/hooks/scratch-guard.js`, handed a `Write` of a product path, denied it before the dispatch and admits it after. A
  card that routes another build is given this one's route in its place.
  Red when: the call is left out, or the test does not compare the build.
- **AC2** — When `--dispatch` then declares unit 2, it prints no card line, the card's bytes do not move, and an `xtrace` of
  the call shows no `--append`. With unit 1 CLOSED, `checkRouted` still admits the write.
  Red when: the function appends for each unit.
- **AC3** — When `--dispatch` runs with no card, with `CLAUDE_CODE_SESSION_ID` unset, with no check script in the tree, and
  with a card that reads `READY — none yet`, each run exits 0, stages its row and prints the one `was not given a route`
  line with its own reason. A card that exists keeps its bytes. A refused dispatch prints no card line.
  Red when: a failure sets the driver's `status`, or a failure prints nothing.
- **AC4** — When `manifest-check.sh --brief-skeleton` runs, its route comment names the build and the build with no run-state
  file. `grep -n "orientation card"` finds the new text in both verbs guides and in `help/parallel-passes.md`.
  Red when: the comment still asks for an append whenever the set of units changes, or a guide differs from its template.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `lexicon naming predicates` · `unattended kit gate` · `unattended skill wiring` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test` · `kickoff-manifest ratchet` · `codebase-map coverage + freshness` · `portability (shell lines only shrink)` · `docs`

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 · a stub check script that logs its arguments and its standard input, over a card with no route, another build's route and this build's; staged by the driver at the base, then by the build comparison cut · the assertion floor up by the arm's assertions
New arm: tools/unattended/unattended.test.sh · covers AC3 · the session unset, no script, and a stub that exits 1 with a `MANIFEST ` line; staged by a failure that sets the driver's `status`, then by a failure that prints nothing · the assertion floor up by the arm's assertions

The arms stand in a block of their own. A region 4 seam closes the block above them and opens a second one, because the suite
bounds the length of every block. The driver exits with its own `status` and drops the status a verb returns, so a status
returned by the function would leave the arm of AC3 green.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §4 The suite's fixture, Files touched, §6 AC3, §7 · folds four deviation records, with no design change:
  `2026-12-23-build-TOOL-aPunctualDriver-2-deviation-2` (the new arms stand in a block of their own),
  `2026-12-23-build-TOOL-aPunctualDriver-2-deviation-3` (which dispatch arms still print the card line),
  `2026-12-23-build-TOOL-aPunctualDriver-2-deviation-4` (the list of pending code purposes),
  `2026-12-23-build-TOOL-aPunctualDriver-2-deviation-5` (what stages the failure arm).
  The last one also made the `Red when` line of AC3 false, and that line is corrected.

## 10. Reuse audit

- No reuse scout ran for this unit, and no existing seam fits a card write from the driver: no function of it reads or writes
  the card today. The unit extends `tools/unattended/unattended.sh#verb_dispatch`. It calls
  `tools/unattended/unattended.sh#resolve_kickoff_checker` and `tools/unattended/unattended.sh#run_bounded` as they are, and
  the script's own `--card --append`.
- Recall terms used: `orientation card route append dispatch ROUTED_PATHS checkRouted dispatched-unit run-state write gate
  card-owner`. The hit that bears on it is TOOL-aSmoothedDispatch-6, which made a dispatched unit count as routed.
