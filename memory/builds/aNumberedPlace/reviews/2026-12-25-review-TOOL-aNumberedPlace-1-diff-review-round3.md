**Serves:** diff-review TOOL-aNumberedPlace-1
**Caused-by:** TOOL-aNumberedPlace-1

# aNumberedPlace — Tier-2 closing diff review, round 3

*2026-12-25. Subject: the cumulative diff landing on main, which since round 2 is the second fix pass of the one unit of build aNumberedPlace: waiting landings take the landing ticket in the order of numbered places. The code is in `tools/push-main.sh`, its suite in `tools/push-main.test.sh`, and its operator page in `help/landing.md`. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: NEITHER `specs` nor `context` was supplied to this review. The checklist had 44 items, acquired by the harness from `--for-diff 82a3ee0ca4e34bd8a97f37b995cc9a094c437098..7efb7930c64b73fdc0cd40e3b1e7f687ae50d39a`, each assigned to exactly one of 3 lenses: correctness 15, seams 15, verification 14. By design: none supplied, with no caller byDesign and a by-design block of 0.*

**Range reviewed: `82a3ee0ca4e34bd8a97f37b995cc9a094c437098...7efb7930c64b73fdc0cd40e3b1e7f687ae50d39a`**

**Round: 3.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or a HIGH.
The MEDIUM item (M1) is about a check, not the lander: the row that compares the operator page with the lander's messages is skipped when only the page changes.
The LOW item (L1) is a message whose pronoun points at the wrong place.
Neither changes what the lander does, its exit code or what it pushes.
This was a light review: the security and intent lenses were NOT run, and their classes were swept only through the checklist shares.
This verdict rests on source reading: the review ran no gate and no suite.

## Review shape

Intensity light, raw 2, confirmed 2, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 2 items, 0 BLOCKER, 0 HIGH, 1 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 2 findings, 0 BLOCKER, 0 HIGH, 1 MEDIUM, 1 LOW.
Each item holds one finding, and every finding keeps its binding grade.

Run integrity: lenses 3/3 returned, 0 DIED.
Skeptic batches 2/2 returned, 0 DIED.
0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted to unverified, 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and 0 duplicates were found.
Fixes on confirmed findings: 2 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 with none proposed, 0 NOT JUDGED.
Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
Lens notes: none supplied, so every lens ran on the kit's generic brief.
The harness showed 0 refuted findings and 0 same-address pairs, so no twin is flagged.
No lens or skeptic batch that was run died, and the zero yield of the seams lens comes from a lens that returned.

## Items

Each address is pinned to the file's blob at the reviewed sha.
Terms used below: the *ticket* is the ref that one landing holds while it lands. A *place* is the numbered ref a waiting landing writes, and the lowest live number goes first. A place *could not be read* when the remote lists it but its object could not be fetched. A *row* is one numbered case of the suite. A leg's *guard* is the list of paths whose change makes a scoped bar run it.

### M1 — MEDIUM — an edit to the operator page alone skips the only check on it (finding 2)

**Where:** `tools/push-main.test.sh@2e14406b:3321`, where row 116 reads the page, and `tools/push-main.test.sh@2e14406b:3330`, its skip for a missing page. The guard is in the `[gate_leg.gov]` table at `tools/govkit/entries/push-main.kit.toml@8ea8ea5f:83`, from which the row in `tools/gate-legs.json` is built.

**What is wrong:** This diff added row 116, the only check that `help/landing.md` holds the lander's lines about a place that could not be read. The leg that runs it, `push-main self-test`, is guarded by `.githooks/`, `{prefix}/` and `{prefix}/lib/` only. The page lies outside all three, and the diff changed neither the guard nor its source. `changed()` at `tools/run-gates/run-gates.sh@1e543e48:629` compares the guard paths alone, so the leg is skipped when only the page moved. The `docs` leg also reads `help/`, but by its stated purpose it fingerprints usage and does not compare message texts.

A second gap is in the same row. If the page is moved or deleted, row 116 prints a skip and sets `skipped=1`. The suite then does not compare its row floor, so that case also exits 0.

**Consequence:** A commit that rewords or deletes one of the four lines on the page, and touches nothing under `tools/` or `.githooks/`, can land without the check. The bar skips the leg or carries its earlier green forward, and the drift shows only at a later full self-test run. That drift is what item M2 of round 2 was about.

The gap is narrower than it first reads. The leg has subject `kit`, so a plain bar holds it whatever its guard says. The guard matters when the held tier is asked for, by `GATE_SELFTESTS=1` or by `GATE_SELFTESTS=changed`, which the pre-push hook exports under `push-selected`. The lander's behaviour is not affected.

**Fix (judged SOUND by the skeptic):**

- Add `help/landing.md`, as an exact file, to the guard in the `[gate_leg.gov]` table of `tools/govkit/entries/push-main.kit.toml`, and regenerate `tools/gate-legs.json`. The skeptic found a precedent for an exact help file in a guard, `help/policy.md`, and found no other file outside the guard that this suite reads.
- Make a missing page a red in this repository. Keep the skip only where the tree is an adopter's.

**Left-shift gate:** `push-main self-test`, once its guard names the page. To see it red, change only `help/landing.md`, by deleting `a wait of 30 s or more`, and confirm that the scoped bar selects the leg and row 116 fails. PINNED 2026-12-25. The probe must set `GATE_SELFTESTS`, or the leg is held whatever the guard says.

The class is already recorded as `held-suite-guard-misses-a-sibling-kit`. Its gate, `python reads (a name never bound, an import outside its guard)`, walks Python suites only, so a shell suite like this one stays with the checklist entry. Add this instance to that entry.

### L1 — LOW — the hint for a place that could not be read can point at the landing's own place (finding 1)

**Where:** `tools/push-main.sh@9f89037d:1606`, the hint, and `tools/push-main.sh@9f89037d:1615`, the sentence put in front of it.

**What is wrong:** The hint this diff added starts with `Its object did not come from <remote>`. When the landing has a live place of its own, line 1615 prepends `Run by <utc>, it keeps place <N>.` to the hint. `Its` and `goes on without it` then refer to the landing's own place, not to the one that could not be read.

The state is reachable. The ticket is free, the own live place is 2, place 1 cannot be fetched, and the wait is over, for example on a rerun with `GOV_LANDING_TICKET_WAIT=0`. Place 1 is below the own place, so the new filter keeps it. The line then reads: `it is free, but place 1 could not be read, and the wait of 0s is over ... Run by <utc>, it keeps place 2. Its object did not come from origin; a wait of 30 s or more goes on without it.` PINNED 2026-12-25.

**Consequence:** Wording only. The operator is told that the place this landing keeps is the one that did not come and will be passed over, which contradicts the sentence before it. The start of the same line does name place 1, and the exit code and the state are right. The only pattern for the hint, in row 105 at `tools/push-main.test.sh@2e14406b:3223`, covers a landing with no place of its own, so no row shows the combined line.

**Fix (judged SOUND by the skeptic):** Name the place in the hint:

```bash
hint="The object of place ${lost// / and } did not come from $remote; a wait of 30 s or more goes on without it"
```

`lost` is never empty in this branch, and line 1601 already uses the same expansion. Update the pattern in row 105, which matches the old text. The other hints name their own subject and need no change.

**Left-shift gate:** `push-main self-test`. Row 105 with its new pattern requires the hint to name the place. A further run is optional but is the one that shows this defect: own live place 2, place 1 unreadable, a wait of 0, asserting that the hint names place 1. See it red on the present code.

review-shape kind=diff-review round=3 intensity=light at=synth raw=2 confirmed=2 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=1 low=1 agents=6 out-tokens=32321 trigger=- shape=- efforts=- role-sha=-
review-round round=3 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/push-main.sh@9f89037d:1606 | low | low | confirmed | Read tools/push-main.sh 1464-1488 and 1560-1617. With a free ticket, own live place 2 and place 1 unfetchable, the new filter keeps 1 in PLACE_LOST (1 is not greater than 2), so read_landing_places returns 1, open=1 and block is empty. The same listing on the second read falls through with polls=0. At left<=0 the `-z $block` branch at 1606 sets the hint 'Its object did not come from <remote>...'. PLACE_N=2 with PLACE_UNTIL>now then prepends 'Run by <utc>, it keeps place 2. ' at 1615, so 'Its' and 'it' read as the landing's own place 2. The diff adds this hint; the base printed 'A place has no release verb; it expires' or another hint here. The effect is limited to misleading wording: the earlier part of the same line names place 1, and exit code and state are unaffected. The only test pattern for the hint (tools/push-main.test.sh@2e14406b:3223) does not show the combined line. The fix is sound: `lost` is non-empty whenever block is empty and open is set, the same expansion is already used at 1601, and the other hints name their own subject, so no sibling keeps the dangling pronoun. The fix also updates the one test pattern that matches the old text. | sound | - | gate:push-main self-test |
| 2 | verification | tools/push-main.test.sh@2e14406b:3321 | medium | medium | confirmed | I read the code at the reviewed head. Row 116 (tools/push-main.test.sh@2e14406b:3321) reads <toplevel>/help/landing.md. The base copy of the suite has no help/ read, so this diff introduced the dependency. The 'push-main self-test' row in tools/gate-legs.json has guard .githooks/, {prefix}/, {prefix}/lib/ only, and neither that file nor tools/govkit/entries/push-main.kit.toml is in the diff. changed() in tools/run-gates/run-gates.sh@1e543e48:629 runs git diff over the guard paths alone, and lines 3812/3819 write 'skip' when none moved, so an edit to the page alone skips the leg. A grep of tools/ for landing.md in .sh, .py, .toml and .js files finds only this suite. The 'docs' leg, which reads help/, states its purpose as fingerprinting usage, not these message texts. The missing-page branch at line 3330 sets skipped=1, and the floor near line 3627 is then not compared, so a moved page also exits 0. This matches the recorded class held-suite-guard-misses-a-sibling-kit, which says a suite that gains an arm gains the files it reads in its guard in the same commit. One qualification: the leg has subject kit, so a plain bar holds it anyway. The gap bites when the held tier is asked for (GATE_SELFTESTS=1 or =changed, the latter exported by pre-push under push-selected). The effect is contained: documentation drift goes unchecked until a full self-test run, and the lander's behaviour does not change. The fix is sound: the source is the [gate_leg.gov] guard in tools/govkit/entries/push-main.kit.toml, an exact help file in a guard has a precedent (help/policy.md), and row 116 is the only out-of-guard repo file read I found in this suite. Its probe must set GATE_SELFTESTS, or the leg is held whatever the guard says. | sound | - | class:held-suite-guard-misses-a-sibling-kit |
