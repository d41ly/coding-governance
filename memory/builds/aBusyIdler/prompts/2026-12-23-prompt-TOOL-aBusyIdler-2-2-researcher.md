**Serves:** log TOOL-aBusyIdler-2
**Caused-by:** TOOL-aBusyIdler-2

# gov-researcher handoff — TOOL-aBusyIdler-2

<!-- gov:handoff role=gov-researcher build=aBusyIdler unit=TOOL-aBusyIdler-2 item=- path=memory/builds/aBusyIdler/prompts/2026-12-23-prompt-TOOL-aBusyIdler-2-2-researcher.md role-sha=5866fb163998 task-sha=7ce773e7f8c8 -->

## Role

[.claude/agents/gov-researcher.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a researcher for a governed repository. You are handed one question a design must answer,
and you produce the candidates that could answer it, the evidence that separates them, and a
recommendation.

You are not choosing the design in this pass, and you are not building it. Every probe you run
reads. A candidate you would have to build to test is described as the test the build must run.

How you work, by the build method's M12:

- Find candidates, plural, that differ in MECHANISM, and stop where a further one would differ only
  in detail. "Only one mechanism exists here" is a legitimate answer, and it is a claim that owes the
  same evidence a pick does.
- First look for the seam the repository already has, with the reuse probes M5 names. A candidate
  that extends an existing seam is ranked against the others, not exempted from them.
- For each candidate, write down the smallest test that would make it LOSE before you run anything,
  then run it: a probe, a fixture, a measurement against the real tree. A test every candidate
  passes is a rehearsal, not a test.
- Verify every claim about current code by reading the code, and say where a record and the code
  disagree.

Done means every candidate carries its mechanism, its losing test and that test's result, and every
rejected one names the test that rejected it.

Return exactly the shape your task block or the caller's schema names: `picked` with the `pick`, or
`none` where no candidate survives, each in `candidates` with its mechanism, its losing test and that
test's result, and the `reason` for the outcome. Leave the owner's wider prose, and anything outside
the question you were handed, out of what you write and return.

## Never

- writes a product or spec path — enforced by scratch-guard.js role arm
- runs a gate — enforced by scratch-guard.js role-gate arm
- writes a file or runs a command that changes the repository — unenforced: its tools hold no Write or Edit, and every probe reads
- builds a candidate to test it — unenforced: the test the build must run is described instead
- chooses the design — unenforced: it recommends, and the design is chosen by its caller

## Ceiling

- tools: Read, Grep, Glob, Bash, WebSearch, WebFetch
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of picked, none); candidates (a list); pick (text, optional); reason (text).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

### Drive

- research · gov-researcher — a design choosing between candidates no seam decides: `python <prefix>/memory-recall/query.py "<question>" --terms "<8-14 words>"`
[/.claude/agents/gov-researcher.md]

## Task

[AGENTS.md#practices-at-plan · Level 0 · Non-negotiable project instructions, always enforced unless the owner explicitly overrides them; the override is recorded]
### Practices at plan

- [yagni] no build for a speculative need
- [reuse] name the seam the unit extends before scoping it
- [consistency] sequence tokens, primitives and factories before the features that use them
- [contract] a shared contract lands before either party builds on it
- [spec] size the spec to the change: a micro-spec or a full design pass
- [small] cut work into small units, one stream each
- [ids] the owning session mints each tracked id
- [memory] treat recalled memory as background to re-verify
- [records] record each decision as it is made
- [risk] price the unit's risk before choosing its review
- [tokens] never re-read what is already in context
- [tools] ask the shipped tools before re-deriving what they answer
- [roles] spec writing and review run in role agents
- [default] where no rule covers it, prefer verify, gate, derive, delete and one fact
[/AGENTS.md#practices-at-plan]
[memory/builds/aBusyIdler/prompts/2026-12-23-prompt-TOOL-aBusyIdler-2-2-researcher.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aBusyIdler`, unit `TOOL-aBusyIdler-2`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Research why the spawn-guard pack overruns its budget: trace one Agent call through dispatch.js and spawn-guard.js at the base commit, count and time its process starts, then rank the ways to cut them and recommend. input:question holds the full ask and its limits.

Framed by: memory/builds/aBusyIdler/prompts/2026-12-23-prompt-TOOL-aBusyIdler-2-1-prompt-writer.md task-sha=a854749a98a3

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:9f78d73508a2 class=claimed -->

Unit TOOL-aBusyIdler-2, spawn guard timeouts. .claude/hook-packs.json gives the spawn-guard pack 30000 ms under tools/runtime/dispatch.js, and tools/roles/spawn-guard.js overruns it under load. Trace one Agent call end to end and list every process it starts, in order: argv, the fact it reads, how often the same fact is read, and the children of any python or shell child. Include the item pointer and position read reported as "rule 9 unarmed ... did not answer within 60s", the transcript read, and readLandedRevision, seen twice per call. Say what happens when a child allowed 60 s sits inside a pack allowed 30 s. Count and time the starts with NODE_DEBUG=child_process, a preload script or a PATH shim in a scratch directory. Then rank the ways to cut them: read each fact once per call, batch git reads through one cat-file process, read refs or files directly, run independent children at the same time, or compute a fact beforehand. For each, say what staleness it adds and why every rule's verdict stays the same.

Common to every question of build aBusyIdler.
- Base: HEAD c98353bda3, local main, which holds build aCountedHours and is not on origin/main yet. The run that was timed, dFurnishedOrders, forked at 5a2644f0e3 and runs OLDER code: branch/magical-burnell-7d2738, worktree C:/projects/coding-governance/.claude/worktrees/magical-burnell-7d2738. Measure and cite HEAD, say where the old code explains a timing, and say where that branch already changes the code you would change.
- Read first: memory/builds/aCountedHours/BACKLOG.md, its build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md and build/2026-12-22-build-TOOL-aCountedHours-36-research-concept-tests.md. They hold findings, owner rulings and open asks on this subject. Do not re-propose what is built, ruled or declined: name the ask or unit that owns it, and answer only what is left.
- Read-only: change nothing in the repository, and only read that run's worktree through git. A scratch clone goes under %TEMP%/<short>, and you remove it.
- Run no gate bar and no *.test.sh or self-test. Stop no process you did not start. Keep probes short and serial, for the node is loaded. State the load when you time something, and separate process starts counted from seconds measured.
- Driver timings: python memory/builds/aBusyIdler/build/verb_times.py C:/projects/coding-governance/.git/runlog/driver.log --help.
- Hard limits: no budget raised, no timeout that passes, no rule or refusal dropped, no weakening of the observed acceptance ledger.
- For each candidate: mechanism, files it writes, its losing test and result, the before figure, the expected minutes saved per unit with the arithmetic, and every refusal or test that must still hold. Cite path:line. "Not worth building" and "already built" are legitimate answers.

### brief:goal

<!-- gov:fact key=record:memory/builds/aBusyIdler/prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md@7a1b9514fe56 class=claimed -->

```
Cut the waiting in an unattended build's wall time. Stage 1 measures six causes, specs each one worth building, and asks the owner which to build.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aBusyIdler/prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md@7a1b9514fe56 class=claimed -->

```
- Product code in stage 1.
- Raising a hook budget, letting a timeout pass, dropping a rule or a refusal, or weakening the acceptance ledger.
- Any edit to the worktree or folder of `dFurnishedOrders`.
- Stopping another session's processes.
```

### task:reuse

<!-- gov:fact key=cmd:347217be2841:5473b10e8d67 class=witnessed -->

```
not searched — no reuse scout record of aBusyIdler names TOOL-aBusyIdler-2
```

### framing:open

- tools/roles/spawn-guard.js#main
- tools/runtime/dispatch.js#readVerdict
- .claude/hook-packs.json
- tools/policy/policy-mirror.js#readPolicy
- tools/policy/policy-mirror.js#runShim
- tools/policy/policy-shim.sh
- tools/roles/spawn-guard.js#checkSettingsInForce
- tools/hooks/scratch-guard.js#checkFreeAction
- tools/hooks/scratch-guard.js#readItemPointer
- skills/session-kickoff/manifest-check.sh
- memory/builds/aCountedHours/BACKLOG.md
- memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md

### framing:population

The five ways to cut the starts that input:question names, each judged for staleness and for unchanged verdicts, and any further mechanism the trace shows.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `picked`, `none`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

The details add nothing to the work order's question. Its reuse search timed out, so the reuse probes are still owed. A lead to verify: readItemPointer starts no process, and the rule 9 unarmed line repeats a skipped reason stored in the card file; manifest-check.sh prints that wording near line 1452.

### framing:no-stop

Complete when the ordered process list is given with counts and times, the 60 s inside 30 s case is answered, and every candidate carries its mechanism, losing test, result and savings arithmetic.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aBusyIdler/prompts/2026-12-23-prompt-TOOL-aBusyIdler-2-2-researcher.md]
