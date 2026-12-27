**Serves:** diff-review TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

# aLeanOrder — Tier-2 diff review of TOOL-aLeanOrder-1, round 2

*2026-12-27. Subject: the fix pass of closing review round 1. The code is `CLOSING_TEXT`, `BUDGET_TEXT` and `render_scaffold_texts` in `tools/roles/handoff.py`, arm 79 in `tools/roles/adopt-roles.test.sh`, one paragraph each in `tools/roles/README.md` and `help/roles.md`, and the results record's mended counts. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: 2 spec documents. By design: the caller's byDesign. Checklist: 40 items, acquired by the harness from the diff, each assigned to exactly one of 3 lenses: correctness 14, seams 13, verification 13.*

**Range reviewed: `8b3387b8b8e3f9d5d24e7461a3c9bfd007b41a13...a54ce73d6448fd7671796237a8c9517f1707be48`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER. One raw finding is HIGH, and it shares its item with a MEDIUM one.

Fix H1 first: the command the order now prints can give a spec writer a different answer from the one the driver gets for the same fork.

On the three questions the review was asked:

- **Does each fix cure its finding and its class?** Not in three places. The cure for round 1's H1 asks the right question without the run's window (H1). The cure for its M3 leaves out part of the form check 25 wants (M1). The cure for its L3 removed the redundant condition, but the ledger still claims a red for it (M5). No confirmed finding names the other cures.
- **Does the new text give a spec writer a wrong or impossible instruction?** A wrong one in two places, H1 and M1. The dispatcher's pages carry a third (M3). No finding calls an instruction impossible.
- **Can a new case of arm 79 pass over a broken text?** Yes, three can: `readers` (M2), `placed` (M4) and `blocked` with `open` (L1).

This was a light run of three lenses. The security and intent lenses did not run, so this is not a full review. The verdict rests on source reading and the skeptics' small probes. The synthesis ran no gate and no suite.

## Review shape

Intensity light, raw 8, confirmed 8, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 7 items, 0 BLOCKER, 1 HIGH, 5 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 8 findings, 0 BLOCKER, 1 HIGH, 6 MEDIUM, 1 LOW.
Every finding keeps its binding grade.

Run integrity: lenses 3/3 returned, 0 DIED.
Skeptic batches 4/4 returned, 0 DIED.
0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted to unverified, 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and there were 0 duplicates.
Fixes on confirmed findings: 5 judged sound, 1 judged UNSOUND, 2 judged INSTANCE-ONLY (they cure the cited instance and leave its class standing), 0 with none proposed, 0 NOT JUDGED.
Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (finding 4, from high to medium).
Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
Lens notes: none supplied, so every lens ran on the kit's generic brief.
The security and intent classes were swept only through the checklist shares of the three lenses that ran.

Twins: none, since no finding was refuted.

## Items

Each address is pinned to the file's blob at the reviewed sha. The ledger is `memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-1-acceptance-ledger.md`. The spec is `memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md`.

### H1 — The printed `owner-question` command leaves out the run's window

**HIGH** · findings 1 (high), 4 (medium) · `tools/roles/handoff.py@4d008dd1:607`

**What is wrong.** The Open questions line tells the writer to run `owner-question --kind fork --build <slug>` before settling a fork. The command carries neither `--since` nor `--session`. Without `--since`, `roles_lib.derive_attended` reads the newest turn alone. Its docstring says it does not check that this turn is not the prompt that launched an unattended run. The driver's own reader, `read_owner_question` (`tools/unattended/unattended.sh@aac86c6f:21086`), adds both values from RUN.md to every question for that reason.

The same bare question is asked in three more places: `tools/runtime/owner_items.py@4d0f973d:520`, and the role texts of the spec writer and the builder.

**Consequence.** Inside an unattended run the writer and the driver can get two answers for one fork, in both directions.

- The launching prompt is still the newest turn, which is when specs are written. The writer reads `owner` and leaves the fork open. The spec grades FORKED and `--dispatch` holds the unit. Check 49 then answers `resolve` and tells the run to settle the fork and dispatch again, so the cost is a lap.
- An owner turn inside the run is followed by a keepalive. The writer reads the owner as away and settles a fork the driver would keep for the owner.

The skeptics saw the bare form print `owner · owner-turn queued`, and the same command with a later `--since` print `resolve`. On this build today both forms answer `owner`, because an owner turn follows the lease. The divergence at a launching prompt is established from source and was not seen live.

**Fix.** Finding 1's fix was judged INSTANCE-ONLY, and finding 4's was REJECTED. The skeptics' corrections stand here.

- **The class-level fix, from finding 1.** Derive the window in the door. When `handoff.py owner-question` gets `--build` without `--since` or `--session`, it reads `lease-utc` and `session` from that build's RUN.md while its run is live. Explicit flags win, and an absent fact leaves its value off. The order, `owner_items.py#run_ask` and the role texts then all ask with the run's window.
- **The limit, from finding 4's correction.** Use the window only when the run is live and its `session:` is the session that asks. Live means a phase that is neither HELD, LANDED nor any other terminal or landing phase. Those two facts outlive a run: aBriskPreflight and aGraftedHelix are HELD and aEvidencedLens is LANDED, and each still records both. A window taken from such a file could report a present owner as away.

Finding 4's correction was written for the rendered command: print `--session <session> --since <lease-utc>` under those two conditions, and otherwise neither flag. With the window derived in the door, the same limit belongs there and the printed line can stay as it is. Joining the two corrections is this synthesis's step, and no skeptic judged the joined form. Finding 1's own proposal, which adds the flags to this order alone, cures the cited instance only.

**Left-shift gate.** Cases on the door, in the leg `roles adopter self-test`, each seen red first:

- a planted RUN.md of a live run of this session, whose newest turn is an owner prompt older than `lease-utc`, answers `resolve`;
- a HELD or landed RUN.md, or one of another session, adds no window.

### M1 — The Scope line's Readers clause leaves out what check 25 asks of its form

**MEDIUM** · finding 2 (medium) · `tools/roles/handoff.py@4d008dd1:601`

**What is wrong.** Round 1's M3 added the clause to the Scope line. A clause written exactly as the line shows can still be refused by hygiene check 25, in `tools/memory-tree/check-memory-hygiene.sh`, in two ways.

- **By value.** The line asks for `<what derives from its value, or NO VALUE READERS and why>`. The check refuses a half with no backticked token unless it holds `NO VALUE READERS` and a reason. The line never mentions backticks.
- **By name.** The last form line says a claim about code cites `path#symbol`. The check strips only a `:<line>` tail and `()`, so such a token matches no tracked path and is normally reported as a name no reader spells.

**Consequence.** A writer that names a real value reader in plain words, or a reader as `path#symbol`, follows the order and gets a red spec. The order forbids the template and the checker, so the writer cannot learn the rule first. The effect is contained: the refusal names the remedy and costs one round trip.

**Fix (judged SOUND).** State the form in the line: `by name: <each file or name that spells it, in backticks, a path with no #symbol, or READER NOT IN TREE and why> by value: <each reader of its value, in backticks, or NO VALUE READERS and why>`. Arm 79 replaces both placeholders by their literal text, so its strings change in the same edit.

**Left-shift gate.** The `readers` fill that M2 describes.

### M2 — Arm 79's `readers` case supplies what the Scope line leaves out

**MEDIUM** · finding 3 (medium) · `tools/roles/adopt-roles.test.sh@3b12ce09:6697`

**What is wrong.** The arm is meant to fill the scaffold by the form lines of the order alone, so that the lines cannot drift from the checks. In its `retire` branch, `fill` puts a tracked path with backticks of its own into the by-name slot, and always turns the by-value slot into the `NO VALUE READERS` escape. The branch where a writer names a value reader is never graded.

**Consequence.** The case is green while the clause the line literally asks for is refused by check 25, which is M1. The arm's `WHAT IT DOES NOT CHECK` list does not say so. The effect is contained, because the owed `--run-checks` still catches the bad spec.

**Fix (judged SOUND).** Add a `readers` fill that takes the first alternative of the by-value slot, and add backticks only where the rendered text asks for them, in both halves. Keep the `NO VALUE READERS` fill as a second case.

**Left-shift gate.** That fill is the gate, in the leg `roles adopter self-test`. It is red on today's line and green once M1's wording lands.

### M3 — Two pages tell the dispatcher never to settle an open fork, and the driver tells it to

**MEDIUM** · finding 5 (medium) · `tools/roles/README.md@253a0c4e:511`, and `help/roles.md@17e2d42b:288`

**What is wrong.** The README says a fork the writer left open "is the owner's to settle and never the dispatcher's". The help page says "do not pick for them". Neither has a condition. At dispatch, check 49 (`tools/unattended/unattended.sh@aac86c6f:21420`) asks `owner-question` again, and on `resolve` it orders the dispatcher to settle each open fork by `principle.p18` and dispatch again. Section 14 of the unattended protocol gives the run every fork outside its closed list.

**Consequence.** The answer can change between the writing and the dispatch, and H1 makes the two differ as well. The dispatcher then holds two opposite orders for one unit, or waits for an owner who is away. The effect is contained, because check 49's refusal names the right act at that moment.

**Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix).** Make the sentence conditional in `tools/roles/README.md`, `help/roles.md` and section 4 of the spec (`@5924884f:218`):

- the dispatcher asks `owner-question` again, with the run's session and lease start inside a run;
- on `resolve` it settles the fork by `principle.p18` with its record;
- on any other answer the fork is the owner's.

In the same edit reword AC7 of the spec (`@5924884f:299`), whose last sentence reads "Each also says an open fork is the owner's", to require the conditional rule. The finder's proposal leaves AC7 out, so it cures the cited sentences alone and AC7 would contradict the mended pages.

**Left-shift gate.** AC7's own command, once reworded, requires the condition in both pages: a grep for the `owner-question` sentence that is red on today's text. No leg compares a page with the driver's rule, so the general case stays with the checklist class `restated-rule-drops-its-other-arms`.

### M4 — Arm 79 never runs the `owner-question` command the order prints

**MEDIUM** · finding 6 (medium) · `tools/roles/adopt-roles.test.sh@3b12ce09:6640`

**What is wrong.** The `placed` case checks only that the script file the command names exists. The arm runs the other two commands the text prints, `--legs-for` and `--run-checks`. No case reads this one's arguments. The `WHAT IT DOES NOT CHECK` list names what the command answers, and not that its arguments go unchecked.

**Consequence.** A misspelled or renamed kind or flag ships green. The skeptic ran `--kind frok` and `--bulid`, and each exits 2. The order tells the writer that a refusal means the fork is not theirs, so the break is silent: every fork stays open, even where the policy says `resolve`. The shipped command is spelled correctly, so this is a gap in coverage only.

**Fix (judged SOUND).** In arm 79, take the command out of the Open questions line of the rendered order and run it in the fixture. Require exit 0 and output of the form `<answer> · <source>`.

**Left-shift gate.** That case is the gate, in the leg `roles adopter self-test`. See it red with a wrong `--kind` value and with `--build` misspelled.

### M5 — The ledger claims a red that could not have happened

**MEDIUM** · finding 8 (medium) · `memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-1-acceptance-ledger.md@f770e2f4:15`

**What is wrong.** The new seen-red row says arm 79 was red at `426510c92a` with "each condition of `render_scaffold_texts` dropped singly". At that commit the guard holds `not unit`, and the arm has no `no-unit` case. With that condition dropped the result is the same, so nothing could turn red. Round 1's L3 said so and named the AC5 row, which still makes the claim at line 11.

The ledger also records no red for the nine cases this diff adds: `dated`, `open`, `open-closed`, `readers`, `no-readers`, `blocked`, `rows`, `role` and `no-unit`. The fix brief requires one for each. The main loop may record those in a later commit, so that half is owed work and the false row is the defect.

**Consequence.** The ledger certifies an observation nobody made, and a reader cannot tell whether the new cases were ever seen failing. The effect is contained to the evidence record, since the condition itself has been removed.

**Fix (judged SOUND).** Correct the seen-red row and the AC5 row to except `not unit`, which `resolve_unit_spec` made redundant and which is now gone. Run arm 79 alone on each staged break the spec's `New arm:` line lists for the rev-2 cases. Add a seen-red row, pinned to the fix commit, that names them.

**Left-shift gate.** No leg can tell whether a claimed red took place. The checklist class `comment-claims-a-check-the-case-does-not-run` holds it, with one question for the reviewer of a seen-red row: which case turned red for each break it names?

### L1 — Two cases of arm 79 read only part of the sentence they guard

**LOW** · finding 7 (low) · `tools/roles/adopt-roles.test.sh@3b12ce09:6743`

**What is wrong.** The `blocked` case matches one phrase of the budget text, the unit in `refused`. It reads neither "with `authored` empty" nor "`summary` still ends with the owed command". In the same way, no case reads "name it in `summary`" in the open-fork instruction, although both dispatcher pages send the reader there.

**Consequence.** None today, since the shipped text holds all three phrases. A later edit could drop one with the arm green. A stopped spec could then be listed as authored again, which was round 1's M1, or an open fork could go unannounced.

**Fix (judged SOUND).** Make `blocked` also require "with `authored` empty" and "`summary` still ends with the owed command" in the budget text. Make `open` require "name it in `summary`" in the closing text.

**Left-shift gate.** Those three assertions, in the leg `roles adopter self-test`, each seen red with its phrase cut.

review-shape kind=diff-review round=2 intensity=light at=synth raw=8 confirmed=8 refuted=0 merged=0 unverified=0 blocker=0 high=1 medium=6 low=1 agents=8 out-tokens=81789 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=3 prior=2 count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/roles/handoff.py@4d008dd1:607 | high | high | confirmed | Line 607 renders `owner-question --kind fork --build <slug>` with neither `--since` nor `--session`; the fix pass added it. `roles_lib.derive_attended` with since=None returns `turns[-1]` as attending when it is an owner turn, and its docstring says it does not check that this turn is not the launching prompt. `unattended.sh#read_owner_question` attaches both flags from RUN.md on every question for that reason. I re-ran the probes: the bare form printed `owner · owner-turn queued`, and with `--since 2026-12-27T23:59:59Z` it printed `resolve · away: ... no owner turn since`. With this run's own lease-utc the answer is `owner`, because a later queued turn exists, so the two forms agree today. They differ when the launching prompt is the newest turn, that is before any keepalive fire, which is when specs are written. They also differ the other way: an owner turn inside the run followed by a keepalive reads away without `--since` and `owner` with it, so the writer would settle a fork the driver keeps for the owner. The by-design note covers who asks and when, not the missing window. The path is narrow, hence high. The proposed fix cures this order only. `tools/runtime/owner_items.py#run_ask` calls the same door with only `--kind` and `--build`, and the spec writer and builder role texts name the bare command, so the class stays open. | instance | - | class:two-answers-to-one-question |
| 2 | correctness | tools/roles/handoff.py@4d008dd1:601 | medium | medium | confirmed | Read check 25 in check-memory-hygiene.sh. The by-value half is refused when `rd_hv` holds no backticked token and no `NO VALUE READERS` with a reason, while the Scope line asks only for `<what derives from its value, ...>` and never mentions backticks. In the by-name half only a `:<line>` tail and `()` are stripped. A `path#symbol` token is then matched against tracked paths and their suffixes, or as a whole token in non-record files, so it is normally reported as a name no reader spells. The same order's last form line tells the writer to cite code as `path#symbol`, and the order forbids reading the template or running the checker. Arm 79's `readers` case fills by-name with a plain backticked path and by-value with the escape, so it reaches neither shape. The fix pass added the clause. The effect is contained: the check's refusal names the remedy and costs one round trip. The proposed wording states both rules the check applies and conflicts with none. Arm 79 replaces the two placeholders by their literal text, so its strings must change in the same edit. | sound | - | class:procedure-omits-a-step-its-gate-demands |
| 3 | correctness | tools/roles/adopt-roles.test.sh@3b12ce09:6697 | medium | medium | confirmed | Read from source, arm not run. The Scope line in handoff.py's CLOSING_TEXT gives the by-value slot as `<what derives from its value, or NO VALUE READERS and why>` and never asks for backticks. Check 25 (check-memory-hygiene.sh, the rd_hv test) refuses a by-value half with no backticked token unless it holds NO VALUE READERS and a reason, so a plain-worded value reader reds. In arm 79, `fill` with `retire` replaces the by-name slot with a hand-backticked tracked path and always rewrites the by-value slot to the escape. The `readers` case therefore stays green over that gap, and the arm's WHAT IT DOES NOT CHECK list does not name it. The diff introduced both the line and the case. The effect is contained: the owed --run-checks still catches the bad spec and it goes back to the writer. The fix grades the first alternative and adds backticks only where the text asks for them, for both halves, so it is red until the line states them. | sound | fixture-passes-by-finding-nothing | class:fixture-passes-by-finding-nothing |
| 4 | seams | tools/roles/handoff.py@4d008dd1:607 | high | medium | confirmed | The rendered command carries only --kind and --build. derive_attended with no `since` takes the newest turn, and its docstring says it does not check that this turn is not the prompt that launched an unattended run. unattended.sh read_owner_question attaches session and lease-utc to every question for exactly that reason. So under attendance=unattended, before any later turn, the writer reads `owner` where the driver reads `resolve`. The base has no such command, so the diff introduced it. The by-design note covers when the answer is asked, not the missing window. On this build both forms now answer `owner`, because an owner turn of 2026-12-27T00:03 follows the lease, so I established the divergence from source and not live. I grade it medium because the error is on the safe side and recoverable: the fork stays open, and --dispatch at check 49 answers `resolve` and tells the run to settle it and dispatch again, at the cost of a lap. The fix as worded keys on RUN.md merely holding a window. Those facts outlive the run: aBriskPreflight and aGraftedHelix are HELD and aEvidencedLens is LANDED, each still with session and lease-utc. An order rendered later from another session would then read the old session's turns, could report a present owner as away, and let the writer settle the owner's fork. | unsound | - | class:two-answers-to-one-question |
| 5 | seams | tools/roles/README.md@253a0c4e:511 | medium | medium | confirmed | Both sentences are new in this diff and unconditional: README.md:511 says an open fork 'is the owner's to settle and never the dispatcher's', and help/roles.md@17e2d42b:288 says 'so do not pick for them'. At dispatch, tools/unattended/unattended.sh@aac86c6f:21420 (check 49) asks owner-question again. On `resolve` it orders the dispatcher to 'resolve each open F-item by principle.p18 ... then dispatch again'. UNATTENDED-PROTOCOL.md section 14 says that under a mandate every fork outside its closed list is the run's. The two answers can differ on a reachable path. CLOSING_TEXT makes the writer ask without --since, so derive_attended counts the launching prompt as an owner turn, or an unread posture as attending, and answers `owner`. The driver asks with the lease start and can get `resolve` for the same fork. The dispatcher then holds two opposite orders. The effect is contained, because check 49's refusal names the right act at that moment. The by-design note covers who asks and when, not this sentence. The proposed fix names the two pages and section 4 of the spec, but AC7 of the same spec (lines 299-300) also requires each page to say, without condition, that an open fork is the owner's. That instance would stay and would contradict the mended pages. | instance | - | class:restated-rule-drops-its-other-arms |
| 6 | verification | tools/roles/adopt-roles.test.sh@3b12ce09:6640 | medium | medium | confirmed | In arm 79 the `placed` regex `python (\S+\.py) owner-question` captures only the script path and tests is_file(). `fill` splits the forks line on 'prints `resolve`' and 'On any other answer' and never reads the command's arguments. The arm executes only --legs-for and --run-checks. The arm's 'WHAT IT DOES NOT CHECK' list names what the command answers, not that its arguments go unchecked. Arm 41 tests the verb itself, not the spelling this text prints. I ran the command: `--kind fork --build aLeanOrder` exits 0 with 'owner · owner-turn queued', `--kind frok` exits 2, and `--bulid` exits 2 as an unrecognized argument. CLOSING_TEXT tells the writer to treat 'a refusal too' as 'the fork is not yours', so a broken spelling would leave every fork open without a visible fault. The shipped command is correct today, so this is a coverage gap with a contained effect. The fix works: in a scratch install holding the roles, policy, memory-tree, playbook and lexicon kits, as the arm's fixture does, the right command exits 0 and prints `<answer> · <source>`, with and without a session id, and both misspellings exit 2. It is the only command the closing text prints that the arm does not run, so the fix covers the class. | sound | printed-command-fails-as-spelled | class:printed-command-fails-as-spelled |
| 7 | verification | tools/roles/adopt-roles.test.sh@3b12ce09:6743 | low | low | confirmed | Line 6743 asserts only that 'the unit in `refused` as `<unit> · blocked: ' is in the budget block. A grep of tools/roles/*.py and *.sh finds 'with `authored` empty' and '`summary` still ends with the owed command' only at tools/roles/handoff.py@4d008dd1:620, and 'name it in `summary`' only at tools/roles/handoff.py@4d008dd1:610, so no assertion reads any of them. `open` uses the text after 'On any other answer' only to extract the bullet shape, so cutting the instruction leaves it green. These cases came with this diff. The shipped text is right, so this is a test gap with no present effect. The fix strings match the shipped one-line sentences exactly and each would go red when cut, so the fix is sound. | sound | - | gate:roles adopter self-test |
| 8 | verification | memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-1-acceptance-ledger.md@f770e2f4:15 | medium | medium | confirmed | The diff adds ledger line 15, which claims a red at 426510c92a with 'each condition of `render_scaffold_texts` dropped singly'. At that commit the guard at handoff.py holds `not unit`, but arm 79 there has only the finished, fenced, item, builder, two-specs and no-checker cases. With `not unit` dropped, `resolve_unit_spec` looks for '# None — ' and finds nothing, so the result is the same and that red could not occur. Round 1's L3 had already said so and named the AC5 row, which still reads 'each condition ... each turned its own case red'. This is a new false row and not a repeat of L3. No ledger row records a red for the nine new cases, which the fix brief requires; the build method lets the main loop record those in a later records commit, so that half is owed work and the false row is the defect. The effect is contained to the evidence record, since the clause is gone. The fix corrects both rows, the only two places outside the review and spec that make the claim, and adds the missing red record, so it is sound. | sound | - | class:comment-claims-a-check-the-case-does-not-run |
