**Serves:** log TOOL-dLinkedLibrary-85
**Caused-by:** TOOL-dLinkedLibrary-85

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-85

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-85 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-1-prompt-writer.md role-sha=05124eca6a8e task-sha=5ca4b4e1528a -->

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
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-85`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:d98c1d699d60 class=claimed -->

Frame the gov-spec-writer's revision of TOOL-dLinkedLibrary-85 from rev-2 to rev-3 per the brief's items B1 and B2: what unit 78's pass already built, the key-column extent still open, and when retirement is the answer.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:ef9b9c969a83 class=witnessed -->

`````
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
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-85`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-rev3-brief.md@843aacc834cb class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-rev3-brief.md@843aacc834cb class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md` (rev-2) to rev-3 at the run
branch's head `a19950747`, so its build pass builds only the gap still open, or retire the unit if none is. The
build pass at `a19950747` returned a divergence and committed nothing; the status stays `INPROGRESS`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-rev3-brief.md@843aacc834cb class=claimed -->

```
- **B1 — what unit 78 already built.** At `a19950747`, the header test inside
  `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested `derive_block_lines`, written by TOOL-dLinkedLibrary-78
  (`ee5f7c617`), already admits an optional dash before an optional key, so it reads `      - run: | # release`,
  `- run: &a |` and `- run: !!str |2-`, and still refuses `- - |` and `- run: "|"`. The code never used 77's
  section 4 probe pattern. S1 and S3 are built; section 1's claim that the census refuses the third form no longer
  holds, and AC1 and AC2 hold at `a19950747` (the builder's `python3 -I` probe of S4's three steps read
  `npm publish`, `npm publish` and importable, and no unreadable-scalar refusal).
- **B2 — the gap still open.** S2 is unbuilt: `derive_block_lines` ends a block at the first line indented no
  deeper than the header line itself, the dash's column, not the key's. AC3 cannot see the difference, because
  `- run: echo done` sits at the dash's column and ends the block under either measure. The case that tells them
  apart is a sibling key at the key's column after the block. TOOL-dLinkedLibrary-91's S16 already names it:
  `        name: npm publish` at column 8 between the `npm test` block and `- run: echo done`, which a
  dash-measured extent reads as script and refuses.
- Narrow section 1, section 2, section 6 and section 7 to B2: restate S1 and S3 as built by
  TOOL-dLinkedLibrary-78, keep S4's three steps as regression plants, and give S2 a criterion and a plant whose
  failing case the code at `a19950747` stages, the sibling-key case above. Settle whether 91's S16 plant moves into
  this unit as a new fork under the delegated mandate, and mirror any Edges change in unit 91.
- If B1 and B2 leave nothing to build, settle retirement as a fork under the delegated mandate and say so in
  section 1 and section 9: the main loop runs `--rescope`.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List B1, B2 and this brief in the section 9 rev-3 line, with any Edges mirror moved.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-rev3-brief.md@843aacc834cb class=claimed -->

```
- Unit 85 is at rev-3; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-85` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-rev3-brief.md@843aacc834cb class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-rev3-brief.md@843aacc834cb class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 85, save an Edges mirror the revision moves, named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md@796467812a8d class=claimed -->

````
# TOOL-dLinkedLibrary-85 — the CI census reads a block-scalar header on a list item that opens with a key, the GitHub `- run: |` step

**Status:** INPROGRESS · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 25 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-85-deviation-851.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-85-deviation-851.md) | deviation | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-86 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 75 to 80
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md`) confirmed
finding **id 35 at HIGH**, report item **H4**. No other id shares the item; id 1, item M1, binds the same
defect at MEDIUM and is an item of the minors batch `TOOL-dLinkedLibrary-86`.

`TOOL-dLinkedLibrary-77` S1 states the header `<key>: |` and S2 the header `- |`, a dash followed by S1's
sequence after the colon. Neither states a list item whose first key opens the block, which is how a
GitHub step is written: `- run: |`. 77 §4 offers a probe pattern as the grammar, and under python it
rejects `      - run: | # release`, `- run: &a |` and `- run: !!str |2-` while accepting `  script: |`
and `      - |`. A builder who copies it stops recognising the most common GitHub `run:` header: the block
goes unread and `npm publish` grades `importable`, or `TOOL-dLinkedLibrary-78` S3 refuses every such job
as an unreadable multi-line scalar.

This unit adds the third header form, widens the pattern to it, and plants it. It repairs
`TOOL-dLinkedLibrary-77` and builds one step after it (order 25).

## 2. Scope (IN)

- **S1** — The third form. In `tools/memory-tree/adopt_program.py`'s block-scalar reader, a line also
  opens a block scalar when it holds a dash, whitespace, and then 77 S1's whole sequence: the key and its
  colon, the optional node properties, the indicator, the optional chomping and indentation indicators,
  and the optional comment. Observed by AC1 and AC2.
- **S2** — Its extent. The block belongs to the key, not the dash: its lines are those indented deeper
  than the key's own column, the dash's column plus the whitespace after it, read to the extent 73 S1
  states from that column. Observed by AC3.
- **S3** — The pattern. 77 §4's probe pattern gains an optional dash before the key, `(?:-[ \t]+)?`, and
  keeps its bare-dash alternative; this spec's Design section records the widened pattern and the shapes it was run
  against. Observed by AC1.
- **S4** — The plants, cases of `adopt_program.py --fixture --plant ci-census`, in one GitHub workflow
  under `.github/workflows/`: a job whose step is `      - run: | # release` holding `npm publish`; a job
  whose step is `      - run: &a |` holding `npm publish`; and a job whose step is `      - run: |`
  holding `npm test` followed by a second step `      - run: echo done`, whose block ends at that step.
  Observed by AC1 to AC3.

## 3. Non-goals (OUT)

- The plant spelling 77 AC1's GitHub header as a `- run: !!str |2-` step: the minors batch
  `TOOL-dLinkedLibrary-86`, its item for id 1.
- Folding and continuation: `TOOL-dLinkedLibrary-78`, unchanged.
- A nested sequence `- - |`: no CI dialect the census reads writes one, and the pattern still refuses it.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-77` — S1's key header, S2's list-item header and §4's probe pattern, which S1 to S3 extend to a list item opening with a key (id 35)
- **hands-off** `TOOL-dLinkedLibrary-86` — the `- run: !!str |2-` step of 77 AC1's GitHub plant, which unit 86 spells and grades against this unit's third form (id 1)
- **hands-off** `TOOL-dLinkedLibrary-91` — S4's third plant, which unit 91's S16 completes with a key-column sibling at this unit's pass (id 5)

## 4. Design

### Evidence

- 77 S2 (`2026-10-27-spec-TOOL-dLinkedLibrary-77.md:43-45`): "A list item opens a block scalar when its
  dash is followed by the same sequence S1 states after the colon".
- `2026-10-26-spec-TOOL-dLinkedLibrary-51.md:92` plants the GitHub step as `    - run: |`.

### The widened pattern, as a probe

The builder may write it another way. On 2026-10-27, under `python -I`, the old pattern and this one
gave the results below.

```python
re.compile(r'^(?P<ind>[ \t]*)(?:(?P<dash>-[ \t]+)?(?P<key>[A-Za-z_][\w.-]*)[ \t]*:|-)[ \t]+'
           r'(?:(?:&\S+|!\S*)[ \t]+){0,2}(?P<style>[|>])(?:[1-9][+-]?|[+-][1-9]?)?'
           r'(?:[ \t]+#.*)?[ \t]*$')
```

| Line | 77 §4's pattern | This pattern |
|---|---|---|
| `      - run: \| # release`, `- run: &a \|`, `- run: \|`, `      - run: !!str \|2-`, `- script: &a \|` | refused | accepted |
| `script: \| # release`, `run: !!str &a \|2-`, `- &x \|- # c`, `  script: \|`, `      - \|` | accepted | accepted |
| `- run: npm publish`, `- run: \|x`, `- run: "\|"`, `- - \|`, `script: \|x` | refused | refused |

### Rollout

Order 25 beside `TOOL-dLinkedLibrary-83` and `TOOL-dLinkedLibrary-84`. All three write
`adopt_program.py`, so `doc.build-method#m6-passes-commits-parallelism`'s clause 1 sequences the passes; this unit owns the header and
neither sibling changes it.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S4

### Alternatives rejected

- **Stripping a leading dash before the header test.** It loses the key's column, which S2 needs to end
  the block at the next step.
- **Refusing any `- <key>: |` line.** It refuses every GitHub job with a multi-line `run:`, the common
  case, which deny by default does not require when the block can be read.

## 5. Production-readiness checklist

- security — closes the bypass of the publish refusal by the GitHub step header form.
- perf / scale — one pattern per line, as before.
- error / empty / loading states — a header with nothing after it reads an empty block, as 73 states.
- observability — a refusal names the verb, as 51 states.
- risks — none beyond 77's: the form is YAML's own.
- testing — S4's plants under `adopt_program.py --fixture`.
- migration — none.
- user docs — none under `help/`: the page names the keys read, and the header is YAML's own.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant ci-census` runs `adopt census`, the GitHub jobs
  whose steps are `- run: | # release` and `- run: &a |` each read `refused: npm publish`.
  Red when: 77's two-form header leaves a `- <key>: |` block unread.
- **AC2** — When the same plant runs, no job of the workflow reads `refused: unreadable multi-line scalar
  run`.
  Red when: an unrecognised `- run:` header reaches 78 S3's split-scalar refusal.
- **AC3** — When the same plant runs, the job whose `- run: |` block holds `npm test` followed by the step
  `- run: echo done` reads `importable`, its block ending at the second step.
  Red when: the block's extent is measured from the dash and swallows the next step.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 · the `ci-census` plant's three `- run:` steps, the failing case staged by 77's two-form header · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 75 to 80, id 35 (HIGH, item
  H4).
- rev-2 · 2026-10-27 · §3 · the hands-off edges to units 91, the mirrors of the consumes-from
  edges their specs declare, promoted from the spec audit of units 81 to 86; no scope or criterion moved.

## 10. Reuse audit

The seam extended is 77's header, on `TOOL-dLinkedLibrary-51` S2's block-scalar reader in
`tools/memory-tree/adopt_program.py`: one more opener form, the same sequence after it. `python
tools/codebase-map/reuse_lookup.py "read a yaml block scalar header on a list item that opens with a
key"` ranked `read`, `read_text`, `key` and `keys`, none a YAML reader, so no existing seam fits beyond
the census's reader.

Recall terms used: `python tools/memory-recall/query.py "how is a block scalar header read on a github step list item" --terms "census ci-job block scalar header list-item dash run key anchor tag pattern"`
````

### task:reuse

<!-- gov:fact key=cmd:9c1374ecb6f7:1d8dd2b2a93c class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-85

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@b7c39a834357 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````

### task:reuse

<!-- gov:fact key=cmd:9c2679e9d4c1:1d8dd2b2a93c class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-85

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-1-prompt-writer.md]
