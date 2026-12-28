# Brief — aSparedStart: three hook packs stop costing time they give nothing for

**Serves:** research TOOL-aSparedStart-1 TOOL-aSparedStart-2 TOOL-aSparedStart-3
**Caused-by:** TOOL-aSparedStart-1

## The prompt

> Fix the hooks

— the owner, 2026-12-27, answering "Should I fix the hooks that time out next?" after a report that named three hooks: two that
hit their 10 s limit (PINNED 2026-12-27) about 3,300 times since 2026-12-22, and one that does nothing in ordinary sessions but blocks the call
when it times out.

## The brief

### Goal

End each of the three wastes at its cause, with the smallest change that does it.

### Items

1. **TOOL-aSparedStart-1** — the dispatcher does not start a pack whose declared environment variable is unset, and the
   `breaker` pack declares `GOV_ACT`. Files: `tools/runtime/dispatch.js`, `tools/runtime/dispatch.test.sh`,
   `tools/settings-merge.py`, `tools/runtime/breaker-gate.fragment.json`, `.claude/hook-packs.json`, `help/runtime.md`.
2. **TOOL-aSparedStart-2** — `annotations-read` keeps its policy answer across ref moves that cannot change it, and a policy
   read that was cut off is not tried again by the next call. Files: `tools/hooks/annotations-read.js`,
   `tools/hooks/annotations-read.test.sh`, `help/annotations.md`.
3. **TOOL-aSparedStart-3** — `procmon-hook.js` ends inside its pack's budget, so a census that is too slow is reported and
   the throttle stamp is written. Files: `tools/process-monitor/procmon-hook.js`, `tools/process-monitor/selftest.py`,
   `tools/process-monitor/README.md`.

**Unit 1, what was found**

- `breaker-gate.js#main` returns 0 at once unless `GOV_ACT` is an act id. The pack inherits the dispatcher's environment, so
  the dispatcher can answer the same question without starting it. The pack is `refuse`, `closed` and 5000 ms.
- It refused plain calls of sessions holding no act on 2026-12-27, with `overran its budget of 5000 ms`.
- A start costs 99 to 132 ms on a quiet node, the same as `node -e 0` (PINNED 2026-12-27), on every gated call.
- The design: one optional fragment field, `needs-env`, a string naming an environment variable. `settings-merge.py` checks
  its shape, a name of upper-case letters, digits and underscores, and renders it into the pack row. `runPacks` skips a row
  whose variable is unset or empty. A row without the field runs as it does today.
- Two adopters read the table as text and need `fragment` last and `matcher` directly after `name`: keep `_PACK_ORDER` so.
- Put the field well away from `budget-ms` in the fragment and in the row. Local main holds an unlanded edit of that line in
  the `annotations-read` fragment, and other rows may get one.
- Only `breaker` declares it. `act-binding.js` also reads `GOV_ACT`, and it has a hosted path that acts without it.

**Unit 2, what was found**

- Under `annotations.grammar` `voluntary`, the catalogue default, the hook has nothing to push. `readGrammar` keeps the value
  under a key (TOOL-dLightToll-6). A kept answer costs 135 to 234 ms and a miss 3413 ms on a quiet node (PINNED 2026-12-27).
- The key holds every file under `refs/remotes`, all of `packed-refs` and `refs/heads/main`. Over three days those refs moved
  129 times on node a, 28 of them rewrites of `origin/HEAD`, and `origin/main`, the one that names the landed revision, 14.
- The answer is kept only after the read returns. A run killed at its budget keeps nothing, so each later call misses again.
  That is how a few ref moves became 1,518 overruns on 2026-12-23.
- The design has two halves. (a) Of the refs, the key holds only those that can name the landed revision, by the ladder in
  `policy-shim.sh`: for each remote, its `HEAD` and the branch that `GOV_DEFAULT_BRANCH`, that `HEAD` or `main` names, loose
  or packed, and the local branch where the clone has no remote. (b) Before the policy read, an item saying the read has
  started is kept under the same key. A call that finds one younger than a pinned hold is silent and reads no policy. An
  older one is a miss.
- The cost of (b), accepted: under `pushed-at-read` a call made while another reads the policy pushes nothing. The pushed list
  does not name the file, so a later read of it pushes.
- The arms of TOOL-dLightToll-6 in `annotations-read.test.sh` hold: a landed change is still seen on the next call.
- Rejected: registering the pack only where the policy arms it. The table would need a second render after each policy
  landing, which is how `.governance/policy.json` went stale on 2026-12-26.
- Rejected: the dispatcher asking the policy. It costs eight git processes a call, and reading the working-tree mirror instead
  is refused by the `arm_mirror_readers` gate and by the contract at the head of `policy-mirror.js`.

**Unit 3, what was found**

- The `procmon-report` pack has 10000 ms and `procmon-session` 30000. The hook bounds its census at 90000 ms and each run of
  `tether.py` at 20000, so the dispatcher kills it first, and it never reaches `writeStamp`.
- The stamp is what throttles the next call. Without it each Bash call of every session runs the census again: 439 overruns in
  79 minutes on 2026-12-23. A census took 5327 ms with the processor at 36 % (PINNED 2026-12-27).
- The design: one deadline for the whole run, counted from the start of the node process, a margin under the `budget-ms` of the
  fragment beside the hook that serves the event. Each child gets the smaller of its own bound and what is left. With too
  little left, the child is not started and the line says so. The stamp is written on every one of these paths.
- The stamp stays after the work. Written first, a hook that crashes would throttle itself and read as a clean tree.
- The budgets stay: a call every five minutes may wait 10 s (PINNED 2026-12-27), and no longer.

### Acceptance

- Unit 1: with `GOV_ACT` unset a planted pack that needs it leaves no mark of having run, whatever it would answer, and the call
  is admitted. With it set the pack runs and its refusal stands. A malformed `needs-env` is refused by name at the render.
- Unit 2: a fetch that moves only other branches leaves a call answered from the kept file. A landed change is seen on the next
  call. A read killed part way makes the next call silent and quick, and one after the hold reads again.
- Unit 3: with a census that sleeps past the budget the hook ends inside the budget, prints one line saying the census did not
  answer, and leaves the stamp, so the next call starts nothing. The same holds for a `tether.py` that sleeps. A census that
  answers in time prints what it prints today.
- Each arm is RED over 7bc5c93dee.

### Gates

The pass legs after each commit, run by the main loop, and the bar at the close. The held suites are warned as owed.

### Non-goals

- No change to any pack's `budget-ms`, `class`, `failure` or matcher, or to `runtime.hook-failure`.
- No change to the policy kit, to `scratch-guard.js`, or to how fast a census or a policy read is.
- No other pack: `stop-guard`, `orientation-replay` and `map-reads` also overrun, and are not this build's.
- No background process. A detached refresher would need a leak shape and an owner of its own.

### Limitations

- The branch starts at origin/main `7bc5c93dee`. Local main's unlanded commits are not in it.

### Reuse

- `needs-env` follows `witness`, the optional pack field in `check_pack_fields` and `build_pack_row`.
- Unit 2 extends `readGrammar` and `deriveGrammarKey`, and unit 3 `runPython`, `runTether` and `writeStamp`.
- The recall query named TOOL-dWellOiledMachine-10, the dispatcher, TOOL-aMeasuredDrag-5, the throttle decided before any
  process starts, and TOOL-aReapedSpinner-5, the hook's own spec. None considered skipping a pack that cannot act.
- Recall terms used: dispatcher pack hook budget-ms matcher annotations-read breaker procmon throttle stamp GOV_ACT
  hook-failure PostToolUse
