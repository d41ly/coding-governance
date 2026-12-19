# dBlankedReceipt — asks

## Asks
- TOOL-dBlankedReceipt-1 · filed 2026-12-19 · THE LOOKUP CUTOFF TAKES A STALE DELETION. In check-memory-hygiene.sh the c12_lcut block reads the newest deletion of reuse_lookup.py in history, so a lookup deleted, re-added and then taken out again by the commit being graded is dated by the old deletion, and specs written while it was back are refused. M1 of round 1 of the closing review of DEPL-dBlankedReceipt-5 · accept a fixture that deletes, re-adds and stages a second deletion grades a spec citing the lookup as before any cutoff, seen red at the engine of dc45dcd58
- TOOL-dBlankedReceipt-2 · filed 2026-12-19 · THE LOOKUP-CUTOFF ARM DOES NOT PROVE ITS SILENT SPECS WERE GRADED, and lacks two merge cases. In check-memory-hygiene.test.sh run_lookup_case, specs 64, 66, 68 and 69 pass by a miss line, so a spec the engine stopped at its header passes too, while the comment above the call sites and section 4 of the spec of DEPL-dBlankedReceipt-6 say it was graded. L1 of round 2. No case merges a spec with no reuse evidence, or a branch spec citing the retired lookup; both were probed by hand on 2026-12-19 and grade correctly · accept each silent spec is asserted to hold a valid Status header, the section 10 heading and its own probe text before setup ok; the two merge cases are arms, the second seen red with MERGE_HEAD dropped from c12_tips; the comment and the spec sentence say only what is proved
- TOOL-dBlankedReceipt-3 · filed 2026-12-19 · A STALE REMOTE-TRACKING TIP LEAVES A RUN WITH NO ITEM, AND NO ACT CAN FIX THE RECORD. Where origin/main is stale the position reads next none, the card reads item none, and the actions.free arm of scratch-guard.js refuses the commit of a just-parked decision, the push and so the --handoff, which refuses a dirty tree. The refusal names neither the stale tip nor git fetch, so on 2026-12-19 this run parked an owner decision over a spent budget that was not the cause · accept with a stale remote-tracking tip, the refusal or the boundary names the stale tip and the fetch that clears it, and a run whose only dirty path is its own staged RUN.md can commit it and hand off
- TOOL-dBlankedReceipt-4 · filed 2026-12-19 · A FRAMER THAT HANDS BACK THROUGH A TOOL HAS NO RETURN TEXT FOR handoff.py render --framed-by. The gov-prompt-writer returned its framing through SubagentHandback twice in this run, and the renderer read no return text from its transcript, so each framing had to be asked for again as plain text · accept --framed-by reads a framing handed back through the hand-back tool, or its refusal names the plain-text restatement
- DEPL-dBlankedReceipt-7 · filed 2026-12-19 · held red: suite review-replay selftest red at 16191ff7 on the daily held job, run 50474624748 · seen `{prefix}/workflows/review_replay.py`@16191ff7 run `python3 {prefix}/workflows/review_replay.py --selftest` · accept the suite is green on the daily held job at the default branch's tip
- DEPL-dBlankedReceipt-8 · filed 2026-12-19 · held red: suite roles render selftest red at 16191ff7 on the daily held job, run 50474624748 · seen `{prefix}/roles/render_agents.py`@16191ff7 run `python {prefix}/roles/render_agents.py --selftest` · accept the suite is green on the daily held job at the default branch's tip
- DEPL-dBlankedReceipt-9 · filed 2026-12-19 · held red: suite routed-commits selftest red at 16191ff7 on the daily held job, run 50474624748 · seen `{prefix}/memory-tree/routed_commits.py`@16191ff7 run `python3 {prefix}/memory-tree/routed_commits.py --selftest` · accept the suite is green on the daily held job at the default branch's tip
- DEPL-dBlankedReceipt-10 · filed 2026-12-19 · held red: suite annotations-read self-test red at 16191ff7 on the daily held job, run 50474624748 · seen `{prefix}/hooks/annotations-read.test.sh`@16191ff7 run `bash {prefix}/hooks/annotations-read.test.sh` · accept the suite is green on the daily held job at the default branch's tip
- DEPL-dBlankedReceipt-11 · filed 2026-12-19 · held red: suite annotations selftest red at 16191ff7 on the daily held job, run 50474624748 · seen `{prefix}/memory-tree/annotations.py`@16191ff7 run `python3 {prefix}/memory-tree/annotations.py --selftest` · accept the suite is green on the daily held job at the default branch's tip

## Dispositions
- SEV · TOOL-dBlankedReceipt-1 · LOW · it only refuses too much, and no tree here has re-added the lookup
- SEV · TOOL-dBlankedReceipt-2 · LOW · specs 65 and 67 share the helper and red on a wholesale failure
- SEV · TOOL-dBlankedReceipt-3 · MED · an unattended run stops and asks its owner a wrong question
- SEV · TOOL-dBlankedReceipt-4 · LOW · one extra message per framing, with a known workaround
- KEEP · TOOL-dBlankedReceipt-1 · a medium of the closing review carried to its exit, no blocker; it needs its own fixture and engine change
- KEEP · TOOL-dBlankedReceipt-2 · a low of the closing review carried to its exit, no blocker; a later unit on the arm takes it
- KEEP · TOOL-dBlankedReceipt-3 · a defect of the run tooling, outside this build's goal
- KEEP · TOOL-dBlankedReceipt-4 · a defect of the roles kit, outside this build's goal
- SEV · DEPL-dBlankedReceipt-7 · HIGH · a held self-test is red on the default branch's daily job
- KEEP · DEPL-dBlankedReceipt-7 · filed by an unattended run for the owning build; outside this build's goal
- SEV · DEPL-dBlankedReceipt-8 · HIGH · a held self-test is red on the default branch's daily job
- KEEP · DEPL-dBlankedReceipt-8 · filed by an unattended run for the owning build; outside this build's goal
- SEV · DEPL-dBlankedReceipt-9 · HIGH · a held self-test is red on the default branch's daily job
- KEEP · DEPL-dBlankedReceipt-9 · filed by an unattended run for the owning build; outside this build's goal
- SEV · DEPL-dBlankedReceipt-10 · HIGH · a held self-test is red on the default branch's daily job
- KEEP · DEPL-dBlankedReceipt-10 · filed by an unattended run for the owning build; outside this build's goal
- SEV · DEPL-dBlankedReceipt-11 · HIGH · a held self-test is red on the default branch's daily job
- KEEP · DEPL-dBlankedReceipt-11 · filed by an unattended run for the owning build; outside this build's goal
