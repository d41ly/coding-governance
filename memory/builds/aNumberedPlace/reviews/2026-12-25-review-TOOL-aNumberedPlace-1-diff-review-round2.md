**Serves:** diff-review TOOL-aNumberedPlace-1
**Caused-by:** TOOL-aNumberedPlace-1

# aNumberedPlace — Tier-2 closing diff review, round 2

*2026-12-25. Subject: the cumulative diff landing on main, which since round 1 is the fix pass of the one unit of build aNumberedPlace: waiting landings take the landing ticket in the order of numbered places. The code is in `tools/push-main.sh`, its suite in `tools/push-main.test.sh`, and its operator page in `help/landing.md`. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: NEITHER `specs` nor `context` was supplied to this review. The checklist had 44 items, acquired by the harness from `--for-diff 2f2e70435daf23edeed29b3cbf6d7b120c1f2fc4..82a3ee0ca4e34bd8a97f37b995cc9a094c437098`, each assigned to exactly one of 5 lenses: security 9, correctness 9, seams 9, verification 9, intent 8. By design: none supplied, with no caller byDesign and a by-design block of 0.*

**Range reviewed: `2f2e70435daf23edeed29b3cbf6d7b120c1f2fc4...82a3ee0ca4e34bd8a97f37b995cc9a094c437098`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or a HIGH.
Two MEDIUM items are faults of the new wait for a place that could not be fetched, and both need a failing fetch to show.
M1 lets a place behind this landing hold it back from a free ticket.
M2 ends that wait with a remedy that does not work, and the operator page does not explain the line.
Neither can land a wrong commit: the cost is a delay or an exit 6 with nothing pushed.
The other two MEDIUM items (M3, M4) are missing suite coverage over code that is correct today.
The LOW item is a stale comment in the suite.
This verdict rests on source reading and on in-memory probes of the real functions with git stubbed: the review ran no gate and no suite.

## Review shape

Intensity full, raw 8, confirmed 7, refuted 0, merged 1, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 1 | 0 | 1 | 0 | 0 | 1.00 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 5 items, 0 BLOCKER, 0 HIGH, 4 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 7 findings, 0 BLOCKER, 0 HIGH, 4 MEDIUM, 3 LOW.
The tallies differ because M2 holds findings 3 and 7, and L1 holds findings 6 and 8.
Finding 3 is LOW and sits in M2, which takes the MEDIUM of finding 7.
Every finding keeps its binding grade.

Run integrity: lenses 5/5 returned, 0 DIED.
Skeptic batches 4/4 returned, 0 DIED.
0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted to unverified, 1 duplicate refutation was counted as a merged confirmation (finding 2, a duplicate of finding 1), 0 spurious verdicts were discarded, and 0 duplicates were found.
Fixes on confirmed findings: 7 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 with none proposed, 0 NOT JUDGED.
Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (finding 7 from low to medium).
Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
Lens notes: none supplied, so every lens ran on the kit's generic brief.
The harness showed 0 refuted findings and 0 same-address pairs, so no twin is flagged.
No lens or skeptic batch died, so the run is complete, and the zero yield of the security lens comes from a lens that returned.

## Items

Each address is pinned to the file's blob at the reviewed sha.
Terms used below: the *ticket* is the ref that one landing holds while it lands. A *place* is the numbered ref a waiting landing writes, and the lowest live number goes first. A *lost* place is one the remote lists but whose object could not be fetched; `PLACE_LOST` holds their numbers. An *open turn* is a pass of the wait loop `run_ticket_take` in which the ticket is not taken because a place is lost. A *poll* is one sleep of that loop, and `PLACE_TRIES`, which is 3, bounds the polls spent on a lost place. *A* and *B* are the two clones of the suite's fixture, landing as `build:tOne` and `build:tTwo`. A *row* is one numbered case of the suite.

### M1 — MEDIUM — a lost place behind this landing holds it back from a free ticket (finding 1)

**Where:** `tools/push-main.sh@7655673d:1571`, and the return it reads, `tools/push-main.sh@7655673d:1482`.

**What is wrong:** `read_landing_places "$now" || open=1` opens the turn for any lost place, whatever its number. The function's header gives the reason for an open turn: the lost place may be a landing ahead, or this landing's own. When this landing already has a live place `PLACE_N`, neither can be true of a higher number, because the own place is the lowest that names this landing and a higher number is never ahead.

**Consequence:** The first landing in the queue is held back by a later one. With the ticket free, the own live place at 1 and place 2 not fetchable, a wait of 0 stops at exit 6 with nothing pushed. A longer wait spends up to three polls before it takes the free ticket, up to 90 s once the sleep between polls has grown to 30 s. The skeptic ran the real functions in memory with git and the writes stubbed: the present code exits 6, and the base 2f2e70435d takes the ticket at once, so this diff introduced the fault. It shows only when a fetch fails. Rows 104 to 106 only ever make place 1 unreadable, so none covers it. PINNED 2026-12-25.

**Fix (judged SOUND by the skeptic):** Open the turn only for a lost number that can matter. At the end of `read_landing_places`, once `PLACE_N` is final and is not 0, drop from `PLACE_LOST` every number above `PLACE_N`, then return on what is left. `PLACE_NEXT` still counts the dropped numbers. The function has one caller and `PLACE_LOST` is read only there, so this one filter also corrects the poll count, the printed text and the test at line 1578. A lost number below the own place still holds the turn.

**Left-shift gate:** a row in `push-main self-test`. Plant live place 1 for `build:tTwo` and live place 2 for `build:tOne`, leave the ticket free, and run B with a wait of 0 while every fetch of place 2 fails. The fetch stub has to match `landing-place/main/2` alone, because B must be able to read place 1. Assert exit 0, the ticket held by `build:tTwo`, and no `could not be read` line. See it red on the present code.

### M2 — MEDIUM — the exit 6 for a lost place names a remedy that does not work, and the operator page does not explain it (findings 3, 7)

**Where:** `tools/push-main.sh@7655673d:1599` (the hint) and `tools/push-main.sh@7655673d:1595` (the new text); on the page, `help/landing.md@6eec0380:152` and `help/landing.md@6eec0380:38`.

**What is wrong:** The diff adds one state, a free ticket held back by a lost place, and tells the operator about it wrongly in one spot and incompletely in two.

- **The hint (finding 7, MEDIUM).** When the wait ends in that state, `block` is empty, so `${block:+$spot}` is empty, differs from 0, and selects `A place has no release verb; it expires`. Expiry does not clear this state. `read_landing_places` skips a lost place before it reads `until`, so an expired place blocks as a live one does. Row 105 asserts this hint, so the suite pins the wrong text.
- **The message entry (finding 3, LOW; also in finding 7).** The page explains only `place <n> could not be read; going on without it`. It names neither `it is free, but place <n> could not be read; waiting up to <s>s more for it` nor the exit 6 on the same text.
- **The rule on failed reads (finding 3, LOW).** Lines 38 and 39 say that once reads still fail past the holder's expiry the lander goes on without a ticket. While a place is lost, the branch at `tools/push-main.sh@7655673d:1564` first spends up to three more polls.

**Consequence:** With `GOV_LANDING_TICKET_WAIT=0` no poll is ever slept, and the count restarts at 0 on every call. Each run therefore exits 6 for as long as the fetch fails, even after the place has expired. The operator is told to wait for an expiry that changes nothing, and nothing says that a longer wait gets past the place. Nothing wrong is landed. Deviation 5 records the repeated exit 6, but not the wrong hint or the missing help. PINNED 2026-12-25.

**Fix (both findings' fixes judged SOUND by the skeptics):**

- Where `block` is empty, print a hint of its own, such as `Its object did not come from <remote>; a wait of 30 s or more goes on without it`. Make the second run of row 105 (`out105b`) expect it. PINNED 2026-12-25.
- In `help/landing.md`, add an entry for `it is free, but place <n> could not be read` that covers the waiting form and the exit 6. Say that a wait of 0 exits 6 each time and that a longer wait passes the place after three polls.
- Add half a sentence on the extra polls to lines 38 and 39.

The three polls sleep 2, 4 and 8 s, 14 s together. Finding 3 proposed "about 15 s or more" and finding 7 "30 s or more". Use 30 s in both the hint and the page: it leaves room for the reads themselves and keeps the two texts equal. PINNED 2026-12-25.

**Left-shift gate:** row 105 of `push-main self-test`, changed to require the new hint and to refuse `A place has no release verb`. No present leg compares the lander's messages with the page. A row in the same suite can hold this instance: assert that `help/landing.md` contains the fixed parts of the lost-place lines the lander prints.

### M3 — MEDIUM — no row can fail on the rule that forgets a blocker seen to be gone (finding 4)

**Where:** `tools/push-main.sh@7655673d:1578`.

**What is wrong:** The new line `[ -z "$open" ] || [[ " $PLACE_LOST " == *" $spot "* ]] || until=0` clears the remembered blocker when a read shows the ticket free with only a lost place in the way. Its exception keeps the blocker where the lost place is that blocker. The line matters only in this sequence: a read records a blocker, a later read shows the ticket free with a lost place, and the read after that fails. No row reaches it.

- Row 104 with a free ticket has no earlier blocker, and with a held ticket the ticket stays live.
- Rows 105 and 106 fail place fetches but no listing.
- Rows 87 to 90, 100 and 103 fail listings but lose no place, and row 101 replaces a place but fails no read.

The suite's list of staged breaks names neither half of the rule. The skeptic read this from the suite's text and ran no suite.

**Consequence:** The shipped code is right, so this is a contained test gap. If the line were deleted, one failed read after the holder dropped its ticket would bring that holder back. The landing would then report `build:X holds it until ...` and wait on a dropped ticket for up to its remaining life, three hours by default. If the exception were dropped, a known live place ahead would be passed after three polls. Deviation 4 states both behaviours as delivered and cites only row 104, which reaches neither.

**Fix (judged SOUND by the skeptic, who traced both rows against the present code and each break):** Add two rows on the pattern of row 104, each with a wait above about 14 s. PINNED 2026-12-25.

- Plant a live ticket of `build:tOne` (3600 s) and place 1 of `build:tThree`, and make every fetch of a place fail. In `on-ls-remote`, delete the ticket ref at read 2 or 3 and exit 1 for every later read. Expect the landing to go on without a ticket after the three polls, and no exit 6 naming `build:tOne`. PINNED 2026-12-25.
- As a twin, make place 1 the blocker: seen once, then replaced by an object that does not come, then a failed read. Expect the landing to go on waiting for place 1.

**Left-shift gate:** those two rows in `push-main self-test`, and both breaks added to the suite's staged list. See the first red with line 1578 deleted, and the second red with the `$spot` test removed.

### M4 — MEDIUM — no row reaches the bound on failed reads while a place is lost (finding 5)

**Where:** `tools/push-main.sh@7655673d:1564`. The finding cites line 1565; the test stands on 1564.

**What is wrong:** `[ -n "$lost" ] && [ "$polls" -lt "$PLACE_TRIES" ] || break` lets a failed read count as one more poll of an open turn, for three polls at most. Row 104 is the only one that combines a lost place with a failed read, and its stub fails read 2 alone, when `polls` is 0. Row 106 bounds the other path, where listings answer and fetches fail, at the separate test on line 1584. The staged list for row 104 names only the opposite break, an open turn ended by a failed read.

**Consequence:** The shipped code is right, so this is a missing check. If the `polls` half were removed, the suite would stay green. A remote that stops answering after one place was lost would then hold the landing for its whole wait, three hours by default, and end in exit 6. The intended end is `not taken: <why>; landing without one` after three polls.

**Fix (judged SOUND by the skeptic):** Add a row with the ticket free, place 1 of `build:tOne` planted, every fetch of a place failing, and `on-ls-remote` exiting 1 for every read after the first. Run B with `GOV_LANDING_TICKET_WAIT=600` under `timeout -s KILL 180`, as row 106 does. Expect exit 0, `not taken: ... landing without one`, no ticket on the remote and a fixed number of reads. By the skeptic's trace that number is five: read 1 loses the place, reads 2 to 4 fail and sleep, and read 5 ends the wait.

**Left-shift gate:** that row in `push-main self-test`, with the break added to the staged list. See it red with the `polls` test removed, where the kill at 180 s ends it. PINNED 2026-12-25.

### L1 — LOW — the comment above the ticket's rows names the wrong row and leaves rows out (findings 6, 8)

**Where:** `tools/push-main.test.sh@dced029e:2652` (the title), `tools/push-main.test.sh@dced029e:2655` (the rows that use the stub `git`) and `tools/push-main.test.sh@dced029e:2660` (the rows that depend on time).

**What is wrong:** This diff added rows 103 to 111 and updated only part of the comment.

- It says that row 110 sleeps through three polls. Row 110 runs with a wait of 0 on a free ticket and does not sleep. Row 106 is the one that sleeps through three polls, under `timeout -s KILL 180`, and it is not in the list.
- Row 104 sleeps through two waits of 20 s and is listed with one. PINNED 2026-12-25.
- The title says `64-102`, while the skip and failure lines say 64-111.
- The list of rows that put the stub `git` first on the lander's PATH ends at 101. Rows 103 to 106, 108 and 110 use the stub too. Row 108 is the only user of the new `on-place` hook.

**Consequence:** None on behaviour. The comment ends with `No other arm depends on how fast this machine is`, so a reader looking into a red of row 106 on a slow machine is told that time cannot be the cause. Someone who changes the stub would miss six rows.

**Fix (judged SOUND by the skeptics for both findings):**

- Change `110 through three polls` to `106 through three polls, inside a kill at 180 s`. PINNED 2026-12-25.
- Give row 104 `twice 20 s`. PINNED 2026-12-25.
- Retitle the block `64-111`.
- Extend the list of stub rows to `76 to 78, 81, 87 to 90, 92, 94, 100, 101, 103 to 106, 108 and 110`.

**Left-shift gate:** no present leg reads this comment, and the checklist class `comment-claims-a-complete-list` is its home. The stub list alone can be checked: a row in `push-main self-test` can compare it with the rows whose call sets `PATH=$tk_path`. Replacing the typed list with a pointer to that search costs less and cannot go stale.

review-shape kind=diff-review round=2 intensity=full at=synth raw=8 confirmed=7 refuted=0 merged=1 unverified=0 blocker=0 high=0 medium=4 low=3 agents=10 out-tokens=58325 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/push-main.sh@7655673d:1571 | medium | medium | confirmed | I read tools/push-main.sh at 82a3ee0ca4: read_landing_places returns non-zero for any non-empty PLACE_LOST, and line 1571 then sets open=1 without comparing the lost numbers to PLACE_N. I ran the real functions in memory with git and the writes stubbed: free ticket, own live place 1, place 2 unfetchable. With a wait of 0 the head exits 6 with 'it is free, but place 2 could not be read ... it keeps place 1'. With a wait of 200 it sleeps through three polls before it takes the ticket. The base 2f2e70435d takes the ticket at once with rc=0, so this diff introduced it. The function's own header gives the reason for holding as a landing ahead or this landing's own, and neither can hold for a number above a live own place. Suite rows 104 to 106 only make place 1 unreadable. The effect is contained: a delay or a spurious exit 6, never a wrong push. Fix: read_landing_places has one caller and PLACE_LOST is read only there, so filtering once PLACE_N is final also corrects the open flag, the poll count, the printed text and the spot test. A lost number below the own place still holds the turn, and PLACE_NEXT still counts the dropped numbers. | sound | - | new:unread-item-blocks-whatever-its-rank |
| 2 | seams | tools/push-main.sh@7655673d:1571 | medium | - | refuted | duplicate of id=1. It has the same line, cause and consequence: a place numbered above this landing's own live place opens the turn. My probe reproduced the behaviour under id=1. The proposed fix is the same filter of PLACE_LOST above a non-zero PLACE_N, at the end of read_landing_places, and it is sound for the same reasons. | sound | - | - |
| 3 | seams | help/landing.md@6eec0380:152 | low | low | confirmed | I read help/landing.md at 82a3ee0ca4. A grep for 'could not' and 'exit 6' finds only the give-up line at 152 for this case. The entry says 'The landing held back while it tried', but names neither the waiting line nor its exit 6. run_ticket_take prints both: text='it is free, but place N could not be read', then 'waiting up to' or 'and the wait of Ns is over ... (exit 6)'. Lines 38-39 say that after the expiry a still-failing read sends the lander on without a ticket. The new branch under TICKET_UNREAD instead keeps polling while a place is lost and polls < PLACE_TRIES. With a wait of 0 no poll is ever slept, so polls stays 0 and each rerun exits 6 again; arm 105b shows that case. The base has no PLACE_LOST, so this diff introduced it. Documentation only. Fix: three sleeps of 2, 4 and 8 s come to 14 s, so 'about 15 s or more' is correct, and the fix covers both places on the page. | sound | - | class:usage-exit-list-lags-its-function |
| 4 | verification | tools/push-main.sh@7655673d:1578 | medium | medium | confirmed | I read line 1578 and every place arm; no suite was run. The line matters only when until is non-zero from an earlier read, a later read shows the ticket free with a lost place, and the read after that fails. Arm 104 'free' has until 0 when the place is lost. Arm 104 'held' keeps the ticket live, so the else branch is not entered. Arms 105 and 106 fail place fetches but no listing read, and until is never set before the open turns. Arms 87-90, 100 and 103 fail listing reads but lose no place. Arm 101 replaces a place but fails no read. So neither the clearing nor the $spot exception can turn a row red, and the staged-break list for 103-111 does not name them. The consequence is real: without the line, a failed read finds until > now, sets block, and waits on the dropped ticket's holder. Without the exception, a known live place is passed after three polls. The shipped code is right, so the effect is a contained test gap. Fix: I traced both proposed arms. In the first, the present code reaches open turns, spends three polls and goes on without a ticket, while the mutant waits and exits 6 naming build:tOne. In the twin, until and spot 1 are kept, so it waits for place 1, while the mutant falls to 'could not be read' and goes on. Both go red with a wait above about 14 s, and together they cover both halves of the rule. | sound | remembered-state-used-past-its-own-expiry | class:filter-term-no-fixture-reaches |
| 5 | verification | tools/push-main.sh@7655673d:1565 | medium | medium | confirmed | Line 1564 at 82a3ee0ca4 is `[ -n "$lost" ] && [ "$polls" -lt "$PLACE_TRIES" ] \|\| break`, new in this diff. It matters only when a read fails while `lost` is set and `polls` has reached 3. I checked every arm that uses the stub git. Arm 104 is the only one that combines a lost place with a failed ls-remote, and its stub fails read 2 only (`-ne 2`), when polls is 0. Arms 87 to 90, 103 and 110 fail reads with no lost place. Arms 105 and 106 fail place fetches while every listing succeeds, so they reach the separate test at line 1584. The staged list for 104 names only the opposite mutation. Without the `polls` half, each failed read sets open=1 until `left` is 0, so the run ends in exit 6 after the whole wait, and no arm would go red. The shipped code is correct, so the effect is a missing check. The proposed arm reaches the state: read 1 loses the place, reads 2 to 4 fail and sleep for polls 1 to 3 (2+4+8 s), and read 5 breaks to `not taken`. With the mutation, the kill at 180 s makes it red. | sound | - | class:refusal-branch-with-no-arm |
| 6 | verification | tools/push-main.test.sh@dced029e:2660 | low | low | confirmed | This diff added the header text `and 110 through three polls`. Arm 110 runs `--land` with the exported wait of 0 on a ticket just deleted, so it does not poll. Arm 106 is the one that sleeps through three polls, under `timeout -s KILL 180`, and the timing list omits it. Arm 104 loops over held and free with a 20 s wait each, but is listed once. Line 2652 still reads `64-102`, while the fixture comment, skip line and failure line say 64-111. The list of stub-git arms ends at 101, while the `PATH=$tk_path` calls also include 103, 104, 105, 106, 108 and 110. All of this is comment text with no effect on behaviour. The fix's arm list matches that search exactly (107, 109 and 111 do not use the stub), and it corrects each stale statement the claim names. | sound | - | class:comment-claims-a-complete-list |
| 7 | intent | tools/push-main.sh@7655673d:1599 | low | medium | confirmed | Read at 82a3ee0ca4. With `block` empty, `${block:+$spot}` expands to an empty string, which is != 0, so line 1599 picks `A place has no release verb; it expires`. read_landing_places does `continue` on an unfetched place before read_hold_message, so its expiry is never consulted and an expired place still blocks. `polls` is local and starts at 0. With a wait of 0, the second read of the same listing reaches `left <= 0` before any sleeping poll, so every re-run exits 6 while the fetch fails. help/landing.md documents only the `going on without it` line, not this text or the way past it. The base has no such state, so this diff introduced it. Row 105 pins the hint. Graded medium because the operator gets a wrong remedy, but nothing wrong lands and it needs a short wait plus a failing fetch. The fix is sound: the three sleeping polls take 2+4+8 = 14 s, so 30 s normally suffices. The block-empty exit is the only instance of the wrong hint, and the fix covers the help page and the row too. | sound | - | new:refusal-names-a-remedy-that-clears-nothing |
| 8 | intent | tools/push-main.test.sh@dced029e:2655 | low | low | confirmed | The fixture comment lists `76 to 78, 81, 87 to 90, 92, 94, 100 and 101`. A grep for `PATH=$tk_path` at 82a3ee0ca4 also finds arms 103 (3189), 104 (3201), 105 (3211 to 3215), 106 (3225), 108 (3246) and 110 (3267). The diff edited this sentence's continuation to add `on-place` and added those arms without extending the list. Comment only. The proposed list matches the grep exactly: 107, 109 and 111 do not use the stub. | sound | - | class:comment-claims-a-complete-list |
