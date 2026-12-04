**Serves:** research TOOL-dUnclaimedCitation-1
**Caused-by:** TOOL-dUnclaimedCitation-1

# Revision brief — dUnclaimedCitation: TOOL-dUnclaimedCitation-1 rev-1 diverged at its first build pass, on two paths its commit needs

## The prompt

> Go

— the owner, 2026-12-03, answering the READY question for this build.

## The brief

### Goal
DIVERGENCE: spec §4 "Files touched (estimate)" in memory/builds/dUnclaimedCitation/spec/2026-12-03-spec-TOOL-dUnclaimedCitation-1.md is missing two paths that the commit hooks require. The pre-commit hook refused the pass commit for both reasons, so nothing was committed and every path is back at base 849420131.
(1) Memory-hygiene check 23 failed. The task has the builder set the status header to CLOSED in the pass commit, and a CLOSED unit needs a log record with an `**Evidences:** TOOL-dUnclaimedCitation-1` block answering AC1 to AC8 (memory/HYGIENE.md, "Acceptance ledger"). No such record exists and the spec declares none. Its Files touched has to name the unit's acceptance ledger. By this repo's practice that is memory/builds/dUnclaimedCitation/build/2026-12-03-build-TOOL-dUnclaimedCitation-1-1-acceptance-ledger.md; aKeptRoute's commit 051296fab revised its specs the same way after the same refusal.
(2) The codebase-map coverage and freshness check failed with `STALE symbols.json — regen: python tools/codebase-map/gen_map.py --write`. The unit adds read_own_slug_homes, OWN_SLUG, read_claim_homes and parse_anchor_slug, so memory/map/generated/symbols.json has to be regenerated and staged in the same commit. Files touched has to name it.
§7 may also need to list the gates those two paths trigger (for example the recall-floor legs, as in aKeptRoute's revision). No other check failed: every path, symbol, blob pin (67a7e48e, 26f13c5a, f3e3ff6b) and probe baseline in the spec matched the tree.

### Items
1. A prompts record that cites another build's ids as anchors no longer adds that id to its folder in
   `def_builds`.
2. The rule is declared where the record kinds are declared, not spelled as a path literal in `walk`.
3. A genuine collision still reds: an id that two build folders both mint, one of them through a prompts
   record, stays a check-13 finding after the change.

### Acceptance
- A RED-first arm planting a foreign cited-population list in a prompts record reds check 13 at BASE
  `d44a3aa46` and reads green at the build head.
- A second arm planting a genuine own-id collision that reaches `def_builds` through a prompts record reds
  both before and after the change.
- Over the 21 re-ground files of 2026-12-03 under dFurnishedOrders, dLinkedLibrary, dRankedPlan and
  dWellOiledMachine, the anchor probe reads 0 foreign claims, where it read 318, and `corpus_ids.py --check`
  no longer prints the 78 check-13 lines they caused.
- `defs`, and so check 14's orphans, is unchanged by the rule.

### Gates
memory hygiene · corpus-ids selftest · code record · brief-recorded; the memory-hygiene self-test only on the
owner's `slow suites:` opt-in.

### Non-goals
- No edit or re-render of any dispatched handoff or brief record.
- No change to the anchor grammar (`tools/memory-tree/id_grammar.py`, `tools/memory-recall/extract.py`).
- No change to `defs`, check 14 or check 15.
- Foreign anchors in `spec/` and `build/` records stay graded as today (33 across the tree at BASE, the
  member table of dPardonedBriefs' unit-1 spec among them).
- No change to the brief renderers' emitted form, unless the reading rule cannot reach 0 on its own.
