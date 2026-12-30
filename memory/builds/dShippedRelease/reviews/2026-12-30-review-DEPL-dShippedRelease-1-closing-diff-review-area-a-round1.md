**Serves:** diff-review DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145
**Caused-by:** DEPL-dShippedRelease-1

# Closing diff review, round 1, area A (landing and the loop): dShippedRelease

Tier-2 · 2026-12-30 · on `branch/angry-blackburn-eca782` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). Round 1 of this build is run as three area reviews over one range. This one covers `tools/loop`, `tools/runtime`, `tools/unattended`, `tools/roles`, `tools/push-main.sh`, `tools/push-main.test.sh`, `tools/hooks`, `.githooks` and `.claude`, plus a seam where another path breaks one of these. The range also holds merges of `main`, whose content other builds reviewed. The build's own change alone is `git diff 391f0ab173d9c51f362e10cfe0e000cf2dc64048...HEAD` over those paths. Every line reference below is pinned to its blob at the reviewed sha `277876b4`.

**Reviewed range:** `bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f...277876b47669bf486a396fb5bd89108355e7fb5e`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. The 19 confirmed findings form 15 items, 3 HIGH and 12 MEDIUM. H1 lets a landed build stay open for good after one failed wake, with nobody told. H2 and H3 let text that any session wrote stand as the owner's consent. This verdict covers area A alone. The other two area reviews hold their own.

## Review shape

Intensity **full** · raw **19** · confirmed **19** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

**Tally by item:** 0 BLOCKER, 3 HIGH, 12 MEDIUM, 0 LOW, 15 items. **Tally by raw confirmed finding:** 0 blocker, 6 high, 13 medium, 0 low, 19 findings. The two differ because H1 holds findings 5, 10, 13 and 17, and M4 holds findings 8 and 9. Every finding keeps its binding grade. Finding 14 is the one a skeptic regraded, from high to medium.

**Run integrity.** Lenses: 5/5 returned, 0 died. Skeptic batches: 5/5 returned, 0 died. Contradictory verdicts demoted to unverified: 0. Orphaned duplicate refutations demoted: 0. Duplicate refutations counted as merged confirmations: 0. Spurious verdicts discarded: 0. Duplicates: 0. Unverified findings: 0 answered uncertain, 0 with no usable verdict. Every figure is zero, so the run is complete over the paths it was given.

**Fixes on confirmed findings.** 12 judged sound, 3 judged unsound, 4 judged instance-only, 0 with none proposed, 0 not judged. Severity: 0 ungraded by the skeptic, 1 regraded by it.

**Inputs.** 1 spec document was supplied as `specs`. The checklist held 211 items from `--for-diff bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f..HEAD`, each given to one lens: security 43, correctness 42, seams 42, verification 42, intent 42. By design: the caller's `byDesign` and 3 invariants from the checklist. Lens notes were supplied for all five lenses. No refuted finding and no same-address pair was shown, so there is no twin to flag.

## Findings

| item | severity | findings | where | in one line |
|---|---|---|---|---|
| H1 | HIGH | 5, 10, 13, 17 | `tools/runtime/waits.py` | a failed close counts as done, so the landed build never closes |
| H2 | HIGH | 1 | `tools/runtime/intake.py` | any text filed under a past landing is ratified |
| H3 | HIGH | 2 | `tools/loop/deploy_items.py` | any session's mail reply is read as the owner's decision |
| M1 | MEDIUM | 3 | `tools/loop/deploy_items.py` | a remote record steers a report write outside the repository |
| M2 | MEDIUM | 18 | `tools/push-main.sh` | a landing that was held back is recorded as landed |
| M3 | MEDIUM | 7 | `tools/loop/deploy_items.py` | a remote that did not answer reads `refused` |
| M4 | MEDIUM | 8, 9 | `tools/loop/deploy_items.py` | a failed git read is taken as an empty answer |
| M5 | MEDIUM | 4 | `tools/loop/deploy_items.py` | one unreadable item stops the landing queue for every build |
| M6 | MEDIUM | 11 | `tools/loop/deploy_items.py` | a walk stopped at exit 4 never writes the landing record |
| M7 | MEDIUM | 12 | `tools/push-main.sh` | a repeated records landing removes the next run's queue place |
| M8 | MEDIUM | 6 | `tools/loop/deploy_items.py` | a disposed review can leave its wait open for good |
| M9 | MEDIUM | 19 | `tools/runtime/cadence.py` | the build's own records commit hides the landing from the wake |
| M10 | MEDIUM | 14 | `tools/runtime/cadence.py` | no leg runs any cadence plant |
| M11 | MEDIUM | 15 | `tools/runtime/kits_cut.py` | the session-start cut's decision is never tested |
| M12 | MEDIUM | 16 | `tools/unattended/unattended.test.sh` | the assertion floor stayed below the new arms |

### H1 · HIGH · A `core-settled` wake whose close failed is recorded as done, so the landed build never closes

**Findings:** 5 (high), 10 (high), 13 (high), 17 (high).
**Where:** `tools/runtime/waits.py@57ffa300:107`, returning at `tools/runtime/waits.py@57ffa300:114`, read at `tools/runtime/waits.py@57ffa300:510`.

**What is wrong.** `run_core_settled_wake` returns the raw exit of `--deploy close`. Its caller, `run_wait_wakes`, computes `done = ...["wake"](w) is not False`. An integer is never `False`, so exits 2, 3 and 124 all count as done, and the wake lease is released `--as landed`. Its sibling `run_release_wake` maps its exit to a bool and does not have the fault. `run_request_wake` has the same fault, because it returns the raw exit of `lifecycle.wake_request`, which is 2 when the remote did not answer.

**Consequence.** A landed build has a filed red, and the patch's green verdict wakes its close. If the remote drops for that moment, the close exits 2. If the landing ticket, the landing queue or the build's lock is held, the late records landing exits 3. In both cases the wait already reads `woken` and nothing declares it again. `check_wake_due` then refuses that lease name for good, and only an `open` wait is ever raised to the owner. The build stays open, and no line and no owner item says so. `help/runtime.md` and `help/deploy.md` both promise a retry. No fixture drives this path: the one `core-settled` sweep in `deploy_fixture.py` covers a close that declared its wait again.

**Fix (class level).** Fix the contract for every row of `WAIT_KINDS`.

- Each wake returns an explicit done or not-done bool, and `run_wait_wakes` treats anything but `True` as not done.
- `run_core_settled_wake` returns `rc == 0` and declares nothing again itself. After any other exit the lease is released without `--as landed`, so the next sweep runs the close again. Where the close itself declared the wait again on a filed red, the wait reads `open`, and `check_wake_due` skips it until the next verdict.
- `run_request_wake` maps its exit too: `True` on 0, `True` on a 3 whose fresh wait was declared, `False` on a read or write that did not complete, and `True` on a permanent refusal such as an absent request.
- Add `waits_fixture.py` cases for a close that exits 2, 124, and 3 on a held landing, each requiring a second sweep to run the wake again. Add one for exit 3 on a filed red that keeps its `flow.wait-ceiling` deadline. Add a `deploy_fixture.py` case whose close meets a held landing ticket: the first sweep prints `not done, so the next sweep runs it again`, and a second sweep after the ticket is freed lands the close. See each red on today's `return rc` first.

**Fix verdicts.** Findings 5 and 17: the finder's fix was REJECTED, and the skeptics' correction is what stands above. Finding 10: judged INSTANCE-ONLY. The class-level fix above is the skeptic's, and the finder's proposal cures the `core-settled` wake alone. Finding 13: judged SOUND, returning `False` on exit 2 and on exit 3 with the wait still `woken`. Finding 10's skeptic also allows `True` on exit 3 with the wait open again. That ends the same way as `rc == 0`, because a wait woken again runs under a new lease name.

**Left shift.** The new cases belong to the leg `runtime waits fixtures`. A table-driven case there should run every `WAIT_KINDS` wake with a stub that exits 2 and require `not done`, so a wake added later is covered.

### H2 · HIGH · Any text filed under a past landing is ratified as a build request

**Findings:** 1 (high).
**Where:** `tools/runtime/intake.py@77ec3336:309`.

**What is wrong.** `check_landing_ratifies` ratifies a request from its receipt's `build` and `sha` alone. It receives neither the request's key nor its text. `run_file` accepts any text on stdin under `--origin landing --build <slug> --sha <sha>`. The `mailbox` arm beside it binds its proof to the exact text, and this arm does not.

**Consequence.** Any session can file arbitrary text by naming a landed build, and `intake.py ratifies <key>` then answers `ratifies · landing`. `ratify.py` accepts that as the witness, `placement.py` admits any disposition for it, `new` included, and the terminal-build rule is waived for a patch. Text copied from a hostile message can become a ratified build request this way. The grade is high and not blocker because a session has to run the filing verb.

**Fix.** The finder's fix was REJECTED. The skeptic's corrected fix: pass the request key and its kept text into `check_landing_ratifies`.

- At filing in `write_intake`, and again at reading, admit a `landing` receipt only where the whole text is `default-branch-red <sha>` or `landing-review <sha> <finding id>` for the receipt's own sha.
- At filing, check the form alone, because patches are filed before the landing's `review` field reads `disposed`.
- Only at the read in `check_landing_ratifies`, require the finding id to be a confirmed row of the disposed report. An undisposed or unread report there is a reason not to ratify.
- Add a red-first case that files free text under a real landing and expects `does not ratify`, and one that a real disposal still files and then ratifies.

**Left shift.** Run both cases under the leg `runtime selftest`. Add one arm that files the same free text under every origin and requires that none ratifies it, so a new origin cannot open the path again.

### H3 · HIGH · Any session's mail reply is read as the owner's decision

**Findings:** 2 (high).
**Where:** `tools/loop/deploy_items.py@3e87dca1:1304`, with the same reading in `print_item_rows` at `tools/runtime/owner_items.py@4f58a581:524` and the open write door in `write_mail_answer` at `tools/unattended/unattended.sh@54f2e99a:4270`.

**What is wrong.** `read_build_items` takes the owner's decision from any line of a mail reply that starts `owner <word>` or `decided <word>`, not only the first. It does not check who sent the reply, whether the option was offered, or any proof. `owner_items.py answer` demands a terminal proof before it posts, but never writes that proof into the reply. `unattended.sh --mail answer project <id> <body file>` posts the same reply for any session with no proof.

**Consequence.** Under `landing.order = owner-orders`, a reply holding `owner land-next` admits a landing the owner never ordered. A reply holding `owner leave-queue` removes another build from the landing queue. On a release hold, `owner <option>` lets a build close without a release, although `run_hold_close` insists on an interactive terminal for that act. The skeptic's stubbed probe, with another build as the sender, printed `admitted`. The grade is high and not blocker because a session has to post the reply.

**Fix (judged SOUND by the skeptic).** Make the proof travel with the answer, and check it at the read.

- `run_answer` writes the terminal proof into the reply.
- `write_mail_answer` refuses a body with an `owner ` or `decided ` line for a question whose subject opens `owner item`, unless `owner_items.py` is the caller.
- One shared reader serves `read_build_items` and `print_item_rows`. It accepts only a reply sent by `project`, on the first body line, whose option is among the item's `options:`. For `decided`, the option must also equal the item's default and its deadline must have passed.
- Move the fixtures that post `owner <option>` through plain `--mail answer project`, `write_answer` in `kit_release.py` and those of `deploy_fixture.py`, to the proven form in the same change.
- Seen red: a reply posted by plain `--mail answer` must not admit.

**Left shift.** Put the planted reply in the leg `deploy items`, and its twin for `print_item_rows` in `runtime owner fixtures`. Plant one reply per missing fact: wrong sender, option not offered, no proof, decision on a later body line.

### M1 · MEDIUM · A remote landing record can steer a report write outside the repository

**Findings:** 3 (medium).
**Where:** `tools/loop/deploy_items.py@3e87dca1:3838`, in `write_landing_report`, over the unchecked field `check_landing_body` admits at `tools/loop/deploy_items.py@3e87dca1:1782`.

**What is wrong.** `write_landing_report` builds its path from the `builds` field of the landing record on the remote. `check_landing_body` checks the rendering, the sha and the outcome, and never that `builds` holds build slugs. Its own docstring says that anyone with push rights can write that ref.

**Consequence.** With `builds: ../../../../OUTSIDE`, `record-clean` and `dispose-with-reason` create folders and a file above the repository. `run_review_disposal` then refuses the path, but it returns 2 and does not raise, so the rollback in `write_guarded` never runs and the file stays. The skeptic reproduced this on a scratch root. It is contained: the file name ends in `-landing-<sha8>.md`, and a person or the review step has to run the verb.

**Fix (judged SOUND by the skeptic).** In `check_landing_body`, refuse a record whose `builds` words are not all build folder names, by the existing `check_slug`, or whose `units` do not all match `UNIT_ID`. In `write_landing_report`, call `test_report_path(report, slug, root)` before `write_guarded`, and treat a non-zero disposal exit for a file it just wrote as a rollback. Add a plant with `builds: ../../x` that expects a refusal and no file.

**Left shift.** Run the plant in the leg `deploy items selftest`. The class has no entry yet: a write path joined from an unvalidated input. The existing entry `tree-removal-path-from-an-unvalidated-input` covers removals only.

### M2 · MEDIUM · The attended lander can record a landing it never made

**Findings:** 18 (medium).
**Where:** `tools/push-main.sh@62363cec:2052`, with the late read of `LAND_PRIOR` at `tools/push-main.sh@62363cec:3456`.

**What is wrong.** On the attended path, `push-main.sh --slug X`, `check_queue_admission` and `run_ticket_take` run before `LAND_PRIOR` is set. When one of them stops the landing with exit 5, 6 or 1, `write_landing_outcome` sees an empty prior tip. It resolves the sha from the local default branch, finds that the remote holds it, and answers `landed-ungated` before it reaches the `held` and `admission-error` branches.

**Consequence.** It needs an attended run from a local main that holds nothing the remote lacks. The lander prints that nothing was pushed, yet records `class: landed-ungated` for another build's tip, and `write_queue_leave` writes `queue-exit --why landed`. Build X loses its place in the landing queue although nothing of it landed. This clone then holds a false outcome record, which `outcome` and `--deploy record` prefer over the remote's answer. When X is admitted and main equals the remote, the class is `nothing-pushed` and the same exit row is written. The effect is contained because the build can queue again at the tail.

**Fix (judged SOUND by the skeptic).** In `write_landing_outcome`, let the `remote-after` test give a landed class only when a push was tried, `LAND_TRIED` being non-empty, or when a prior tip was read that lacked the sha. With no push tried, exits 5 and 6 are `held` and `LAND_UNASKED` is `admission-error`. In `write_queue_leave`, do not write `landed` for the attended path's `nothing-pushed` unless the landed commit holds the build's queued sha. The class-level fix of M7 gives that second rule for every path, so build the two together.

**Left shift.** A row in the leg `push-main self-test`: local main equal to the remote, two queued builds, `--slug` of the second. Expect the class `held` and no exit row. See it red first.

### M3 · MEDIUM · A remote that did not answer reads as a refused landing

**Findings:** 7 (medium).
**Where:** `tools/loop/deploy_items.py@3e87dca1:1690`.

**What is wrong.** Where the lander left no fresh record and its exit is not in `EXIT_CLASSES`, `derive_landing_class` compares the advertised tip with HEAD. An unread tip is `None`, so the function answers `refused` and drops the reason. Lander exits 0 and 4, which both mean the push landed, reach this line too.

**Consequence.** If the lander died after its push, or could not write its record, while the network is down, `--deploy land` exits 4 with the route back to Test. It also releases the ticket and writes the refused exit row. The commit may already be on the default branch, so this is a verdict nobody observed. It needs a missing record and a silent remote together, and nothing wrong is pushed.

**Fix (judged SOUND by the skeptic).** Return `(head, "unreachable")` when `read_advertised_tip` gives no tip, and print its reason. That class already has exit 3 and a route back to `item.deploy.land`. For the case where the tip was read, use `check_landing_held` or merge-base containment, which also closes the ask DEPL-dShippedRelease-149. Add a plant with a lander stub that exits 0 with no record and a remote that is gone, owing `unreachable` and exit 3.

**Left shift.** Run the plant in the leg `deploy items`, next to one where the tip was read and is newer than HEAD.

### M4 · MEDIUM · A failed git read is taken as an empty answer

**Findings:** 8 (medium), 9 (medium). They cite two functions and share one defect and one fix.
**Where:** `tools/loop/deploy_items.py@3e87dca1:2787` in `derive_merge_stale`, and `tools/loop/deploy_items.py@3e87dca1:1146` in `read_queue_entries`. The skeptics named the same shape at `tools/loop/deploy_items.py@3e87dca1:2077`, `tools/loop/deploy_items.py@3e87dca1:4256` and `tools/loop/deploy_items.py@3e87dca1:4346`.

**What is wrong.** `read_git` returns `(exit, stdout)` and never raises. These calls take `[1]` and drop the exit, at places where empty output is itself a valid answer. A git call that failed therefore reads as a clean result.

**Consequence.** Each needs one transient git failure, which the ask DEPL-dShippedRelease-165 has recorded on this node.

- `derive_merge_stale` (finding 8): a failed diff reads as nothing moved. A product commit above the prepared merge is missed, the old GREEN is used, and `result: current` is written with exit 0. The lander's own checks still stand before a push.
- `read_queue_entries` (finding 9): a failed log reads as an empty queue. `queue-exit` answers `no entry to leave` with exit 0, so a refused build stays at the head and holds the others back. A queued build can also get a second entry.
- `check_records_tree`: a failed status reads as a clean tree.
- `run_landing_records`: a failed status reads as no records owed, so mailbox copies and review records are silently not committed.

**Fix (class level).** Both fixes were judged INSTANCE-ONLY, and the skeptics' class-level fix is one helper. Add to `deploy_items.py` a git read that returns stdout and raises `ValueError`, naming the command and its exit, where the exit is not 0. Use it wherever empty output is taken as an answer: the diff in `derive_merge_stale`, the log in `read_queue_entries`, the `for-each-ref` of the landing cache at line 2077, the status in `check_records_tree`, and the per-pattern status that builds `owed` in `run_landing_records`. Test each by failing that one call and requiring exit 2 with nothing written. The finders' proposals cure the instances they cite alone: finding 8's covers `derive_merge_stale` and `check_records_tree`, and finding 9's covers `read_queue_entries`.

**Left shift.** One plant per site in the leg `deploy items selftest`. A static check in the same leg should also refuse a new `read_git(...)[1]` over `diff`, `log`, `status` or `for-each-ref` outside the helper, with the reviewed exceptions listed.

### M5 · MEDIUM · One unreadable item stops the landing queue for every build

**Findings:** 4 (medium).
**Where:** `tools/loop/deploy_items.py@3e87dca1:1151` in `read_queue_entries`, and the unguarded calls in `derive_landing_queue` at `tools/loop/deploy_items.py@3e87dca1:1276`.

**What is wrong.** `read_queue_entries` raises on the first commit of the shared queue that lacks a key. `derive_landing_queue` calls `derive_queue_skip` for every build's newest entry with no guard, so a fault in build A is raised while build B asks to land. Such faults are a parent with two replacements, or a README that does not parse.

**Consequence.** The queue ref is shared and append-only. After one malformed commit, every `admit` on every node ends in `admission-error`, and no verb can repair it, because each one reads through the same function. In the second form, one live build's fault blocks every other build until its holder repairs it. It fails closed, so nothing lands wrongly.

**Fix (judged SOUND by the skeptic).** Judge each item on its own. Pass over a queue commit that is neither an entry nor an exit row, with one printed line naming its sha, since it grants nobody a place. In `derive_landing_queue`, catch `ValueError` per entry and turn it into a skip that keeps its place, `("idle", "it does not read: <why>")`. Raise only when the unreadable entry belongs to the build that asks. Keep `RemoteUnanswered` fatal. Seen red: a queue with one garbage commit, and one with another build's broken README, must each still admit a sound build. Keep the refused git read of M4 outside this catch, since a log that failed says nothing about any entry.

**Left shift.** Both red cases go into the leg `deploy items`. The class is already on the checklist, `one-unreadable-item-voids-the-batch-verdict`.

### M6 · MEDIUM · A deploy walk stopped at exit 4 never writes the landing record

**Findings:** 11 (medium).
**Where:** `tools/loop/deploy_items.py@3e87dca1:2748`.

**What is wrong.** The walk writes the landing record past a stopped `item.deploy.core` only for exits 3 and 2. `core` also stops with exit 4, when the bar's run is past `runtime.act-ceiling` or has no start stamp. The walk then returns before `deploy.record`, the only creator of `refs/gov/landing/<sha>`.

**Consequence.** After a bar that died, the lander finds its log and never starts it again, so every later walk in that clone stops at the same place. The landing stays missing from the records that the release tick, `kits.cut`, intake ratification and the review read. The skeptic narrowed the claim: another node has no log, starts its own bar and does write the record. Running `--deploy record` by hand recovers it.

**Fix (judged SOUND by the skeptic).** Include `EXITS["route"]` in the exits for which the `WALK_RECORD_ON_HOLD` item runs, and still return core's own exit. Add a walk case whose bar log exists with no `.started` stamp and no landing record. The first walk must exit 4 and leave a record with `core: pending`. See it red on the current code.

**Left shift.** Run that case in the leg `deploy items`, once per non-zero exit that `core` can return, so that a new exit needs a row.

### M7 · MEDIUM · A repeated records landing removes the next run's place in the queue

**Findings:** 12 (medium).
**Where:** `tools/push-main.sh@62363cec:2003`.

**What is wrong.** `write_queue_leave` writes no row for a records-only landing, by `QUEUE_RECORDS`, which only `check_queue_admission` sets. When `--land` is run again and HEAD is already the remote tip, `cmd_land` exits 0 before that call. The mark is then empty, the class is `nothing-pushed`, and `queue-exit --why landed` is written. The function's own comment and unit 125 S34 say that such a landing writes no row.

**Consequence.** A `landed` row takes out every standing entry of the build, whatever its tree. If the build's next run has already queued, it silently loses its place and is queued again at the tail. This needs a landing repeated by hand while its commit is still the tip.

**Fix (class level).** The finder's fix was judged INSTANCE-ONLY: it marks records-only landings alone. The skeptic's class-level fix: on `nothing-pushed`, never write the whole-build `LEFT_LANDED` row. Take out only the standing entries whose recorded `sha` is the landed commit or an ancestor of it, one row per tree, under a reason that matches by tree. A later run's entry then stands, whether the repeated landing was records alone or a full landing that carries units forward.

**Left shift.** Extend the `queue-records-landing` case with a second plain `--land` of the same HEAD after the next run queued, and add the same row for a full landing. Both entries must still stand. The class is on the checklist, `amendment-leaves-its-other-half-standing`.

### M8 · MEDIUM · A disposed landing review can leave its wait open for good

**Findings:** 6 (medium).
**Where:** `tools/loop/deploy_items.py@3e87dca1:3722`.

**What is wrong.** `write_disposal` sets `review` to `disposed`, then closes the `landing-review` wait only if the value it read before the write was `fired`. After a crash or one failed close between the two steps, a second run reads `disposed` and skips the close. `read_undisposed_landing` and the early return of `run_deploy_review` close nothing either.

**Consequence.** Past `flow.wait-ceiling`, the sweep raises the owner item `landing-review-stalled` and offers `re-fire`, for a review already recorded as disposed. No repeat of any verb clears the wait. The effect is one false owner item and no wrong landing.

**Fix (judged SOUND by the skeptic).** Close `REVIEW_WAIT` whenever the field stands disposed, whatever was read before. `set_waits_closed` already does nothing on a closed or absent wait. Do the same in the already-disposed return of `read_undisposed_landing` and in the `REVIEW_PASSES` early return of `run_deploy_review`. Fixture: set the field to disposed with the wait still open, run the disposal again, and require the wait to read closed.

**Left shift.** Run the fixture in the leg `deploy items`, for all three entry points. The class has no entry yet: a second step guarded by the state its first step has already changed.

### M9 · MEDIUM · The build's own records commit hides its landing from the `landed` wake

**Findings:** 19 (medium).
**Where:** `tools/runtime/cadence.py@cd6c0304:357`, over `read_landed_tip` at `tools/runtime/cadence.py@cd6c0304:340`.

**What is wrong.** The `landed` wake looks for a landing record on the advertised tip alone. `--deploy unlease`, and sometimes `--deploy close`, land a further records commit on top, and that commit gets no landing record. After a full walk `read_landed_tip` returns `None`, and the row is neither woken nor reported.

**Consequence.** `kits-cut` is the only shipped row with this event. A build that lands and finishes its walk before the next tick does not wake it, so the cut waits for the next day's period. `help/releases.md` says that a landing wakes the row, and this is the red condition of AC14. The skeptic narrowed the claim: a tick during the walk still sees the tip, and `kits_cut.py session` cuts at a session's start under `every-landing`. The cut is late and not lost.

**Fix (judged SOUND by the skeptic).** Find the newest landed commit instead of testing the tip. From the same `ls-remote`, take the landing refs, fetch the tip, and walk its first-parent line, bounded, to the first commit that holds a record. Key the wake by that sha. Extend the `landed-wake` plant with a records-only commit pushed on top of the recorded landing, and require exactly one wake.

**Left shift.** The extended plant guards nothing until M10 is fixed, because no leg runs it. The class has no entry yet: a test for equality with the tip where containment is meant. The ask DEPL-dShippedRelease-149 is another instance.

### M10 · MEDIUM · No leg runs the `landed-wake` plant, or any other cadence plant

**Findings:** 14 (medium). The finder graded it high. The skeptic's medium is binding, because this is missing coverage of code whose plant was run by hand and not a wrong result.
**Where:** `tools/runtime/cadence.py@cd6c0304:500`, skipped by `FIXTURE_FLAG_RE` at `tools/runtime/selftest.py@897d2b7b:2441`.

**What is wrong.** `cadence.py --fixture` needs `--plant <case>`, so the pattern that finds self-testing modules does not match it, and `selftest.py --modules` skips it. The comment above the pattern says that `cadence.py` runs its plants under other arms. That is false: `test_cadence` calls only `period` and `run`.

**Consequence.** The `landed` wake, the refusal of an unknown event and the `not installed` row can all be removed with every leg green. This is the session-start tick that runs `kits-cut` after a landing.

**Fix (judged SOUND by the skeptic).** Run every case of `cadence.PLANTS` from a leg. Either loop over them in `test_cadence` and assert `held`, or make a bare `cadence.py --fixture` run them all so that `--modules` picks it up. Add an assertion that a module holding `--fixture` but not matched by `FIXTURE_FLAG_RE` is named by an arm. Observe it red with the `if "landed" in row.get("events", ())` block removed.

**Left shift.** That assertion is the gate for the class, in the leg `runtime selftest`.

### M11 · MEDIUM · The session-start cut's decision is never tested

**Findings:** 15 (medium).
**Where:** `tools/runtime/kits_cut.py@6459aaac:46`.

**What is wrong.** Every test of `kits_cut.py session` runs with no deployer installed and takes the early return `not installed: no deployer here`. The refusal of an unread key, the cadence condition and the hand-off to `govkit.py cut --tick` are never executed.

**Consequence.** Inverting or deleting the condition turns nothing red. Under a `daily` cadence, every session start would then call `cut --tick` outside the row's lease and budget. Or `every-landing` would silently stop cutting at a session's start.

**Fix (judged SOUND by the skeptic).** In `test_session_tick`, or an arm beside it, put a stub `govkit/govkit.py` next to the copied kit that logs its arguments, plus a policy stand-in. Assert each branch:

- `every-landing` calls `cut --tick` once, and `owner-cut` with `every-session` calls it.
- `daily`, and `owner-cut` with `weekly`, print `nothing for a session's start` and call nothing.
- An unread key exits 2.
- The stub's exit is passed on.

**Left shift.** The leg `runtime selftest` holds the arm. See it red with the condition inverted.

### M12 · MEDIUM · The unattended suite's floor stayed below the arms this build added

**Findings:** 16 (medium).
**Where:** `tools/unattended/unattended.test.sh@4ae3b816:30377`.

**What is wrong.** `FLOOR_SHARD_8` is still 1770, its value at `391f0ab173`. The skeptic counted 64 assertion calls added in that region and 13 removed, before loops multiply them. `FLOOR_ASSERTIONS` rose by three, from 5443 to 5446, for region two alone. Earlier regions gained arms too.

**Consequence.** The new arms for the lease draw, the hand-over epoch, the `--deploy field` door and the unlease refusals can be deleted, or stranded past an early exit, and the suite still meets its floor. The floor exists to catch exactly that. No record of the build says it was left on purpose.

**Fix (judged SOUND by the skeptic).** Count the net new assertions of each region by a direct run of the changed blocks, as earlier entries did. Raise `FLOOR_SHARD_8`, every other shard whose region gained arms, and `FLOOR_ASSERTIONS` by that number, with one `RAISED` line per unit.

**Left shift.** The class is on the checklist, `floor-left-below-the-arms-it-guards`. A gate for it would compare the suite's printed count with its floor and red where the gap passes a set margin.

## What to build together

- **M2 with M7.** Both change `write_queue_leave`, and M7's rule covers half of M2.
- **M4 with M5.** Both change `read_queue_entries`. A failed git read stays fatal, and a bad queue commit does not.
- **M10 before M9.** M9's plant guards nothing until a leg runs it.

review-shape kind=diff-review round=1 intensity=full coverage=skip at=synth raw=19 confirmed=19 refuted=0 merged=0 unverified=0 blocker=0 high=6 medium=13 low=0 agents=11 out-tokens=148765 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=6 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/runtime/intake.py@77ec3336:309 | high | high | confirmed | Read tools/runtime/intake.py. `run_file` passes any stdin text to `write_intake` with only the `build` and `sha` cells checked. `check_landing_ratifies(receipt, repo)` receives neither the key nor the text: it tests that the landing record's `builds` names the slug and that the slug has a mandate. My re-run, with the landing read and the mandate stubbed true, returned None (ratifies) for a bare receipt. `placement.check_intake_fact` then admits every disposition on exit 0, and `test_landing_intake` accepts the `ratifies · landing` line. The mailbox arm beside it binds the proof to the exact text, so this arm lacks the guard its sibling has. DEPL-dShippedRelease-13 S12 defines the two conditions and never declares the missing text binding as accepted. The arm is absent at the base. Graded high because a session has to run the filing verb deliberately. The fix's text binding is right, but its extra demand that the id be a confirmed row of the DISPOSED report breaks the legitimate route if applied at filing, as its wording allows: `write_disposal` calls `write_review_patches` before it sets `review` to `disposed`, so every real finding would be refused. | unsound | - | class:invariant-held-on-one-admission-path |
| 2 | security | tools/loop/deploy_items.py@3e87dca1:1304 | high | high | confirmed | `read_build_items` takes `^(?:owner\|decided) (\S+)` with re.M anywhere in the reply commit's message. It reads no sender, no `options:` line and no proof. `print_item_rows` in owner_items.py does the same. `write_mail_answer` in unattended.sh posts any body file for a question addressed to `project`, and its own header says it does not check that the answering session owns the item. The terminal proof exists only in `run_answer`, which never writes it into the reply. The repo's own fixtures (kit_release.py `write_answer`, deploy_fixture.py) post `owner <option>` through plain `--mail answer project` and it is taken as the owner's. My stubbed probe, with `owner land-next` on a later body line and another build as sender, printed `admitted` and returned True. The mail verb is at the base; both readers that act on it are new in this diff. High rather than blocker, since it needs a session to post the reply. The fix covers the write door and both readers, and release.py goes through `read_build_items`. The fixtures that post answers directly must move to the proven form with it. | sound | - | class:invariant-held-on-one-admission-path |
| 3 | security | tools/loop/deploy_items.py@3e87dca1:3838 | medium | medium | confirmed | Reproduced. `check_landing_body` accepted `builds: ../../../../OUTSIDE`: it checks only the rendering, the sha and the outcome. `write_landing_report` on a scratch root printed `report outside ...`, returned 2, and left `OUTSIDE/reviews/2026-12-30-review-TOOL-dShippedRelease-1-landing-aaaaaaaa.md` above the repository. `write_guarded` makes the parent folders and rolls back only on an exception, and `run_review_disposal` returns `EXIT_REFUSED` instead of raising. The record is remote data by the function's own docstring. Contained: the file name is constrained, it is a markdown record, and a person or the review step must run the verb on a landed sha. Validating slugs in `check_landing_body` covers every caller of `read_landing`, and the path test before the write stops the cited case. | sound | - | new:write-path-from-an-unvalidated-input |
| 4 | security | tools/loop/deploy_items.py@3e87dca1:1151 | medium | medium | confirmed | `read_queue_entries` raises ValueError on the first chain commit that lacks a key, and the chain is append-only. `write_queue_row`, `run_queue_exit` and `derive_landing_queue` all read through it, so no verb can move past or repair a bad commit. `derive_landing_queue` builds `skips` by calling `derive_queue_skip` for every build's newest standing entry with no guard. That reaches `derive_parent_state` (two replacing builds raise) and `read_readme_edges` (a README that does not parse raises), so another live build's fault raises while this one asks. `check_landing_admitted` catches only `RemoteUnanswered`. The second form is narrower than stated, since `write_queue_entry` normally asks the build's own parents first and would raise before queueing, but the two-replacements case can arise later at the tip. It fails closed, so nothing lands wrongly: the effect is a stopped queue, which is medium. The code is new in this diff and no open ask covers it. The fix isolates each item, keeps the asking build's own error and `RemoteUnanswered` fatal, and passing over an unreadable commit gives nobody a place. | sound | one-unreadable-item-voids-the-batch-verdict | class:one-unreadable-item-voids-the-batch-verdict |
| 5 | correctness | tools/runtime/waits.py@57ffa300:107 | high | high | confirmed | Read in source. run_core_settled_wake returns the raw exit, and run_wait_wakes tests `is not False`, so exit 2 or 3 counts as done and the lease is released `--as landed`. After that check_wake_due is false for that wake name. sweep_waits writes `woken` before the wake runs, and check_wait_raisable admits only `open`, so the wait is never raised either. run_deploy_close calls write_core_wait only where the term is check_core_settled with `filed `. The driver's close returns 2 on an unread remote (ValueError) and 3 from run_late_records_landing/run_wake_landing on a held landing, and neither declares the wait again. The siblings run_release_wake and run_released_wake handle exactly this. The done/not-done contract is new in this diff; base has no `is not False`. The path is narrow (a transient failure at wake time), but the close is silently lost. On the fix: `return rc == 0` alone cures it. The added step, redeclaring the core-settled wait at CLOSE_AGAIN_S, does not. That kind's outcome is `owner-item`, not a release-hold that re-runs the close, so an hour on the sweep raises a wait-deadline item to the owner and runs no close. It would also put a one-hour deadline over the flow.wait-ceiling one that write_core_wait just declared, and it contradicts the finding's own fixture, which wants the wake run on the next sweep. | unsound | - | class:invariant-held-on-one-admission-path |
| 6 | correctness | tools/loop/deploy_items.py@3e87dca1:3722 | medium | medium | confirmed | Read in source. write_disposal sets `review` through write_core_fields, then closes REVIEW_WAIT only if `got["review"] == REVIEW_FIRED`, with `got` read before the write. On a re-run `got` reads `disposed`, so the close is skipped. read_undisposed_landing returns before any close for record-clean and dispose-with-reason, and the REVIEW_PASSES return of run_deploy_review only prints. set_waits_closed merely prints a failed close, so one network failure is enough, not only a crash. The open timed wait then reaches run_review_ceiling, which raises landing-review-stalled without reading the landing record. A `--refire` of the disposed review is refused with a ValueError unless the pin now answers. The effect is contained: one false owner item, no wrong landing. The fix closes the wait at all three re-entry points, and set_waits_closed does nothing on an absent or closed wait. | sound | - | new:second-step-guarded-by-what-the-first-changed |
| 7 | correctness | tools/loop/deploy_items.py@3e87dca1:1690 | medium | medium | confirmed | Read in source. With no fresh record and an exit outside EXIT_CLASSES {2,3,5,6}, derive_landing_class discards `_why`, and a None tip fails `tip == head`, so it answers `refused`. run_deploy_land then runs the lander's --release and write_refused_exit and exits 4 on the route `transition`. Lander exits 0 and 4 are not in EXIT_CLASSES, so they reach this line too. write_landing_outcome only prints when it cannot write, so a missing record is reachable. Ask 149 covers a tip that was read and is newer than HEAD, not an unread one, so this is not already tracked. It needs a missing record and an unanswering remote together, and nothing wrong is pushed, so the effect is contained. On the fix: `unreachable` already has LAND_EXITS 3 and a route back to item.deploy.land, and a re-run then finds the landing already held. check_landing_held exists and raises RemoteUnanswered, so containment fits the read case. | sound | - | class:remote-write-without-an-unreachable-outcome |
| 8 | correctness | tools/loop/deploy_items.py@3e87dca1:2787 | medium | medium | confirmed | Read in source. derive_merge_stale takes `read_git(...)[1]` of the diff and drops the exit. read_git in loop_witness.py returns (returncode, stdout), so a failed diff gives an empty string and the function answers not stale. run_deploy_current then uses the merge's GREEN, writes `result: current` and exits 0. check_records_tree drops the exit of `git status` in the same way and reads a failure as a clean tree. Failure needs a transient git error, which ask 165 records on this node. The lander's own checks still stand between this item and a push, so the effect is contained. The fix cures both named reads, and a ValueError is mapped to exit 2 in main. It leaves the same pattern in run_landing_records, where `owed` is built from `read_git(... status ...)[1]`: a failed status there reads as no records owed, so mailbox copies and review records are silently not committed. | instance | - | class:swallowed-delegate-reads-as-clean |
| 9 | correctness | tools/loop/deploy_items.py@3e87dca1:1146 | medium | medium | confirmed | Observed at tools/loop/deploy_items.py@3e87dca1:1146: the loop reads `read_git(root,'log',...,tip)[1].split('\0')` and drops the exit. `read_git` (tools/loop/loop_witness.py@25700bfb:261) returns (rc, stdout) and never raises. Empty stdout gives one record with no lines, neither the ValueError nor the append fires, and (ref, tip, []) is returned for a non-empty tip. The docstring promises ValueError on a refused read, and `read_lease_draws` (4374) checks its exit. Consequences traced: `write_build_exits` over [] returns 'no entry to leave' and `run_queue_exit` returns 0. `write_queue_row` holds the real tip, so its compare-and-swap succeeds and a queued build gets a duplicate entry. It needs a local git failure right after `resolve_commit` succeeded, so it is rare and its effect is contained. The fix cures this function, but other reads in the same file also take a failed git read as an empty answer. `derive_merge_stale` (2787) ignores the exit of its `git diff`, so a failed diff reads as 'nothing moved, not stale'. | instance | - | class:swallowed-delegate-reads-as-clean |
| 10 | seams | tools/runtime/waits.py@57ffa300:107 | high | high | confirmed | Observed: `run_core_settled_wake` (tools/runtime/waits.py@57ffa300:107-114) returns the integer rc, and `run_wait_wakes` (510) computes `done = wake(w) is not False`, so 2, 3 and 124 all count as done and the wake lease is released `--as landed`. `check_wake_due` then refuses that lease name for good, and only an `open` wait is raised at its deadline. The driver's `--deploy close` does exit 2 on any program failure (an unread tip raises ValueError), and 3 from `run_wake_landing` or `run_records_acts` on an unread tip, landing queue or landing turn, or a held lock. By then `run_deploy_close` had returned 0, so `write_core_wait` never ran and nothing declares the wait again. The module docstring says a wake whose remote stopped answering must run again. The base has no core-settled wake and no `is not False` test, so this diff introduced it. The build silently never closes, on a narrow path. The fix cures this wake only: `run_request_wake` also returns a raw exit (`lifecycle.wake_request` returns 2 on Refused, including a remote that did not answer), which the same test reads as done. | instance | - | class:invariant-held-on-one-admission-path |
| 11 | seams | tools/loop/deploy_items.py@3e87dca1:2748 | medium | medium | confirmed | Observed at tools/loop/deploy_items.py@3e87dca1:2748: the record item runs only for rc in (3, 2). `run_core_bar` returns EXITS['route'] = 4 when `read_core_start` gives None or the start is past runtime.act-ceiling. The lander's `--post-merge` exits 0 with 'already shows' wherever the start record or the per-sha log exists, so a bar that died is never restarted and every later walk meets 4 again. The walk returns there, and `deploy.record`, the only creator of refs/gov/landing/<sha>, never runs. The driver's core verb does not create it either. The claim is overstated in one part: a different node has no log, starts its own bar and gets 3, so its record is written. The path is therefore the same clone first walking after the ceiling, or a log with no stamp. The `run_core_refused` route normally follows a walk that ended 3 and already wrote the record. A manual `--deploy record` recovers it, so the effect is contained. The fix is sound: the record item is idempotent ('already recorded' exits 0), and core's own exit is still returned unless the record itself fails, as today. | sound | - | new:caller-exit-list-omits-an-exit-its-callee-returns |
| 12 | seams | tools/push-main.sh@62363cec:2003 | medium | medium | confirmed | Observed: QUEUE_RECORDS is set only in `check_queue_admission` (tools/push-main.sh@62363cec:1977). `cmd_land` exits 0 at the `HEAD = R` test before calling it. The EXIT trap then runs `write_landing_outcome`, which sets nothing-pushed, and `write_queue_leave`, whose guard at 2003 is empty, so it writes `queue-exit --why landed`. `read_queue_entries` marks every earlier entry of the slug as left where why is LEFT_LANDED, whatever its tree. The function's comment and unit 125 S34 both say a records-only landing writes no row. It needs a plain re-run by hand while the records commit is still the tip and after the next run queued. The driver's own route stops earlier, on NOTHING_OWED. The cost is a lost queue place that the next admission re-queues at the tail, so it is contained. The first fix option marks records landings only. A re-run of the full carry-forward landing while it is the tip still removes the next run's entry by the same whole-slug rule, and a lander that died before writing its outcome record leaves no mark to read. | instance | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 13 | verification | tools/runtime/waits.py@57ffa300:114 | high | high | confirmed | Read tools/runtime/waits.py@57ffa300:107-114: run_core_settled_wake returns rc, an integer. run_wait_wakes computes `done = wake(w) is not False`, so exit 2 or 3 releases the wake lease `--as landed`. check_wake_due then refuses that name on every later sweep, and derive_wake_name changes only with a new `woken` commit. In unattended.sh the `close` verb returns run_late_records_landing's 2 or 3 (lock held, tip unread, landing queue or turn held, lander refusal) after run_deploy_close exited 0. run_deploy_close declares the wait again only for check_core_settled starting `filed `. So the wait stays `woken`, sweep_waits' live list (open only) never raises it, and nothing retries the close. The sibling release wake returns False on failure, and on exit 3 declares its wait again. The only core-settled sweep in deploy_fixture covers the re-declared path. The wake is absent from both base shas. The fix is sound: returning False releases the lease without `landed`, the path the release wake already uses, and a close still held is asked again at the next sweep. | sound | - | gate:runtime waits fixtures |
| 14 | verification | tools/runtime/cadence.py@cd6c0304:500 | high | medium | confirmed | Ran FIXTURE_FLAG_RE over cadence.py: no match, so `selftest.py --modules` skips it. A grep of tools, .github, .githooks and memory/project finds no caller of `cadence.py --fixture --plant`; test_cadence drives only `period` and `run`, so the comment above the regex is false for cadence.py. The gap for the older plants predates the build, but the landed wake (read_landed_tip, run_row_period), the event refusal and the not-installed row are new here, and only those plants check them. The kit_release `rows` case runs a tick but asserts only the kits-cut skip and its period witness, never a landed-tip wake. Graded medium: it is missing coverage of code whose plant was run by hand, not a wrong result. Running all plants from a leg, plus an arm naming unmatched --fixture modules, cures the class. | sound | - | gate:runtime selftest |
| 15 | verification | tools/runtime/kits_cut.py@6459aaac:46 | medium | medium | confirmed | kits_cut.py is new in this build. A grep of tools for kits_cut finds its session half run only through session-tick.sh. test_session_tick copies the runtime kit alone, with no govkit beside it, and asserts `kits.cut — not installed: no deployer here`. kit_release's `rows` case leaves the deployer out and runs `cadence.py tick`, which is the tick half. So the unread-key refusal, the cadence condition and the subprocess hand-off after the LookupError return are never executed by a test, and inverting the condition turns nothing red. A stub govkit with a policy stand-in covers each branch and introduces nothing harmful. | sound | - | gate:runtime selftest |
| 16 | verification | tools/unattended/unattended.test.sh@4ae3b816:30377 | medium | medium | confirmed | Read FLOOR_SHARD_8=1770, unchanged from 391f0ab173. The diff from that sha changes only FLOOR_ASSERTIONS 5443 to 5446 and FLOOR_SHARD_2 375 to 378, both by unit 106. My own count of same/hit/miss lines in region eight of that diff gives 64 added and 13 removed before loops multiply them (the finder's 68 used a slightly different boundary). The suite's tail fails only when executed n is below the floor, and the header calls the floor the pin that catches arms stranded past an exit, so dozens of new arms could be stranded unseen. No deviation, ledger or BACKLOG row of the build names FLOOR_SHARD or FLOOR_ASSERTIONS. Earlier regions also gained DSR4, DSR5, DSR14 and DSR27 arms, and the fix covers them by raising every shard that gained arms plus the total. | sound | floor-left-below-the-arms-it-guards | class:floor-left-below-the-arms-it-guards |
| 17 | intent | tools/runtime/waits.py@57ffa300:114:114 | high | high | confirmed | Observed in waits.py: run_core_settled_wake returns the raw rc. run_wait_wakes computes `done = ... is not False`, so exits 2, 3 and 124 all release run/wake/<id> --as landed. check_wake_due then refuses that name for good, and a woken wait is neither re-woken nor raised (both paths need state open). run_deploy_close re-declares only when the term is check_core_settled with 'filed'. The driver's close arm returns 2 or 3 from run_late_records_landing (ticket, queue, lander red, unread tip), and those paths declare no wait; neither does exit 2 of the close program. The sibling run_release_wake maps failures to False, and run_released_wake re-declares on exit 3. help/runtime.md:2012 and help/deploy.md:638 promise the retry. The path is narrow, but the build silently stays open. The proposed fix does not cure exit 3. A core-settled wait re-declared on the verdict prefix wakes only on some later, unrelated verdict. One re-declared with a short CLOSE_AGAIN_S deadline runs its kind's outcome at that deadline, which is owner-item and not a retry. The release wait can use that timer only because its outcome, release-hold, runs the program again. | unsound | invariant-held-on-one-admission-path | class:invariant-held-on-one-admission-path |
| 18 | intent | tools/push-main.sh@62363cec:2052:2052 | medium | medium | confirmed | Observed in push-main.sh: the attended loop calls check_queue_admission and run_ticket_take (3452-3453) before LAND_PRIOR is set (3456), while cmd_land sets LAND_PRIOR first. On exit 5, 6 or 1, write_landing_outcome resolves sha from refs/heads/<def>, and the empty prior fails check_tip_holds. The `after` test at line 2052 then matches whenever local main is contained in the remote tip, so the class is landed-ungated ahead of the held and admission-error branches. write_queue_leave treats that class as landed and runs queue-exit --why landed. read_queue_entries applies LEFT_LANDED to every entry of the slug whatever its tree, so a build held back loses its queue place although nothing of it landed. The admitted variant with main equal to the remote reaches nothing-pushed and writes the same row. It needs an attended run from a main that does not yet hold the build, and the build can queue again at the tail, so the effect is contained. The fix restores the held and admission-error classes and guards the nothing-pushed row; cmd_land always reads a prior, so it is unaffected. | sound | - | gate:push-main self-test |
| 19 | intent | tools/runtime/cadence.py@cd6c0304:357:357 | medium | medium | confirmed | Observed in cadence.py: read_landed_tip returns the tip only where refs/gov/landing/<tip> exists, and run_cadence_row prints nothing when it returns None. The driver's run_unlease calls run_records_landing, which pushes a further commit through the lander, and run_late_records_landing can push another. Neither path calls write_landing_record, so the recorded landing is buried by the same build's own walk. The documented gap covers only 'a landing under another that landed', not a records commit. help/releases.md says a landing wakes the row so that every-landing does not wait for the next day, and that fails here. The finder overstates it as the result of every landing: a tick during the walk, for example while it holds on the bar or the review, still sees the tip, and kits_cut.py session cuts under every-landing at a session's start. The harm is a delayed cut, not a lost one. The bounded first-parent walk to the newest recorded commit cures it, since records landings are merged onto the advertised tip as first parent and the wake stays keyed by the landed sha. | sound | - | new:tip-equality-where-containment-is-meant |
