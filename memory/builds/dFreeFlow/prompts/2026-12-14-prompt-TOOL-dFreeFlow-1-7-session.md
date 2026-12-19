**Serves:** log TOOL-dFreeFlow-1
**Caused-by:** TOOL-dFreeFlow-1

# gov-session handoff — TOOL-dFreeFlow-1

<!-- gov:handoff role=gov-session build=dFreeFlow unit=TOOL-dFreeFlow-1 item=- path=memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-7-session.md role-sha=bcbcced4fcc3 task-sha=b18427f2f7a0 -->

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

[memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-7-session.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dFreeFlow`, unit `TOOL-dFreeFlow-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:dd9d1566864c class=claimed -->

Open and run the build this brief states, in a fresh worktree from main, through /unattended --prompt with this prompt file as its prompt.

### brief:goal

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-session-commit-checks.md@6b72a896ace4 class=claimed -->

```
A build that moves gov's cheap, no-waiver push-boundary predicates to commit time, so a fix that today needs a history rewrite, a deviation fold or an owner grant is refused at the commit that would cause it.
```

### task:todo

Read the To-do field of the card's ## task section at c:/projects/coding-governance/.git/orientation/2c7e26dd-be0b-472b-a18e-3227ab213130.md; it is neither copied nor pinned here.

### card:route

build dFreeFlow · unit TOOL-dFreeFlow-1 · spec -
[/memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-7-session.md]
