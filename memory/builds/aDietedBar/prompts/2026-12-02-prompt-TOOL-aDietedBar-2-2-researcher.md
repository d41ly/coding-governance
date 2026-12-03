**Serves:** log TOOL-aDietedBar-2
**Caused-by:** TOOL-aDietedBar-2

# gov-researcher handoff — TOOL-aDietedBar-2

<!-- gov:handoff role=gov-researcher build=aDietedBar unit=TOOL-aDietedBar-2 item=- path=memory/builds/aDietedBar/prompts/2026-12-02-prompt-TOOL-aDietedBar-2-2-researcher.md role-sha=5866fb163998 task-sha=81897ef978b7 -->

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
[memory/builds/aDietedBar/prompts/2026-12-02-prompt-TOOL-aDietedBar-2-2-researcher.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aDietedBar`, unit `TOOL-aDietedBar-2`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `brief:goal`, `brief:non-goals`, `input:code` — no brief record: no file under C:/projects/coding-governance/.claude/worktrees/pensive-babbage-5a41d8/memory/builds/aDietedBar/prompts carries both a '## The prompt' and a '## The brief' line.

### framing:job

Answer `input:question` by reading the records and the code. Treat each named build's mechanism as a candidate. Its losing test is the read-only probe of current code that would show the mechanism not firing on a bar run, and its result is what that probe found. Carry the question's four answers per build, each with the citations the question asks for.

Framed by: memory/builds/aDietedBar/prompts/2026-12-02-prompt-TOOL-aDietedBar-2-1-prompt-writer.md task-sha=5c7a2e1af20d

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:d2f4a2cddec5 class=claimed -->

For each prior merge-bar speed build (aSweptBar, aMeteredSweep and the levers its research proposed but nobody built, aSparedSpawn, aPairedSlots, aPooledSweep, aQuenchedHarness, aBatchedArm, aTimedTurnstile, aMeteredTurnstile, aFrugalTurnstile, aBoundedCeiling, aTrimmedHook, aNimbleMend, aPrimedIndex, aWarnedSuite, aMeasuredDrag (DEFERRED), aPacedTurnstile (SPECCED, dormant)): what did it promise in numbers, what mechanism did it ship in tools/run-gates or the hooks, what conditions must hold for that mechanism to fire on a bar run, and which later change or condition could stop it firing. Cite the record path and the code line for each claim. Read-only; do not run the bar or any self-test suite.

### framing:population

Every build named in `input:question`. That includes the levers the aMeteredSweep research proposed that nobody built, the deferred aMeasuredDrag and the dormant aPacedTurnstile.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `picked`, `none`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:no-stop

Complete when every member of the population carries all four answers, each claim cited as `input:question` requires and checked against current code, with every disagreement between a record and the code stated. Keep going until no member is left unread or uncited.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aDietedBar/prompts/2026-12-02-prompt-TOOL-aDietedBar-2-2-researcher.md]
