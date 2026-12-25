# Keep-alive and registration: renew the claim inside the wake, and make one dispatch cheaper

**Serves:** research TOOL-aBusyIdler-3 TOOL-aBusyIdler-4
**Caused-by:** TOOL-aBusyIdler-3

kind: research-return

Outcome: picked

## Pick

TOOL-aBusyIdler-3: renew the claim inside print_wake, last, for an own claim only. TOOL-aBusyIdler-4: the cheaper first-commit walk and one read per spec, after TOOL-aCountedHours-18; do not build the batch verb now.

## Reason

ROWS. TOOL-aBusyIdler-3 · driver.log joined to gov-feed.log, code at c98353bda3 · picked · an aged claim caused 47 of the 52 wakes that led to a resume in dFurnishedOrders. TOOL-aBusyIdler-4 · two traced HEAD dispatches in a scratch clone, dispatch rows of the live run · picked · units are seldom dispatched together, so cheaper calls reach more of them; the saving is small.

UNIT 3. The claim stops a second session or node driving the same slug (checks 107 and 108). --wake writes nothing in the record and refreshes the claim cache; --beat writes a due claim plus the node's clock and node lines; a holder's --resume writes a due claim, and the lease facts only when session or pid moved; --audit writes nothing; --dispatch writes a due claim, its row and the staged record. The claim ages in a healthy run because a write falls due at 5400 / 4 = 1350 s, ticks come every 600 s and --wake never writes; claim age at those wakes was at least 1344 s, median 1737 s. A dead session can leave behind the keepalive id, a fresh commit or dirty-file time until 1800 s, an open task row, and a heartbeat file a detached child still writes. It cannot fake the caller's session and pid equalling the lease (tools/unattended/unattended.sh@ea412806:13784). The wake prompt is spelled in tools/unattended/SKILL.template.md:18, .claude/skills/unattended/SKILL.md:18, tools/unattended/PROTOCOL.template.md:388, memory/guides/UNATTENDED-PROTOCOL.md:388, tools/unattended/VERBS.template.md:192 and 1089, the same lines of memory/guides/UNATTENDED-VERBS.md, help/idle-wake.md:14 and 58, and tools/unattended/unattended.sh@ea412806:10; the pick changes none of these commands. TOOL-aCountedHours-8 owns the ask. (PINNED 2026-12-23)

UNIT 4. Traced steps in order, seconds, then subshells/programs, first dispatch, shell trace only, children of Python and nested scripts left out. Shared by a batch: startup and conf 5.3, 28/26; run state 0.2, 4/2 (id shape is per unit); chain gate 13.5, 23/19; spec facts 0.3, 1/2; checker 178.7, 29/29; open passes 0.2, 5/2, until a row is added; claim 19.6, 63/70. Per unit: unit spec, fork, order and terminal note 0.8, 11/9; edges 1.0, 20/13, the graph shared; asks 1.0, 0/0, the mandate shared; paths, shared records, HEAD and keeps 1.1, 10/6, HEAD shared; pairing and overlap 0.4, 15/0; fix-pass loop 0.1, 1/1; budget, row, stage and summary 1.4, 8/8. Total 223.7 s, 218/187. The clone's claim push was refused (no-binding), so a real one may cost more. The second dispatch took 300.4 s at load 39 to 55.

LIVE BRANCH. dFurnishedOrders rewrites read_claims and the FORKED block of verb_dispatch; it does not touch print_wake, write_claim, check_claim_writable, lib-unattended.sh or check-spec-tokens.py.

PROBE DISCLOSURE. I profiled tools/check-spec-tokens.py twice in the clone through a wrapper script. The role gate later refused a direct run, because it is a gate leg my role may not run, and I stopped there. The 12.7 s, packet and 70 s figures come from those two runs. The scratch clone is removed, my leftover probe is stopped, and I changed nothing in the repository. (PINNED 2026-12-23)

## Candidate: unit 3 Renew at the end of print_wake

- **verdict:** picked
- **mechanism:** At tools/unattended/unattended.sh@ea412806:13170-13179 remember 'due' instead of setting why. After the task checks (13192-13194), only if why is still empty, run check_claim_writable and write_claim quiet in one subshell, because write_claim reads the CW_ globals. Accept only class mine with act renew; an absent claim, a foreign claim or a failed write stays FULL claim.
- **files:** tools/unattended/unattended.sh; help/idle-wake.md:37; tools/unattended/VERBS.template.md:192 and its rendered guide; new arms in tools/unattended/unattended.test.sh
- **losing test:** The write costs as much as the resume and audit it replaces.
- **result:** Survives: write_claim took 13.5 s traced at load about 18 to 27, against a median resume of 52.5 s plus the audit.
- **before:** dFurnishedOrders: 47 of 52 resumes that followed a wake were claim-caused, 46 with an audit after; 96.7 min of resume and 74.8 min of audit. dLinkedLibrary: 175 of 249, 175 audits, 231.4 and 151.6 min. dWellOiledMachine: 409 of 503, 404 audits, 509.0 and 622.4 min. Inferred, since driver.log does not record the FULL reason: a wake followed by a resume during which gov-feed.log shows a claim write. Upper bounds for 'claim alone', because claim is tested before orphans, tree idle and the task reasons; in dFurnishedOrders 36 of the 47 had a commit within 1800 s, so tree idle could not hold, and 11 are undecided. (PINNED 2026-12-23)
- **saving:** At HEAD 96.7 + 46 x 7 s - 47 x 13.5 s = 91.5 min over 54 units, about 1.7 min per unit; 7 s is the replayed audit of TOOL-aCountedHours-36. 3.0 with the old audit. By the same sum about 2.7 for dWellOiledMachine and 2.6 for dLinkedLibrary. This is main-session time, partly overlapping running agents. (PINNED 2026-12-23)
- **must hold:** Checks 107 and 108, the compare-and-swap write, renews from read_lease_renewal, and every arm at tools/unattended/unattended.test.sh@2d27fe17:11344-11430. New arms: an aged own claim alone reads HEALTHY and moves the ref; an aged claim with an idle tree reads FULL tree idle and moves no ref; a foreign claim reads FULL claim.

## Candidate: unit 3 Call write_claim_beat whole from --wake

- **verdict:** rejected
- **mechanism:** --wake runs the existing --beat function when the claim is due.
- **losing test:** It costs more than writing the claim directly.
- **result:** Loses: it adds a liveness read (median 8.0 s) and a second claim fetch (6.2 s traced). The one --beat in dFurnishedOrders took 71.2 s.

## Candidate: unit 3 The prompt runs --beat on FULL claim

- **verdict:** rejected
- **mechanism:** Change the wake prompt so a claim reason runs --beat instead of --resume and --audit.
- **losing test:** A stalled run whose claim is also due must still get its audit.
- **result:** Loses by code order: claim is tested at tools/unattended/unattended.sh@ea412806:13170, before the tree clocks at 13183, so a stalled run prints claim and would skip its audit.

## Candidate: unit 3 Raise the claim's due threshold

- **verdict:** rejected
- **mechanism:** Make a claim due later than a quarter of RESUME_STALE_BOUND (tools/unattended/unattended.sh@ea412806:3000).
- **losing test:** A renewal must no longer cost a full resume and audit.
- **result:** Loses by reading the code: every renewal still costs the pair, so it only makes them rarer.

## Candidate: unit 3 Rely on the outside resume tick

- **verdict:** rejected
- **mechanism:** tools/runtime/resume-tick.sh@3aafc002:547-553 already runs --beat for a LIVE run.
- **losing test:** It must be running on this node.
- **result:** Already built, but loses: 6 --beat calls across all slugs since 1 December. Registering it is the owner's act.

## Candidate: unit 4 Cheaper whole-tree facts

- **verdict:** picked
- **mechanism:** Part 1: read_first_commit_date (tools/unattended/lib-unattended.sh@185f0c6d:2530) finds the oldest touch first and starts its --follow walk there, not at HEAD. Part 2: the spec-token checker reads each spec once per run; main, read_carries_texts and scan_arm_labels each re-read the corpus today.
- **files:** tools/unattended/lib-unattended.sh; tools/check-spec-tokens.py; their tests
- **losing test:** Part 1: the cheaper walk gives another date or is no faster. Part 2: the output changes or no time is saved.
- **result:** Part 1 survives: 6.1 to 6.9 s against 9.6 to 17.0 s, same date on three builds, but all three dates were 2026-10-26, so that is weak proof. Part 2 is untested: one run made about 10,000 opens, costing about 70 s at load near 60. (PINNED 2026-12-23)
- **before:** Median live dispatch 55.2 s. Traced HEAD dispatch 223.7 s at load 18 rising to 38: checker 178.7 s, claim 19.6 s, chain gate 13.5 s.
- **saving:** Part 1: about 4 to 10 s a dispatch, 0.1 to 0.4 min per unit at 1.4 to 2.6 dispatches a unit. Part 2: not measured on a quiet node. (PINNED 2026-12-23)
- **must hold:** The build must show the new date equals the old for every tracked RUN.md and RUN.*.md, and that the checker's output is byte-identical. No refusal changes.

## Candidate: unit 4 Several units in one --dispatch call

- **verdict:** rejected
- **mechanism:** Loop the per-unit checks over one read of the shared facts.
- **files:** tools/unattended/unattended.sh, its tests, the verbs guide and its template
- **losing test:** Units must be dispatched together often enough to beat cheaper facts.
- **result:** Loses now: of 53 consecutive first dispatches, 6 share an anchor and 7 fall within 15 minutes.
- **saving:** A second unit saves about 97% of a dispatch, 53 s at the live median: 7 x 53 s / 54 = 0.11 min per unit. If every unit were paired, the guide's limit of two gives 0.44. (PINNED 2026-12-23)
- **must hold:** Per unit, check 49 unless noted: id shape; --writes present (112); MISSING, THIN, malformed order, FORKED; order gate; own consumes-from edges; held asks; path shape, spelling, run-state file and shared records; fix keeps; generated index with its generator; overlap against open passes and against the other units of the batch; ended fix-pass loop (37); rework budget. Shared refusals stop the whole batch: 118, 26, 86, 108, and 49 for a malformed roster, unreadable or cyclic edges and the spec-token checker. A refused unit should refuse its whole batch, with no dispatch row and no budget draw for any unit. The FORKED hold parks its own row before refusing, so it must run before any dispatch row.

## Candidate: unit 4 Let the per-spec cache go live when a packet was checked

- **verdict:** rejected
- **mechanism:** Name the new cache generation live even where the whole key cannot be replayed.
- **losing test:** Per-spec grading must be a large share of the checker.
- **result:** Loses: 12.7 s of 237.5 s. The live run holds no key and no live cache, because a checked packet blocks both.

## Candidate: unit 4 Avoid the packet render

- **verdict:** already owned
- **mechanism:** The packet join reads only tracked packets, so it ends once the packet is no longer committed.
- **losing test:** Another ask already owns it.
- **result:** Owned by the ruling on TOOL-aCountedHours-18. It is the checker's largest single cost: 61.7 s of 237.5 s and 90.6 s of 204.2 s. Whether running it beside the other joins helps is untested.
