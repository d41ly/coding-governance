**Serves:** log TOOL-dWellOiledMachine-58
**Caused-by:** TOOL-dWellOiledMachine-58

# gov-prompt-writer handoff — TOOL-dWellOiledMachine-58

<!-- gov:handoff role=gov-prompt-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-58 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-2-prompt-writer.md role-sha=05124eca6a8e task-sha=9a5ea10e05db -->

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

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-58 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-58.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-2-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-58`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:c2a956ff5924 class=claimed -->

Frame spec 58's amendment after its builder's hand-back, as brief:goal and its items state.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:82386830b6c5 class=witnessed -->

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
- edits a CLOSED spec — unenforced: its correction is a new unit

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

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-58 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-58.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]

This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-58`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-handback-brief.md@5d970241b488 class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-handback-brief.md@5d970241b488 class=claimed -->

```
Unit 58's builder handed the unit back before any write (run wf_368ca33e-8e5). Built as written, the record door
reds three legs its own section 7 names, through files §4 does not list. Amend spec 58 so the door can be built with
every leg it names kept green, and settle the one design choice the spec left open: how a test fixture's
coordination write passes the door.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-handback-brief.md@5d970241b488 class=claimed -->

```
1. S2, AC7 and §4 Files touched: the `gov_ref_sh` block has five byte-identical copies at HEAD, not three. They are
   `tools/lib/gov-ref.sh`, `tools/unattended/unattended.sh`, `tools/run-gates/post-merge.sh`,
   `tools/memory-tree/gov-claim.sh` and `tools/runtime/bindings.sh`. The parity table in
   `tools/lib/resolve-python.test.sh` reds a copy that drifts. Name all five, and confirm the count at HEAD by grep
   before you write it.
2. The canonical block's behaviour arm in `tools/lib/resolve-python.test.sh` writes and removes a `refs/gov/runs/`
   ref through `write_gov_ref` with no `GOVREF_DOOR` set. Under S2's deny-by-default rule that write is refused
   `door — not wired`. Say how that arm gets a door, and add the suite to Files touched.
3. The fixture binding: the door refuses every coordination write whose writer has no session binding under
   `<git-common-dir>/gov/session-bindings/`. Fixtures in `tools/push-main.test.sh`, `tools/runtime/selftest.py` and
   the waived `tools/unattended/unattended.test.sh` take leases and write run refs under session ids no binding
   names. Unit 60's arms `run_build_push` and `test_queue_fence` are among them. Choose how a fixture's writer is
   admitted, by BUILD-METHOD's fork rule, and record the pick as a §8 fork with its reason. The two candidates the
   builder named are a binding planted in each suite's fixture through the binding store's own writer, or one
   admitted path for fixtures. The second must not open a hole a real writer can use. Then list every suite whose
   fixture writes a coordination ref in Files touched, found by grep over the tree at HEAD, not only the three named
   here.
4. S9: `write_gov_ref` now refuses an empty source unless `remove_gov_ref` calls it, so the prune goes through
   `remove_gov_ref`. Re-cite it.
5. Re-cite the owner-terminal check in `.githooks/pre-commit` by symbol or a blob-pinned line, since its old line
   number moved.
6. Keep the two items the run added in rev-8's Files touched: the `read_dependents` fix in
   `tools/loop/loop_transition.py` and the runtime README's `run_build_push` paragraph.
7. Section 7: for every suite Files touched gains, add its leg to the leg line, and run the spec-token checker until
   its guards join reads no hit.
8. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
9. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number. Cite a guide's
   section by its alias tag, never a bare `M<n>`. Pin every figure with (PINNED 2026-12-08) or DERIVED.
10. Run `python tools/check-spec-tokens.py --spec <path>` and
    `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-handback-brief.md@5d970241b488 class=claimed -->

```
Spec 58 reads one revision higher, and:
- S2, AC7 and Files touched name the five block copies.
- The canonical block's arm has a stated door, and its suite is in Files touched.
- A §8 fork records how fixture writers are admitted, and every fixture-writing suite is in Files touched with its
  leg on the §7 line.
- S9 prunes through `remove_gov_ref`, and the pre-commit check is cited as at HEAD.
- Both commands under Gates print no finding.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-handback-brief.md@5d970241b488 class=claimed -->

```
`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-handback-brief.md@5d970241b488 class=claimed -->

```
No code. No spec but 58. No change to the door's design beyond the five copies, the fixture admission, the prune's
call and the re-citations named here.
```

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@1c99d885a816 class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@1c99d885a816 class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-58 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-58.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### allowance

- memory/builds/dWellOiledMachine/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dWellOiledMachine/prompts/2026-12-08-prompt-TOOL-dWellOiledMachine-58-2-prompt-writer.md]
