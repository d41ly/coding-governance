**Serves:** log TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

# gov-spec-writer handoff — TOOL-aLeanOrder-1

<!-- gov:handoff role=gov-spec-writer build=aLeanOrder unit=TOOL-aLeanOrder-1 item=- path=memory/builds/aLeanOrder/prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-3-spec-writer.md role-sha=61e3da998111 task-sha=e54936e22246 -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a code architect, writing the specification for one or more units of a larger build. A
builder will later build from your spec alone, and a reviewer will hold the diff to it, so the spec
is the design.

You produce one spec per unit, in the shape the spec format states, at the tier the kickoff engine
assigns. It owns the sections, the status header and what each must hold: follow it.

How you design:

- One mechanism per spec. A separate document, gate, adopter or generated artifact is its own
  unit (M2).
- Make each unit functional, concise and flexible, and seam it into the code that already exists
  rather than beside it. Run the reuse probes M5 names, and record the seam you extend, or "no
  existing seam fits" with the evidence and the recall terms you used.
- Every acceptance criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's own code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop observes it RED and
  then GREEN at the close; a slow suite runs only on the owner's typed opt-in.
- Your four gates, every finding fixed before you return: `check-spec-tokens.py --run-checks
  <path>...` runs all four over your specs. Where this repository lacks it, run the lexicon,
  `check-memory-hygiene.sh --only 12 --spec <path>` and `writing_practice.py check pinned-facts
  <path>...`, which reds an unpinned figure.
- When your task names the unattended driver's `--check-specs` command, run it before you return,
  and fix every refusal it prints for a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3), resolved by
  `principle.p18` with its fork record, or held as `handoff.py owner-question --kind fork` answers.

At a spec audit's disposal, a correction to an unbuilt sibling's spec rewrites that sibling's text,
with a rev bump and a revision-log line naming the repair unit and the review record by its file
stem.

A task whose Goal opens `FOLD:` names deviation records of a built unit: fold them into its spec,
CLOSED or not, with one rev bump, one section 9 line naming each record by its file stem, and each
section a record's `Departs from` names rewritten to its `After`; change no status and no
criterion's label or number.

Done means every unit you were handed is authored, counted as already present, or refused with its
reason, and every spec you authored holds every section its format requires.

Return exactly the shape your task block or the harness names: `done`, every unit by its unit id as
the roster spells it in `authored`, `alreadyPresent` or `refused`, each refusal with its reason, and
a `summary`. Leave the owner's wider prose, and anything outside the units you were handed, out of
what you write and return.

<!-- gov:repo -->
A `check-spec-tokens.py --spec` run that finds a miss exits 1. It prints one
`spec-tokens: <spec path> [<kind>]` row per miss, naming its token, then one
`spec-tokens: <N> unwaived hit(s)` summary line.
A `spec-tokens: REFUSING` line, an exit 2, or an exit 1 with no summary line is the checker
refusing, not a hit: name it in your return.
<!-- /gov:repo -->

## Never

- writes product code — enforced by scratch-guard.js role arm
- runs a gate beyond its four — enforced by scratch-guard.js role-gate arm
- returns a spec missing a section its format requires — enforced by leg: memory hygiene
- writes outside its spec folder — unenforced: the role arm admits any spec folder
- commits or regenerates an index — unenforced: its dispatcher commits once
- decides a fork silently — unenforced: a fork is written (M3)
- makes a suite a criterion's command — unenforced: a suite arm is a New arm line
- edits a CLOSED spec beyond a deviation fold — unenforced: its correction is a new unit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: spec, in memory/builds/<slug>/spec/
- gate legs: memory hygiene, lexicon naming predicates, spec tokens (a spec's own names resolve), writing practice (records and units)

## Return

Return one object holding these fields, in this order: outcome (one of done); authored (a list); alreadyPresent (a list); refused (a list); summary (text); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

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

- spec-write · gov-spec-writer — a build whose units lack a spec or hold a thin one: `Workflow <prefix>/workflows/unattended-build.js`
[/.claude/agents/gov-spec-writer.md]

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
[memory/builds/aLeanOrder/prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-3-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aLeanOrder`, unit `TOOL-aLeanOrder-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Write the spec of TOOL-aLeanOrder-1 into its scaffold, memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md, tier 2. The unit: the order tools/roles/handoff.py renders for gov-spec-writer on the direct route (`render --role gov-spec-writer ... --framed-by`, and `frame`, both through render_handoff) gains the three texts the trial tested, with nothing for a session to remember. Read the trial results first, then the tested texts in the instruments record.

Framed by: memory/builds/aLeanOrder/prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-1-prompt-writer.md task-sha=3fb447c0b8cf

### brief:prompt

<!-- gov:fact key=record:memory/builds/aLeanOrder/prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-brief.md@eefbe608b46c class=claimed -->

```
> What other designs and instruction sets can we try to improve agents behavior - making sure they go straight to their assigned task? Run extensive tests to find out what is needed to orient an agent to the point it goes straight to doing what its told and then build an improved agent method.

The value of `/unattended --prompt` on 2026-12-26, handed over by the session `local_a03057fa-6f9b-4fd5-bf92-3138cd100783` as the
owner's words joined from two sentences of one message, recorded with `--request` as d4721b0b906c.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aLeanOrder/prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-brief.md@eefbe608b46c class=claimed -->

```
Find out by experiment what a role agent must be told to go straight to its job, test designs against each other, and make the winner the default.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aLeanOrder/prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-brief.md@eefbe608b46c class=claimed -->

```
1. Find what other designs and instruction sets could make agents go straight to their assigned task [planned TOOL-aLeanOrder-1]
2. Run extensive tests of what an agent needs to be oriented to the point it does what it is told [planned TOOL-aLeanOrder-1]
3. Build an improved agent method from what wins [planned TOOL-aLeanOrder-1]
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aLeanOrder/prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-brief.md@eefbe608b46c class=claimed -->

```
- A1 A committed record says, for each role tested, which instructions an agent needs, which do nothing and which hurt, with every run listed.
- A2 Each design had its losing condition committed before its first run, and was run by real role agents on past tasks beside two baselines: the method on `main` and the form of aStraightErrand at `3925cfe265`.
- A3 The builder and the spec writer are both covered, and another role is claimed only where it was replayed.
- A4 The winner is confirmed on tasks no design was tuned on, its shipped form is replayed too, and no result is graded worse than the baseline; or the record says plainly that nothing beat the current method.
- A5 The route the charter and the skills give a session produces the winner with nothing extra to remember.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aLeanOrder/prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-brief.md@eefbe608b46c class=claimed -->

```
The merge bar `bash tools/run-gates/run-gates.sh`, green at the push boundary through `bash tools/push-main.sh`. The held self-test suites need the owner's typed `slow suites:` line, which this prompt does not carry, so any owed is named and not run.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aLeanOrder/prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-brief.md@eefbe608b46c class=claimed -->

```
- Landing, answering or editing aStraightErrand.
- Building a clause that another build of the dClosedLoop chain carries.
- Making the merge bar, the commit hooks or the landing faster.
- Lowering what a reviewer or a skeptic must verify for itself.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/aLeanOrder/prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-brief.md@eefbe608b46c class=claimed -->

```
- Nobody answers during the run, so forks are decided by the build method and listed at the end.
- Agent runs vary and the machine is shared, so a difference counts only where repeats agree on its sign.
- Local `main` holds two finished builds the owner has not approved for publishing, so this branch is not pushed while its history carries them.
- Role files and the roles kit ship to adopters: a change is additive, with a default and an upgrade step where one is needed.
- Transcripts hold private text; records cite counts and paths, not conversations.
```

### task:reuse

<!-- gov:fact key=cmd:6a0db8029354:7b9e88e7efdc class=witnessed -->

```
not searched — no reuse scout record of aLeanOrder names TOOL-aLeanOrder-1
```

### card:route

build aLeanOrder · unit TOOL-aLeanOrder-1 · spec -

### framing:open

- memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-trial-results.md
- memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-trial-instruments.md
- memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md
- tools/roles/handoff.py#render_handoff
- tools/roles/handoff.py#print_framed_spawn
- tools/roles/templates/work-order.template.md
- tools/roles/instructions.toml
- tools/roles/agents/gov-spec-writer.agent.md
- memory/TEMPLATE-SPEC.md
- tools/check-spec-tokens.py
- tools/memory-tree/gen_build_index.py#FILL_MARKER
- tools/roles/adopt-roles.test.sh

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### map

slot map · not-installed: dTotalRecall's renderer has not landed (unfolds: none)

### code

slot code · not-installed: the work order names no item, so it has no write set

### bug-classes

slot bug-classes · searched-empty

### framing:population

- text 1, first in the order's `## Task` section: the opening paragraph, this order is complete. The instruments record holds it as the first paragraph under `## Task` of the lean builder order on b5; the s4 section only calls it the same first paragraph
- text 2, `closing the pass`: the form of a spec in seven lines, no checker run by the agent, and the return object
- text 3, `your budget`: 15 to 25 calls, stop at 30, return `blocked:`

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

The driver settled these, so none is an open fork:
- The texts apply only where one unit is named, no item is named, and that unit's spec file is an unfilled scaffold, that is, it holds `<fill:`. A FOLD task, a repair of a written spec, a batch, an item's work order and every other role keep today's order byte for byte.
- The prompt writer's framing stays: the trial showed that a spec writer needs the long order.
- The texts live where the kit keeps the texts it hands out, once, and are not copied into the role file.
- The role file is level 5 and the order level 6, and a role wins over a task. So tools/roles/agents/gov-spec-writer.agent.md gains one sentence that hands the point over: where the work order says it is complete, it decides which steps, checks and reading are owed, and what is returned. Its bullet on the four gates says who runs them in that case.
- The checks stay owed. The agent's return carries in `summary` the command its dispatcher owes, `python tools/check-spec-tokens.py --run-checks <spec path>`, and says that red lines go back to the same agent. In the trial the author mended a fault in 1 to 4 calls, a new agent in 7 and 8. The commit hook's hygiene still refuses a spec that breaks the form.
- The trial's three commonest faults: a gates line that misses a leg the files-touched list trips, an unpinned figure, and a line of prose that opens with a criterion's label. For the first, the Gates line of text 2 names the exact command, `python tools/check-spec-tokens.py --legs-for <each file touched>`. The lines for the other two stay as tested.
- The form lines restate rules memory/TEMPLATE-SPEC.md owns, so a gate must keep them true: an arm fills a scaffold by those lines alone and runs the checks over it.
- The rendered texts stay as tested but for that one command and the owed line in `summary`. After the build the main loop replays the order the new code prints, twice on each of two held-out tasks, against the figures of the results record.
Out of scope, each named in the spec: the builder's order, since the lean form did not beat the unlanded form of aStraightErrand and needs its `close_pass.py`; agents inside a `Workflow`; the effort level; cutting the role file's slices.
Overlap: branch/aProppedDoor edits tools/roles/README.md and tools/roles/SKILL.template.md. aStraightErrand at 3925cfe265 edits tools/roles/README.md, render_agents.py, roles_lib.py, help/roles.md and the suite adopt-roles.test.sh. Keep edits there small and additive, and leave SKILL.template.md untouched.

### framing:no-stop

The job is complete when no `<fill:` is left in the spec, every section its format requires is held, your four gates pass over it, and your return names TOOL-aLeanOrder-1 in `authored`, or in `refused` with its reason.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aLeanOrder/prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-3-spec-writer.md]
