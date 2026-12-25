**Serves:** diff-review TOOL-aNumberedPlace-1
**Caused-by:** TOOL-aNumberedPlace-1

# aNumberedPlace — Tier-2 closing diff review, round 1

*2026-12-25. Subject: the cumulative diff landing on main, which is the one unit of build aNumberedPlace: waiting landings take the landing ticket in the order of numbered places. The code is in `tools/push-main.sh`, its suite in `tools/push-main.test.sh`, and its operator page in `help/landing.md`. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: NEITHER `specs` nor `context` was supplied to this review. Where a finding cites the unit's spec or brief, its finder read that file in the tree. The checklist had 47 items, acquired by the harness from `--for-diff 465b13c464db5a7ad8932e5ef957d98e0342f929..2f2e70435d`, each assigned to exactly one of 5 lenses: security 10, correctness 10, seams 9, verification 9, intent 9. By design: none supplied, with no caller byDesign and a by-design block of 0.*

**Range reviewed: `465b13c464db5a7ad8932e5ef957d98e0342f929...2f2e70435daf23edeed29b3cbf6d7b120c1f2fc4`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or a HIGH.
Three MEDIUM items are wrong behaviour in the wait for the ticket, and each needs a network fault or a refused write to show.
M1 leaves a landing's place on the remote after it has stopped waiting, so others can wait up to 15 minutes behind nobody.
M2 lets one failed read end a wait although a live ticket holder was already seen.
M3 lets a later landing pass an earlier one whose place could not be fetched, and prints nothing.
None of the three can land a wrong commit, because the ticket grants nothing and the fast-forward rule still decides the push.
The other three MEDIUM items (M4 to M6) are missing suite coverage over code that is correct today.
The three LOW items are a comment, an unasserted hint and an acceptance command that proves nothing.
This verdict rests on source reading and on small probes: the review ran no gate and no suite.

## Review shape

Intensity full, raw 13, confirmed 13, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 6 | 6 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 9 items, 0 BLOCKER, 0 HIGH, 6 MEDIUM, 3 LOW.
Adjudicated tally by raw confirmed finding: 13 findings, 0 BLOCKER, 0 HIGH, 9 MEDIUM, 4 LOW.
The tallies differ because M1 holds findings 2, 4 and 12, and M5 holds findings 7, 8 and 13.
Finding 8 is LOW and sits in M5, which takes the MEDIUM of findings 7 and 13.
Every finding keeps its binding grade.

Run integrity: lenses 5/5 returned, 0 DIED.
Skeptic batches 5/5 returned, 0 DIED.
0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted to unverified, 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and 0 duplicates were found.
Fixes on confirmed findings: 9 judged sound, 2 judged UNSOUND, 2 judged INSTANCE-ONLY (curing the cited instance and leaving its class standing), 0 with none proposed, 0 NOT JUDGED.
Severity on confirmed findings: 0 UNGRADED by the skeptic, 3 RE-GRADED by the skeptic (findings 4 and 9 from low to medium, finding 8 from medium to low).
Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
Lens notes: none supplied, so every lens ran on the kit's generic brief.
The harness showed 0 refuted findings and 0 same-address pairs, so no twin is flagged.
No lens or skeptic batch died, so the run is complete, and the zero yield of the security lens comes from a lens that returned.

## Items

Each address is pinned to the file's blob at the reviewed sha.
Terms used below: the *ticket* is the ref that one landing holds while it lands. A *place* is the numbered ref a waiting landing writes, and it lives 900 seconds after its last write (PINNED 2026-12-25). `run_ticket_take` is the loop that takes, renews or waits for the ticket. *A* and *B* are the two clones of the suite's fixture, landing as `build:tOne` and `build:tTwo`. A *row* is one numbered case of the suite.

### M1 — MEDIUM — a landing that stops waiting can leave its own live place on the remote (findings 2, 4, 12)

**Where:** `tools/push-main.sh@7ab9d1f3:1634`, the only removal of the own place, and `tools/push-main.sh@7ab9d1f3:1645`, the exit that never tries one. The contrary statement is `memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md@a5238b25:104`.

**What is wrong:** The own place is removed in one case only: a ticket write that succeeded with `state` equal to `took`. Two other endings of the wait skip it.

- **Landing without a ticket.** Three `break`s reach the line `not taken: <why>; landing without one`: reads that fail past the blocker's expiry, a ticket commit that could not be made, and a refused ticket write. That exit returns 0 and never looks at `PLACE_N`.
- **A take whose answer was lost.** The push of the ticket lands, but its answer and the second read are both lost. The write answers 1 with `TICKET_UNREAD` set, so the loop goes on. If the last blocker's `until` is still ahead, the loop sleeps and reads again, and finds this landing's own live ticket. The state is then `renewed`, places are not read on that turn, `PLACE_N` still names the live place, and the test for `took` skips the removal.

**Consequence:** The place stays live for up to 900 seconds after its last write (PINNED 2026-12-25), although its landing waits no more. While the ticket is free, every other landing prints `<holder> waits ahead at place <n>` and waits behind a landing that is running or finished. No line reports it, because `place <n> not removed` prints only for a removal that was tried. The spec's detail 3 says that only a failed removal or a killed run leaves a place, which is false, and `help/landing.md` does not name the case. Suite row 87 goes through the first path and asserts nothing about places. The delay ends when the place expires.

**Fix (each finding's fix judged SOUND by its skeptic):** Remove the own place whenever the wait ends with return 0 and `PLACE_N` is not 0.

- In the success branch, drop the test of `state`. `PLACE_N` is set to 0 at the start of each call and a plain renewal never reads places, so a renewal still makes no extra push.
- On the `not taken` path, try the same leased deletion once, and print the existing `place <n> not removed: <why>; it expires` line if it fails. `write_landing_ref` overwrites `TICKET_WHY`, so print the `not taken` line first or save its reason.
- Correct detail 3 and step 6 of the spec.

**Left-shift gate:** two rows in `push-main self-test`. In the first, an `on-push` stub lets the take's push land and exits 1, and the next `ls-remote` fails once while the last blocker's `until` is still ahead. Assert that no place is left. In the second, extend row 87 or row 100 to read the places once the remote answers again. See both red on the present code.

### M2 — MEDIUM — one failed read ends the wait although a live ticket holder was already seen (finding 1)

**Where:** `tools/push-main.sh@7ab9d1f3:1564`, with the exit it falls into at `tools/push-main.sh@7ab9d1f3:1558`.

**What is wrong:** When a place's object does not come, the loop runs `miss=$TICKET_LIST; continue` before it records who blocks it and until when. If that listing showed another holder's live ticket, the fact is lost. If the immediate second read fails, `until` is still 0, so `[ "$until" -gt "$now" ] || break` ends the wait at once with `not taken ...; landing without one`. The same happens on a later turn where the blocker recorded before has just expired.

**Consequence:** The landing goes ahead without a ticket while another landing holds it. One short outage that starts between the listing and the fetch of a place is enough. The lander at the base recorded the holder on the same turn as the answered read, so this is a regression of the rule in the function's own header, that one failed poll does not end the wait. The effect is contained, because the ticket grants nothing and the fast-forward rule still decides the push. Row 101 covers only a second read that succeeds, and row 100 only a first read in which every object came.

**Fix (judged SOUND by the skeptic):** Record the blocker before the second read. When `live` is set, assign `who=$TICKET_HOLDER; until=$TICKET_UNTIL; spot=0` ahead of the call of `read_landing_places`. Where the ticket is free and `AHEAD_N` is not 0, record that place before the `continue` as well. A second read that succeeds overwrites both.

**Left-shift gate:** a row in `push-main self-test`. Plant a live ticket, replace a place before its fetch, and make the second `ls-remote` fail. Assert a line that says the landing waits and no `landing without one`. See it red on the present code.

### M3 — MEDIUM — two failed fetches of a place let a later landing take the ticket past the one that waited first, in silence (finding 3)

**Where:** `tools/push-main.sh@7ab9d1f3:1564`, and the line that leaves the unread place out, `tools/push-main.sh@7ab9d1f3:1470`.

**What is wrong:** A failed read of the places is retried at once, with no sleep. When the same listing fails again, the loop goes on with the unread place left out. `AHEAD_N` is then 0, nothing blocks, and a free ticket is taken. The ticket's own object is treated the other way: when it cannot be read, a blocker already seen still blocks. Step 4 of the spec does say that such a place counts for nobody. No by-design entry was supplied for that choice, and the skeptic judged that its result contradicts the spec's S2 and S8.

**Consequence:** Suppose the ticket is free, `build:tOne` waits at place 1, and both fetches of its object fail through a connection reset or a rate limit of a second. The later landing prints `taken by` and passes the landing that waited first, which is the loss this unit exists to end. No line says that a place was left out. The same can happen to a waiter that was already known, once a renewal gives its place a new object. If the unread place is this landing's own, written from another clone, the call also creates a second place for the same holder, and only the lower one is removed at the take. Only the order is lost, on a narrow fault where listings answer and fetches fail.

**Fix (the finder's was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Whenever `read_landing_places` answers 1 on the same listing, whether the ticket is free or live, treat the turn as unresolved for up to `PLACE_TRIES` sleeping polls. In that time do not take a free ticket and do not create an own place. After that bound print one line that names the place left out, and go on. Step 4 of the spec changes with it. The finder's proposal, to keep polling only while the ticket is free, cures the cited instance alone: with a live ticket an unread own place would still get a second number.

**Left-shift gate:** a row in `push-main self-test` whose `on-fetch` stub exits 1 for the first three fetches of a live planted place. Assert a wait or exit 6 and not a take. Add a case with a live ticket and an unread own place, and assert that no second place is created. See both red on the present code.

### M4 — MEDIUM — no row can fail when the lowest live number is not the one chosen (finding 6)

**Where:** `tools/push-main.sh@7ab9d1f3:1476`.

**What is wrong:** The listing sorts by text, 10 before 2, so the code finds the lowest place by comparing numbers. Rows 92 to 102 plant only places 1, 2 and 3, and no row lists two live places of other holders. Row 98 plants its two foreign places already expired, and row 95 has one own and one foreign.

**Consequence:** The shipped code is correct, and the following breaks would keep every row green: taking the first or the last listed place, comparing numbers as text, or deriving `PLACE_NEXT` from the last line and not the maximum. The same choice for the landing's own place is untested too. Once a branch reached place 10, such a break would name or order waiters wrongly, or keep colliding on a number already used. The suite's note that three landings waiting at once are not checked does not cover this, because one run over planted refs can test it.

**Fix (the finder's was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Add three checks.

1. With the ticket free, plant live places 10 for `build:tThree`, 2 for `build:tOne` and 3 for `build:tThree`. Run B with a wait of 0 and assert exit 6 naming `build:tOne` at place 2. This goes red for first-listed, last-listed and text comparison.
2. Plant a live ticket, run B with a short wait and assert that it creates place 11.
3. Replace the places with two live ones of `build:tTwo`, 10 and 2, under a live foreign ticket. Run B with a wait of 0 and assert that exit 6 says it keeps place 2.

See each red with its own selection line broken, and raise `FLOOR_ASSERTIONS` by the rows added. The finder's proposal, places 10 and 2 alone, cures the cited instance alone: the listing is then 10, 2, so a break that takes the last listed place still picks 2 and stays green.

**Left-shift gate:** the three checks above, in `push-main self-test`.

### M5 — MEDIUM — a place write that loses or is refused has no row (findings 7, 8, 13)

**Where:** `tools/push-main.sh@7ab9d1f3:1605` (the `keepdead` branch), `tools/push-main.sh@7ab9d1f3:1635` and `:1637` (the `not removed` line, and the ticket names set after it), and `tools/push-main.test.sh@20944c8f:2677` (the list of what the rows do not check).

**What is wrong:** The code is correct, and three of its outcomes are reached by no row.

- **A creation that loses.** The brief and the spec both say that a creation which loses its compare-and-swap takes the next number. No row makes a place appear between B's listing and its write.
- **A refused removal of a dead place.** By the unit's deviation 1 it does not count against the landing's own place. The only hook that refuses place writes, in row 97, refuses all of them, so B never has a place of its own there. In row 98 the removal succeeds. The deviation cites only a builder's scratch probe.
- **A removal that fails after a take.** No row makes it fail, so neither the documented `place <n> not removed` line nor the order that sets the `TICKET_` names last is exercised.

Neither the suite's list of what it does not check nor section 7 of the spec names any of the three.

**Consequence:** Without line 1605, three refused removals on a remote that refuses deletions would print `no place kept` and stop the renewals of a place the landing still holds. Its number would expire in a long wait and a later landing would pass it. If a lost creation counted as a refusal, three losses in a row would cost a landing its place. If the names were set before the removal, a removal whose second read also fails would lose the breach report, and also the drop of the ticket while the outage lasts. The last effect is why finding 8 is LOW: once the remote answers, the drop reads the ticket again and recovers.

**Fix:** Finding 7's fix was judged SOUND. The fixes of findings 8 and 13 were REJECTED, and what follows are their skeptics' corrected fixes. The three agree, and the second row below serves all of them.

1. **Lost creations (13).** Widen the fixture's `git` stub to source `on-push` for a push that names a `refs/gov/landing-place/` ref. Before each of B's first three creations reaches the remote, the stub plants the number being created, places 1, 2 and 3, for `build:tOne`. With a wait long enough for several polls, assert that B holds place 4, that places 1 to 3 still name `build:tOne`, and that no `no place kept` line is printed. See it red with an answer of 2 counted as a refusal, then with the lease replaced by a plain `--force`.
2. **Refused deletions (7, 13, and the first part of 8).** An update hook refuses only deletions of landing-place refs, where the new value is all zeros. Plant a long-dead place 1 and a live ticket, and run B with a wait of about 45 s (PINNED 2026-12-25), which gives four or more polls. Assert exactly one refused deletion, no `no place kept` line, exit 6 keeping place 2, and a fresh expiry on B's place. See it red with line 1605 removed. Then drop the ticket and run B again. Assert exit 0, the ticket held by B, and one `place <n> not removed: ...; it expires` line.
3. **The names set last (the second part of 8).** Keep that hook and run B with `--land`, so its own `EXIT` trap drops the ticket. An `on-ls-remote` stub fails every read that names the ticket's ref, from the moment the remote's ticket is B's until the process ends. Assert `landing ticket — dropped by build:tTwo` and no ticket left on the remote. Do not use `--release`, and do not let `ls-remote` recover before the drop, because both read the ticket afresh and hide the break. See it red with the `TICKET_` assignments moved above the removal.

Raise `FLOOR_ASSERTIONS` by the rows added. Any of these left without a row is named both in the suite's `WHAT THIS DOES NOT CHECK` list and in section 7 of the spec.

**Left-shift gate:** the rows above, in `push-main self-test`.

### M6 — MEDIUM — the bound that stops the immediate re-read from looping for ever has no row (finding 9)

**Where:** `tools/push-main.sh@7ab9d1f3:1564`, the test `[ "$TICKET_LIST" != "$miss" ]`.

**What is wrong:** The re-read of a listing comes before the test of the wait bound and before the sleep. Only the comparison with the last missed listing stops it from repeating. Row 101's `on-fetch` stub moves itself away after one use, so the second read always succeeds and the comparison is never false in any row.

**Consequence:** The code is correct today. If the comparison were dropped or broken, a place whose object never arrives would make the lander call `ls-remote` and `fetch` without end, and the suite would stay green.

**Fix (judged SOUND by the skeptic):** Add a variant of row 101 whose stub makes every fetch of a place fail: `exit 1`, without removing itself. Assert that B finishes and passes the unreadable place, with a bounded count of polls. See it red, under a timeout, with `&& [ "$TICKET_LIST" != "$miss" ]` removed. The skeptic judged this against the present code. If M3's fix lands first, the same row must also expect that fix's sleeping polls and its line naming the place left out.

**Left-shift gate:** that row, in `push-main self-test`, run under a timeout so a lost bound reads as a red and not as a hang.

### L1 — LOW — the contract comment of `cmd_prepare` gives the old meaning of exit 6 (finding 5)

**Where:** `tools/push-main.sh@7ab9d1f3:2599`.

**What is wrong:** The comment says `6 another landing holds the ticket`. This diff widened exit 6 to `holds the ticket, or waits ahead for it` in the file's header and in the comment of `run_ticket_take`, whose 6 `cmd_prepare` returns unchanged.

**Consequence:** None on behaviour. A reader of that comment would take exit 6 as proof of a live ticket and suggest `--release`, which finds nothing to release when the blocker is a place.

**Fix (judged SOUND by the skeptic):** Change the comment to `6 another landing holds the ticket, or waits ahead for it`. The skeptic's search of the lander, the help and the skills found no other stale statement of exit 6.

**Left-shift gate:** an assertion in `push-main self-test` that the exit 6 text is the same in the header, in `run_ticket_take`'s comment and in `cmd_prepare`'s comment.

### L2 — LOW — no row asserts the exit 6 hint for a waiter ahead (finding 10)

**Where:** `tools/push-main.sh@7ab9d1f3:1576`.

**What is wrong:** When the blocker is a waiter ahead, exit 6 says `A place has no release verb; it expires` and leaves out the `--release` command. Rows 93, 94 and 101 match only `waits ahead at place 1`, with or without `(exit 6)`.

**Consequence:** The shipped line is right. If the branch were dropped, the line would tell the operator to run `--release --slug <the waiter's build>` against a landing that holds no ticket, and the suite would still pass.

**Fix (judged SOUND by the skeptic):** In row 93, also require `A place has no release verb; it expires` in `out93`, and require that `out93` does not contain `--release --slug tOne`.

**Left-shift gate:** that assertion, in `push-main self-test`.

### L3 — LOW — the positive half of AC12 passes on the page as it was before the unit (finding 11)

**Where:** `memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md@a5238b25:293`.

**What is wrong:** The criterion's second `grep` gives three patterns at once, so it succeeds when any one matches. One of them, `older`, matches inside `holder`. The help page at 465b13c464 already has 14 such lines, and one line with `older` as a word.

**Consequence:** The exit status proves nothing about the ref, the 15-minute life or a lander older than the places. A reader of the printed lines would notice a missing ref or life. Nothing wrong ships, because the page has all three statements.

**Fix (judged SOUND by the skeptic):** Use three commands joined with `&&`: `grep -q 'refs/gov/landing-place/'`, `grep -q 'A place lives 15 minutes'` and `grep -q 'lander older than this order'`, each over `help/landing.md`. Record that each fails on the page at 465b13c464.

**Left-shift gate:** none of the present legs runs a criterion's command at the base. The checklist class `criterion-asserts-what-its-own-command-cannot-show` is the home: a spec author runs each presence command at the base and records that it fails there.

review-shape kind=diff-review round=1 intensity=full at=synth raw=13 confirmed=13 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=9 low=4 agents=11 out-tokens=79513 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/push-main.sh@7ab9d1f3:1564 | medium | medium | confirmed | Traced run_ticket_take at 2f2e7043. With another holder's live ticket and a place object that does not come, read_landing_places returns 1. The first such listing takes `miss=$TICKET_LIST; continue`, before the line that sets who/until. If the next ls-remote fails, TICKET_UNREAD is set and `until` is still 0, so the loop breaks to `not taken ...; landing without one`. The base recorded `seen` on the same turn as the answered read and then slept, so one later failed poll did not end the wait: this is a regression. A single short outage that starts between the listing and the place fetch is enough. The effect is contained, because the ticket grants nothing and the fast-forward rule still decides the push. The fix is sound: it records only blockers that were read live, and a re-read that succeeds overwrites them. | sound | - | class:one-failed-poll-ends-a-bounded-wait |
| 2 | correctness | tools/push-main.sh@7ab9d1f3:1634 | medium | medium | confirmed | Traced in the code. After a wait PLACE_N is n and the ticket is free. The ticket push lands, its answer is lost, and the read inside write_landing_ref fails, so it returns 1 with TICKET_UNREAD set and the loop continues. The old blocker's `until` is still ahead when it dropped its ticket early, so the loop sleeps; the place write is skipped while the read is failed. The next read finds this holder's own live ticket, so block is empty and read_landing_places is not called, which leaves PLACE_N at n. state becomes renewed, and `[ "$state" != took ]` skips the deletion with no line printed. The leftover place blocks later waiters only until its expiry, at most 900 s. The fix is sound: PLACE_N is reset at the start of each call and an ordinary renewal never reads places, so it gains no push. A stale tip only fails its lease and prints the existing line. | sound | - | class:invariant-held-on-one-admission-path |
| 3 | seams | tools/push-main.sh@7ab9d1f3:1564 | medium | medium | confirmed | Traced in the code. A place whose fetch fails is skipped with `rc=1; continue`, so AHEAD_N does not count it. The retry is immediate, and when the listing equals `miss` the function falls through. With a free ticket and AHEAD_N 0, block is empty and the ticket is taken with no line about the unread place. It also happens to a waiter ahead that was already known, once a renewal gives its place a new object: the remembered who/until is ignored because the ticket read itself answered. Spec step 4 states that the place then counts for nobody, but no by-design entry was supplied, and the result contradicts S2 and S8. Only the order is lost, on a narrow fault where listings answer and fetches fail. The fix covers only the free-ticket case: with a live ticket, an unread own place still leaves PLACE_N at 0, so a second own place is created, and only the lower one is removed at the take. | instance | one-failed-poll-ends-a-bounded-wait | class:one-failed-poll-ends-a-bounded-wait |
| 4 | seams | tools/push-main.sh@7ab9d1f3:1645 | low | medium | confirmed | Read run_ticket_take at 2f2e7043. The only removal of the landing's own place is in the `0)` arm of a successful take. Three `break`s skip it and reach 'not taken ... landing without one' at line 1645: reads failing past the blocker's expiry, no ticket commit, and a refused ticket write. PLACE_N can be non-zero at each. The caller then goes on (return 0) and the EXIT trap handles only the ticket. PLACE_LIFE is 900, and other landings treat that live place as ahead once the ticket is free. Row 87 does follow this path: read 1 answers, a place is created, later reads fail, and it asserts nothing about places. Spec detail 3 says only a failed removal or a killed run leaves a place, and help/landing.md does not mention this case. The effect is a real but bounded stall of at most 15 minutes, so I grade it medium and not cosmetic. The fix is sound: one leased delete before the single shared exit line covers every break, saving TICKET_WHY keeps the message right, and a failed delete is reported and expires. | sound | - | class:invariant-held-on-one-admission-path |
| 5 | seams | tools/push-main.sh@7ab9d1f3:2599 | low | low | confirmed | Line 2599 at 2f2e7043 still reads '6 another landing holds the ticket'. The diff changed the header (line 117) to 'holds the ticket, or waits ahead for it' and changed run_ticket_take's contract comment (line 1544). cmd_prepare returns run_ticket_take's 6 unchanged, which now also covers a free ticket with a place ahead, so this diff made the comment incomplete. It is a comment only. A grep of the lander, help and skills found no other stale statement of exit 6, so the one-line fix cures the class. | sound | a-folded-field-leaves-its-row-shape-docs-behind | class:usage-exit-list-lags-its-function |
| 6 | verification | tools/push-main.sh@7ab9d1f3:1476 | medium | medium | confirmed | Read rows 92 to 102. The planted numbers are only 1, 2 and 3. No row lists two live places of other holders: row 98 plants its two foreign ones expired, and row 95 has one own and one foreign. So the `-lt` choice of AHEAD_N, its numeric form, and PLACE_NEXT as a maximum can each be broken with every row green. The disclaimer covers three landings waiting at once, not this selection over planted refs. The shipped code is correct, so this is a contained test gap. The proposed row does not cover everything the claim names. With places 10 and 2 the listing is 10 then 2, so a 'last listed wins' break still picks 2 and stays green. The same lowest-number selection for the landing's own place is also left untested. | instance | - | class:filter-term-no-fixture-reaches |
| 7 | verification | tools/push-main.sh@7ab9d1f3:1605 | medium | medium | confirmed | Read run_ticket_take and rows 92-102 at 2f2e70435d. Only the deletion branch at 1602-1606 sets keepdead, and only on rc=1 with a readable remote. Row 98 is the only row that plants a place dead for over 900 s, and its hook admits the removal. Row 97's no-place hook refuses every place write, so PLACE_N stays 0 and the elif is never reached. Without line 1605, rc=1 counts up refused on the 2nd, 3rd and 4th turns (about 14 s in). That prints 'no place kept' and skips the renewals at 1599 and 1580 while the place is still held. The code itself is correct, so this is an unguarded regression with contained effect. The fix discriminates: a hook refusing only all-zero new values admits place 2, and a wait of about 45 s gives enough turns. | sound | - | class:refusal-branch-with-no-arm |
| 8 | verification | tools/push-main.sh@7ab9d1f3:1637 | medium | low | confirmed | No row makes the removal after a take fail: grep of the test file for the 'not removed' line finds nothing, and in 92, 95 and 102 the deletion is admitted. So line 1635 (documented at help/landing.md:151 and in the spec) and the assign-last order at 1637 are unexercised. The claimed impact is partly overstated. remove_landing_ticket re-reads when TICKET_UNREAD is set, so a drop recovers unless the remote is still unreadable. What is really lost is the breach report (TICKET_UNTIL 0) and a drop during a continuing outage. The fix as worded does not reliably cover the ordering. --release is a new process that reads the ticket afresh, and a drop after ls-remote recovers re-reads it, so both pass with the assignments moved above the removal. The first variant also stays green, because its successful second read refills the names. | unsound | - | class:refusal-branch-with-no-arm |
| 9 | verification | tools/push-main.sh@7ab9d1f3:1564 | low | medium | confirmed | At line 1564 the `continue` happens before the wait bound and the sleep, with rc empty, so only `TICKET_LIST != miss` stops a repeat. Row 101's on-fetch stub moves itself away on its first use and replaces the place, so the second read fetches it and returns 0, which short-circuits the comparison. No other row from 92 to 102 installs a failing fetch of a place; row 78's on-fetch stub concerns the ticket and has no places. So the equal-listing case is never exercised, and losing the comparison would loop on ls-remote and fetch without end while the suite stays green. The code is correct today, so the effect is contained. The proposed row works: with every place fetch failing, the second identical listing goes on, the place is left out, and B takes the free ticket after a bounded number of polls. With the comparison removed, it hangs until the timeout. | sound | - | class:filter-term-no-fixture-reaches |
| 10 | verification | tools/push-main.sh@7ab9d1f3:1576 | low | low | confirmed | tools/push-main.sh@7ab9d1f3:1576 at 2f2e70435d is the only place that picks the place hint over the --release hint. A grep of tools/push-main.test.sh finds no 'release verb' text. The only assertion on an exit 6 hint is line 2766, which covers the ticket-holder case. Row 93's pattern matches only 'waits ahead at place 1, live until' and '(exit 6)', and rows 94 and 101 match only 'waits ahead at place 1', with 101 adding '(exit 6)'. If the spot != 0 branch were dropped, build:tOne would match the slug regex, the line would give a useless --release command, and those rows would still pass. The shipped behaviour is correct, so this is only a test gap over hint text. The fix works because out93 is a wait-0 exit 6 whose blocker is a build slug. | sound | - | class:refusal-branch-with-no-arm |
| 11 | verification | memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md:293 | low | low | confirmed | I re-ran the probe. The page at 465b13c464 has 14 lines matching 'older', nearly all from 'holder', and line 133 has 'older than the ticket'. The ORed grep therefore already succeeds at the base. The impact is overstated: AC12 says the command finds the ref, the life and the older lander, so someone reading the -n output would notice a missing ref or '15 minutes', neither of which is in the base page. The exit status still proves nothing, and the 'older' part is met by the existing line 133 even when read by eye. The page as shipped has all three statements (lines 52, 58 and 165), so nothing wrong ships. All three proposed patterns match the new page, each on a single line, and none matches the base page. | sound | criterion-asserts-what-its-own-command-cannot-show | class:criterion-asserts-what-its-own-command-cannot-show |
| 12 | intent | tools/push-main.sh@7ab9d1f3:1645 | medium | medium | confirmed | I traced both paths in run_ticket_take. (a) The breaks for a failed read past the blocker's expiry, for a commit that could not be made and for a refused ticket write all reach the 'not taken ... landing without one' exit. That exit returns 0 without touching PLACE_N, so a live place stays and no line reports it. (b) When the take's push lands but its answer and the second read are lost, rc is 1 and TICKET_UNREAD is set, so the loop continues. If the last blocker's until is still ahead, it sleeps and reads again, then finds its own live ticket. That branch skips read_landing_places, so PLACE_N keeps its earlier value, state becomes renewed, and the removal guarded by state = took is skipped. Spec detail 3 says only a failed removal or a killed run leaves a place, which is false. The effect is contained: later waiters are held up for at most the 900 s life. The fix holds: PLACE_N is reset to 0 at the start of each call, so a plain renewal still skips the removal. On the not-taken path the 'not taken' line must be printed before the deletion, because write_landing_ref overwrites TICKET_WHY. | sound | - | class:invariant-held-on-one-admission-path |
| 13 | intent | tools/push-main.test.sh@20944c8f:2677 | medium | medium | confirmed | The coverage gap is real and this diff introduces it. I read rows 92 to 102: none makes a place's creation meet a ref that appeared after the listing. No place row uses an `on-push` stub, and the stub matches a landing-place ref only on ` fetch `. The spec says 'A creation that lost thus takes the next number', and the brief (line 30) says the same. Neither the suite's WHAT THIS DOES NOT CHECK list (:2676-2677) nor spec section 7 names the gap; both name only clock skew, a network remote and three or more waiters, plus the attended wait in the suite's list. `keepdead` (tools/push-main.sh@7ab9d1f3:1602-1605) and `place <n> not removed` (:1635) have no arm: grep finds neither in the suite, and deviation 1 cites only a builder's probe. The shipped code reads correctly, so the effect is contained to missing regression coverage. The impact is partly overstated. A lost creation counted as a refusal costs one sleep, and the next poll creates the next number, so order is lost only after three losses in a row. Dropping the lease overwrites nothing either: in a scratch repo, a plain push of a second parentless commit to an existing refs/gov/landing-place/main/1 was rejected as non-fast-forward, and only --force overwrote it. The fix as written is unsound because its first row goes red under neither staged break. With the lease removed the push is still rejected, and with rc 2 treated as a refusal B still ends at place 2 one poll later, with place 1 still tOne. It also adds no arm for the `place <n> not removed` line it names. Its second row, on refused deletions, does discriminate. | unsound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
