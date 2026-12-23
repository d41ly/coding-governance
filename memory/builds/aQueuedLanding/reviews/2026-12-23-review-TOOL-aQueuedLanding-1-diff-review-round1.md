**Serves:** diff-review TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 TOOL-aQueuedLanding-3
**Caused-by:** TOOL-aQueuedLanding-1

# aQueuedLanding — Tier-2 diff review, round 1

*2026-12-23. Subject: the cumulative diff landing on main, build aQueuedLanding's three units and its records. TOOL-aQueuedLanding-1 adds the landing ticket, a ref on the remote that lets one build at a time land. TOOL-aQueuedLanding-2 makes an override of the bar file the reds it leaves as one ask of the overriding build. TOOL-aQueuedLanding-3 makes the carry check read a build's own merge of the default branch by its first parent. Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `2199c446a025c1c1743a60dfb45e5780cb695556...a76fa33d82e5fa0e9775162edfc6490186206b0e`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER.
Two items are HIGH, nine are MEDIUM and two are LOW.
H1: the carry check passes a merge that reverts another build's landed files.
H2: an override of the bar records that nothing is owed after a bar that was scoped, ran on a dirty tree or was cut by its wall.
Both HIGH items certify something that was not checked, each on a narrow path.
Fold both before the landing, with each new arm seen red on the present code first.
Of the MEDIUM items, M1 to M5 are wrong behaviour and M6 to M9 are missing checks on code that is correct today.
M1 publishes a machine name and a local path to the remote, so fold it before an attended landing runs with the ticket on.

## Review shape

Intensity full, raw 17, confirmed 16, refuted 0, merged 1, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 2 | 0 | 1 | 0 | 0 | 1.00 |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 13 items, 0 BLOCKER, 2 HIGH, 9 MEDIUM, 2 LOW.
Adjudicated tally by raw confirmed finding: 16 findings, 0 BLOCKER, 4 HIGH, 10 MEDIUM, 2 LOW.
The tallies differ because H2 holds three findings (3, 4, 16) and M4 holds two (7, 17).
Every finding keeps its binding grade.
Two binding grades are the skeptic's: finding 3 went from medium to high, and finding 11 from high to medium.

Run integrity:

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- 0 contradictory verdicts and 0 orphaned duplicate refutations were demoted to unverified.
- 1 duplicate refutation was counted as a merged confirmation: finding 8, a duplicate of finding 7. It is in the appendix and in no tally above.
- 0 spurious verdicts were discarded, and there were 0 duplicates.
- Fixes on confirmed findings: 9 judged sound, 3 judged UNSOUND, 4 judged INSTANCE-ONLY (curing the cited instance and leaving its class standing), 0 with none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 2 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.

Intent: neither `specs` nor `context` was supplied, so the lenses had only the range's commit messages.
The specs quoted below were read from the tree by the finders and skeptics themselves.
Checklist: 56 items, acquired by the harness from `--for-diff 2199c446a025c1c1743a60dfb45e5780cb695556..a76fa33d82e5fa0e9775162edfc6490186206b0e`, each assigned to exactly one lens: security 12, correctness 11, seams 11, verification 11, intent 11.
By design: none supplied, and the checklist's by-design block held 0.
The harness showed 0 refuted findings and 0 same-address pairs, so no twin is flagged.

Each address below is `<path>@<blob>:<line>`, the blob being the file's at a76fa33d.

## Items

### H1 — HIGH — a merge that reverts another build's landed files passes the carry check as this build's own (finding 1)

**Where:** `tools/push-main.sh@5cf6e622:1682`, the new first-parent rule in `resolve_commit_build`. The folder read it relies on is at line 1669.

**What is wrong:** The rule gives a merge to its first parent's build when no folder and no subject claim answered. The folders come from `git show --pretty=format: --name-only <merge>`, which prints a combined diff: only the paths that differ from every parent. A file resolved to one parent's copy is not printed. A `merge -s ours origin/main`, or a merge that discards another build's clean change, therefore shows no folder at all. Its other parent is an ancestor of the advertised tip, so the rule answers this build's slug. On two real merges the read printed 0 paths against 41 for a diff with the first parent (ff3f7cd7), and 2 against 154 (0ca044cc).

**Consequence:** `--prepare` and `--land` publish the revert of another build's landed files. Before this diff the same merge read `unknown`, was FOREIGN and was refused. Spec 3 promises that a merge which edits another build's folder is that build's, and its Not-checked note discloses only files outside build folders. `check_merge_losses` reads lexicon definitions, not record files, so nothing later catches it. The path is narrow, hence HIGH.

**Fix (judged SOUND by the skeptic):** Before returning the first parent's build, compare the merge with the clean result. Run `git merge-tree --write-tree <p1> <p2>` and diff its tree against the merge's tree. Any other build's folder in that diff makes the merge that build's. An octopus merge or a failed merge-tree stays `unknown`. `git merge-tree` exits 1 on an ordinary conflict and still prints a tree, so only other exits count as its failure. Add two arms beside F7l: one resolves zOther's folder with `git checkout --ours`, one merges with `-s ours`. See both red on the present code. A true conflict in zOther's folder needs an own-side commit there, which is FOREIGN on its own line, so each arm must assert the merge's own line, as `check_foreign_merge` does.

**Left-shift gate:** the two arms in the `push-main self-test` leg. Add a bug-class entry for a combined diff read as "what this merge changed".

### H2 — HIGH — an override says no red is owed after a bar that never judged the whole commit (findings 3, 4, 16)

**Where:** `tools/memory-tree/build_records.py@b18feb7e:738`, the `judged = any(...)` line of `write_owed_ask`. The false line is printed at 741.

**What is wrong:** `judged` is true when any one ledger row carries HEAD's sha from a run whose id does not open with `pass-` or `pay-`. It does not ask whether that run was a whole bar. Three kinds of run pass the test and should not:

- A scoped run, whose guards skipped legs. A skipped leg writes no row (finding 16).
- A run on a dirty tree, or on a tree that moved. The rows carry HEAD's sha, but the committed content was not what ran (findings 3 and 16).
- A run that hit its wall. Finished green legs get rows, and unfinished legs get none or keep an old one, though the run's verdict is RED (finding 4).

`run-gates.sh` already marks the first two: ledger field 7, `full`, is `1` only under GATE_FULL on a clean tree that did not move. `read_ledger_rows` drops that field.

**Consequence:** With no red row in the ledger, the override prints `owed reds · none, the bar at <sha8> left no leg red` and files no ask. This is the one record meant to hold what an override left unproven, and it gives a false all-clear. Where some leg is red, the ask omits `the whole bar is owed`. A skeptic reproduced the false `none` in a scratch repository, and this clone's ledgers already hold such runs. Spec 2 line 184 says the approximation asks `for too much and never too little`, which is false here. It needs such a run before an override, a narrow path, hence HIGH.

**Fix:** The skeptics judged the fixes of findings 3 and 4 INSTANCE-ONLY and REJECTED finding 16's. This is their class-level fix, joined with the corrected plant change.

- Have `read_ledger_rows` return field 7 as `full`.
- Treat HEAD as judged only when a row at HEAD has `full` equal to `1`, is not a `pass-` or `pay-` run, and its run has a `gate-run/<run id>/verdict` file that reads GREEN, RED or HOST with no `wall_breach` line. With any of that missing, say the whole bar is owed.
- In the plant, make `write_ledger` write field 7 as `1` by default, with a way to leave it empty per row. Give the cases that model a full bar (`two red legs`, `a second record`, `a green bar`) a completed run record.
- Add cases for a green row with field 7 empty, a red row with field 7 empty, a `full` row whose run was cut by the wall, and a `full` row with no run record. Each must hold `the whole bar is owed`.
- Correct the definition of `a bar judged HEAD` and the `never too little` sentence in spec 2, and the module docstring at lines 39-47.

Finding 3's proposal, the `full` test alone, cures only the scoped, dirty and moved cases. Finding 4's proposal, the verdict file alone, cures only the wall case.

**Left-shift gate:** the four new cases of the `override-reds` plant, run by the `memory-hygiene self-test` leg. Add a bug-class entry for one row of a partial run read as proof of the whole run.

### M1 — MEDIUM — an attended landing publishes the machine's name and a local path to the remote (finding 2)

**Where:** `tools/push-main.sh@5cf6e622:1374`, written into the pushed message at line 1485.

**What is wrong:** Without `--slug`, the ticket's holder is `<host>:<absolute git dir>`. It goes into the commit message pushed to `refs/gov/landing-ticket/<branch>`. This repository has `RUN_CLAIMS="on"` and a github.com remote, so a bare attended landing reaches it.

**Consequence:** Anyone who can read the remote's refs can read the machine's name and the path. For a clone under a home directory, the path holds the OS user name. Deleting the ref does not reliably remove the object from the host, and every waiting lander prints the value. `help/landing.md` does not say so, and spec 1 line 99 chose the form without weighing it. The leak gives information and no access, hence MEDIUM.

**Fix (judged SOUND by the skeptic):** Make the attended holder opaque, for example `attended:` plus twelve characters of a digest of host and git dir. The holder is only compared for equality and printed, so no reader breaks. Print the local path only on this machine's own stderr. Change arm 67 to assert that neither the host nor the path is in the pushed message.

**Left-shift gate:** the changed arm 67 in the `push-main self-test` leg. Add a bug-class entry for a local identity written into a published ref.

### M2 — MEDIUM — one failed read ends the wait for a ticket another build holds (finding 5)

**Where:** `tools/push-main.sh@5cf6e622:1460`, `read_landing_ticket || break` in `run_ticket_take`.

**What is wrong:** The line runs on every poll, not only the first. One failed `git ls-remote` leaves the loop, prints `not taken … landing without one` and returns 0, even when a live holder was already seen. A full default wait makes about 360 reads.

**Consequence:** The waiter lands while the other build still holds a live ticket. That can move main under the holder's prepared merge and void its bar, which the ticket exists to prevent. The fast-forward rule still guards correctness, so the cost is a wasted bar.

**Fix (judged SOUND by the skeptic):** Once a live foreign ticket has been seen (`said` is not empty), treat a failed read as one more poll: sleep and retry until `end`. Keep today's immediate exit when the first read fails. Add an arm where the remote is unreadable for one poll while `build:tOne` holds the ticket, and assert that the waiter does not print `landing without one`.

**Left-shift gate:** that arm in the `push-main self-test` leg. Add a bug-class entry for a bounded wait that one failed poll ends.

### M3 — MEDIUM — after a failed read, a finished landing leaves its own ticket behind and says nothing (finding 6)

**Where:** `tools/push-main.sh@5cf6e622:1441`, the first test of `remove_landing_ticket`. The names it tests are blanked at line 1388, and line 2564 reaches the same silent return.

**What is wrong:** `read_landing_ticket` blanks the tip and the holder before it reads. If that read fails, `remove_landing_ticket` sees an empty tip and returns 0 with no line. If only the object fetch fails, the tip is set and the holder is empty, and the holder test returns 0 the same way. So `--prepare` can take a ticket, `--land` can fail one read and still land main, and the drop at exit does nothing.

**Consequence:** The finished build's ticket blocks every other landing until it expires, three hours by default, or until someone runs `--release`. The function's header promises `one line either way`, and `help/landing.md` promises a `not dropped` line. Neither is printed.

**Fix:** The skeptic judged the finder's fix INSTANCE-ONLY. This is the class-level fix. Have `read_landing_ticket` set a `not read` flag on every return 1 and clear it on every return 0. In `remove_landing_ticket`, when the ticket is on and that flag is set, read once more before the tip and holder test. If that read also fails, print `not dropped: $TICKET_WHY` and return 1. Add one arm for a failed ls-remote and one for a failed object fetch. The finder's proposal tests an empty tip, so it cures the failed ls-remote alone.

**Left-shift gate:** the two arms in the `push-main self-test` leg. The class is already recorded as `route-names-an-output-its-actor-never-emits`.

### M4 — MEDIUM — the breach report blames a landing that held the ticket properly (findings 7, 17)

**Where:** `tools/push-main.sh@5cf6e622:2585`, the condition above the `print_ticket_breach` call at 2587.

**What is wrong:** The code reads the state `renewed` as proof that the ticket was held while main moved. It never compares the move with the time the ticket was taken. The path, where `verdict.tree` is not `build-tip`:

1. Build A prepares, and its ticket expires.
2. Build B takes the ticket, lands and drops it.
3. A runs `--land`. The state is `took`, the prepared merge is void, and the exit is 1 with the new ticket kept.
4. A runs `--land` again. The state is now `renewed`, so B's commits are listed as having moved main `while build:A held the ticket`.

**Consequence:** The report says B `did not wait for the ticket`. B did wait, and landed before A's ticket began. The operator looks for a `--no-verify` push that never happened. The exit code and the refusal are correct either way, hence MEDIUM.

**Fix:** The skeptic REJECTED finding 7's fix, and this is the corrected one. Record the default branch's tip in the ticket when it is taken: read `refs/heads/$def` in the same ls-remote as the ticket, write it as a `base: <sha>` line on `took`, and keep it unchanged on a renewal. In the breach branch of `cmd_land`, keep the existing guards and pass that base as the old tip instead of `m^1`. Print nothing when the base is missing. Finding 17's fix was judged SOUND, and its first form is this same recorded tip. Its fallback, staying silent when the merge is older than the ticket, must not be used: finding 7's skeptic showed that it also hides a real breach after a ticket is retaken over an older merge that is still valid.

Add two arms. In the first, another build lands properly before the retake, and `--land` run twice names nothing. In the second, a ticket is retaken over a still valid older merge, a `--no-verify` push follows, and that push is named.

**Left-shift gate:** the two arms in the `push-main self-test` leg. Add a bug-class entry for a state that says "held now" read as "held since".

### M5 — MEDIUM — `new ask --keep` over an ask already filed prints `exists` and drops the KEEP row (finding 9)

**Where:** `tools/memory-tree/gov_record.py@11b02c10:288`, the `exists` branch. The key is derived at line 118.

**What is wrong:** `derive_ask_key` leaves out `--keep` and `--sev`. When the key matches a filed ask, the door prints `exists` and exits 0 without comparing either value with the rows that ask holds.

**Consequence:** A caller who re-runs the command with `--keep` is told the ask exists, and no KEEP row is written. For a finished build, backlog check V10 stays red, which is what `--keep` was added to prevent. A changed `--sev` level or reason is dropped the same way. V10 names the ask later, so the effect is contained.

**Fix:** The skeptic judged the finder's fix INSTANCE-ONLY. This is the class-level fix. In the `exists` branch, compare every supplied value the key leaves out with the rows held for that ask: the `--sev` level and reason with its SEV row, and `--keep` with a KEEP row. Where one is missing or differs, exit 2 naming the ask id and the row that was not written. Print `exists` only where all are held. Add ask-door cases that replay with an added `--keep` and with another `--sev` level, each expecting the refusal. The finder's proposal covers `--keep` alone.

**Left-shift gate:** the two cases of the `ask-door` plant, run by the `memory-hygiene self-test` leg. The class is already recorded as `content-key-omits-a-supplied-input`.

### M6 — MEDIUM — no arm makes a ticket write lose to another landing's write (finding 11)

**Where:** `tools/push-main.sh@5cf6e622:1424`, the lease on the ticket's push. The branches never reached are `return 2` at 1428 and `2) continue` at 1496. The arms are 64 to 75 of `tools/push-main.test.sh@28f1c7e2`.

**What is wrong:** Every planted ticket is written before the lander starts. Arm 64's waiter writes only after the holder has dropped, and arm 71's refused write takes `return 1`. So the compare-and-swap between two landings that read the same free ref is never exercised. The suite's list of staged breaks and its `DOES NOT CHECK` note both omit it.

**Consequence:** Replacing the lease with `--force`, or treating a lost write as `landing without one`, leaves the suite green. Two builds could then both believe they hold the ticket. The shipped code is correct, and the hook, the fence and the fast-forward rule still decide every push, hence MEDIUM.

**Fix:** The skeptic REJECTED the finder's fix, because a ticket planted from `pre-push` lands after git has read the remote's refs, so a staged `--force` would never go red. This is the corrected fix. Plant the competing ticket after `read_landing_ticket` and before the ticket's push connects. For example, put a one-shot `git` wrapper first on the lander's PATH. On a `push` that names `refs/gov/landing-ticket/main`, it writes a live `build:tOne` ticket into the bare remote and then execs the real git with the same arguments. With `GOV_LANDING_TICKET_WAIT=0`, assert that B exits 6, that the one-shot fired, and that the ref still names `build:tOne`. Stage `--force` in place of the lease, then `return 1` in place of `return 2`, and see each red. Raise `FLOOR_ASSERTIONS` by one.

**Left-shift gate:** that arm in the `push-main self-test` leg, with both staged breaks added to the suite's own list.

### M7 — MEDIUM — two of the three breach-report calls have no arm (finding 12)

**Where:** `tools/push-main.sh@5cf6e622:2642` (the race branch of `--land`) and `tools/push-main.sh@5cf6e622:2901` (the race branch of the attended landing).

**What is wrong:** Arm 72 moves main before `--land` starts, so it reaches only the call at 2587. The race cases `race-once` and `race2-once` run in a fixture without `RUN_CLAIMS`. No arm races main while a ticket is held.

**Consequence:** Either call can be removed or given the wrong range with the suite green. Renewing the ticket on attempt 2 is untested too. Spec 1 line 178 requires the breach line on a race in either path, and `help/landing.md` documents it. The line is a diagnostic and no push depends on it, hence MEDIUM.

**Fix (judged SOUND by the skeptic):** In the ticket fixture, have the stub pre-push hook push one commit to main from the other clone with `--no-verify`, once, during A's push. Run this for `--land` and for the attended landing. Assert the breach line with that commit's short sha, a landing on attempt 2, and no ticket left. Stage the removal of each call and see its arm red.

**Left-shift gate:** the two arms in the `push-main self-test` leg. The class is already recorded as `observed-by-claim-no-arm-discharges`: S7 cites AC9, whose arm reads one of three places.

### M8 — MEDIUM — the ticket drop on a re-run `--land` has no arm (finding 13)

**Where:** `tools/push-main.sh@5cf6e622:2564`, the ticket read and `TICKET_DROP=1` in the branch where HEAD is already the remote's tip.

**What is wrong:** Arm 61 covers the `already held` exit, but no ticket is on the remote by then and it asserts nothing about one. No arm of 64 to 75 runs `--land` with HEAD equal to the tip.

**Consequence:** This branch clears the ticket when a landing's push succeeded but its process died before the exit drop. If the read or the flag is lost, the re-run exits 0 and leaves the dead ticket. Other landings then wait until it expires or is released, and the suite stays green. The code is correct today.

**Fix (judged SOUND by the skeptic):** After A lands, plant a live `build:tOne` ticket and re-run `--land --slug tOne`. Assert exit 0, `already held` and an absent ref. Then plant `build:tTwo` and assert that the ref is untouched. Stage the removal of `read_landing_ticket` at this line and see it red.

**Left-shift gate:** that arm in the `push-main self-test` leg.

### M9 — MEDIUM — two documented refusals of the ticket have no arm (finding 14)

**Where:** `tools/push-main.sh@5cf6e622:1369` (exit 2 on a malformed or zero life or wait) and `tools/push-main.sh@5cf6e622:1525` (exit 3 of `--release` when the remote does not answer).

**What is wrong:** The suite sets the two variables only to 0, 40 and 900, all valid where they are used. No arm asserts either message.

**Consequence:** If the validation regressed, a life of 0 would write tickets that are born expired, which silently turns the feature off. A `--release` that answered 1 instead of 3 would say there was nothing to release when the remote was never read. `help/landing.md` and spec 1 document these exits. The code is correct today.

**Fix (judged SOUND by the skeptic):** Add one arm that runs `--prepare` with `GOV_LANDING_TICKET_LIFE=0`, then `3h`, then `GOV_LANDING_TICKET_WAIT=1234567`, asserting exit 2, the message and an unchanged ref each time. Add one arm that points clone A's origin at a missing path, runs `--release --slug tOne` and asserts exit 3. Stage the removal of the regex and of the `-eq 0` test.

**Left-shift gate:** the two arms in the `push-main self-test` leg.

### L1 — LOW — the `NOT FILED` line hands over the ask's text without the flags its door needs (finding 10)

**Where:** `tools/memory-tree/build_records.py@b18feb7e:765`, the `NOT FILED` return of `write_owed_ask`. The finding cites line 782, which is the next function. `help/charter.md@10e24a77:144` repeats the advice.

**What is wrong:** The function had just passed `--family`, `--sev`, `--clause accept` and `--keep` to the ask door. The recovery line prints only `file it with gov_record.py new ask: <text>`.

**Consequence:** Someone who follows the line is refused for the missing `--family` and `--sev`, and for the missing accept clause where one is required. Nothing mentions `--keep`, so the hand-filed ask can lack its KEEP row and red V10 once the build is finished. A retyped accept clause also gives another content key, so a later override at the same HEAD files a second ask. Only the recovery advice is affected.

**Fix (judged SOUND by the skeptic):** Build the argument list once and render the line from it with `shlex.join`, so that it is a complete `gov_record.py new ask` command. Where the failure came before the list was built, name the flags that are owed. Have the three `NOT FILED` cases of the plant assert that `--keep` is in the line, and update the sentence in `help/charter.md`.

**Left-shift gate:** those three assertions in the `override-reds` plant, run by the `memory-hygiene self-test` leg. The class is already recorded as `remedy-offered-before-the-check-that-refuses-it`.

### L2 — LOW — the arm for the owed-reds plant does not assert how many cases ran (finding 15)

**Where:** `tools/memory-tree/check-memory-hygiene.test.sh@d7a5d4a3:4256`.

**What is wrong:** The arm asserts only `PASS override-reds`. The arm twelve lines above asserts `PASS ask-door — 20 cases`. The plant's PASS line recites a fixed list of case names whatever number ran.

**Consequence:** A case dropped from `check_owed_plant` still prints PASS with every name, and the assertion floor does not move. No product behaviour is affected.

**Fix (judged SOUND by the skeptic):** Assert the count, as the ask-door arm does: `hit 'build-records: PASS override-reds — 13 cases'`. Stage one `check_case` call removed and see the arm red. H2's fix adds cases to this plant, so fold H2 first and assert the count that results.

**Left-shift gate:** the counted assertion itself, in the `memory-hygiene self-test` leg.

review-shape kind=diff-review round=1 intensity=full at=synth raw=17 confirmed=16 refuted=0 merged=1 unverified=0 blocker=0 high=4 medium=10 low=2 agents=11 out-tokens=91791 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=4 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/push-main.sh@5cf6e622:1682 | high | high | confirmed | Read resolve_commit_build at tools/push-main.sh@5cf6e622:1660-1690. Folders come only from `git show --pretty=format: --name-only`, a combined diff that omits any path equal to one parent. Re-run: ff3f7cd7 prints 0 paths against 41 for `diff ^1`; 0ca044cc prints 2 against 154. So a `-s ours` merge, or one that restores first-parent copies of zOther's files, yields no folder and no claim. It passes the ancestor test and recurses to the first parent, which answers this build's slug. The base has no such branch and answered `unknown`, so it refused. Nothing later in cmd_land covers it: check_merge_losses reads lexicon definitions only. The tip is already an ancestor of the branch, so --prepare publishes the revert. The spec's row P3 promises that a merge editing another build's folder is that build's, and its Not-checked note discloses only files outside build folders, so this is not by design. One narrowing: a true textual conflict in zOther's folder needs an own-side commit touching that folder, which is FOREIGN on its own line. The live shapes are `-s ours` and a discarded clean change, a narrow path, hence high. Fix: comparing with the clean merge-tree catches both shapes. `git merge-tree` exits 1 on an ordinary conflict and still prints a tree, so only other exits may count as its failure; otherwise 0ca044cc, whose combined diff shows resolutions in DECISIONS.md and backlog/TOOL.md, would go back to unknown. | sound | - | new:combined-diff-read-as-what-a-merge-changed |
| 2 | security | tools/push-main.sh@5cf6e622:1374 | medium | medium | confirmed | tools/push-main.sh@5cf6e622:1374 sets TICKET_ME to `${HOSTNAME:-$(uname -n)}:$(git rev-parse --absolute-git-dir)` when no --slug is given. Line 1485 writes it as `holder:` into the commit message that write_landing_ticket pushes to refs/gov/landing-ticket/<branch>. .unattended.conf:134 has RUN_CLAIMS="on" and origin is a github.com URL, so a bare attended landing reaches it. At the base, the lander's HOSTNAME uses are local lock pid files only. help/landing.md does not mention the host or the path. The spec chose this form at line 99 but does not weigh the disclosure. The effect is a leaked machine name and path, not access, so medium. Fix: TICKET_HOLDER is only compared for equality with TICKET_ME and printed, and the hint regex matches only `build:` holders, so an opaque per-clone digest breaks no reader and removes the value from every pushed ticket. | sound | - | new:local-identity-written-to-a-published-ref |
| 3 | security | tools/memory-tree/build_records.py@b18feb7e:738 | medium | high | confirmed | tools/memory-tree/build_records.py@b18feb7e:738 sets `judged` from any row whose head is HEAD and whose run is not pass-/pay-. read_ledger_rows returns fields 3, 6 and 9 and drops field 7. In run-gates.sh the ledger block writes status and HEAD_SHA for each executed leg and only blanks `lfull` when GATE_FULL is unset, the tree was not clean or the tree moved. So a green bar over an uncommitted fix leaves ok rows at HEAD, and the override prints `none, the bar at <sha> left no leg red` and files nothing. The module docstring's NOT CHECKED text names only manifest membership and reuse-cache legs, and the spec defines the predicate without weighing a dirty tree. This is a false all-clear on the record meant to hold the debt, reached through an override after such a bar, hence high. It shares line 738 with id=4 but has a different trigger. Fix: requiring full=1 cures the dirty, moved and scoped cases. A GATE_FULL bar on a clean tree that the wall cut still writes full=1 rows for the legs that finished, because lfull never reads the breach, so that instance is left standing. | instance | - | new:partial-run-row-read-as-the-whole-run |
| 4 | correctness | tools/memory-tree/build_records.py@b18feb7e:738 | high | high | confirmed | In run-gates.sh the reader loop does `[ -f "$WORK/wall.breach" ] && break`. Control then reaches the ledger block, which skips legs with no `.sec` file and carries old rows forward or leaves none. The wall's own `exit 1` comes only later, after its RED verdict with a `wall_breach` line is written. So finished green legs get rows at HEAD and an unfinished leg gets none, or keeps an older green one. tools/memory-tree/build_records.py@b18feb7e:738 then finds one row at HEAD, `red` is empty, and it prints `none, the bar at <sha> left no leg red` and files nothing. Neither the docstring nor the spec discloses this. It needs a wall breach with no red row in the ledger, a narrow path to a false all-clear, hence high. Fix: reading the run's verdict file cures the wall case, and a missing record falls back safely to owed. A dirty-tree bar or a scoped bar can end with an ordinary GREEN verdict and no wall_breach, so those bars would still count as having judged HEAD. | instance | vacuous-any-over-an-empty-input | new:partial-run-row-read-as-the-whole-run |
| 5 | correctness | tools/push-main.sh@5cf6e622:1460 | medium | medium | confirmed | Read at a76fa33d82. In run_ticket_take, line 1460 is `read_landing_ticket \|\| break`, and it runs on every poll, not only the first. The break reaches the `not taken ... landing without one` line and `return 0`, even when `said` is already set for a live foreign holder. read_landing_ticket returns 1 on a single failed `git ls-remote`, or a fetch that fails twice for the same tip, with no retry. The nap caps at 30 s and the default wait is 10800 s, so a full wait makes about 360 reads. The code is new in this diff. Spec section 4 step 1 says a failed read takes S6's exit, but it does not consider a holder already seen live, and the result defeats the spec's goal that no other landing voids the prepared merge. The fast-forward rule still guards correctness, so the cost is a wasted bar. The fix is sound: it covers both ways the read can fail, keeps the immediate exit for a first read, and stays bounded by `end`. | sound | - | new:one-failed-poll-ends-a-bounded-wait |
| 6 | correctness | tools/push-main.sh@5cf6e622:1441 | medium | medium | confirmed | Read at a76fa33d82. read_landing_ticket blanks TICKET_TIP and TICKET_HOLDER before its ls-remote. If that read fails in --land's take, run_ticket_take breaks and returns 0 with both empty. After the push lands, line 2619 sets TICKET_DROP=1, and the EXIT trap calls remove_landing_ticket, whose first test (line 1441) returns 0 silently on an empty tip. The ticket --prepare took stays live on the remote for the rest of its life. Line 2564 (`read_landing_ticket \|\| :`) reaches the same silent return. This contradicts the function's `one line either way` header and the `not dropped` line in help/landing.md. Other landings wait until expiry or --release, so the effect is contained. The fix is instance-level because its condition is an empty TICKET_TIP. read_landing_ticket can also fail after setting TICKET_TIP, when the object fetch fails twice. That leaves the tip set and the holder empty, so the holder test returns 0 silently in the same way. | instance | route-names-an-output-its-actor-never-emits | class:route-names-an-output-its-actor-never-emits |
| 7 | correctness | tools/push-main.sh@5cf6e622:2585 | medium | medium | confirmed | Traced at a76fa33d82. The first --land after another build landed finds no live ticket of its own, so the state is `took` and `since` is now. check_prepared_merge fails because m^1 is not R, and it exits 1 with TICKET_DROP unset, so the ticket stays. The second --land finds its own live ticket, so the state is `renewed` with that later `since`. m is not in R and m^1 is, so lines 2585-2587 call print_ticket_breach m^1 R. That lists the other build's proper landing as having moved main `since` a time after it landed, and says it did not wait. Nothing compares the ticket's age with the move. This needs prepared-merge mode and a repeated --land instead of the advised --prepare, and the harm is a false diagnosis. The proposed fix removes this false report but also silences true ones. If a ticket expires while main is unmoved, --land (or an idempotent --prepare, which keeps the old merge) takes a new ticket over an older, still valid merge. If a --no-verify push then moves main, the next --land is `renewed` with m older than `since`, so the real breach that S7 promises to name, and today's code names, is no longer reported. | unsound | - | new:held-now-read-as-held-throughout |
| 8 | seams | tools/push-main.sh@5cf6e622:2585 | medium | - | refuted | duplicate of id=7. It has the same line (2585), the same cause (TICKET_STATE=renewed read as proof the ticket was held across the move) and the same path of two --land runs after another build's proper landing. The defect itself is real and is confirmed under id 7. The proposed condition is the same comparison of `since` with the prepared merge's commit time, so it has the same fault: it silences a real breach when the ticket was retaken over an older merge that was still valid. | unsound | - | - |
| 9 | seams | tools/memory-tree/gov_record.py@11b02c10:288 | medium | medium | confirmed | derive_ask_key (tools/memory-tree/gov_record.py@11b02c10:118-123) keys text, unit, pointer and clauses only. The replay loop at 286-289 prints `exists` and returns 0 without looking at `keep` or at before.rows, so a --keep given over an ask already held without one writes nothing and says nothing. The base has no --keep in this file, so this diff introduced it. The docstring says KEEP rows are not keyed, but nothing tells the caller the flag was dropped. The only replay with --keep (`a second record`, tools/memory-tree/build_records.py@b18feb7e:2799) passes it both times, and the ask-door replay case passes none. The effect is contained: V10 (tools/memory-tree/backlog.py@5e898b0b:1181-1200) stays red and names the ask, so the drop is noticed later. The fix cures --keep. The same branch also drops a differing --sev level or why, another unkeyed input, and the fix leaves that standing. | instance | content-key-omits-a-supplied-input | class:content-key-omits-a-supplied-input |
| 10 | seams | tools/memory-tree/build_records.py@b18feb7e:782 | low | low | confirmed | write_owed_ask passes --family, --sev, --clause accept and --keep to write_new_ask (tools/memory-tree/build_records.py@b18feb7e:755-759), but its NOT FILED return (765-766) prints only `file it with gov_record.py new ask: <text>`. help/charter.md:142-144 says to file by hand from that text. write_new_ask refuses without --family or --sev, and without an accept clause where asks.acceptance is refuse; it does not mention --keep, so a hand filing can lack the KEEP row and meet V10 once the build is finished. Clauses are keyed, so a retyped accept clause also gives another key. The spec's template for the line has the same gap. Only the recovery advice is affected: the record stands and the refusals name most of the missing flags. Rendering the line from the one argv list cures it, and the text the plant asserts stays in the line. | sound | - | class:remedy-offered-before-the-check-that-refuses-it |
| 11 | verification | tools/push-main.sh@5cf6e622:1424 | high | medium | confirmed | I read arms 64 to 75. Every write_ticket_plant runs before the lander starts, arm 64's waiter writes only after the holder's ticket is dropped, and arm 71's refused ref leaves the tip unchanged, so it takes `return 1`. No arm reaches `return 2` (tools/push-main.sh@5cf6e622:1428) or `2) continue` (1496), and the suite's list of staged breaks and its `DOES NOT CHECK` note both omit the lease. A lease swapped for --force would stay green. I grade it medium: the shipped lease code is correct, and the ticket grants nothing, since the hook, the fence and the fast-forward rule still decide every push. The proposed fix does not prove the lease. pre-push runs after git has read the remote's refs, so a ticket planted there is refused by the remote's own old-value check. In a scratch repository, a ref planted from pre-push survived both --force-with-lease and --force ('reference already exists'). Planted before the push started, the lease refused it ('stale info') and --force overwrote it. The staged --force would therefore never go red. | unsound | - | gate:push-main self-test |
| 12 | verification | tools/push-main.sh@5cf6e622:2642 | medium | medium | confirmed | print_ticket_breach is called at tools/push-main.sh@5cf6e622:2587, 2642 and 2901. In the suite, `did not wait for the ticket` appears only in arm 72, which moves main before --land starts and so reaches 2587 alone. The race-once and race2-once stubs belong to the earlier fixture, not the RUN_CLAIMS=on one, and the plant-once and take-once hooks of the fence fixture move lease refs, never main. No arm therefore races main with a ticket held, and either race-branch call, or the renewal on attempt 2, can break unseen. The spec (line 178) requires the breach line on a race in either path. The effect is contained, since the call prints a stderr diagnostic and the push outcome does not depend on it. The proposed arms cover both paths: a commit pushed to main from pre-push makes the outer push fail as a race, as the existing race stubs do from the gate. | sound | - | class:observed-by-claim-no-arm-discharges |
| 13 | verification | tools/push-main.sh@5cf6e622:2564 | medium | medium | confirmed | tools/push-main.sh@5cf6e622:2563-2567 reads the ticket and sets TICKET_DROP only in the HEAD = R branch. The file has no TICKET lines at the base, so the branch is new. remove_landing_ticket returns 0 silently when TICKET_TIP is empty, so losing the read or the flag leaves the ticket in place at exit 0. I read arms 64 to 75: none runs --land with HEAD equal to the tip. Arm 61 asserts only the exit code, the notice tips and 'already held', never a ticket. One overstatement: this is not the only recovery, since --release and expiry also clear the ticket. That and the absence of a present malfunction keep it at medium. The fix plants a live ticket of its own holder and then another's, and removing the read would turn the first case red. | sound | - | gate:push-main self-test |
| 14 | verification | tools/push-main.sh@5cf6e622:1369 | medium | medium | confirmed | The exit 2 check at tools/push-main.sh@5cf6e622:1369-1372 and the exit 3 at line 1525 are both new in this diff. A grep of push-main.test.sh finds neither 'six digits' nor 'did not answer the read', and the two variables are only ever 0 (wait), 900 (wait) and 40 (life). Arm 73 covers the exit 1 and exit 0 answers of --release and no unreachable remote. help/landing.md:64 documents exit 3, and spec 1 line 117 documents exit 2. The code is correct today, so this is a contained test gap. The proposed values exercise the regex and the zero test separately, and the missing-path origin exercises the failed read. | sound | - | gate:push-main self-test |
| 15 | verification | tools/memory-tree/check-memory-hygiene.test.sh@d7a5d4a3:4256 | low | low | confirmed | tools/memory-tree/check-memory-hygiene.test.sh@d7a5d4a3:4256 asserts 'build-records: PASS override-reds' with no count, while line 4244 asserts 'PASS ask-door — 20 cases'. build_records.py prints '{cases} cases: ' followed by a fixed literal list of names, so a dropped check_case call still prints PASS with every name. I counted 13 check_case calls in check_owed_plant, so the proposed string matches what is printed. Other count-less hits exist, but this is the only one the diff added. No product behaviour is affected. | sound | - | gate:memory-hygiene self-test |
| 16 | intent | tools/memory-tree/build_records.py@b18feb7e:738 | high | high | confirmed | tools/memory-tree/build_records.py@b18feb7e:738 sets judged from any one row at HEAD whose run id is not pass- or pay-, and read_ledger_rows drops field 7. tools/run-gates/run-gates.sh@f41a8522:6319 sets that field to 1 only under GATE_FULL on a clean, unmoved tree, and guard-skipped legs keep their old row and old head. I called write_owed_ask in a scratch repo whose ledger held one ok row at HEAD with field 7 empty and one ok row at another head. It printed 'owed reds · none, the bar at 9c6eb7ac left no leg red' and filed nothing. This clone's ledgers hold such runs, one with a single row. The spec's 'too much and never too little' is therefore false. It needs a scoped or dirty run at HEAD with no red before the override, a narrow path, so high. The full == 1 test is the right cure, but the fix as written breaks the plant: write_ledger leaves field 7 empty for every case, and 'two red legs' asserts that the ask lacks 'the whole bar is owed'. Marking only the green-bar rows as full would turn that case red. | unsound | - | new:partial-run-row-read-as-the-whole-run |
| 17 | intent | tools/push-main.sh@5cf6e622:2585 | medium | medium | confirmed | Established by reading the code, not by running it. `print_ticket_breach` is absent at the base, so this diff introduced the behaviour. Trace, where `verdict.tree` is not build-tip (under build-tip, `cmd_land` makes a new merge instead of refusing): 1. A's ticket expires after `--prepare`. B's `run_ticket_take` reads it as not live, takes it, lands and drops it. 2. A's first `--land` finds no live ticket, so the state is `took` with since=now. `check_prepared_merge` refuses because the merge's first parent is not R. The `renewed` test at 2585 is false, so it is silent and exits 1. `cmd_land` sets TICKET_DROP only at 2565 (HEAD already at the tip) and 2619 (landed), so the ticket stays. 3. A's second `--land` finds its own live ticket, so the state is `renewed` and `since` is carried over from step 2. The merge m is A's unpushed one, so it is not an ancestor of R, while m^1 is. Both graph guards pass and `print_ticket_breach "$m^1" "$R"` runs. That function checks only a non-empty state, an unexpired `until` and a non-empty range. It never compares the range with TICKET_SINCE. It therefore lists B's commits as having moved main 'while build:A held the ticket, since <T>' and says they 'did not wait for the ticket'. Both statements are false. A `--prepare` that landed without a ticket, followed by a first `--land` that took one, reaches the same state. The comment above the call ('THE TICKET WAS HELD ACROSS THE MOVE') assumes that `renewed` proves this, and it does not. Arm 72 covers only a real `--no-verify` push and main's own older merge. The effect is limited to a false diagnostic: the exit code and the refusal are correct either way, hence medium. Fix: the two race call sites use a tip read after the take, so 2585 is the only faulty site. Staying silent when the prepared merge predates TICKET_SINCE cures it, because `--prepare` takes the ticket before it reads the tip, so a merge made under the hold has a first parent read under the hold. Recording the tip in the ticket also works if it is read after any wait, just before the ticket write, and the existing graph guards stay. The proposed arm exercises the failing sequence. | sound | - | new:held-now-read-as-held-throughout |
