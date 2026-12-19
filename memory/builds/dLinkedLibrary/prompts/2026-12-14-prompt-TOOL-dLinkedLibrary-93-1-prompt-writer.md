**Serves:** log TOOL-dLinkedLibrary-93
**Caused-by:** TOOL-dLinkedLibrary-93

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-93

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-93 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-1-prompt-writer.md role-sha=05124eca6a8e task-sha=251f0c19d85a -->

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
- unit: TOOL-dLinkedLibrary-94 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-94.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-94-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-93`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:085f1e6f8de7 class=claimed -->

Which rows of this unit still stand to build at the run head, and does the unit retire as WONTDO?

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:c0cae13ee108 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-94 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-94.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-94-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-93`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-rev3-brief.md@ddf237787406 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-rev3-brief.md@ddf237787406 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-93.md` (rev-2) to rev-3 at the run
branch's head `9e18a4576`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds carries no row, and if none is left to build, retire the unit instead,
as units 57 and 75 were.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-rev3-brief.md@ddf237787406 class=claimed -->

```
- **R1 — unit 90 is CLOSED, merged at `cbd49d6ae`, at its rev-4.** It built no `ci_lines` and no second read path:
  its S1 drops one leading U+FEFF where `tools/memory-tree/adopt_program.py#read_ci_jobs` splits its text, and its S2,
  the CR strip, is held by the built reader. So this unit's consumes-from edge to 90 names things that were never
  built. Read how `read_ci_jobs` decodes and splits a CI file at the head, and probe with `python -I` over scratch
  trees what every job reads in a file holding each break other than LF: a lone CR, CR LF, U+0085, U+2028, U+2029,
  a form feed and a vertical tab. Re-decide S1 to S3 on what the probe shows.
- **R2 — unit 71 is CLOSED.** Name its one file-wide refusal function as built and re-cite S2's call to it.
- **R3 — the plants.** Say which of this unit's plants a built case of `FX_CI_STATES`, `FX_CI_APPLIED_BLOCKS` or
  `FX_CI_BOM_TREES` already holds, and which are new.
- **R4 — the mirrors.** The Edges block names units 96 and 102 as hands-off. Unit 91's rev-4 dropped its AC17, the
  call-site listing unit 96 adds this unit's call to: say whether each edge still reads true of what this revision
  keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-3 line, and say outright in the spec which rows stay to build.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-rev3-brief.md@ddf237787406 class=claimed -->

```
- Unit 93 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-93` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-rev3-brief.md@ddf237787406 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-rev3-brief.md@ddf237787406 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 93; a mirror it moves is named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-93.md@49170412eb09 class=claimed -->

````
# TOOL-dLinkedLibrary-93 — the CI decoder splits on LF alone and refuses every job of a file holding any other line break

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 35 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-93-deviation-931.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-93-deviation-931.md) | deviation | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 87 to 91
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md`) confirmed
finding **id 21 at HIGH**, report item **H2**. No other id shares the item.

`TOOL-dLinkedLibrary-90` S1's `ci_lines` strips one trailing CR from every line and never says what
splits a line. YAML treats a lone CR as a break, and GitLab's libyaml break test also accepts U+0085,
U+2028 and U+2029; other forges' parsers disagree on those. Split on LF only, a top-level `include:`
after a lone CR reads as part of the line before it, 71 S2's file-wide refusal never fires, and the
jobs grade `importable`. Split with `splitlines()`, a NEL inside a job line makes a column-0 key the
forge may not see. No single split matches every forge.

This unit makes the split deny by default: `ci_lines` splits on LF alone, and a file holding any other
character a YAML parser may read as a break refuses every job it holds. It repairs
`TOOL-dLinkedLibrary-90` and builds one step after it (order 35).

## 2. Scope (IN)

- **S1** — The split. In `tools/memory-tree/adopt_program.py`, `ci_lines` (90 S1) splits the decoded
  text on U+000A alone and strips one trailing U+000D from each line. It returns its lines and the first
  unreadable break, or none. An unreadable break is a U+000D not followed by U+000A, a U+0085, a U+2028
  or a U+2029, in file order. Observed by AC1 to AC3.
- **S2** — The refusal. A file whose `ci_lines` returns an unreadable break refuses every job its
  dialect reader finds, each reading `refused: unreadable line break U+<hex>`, the hex being the four
  upper-case digits of that first break. The refusal goes through `TOOL-dLinkedLibrary-71` S2's one
  file-wide function, the reason text being this unit's, in every dialect: 90 S2 routes the GitHub,
  GitLab and Azure readers through `ci_lines`. Observed by AC1 to AC3.
- **S3** — The plants, cases of `adopt_program.py --fixture --plant ci-census`, each a scratch tree of its
  own. Four `.gitlab-ci.yml` files, each LF-ended except for one planted character, holding a job `test`
  whose line `  script: [npm test]` is followed by the planted character and then `include: remote.yml`,
  and a job `lint` running `npm run lint` after it: the character is a lone CR in the first, U+0085 in the
  second, U+2028 in the third and U+2029 in the fourth. A GitHub workflow and an `azure-pipelines.yml`,
  each opening with the comment line `# saved by a legacy editor` ended by a lone CR and holding two plain
  jobs, `release` running `./release.sh` and `test` running `npm test`. Observed by AC1 and AC2.
- **S4** — What stays readable. A CR followed by LF is a line end and never an unreadable break, so 90
  S3's BOM-led CRLF trees read as 90 AC1 to AC3 state. Observed by AC3.
- **S5** — The page. `help/adopt.md`'s census section carries the sentence "A CI file holding a line
  break other than LF or CR LF, a lone CR, U+0085, U+2028 or U+2029, refuses every job in the file as
  `unreadable line break`, because forges disagree on whether it ends a line." Observed by AC5.

## 3. Non-goals (OUT)

- Reading the file the way one forge's parser does: the census stays a text reader, as 63 §3 keeps it,
  and refuses what forges disagree on.
- A bug-class checklist entry that every security text reader names its line-break set: the report's
  left-shift, a separate record this unit does not write.
- U+000B, U+000C and other characters no YAML parser reads as a break: they stay inside a line.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-90` — S1's `ci_lines` and S2's one read path, which S1 gives a stated split and S2 a refusal for every break outside it (id 21)
- **consumes-from** `TOOL-dLinkedLibrary-71` — S2's one file-wide refusal function, which S2 calls with the `unreadable line break` reason (id 21)
- **hands-off** `TOOL-dLinkedLibrary-96` — S2's call into 71 S2's file-wide function, which unit 96 lists among the call sites 91 AC17 prints (id 21)
- **hands-off** `TOOL-dLinkedLibrary-102` — S1 to S3, §5 and AC3, which unit 102's S4 to S7 plant, order and record at this unit's pass, §4's cites, by its S20, and the naming leg at this pass, by its S21 (ids 4, 26, 19, 12, 8, 20)

## 4. Design

### Evidence

- 90 S1 (`2026-10-27-spec-TOOL-dLinkedLibrary-90.md:36-39`) names the decode and the CR strip and no
  split; 90 §5 (`:99-110`) covers stray bytes and empty files only.
- 71 S2 (`2026-10-27-spec-TOOL-dLinkedLibrary-71.md`, S2) refuses every job of a file holding a
  top-level `include:`; 86 S7 makes it one function every file-wide hit calls, the reason text the
  caller's.
- A scratch repository under `%TEMP%` on this node, under the inherited `core.autocrlf=true`, committed
  a file holding a lone CR before `include:` and `git cat-file -p HEAD:a.yml | od -c` still showed the
  `\r` (PINNED, 2026-10-27): git's text conversion folds CR LF only, so S3's lone-CR plants keep their
  byte. U+0085, U+2028 and U+2029 are multi-byte UTF-8 and no conversion touches them.
- 90 S1 decodes with `errors="replace"`, so a stray single byte `85` reads U+FFFD, not U+0085; only an
  encoded NEL is a break here.

### A GitLab file under S1 and S2

```text
test:
  script: [npm test]<U+0085>include: remote.yml     # refused: unreadable line break U+0085
lint:
  script: [npm run lint]                             # refused: unreadable line break U+0085
```

Under an LF-only split with no S2 the `include:` sits inside `test`'s line and both jobs read
`importable`. Under `splitlines()` it is a top-level key and both read `refused: opaque step include
remote.yml`, the reason of a parser the forge may not match. S2's reason tells this unit's rule from
both.

### Rollout

Order 35, one step after `TOOL-dLinkedLibrary-90`, beside `TOOL-dLinkedLibrary-91` and
`TOOL-dLinkedLibrary-92`. All three write `adopt_program.py`, so BUILD-METHOD M6's clause 1 sequences
the passes. If the pass adds a function, it re-renders the generated map with `python
tools/codebase-map/gen_map.py --write` where its `--check` exits 1, in the pass commit.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S4
- `help/adopt.md`: S5
- `memory/map/generated/inventories.json`, `memory/map/generated/MAP.md`,
  `memory/map/generated/CARDS.md`, `memory/map/generated/symbols.json`: the Rollout re-render

### Alternatives rejected

- **Splitting on every YAML break.** GitLab's parser would agree and other forges' would not, so a
  file reads one way here and another at a forge; the refusal holds for every parser.
- **Splitting on LF and saying nothing of the rest.** It is the defect: a lone CR hides a top-level
  key from the census.
- **Refusing only the job whose line holds the break.** A break can make a column-0 key out of a job
  line, so the file's job set itself is unknown; S2 refuses all of it, as 71 S2 does for `include:`.

## 5. Production-readiness checklist

- security — closes the import of jobs from a CI file whose line structure forges read differently;
  deny by default.
- perf / scale — one scan of the decoded text per file.
- error / empty / loading states — an empty file holds no break; a stray byte reads U+FFFD and is no
  break.
- observability — each refusal names the break's code point.
- risks — a file saved by a legacy Mac editor refuses its jobs; the owner may rule a job in.
- testing — S3's plants under `adopt_program.py --fixture`, AC4's scratch copies.
- migration — none: a census re-run at a new SHA re-reads.
- user docs — `help/adopt.md`, S5.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant ci-census` runs `adopt census`, both jobs of
  each of S3's four `.gitlab-ci.yml` trees read `refused: unreadable line break` with, in turn, `U+000D`,
  `U+0085`, `U+2028` and `U+2029`.
  Red when: a break character outside LF is split on, or not seen, and the jobs read another reason or
  `importable`.
- **AC2** — When the same plant runs, both jobs of S3's GitHub workflow and of its `azure-pipelines.yml`
  read `refused: unreadable line break U+000D`.
  Red when: a dialect reader splits its own text and misses the lone CR.
- **AC3** — When the same plant runs, no line of 90 S3's three BOM-led CRLF trees reads `unreadable line
  break`.
  Red when: a CR before LF is taken for a lone CR.
- **AC4** — When a scratch copy of `adopt_program.py` without S1's break scan runs the same plant by
  `python -I`, both jobs of the lone-CR GitLab tree print `importable`; when a copy whose `ci_lines`
  splits with `splitlines()` and holds no scan runs it, both jobs of the U+0085 tree print `refused:
  opaque step include remote.yml`.
  Red when: a staged break leaves AC1's reason in place, so the plant does not discriminate the rule.
- **AC5** — When `grep -n 'unreadable line break'` runs over the help page `adopt.md` (its path in
  Files touched) at this tip, it prints S5's sentence, and over the page at this pass's start, read with
  `git show`, it prints nothing.
  Red when: the refusal ships with no line on the page.

## 7. Gates

`codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 · the `ci-census` plant's four GitLab break trees and its GitHub and Azure lone-CR trees, the failing case staged by an LF-only split with no break scan · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 87 to 91, id 21 (HIGH, item
  H2), on the skeptic's corrected fix.
- rev-2 · 2026-10-27 · §3 · the hands-off edge to unit 102, the mirror of the
  consumes-from edge its spec declares, promoted from the spec audit of units 92 to 96;
  no scope or criterion moved.

## 10. Reuse audit

The seam extended is 90 S1's `ci_lines` in `tools/memory-tree/adopt_program.py`, with
`TOOL-dLinkedLibrary-71` S2's one file-wide refusal function reused for the refusal. `python
tools/codebase-map/reuse_lookup.py "split text into lines on line feed only and refuse other line
breaks"` ranked `read_text`, `write_text`, `check_line` and `CensusRefused`; `CensusRefused`
(`tools/process-monitor/census.py`) is a process census's error and reads no CI file, so no existing
seam fits beyond the decoder being extended.

Recall terms used: `python tools/memory-recall/query.py "what splits a ci file into lines and which line breaks does the census refuse" --terms "census ci_lines line break lone cr nel decode refused file-wide include dialect reader"`
````

### task:reuse

<!-- gov:fact key=cmd:e0fe72de0f57:60055ffe9169 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-93

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@17e40099aa7b class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-94 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-94.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-94-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````

### task:reuse

<!-- gov:fact key=cmd:0cc26b55916b:60055ffe9169 class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-93

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-1-prompt-writer.md]
