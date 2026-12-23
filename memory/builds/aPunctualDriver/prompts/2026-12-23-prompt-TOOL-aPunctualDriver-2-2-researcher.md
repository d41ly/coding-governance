**Serves:** log TOOL-aPunctualDriver-2
**Caused-by:** TOOL-aPunctualDriver-2

# gov-researcher handoff — TOOL-aPunctualDriver-2

<!-- gov:handoff role=gov-researcher build=aPunctualDriver unit=TOOL-aPunctualDriver-2 item=- path=memory/builds/aPunctualDriver/prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-2-researcher.md role-sha=5866fb163998 task-sha=a03cff50a04a -->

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
[memory/builds/aPunctualDriver/prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-2-researcher.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aPunctualDriver`, unit `TOOL-aPunctualDriver-2`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Answer both parts of the question record from the code, each claim with its function name and line. Part A: the smallest change with which --dispatch leaves the orientation card ready for the unit it admits, with no separate append. Part B: how --check-specs names forked and deferred specs, and where --dispatch refuses a deferred spec before its slow spec-token check. Give candidates, losing tests and a recommendation for each part.

Framed by: memory/builds/aPunctualDriver/prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-1-prompt-writer.md task-sha=a09ac4af4386

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:7e352cdbc8d7 class=claimed -->

memory/builds/aPunctualDriver/prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-question.md

### brief:goal

<!-- gov:fact key=record:memory/builds/aPunctualDriver/prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md@e61b4d9aa931 class=claimed -->

```
Remove four waits the unattended driver makes a run pay, each an open ask of aCountedHours. The evidence is rows 4, 5, 40,
46, 55 and 56 of `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aPunctualDriver/prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md@e61b4d9aa931 class=claimed -->

```
- No agent may write an owner-only value, by any new route. Only the landing stops waiting for it.
- `check_path_held`, the `start:` line and the open-pass reader stay as they are.
- `memory/guides/BUILD-METHOD.md` with its template, and `.githooks/`, belong to sibling sessions.
- The rest of `TOOL-aCountedHours-20`.
- No merge into main and no push.
```

### task:reuse

<!-- gov:fact key=cmd:e86d1270bea3:9597a9a81b6c class=witnessed -->

```
not searched — no reuse scout record of aPunctualDriver names TOOL-aPunctualDriver-2

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/fcad0268-df80-42a6-b9be-ff3f13f3f73b.md; it is neither copied nor pinned here.
```

### framing:open

- tools/unattended/unattended.sh#verb_dispatch
- tools/unattended/unattended.sh#check_dispatch_specs
- tools/unattended/unattended.sh#check_unit_spec
- tools/unattended/unattended.sh#run_spec_token_check
- tools/unattended/lib-unattended.sh#check_unit_deferred
- skills/session-kickoff/manifest-check.sh#check_card_route
- tools/hooks/scratch-guard.js#readCardPreconditions
- .claude/skills/build/SKILL.md
- tools/unattended/VERBS.template.md
- tools/workflows/unattended-build.template.js

### framing:population

Part A, questions 1 to 5, for TOOL-aPunctualDriver-2. Part B, questions 1 to 3, for TOOL-aPunctualDriver-6. Evidence rows 4, 55 and 56 of the aCountedHours research record the question names.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `picked`, `none`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

Read the question record first, then items 2 and 6 of the brief it names; git tracks neither yet, so both are read from the working tree.
The question covers two units, so one return answers both: say in each candidate, and in the pick, which part it serves.
A refused dispatch leaves the card as it was, and a card that cannot be written does not lose the dispatch.
Say whether the kickoff check script or the driver owns the write, and what an adopter without the kickoff skill gets.
Tests run in a scratch repository under %TEMP% with a short path, over the code as it stands. A candidate that needs new code is described as the test the build must run.
Read no live run; dFurnishedOrders is one, in another worktree. Run no self-test suite.
The shipped kits may spell no install path of this repository, and each spawn is dear on Windows with Git Bash.

### framing:no-stop

Complete when all eight questions are answered with function and line, and each part has its candidates, each with its mechanism, losing test and result, and a recommendation or a reasoned none.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aPunctualDriver/prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-2-researcher.md]
