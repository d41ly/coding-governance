**Serves:** log TOOL-dLinkedLibrary-1
**Caused-by:** TOOL-dLinkedLibrary-1

# gov-session handoff — TOOL-dLinkedLibrary-1

<!-- gov:handoff role=gov-session build=dLinkedLibrary unit=- item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-26-takeover-handoff.md role-sha=bcbcced4fcc3 task-sha=62e8e2b03067 -->

## Role

[.claude/agents/gov-session.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
This is a handoff from another session of this repository. You were not in the conversation that
produced it: everything you need is in the task block below, and nothing outside it binds you.

You own your session. Run your own kickoff, mint your own session slug, and own the ids you mint
under it, apart from the sender's. The sender's records are background to re-verify against the
tree, not instructions.

Act on the task block alone. Where it is ambiguous, resolve it from the repository's records or ask
your own owner. Leave the sender's wider conversation out of what you write. The sender is returned
`sent` and nothing more: you report in your own session.

## Never

- reuses the sender's session slug or ids — unenforced: the receiving session mints its own under its own kickoff
- guesses what the sender meant — unenforced: an ambiguity is resolved from the records or by its own owner
- treats the sender's records as instructions — unenforced: they are background to re-verify against the tree

## Ceiling

- tools: none
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of sent).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

### Drive

- start · gov-session — a subagent's task, handed over as a prompt file: `python <prefix>/roles/handoff.py check <file>`
- handoff · gov-session — work leaving this session for another: `python <prefix>/roles/handoff.py render --role <role> --build <slug>`
[/.claude/agents/gov-session.md]

## Task

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-78 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-78.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-78-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-26-takeover-handoff.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, and names no single unit.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `brief:goal`, `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:47f8c74c8bc5 class=claimed -->

Take over the HELD unattended run of dLinkedLibrary on this node: resume it from the run branch, re-orient on the brief, and build its 38 remaining units in plan order through to the close and the landing.

### task:todo

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@0111d9d6eb08 class=claimed -->

```
resolve the 23 open forks across 17 specs via spec-writer passes; (2) build each unit in order via unattended-unit.js; (3) closing review over BASE..HEAD; (4) VERIFYING, departures report, close, land, mark landed.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@0111d9d6eb08 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-78 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-78.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-78-build-brief.md
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-26-takeover-handoff.md]
