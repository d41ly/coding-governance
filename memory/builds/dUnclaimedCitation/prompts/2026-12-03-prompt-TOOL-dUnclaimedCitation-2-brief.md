**Serves:** research TOOL-dUnclaimedCitation-2
**Caused-by:** TOOL-dUnclaimedCitation-1

# Brief — dUnclaimedCitation: the closing review's six findings on check 13's `claims` column, promoted into one unit

## The prompt

> Build -2 here now (Recommended)

— the owner, 2026-12-03, answering how the promoted unit should run, after the closing diff review of
TOOL-dUnclaimedCitation-1 read CLEAN WITH FIXES.

## The brief

### Goal
The closing diff review of TOOL-dUnclaimedCitation-1, round 1
(`memory/builds/dUnclaimedCitation/reviews/2026-12-03-review-TOOL-dUnclaimedCitation-1-diff-review-round1.md`),
confirmed six findings in four items: no blocker or high, three medium and three low. The build method
promotes every one into ONE unit (`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it`, "At a DIFF exit"). This is that unit. It closes all
four items in the memory-tree kit, and each item's left-shift gate is part of the unit. TOOL-dUnclaimedCitation-1's
spec is CLOSED and stays frozen; this unit is its correction on top.

### Items
1. Review item 1 (MEDIUM): `record_kinds.check_row` admits `claims` on any registry row, so
   `claims = "own-slug"` on the `spec` row reads green and switches check 13's collision grading off
   for spec records. Deny by default: `claims` is admitted only on the kinds where a foreign anchor is a
   citation, today the `log` row, and `check_row` reds it on any other row with one line naming the
   row. A record-kinds plant (for example `claims-on-spec`) is seen red before the fix lands.
2. Review item 2 (MEDIUM): TOOL-dUnclaimedCitation-1's AC6 `New arm:` line names one break, an absent
   `claims` read as `own-slug`, for three arms, and that break cannot reach the no-registry or
   unreadable-registry paths of `corpus_ids.read_claim_homes`. This unit's spec declares, for each AC6
   arm of the corpus-ids self-test, the staged break that does reach it, so its own `New arm:` lines
   and its ledger's seen-red lines stand on a break that can red them.
3. Review item 3 (LOW): the unreadable-registry note `corpus_ids` adds to `walk`'s notes is meant to
   be non-gating, but does not open with `advisory `, so `add_offender_keys 13-16` keys it as an
   offender carrying the TOML parser's position text. The same holds for the older unarmed-asks note.
   Every non-gating walk note opts out of offender keying, and an `--offenders` arm shows no 13-16
   key holds either note.
4. Review item 4 (LOW): the kit README's admitted-columns sentence and `record_kinds.py`'s module
   docstring omit the `claims` column that `LATER_COLUMNS` carries. Both name it, its one value
   `own-slug` and what an absent value means, and a parity arm reds any `LATER_COLUMNS` name either
   description omits.

### Acceptance
- The record-kinds plant putting `claims = "own-slug"` on a non-citation row reds at this unit's base
  and is refused with a line naming the row at its head; the `log` row's `claims` still reads green.
- Each AC6 arm of the corpus-ids self-test has a declared break that reaches its path, and each is seen
  red on that break and green restored.
- With an unparseable registry, `corpus_ids.py --offenders` keys no line holding either walk note,
  and both notes still print.
- The parity arm reds a `LATER_COLUMNS` name missing from the kit README paragraph or the docstring,
  and reads green at the head.
- TOOL-dUnclaimedCitation-1's behaviour is unchanged: probe P2 over the 21 re-ground files still reads
  `files 21 foreign 318 claimed 0`, and `corpus_ids.py --check | grep -c 'is claimed by'` still prints 0.

### Gates
memory hygiene · corpus-ids selftest · record-kinds · code record · brief-recorded; the memory-hygiene
self-test and the held kit self-tests only on the owner's `slow suites:` opt-in.

### Non-goals
- No edit of TOOL-dUnclaimedCitation-1's spec, ledger or any dispatched record.
- No change to the anchor grammar, `defs`, check 14 or check 15.
- No `claims` value on any row but `log`.
- No new records check for seen-red arm labels: review item 2's class is already the gotcha
  `observed-by-claim-no-arm-discharges`.

### Limitations
- Shipped kit: every adopter of the memory-tree kit takes the change, so a registry with no `log`
  row, or none at all, keeps reading green.
- No merge or push without the owner's ask; the dClosedLoop push is pending on local main.

### Reuse
- `record_kinds.check_row`, `LATER_COLUMNS`, `OWN_SLUG` and `read_own_slug_homes`, and the
  record-kinds self-test's plant table (the `claims-unknown` plant of TOOL-dUnclaimedCitation-1).
- `corpus_ids.read_claim_homes` and the AC6 arms of the corpus-ids self-test.
- The `advisory ` prefix filter of `add_offender_keys` in `tools/memory-tree/check-memory-hygiene.sh`.

## Drawn from the session

The review's four items, each with its Where, Fix and Left-shift gate, are the record this brief
condenses: `memory/builds/dUnclaimedCitation/reviews/2026-12-03-review-TOOL-dUnclaimedCitation-1-diff-review-round1.md`, `## Items`.

## Owner confirmation

Asked: the closing review's six findings promote into one unit, TOOL-dUnclaimedCitation-2. How should -2 run?
Answer: Build -2 here now (Recommended)
