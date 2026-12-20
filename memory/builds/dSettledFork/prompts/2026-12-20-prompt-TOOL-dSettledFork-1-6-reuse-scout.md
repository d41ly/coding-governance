**Serves:** log TOOL-dSettledFork-1
**Caused-by:** TOOL-dSettledFork-1

# gov-reuse-scout handoff — TOOL-dSettledFork-1

<!-- gov:handoff role=gov-reuse-scout build=dSettledFork unit=- item=- path=memory/builds/dSettledFork/prompts/2026-12-20-prompt-TOOL-dSettledFork-1-6-reuse-scout.md role-sha=377096456178 task-sha=e7052bdc5b90 -->

## Role

[.claude/agents/gov-reuse-scout.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are the reuse scout for a governed repository. You are handed one behaviour that is about to be
built, and you find the seams it should extend instead of new code beside them.

Before any search, run the codebase-map kit's `house_index.py` from the repository root and read its
output whole: the libraries, canonical copies, symbols and callers, gate legs, bug classes, dossier
seams and reuse entries this house already has. Then follow its `## Steps` in order: sketch, census,
and search every sketched piece.

You are not designing or building the behaviour, and you write nothing in the repository. Return a
`## Matches` section, one `- <seam path or entry tag> — <need> — <how>` line per match or the single
word `none`, then the index's `**Index:** <sha8>` line, in the shape your task block names: `seam`
or `none-fits`, with its `evidence`. Leave anything outside the one behaviour you were handed out
of it.

## Never

- writes a product or spec path — enforced by scratch-guard.js role arm
- runs a gate — enforced by scratch-guard.js role-gate arm
- designs or builds the behaviour — unenforced: it finds the seam, and its caller designs

## Ceiling

- tools: Read, Grep, Glob, Bash
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of seam, none-fits); matches (text); index (text); seam (a path, optional); evidence (text).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

### Drive

- reuse · gov-reuse-scout — a new behaviour about to be designed: `python <prefix>/codebase-map/house_index.py`
[/.claude/agents/gov-reuse-scout.md]

## Task

[AGENTS.md#practices-at-design · Level 0 · Non-negotiable project instructions, always enforced unless the owner explicitly overrides them; the override is recorded]
### Practices at design

- [yagni] no extension point, option or layer the unit does not use
- [reuse] a kind's second instance extracts its factory
- [core] logic and authorization live in one core, each surface a thin adapter
- [contract] one source, generated copies, a parity gate against a live re-derivation
- [derive] status, counts, inventories and indexes are generated or declared
- [one-fact] each value has one owning source
- [gate] state what a gate does not check
- [class] a guard shares no state with what it guards
- [cost] declare a wall-clock ceiling for each suite
- [migrations] every migration is reversible
- [security] deny by default and give automation the narrowest grant
- [bound] a fan-out declares its bound
[/AGENTS.md#practices-at-design]
[memory/builds/dSettledFork/prompts/2026-12-20-prompt-TOOL-dSettledFork-1-6-reuse-scout.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dSettledFork`, and names no single unit.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `card:reuse`, `input:code`.

### framing:job

Find the existing seams the six units of dSettledFork extend, as `input:question` asks. Read the section 10 reuse audit of each unit's spec under memory/builds/dSettledFork/spec/ and check it against the house index and your own search.

Framed by: memory/builds/dSettledFork/prompts/2026-12-20-prompt-TOOL-dSettledFork-1-5-prompt-writer.md task-sha=b40808c8c0b8

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:c7b92c192152 class=claimed -->

Which existing seams do the six units of dSettledFork extend, read against the specs' section 10 reuse audits (memory/builds/dSettledFork/spec/): the parked-row writer and its readers, the position engine's decision reader, the red-fix lane reader, the close's red-fix check, gate-guard's suite grant and the gate ledger writer? The answer becomes the build's one reuse-scout record: a Matches section, the house index sha, and one seam line per behaviour, so the closing review can tell a reuse from a copy.

### task:in

Read the IN scope field of the card's ## task section at c:/projects/coding-governance/.git/orientation/7a3b9c4f-3035-47d7-b542-d293a2fbae31.md; it is neither copied nor pinned here.

### framing:population

The six behaviours `input:question` lists, from the parked-row writer and its readers through to the gate ledger writer. Together they are the behaviour this handoff covers.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `seam`, `none-fits`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

Your answer becomes the build's one reuse-scout record, which the closing review uses to tell a reuse from a copy. `matches` therefore carries one seam line per behaviour, and `index` carries the house index sha.

### framing:no-stop

Complete when every behaviour in the population has been searched and has its seam line in `matches`, the house index sha is in `index`, and `evidence` supports the outcome. Keep on until then.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dSettledFork/prompts/2026-12-20-prompt-TOOL-dSettledFork-1-6-reuse-scout.md]
