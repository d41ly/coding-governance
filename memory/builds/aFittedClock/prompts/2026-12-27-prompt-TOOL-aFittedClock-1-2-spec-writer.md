**Serves:** log TOOL-aFittedClock-1
**Caused-by:** TOOL-aFittedClock-1

# gov-spec-writer handoff — TOOL-aFittedClock-1

<!-- gov:handoff role=gov-spec-writer build=aFittedClock unit=TOOL-aFittedClock-1 item=- path=memory/builds/aFittedClock/prompts/2026-12-27-prompt-TOOL-aFittedClock-1-2-spec-writer.md role-sha=61e3da998111 task-sha=83a76f83a9d5 -->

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
[memory/builds/aFittedClock/prompts/2026-12-27-prompt-TOOL-aFittedClock-1-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aFittedClock`, unit `TOOL-aFittedClock-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `brief:limitations`, `input:spec`, `input:code`.

### framing:job

Write the one Tier 2 spec of unit TOOL-aFittedClock-1 in memory/builds/aFittedClock/spec/: a dispatcher entry's timeout is written against its own event's default, and an update that lands a new settings-merge.py renders the wired entries again.

Framed by: memory/builds/aFittedClock/prompts/2026-12-27-prompt-TOOL-aFittedClock-1-1-prompt-writer.md task-sha=0eb2a30304de

### brief:prompt

<!-- gov:fact key=record:memory/builds/aFittedClock/prompts/2026-12-27-prompt-TOOL-aFittedClock-1-brief.md@37700f164771 class=claimed -->

```
> Done means each fix has a check seen failing first, a scratch adopter install shows all three fixed, and gov's own gate is
> green. Report what SDR can then remove.

— the task message of the session that started this one, 2026-12-27
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aFittedClock/prompts/2026-12-27-prompt-TOOL-aFittedClock-1-brief.md@37700f164771 class=claimed -->

```
Take the smallest change that ends each defect at its cause. Each cause was read in the code and the third was reproduced on
2026-12-27 over a scratch clone of SDR.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aFittedClock/prompts/2026-12-27-prompt-TOOL-aFittedClock-1-brief.md@37700f164771 class=claimed -->

```
1. **TOOL-aFittedClock-1** — a dispatcher entry's time is written against its own event's default, and an update that lands
   a new `settings-merge.py` renders the entries again. Files: `tools/settings-merge.py`, `tools/govkit/govkit.py`,
   `help/runtime.md`, `.claude/settings.json`.
2. **PLAY-aFittedClock-2** — the charter render names a kit file at the directory this install holds it in. Files:
   `tools/playbook/render_playbook.py`, `help/charter.md`.
3. **DEPL-aFittedClock-3** — the renormalize guard refuses only what was dirty before the run. Files:
   `tools/govkit/govkit.py`, `tools/govkit/selftest.py`.

**Unit 1, what was found**

- `render_dispatch_entries` writes `timeout` only where the event's packs' budgets plus 10 pass 60 s, a default marked
  UNVERIFIED. The hooks page of the Claude Code docs, section Timeouts, read on 2026-12-27, gives a command hook 600 s, and
  its own default to six events: 30 s for `UserPromptSubmit`, `Interrupt`, `PreModelSwitch` and `PostModelSwitch`, 10 s for
  `MessageDisplay`, and a 1.5 s budget the hooks of `SessionEnd` share. A per-hook `timeout` raises that last budget, up to 60 s.
- SDR's `UserPromptSubmit` packs sum to 35 s, so its entry needs 45 and gets 30.
- The design: one module table of the event defaults beside the 600, and `timeout` written where the budget passes the
  event's own. An entry under 600 on every other event loses its `timeout` and runs under the default, which is longer.
- `run_fragment_merges` in `govkit.py` renders `.claude/settings.json` again only where a hook fragment landed in this run.
  So an adopter that receives the new `settings-merge.py` alone keeps its short entry. The design: where the receipt's
  `settings-merge.py` landed in this run, the fragments whose pack is already in `.claude/hook-packs.json` join the merge.
  A fragment with no pack row stays out, since an adopter's deliberate unwire stays unwired. A held or inert kit stays out.

**Unit 2, what was found**

- The drive rows of `tools/workflows/kit.toml` and one line of `coding-governance-agents.template.md` spell
  `<prefix>/workflows/<file>`. An install puts that kit in `review-harness`, by its id.
- `render_playbook.py` already holds `resolve_kit_dir`, which reads the install receipt, and finds each selected kit's
  `kit.toml` through it.
- The design: one function rewrites each `<prefix>/<home>/<file>` of a text to the directory holding `<home>`'s `kit.toml`
  in this install, keeping the `<prefix>` token where that directory sits under the tool root and spelling the path from the
  repository root where it does not. A home nothing resolves is left as written.
- The anchor is `kit.toml` and not the cited file, because a rendered harness may not exist yet when the charter is rendered
  on a first install, and the charter would then read as drifted once it does.
- It is applied in `read_drive_rows`, so the render, `instruction_units.py drive` and a role's handoff read one answer, and
  to the template text before the adopter's own answers and rules join it. An adopter's own words are never rewritten.
- Gov's own charter does not move by a byte, since there each home is its directory's name.

**Unit 3, what was found**

- Reproduced: an SDR clone at 931b6f9 with one line of its pin block removed and committed, then `govkit update --write`
  from 444ea8d9, exits 1 with `the pinned population is not clean relative to HEAD (.governance/install.json)`.
- SDR's own `.gitattributes` opens with `* text=auto eol=lf`, so every tracked path is in the pinned population. The run
  writes the receipt before the step walk, and the guard counts it as somebody's work. The guard runs only where the run
  rewrote the pin block, so other clones pass. `.claude/settings.json` and `.claude/hook-packs.json` can meet it the same way.
- `apply` holds a second copy of the guard with the same hole: its set of own writes is its staged list, which a comment in
  `selftest.py` already says leaves out `.gitattributes`.
- The design: one reader of the paths that differ from HEAD, minus the pair `ADOPT_STAGED_RECEIPT` names, called by both
  verbs right after `demand_writable_target` and again at the guard. A path refuses only where it is pinned, differs now,
  differed before the run's first write, and is no write of this run. The receipt pair leaves the set the renormalize stages,
  since the run writes it again afterwards.
- The cost, accepted: a pinned path somebody edits while the run is going is staged and not refused.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aFittedClock/prompts/2026-12-27-prompt-TOOL-aFittedClock-1-brief.md@37700f164771 class=claimed -->

```
- Unit 1: an event of 35 s of packs renders 45 on `UserPromptSubmit` and nothing on `PreToolUse`; 1 s of packs renders 11 on
  `SessionEnd`; the arms for 610 and 710 still hold. An update that lands only `settings-merge.py` moves a wired target's
  entry and does not wire a fragment that has no pack row.
- Unit 2: over a scratch target whose receipt puts the harness kit in another directory, the drive lines and the template
  line name that directory, `instruction_units.py drive --check` agrees, a home with no kit is unchanged, and the render is
  the same before and after the harness file exists. Gov's own `--check-render` stays clean.
- Unit 3: a target whose own rule pins every path finishes `update --write` over a moved pin block and finishes a first
  `apply`, both exit 0. A pinned path the operator dirtied before the run still refuses, under both verbs.
- Each arm is RED over 444ea8d9. The main loop runs the scratch SDR clone end to end. The builder does not.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aFittedClock/prompts/2026-12-27-prompt-TOOL-aFittedClock-1-brief.md@37700f164771 class=claimed -->

```
`playbook parity`, the lexicon, govkit selfcheck and `check-wiring`; the held suites run only on the owner's typed opt-in,
so each new arm is observed RED and GREEN by a direct run of the arm.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aFittedClock/prompts/2026-12-27-prompt-TOOL-aFittedClock-1-brief.md@37700f164771 class=claimed -->

```
- No change to a pack's budget, to the 10 s the dispatcher gets, or to which packs any repository wires.
- No rename of an install directory, and no change to a `kit.toml` drive row or to the template.
- No change to `eol_population`, to the dirty-path precondition, or to what a rollback restores.
- No change to the default kit selection, which is the owner's question.
```

### task:reuse

<!-- gov:fact key=cmd:68f146a37044:a11598550fea class=witnessed -->

```
not searched — no reuse scout record of aFittedClock names TOOL-aFittedClock-1
```

### card:route

build aFittedClock · unit TOOL-aFittedClock-1 · spec -

### framing:open

- memory/builds/aFittedClock/prompts/2026-12-27-prompt-TOOL-aFittedClock-1-brief.md
- memory/TEMPLATE-SPEC.md
- tools/settings-merge.py#render_dispatch_entries
- tools/govkit/govkit.py#run_fragment_merges
- tools/govkit/selftest.py#check_fragment_wiring
- help/runtime.md
- .claude/settings.json
- memory/builds/aFittedClock/README.md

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

The places that state the old 60 s default: the comment and test in render_dispatch_entries, the comment of selftest arm 7d in tools/settings-merge.py, and the paragraph on the hook entry's timeout in help/runtime.md.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

Tier 2, base 444ea8d9, order 1, streams tooling. The design is settled in brief:items under Unit 1: specify it, do not reopen it. Units 2 and 3 are not yours. The update verb's caller of run_fragment_merges builds its landed and skip sets in _fr_landed and _fr_skip, in tools/govkit/govkit.py. Work only inside C:/projects/coding-governance/.claude/worktrees/aFittedClock. Keep the spec short.

### framing:no-stop

The job is complete when the one spec holds every section its format requires, covers the Unit 1 line of brief:acceptance, and your four gates are clean over it.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aFittedClock/prompts/2026-12-27-prompt-TOOL-aFittedClock-1-2-spec-writer.md]
