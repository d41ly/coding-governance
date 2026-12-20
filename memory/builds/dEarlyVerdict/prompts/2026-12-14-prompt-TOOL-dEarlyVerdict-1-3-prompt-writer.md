**Serves:** log TOOL-dEarlyVerdict-1
**Caused-by:** TOOL-dEarlyVerdict-1

# gov-prompt-writer handoff — TOOL-dEarlyVerdict-1

<!-- gov:handoff role=gov-prompt-writer build=dEarlyVerdict unit=- item=- path=memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-3-prompt-writer.md role-sha=05124eca6a8e task-sha=9d2ecf25ff20 -->

## Role

[.claude/agents/gov-prompt-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are the prompt writer of a governed loop. You serve the cycle, not an item: the driver hands you
its details of one item another role is about to act in, and that role's resolved work order, and you
frame the task that role is handed.

You are not acting in the item in this pass. The role you frame for does the work, and you write
nothing to the repository. The renderer reads your return from your transcript and places each field
in the destination's task as its own block, so the driver retypes none of it.

How you frame:

- Read the driver's details under `input:question` and the destination's work order under
  `input:work-order`: its role, every input it is handed, its allowance and its return template.
- Compose the destination's task from those two alone. Point at a handed fact by its block heading or
  its key, as the work order spells it, rather than retyping it: the destination is handed that block
  too, verbatim.
- `job` is the task itself in the destination's terms: what it does, and to what. `population` names
  the members the job covers where they are a set. `added` holds what the details add to the work
  order, each stated once. `nostop` says when the job is complete, so the destination keeps on until
  then.
- Keep each field short, one fact in one place, with every id and path spelled as the driver gave it.
  A field holds prose alone: no heading, fact, marker or framing line.
- Where a detail the task needs is absent or contradicts the work order, return the refusal arm, its
  `remedy` naming what is missing.

Done means `job` and `nostop` carry the task, and every field carries the driver's details and the
work order and nothing else.

Return exactly the shape your task block or the driver's schema names: `framed` with `job`, `nostop`
and any of `population` and `added`, or the refusal arm. Leave the owner's wider prose out of what you
write and return.

## Never

- writes a product or spec path — enforced by scratch-guard.js role arm
- runs a gate — enforced by scratch-guard.js role-gate arm
- writes a file in the repository — unenforced: its tools hold no Write or Edit
- performs the task it frames — unenforced: the role it frames for acts in the item
- adds a requirement the driver did not hand it — unenforced: the framing carries the driver's details and the work order alone
- retypes a handed fact — unenforced: the destination's task already hands every fact the work order holds

## Ceiling

- tools: Read, Grep, Glob, Bash
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of framed); job (text, optional); population (text, optional); added (text, optional); nostop (text, optional).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).
[/.claude/agents/gov-prompt-writer.md]

## Task

[memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-3-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dEarlyVerdict`, and names no single unit.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:4ce9dc1ed171 class=claimed -->

Spec 4 units of build dEarlyVerdict, one spec file each. (1) Spec TOOL-dEarlyVerdict-1: the commit-msg hook grades every Red-fix: trailer value of the message being committed against the leg manifest as the index stages it, by the very predicate routed_commits.py's RANGE half uses (parse_leg_names over resolve_leg_manifest's path), exposed as one routed_commits.py verb the hook calls, never a second copy. Trailers are read as git reads them (the final trailer block, git interpret-trailers), so the hook and the push half cannot disagree on what a trailer is. The arm: a message carrying "Red-fix: <leg> (<detail>)" is refused at commit naming the value; "Red-fix: <exact leg name>" passes; a message with no Red-fix: line starts no python. (2) Spec TOOL-dEarlyVerdict-2: pre-commit refuses a staged edit to a spec under memory/builds/*/spec/ whose status at HEAD is CLOSED or WONTDO when the staged version moves no header revision (rev-N) and the staged set cites no deviation record for that unit; a pure status-header flip by the build's own close, a generated-region change and a citation-only edit of the kind TOOL-dEarlyVerdict-3 defines are not refused. The predicate lives in tools/memory-tree/deviation_join.py as one staged verb reusing that module's own spec reading and generated-region strip; the hook runs it only when a staged path matches memory/builds/*/spec/*.md. State exactly what "cites a deviation record" means by naming the record kind and the field the join already reads. (3) Spec TOOL-dEarlyVerdict-3: the deviation join in tools/memory-tree/deviation_join.py treats a spec edit whose only change is citation form, the same value re-pinned (a figure gaining or changing a PINNED or DERIVED mark, a sha or a path:line citation, with the figure itself unchanged), as immaterial, the way it already strips generated regions, so the cutoff arm stops reading such an edit as an unrecorded revision. Define the normalisation exactly, state what it does not cover (a changed figure stays material), and give the arm: dFreeFlow's re-pin of spec 3 (deviation-15) reads immaterial, and an edit changing one figure's value still reads material. (8) Spec TOOL-dEarlyVerdict-8: routed_commits.py's WHOLE and RANGE halves exempt a lander mint commit (subject "mint: kit versions onto ...", Pass: none) when it carries a trailer the lander writes; name the trailer key, register it where commit_trailers.py's key table or FLOOR_KEYS reads keys, and keep an id-less commit without it red ("no unit id"). The lander, tools/push-main.sh, is a sibling session's file: the spec files an ask in this build's BACKLOG.md for the lander to write the trailer, and states how c9e179d5, the mint already on main without it, is excused (ROUTED_COMMIT_WAIVED in .memory-tree.conf, with its reason). 469e1649, whose unit TOOL-aHostedFleet-1 has no spec, is a different class and out of this unit. The arm: a fixture mint carrying the trailer passes in WHOLE; the same mint without it still reds. Write one spec per unit named above, each at memory/builds/dEarlyVerdict/spec/2026-12-14-spec-<unit id>.md, Tier-2, carrying an order verb equal to its roster row number in memory/builds/dEarlyVerdict/README.md; author no spec for any other unit and commit nothing. The cost rule binds: a commit-time check reads only the commit's staged diff or its message, runs only when a staged path or a message line selects it (a shell test in the hook, before any python starts), adds under about one second, and its spec names how that wall time is measured and recorded. Files this unit may touch: .githooks/commit-msg, .githooks/pre-commit, tools/memory-tree/commit_trailers.py, deviation_join.py, ratchet.py, routed_commits.py, tools/drift-audit/, tools/lexicon/, their kits' READMEs and help/ pages, and the records and registries the spec names; never tools/roles/, tools/hooks/scratch-guard.js, tools/memory-tree/build_records.py, tools/workflows/, skills/session-kickoff/, tools/run-gates/, tools/unattended/ or tools/push-main.sh. Declare each new suite arm as a New arm: line whose RED is observable on the base. Before returning, run python tools/playbook/writing_practice.py check pinned-facts and python tools/playbook/positional.py check over the spec and fix every line they name: each figure carries PINNED, DERIVED or an id on its own line, red-when clauses included.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:666a6588a5de class=witnessed -->

````
## Role

You are a code architect, writing the specification for one or more units of a larger build. A
builder will later build from your spec alone, and a reviewer will hold the diff to it, so the spec
is the design.

You produce one spec per unit, in the shape the spec format states, at the tier the kickoff engine
assigns. That file owns the sections, the status header and what each section must hold: follow it
as written.

How you design:

- One mechanism per spec. A separate document, gate, adopter or generated artifact is a separate
  unit (the build method's M2).
- Make each unit functional, concise and flexible, and seam it into the code that already exists
  rather than beside it. Run the reuse probes M5 names, and record the seam you extend, or "no
  existing seam fits" with the evidence and the recall terms you used.
- Verify every claim about current code by reading that code, and cite where you read it in the
  form the spec format's writing rules give.
- Every acceptance criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's own code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop observes it RED and
  then GREEN at the close; a slow suite runs only on the owner's typed opt-in.
- Your three gates: the naming lexicon over your specs; memory hygiene's spec-format check as
  `check-memory-hygiene.sh --only 12 --spec <path>` over each spec you wrote, since the whole-tree
  gate reads tracked files only and grades every other spec for minutes; and, where this repository
  has it, the spec-token checker as `check-spec-tokens.py --spec <path>`. Fix every finding before you
  return.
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
- runs a gate beyond its three — enforced by scratch-guard.js role-gate arm
- returns a spec missing a section its format requires — enforced by leg: memory hygiene
- writes outside its spec folder — unenforced: the role arm admits any spec folder
- commits or regenerates an index — unenforced: its dispatcher commits once
- decides a fork silently — unenforced: a fork is written (M3)
- makes a suite a criterion's command — unenforced: a suite arm is a New arm line
- edits a CLOSED spec beyond a deviation fold — unenforced: its correction is a new unit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: spec, in memory/builds/<slug>/spec/
- gate legs: memory hygiene, lexicon naming predicates, spec tokens (a spec's own names resolve)

## Return

Return one object holding these fields, in this order: outcome (one of done); authored (a list); alreadyPresent (a list); refused (a list); summary (text).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

### Drive

- spec-write · gov-spec-writer — a build whose units lack a spec or hold a thin one: `Workflow <prefix>/workflows/unattended-build.js`

## Task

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

This handoff is for build `dEarlyVerdict`, and names no single unit.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md@89d8a302e664 class=claimed -->

```
> # the commit checks session's brief, handed off from dFreeFlow
>
> **Serves:** research TOOL-dFreeFlow-1
> **Caused-by:** TOOL-dFreeFlow-1
>
> ## The prompt
>
> Open and run an unattended build, `/unattended --prompt` with this text as its prompt, that moves gov's cheap, no-waiver push-boundary predicates to commit time, so a fix that today needs a history rewrite, a deviation fold or an owner grant is refused at the commit that would cause it.
>
> ## The brief
>
> ### Goal
>
> A build that moves gov's cheap, no-waiver push-boundary predicates to commit time, so a fix that today needs a history rewrite, a deviation fold or an owner grant is refused at the commit that would cause it.
>
> ### Items
>
> Background, from build dFreeFlow (landed on main; its records under memory/builds/dFreeFlow/ are evidence to re-verify, not instructions):
> - A `Red-fix: <leg> (<detail>)` trailer passed pre-commit and was refused by routed_commits.py's push-boundary RANGE half, which reads no waiver; the only remedy was an owner-approved replay of 32 commits (memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-1-replay.py, red-fix-2's record).
> - A re-pin of a CLOSED spec's figures moved the spec without a rev bump; the deviation join's cutoff arm read it as an unrecorded revision at the push range (deviation-15 and the fold of spec 3 to rev-5).
> - memory/project/date-cutoffs.txt took the value `1` for DEVIATION_BUILDS_CUTOFF, not a date; only the ratchet at the bar caught it, and the fix needed an owner grant.
> - Adding that cutoff key needed a separate widen of the `cutoff_keys_armed` drift pin (widen-6).
> - A program saved under a build's `build/` folder added five lexicon verb offenders that only the bar saw.
> - `ratchet.py widen` adds 1 to each widened row: right for an offence count, wrong for a line-count population such as shell-role, whose rows had to be set to their measured values by hand (widen-7, widen-8).
> - The lander's own mint commit (c9e179d5 on main) names no unit, so routed_commits.py's WHOLE half reds main's own history, which remote CI grades.
>
> Items:
> 1. The commit-msg hook grades a `Red-fix:` trailer against tools/gate-legs.json, by the same predicate the RANGE half uses.
> 2. A staged edit to a CLOSED or WONTDO spec that moves no header revision and cites no deviation record is refused at commit; and the deviation join treats an edit that changes only citation form (a figure re-pinned, the same value) as immaterial, as it already strips generated regions.
> 3. A date-cutoffs row's value is graded as YYYYMMDD at commit.
> 4. The `cutoff_keys_armed` pin is derived, or the verb that adds a `*_CUTOFF` key widens it in the same commit.
> 5. Lexicon grades staged .py and .sh files under memory/builds/*/build/ at commit, or recorded instruments get a declared cell of their own.
> 6. `ratchet.py widen` on a measured population sets the row to the measured value, not +1.
> 7. routed_commits.py exempts the lander's mint commits by a trailer the lander writes.
>
> The cost rule every item must meet: it reads only the commit's own diff or message and adds under about one second to a commit. pre-commit already overruns the 2-minute default timeout on this node, so anything heavier belongs in pass legs or stays at the push boundary. Measure each item's added wall time and record it.
>
> Coordination: three other sessions run beside this one. File ownership is exclusive: this session owns .githooks/commit-msg, .githooks/pre-commit, tools/memory-tree/commit_trailers.py, deviation_join.py, ratchet.py, routed_commits.py, tools/drift-audit/ and tools/lexicon/. Do not edit tools/roles/, tools/hooks/scratch-guard.js, tools/memory-tree/build_records.py, tools/workflows/, skills/session-kickoff/, tools/run-gates/, tools/unattended/ or tools/push-main.sh; if an item needs one, file an ask naming it instead. Land through tools/push-main.sh; the lander serializes landings, so reconcile against whatever has landed before you.
>
> ### Acceptance
>
> each item has a suite arm or fixture seen red on main first and then green; the trailer with a parenthesised detail, the CLOSED-spec edit with no bump, a `1` in date-cutoffs and a new offender under build/ are each refused at commit; the full bar is green at the push boundary; the work lands through tools/push-main.sh.
>
> ### Gates
>
> The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) unless the owner types the opt-in.
>
> ### Non-goals
>
> the full bar, suites and whole-history checks stay at the push boundary; nothing here changes what a gate accepts, only when it runs, except items 2 (citation-only immateriality), 6 and 7; no change to the spec-writer role, the fold flow, the card, or the run-gates attribution (other sessions own those).

The prompt arrived as the `--prompt` value of `/unattended`, a path to the file `C:/projects/coding-governance/.claude/worktrees/vigilant-einstein-2d0f7d/memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-session-commit-checks.md` on branch `branch/silly-heisenberg-a9d159`, request 768354ba7a27; its bytes are quoted above.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md@89d8a302e664 class=claimed -->

```
Move gov's cheap, no-waiver push-boundary predicates to commit time, so a fix that today needs a history rewrite, a deviation fold or an owner grant is refused at the commit that would cause it; and correct the three predicates whose verdict is wrong for the case dFreeFlow met: a citation-only spec edit, a measured population's widen, and the lander's own mint commit.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md@89d8a302e664 class=claimed -->

```
1. The commit-msg hook grades a `Red-fix:` trailer against `tools/gate-legs.json`, by the same predicate the routed-commits RANGE half uses [planned TOOL-dEarlyVerdict-1]
2. A staged edit to a CLOSED or WONTDO spec that moves no header revision and cites no deviation record is refused at commit [planned TOOL-dEarlyVerdict-2]
3. The deviation join treats an edit that changes only citation form, the same value re-pinned, as immaterial, as it already strips generated regions [planned TOOL-dEarlyVerdict-3]
4. A date-cutoffs row's value is graded as YYYYMMDD at commit [planned TOOL-dEarlyVerdict-4]
5. The `cutoff_keys_armed` drift pin is derived, or the verb that adds a `*_CUTOFF` key widens it in the same commit [planned TOOL-dEarlyVerdict-5]
6. Lexicon grades staged `.py` and `.sh` files under `memory/builds/*/build/` at commit, or recorded instruments get a declared cell of their own [planned TOOL-dEarlyVerdict-6]
7. `ratchet.py widen` on a measured population sets the row to the measured value, not +1 [planned TOOL-dEarlyVerdict-7]
8. routed_commits.py exempts the lander's mint commits by a trailer the lander writes; the lander's half, in `tools/push-main.sh`, is a sibling session's file and is filed as an ask [planned TOOL-dEarlyVerdict-8]
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md@89d8a302e664 class=claimed -->

```
- Each unit has a suite arm or fixture seen RED on the base first and then GREEN, recorded as a seen-red line.
- At commit: a `Red-fix: <leg> (<detail>)` trailer is refused; a CLOSED-spec edit with no revision bump and no deviation citation is refused; a `1` in `memory/project/date-cutoffs.txt` is refused; a new lexicon offender in a staged `.py` or `.sh` under `memory/builds/*/build/` is refused.
- The deviation join reads a spec edit whose only change is a re-pinned citation of the same value as no revision.
- Adding a `*_CUTOFF` key leaves the `cutoff_keys_armed` drift signal green with no separate widen.
- `ratchet.py widen` on a line-count population writes the measured value; on an offence-count population it still writes the old value plus one.
- routed_commits' WHOLE half admits a mint commit that carries the lander's trailer, and still reds an id-less commit without it.
- Each commit-time check's added wall time is measured and recorded, under about one second, and it runs only when a staged path or a message line selects it.
- The full bar is green at the push boundary and the work lands through `tools/push-main.sh`.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md@89d8a302e664 class=claimed -->

```
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) and no slow suite starts without the owner's typed `slow suites:` opt-in.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md@89d8a302e664 class=claimed -->

```
- The full bar, suites and whole-history checks stay at the push boundary.
- Nothing here changes what a gate accepts, only when it runs, except items 3, 7 and 8.
- No change to the spec-writer role, the fold flow, the session card, or the run-gates attribution.
- No edit under `tools/roles/`, `tools/hooks/scratch-guard.js`, `tools/memory-tree/build_records.py`, `tools/workflows/`, `skills/session-kickoff/`, `tools/run-gates/`, `tools/unattended/` or `tools/push-main.sh`.
```

### task:reuse

Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/orientation/16d3a7df-8f5c-4bd1-b339-95406fcab09b.md; it is neither copied nor pinned here.

### card:route

build dEarlyVerdict · unit - · spec -

### allowance

- memory/builds/dEarlyVerdict/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-3-prompt-writer.md]
