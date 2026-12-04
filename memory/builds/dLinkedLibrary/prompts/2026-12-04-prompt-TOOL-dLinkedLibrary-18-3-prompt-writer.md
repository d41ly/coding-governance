**Serves:** log TOOL-dLinkedLibrary-18
**Caused-by:** TOOL-dLinkedLibrary-18

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-18

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-18 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-3-prompt-writer.md role-sha=05124eca6a8e task-sha=08f41808818c -->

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
- unit: TOOL-dLinkedLibrary-18 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-3-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-18`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:04aa5cbee019 class=claimed -->

Frame a rev-6 revision of TOOL-dLinkedLibrary-18 that folds the builder's divergence D1 to D5 (lexicon-refused names, the install-site scan's verdicts, _marker_index's first-match-or-None contract, AC8's census half, the suite where tools/lib is absent) so the spec can be built as written.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:4153189d190c class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-18 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-18`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-divergence-brief.md@bb84b49f4b9f class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-divergence-brief.md@bb84b49f4b9f class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md` (rev-5) so it can be
built as written. Its builder (Workflow run `wf_a4d04684-b06`) returned a divergence before its first edit,
over HEAD `1adac31e6`, and wrote nothing. Each item below is the builder's evidence; re-verify each at HEAD
before folding it, and fold every one that holds in this one revision. Forks are settled under the delegated
mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18): record each as an §8 item RESOLVED (agent).
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-divergence-brief.md@bb84b49f4b9f class=claimed -->

```
- **D1 — lexicon.** `python tools/lexicon/lexicon.py --suggest <name> --as py.function` refuses
  `is_marker_line` (answer: `check_marker_line`), `find_pair` (answer: `scan_pair`, the canon's verb is
  `scan`), and `splice_region`, `iter_regions`, `iter_family` (unruled verbs); `--as sh.function` refuses
  `region_nth` (unruled verb). `.lexicon.conf`'s `VERB_OFFENDER_PIN` is a two-sided equality, so every
  inlined copy of an offending name moves that leg red. Pick names the lexicon accepts for every minted
  function (ask it for each), or state why a pin move is the better answer and put `.lexicon.conf` in Files
  touched. List every renamed name in the §9 line: units 17, 23, 41, 45, 52, 54, 56 and 64 consume them by
  name, and the main loop folds the new names into those units' briefs.
- **D2 — the install-site scan.** `tools/codebase-map/selftest.py#_test_install_sites` asserts that an
  indented `// >>> helper` opener and an opener with no closer both count as installs; S6's re-point of
  `tools/codebase-map/map_lib.py#_INSTALL_MARKER_RE` to the strict family reader inverts both and turns the
  `codebase-map kit selftest` leg red. That scan counts openers and reads no region. Either keep its verdicts
  (and say how), or move the row to §3 with the other marker finds that slice no text, naming who owns it.
- **D3 — `_marker_index`.** `tools/memory-tree/gen_build_index.py#_marker_index(lines, mark)` returns the
  first match or `None`, and its callers rely on that (`insert_region`, the render loop's absence tests,
  `slot_violations`). It cannot be a thin caller of the two-marker pair finder, which raises on an absent
  pair. Say what it calls instead, the marker predicate being the evident answer.
- **D4 — AC8 and the census.** At this pass's tip the §4 query hits sites outside §4's table that §3 hands
  to `TOOL-dLinkedLibrary-43`, so `region census — 0 site(s) outside the factory` cannot print here, and
  F5(b)'s standing census arm would be red at the close if it asserts 0 over the tree. Restate AC8 and the
  `New arm:` line so this pass observes the planted-find half, and say what the standing arm asserts until
  unit 43 completes the population (an exclusion list, a pinned count that only shrinks, or the arm owed to
  43); re-settle F5 if its answer moves.
- **D5 — the suite where `tools/lib` is absent.** S8 makes `tools/memory-tree/marker-contract.test.sh`
  grade the factory's three files in `tools/lib`, but that suite ships in the memory-tree kit and `tools/lib`
  ships to no adopter. Say what the suite does where `tools/lib` is absent: skip loudly, or grade the in-kit
  copies.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`; write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. The status stays `INPROGRESS`.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-divergence-brief.md@bb84b49f4b9f class=claimed -->

```
- The spec is at rev-6 with a §9 line naming D1 to D5 and this brief, and every item either folded or
  answered in §8.
- Files touched and §7 match the revised scope; `python tools/check-spec-tokens.py` resolves the spec's names.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-divergence-brief.md@bb84b49f4b9f class=claimed -->

```
Run no gate leg, no suite, no bar. Verify each fold by a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check pinned-facts`
over the revised spec.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-divergence-brief.md@bb84b49f4b9f class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Re-opening F1 to F4 beyond what D1 to D5 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md@a367cca72a63 class=claimed -->

````
# TOOL-dLinkedLibrary-18 — the region-parser factory in `tools/lib`, and every region parser re-pointed to it

**Status:** INPROGRESS · rev-5 · 2026-12-04 · node d · Tier-2 · base 5fede642 · streams tooling · order 2 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0255@c0b78911 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-18-deviation-181.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-18-deviation-181.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-18-1-prompt-writer.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-1-prompt-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-18-2-spec-writer.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-2-spec-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-18-build-brief.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-build-brief.md) | journal | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-18-divergence-brief.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-divergence-brief.md) | journal | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-18-revision-brief.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

Eighteen sites (PINNED at base `5fede642`) in eleven kits and three languages find a slice of text between two marker lines, and
they agree on no contract: `render_playbook.py` counts substrings, `check_roles.py` takes the first
`str.find`, govkit's selftest matches a substring anywhere in a line, and only the generator and the
unattended kit's awk readers hold column 0, one trailing CR and close-after-open (gap-mem-33, the
night pass's point 4). This unit lands one factory in `tools/lib` holding that contract, in Python,
shell and JavaScript, each copy-installed kit carrying it inline under a parity row, and re-points
every region parser the query of §4 returns to it, `check_roles.py`'s roles-catalogue region and
govkit selftest's hold-region scan among them beside the register's five.

## 2. Scope (IN)

- **S1** — The contract, shared interface I14 as §8 F1 settles it. A line IS a marker when, after one
  trailing CR is stripped, it equals the marker string exactly, the marker's own leading spaces
  included; a call that admits a label also takes the marker followed by one space and any text. A line
  that begins with the marker and is not one of those is MALFORMED and refused. A pair is exactly one
  open and one close, the close after the open; anything else is refused naming the marker and the rule.
  The case table of `tools/memory-tree/marker-contract.test.sh@70fd8369:198` to :207 is this contract,
  unchanged.
  Observed by AC1.
- **S2** — The Python factory, `tools/lib/region.py`, one block between `# >>> region_py -- canonical
  copy: region.py in the gov lib dir (byte-identical; gated)` and `# <<< region_py`: `RegionError`
  (a `ValueError`); `is_marker_line(line, mark, labelled=False)`; `find_pair(lines, open_mark,
  close_mark, labelled=False)` returning the two indexes; `read_region(text, open_mark, close_mark,
  labelled=False)` returning the lines between; `splice_region(text, open_mark, close_mark, body,
  labelled=False)` returning the text with `body` written between the markers and both markers kept byte for byte; `iter_regions(text,
  open_mark, close_mark, labelled=False)` returning every pair of a repeated, non-nested region in file
  order; and `iter_family(text, families)` returning every span of a marker FAMILY, a lead followed by
  a name `[A-Za-z0-9_.-]+` and an optional space-led tail, nesting by depth across every family given,
  refusing an orphan close, an unclosed open, a crossed pair and a close naming another name. Observed
  by AC1, AC2 and AC3.
- **S3** — The shell twin, `tools/lib/region.sh`: the block `region_sh` holding `region <file> <open>
  <close>` and `splice <file> <open> <close> <payload-file>`, each exit 3 on a malformed pair, the
  bodies of today's canonical (the `kickoff_region` block, `tools/unattended/check-unattended.sh@d72f2165:416`
  to :423) and of `splice` (`tools/unattended/unattended.sh#splice`); the block `gen_region_awk` holding the one-line
  assignment `GEN_REGION_AWK='…'`, the gen family's strip, its two marker patterns anchored at the end
  of the line (§8 F3); and, outside both blocks, `region_nth <open> <close> <k> <file>`, the k-th
  labelled block printed whole, which only gov-internal suites source. Observed by AC1, AC4 and AC5.
- **S4** — The JavaScript twin, `tools/lib/region.js`: the block `region_js` between `// >>> region_js`
  and `// <<< region_js` holding `readMarkerRegion(text, openMark, closeMark)`, the lines between or
  `{ error }` naming the rule broken, on S1's contract. Observed by AC1.
- **S5** — The parity rows. `PARITY_ROWS` in `tools/lib/resolve-python.test.sh@15057afb:461` to :517
  gains `region_py`, `region_sh`, `gen_region_awk` and `region_js` rows, each canonical in `tools/lib`;
  the `kickoff_region` row is retired in their favour, its two copies renamed `region_sh`. `blk`
  (`tools/lib/resolve-python.test.sh@15057afb:637`) and the copy discovery (:642) already read the `//`
  leader beside `#` (TOOL-dWitnessedBar-26 S4), so the `region_js` row is graded as a shell or Python
  one is with no edit to either. Observed by AC4.
  **Readers:** by name: `tools/lib/resolve-python.test.sh` (its `kickoff_region` row and the two
  comments naming it), `tools/unattended/check-unattended.sh` and `skills/session-kickoff/manifest-check.sh`
  (each its `# >>> kickoff_region` and `# <<< kickoff_region` lines) · by value:
  `tools/lib/resolve-python.test.sh`'s copy discovery (:642), which greps the stem to find the copies it
  grades; `tools/codebase-map/map_lib.py#_INSTALL_MARKER_RE`, the install-site scan, which counts each
  stem's copies as fan-in.
- **S6** — The re-points, every site the query of §4 returns at the pass, the table of §4 "The
  population" being its reading at HEAD `fd5fefa1`. Each Python site inlines the `region_py` block once
  per kit module that reads a region and calls the factory; each keeps its own names and messages. The
  memory-tree kit carries the block once, in `tools/memory-tree/tree_lib.py`, beside
  `tools/memory-tree/tree_lib.py#check_marker_line`, the predicate `gen_build_index.py` and
  `routed_commits.py` already import from it: `check_marker_line` becomes a thin caller of
  `is_marker_line`, and `tools/memory-tree/gen_build_index.py#apply_region` and
  `tools/memory-tree/gen_build_index.py#_marker_index` thin callers of `splice_region` and `find_pair`,
  imported from `tree_lib` beside it. Each shell site carries the `region_sh` block in place of its own
  body, `unattended.sh`'s near-copy (`tools/unattended/unattended.sh#region`) among them; the unattended
  library carries `gen_region_awk`; `format-guard.js` carries `region_js`. Observed by AC6 and AC7.
- **S7** — The census, `python tools/lib/region.py --census`, the query of §4 run over the tracked tree:
  it prints each region-parsing site outside the factory and its inline blocks as `<path>:<line> —
  <why>`, then `region census — <n> site(s) outside the factory`, exit 1 when `n` is not `0`. Observed
  by AC8.
- **S8** — The conformance suite. `tools/memory-tree/marker-contract.test.sh` grades the factory's three
  twins on its contract-1 case table, adds the family cases of S2 (orphan close, unclosed open, crossed
  pair, a close naming another name, a nested pair) for `iter_family` and for `GEN_REGION_AWK`'s strip,
  and its header's "why a conformance test and not a shared function" paragraph is rewritten: the
  function is now shared, and the suite proves its three languages agree. Its `[CR tolerance @source]`
  arm, which greps `tree_lib.py` for the one-CR strip and asserts `gen_build_index`, `routed_commits`
  and `tree_lib` share one `check_marker_line`, reads the strip from the `region_py` block that
  `tree_lib.py` now carries. Observed by AC1 and AC5.

## 3. Non-goals (OUT)

- A marker FIND that reads no region: `REGION_MARKER_RE.search(v)` in
  `tools/playbook/render_playbook.py#read_charter_table` asks whether a value carries a marker, and
  `tools/govkit/matrix.py#main` (`tools/govkit/matrix.py@71f6de99:859`) asks whether a file carries one.
  Neither slices text, and the census of S7 does not count them.
- The `gov:note`/`gov:end <tag>` span rule: TOOL-dLinkedLibrary-17 reads it from `iter_family` and
  `read_region`; this unit builds the verdicts, not that grammar.
- The legacy block's marker pair, `<!-- gov:legacy src=<path> -->`: TOOL-dLinkedLibrary-23 writes it
  through `splice_region`.
- Changing what any region holds, or any marker's spelling. The govkit hold markers stay indented, read
  as indented markers (S1).
- `deviation_join.py`'s reader of `GEN_REGION_AWK` (`tools/memory-tree/deviation_join.py#read_gen_region_awk`): it
  reads the assignment from the unattended library as today, and that line is now the factory's copy.
- The kit version bumps. `tools/push-main.sh`'s head comment (TOOL-aMendedFleet-65) says kit versions
  are minted at landing and a branch owes no bump; `tools/govkit/govkit.py#cmd_mint` writes them into
  the prepared merge, as commit `63f049dd6` did for another unit. This unit touches no
  `KIT_*_VERSION` constant and no `gov:kit` marker.
- The query's hits at HEAD outside §4's table: `TOOL-dLinkedLibrary-43` states the census predicate,
  writes its exclusions and re-points the parsers among them (its S2 to S4).

### Edges

- **hands-off** `TOOL-dLinkedLibrary-17` — `read_region`, with `iter_family`'s orphan, unclosed, crossed and mismatched verdicts, the contract its `gov:end <tag>` span refusals apply
- **hands-off** `TOOL-dLinkedLibrary-23` — `read_region` and `splice_region`, the contract its legacy block is read and written through
- **hands-off** `TOOL-dLinkedLibrary-41` — `iter_family`, whose depth origin unit 41 pins with a family case (id 4)
- **hands-off** `TOOL-dLinkedLibrary-43` — `region.py --census`, whose predicate unit 43 states and whose population it completes; this unit's ledger answers AC8 citing it (id 20)
- **hands-off** `TOOL-dLinkedLibrary-45` — `find_pair` and `splice_region`, through which unit 45 re-points govkit's `find_block` (id 30)
- **hands-off** `TOOL-dLinkedLibrary-52` — `splice_region`, which unit 52 makes refuse a body holding its own marker (id 78)
- **hands-off** `TOOL-dLinkedLibrary-54` — `region_sh`, the block unit 54 carries inline in `tools/check-microformats.sh` (id 3 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-56` — `region_nth`, which unit 56 wraps in its own parity-gated block for `tools/run-gates/run-gates.test.sh` (id 17 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-64` — `region_py` and the MALFORMED prefix test, which unit 64 applies to `find_block` and `splice_region` (ids 32, 33 of the spec audit of units 37 to 53)

## 4. Design

### The population

The query is the two commands below, run over the tracked tree; a hit inside `tools/lib/region.*` or
inside a `region_py`, `region_sh`, `gen_region_awk` or `region_js` block is the factory, not a site.

```bash
# Python and JavaScript: a module-level marker constant, a string opening `<!--` or `#`, used as the
# argument of a string method (find, rfind, index, count, split, startswith, endswith, partition,
# indexOf) or as an operand of `in`, `not in` or `==` — read with `ast` for Python, a regex for JS.
git grep -nE "^[A-Z_]*(OPEN|CLOSE|BEGIN|END|MARK)[A-Z_]*(, [A-Z_]+)? *= *['\"](<!--|#)" -- 'tools/*' 'skills/*'
# Shell and awk: a marker test written `index(ln, o) == 1`, a `GEN_REGION_AWK=` assignment, and a
# `>>> ` opener read by a regex.
git grep -nE "index\(ln, ?[oc]\) ?== ?1|^GEN_REGION_AWK=|\^# >>> |\(\?:#\|//\) >>> " -- 'tools/*' 'skills/*'
```

Its reading at base `5fede642` was eighteen sites (PINNED). Re-read at HEAD `fd5fefa1`, each site
cited by symbol or by blob-pinned line and its contract verified there, the table is unchanged in its
sites but for the memory-tree row, whose predicate moved into `tree_lib.py`, and one sibling reader
of `roles_lib.py`'s that the query now returns. At HEAD the two commands return 34 files (DERIVED by
the two commands above; 20 at `5fede642`): the table's files among them, every other hit one §3
hands to `TOOL-dLinkedLibrary-43`.

| Site | Contract today | Re-pointed to |
|---|---|---|
| `tools/memory-tree/tree_lib.py#check_marker_line`, shared by `tools/memory-tree/gen_build_index.py#apply_region`, `tools/memory-tree/gen_build_index.py#_marker_index` and `routed_commits.py` | column 0, one CR, one pair, order | `is_marker_line`, `splice_region`, `find_pair` |
| `tools/playbook/render_playbook.py#build_region` | substring count, no order check | `find_pair` and `splice_region`; an absent pair still appends |
| `tools/playbook/render_playbook.py#run_charter_scope`, its `REGION_MARKER_RE.split` (`tools/playbook/render_playbook.py@f27046bb:4219`) | a regex split around the pair | `find_pair`, the text outside it |
| `tools/playbook/render_playbook.py#check_one_line_regions` | `.strip()`, so indented; nesting refused | `iter_regions` |
| `tools/playbook/render_playbook.py#check_fences`, `tools/playbook/render_playbook.py#remove_fenced` | a regex over `kit:` and `when:`, whitespace tolerated, one stack | `iter_family` over both families |
| `tools/roles/check_roles.py@9559d38b:258` (`REGION_OPEN`), `tools/roles/check_roles.py#check_catalogue_region`, the write in `tools/roles/check_roles.py#check_roles` (:1006 to :1009) | first `str.find`, no doubled check | `read_region`, `splice_region` |
| `tools/roles/roles_lib.py#parse_charter`, its `PLAYBOOK_OPEN` slice | `find` and a count of one, else the whole text | `find_pair`; no pair keeps the whole text, a malformed pair is a `RolesError` |
| `tools/roles/roles_lib.py#parse_charter`, its `PRACTICES_OPEN` slice | `in`, `.index` | `read_region` |
| `tools/roles/roles_lib.py#extract_microformat_shapes` | `in lines`, `lines.index` | `read_region` |
| `tools/runlog/prose.py#read_charter_shapes` | `in lines`, `lines.index`, no CR | `read_region` |
| `tools/govkit/selftest.py#scan_hold_region` | substring in a line, indented and labelled markers | `find_pair` with the indented marks, `labelled=True` |
| `tools/codebase-map/map_lib.py#_INSTALL_MARKER_RE` | `^\s*(?:#\|//) >>> name`, openers only | `iter_family` over the `# >>> `/`# <<< ` and `// >>> `/`// <<< ` families |
| `tools/drift-audit/drift_report.py#build_readme_mechanism_drift`, its `_GEN_MARK` cut | the first line opening `<!-- gen:` | `iter_family`, the first span's open line |
| `tools/unattended/check-unattended.sh` `region`, the `kickoff_region` block (`@d72f2165:416` to :423) | the canonical, column 0, exit 3 | the `region_sh` copy |
| `skills/session-kickoff/manifest-check.sh@2f7a616a:3668` to :3675 | a parity copy of it | the `region_sh` copy |
| `tools/unattended/unattended.sh#region`, `tools/unattended/unattended.sh#splice` | a near-copy outside any marker, so parity never saw it | the `region_sh` copy |
| `tools/unattended/lib-unattended.sh@0405c6bb:1276` (`GEN_REGION_AWK`) | a regex family strip, unanchored at the end | the `gen_region_awk` copy |
| `tools/lib/resolve-python.test.sh@15057afb:637` (`blk`) | a prefix regex over the `# ` and `// ` leaders, the k-th block | `region_nth`, sourced from `tools/lib/region.sh` |
| `tools/hooks/format-guard.js#readCharterShapes` | `indexOf` of an exact line, close after open | `readMarkerRegion` |

### The factory, in one place

```python
# >>> region_py -- canonical copy: region.py in the gov lib dir (byte-identical; gated)
class RegionError(ValueError): ...
def is_marker_line(line, mark, labelled=False): ...      # one trailing CR stripped, then == mark,
                                                          # or startswith(mark + " ") when labelled
def find_pair(lines, open_mark, close_mark, labelled=False): ...   # -> (o, c) or RegionError
def read_region(text, open_mark, close_mark, labelled=False): ...
def splice_region(text, open_mark, close_mark, body, labelled=False): ...
def iter_regions(text, open_mark, close_mark, labelled=False): ... # -> [(o, c), …]
def iter_family(text, families): ...   # families: [(open_lead, close_lead, tail | None), …]
                                        # -> [Span(family, name, open, close, depth), …]
# <<< region_py
```

The factory exports no marker constants. Shared interface I14 proposed `REGION_OPEN` and
`REGION_CLOSE` in `region.py`; a default pair would be a guess at every caller's markers, so the two
names stay what the clause uses them for, each consumer's own constant pair
(`tools/playbook/render_playbook.py@f27046bb:334`, `tools/roles/check_roles.py@9559d38b:258`), and the
census query reads them. I14's `apply_region(text, open, close, body)` is spelled `splice_region` here:
`tools/memory-tree/gen_build_index.py#apply_region` already exists with another signature, which the
marker-contract suite calls, and a factory name equal to it would shadow it where `gen_build_index.py`
imports the factory from `tree_lib`; `splice_region` also matches the shell twin's `splice`.

`tail` pins what follows the name: `" -->"` for the HTML-comment families, `None` for the copy
families, whose openers carry a free label. A Python consumer that already defines one of these names
is refused by the census, so the block never shadows a local; at HEAD `fd5fefa1` no tracked file
under `tools/` or `skills/` defines any of them
(`git grep -nE "def (read_region|splice_region|find_pair|iter_regions|iter_family|is_marker_line)\b" -- tools skills`
prints nothing).

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `tools/lib/region.py`, `tools/lib/region.sh`, `tools/lib/region.js` | canonical files | none |
| `RegionError`, `is_marker_line`, `find_pair`, `read_region`, `splice_region`, `iter_regions`, `iter_family` | Python | `py.function`, asked at the pass |
| `region_nth` | shell function | `sh.function`, asked at the pass |
| `readMarkerRegion` | JS function | `js.function`, asked at the pass |
| `region_py`, `region_sh`, `gen_region_awk`, `region_js` | parity stems | none |
| `--census` | flag of `region.py` | none |

### Migration

None for data. A malformed marker a lenient reader accepted today is refused after the re-point, naming
the marker and the rule. The census and AC6 run each re-pointed reader over every tracked file it reads
at the pass, so a refusal the tree would meet is found by the build, not at an adopter.

### Rollout

The factory and its parity rows first, then the re-points kit by kit, each commit leaving the parity
suite green. Live at landing.

### Files touched (estimate)

- `tools/lib/region.py`, `tools/lib/region.sh`, `tools/lib/region.js`: S2 to S4, S7
- `tools/lib/resolve-python.test.sh`: S5 and the census arm
- `tools/memory-tree/marker-contract.test.sh`: S8
- `tools/memory-tree/tree_lib.py`, `tools/memory-tree/gen_build_index.py`: S6
- `tools/playbook/render_playbook.py`: S6
- `tools/roles/check_roles.py`, `tools/roles/roles_lib.py`: S6
- `tools/runlog/prose.py`: S6
- `tools/govkit/selftest.py`: S6
- `tools/codebase-map/map_lib.py`: S6
- `tools/drift-audit/drift_report.py`: S6
- `tools/unattended/check-unattended.sh`, `tools/unattended/unattended.sh`, `tools/unattended/lib-unattended.sh`: S5, S6
- `skills/session-kickoff/manifest-check.sh`: S5, S6
- `tools/hooks/format-guard.js`: S6

### Alternatives rejected

- **A conformance suite and no shared code**, today's choice in `marker-contract.test.sh`'s header: it
  proves four readers agree and leaves eleven others outside it; the parity rows make a shared function
  legal across kits, which is the reason the header gave for not having one.
- **Python only, the shell and JS readers left as they are.** The three awk copies are the contract's
  origin and the copy whose absence once truncated a run-state file; leaving them outside the factory
  keeps two spellings of one predicate.

## 5. Production-readiness checklist

- security — `splice_region` is the write half: it refuses a malformed pair before writing, so a
  doubled or transposed marker can no longer truncate a file in any of the readers that used to accept
  one (`build_region`, `check_roles`' write).
- perf / scale — one pass over the lines per call, as each reader does now; the census reads the tracked
  tree once.
- error / empty / loading states — every refusal names the marker and the rule broken; an absent pair is
  `RegionError` where a reader had a fallback, and the reader keeps its fallback by catching it.
- observability — the census prints each site outside the factory and a count line.
- risks — a reader that tolerated an indented or doubled marker now refuses it; AC6 runs each over the
  tree first. The unattended kit's suites are waived for this landing (README rule 8), so the
  `unattended.sh` and `check-unattended.sh` re-points are observed by AC7's probe, not by those suites.
- testing — AC1 to AC8 by a pass; the arms of §7 at the close.
- migration — §4.
- user docs — no page under `help/` covers marker regions.

## 6. Acceptance criteria

- **AC1** — When a probe feeds the ten contract-1 cases of the marker-contract suite to `region.py`'s
  `read_region`, to `region.sh`'s `region` and to `region.js`'s `readMarkerRegion` by a probe of the
  three files, each accepts the `column-0` case and refuses the other nine, and the three agree on
  every case.
  Red when: any twin accepts an indented, trailing-text, unpaired, reversed or doubled pair.
- **AC2** — When `python -c "import sys; sys.path.insert(0, 'tools/lib'); import region; …"` calls
  `iter_family` over a text with `<!-- gen:a -->`, `<!-- gen:b -->`, `<!-- /gen:b -->`,
  `<!-- /gen:a -->`, it returns two spans, `b` at depth 2; over the same text with the two closes
  swapped it raises `RegionError` naming the crossed pair; over an orphan `<!-- /gen:c -->` it raises
  naming the orphan.
  Red when: a crossed, orphan or unclosed family marker is returned as a span.
- **AC3** — When `splice_region` is called over a text whose open marker appears twice, it raises and the
  input is not written; with one pair it replaces only the slice, both markers kept byte for byte.
  Red when: a doubled pair is spliced, or a byte outside the slice moves.
- **AC4** — When `region_nth '# >>> region_py' '# <<< region_py' 1 <file>` from `region.sh`
  prints the block of the canonical and of every copy the parity discovery finds, all are byte-identical,
  and after a one-byte edit inside the `region_js` block of a scratch copy of `format-guard.js` the
  JavaScript comparison differs; `git grep -n "kickoff_region" -- tools skills` prints nothing.
  Red when: a copy differs from its canonical, a JS copy is not found by the discovery, or the old stem
  survives.
- **AC5** — When `GEN_REGION_AWK` from `tools/unattended/lib-unattended.sh` and `iter_family` strip the
  same README carrying the nested `build-index` and `build-units` pairs, both leave the same authored
  lines; a gen marker carrying trailing text is kept as content by the strip and refused by
  `iter_family`, the one difference the case table pins.
  Red when: the two strips disagree on a well-formed README.
- **AC6** — When each re-pointed Python reader runs over the tracked files it reads at the pass —
  `python tools/memory-tree/gen_build_index.py --check`, `python tools/roles/check_roles.py`,
  `python tools/playbook/render_playbook.py --check`, `python tools/codebase-map/gen_map.py --check` —
  each exits as it did at base, and `scan_hold_region` returns the same `(sites, unmarked, explicit)` over
  `tools/govkit/govkit.py` as at base.
  Red when: a re-pointed reader refuses a file the tree holds, or a verdict moves.
- **AC7** — When a probe slices the `region_sh` block out of `tools/unattended/unattended.sh`,
  `tools/unattended/check-unattended.sh` and `skills/session-kickoff/manifest-check.sh`, sources each
  alone in a fresh `bash`, and calls its `region` over a fixture README holding the units pair, all three
  print the same slice, and each exits 3 over the same README with the pair reversed.
  Red when: a copy differs from the canonical, or one exits 0 on a reversed pair.
- **AC8** — When `python region.py --census`, run from `tools/lib`, runs at the pass tip, it prints `region census —
  0 site(s) outside the factory` and exits 0; over a scratch copy of the tree with one planted
  `FOO_OPEN = "<!-- foo -->"` and a `text.find(FOO_OPEN)` in a tool module, it exits 1 naming that line.
  Red when: the planted parser is not found, or a site of §4's table is still outside the factory.
  figure: DERIVED at the pass; eighteen sites at `5fede642`.

## 7. Gates

`python resolver (behaviour + inline parity + idiom ban)` · `marker contracts` · `manifest-check self-test` · `spawn-guard self-test` · `scratch-guard self-test` · `format-guard self-test` · `routed-commits selftest` · `pre-push run-log line` · `verifier fan-out self-test` · `tier2-review self-test` · `review-join self-test` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `recall floor arms` · `drift-audit selftest` · `runlog selftest` · `run-gates run-log line` · `hook destinations self-test` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `playbook render selftest` · `policy fixtures` · `roles catalogue` · `unattended kit gate` · `build-index selftest` · `kit version markers` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `unattended-build self-test` · `leak shapes (every leftover ends within its bound)`

New arm: tools/lib/resolve-python.test.sh · covers AC4 AC8 · the four new parity rows and the census, the failing cases a one-byte edit in the `region_js` copy and a planted marker find outside the factory · none

New arm: tools/memory-tree/marker-contract.test.sh · covers AC1 AC5 · the factory's three twins and the family cases, the failing case a twin accepting a reversed pair · none

## 8. Open questions

- **F1 — Which contract do the disagreeing readers settle to?** Options: (a) the generator's and the
  awk readers' column-0 exact line, one CR, one pair, close after open, a marker-prefixed line refused,
  with a `labelled` admission for the two marker shapes that carry a label (govkit's hold markers and the
  canonical-copy openers); (b) the substring readers' leniency, so no reader's verdict moves; (c) (a)
  with indentation tolerated. (b) keeps the doubled-marker truncation `marker-contract.test.sh`'s header
  records, a veto-3 widening of a write surface. (c) re-admits the indented marker the case table refuses
  because a reader rewrote a line the author wrote. (a) is the table every awk reader already passes.
  Recommendation (a). Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes:
  none
- **F2 — Does the factory serve family readers and repeated regions, or single pairs only?** Options:
  (a) single pairs only, the family and repeated readers left outside; (b) `iter_regions` and
  `iter_family` beside the pair functions. The register's five include `map_lib.py`'s opener scan and
  `resolve-python.test.sh`'s `blk`, which read families and repeated blocks, so (a) leaves two of the five
  the clause names unre-pointed (veto 1). Recommendation (b). Rung 1, the clause's "the register's five".
  RESOLVED (agent, 2026-10-26, delegated): (b). widens: none · relaxes: none
- **F3 — How is `GEN_REGION_AWK` re-pointed when another kit reads its text?** `deviation_join.py`
  reads exactly one single-line `GEN_REGION_AWK='…'` assignment from the unattended library
  (`tools/memory-tree/deviation_join.py#read_gen_region_awk`). Options: (a) the assignment becomes the factory's `gen_region_awk`
  block, copied into the library under a parity row, so its reader is untouched; (b) the strip moves into
  a shell function and `deviation_join.py` calls the Python `iter_family`, a change to a parent build's
  instrument design (P0.1 row 8a); (c) it stays outside the factory. (c) fails the clause's "every region
  parser" (veto 1); (b) changes dTrueNorth's join for no gain (a) lacks. Recommendation (a), its two
  patterns end-anchored so a trailing-text marker reads as content, as AC5 pins. Rung 3. RESOLVED
  (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F4 — Is the JavaScript reader in the population?** `format-guard.js` holds the microformats pair as
  `FENCE_OPEN`/`FENCE_CLOSE` and slices by `indexOf`. Options: (a) a JS twin with a `region_js` parity
  row, `blk` reading the `//` leader `map_lib.py`'s scan already reads; (b) leave it, the parity table
  being `#`-only at base `5fede642`. (b) leaves a marker-pair find the query returns (veto 1). Recommendation (a).
  Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none. At HEAD `fd5fefa1`
  `blk` and the copy discovery already read the `//` leader (TOOL-dWitnessedBar-26 S4), so (a) adds the
  row alone (S5).
- **F5 — Is the census a standing arm or a one-time probe?** Options: (a) a probe AC8 runs once; (b) an
  arm of the parity suite that already grades the factory's copies. (a) lets the next hand-rolled
  `str.find` of a marker pass every gate, the class the charter's `[class]` rule names; (b) is the same
  mechanism as S5, the factory's parity over its population. Recommendation (b). Rung 3. RESOLVED
  (agent, 2026-10-26, delegated): (b). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 18, gap-mem-33, the brief's I14, and scout
  B's row 18, every site re-read at base `5fede642` and four more found by the query of §4.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-41, TOOL-dLinkedLibrary-43, TOOL-dLinkedLibrary-45, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-54, TOOL-dLinkedLibrary-56, TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-4 · 2026-12-03 · §4 Files touched · §7 · the leg line names `spawn-guard self-test` for `agent-cap self-test`, the leg TOOL-dBoundRoles-25 renamed when it retired `agent-cap.js`, and gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `branch-guard self-test` and `unattended-build self-test`, whose guards `tools/unattended/unattended.sh`, `tools/memory-tree/check-memory-hygiene.sh` and `tools/roles/roles_lib.py` trip; Files touched re-points `KIT_AGENT_CAP_VERSION` at `tools/hooks/scratch-guard.js`, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-5 · 2026-12-04 · §1 · §2 S1 S3 S5 S6 S8 S9 · §3 · §4 The population, the factory, Files touched · §7 · §8 F3 F4 · §10 · S9 is dropped and §3 says why: `tools/push-main.sh`'s head comment (TOOL-aMendedFleet-65) mints kit versions at landing through `tools/govkit/govkit.py#cmd_mint`, so `tools/govkit/govkit.py`, `tools/hooks/scratch-guard.js`, `tools/runlog/runlog_lib.py` and `tools/memory-tree/check-memory-hygiene.sh`, edited for their version constants alone, leave Files touched and `branch-guard self-test` leaves §7, which gains `leak shapes (every leftover ends within its bound)`, whose guard `skills/session-kickoff/manifest-check.sh` trips; `kit version markers` stays, an unguarded leg every change trips; every code claim is re-read at HEAD `fd5fefa1` and cited by symbol or blob-pinned line: `check_marker_line` moved to `tools/memory-tree/tree_lib.py`, so S6 carries the memory-tree block there and Files touched gains it, S8 re-points the suite's `[CR tolerance @source]` arm, `blk` and the copy discovery already read the `//` leader so S5 drops that edit, the table gains `roles_lib.py`'s `extract_microformat_shapes`, and the query's other HEAD hits are §3's hand-off to TOOL-dLinkedLibrary-43, by the brief 2026-12-04-prompt-TOOL-dLinkedLibrary-18-revision-brief, rows none.

## 10. Reuse audit

The seams extended are the awk `region` and `splice` contract (the `kickoff_region` block,
`tools/unattended/check-unattended.sh@d72f2165:416` to :423, and `tools/unattended/unattended.sh#region`
and `tools/unattended/unattended.sh#splice`), the memory-tree kit's one marker predicate
`tools/memory-tree/tree_lib.py#check_marker_line` and the generator's
`tools/memory-tree/gen_build_index.py#apply_region`, the case table that pins them
(`tools/memory-tree/marker-contract.test.sh@70fd8369:198` to :207), and the canonical-copy route with
its parity table (`PARITY_ROWS`, `tools/lib/resolve-python.test.sh@15057afb:461` to :517, graded by
`blk` and the copy discovery at :637 to :657), which `compare_base_py` and `health_log_py` already
travel. `python tools/codebase-map/reuse_lookup.py "read the lines between an opening and a closing
marker line and refuse a doubled or reversed pair"` ranked name stems (`read`, `read_text`, a test
helper `pair`, `read_conf`), none a region reader; scout B's runs found `region` in
`check-unattended.sh`, `apply_region` in `gen_build_index.py`, `marker_pair` in `govkit.py` and
`check_gen_region_only` in `lib-unattended.sh`, and missed the rest, so the population of §4 comes from
the query, not the lookup. Scout B's table placed `kickoff_region`'s canonical in
`check-unattended.sh` (verified at base `5fede642`) and did not list `run_charter_scope`'s split,
`check_fences`, `remove_fenced` or `iter_regions`' need in `check_one_line_regions`, which §4 adds.
The recall query returned scout B's row 18, TOOL-aMouldedFolio-4 (the unit that proved one contract
across four readers and wrote the case table S1 adopts) and TOOL-aPromptedMandate-14 (the open-coded
copy that survived beside them), which is the recurrence S7's census closes.

Recall terms used: `python tools/memory-recall/query.py "one shared reader for marker-delimited regions across shell python and javascript" --terms "region marker pair REGION_OPEN REGION_CLOSE apply_region kickoff_region parity canonical copy marker-contract column-0"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@cd364d62ccfd class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@cd364d62ccfd class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-18 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-3-prompt-writer.md]
