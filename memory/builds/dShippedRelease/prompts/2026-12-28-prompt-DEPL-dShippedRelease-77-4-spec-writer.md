**Serves:** log DEPL-dShippedRelease-77
**Caused-by:** DEPL-dShippedRelease-77

# gov-spec-writer handoff — DEPL-dShippedRelease-77

<!-- gov:handoff role=gov-spec-writer build=dShippedRelease unit=DEPL-dShippedRelease-77 item=- path=memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-4-spec-writer.md role-sha=61e3da998111 task-sha=7958616bb5ec -->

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
[memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-4-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dShippedRelease`, unit `DEPL-dShippedRelease-77`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise the spec of DEPL-dShippedRelease-77 in place so it states the repair against the engine at HEAD, answering the seven items of brief:items. One rev bump, one section 9 line, that spec file alone.

Framed by: memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-3-prompt-writer.md task-sha=2ca04e1608fb

### brief:prompt

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-reground-brief.md@74c12ce0a0bf class=claimed stale=unchecked -->

```
> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The spec of `DEPL-dShippedRelease-77` was written before its engine existed. The engine landed on the run's branch at `ff600bc211`, and the spec's section 10 still says that no engine code has landed.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-reground-brief.md@74c12ce0a0bf class=claimed stale=unchecked -->

```
Revise the spec of `DEPL-dShippedRelease-77` in place, as one rev bump with one revision-log line, so that it states the repair against the engine as it stands at HEAD and a builder reads one design in it.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-reground-brief.md@74c12ce0a0bf class=claimed stale=unchecked -->

```
Read first, whole: `tools/integrations/engines/compose_systemd.py`, `tools/integrations/engines/compose-systemd-host.sh`, `help/release.md` from its engine heading, the spec of `DEPL-dShippedRelease-6` at its last rev, and items S27, S28, S33, S34 and S58 of `DEPL-dShippedRelease-106`'s section 2.

1. The key. S2 names `release.env.<environment>.service`. The seven rows that landed are `release.engine.compose-systemd.<environment>.<field>`, and `DEPL-dShippedRelease-106` S33 rules the same for this one. State it so everywhere.
2. The read. `DEPL-dShippedRelease-106` S27, S28 and S58 correct this unit's `read-current` after the fact: the override or env file wins where it exists, `none` needs a positive empty answer from a daemon that answered, and any other failure is exit 4. Building the wrong read first and correcting it later is waste, so state the corrected read here, name those three items as the source, and leave their ids to `DEPL-dShippedRelease-106`, whose spec you do not edit.
3. The hole no spec names. `run_compose_swap` learns the project's directory, its compose files and its env files from the labels of the RUNNING containers. A first deployment has no container, so AC1's `promote --expect none` has nothing to start from. The ruling, made by the run's driver: one more value, `release.engine.compose-systemd.<environment>.project-dir`, the directory on the host that holds the compose file, read only where the project has no container. Empty there, the swap refuses, exit 2, naming the key, before it writes anything. It owes the same rows, preset names, grant and help as `service`. A systemd unit needs no such value, since its unit file is on the host already. Record the ruling in section 8 as a resolved fork, with the alternative rejected: asking the operator to run `docker compose create` by hand, which fails while `GOV_IMAGE` is unset.
4. `read-back` stays strict. `cmd_read_back` calls the same `read_live_digest` as `cmd_read_current`. Once `read-current` answers the CONFIGURED digest of a failed unit, a `read-back` over the same read would verify an environment that is down. Give `read-back` its own rule, that the unit or every container of the service is running, a scope item, and a criterion with its failing case.
5. `already there` in S4 has the same shape for compose: a project whose containers have exited, with the target configured, runs its swap again.
6. Section 4's Files touched, Evidence and exit table, section 5, section 7's leg line and arm, and section 10 read as the tree stands. The exit of a failed restart stays 2 here: `DEPL-dShippedRelease-105` moves it.
7. Leave the `**Derived:**` line and the generated records block byte-identical. Every criterion that changes keeps its id, and a new one takes the next free id.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-reground-brief.md@74c12ce0a0bf class=claimed stale=unchecked -->

```
- `python tools/check-spec-tokens.py --spec` and `--run-checks` over this one spec exit 0.
- No sentence of the spec contradicts the engine at HEAD, and each item above is answered in it or refused by name in the return.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-reground-brief.md@74c12ce0a0bf class=claimed stale=unchecked -->

```
The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-reground-brief.md@74c12ce0a0bf class=claimed stale=unchecked -->

```
No other spec, no code, no index render, no commit.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-reground-brief.md@74c12ce0a0bf class=claimed stale=unchecked -->

```
- Write a Python edit to a scratch file and run the file. Never `git stash`.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-77.md@405ef9555d00 class=claimed -->

```
Handed by reference, not copied: read memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-77.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:172dec459e61:bccb39297d4c class=witnessed -->

```
not searched — no reuse scout record of dShippedRelease names DEPL-dShippedRelease-77

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/4350e87b-48b5-4861-b9cb-297ad5440f0a.md; it is neither copied nor pinned here.
```

### card:route

build dShippedRelease · unit DEPL-dShippedRelease-77 · spec memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-77.md

### framing:open

- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-77.md
- tools/integrations/engines/compose-systemd-host.sh
- tools/integrations/engines/compose_systemd.py
- help/release.md
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-6.md
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-106.md
- memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-105.md
- tools/policy/catalogue.toml
- tools/policy/presets.toml
- tools/integrations/kit.toml
- memory/project/unnamed-keys.txt
- tools/gate-legs.json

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

The seven numbered items of brief:items: the key, the read, project-dir, read-back, already there for compose, the sections that read as the tree stands, and the lines left byte-identical.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

The driver's details add nothing to the brief. Seen at HEAD while framing, for you to confirm:
- With project-dir beside service the engine reads nine values, while S33 and AC16 of DEPL-dShippedRelease-106 count eight. That spec is not yours to edit, so name the mismatch in your return.
- F3 of DEPL-dShippedRelease-106 grants the service row alone; brief item 3 says project-dir owes a grant too.
- The landed fixture case unreadable expects exit 4 from read-current for a project with no container and for exited containers, which the corrected read changes.
- help/release.md tells the operator to start the project once by hand before its first release, and says no state is read as an empty environment.
- tools/integrations/kit.toml lists the seven landed keys by name, and the spec's Files touched does not name that file.

### framing:no-stop

Complete when each of the seven items is answered in the spec or refused by name in your return, no sentence of the spec contradicts the engine at HEAD, and both check-spec-tokens.py calls under brief:acceptance exit 0.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dShippedRelease/prompts/2026-12-28-prompt-DEPL-dShippedRelease-77-4-spec-writer.md]
