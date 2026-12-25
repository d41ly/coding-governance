# Brief — dWaggedTail: every reader of the exhaustion row expects the tail the driver writes

**Serves:** research TOOL-dWaggedTail-1
**Caused-by:** TOOL-dWaggedTail-1

## The prompt

> In the coding-governance repo, run `/session-kickoff`, then carry one small build that brings the readers of the exhaustion row up to its current shape. […] First confirm the row the driver writes today by reading `--exhausted --by spend-cap` in `tools/unattended/unattended.sh`, then correct each reader and page, and grep for others. Specs go through gov-spec-writer and code through gov-builder. […] Do not run the suites under `tools/unattended/`, and run other slow held suites only on the owner's typed `slow suites:` line; run the affected case alone and report the suite as owed. […] Done means: the spend fixture's case passes on its own, the driver suite's assertion matches a row the driver really writes, the docs state the current row, and the full bar is green. Merging to main and pushing each wait for the owner's explicit ask.

## The brief

### Goal
Every reader and page that expects the exhaustion row to end at ` · cause spend-cap` expects or states the row `run_exhausted` writes today, whose reason is `ending <e> · spent <s>/<t> · open <ids> · cause spend-cap · pick <e>`, or ` · withheld policy` in the pick's place where the ending is `park-for-owner`.

### Items
1. One unit, TOOL-dWaggedTail-1, five places. `tools/runtime/spend.py`, the AC3 row match in `run_fixture`: a pattern anchored at ` · cause spend-cap$` owes the pick tail, naming the ending the same row opens with.
2. `tools/unattended/unattended.test.sh`, the `driver-exhausted-by` arm: the assertion "--by spend-cap parks one row naming its cause", anchored at ` · cause spend-cap$`, and the comment above the arm that calls the cause the row's end.
3. `tools/unattended/VERBS.template.md`, the `--exhausted` bullet, which calls the cause the row's last field and writes the bare form's row with no tail, and its rendered copy `memory/guides/UNATTENDED-VERBS.md`, re-rendered by the kit and never edited by hand.
4. `help/loop.md`, the "End a spent build" bullet, and `help/runtime.md`, "The cap's ending" bullet: each says the row ends ` · cause spend-cap`.
5. The sweep for other readers, run at 1142b3cb26 by `git grep` for `cause spend-cap` and for `on-exhausted` over the tree outside `memory/builds`, found no sixth place. The spec states the sweep and its result.

### Acceptance
1. `python tools/runtime/spend.py --fixture` passes, its AC3 cap case included; at the base that case is the one that fails.
2. The driver suite's assertion counts one row over a run-state file the driver itself wrote for `--exhausted <slug> --by spend-cap`, and counts none with the base's pattern. It is observed as the one arm or as its pattern alone, never as the suite.
3. The verbs guide, its rendered copy and both help pages state the cause followed by the pick or by the withheld policy, and no page calls the cause the row's end.

### Gates
unattended kit gate · unattended protocol size · unattended skill wiring · memory hygiene · spec tokens · writing practice · help page commands · lexicon naming predicates · the full bar at the push boundary. The suites under `tools/unattended/` are named owed.

### Non-goals
The driver's row grammar: `run_exhausted`, `derive_exhausted_tail` and `read_exhausted_row` in `tools/unattended/unattended.sh` stay as they are. `tools/loop/budget.py`, which TOOL-dMendedMail-4 corrected. Any other arm of the driver suite, which build dRedeemedHarness carries. The records under `memory/builds/` of closed builds.

### Limitations
No suite under `tools/unattended/` runs, and no other held suite runs without the owner's typed `slow suites:`. A shipped kit edit is Tier-2. No merge and no push without the owner's explicit ask. No kit version is minted here: the lander mints it. Build dRedeemedHarness edits the same driver suite on another branch, so the edit there stays inside the one arm. The spend fixture answers for this change only where its temp directory and the kit share a drive: on this node the temp root is on D: and the worktree on C:, and there four cases fail on `path is on mount 'C:', start on mount 'D:'`, a defect outside this build. Run it from a clone of this repository under the temp root.

### Reuse
The seam is the check TOOL-dMendedMail-4 built in `tools/loop/budget.py#run_budget_plant`, which owes ` · cause spend-cap · pick <ending>`, and the driver suite's own bare-form assertion "--exhausted parks one exhaustion row", which already ends ` · pick close-incomplete$`. The row's one writer is `run_exhausted` in `tools/unattended/unattended.sh`, its tail `derive_exhausted_tail` (TOOL-dSettledFork-1). Prior records: TOOL-dMendedMail-4, TOOL-dSettledFork-1, TOOL-dWellOiledMachine-990, TOOL-dDeclaredLoop-31. Recall terms: exhaustion row flow.on-exhausted pick tail withheld policy cause spend-cap derive_exhausted_tail dSettledFork decision row park.

## Drawn from the session

> `park "$rel" decision flow.on-exhausted "ending $_xe · spent ${_ex_state#* } · open ${_ex_open:-none}$_xc$(derive_exhausted_tail "$_xe")"`, and `derive_exhausted_tail` prints ` · withheld policy` for `park-for-owner` and ` · pick <ending>` for every other ending.
— agent, 2026-12-24, `tools/unattended/unattended.sh` at 1142b3cb26

> `python tools/runtime/spend.py --fixture` at 1142b3cb26 in a clone on the temp drive: 7 cases, 1 failed, "AC3 under a cap of 5000 the write prints cap reached at 5500 and the exhaustion row names its ending", its driver line `unattended: exhausted — ending close-incomplete · spent 0/6 · open TOOL-tHz-1 · cause spend-cap` and its matched rows `[]`.
— agent, 2026-12-24, the fixture's own output, 1m50s

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: In the coding-governance repo, run `/session-kickoff`, then carry one small build that brings the readers of the exhaustion row up to its current shape. […] Merging to main and pushing each wait for the owner's explicit ask. (the task the owner's starting session handed this session, 2026-12-24; the owner was not asked a second time, and was not asked about a spec audit)
