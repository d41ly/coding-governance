**Serves:** research TOOL-dUnclaimedCitation-1
**Caused-by:** PLAY-dClosedLoop-1004

# Brief — dUnclaimedCitation: check 13 stops reading a prompts record's citations as its folder's claim

## The prompt

> Go

— the owner, 2026-12-03, answering the READY question for this build. The task itself was handed to this
session by the dClosedLoop session, quoted under "Drawn from the session".

## The brief

### Goal
Memory-hygiene check 13 (`tools/memory-tree/corpus_ids.py`, `walk`'s `def_builds`) reds when one id is
claimed by two build folders. A claim is any anchor the id grammar reads. A brief's cited-population list, a
list item opening with a parent unit's id such as ``- `<parent id>`: specs 2, 6``, is such an anchor, and
`roles/handoff.py render` copies the brief verbatim into every prompt-writer and reviewer handoff. So a
child build's prompts records read as claiming its parents' ids. Make check 13 credit an anchor in a build's
`prompts/` record (the `log` record kind) to that build only where it is a genuine claim, without editing
or re-rendering any dispatched record.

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

### Limitations
- Shipped kit: every adopter of the memory-tree kit takes the rule, so it must hold on a tree with no
  `prompts/` folder and on one whose record-kinds registry has no `log` row.
- `corpus_ids.walk` harvests each file through the `id-harvest` leg row (TOOL-dTotalRecall-23), so the rule
  classifies by path inside `walk` and does not change the harvest's row shape.
- No merge or push without the owner's ask; the dClosedLoop push is pending on local main, so nothing lands
  on main before it.

### Reuse
- The D12-g ask-cutoff carve-out in `corpus_ids.walk`: an anchored ask row filed before the cutoff stays in
  `defs` and leaves `def_builds`, the same shape this rule takes.
- The `log` row of `tools/memory-tree/record-kinds.toml` (home `memory/builds/*/prompts/*.md`), read through
  `record_kinds.read_record_kinds`.
- `reuse_lookup.py` named `read_record_kinds` and `anchor_at` as the nearest seams; recall returned
  TOOL-aFoldedQuarry-5 (checks 13 to 16), TOOL-dTotalRecall-23 (the id-harvest reader) and
  TOOL-aSmoothedDispatch-15 (a cited id joined to a foreign build).

## Drawn from the session

> Fix a false claim in memory-hygiene check 13 (id-definition collision) of the memory-tree kit
> (`tools/memory-tree/corpus_ids.py`, `def_builds`). [...] Done means: a gate seen red on a planted case and
> green after the fix; the 2026-12-03 files read 0 foreign claims; no merge or push without the owner's ask.

— agent, the dClosedLoop session's task for this one, 2026-12-03

> exempting `prompts/` (the log kind) has to keep check 13 red for an anchor that a prompts record mints for
> itself [...] the spec needs a RED-first arm proving a genuine own-id collision in prompts/ still reds after
> the exemption.

— agent, the dClosedLoop session, 2026-12-03

Measured at BASE by the session (PINNED, `d44a3aa46`): 102 files dated 2026-12-03; 21 hold 318 foreign anchors, all of the
``- `<id>`:`` form: 212 under `### brief:goal` in 13 handoffs and 106 under `### Goal` in 8 cross-check
briefs. The handoff-only reading rule therefore reaches 212 of 318. Across the tree, prompts records hold 336
foreign anchors, spec records 18 and build records 15; 4 ids are anchored only in prompts records.

## Owner confirmation

Asked: READY for dUnclaimedCitation, base d44a3aa46, Tier-2, one unit. The fix: check 13 stops counting
anchors in prompts/ records (briefs and handoffs) as their folder's claim. It touches def_builds only, never
check 14's defs. One test arm plants a foreign population list (red at base, green after) and one plants a
genuine collision (still red). Spec and code edits stay out, and nothing lands or pushes without your ask. Go?
Answer: Go
