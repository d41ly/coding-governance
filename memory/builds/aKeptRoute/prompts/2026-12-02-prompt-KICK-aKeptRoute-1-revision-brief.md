**Serves:** research KICK-aKeptRoute-1
**Caused-by:** KICK-aKeptRoute-1

# Revision brief — aKeptRoute: KICK-aKeptRoute-1 rev-1 diverged at its build pass

## The prompt

> Design one invariant, enforced in one place, not a guard per writer. The invariant: a card writer other
> than `--card --append` never removes or shrinks session-authored content, and two writers never
> interleave.

## The brief

### Goal
DIVERGENCE: spec KICK-aKeptRoute-1 rev-1 cannot be built as written. S4 (§2, §4 `adopt` mode) reds existing card-store plants that S7 and §7 leave untouched. Nothing was written to the build worktree and nothing was committed.

1. **§2 S4 / §4 `adopt` against S7 and §7 (blocking).** The kickoff suite runs every plant `card-store.fixture.sh --list` prints. Three existing plants assert that a lookup or replay over an oriented session card replaces its tail, which S4 forbids:
   - `position-disagrees` (`skills/session-kickoff/card-store.fixture.sh:823-831`) reads the replayed card's `## pointers` section. `add_card_body` writes no such section into the session card; only the published card carries one (`write_build_card`, `manifest-check.sh:2265`), so today it arrives by adoption alone.
   - `follow-foreign-after-cached` and `follow-foreign-after-offline` (`:656-661`) `cmp` session t1's tail to the foreign published tail after `--card --lookup --session t1`.

   Observed: I applied S4's rule as a 3-line guard in `resolve_build_card` on a throwaway detached worktree of the base. `position-disagrees` printed MISSED on "AC2 the replayed card's item — pointer names item.design.unit-spec". `follow-foreign-after-cached` printed MISSED on "S4 resolve_build_card, run after the follow, re-keys that same card". Both exited 1, each with a `card —` line ending `published tail not adopted: this session's card holds a real READY line`. `pointers-replay` (a session with no stored card) held. `follow-foreign-after-offline` was not run; it shares the assertion.

   The spec would have to say what those three plants observe after S4 and list them under S7. §4 would also have to decide whether an oriented card that does not adopt still takes the published card's derived `## pointers` section. §4 calls that section derived, yet `adopt` drops it with the tail, so an oriented session would get its pointers only from `--card --boundary` or `--card --pointers --session`.

2. **§2 S5 / §4 `keep` against `add_card_body`'s shape refusal.** `manifest-check.sh:1926` tells the user to "rewrite it with --card --write --session <sid>" when the tail holds other than one READY line. Under `keep` ("the stored tail byte for byte") that command no longer repairs such a card. The spec would have to say what `keep` writes over a tail whose READY count is not one, or reword the remedy.

3. **§4 Files touched.** It omits `tools/run-gates/selftest-budgets.txt`. Each earlier unit that added card-store plants re-priced the `manifest-check self-test` row there, and AC8 alone is costed at about a minute.

4. **§4 callers table.** It has the dispatcher print `$CARD_TMP/door.said` only for write, replay, append and lookup. Today `write_card_parts` prints `write_card_file`'s `card-file —` lines inline for `--card --pointers --session` and `--card --boundary`. The spec would have to say that `write_card_pointers` and `run_card_boundary` print `door.said` too, or that those lines go.

5. **§4 door against `write_card`'s breach lines.** Today the `injected — breach` lines are appended after the cap check and outside the pockets room (`manifest-check.sh:1015-1017`, and the comment at `:1079`). The door's "refuse past CARD_CAP_BYTES" over a tail carrying the breach file would count them. The spec would have to say which holds.

Claims that did hold: the engine blob is `128a3021`; AC1's base counts are 6 and 5; `FLOOR_ASSERTIONS` is 444; the `gov_feed_sh` block (496 lines) shares no function name with the engine and the carrier arm finds copies by `git grep`; the cited writer lines match.

### Items
1. Revise the spec of KICK-aKeptRoute-1 to rev-2 so the five points its builder returned are each decided in it.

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

The main loop's rulings on the five points, each from the build README's rule that the session-authored
tail is what the door protects and derived content is not:

1. An oriented card that does not adopt the published tail still takes the published card's `## pointers`
   section: the section is derived, so `adopt` replaces it and keeps every authored line. `position-disagrees`
   then holds as it stands. `follow-foreign-after-cached` and `follow-foreign-after-offline` assert the
   behaviour this unit retires: both are revised to observe the session's authored tail kept byte for byte
   and its `## pointers` section equal to the published one, and both are listed under S7.
2. `keep` keeps a tail holding exactly one READY line. Over a tail holding any other count it writes the
   sentinel, so `--card --write` stays the repair `add_card_body`'s shape refusal names.
3. `tools/run-gates/selftest-budgets.txt` joins Files touched, its `manifest-check self-test` row re-priced
   by that file's own rule.
4. `write_card_pointers` and `run_card_boundary` print `door.said` where `write_card_parts` printed the card
   file's lines, so no verb's output loses a line.
5. The breach lines stay outside the cap check and outside the pockets room, as today: the door checks the
   cap over the card without them and appends them after.
— agent, 2026-12-02
