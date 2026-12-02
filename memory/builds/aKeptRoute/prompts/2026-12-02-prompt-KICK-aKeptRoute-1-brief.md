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
3. One reader of a session's card preconditions in `tools/hooks/scratch-guard.js` (a real READY line,
   the card's tree, a route naming a buildable unit, an item held), and every card-reason refusal built
   from it: the commit's orientation refusal, the `actions.free` refusal, the write gate's route refusal
   and the spawn guard's item-binding refusal (`tools/roles/spawn-guard.js`, `checkItemBinding`) each list
   every unmet precondition, each with the command that fixes it. No call admitted today is refused.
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
- The lost update between `--card --boundary` and `--card --append`: REPRODUCED, 1 round of 8. A
  boundary started after a HEAD move and a route-only append 0.7 s later left a route of one unit where
  the append reported success with two. Every other round kept both writes.
- `--card --follow` then a replay: see the build README; the follow writes no session card.
— agent, 2026-12-02

The researcher's inventory at `7c685cecc` (`prompts/2026-12-02-prompt-KICK-aKeptRoute-1-2-researcher.md`):

- Writers of the stored card, all in `skills/session-kickoff/manifest-check.sh`, all truncating in
  place: `write_card` (the write at line 1014 and the append at 1017; `--write`, and a replay with no
  card), `print_rekeyed_card` (1214; replay on a moved view key), `resolve_build_card` (2702; lookup,
  and replay where the route names a build; it carries only the header line of the session card),
  `add_card_body` (1948; append), `write_card_parts` (2581; from `write_card_pointers` for `--pointers
  --session`, and twice from `run_card_boundary`). The render's one writer is `write_card_file` (1300),
  a temp and a rename already. `--publish` and `--follow` write the build card, never the session's.
- Callers: the SessionStart hooks (`--write`, `--replay`); `checkItemBoundary`, the one detached
  caller (`--boundary`, `tools/hooks/scratch-guard.js` 3100 to 3104); `loop_transition.py` (`--follow`);
  the kickoff skill (`--append`).
- Gate readers: `checkRouted` reads the route from the STORED card through `readCard`; `checkOriented`
  reads the READY line and the tree cell from the stored card; `checkFreeAction` and
  `checkItemBoundary` read the `item —` line from the RENDER through `readItemPointer`.
- No reader in `scratch-guard.js` refuses a commit for its route. The two card refusals the incident
  met in a row are the spawn guard's item binding, `tools/roles/spawn-guard.js` `checkItemBinding`
  ("the card ... routes ..."), and `actions.free` at `item — none`, which the spawn guard's rule 9 and
  the commit path both reach through `checkFreeAction`.
- The lock seam: the `gov_feed_sh` directory-lock block, canonical at `tools/lib/gov-feed.sh` 90 to 147
  (`write_dir_lock_wait`, `remove_dir_lock`, `check_dir_lock_stale`), carried inline by four kits under
  the parity table in `tools/lib/resolve-python.test.sh`; `manifest-check.sh` does not carry it yet and
  already carries its `health_log_sh` dependency. `flock` is absent on node a.
— agent, from the researcher's return, 2026-12-02

The design this build was handed to spec, decided from the reproduction:

- ONE door, `manifest-check.sh`'s only write of the stored card. Under the directory lock it re-reads
  the stored card, takes the session-authored tail from THAT card, composes the writer's startup cells
  and `## pointers` section around it, checks the cap, writes a temp beside the card, renames it into
  place, and renders the card file before the lock is released. A writer other than `--card --append`
  hands the door startup cells and a pointers section, never an authored tail, so it cannot remove or
  shrink one. `--card --append` computes its merged tail inside the same lock.
- A tail is adopted from outside the session, a published build card's on replay or lookup, only where
  the stored card's READY line is the sentinel `READY — none yet`. Otherwise the replay and the lookup
  print that the published tail was not adopted, and the session's stays.
- `--card --write` over a card holding a real READY line keeps that tail too: a new READY body through
  `--card --append` is the one act that replaces a tail.
- The lock is bounded and recovers from a dead holder by the seam's own staleness rule. A slow
  derivation (the position read, the remote read, a fresh render) runs outside it.
- The render agrees with the stored card after every writer, since the door writes both. Where another
  live session owns the tree the render is left to that owner, as today, and the gates read this
  session as unarmed there.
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
