**Serves:** research KICK-aKeptRoute-1
**Caused-by:** KICK-aKeptRoute-1

# Revision brief — aKeptRoute: KICK-aKeptRoute-1 rev-2 diverged at its second build pass, on the plants' cost

## The prompt

> A concurrency test runs `--card --append` and `--card --boundary` overlapping and shows no lost update
> over repeated runs. State the repeat count and what the test cannot prove.

## The brief

### Goal
DIVERGENCE: spec KICK-aKeptRoute-1 rev-2, §4 "The plants" (`tail-race`), AC8's cost, S8 and §7's New arm cannot all hold. Built as written, `tail-race` (one staged round plus 8 unstaged rounds, PINNED) took 382 s run alone by direct CLI on node a, both rows `held`. AC8 prices it "about a minute, UNVERIFIED". §7 has the suite's own loop run it, and that loop runs each plant under `timeout 300` (skills/session-kickoff/manifest-check.test.sh:2488 at the base), so the kickoff suite would kill it and red. Nothing is committed; the four paths I changed are restored and the tree is clean at b0b8f3cd8.

The spec would have to decide these, in one revision:

1. **§4 `tail-race` / AC8 / S8 (blocking).** Either name an edit to the suite loop's per-plant bound under S8, or cut the round count or the round's shape. Each round costs about 37 s because a crossing under `card.pointers every-item` also publishes the build card. AC8's cost needs restating from the 382 s reading.
2. **§4 "The other six hold there and pin", §5 "six of them red at the base", §7 "the six base-red plants".** Eight are red at the base, not six. On a detached worktree of 7c685cecc holding this unit's fixture, `tail-lock-held` and `tail-lock-dead` both printed MISSED: the base has no lock, so the append writes past the planted one and logs no `card-lock-broken`. Also MISSED there as the spec says: `tail-replay-fresh`, `tail-replay-untracked`, `tail-lookup`, `tail-write`, `tail-race` (staged row; the run was killed at 570 s under load) and the revised `follow-foreign-after-cached`. `tail-lookup-sentinel` held. `tail-replay-commit`, `tail-boundary`, `tail-follow`, `tail-pointers` and `follow-foreign-after-offline` were not run at the base.
3. **§4 "The callers": "every verb's last line stay where they are" against "Each door call writes `door.said` afresh".** A verb that calls the door twice loses the first call's `card-file — took over:` line, because the second render finds this session already the owner. That is a replay or lookup whose `adopt` or re-key wrote before the dispatcher's `render`, and a `--card --write` whose breach file triggers the second `keep`. Skipped lines repeat and are unaffected. The spec would have to say whether that line is carried or dropped. No existing suite arm asserts it on those paths.
4. **Files touched / AC14.** Three plants read alone: `tail-lock-dead` 52 s, `tail-follow` 71 s, `tail-boundary` 86 s. With `tail-race` at 382 s the twelve add roughly 1170 s (the other eight are estimated from those three, not measured). The re-priced `manifest-check self-test` row would then be about 7000 s (r about 4685 s x1.5), above that leg's 6480 s ceiling in tools/gate-legs.json, which is not in Files touched. The spec would have to say whether the ceiling moves, or shrink the plants.

Everything else in the spec was built and observed. The work is saved as a patch that applies clean to b0b8f3cd8: C:/Temp/claude/f61d84113df0e816/46537349-0245-4d95-aaa5-86f519f4c257/scratchpad/KICK-aKeptRoute-1-pass.patch

### Items
1. Revise the spec of KICK-aKeptRoute-1 to rev-3 so the four points its builder returned are each decided in it.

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

The main loop's rulings on the four points. No gate ceiling moves and the suite loop's per-plant bound of
300 s stays: the plants shrink to fit both.

1. `tail-race` plants `card.pointers` as `at-transitions`, so a crossing publishes no build card, and runs the
   one staged round and 4 unstaged rounds, PINNED, down from 8. The staged round is the proof of the
   interleaving; the unstaged rounds are a smoke over it, and the spec says so under What it does not check.
   AC8's cost is restated from a measured run and sits under 300 s.
2. The base-red count is corrected wherever the spec states it: the plants the builder saw MISSED at
   `7c685cecc` are named as such, `tail-lock-held` and `tail-lock-dead` among them, and the ones not run
   at the base are named not run, never held.
3. `door.said` accumulates across the door calls of one process, and a verb prints each line once, so a
   `card-file — took over:` line from a first door call is carried to the verb's output.
4. The twelve cases fold into five plants, each building its scratch repository once and printing one `held`
   line per observation the twelve made: `tail-replay` (fresh, then an untracked file, then a commit),
   `tail-lookup` (the oriented lookup, then the sentinel session's), `tail-pointers` (the boundary, the
   pointers verb, the follow, the two writes), `tail-race`, and `tail-lock` (held, then dead). The plant
   table, S7, S8, the floor's rise, the New arm line and each AC that names a plant are restated over the
   five, the floor rising by what the suite's loop counts for them. The re-priced `manifest-check self-test`
   row stays under that leg's ceiling in `tools/gate-legs.json`, which is not touched; the builder measures
   the five and states the sum.

The second build pass's work is kept as a patch over `b0b8f3cd8`, at
`C:/Temp/claude/f61d84113df0e816/46537349-0245-4d95-aaa5-86f519f4c257/scratchpad/KICK-aKeptRoute-1-pass.patch`:
the door, its callers and the help page in it stand, and the next pass starts from it.
— agent, 2026-12-02
