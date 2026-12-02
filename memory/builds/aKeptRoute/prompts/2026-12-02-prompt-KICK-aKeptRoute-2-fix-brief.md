**Serves:** research KICK-aKeptRoute-2
**Caused-by:** KICK-aKeptRoute-2

# Fix record — aKeptRoute: KICK-aKeptRoute-2's helper `unjudged` reds the naming lexicon

## The prompt

> Merge bar green: `bash tools/run-gates/run-gates.sh`.

## The brief

### Goal
The naming lexicon reads `verb offenders 1449 over pin 1448` (PINNED, the spec writer's reading of `python tools/lexicon/lexicon.py --check` on 2026-12-02 after commit eed9523a6). The one new offender is the helper `unjudged` inside `tools/hooks/scratch-guard.js#readCardPreconditions`, introduced by KICK-aKeptRoute-2's pass: its name leads with no declared verb. Rename it so the `lexicon naming predicates` leg reads green, and change nothing else.

### Items
1. In `tools/hooks/scratch-guard.js`, rename the local helper `unjudged` to `buildUnjudgedRow` at its definition and at every call. `python tools/lexicon/lexicon.py --suggest buildUnjudgedRow --as js.function` answers OK for the declared verb `build`. The row's `state: 'unjudged'` value, every printed word and every comment naming the state stay as they are.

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

- The fix is a rename alone: no behaviour, no printed line, no fixture row and no floor moves. The pass
  checks `python tools/lexicon/lexicon.py --check` exits 0, `node -e` requires the hook, and one
  `commit-` case of `tools/hooks/actions-free.fixture.sh` still prints its list.
- The pass commit sets the spec's status header back to CLOSED, and adds one line to the unit's acceptance
  ledger naming this fix and the lexicon's reading. `memory/map/generated/symbols.json` is regenerated only
  if `gen_map.py --write` changes it.
- The closing review's findings are not this pass's: none is a blocker, and each is carried as an ask.
— agent, 2026-12-02
