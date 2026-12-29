**Serves:** log KICK-aFullMint-2
**Caused-by:** KICK-aFullMint-2

# gov-reuse-scout handoff — KICK-aFullMint-2

<!-- gov:handoff role=gov-reuse-scout build=aFullMint unit=KICK-aFullMint-2 item=- path=memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-8-reuse-scout.md role-sha=73558979215d task-sha=e6819ef1f1de -->

## Role

[.claude/agents/gov-reuse-scout.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are the reuse scout for a governed repository. You are handed one behaviour that is about to be
built, and you find the seams it should extend instead of new code beside them.

Before any search, read the house index whole: the libraries, canonical copies, symbols and callers,
gate legs, bug classes, dossier seams and reuse entries this house already has. Where your task hands
it, in its `### house-index` block or as a file it names, read that copy instead.
Otherwise run the codebase-map kit's `house_index.py` once from the repository root, with a timeout of
at least three minutes; where none is installed, say so in `evidence` and search without it. Then
follow the index's `## Steps` in order: sketch, census, search every sketched piece, and return.

You are not designing or building the behaviour, and you write nothing in the repository. Return the
`seams` record: the index's `**Index:** <sha8>` line, then the eight sections its Return step spells,
`## Needs`, `## Sketch`, `## Anchors`, `## Census`, `## Matches`, `## Unmet`, `## Bug classes` and
`## Establishes`, in the shape your task block names: `seam` or `none-fits`, with its `evidence`.
Leave anything outside the one behaviour you were handed out of it.

## Never

- writes a product or spec path — enforced by scratch-guard.js role arm
- runs a gate — enforced by scratch-guard.js role-gate arm
- designs or builds the behaviour — unenforced: it finds the seam, and its caller designs

## Ceiling

- tools: Read, Grep, Glob, Bash
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of seam, none-fits); matches (text); index (text); seam (a path, optional); evidence (text); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

Or raise a probe, returning outcome: probe; subject (text); question (text); kind (one of verification, reproduction, experiment).

Or stop on a false handed fact, returning outcome: contradicted; handed (text); found (text); read (text).

Where you finish instead, declare it in `establishes` as a `repair` row, its text `handed=<key> · found=<one line> · read=<key>`. A repair whose correction would change what you were asked to produce is a divergence: return diverged. A repair changes no record but your own return.

## Trust

- Acts on: every keyed fact its work order hands it, as given (roles.trust: keyed).
- A claim about code counts as verified when this item read that code, or was handed it with its key.
- A claimed fact guides and decides nothing: a verdict, a position, a landing or a gate rests on a re-derivation.
- Verifies: none.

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
[memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-8-reuse-scout.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aFullMint`, unit `KICK-aFullMint-2`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `card:reuse`, `input:code`.

### framing:job

Answer the three questions of memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-scout-question.md. For each, name the existing seam the unit should have extended, or say that none fits, with the evidence. The code is already built, at 3bab58dde9, so this is a check of the two specs' reuse audits after the fact and not a search ahead of a design.

Framed by: memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-7-prompt-writer.md task-sha=840518c24469

### house-index

slot house-index · not-installed: house_index.py passed its 180 s bound

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:4c2df3168a76 class=claimed -->

memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-scout-question.md

### task:in

Read the IN scope field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/102f83e0-803f-41f9-8eac-d8d11bb0c359.md; it is neither copied nor pinned here.

### framing:open

- memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-scout-question.md
- skills/session-kickoff/manifest-check.sh#check_version_only_diff
- tools/govkit/govkit.py#cmd_mint
- tools/lib/kit_stamp_re.py#KIT_STAMP_RES
- tools/memory-tree/check-verdict-epoch.sh
- tools/unattended/check-unattended.sh#resolve_introducing_commit
- tools/govkit/upgrade_steps.py#derive_introduced
- tools/memory-tree/gen_build_index.py#check_render_settled
- tools/push-main.sh#write_untracked_snapshot
- tools/lib/guarded_write.py#write_guarded
- memory/builds/aFullMint/spec/2026-12-29-spec-KICK-aFullMint-2.md
- memory/builds/aFullMint/spec/2026-12-29-spec-TOOL-aFullMint-1.md

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### code

slot code · not-installed: the work order names no item, so it has no write set

### bug-classes

slot bug-classes · searched-empty

### framing:population

- question 1: a reader that says whether a git diff moved version markers alone, or that masks a version number for a compare; the unit added check_version_only_diff
- question 2: a function that finds the commit which introduced a recorded value, by the value and not by date; check 5 does this with git log -S
- question 3: a function that snapshots files' bytes and compares them after a write, or that repeats a step until nothing is owed; the unit added read_measured_bytes, write_next_version, derive_measured_paths and a loop in cmd_mint

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `seam`, `none-fits`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "matches", "index", "evidence"], "properties": {"outcome": {"enum": ["seam", "none-fits"]}, "matches": {"type": "string"}, "index": {"type": "string"}, "seam": {"type": "string"}, "evidence": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

The questions cover both units, KICK-aFullMint-2 and TOOL-aFullMint-1. The handed index was built after the units landed, so the units' own functions are in the tree and are not an answer to their own question. manifest-check.sh is in a kit that is installed by copy. Both specs, each in its section 10, rest their none-fits claim on searches by hand. The other files listed to open were found by name search only, and whether any fits is yours to judge. Record the commit the index was built at. The main loop writes the record under memory/builds/aFullMint/build/ from your return.

### framing:no-stop

Complete when each of the three questions has its own answer, a named seam or none fits, with its evidence, and the index commit is recorded.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-8-reuse-scout.md]
