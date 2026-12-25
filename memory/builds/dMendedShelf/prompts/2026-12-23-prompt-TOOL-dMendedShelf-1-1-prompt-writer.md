**Serves:** log TOOL-dMendedShelf-1
**Caused-by:** TOOL-dMendedShelf-1

# gov-prompt-writer handoff — TOOL-dMendedShelf-1

<!-- gov:handoff role=gov-prompt-writer build=dMendedShelf unit=TOOL-dMendedShelf-1 item=- path=memory/builds/dMendedShelf/prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-1-prompt-writer.md role-sha=05124eca6a8e task-sha=1e5d8761a879 -->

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

[memory/builds/dMendedShelf/prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dMendedShelf`, unit `TOOL-dMendedShelf-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:f8462da34573 class=claimed -->

Revise unit TOOL-dMendedShelf-1's spec from its revision record: restate AC4, S5 and section 5's security line as the record's Items say, and record in section 3 that TOOL-dBoundRoles-94 closes with a stated deviation. Change nothing else.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:b7acc7b2c31e class=witnessed -->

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
- Your four gates, every finding fixed before you return: the lexicon; memory hygiene as
  `check-memory-hygiene.sh --only 12 --spec <path>`, the whole gate reading tracked files only;
  `check-spec-tokens.py --spec <path>` where this repository has it; and the writing-practice leg,
  whose pinned-facts arm reds an unpinned figure in a spec you fold.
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

This handoff is for build `dMendedShelf`, unit `TOOL-dMendedShelf-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dMendedShelf/prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-revision.md@589c391846bf class=claimed -->

```
> Background (from the session that started this one):
> A status review on 2026-12-23 (node d, worktree nostalgic-wing-da7063, BASE e0f261ed = origin/main) triaged the 134 open BLOCKER and HIGH asks of `coding-governance`: 45 were stale, closed by the reviewing session, and 89 were applicable, split into six builds by kit area, each in its own session as the owner asked. Each session runs `/session-kickoff` and follows `AGENTS.md`. The held asks come from remote-ci.yml's daily scheduled job, whose latest run at dcfa9270 has 75 of 155 suites red. Slow suites run only on the owner's typed `slow suites:` opt-in.
>
> Task:
> Open and carry one gov build for these HIGH asks on the shipped kits `tools/codebase-map/`, `tools/govkit/`, `tools/playbook/`, `tools/hooks/`, `tools/roles/`, `tools/workflows/` and the review-replay and annotations kits.
>
> A. Held suites, red on daily held run 51049694464 at `dcfa9270`:
> - codebase-map kit selftest: TOOL-aLevelledCopy-10
> - govkit selftest: TOOL-aLevelledCopy-14
> - foreign-prefix parity (every self-test at three prefixes): TOOL-aLevelledCopy-11
> - upgrade-walk: TOOL-dCalibratedLens-52
> - playbook render selftest: TOOL-aCarriedStop-6
> - scratch-guard self-test: TOOL-aCarriedStop-7
> - check-wiring self-test: TOOL-aCarriedStop-5
> - annotations selftest: DEPL-dBlankedReceipt-11
> - review-replay selftest: DEPL-dBlankedReceipt-7
> - roles adopter self-test: TOOL-dQuietDisk-49
> - tier2-review self-test: TOOL-aTetheredBrood-32, TOOL-dBoundRoles-105
>
> B. TOOL-dBoundRoles-94: in `tools/hooks/scratch-guard.js`, `scanCommandHeads` still calls `buildCommandView` before it blanks comments (checked 2026-12-23). So a quote inside a comment, a PowerShell backtick or here-string, or an arithmetic shift mis-pairs the shell-write scan. Meet the ask's accept line.
>
> Steps:
> 1. Run `/session-kickoff` first: mint your node-d slug and open the build, its roster claiming these ids.
> 2. Specs go through `gov-spec-writer`, units through `gov-builder`. Shipped-kit edits are Tier-2 and an adopter contract change, and shipped files may not name an adopter.
> 3. Triage A from `gh run view 51049694464 --log-failed`: class each suite own-code vs runner-environment before fixing.
>
> The held suites are slow. Run them only on the owner's typed `slow suites:` opt-in in this session; without it, warn that the run is owed. Editing scratch-guard changes the hook this session runs under; read `memory/gotchas/settings-edit-takes-effect-mid-session.md` first.
>
> Done means: the suites green or classed environment, B met, and every listed ask closed.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dMendedShelf/prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-revision.md@589c391846bf class=claimed -->

```
DIVERGENCE: §6 AC4, with S5 in §2 and the security line of §5, cannot hold beside the §1 goal. The goal makes the one shared view read text in the shell's own order. checkCommand reads that same view through scanWriteTargets, so every write the BASE view hid from the role boundary is also hidden from the scratch verdict. When those hidden writes appear, the scratch verdict can refuse a command it admits today.

The replay found exactly that: 684,251 distinct recorded Bash and PowerShell commands, 0 new throws, 0 commands that move from refused to admitted, and 6 commands that move from admitted to refused. Two of the six are admitted again when judged under the temp root their own sessions had. The other four are refused for a write that bash itself reads as outside any quote:
- `> /tmp/x`, hidden at BASE by the apostrophe in the comment `# plant 2 - ... tC's original claim`
- `> /tmp/blk.txt`, hidden by the apostrophe in `# an ADOPTER playbook: the template's declaration`
- `cp ... /tmp/a.k` and `/tmp/b.k`, after a nested `"$(bash -c "$(awk ...)" ...)"` whose `\"` escapes the walk now reads
- `touch "$HOME/.ssh/config"` in a malformed `bash -c '...'`: an unescaped `node's` inside a python heredoc closes the outer single quote, as bash does

No build can meet both the goal and AC4: keeping these four admitted would mean keeping the old quote pairing for checkCommand alone, which is building the intersection.

What the spec would have to say, in AC4 and S5 (and in §5's security line, which says the change never widens what is admitted): no command the BASE copy admits is refused by the edited one, unless its newly read target is a write the shell itself makes outside every scratch root. Each such command is listed with its target and the spelling that hid it at BASE, judged under the temp root of the session that recorded it.

The spec is as I found it (INPROGRESS, uncommitted, from the dispatcher). The product paths are restored to HEAD, and the two deviation records I wrote are removed, nothing committed. The full built change is saved as a patch for the re-dispatch: D:/tmp/claude/s/897253455772/scratchpad/TOOL-dMendedShelf-1.patch (`git apply --check -R` passes).
```

### brief:items

<!-- gov:fact key=record:memory/builds/dMendedShelf/prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-revision.md@589c391846bf class=claimed -->

```
1. Restate AC4 and S5 in §2, and §5's security line, as the builder words them above: the edited scan refuses no command the BASE copy admits, unless the newly read target is a write the shell itself makes outside every scratch root. Each such command is listed in the unit's deviation record with its target and the spelling that hid it at BASE, judged under the temp root of the session that recorded it. The main loop takes this wording: refusing a real write to `/tmp` or `$HOME/.ssh` that a comment apostrophe or an unread escape hid is the fix working, not a regression.
2. State in §3 that TOOL-dBoundRoles-94 closes with a recorded deviation from its accept line ("refuses no command of the node's recorded replay it admits today"): the four commands above are the deviation, each a write outside every scratch root.
3. Keep every other clause of the spec, including AC1, AC2, AC3, AC5 and AC6, which the builder's measured build already meets.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dMendedShelf/prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-revision.md@589c391846bf class=claimed -->

```
The edited spec's AC4 reads as Item 1 words it and is observable by the same replay the builder ran: 0 new throws, 0 commands refused at BASE and admitted by the edit, and every command admitted at BASE and refused by the edit listed with a target outside every scratch root. The other acceptance criteria are unchanged.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dMendedShelf/prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-revision.md@589c391846bf class=claimed -->

```
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, without `GATE_SELFTESTS=1`. The scratch-guard self-test is owed: no `slow suites:` has been typed in this session.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dMendedShelf/prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-revision.md@589c391846bf class=claimed -->

```
- `tools/unattended/`, `tools/runtime/`, the loop kit, `tools/run-gates/` legs and the memory-tree ask grader, which sibling builds own.
- Any change to the walk's design in §4: only the acceptance wording moves.
- Keeping the old quote pairing for checkCommand alone, which is building the intersection.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dMendedShelf/spec/2026-12-23-spec-TOOL-dMendedShelf-1.md@5a745139b275 class=claimed -->

```
Handed by reference, not copied: read memory/builds/dMendedShelf/spec/2026-12-23-spec-TOOL-dMendedShelf-1.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:818afe8009eb:9fa78469bb97 class=witnessed -->

```
not searched — no reuse scout record of dMendedShelf names TOOL-dMendedShelf-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/089a5c61-e82d-4307-bc60-a633e06b3f92.md; it is neither copied nor pinned here.
```

### card:route

build dMendedShelf · unit TOOL-dMendedShelf-1 · spec memory/builds/dMendedShelf/spec/2026-12-23-spec-TOOL-dMendedShelf-1.md

### allowance

- memory/builds/dMendedShelf/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:9d4f96b2816f:9fa78469bb97 class=witnessed -->

```
not searched — no reuse scout record of dMendedShelf names TOOL-dMendedShelf-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/089a5c61-e82d-4307-bc60-a633e06b3f92.md; it is neither copied nor pinned here.
```
[/memory/builds/dMendedShelf/prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-1-prompt-writer.md]
