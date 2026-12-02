**Serves:** research KICK-aKeptRoute-1 KICK-aKeptRoute-2 KICK-aKeptRoute-3
**Caused-by:** TOOL-aTetheredBrood-51

# Brief — aKeptRoute: the card's session-authored tail survives every card writer

## The prompt

> Make the orientation card's session-authored content survive every rewrite of the card, and make a
> commit refused for card reasons say everything it needs in one refusal. Follow the repository charter
> (`AGENTS.md`) throughout: open with `/session-kickoff`, take stream `kickoff` (id family KICK), adopt
> backlog row TOOL-aTetheredBrood-51 as this work's cause, spec before code, role agents for spec, build
> and review.

> **Session-authored content**: everything in the card's TAIL that a `--card --append` put there and no
> script can derive: `## task`, `## route`, `## read`, `## records`, `## classes`, `## open`, and the
> READY line.

> **Route loss**: a card writer leaves a stored card or card render with no `## route`, or with a route
> naming fewer units, where the previous card had one and no `--card --append` carrying a new route asked
> for the change.

> Design one invariant, enforced in one place, not a guard per writer. The invariant: a card writer other
> than `--card --append` never removes or shrinks session-authored content, and two writers never
> interleave. Prefer the shared write path all writers already route through or can be made to route
> through. Decide and record how a published build card's tail and the session's own tail reconcile on
> replay and lookup, since today the published tail wins outright.

> When a commit is refused for a card reason, one refusal lists every unmet card precondition (route
> names the unit; item is held) with the command that fixes each.

## The brief

### Goal
No card writer other than `--card --append` removes or shrinks the session-authored tail of a stored
card, card writes are atomic and never interleave, the card render agrees with the stored card after
every writer, and a commit refused for a card reason names every unmet card precondition at once.

### Items
1. One write door for the stored card in `skills/session-kickoff/manifest-check.sh`: a lock, a temp
   and a rename, the session-authored tail taken from the stored card under that lock, and the render
   written inside it. Every card writer routes through it.
2. The reconciliation of a published build card's tail with the session's own on `--card --replay` and
   `--card --lookup`: the session's tail is kept wherever it holds a real READY line, and the published
   tail is adopted only by a card whose READY line is the sentinel.
3. One refusal in `tools/hooks/scratch-guard.js` that lists every unmet card precondition of a commit,
   each with the command that fixes it.
4. The incident's sequence as one fixture: kick off, route a unit, roster a second unit mid-build,
   an untracked file, a tracked edit, a staged generated file, the build index re-rendered, a commit,
   with one route append.

### Acceptance
- Each reproduced cause has a kickoff-kit test seen RED before the fix and GREEN after.
- For every card writer, a test shows a card holding a `## route` of N units, a `## task` and a real
  READY line holds all three byte for byte after the writer ran: replay with the view key fresh, moved
  by an untracked file and moved by a commit; replay and lookup against an older published route;
  `--card --boundary` after a HEAD move; `--card --follow`; the pointer rewrites; `--card --write`.
- A concurrency test overlaps `--card --append` and `--card --boundary` and shows no lost update over
  a stated repeat count, and states what it cannot prove.
- No reader sees a partial stored card.
- The incident fixture passes with one route append.
- A card-reason commit refusal lists every unmet precondition with its command.
- `help/` and `tools/hooks/README.md` are current, and TOOL-aTetheredBrood-51 is closed with evidence.

### Gates
`bash tools/run-gates/run-gates.sh`, read through `memory/guides/MERGE-BAR.md` first.

### Non-goals
The route rules R1 and up (`check_card_route`), the card's cap and the pockets section. The view key
and `tools/loop/claims.py`. The `symbols.json` staging gate and the build-index re-render gate. A
preflight aggregating every pre-commit gate's refusals. aTetheredBrood's product code. A merge to main
or a push.

### Limitations
- `skills/session-kickoff/manifest-check.sh` ships to adopters: a changed verb contract is swept for
  what an adopter on the prior version meets.
- A slow self-test suite runs only on the owner's typed opt-in; without it the run is warned owed.
- The lock must be bounded and must recover from a dead holder: the boundary verb runs detached.

### Reuse
`write_card_parts`, `extract_card_parts` and `write_card_cache`'s temp and rename in
`skills/session-kickoff/manifest-check.sh`; the scratch repository of
`skills/session-kickoff/card-store.fixture.sh`; `readCard` and `readItemPointer` in
`tools/hooks/scratch-guard.js`. `reuse_lookup.py` named no lock seam for a card; the researcher's
inventory names what exists.

## Drawn from the session

> A candidate that does not reproduce is reported as not reproduced, not fixed on suspicion.
— owner (the starting session's task), 2026-12-02

Reproduction at `7c685cecc`, in a scratch repository over `card-store.fixture.sh`'s own build:

- The re-key on a moved view key: NOT reproduced. A replay after a new untracked file, and after a
  commit, printed `keys view re-derived` and left the tail byte for byte.
- The published build card's tail replacing the session's: REPRODUCED on `--card --replay` and on
  `--card --lookup`. A route of two units, the second appended after the READY publish, read one unit
  afterwards; the `card —` line read `re-keyed into t1.md`.
— agent, 2026-12-02

## Owner confirmation

Asked: the kickoff's hand-back, "Ready — say go and I'll start, or adjust any field."
Answer: no owner turn. The starting session's task names the whole flow, "Spec, build, review, bar
through the charter's flow", and stops it before a merge or a push.

## route
- build: aKeptRoute
- unit: KICK-aKeptRoute-1 · spec memory/builds/aKeptRoute/spec/2026-12-02-spec-KICK-aKeptRoute-1.md
- unit: KICK-aKeptRoute-2 · spec memory/builds/aKeptRoute/spec/2026-12-02-spec-KICK-aKeptRoute-2.md
- unit: KICK-aKeptRoute-3 · spec memory/builds/aKeptRoute/spec/2026-12-02-spec-KICK-aKeptRoute-3.md
- brief: memory/builds/aKeptRoute/prompts/2026-12-02-prompt-KICK-aKeptRoute-1-brief.md
