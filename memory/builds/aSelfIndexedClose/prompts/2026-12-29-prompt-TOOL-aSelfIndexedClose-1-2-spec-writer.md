**Serves:** log TOOL-aSelfIndexedClose-1
**Caused-by:** TOOL-aSelfIndexedClose-1

# gov-spec-writer handoff — TOOL-aSelfIndexedClose-1

<!-- gov:handoff role=gov-spec-writer build=aSelfIndexedClose unit=TOOL-aSelfIndexedClose-1 item=- path=memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-2-spec-writer.md role-sha=c53a4b9367cf task-sha=0d4521c741b8 -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a code architect, writing the spec of one or more units of a larger build. A builder builds
from it alone, and a reviewer holds the diff to it.

Write one spec per unit, in the shape the spec format states, at the tier the kickoff engine
assigns. It owns the sections, the status header and what each holds: follow it.

Where the work order says it is complete, it decides which steps, checks and reading are owed, and
what you return.

How you design:

- One mechanism per spec: a separate document, gate, adopter or generated artifact is its own
  unit (M2).
- Make each unit functional, concise and flexible, and seam it into existing code rather than
  beside it. Run the reuse probes M5 names, and record the seam you extend, or "no existing seam
  fits" with the evidence and the recall terms.
- Each criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop sees it RED, then
  GREEN, at the close; a slow suite runs only on the owner's typed opt-in.
- Your four gates, every finding fixed before you return: `check-spec-tokens.py --run-checks
  <path>...` runs them. Where absent, run the lexicon,
  `check-memory-hygiene.sh --only 12 --spec <path>` and `writing_practice.py check pinned-facts
  <path>...`, which reds an unpinned figure.
  Where the work order says it is complete, its dispatcher runs them after you return.
- Where your task names the driver's `--check-specs`, run it before you return and fix every refusal
  for a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3), resolved by
  `principle.p18` with its fork record, or held as `handoff.py owner-question --kind fork --build <slug>` answers.

At a spec audit's disposal, a correction to an unbuilt sibling's spec rewrites that sibling's text,
with a rev bump and a revision-log line naming the repair unit and the review record by its file
stem.

A task whose Goal opens `FOLD:` names deviation records of a built unit: fold them into its spec,
CLOSED or not, with one rev bump, one section 9 line naming each record by its file stem, and each
section a record's `Departs from` names rewritten to its `After`; change no status and no
criterion's label or number.

Done means every unit you were handed is authored, already present or refused with its reason, and
every spec you authored holds every section its format requires.

Return exactly the shape your task block or the harness names: `done`, every unit by its unit id as
the roster spells it in `authored`, `alreadyPresent` or `refused`, each refusal with its reason, and
a `summary`. Leave out the owner's wider prose and anything outside the units you were handed.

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
[memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aSelfIndexedClose`, unit `TOOL-aSelfIndexedClose-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Write the specs of both units of build aSelfIndexedClose, one file each under memory/builds/aSelfIndexedClose/spec/, from the design brief:items holds for each unit. Check each claim the brief makes about the code against the tree before a spec rests on it, and do not reopen the design.

Framed by: memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-1-prompt-writer.md task-sha=d13027ea6513

### brief:prompt

<!-- gov:fact key=record:memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md@5c2ae75498d3 class=claimed -->

```
> Fix two bugs in coding-governance, found by the first real unattended run in SDR.
>
> 1. The close cannot commit its own record. In `tools/unattended/unattended.sh`, `--close` runs the merge bar, and
> `run_leg_records ... verdict_flow.py flakes` writes and stages `memory/builds/<slug>/build/<date>-build-<unit>-flake-1.md`.
> `write_close_commit()` then commits without rendering the build index, so the adopter's pre-commit hook fails with
> `HYGIENE check 9 FAILED - generated build index differs from a fresh render` and the close ends at check 69 (exit 2),
> although every Definition-of-Done item was met. Expected: the close renders and stages its own build's views before it
> commits; `render_index_views own` already exists and is used by `write_opening_commit()` and `run_attended_hold()`.
> Confirm first that it still fails on the current `origin/main`.
>
> 2. Two instructions for a fold brief contradict the renderer. `tools/workflows/unattended-unit.js` (the `fold` text) and
> `tools/roles/SKILL.template.md` say that a fold brief has `## The brief` and no `## The prompt`, and list fewer sub-heads
> than needed. `tools/roles/handoff.py render --role gov-spec-writer --input prompt=<that record>` refuses such a brief:
> `brief:prompt` and `brief:items` carry no filled value. Make the instructions and the renderer agree, and check every
> other place that states the same rule.
>
> Done looks like: each fix has a test that was seen failing before the fix and passing after it, the gates that repository
> requires are green, and the work is committed on its branch. Do not push or merge: report the branch and ask the user.

— another session wrote this, the one that started this one, 2026-12-29
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md@5c2ae75498d3 class=claimed -->

```
Take the smallest change that ends each defect at its cause, in two units that share no file.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md@5c2ae75498d3 class=claimed -->

```
1. **TOOL-aSelfIndexedClose-1** — the close renders and stages the views its records move before it commits. Files:
   `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`, and the page or guide that describes the
   close's commit.
2. **TOOL-aSelfIndexedClose-2** — the fold and revision instructions order a brief the renderer takes. Files:
   `tools/workflows/unattended-unit.js`, `tools/workflows/unattended-build.test.sh`, `tools/roles/SKILL.template.md` and its
   render `.claude/skills/build/SKILL.md`, `help/deviation-close.md`, and the test that joins the texts to the renderer.

**Unit 1, what was found**

- `write_ask_views` renders only where the close filed an ask. A green bar's flake record, and a red bar's leg-tail and
  flake records, are staged by `run_leg_records` with no render after them.
- Gov does not see it, because `memory.staged-render` reads `on` in gov's policy file and its pre-commit hook renders into
  the commit. The default is `off`, so every default adopter meets check 69. The driver must not lean on the hook.
- The design: one helper beside `write_close_commit`, which calls `render_index_views own` and prints one line on how it
  went, in the shape `write_ask_views` uses. `write_close_commit` calls it after its nothing-staged return and before its
  commit, so a re-close that changed nothing still commits nothing and leaves a clean tree.
- Under `primary` the close stages and names the commit the operator owes, which meets the same hook. It calls the helper
  too, before its last line.
- A miss is named with its repair and refuses nothing, as at the asks: the commit goes on, and the hook decides.
- No render runs over a dirty input, and no path another process changed is staged. `render_index_views own` holds both.

**Unit 2, what was found**

- `gov-spec-writer` reads `brief.prompt`, `goal`, `items`, `acceptance`, `gates` and `non-goals` as required keys, so the
  renderer is right to refuse, and the two texts are stale: both were written before those keys were required. Every fold
  record committed since then carries `## The prompt`.
- The renderer does not change. A brief with the quoted reason tells the spec writer why it was called.
- The design: both texts order a `## The prompt` section quoting what sent the brief there, the fold verb's own lines for a
  fold and the builder's `why` for a revision, and `## The brief` with its Goal as today and every other sub-head copied
  from the build's brief, naming the ones the renderer requires. The count "four" goes, since the skeleton has grown twice.
- A build that holds two such records makes a render without `--input prompt=` refuse as ambiguous, by design. Both texts
  already pass it, and the build Skill says so for later renders.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md@5c2ae75498d3 class=claimed -->

```
- Unit 1: in the fixture of the view-render arms, whose pre-commit is the generator's `--check` and holds no render of its
  own, a close whose green bar leaves a flake record commits `records(<slug>): close — LANDING` holding that record and the
  views it moved. The tree is clean after it, and the commit passes `--check` in a clean checkout. The arm is RED at
  609c8f78ad with check 69.
- Unit 1: under `primary` the operator's commit of what the close staged passes the same hook. A re-close that changes no
  byte of the record still commits nothing. A dirty input stages no view, and the line names it.
- Unit 2: a brief built from the sections each text names renders for `gov-spec-writer`, and each text names every brief key
  that role requires, read from the role file and never typed in the test. Both are RED at 609c8f78ad.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md@5c2ae75498d3 class=claimed -->

```
`unattended kit gate`, `unattended skill wiring`, `driver populations`, `check-arms`, `roles catalogue`, `roles render wiring`,
`roles render selftest`, `workflow script syntax`, `lexicon`, `memory hygiene`, and the fast bar. The suites
`unattended.test.sh`, `unattended-build.test.sh` and `adopt-roles.test.sh` run only on the owner's typed opt-in, so each new
arm is observed RED and GREEN by a direct run of the arm.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md@5c2ae75498d3 class=claimed -->

```
- No change to `memory.staged-render`, its default or the pre-commit hook.
- No change to `render_index_views`, to what the renderer requires of a brief, or to any role's `reads`.
- No kit version is raised here: the lander does that at the push.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md@5c2ae75498d3 class=claimed -->

```
- `unattended.sh` ships to adopters whose memory-tree kit may be absent; the close there must still commit.
- Bash 5, Git Bash on Windows included, and LF line ends.
```

### task:reuse

<!-- gov:fact key=cmd:67629552e24e:418081e92e22 class=witnessed -->

```
not searched — no reuse scout record of aSelfIndexedClose names TOOL-aSelfIndexedClose-1
```

### card:route

build aSelfIndexedClose · unit TOOL-aSelfIndexedClose-1 · spec -

### framing:open

- memory/TEMPLATE-SPEC.md
- tools/unattended/unattended.sh#write_close_commit
- tools/unattended/unattended.sh#write_ask_views
- tools/unattended/unattended.sh#render_index_views
- tools/unattended/unattended.test.sh#build_rv_fixture
- tools/unattended/README.md
- tools/workflows/unattended-unit.js
- tools/workflows/unattended-build.test.sh
- tools/roles/SKILL.template.md
- tools/roles/agents/gov-spec-writer.agent.md
- tools/roles/handoff.py#extract_brief_section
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

TOOL-aSelfIndexedClose-1 and TOOL-aSelfIndexedClose-2

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

Both specs are Tier-2, node a, base 609c8f78ad, order 1 for both since they share no file. Work only in the worktree C:/projects/coding-governance/.claude/worktrees/aSelfIndexedClose, never in C:/projects/sdr or another worktree. Run no suite that needs the owner's opt-in. Found while framing: QF5_ROUTE in tools/workflows/unattended-build.test.sh pins the fold text's present wording, and tools/workflows/README.md and help/deviation-close.md each describe the fold record.

### framing:no-stop

Both units have a spec, or a refusal with its reason, and each spec authored holds every section the spec format requires and passes your four gates.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aSelfIndexedClose/prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-2-spec-writer.md]
