**Serves:** research KICK-aKeptRoute-3
**Caused-by:** KICK-aKeptRoute-3

# Revision brief — aKeptRoute: KICK-aKeptRoute-3 rev-2 diverged at its first build pass, on the budget row its plant moves

## The prompt

> The incident sequence passes end to end with ONE route append.

## The brief

### Goal
DIVERGENCE: spec KICK-aKeptRoute-3 rev-2, §2 S3 and §4 Files touched, names no path for the budget row the new plant moves. Nothing was written to the tree and nothing was committed.

1. §4 Files touched / §2 S3 — `tools/run-gates/selftest-budgets.txt` is missing. S3 raises `FLOOR_ASSERTIONS` by one for a plant the suite's loop runs, and `memory/gotchas/budget-row-not-remeasured-after-added-arms.md` requires a commit that raises a floor to re-measure that suite's row. The `manifest-check self-test` row is priced at r 4029.5 s x1.5 = 6045 (PINNED, the row as KICK-aKeptRoute-1 left it) and does not cover this plant. The spec would have to: add the path to Files touched; say in S3 (as KICK-aKeptRoute-1 S8 does) that the row is re-priced by that file's own rule and stays at or under the leg's 6480 ceiling (DERIVED from `tools/gate-legs.json`), which is not edited; add an AC in the shape of unit 1's AC14; and add to §6 any leg that file's guard trips. With the reading below, the row would be r 4214.5 s, x1.5 = 6322 (DERIVED), under 6480 (DERIVED).

2. §5 AC1 — "cost: about a minute, UNVERIFIED" is wrong. The plant, read once alone by direct CLI on node a over base fa24d9a7d, took 185 s wall (PINNED, the builder's one reading, 2026-12-02). That is under the loop's 300 s per-plant bound (PINNED, the suite loop's own) but uses about 62% of it (DERIVED); the spec should state the measured cost and whether that headroom is accepted.

Everything else in the spec checked out against the tree.

### Items
1. Revise the spec of KICK-aKeptRoute-3 to rev-3 so the two points its builder returned are each decided in it.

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

The main loop's rulings.

1. Files touched gains `tools/run-gates/selftest-budgets.txt`. S3 says the `manifest-check self-test` row is
   re-priced by that file's own rule and stays at or under that leg's ceiling in `tools/gate-legs.json`,
   which is not edited. One AC is added in the shape of KICK-aKeptRoute-1's AC14. The gates line gains
   whatever leg that file's guard trips and the line does not already name, and nothing else.
2. AC1's cost is restated from the builder's reading, and the headroom is accepted: the plant stays one
   plant under the loop's per-plant bound, which is not edited. A reading at or over the bound at the
   pass is a divergence, never a moved bound.
3. The plant's steps are an `if` chain, not a `case`, since AC2's sed range stops at the first line
   ending `;;`. The spec says so where it describes the plant, if it describes the plant's shape at all.
4. Nothing else moves: no scope beyond S3's sentence, no other AC, no design.

The builder's passing plant and helper text are kept at
`C:/Temp/claude/f61d84113df0e816/46537349-0245-4d95-aaa5-86f519f4c257/scratchpad/plant.txt` and
`C:/Temp/claude/f61d84113df0e816/46537349-0245-4d95-aaa5-86f519f4c257/scratchpad/helper.txt`.
— agent, 2026-12-02
