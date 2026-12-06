**Serves:** log TOOL-dLinkedLibrary-39
**Caused-by:** TOOL-dLinkedLibrary-39

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-39

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-39 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-39-1-prompt-writer.md role-sha=05124eca6a8e task-sha=da6311738d74 -->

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
- unit: TOOL-dLinkedLibrary-4 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-39-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-39`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:f252af1ccce9 class=claimed -->

Revise unit 39 to rev-3 against the tree and unit 4 rev-7: re-verify its consumed names on unit 4's feature arm and summary, unit 1's proposal listing and the proposals unit 19 files per part, and re-spell every anchor string to the full tag unit 4 settled.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:3125f2ca92a4 class=witnessed -->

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
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-4 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-39`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-39-alignment-brief.md@cfad8e91cbd5 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-39-alignment-brief.md@cfad8e91cbd5 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-39.md` (rev-2) to rev-3 so its build pass
can build it as written against the tree at `88e32930e` and against TOOL-dLinkedLibrary-4 at rev-7, which builds now.
Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as an
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-39-alignment-brief.md@cfad8e91cbd5 class=claimed -->

```
- **R1 — its producers landed or moved after rev-2.** TOOL-dLinkedLibrary-1 (rev-8), -19 (rev-8) and -38 (rev-3)
  are CLOSED, and TOOL-dLinkedLibrary-4 is at rev-7. Re-verify by symbol: unit 4's `check_feature_anchors(root, conf)`
  (its S8, whose entry-to-anchor direction grades accepted and proposed entries) and its summary line (S9); the
  proposal listing `tools/memory-tree/reuse_entries.py` prints (unit 1), named in S4; and the population of
  proposals `tools/codebase-map/dossier_move.py` files (unit 19), one per seam paragraph as a part `<feature>.<n>`
  (unit 38), whose count AC3 and S3 cite. A claim that diverges is an R item of its own.
- **R2 — unit 4's hand-off.** Unit 4 rev-6 settled the anchor string as the full tag `gov:feature feature.<name>`
  (its F8 (a)), and its S15 re-spells the anchor `run_propose_call` passes to that form. Re-spell every anchor
  string S1, S2 and S4 print or read, and restate the 82-proposal population in the form unit 4's S15 leaves it.
- **R3 — the section 8 forks F1 and F2.** Keep each resolution unless R1 or R2 voids its premise; one that changes is
  re-resolved with its options line.
- Re-verify every other claim the spec makes about current code at `88e32930e` and cite it as `path#symbol`; a
  claim that no longer holds is an R item of its own, named in the revision line. Name each hand-off change to the
  units its Edges block lists, in that line.
- List the items and this brief in the section 9 rev-3 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-39-alignment-brief.md@cfad8e91cbd5 class=claimed -->

```
- Unit 39 is at rev-3 with every item folded; its section 9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names, a name TOOL-dLinkedLibrary-4 rev-7
  mints excepted where the spec says it is unit 4's.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-39` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-39-alignment-brief.md@cfad8e91cbd5 class=claimed -->

```
Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-39-alignment-brief.md@cfad8e91cbd5 class=claimed -->

```
- Code. The builder runs after this.
- Any spec but unit 39.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-39.md@96b30d2ae4a0 class=claimed -->

```
# TOOL-dLinkedLibrary-39 — the anchor arm reds an accepted entry with no anchor line and lists a proposed one without red

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 13 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-39-deviation-391.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-39-deviation-391.md) | deviation | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 2 at HIGH**, report item **R3**. No other id shares the item.

`TOOL-dLinkedLibrary-4` S8 reds every `accepted` or `proposed` reuse entry whose `anchors` string no
line in the tree carries. `TOOL-dLinkedLibrary-19` (order 10) files 82 proposals, each with the anchor
`gov:feature <feature>`, and no unit writes a `gov:feature` line into code. So `TOOL-dLinkedLibrary-4`
AC11 cannot pass, and once `TOOL-dLinkedLibrary-7` lands the unguarded `annotations` leg every bar is
red until someone weakens the arm or writes 32 unscoped anchors.

A proposal is not yet an instruction (`TOOL-dLinkedLibrary-1` S3: only an accepted part renders into
work orders). This unit grades the entry-to-anchor direction on accepted entries only and lists each
proposed entry whose anchor no line carries, so the owner sees it before accepting. It repairs
`TOOL-dLinkedLibrary-4` and builds one step after it (order 13).

## 2. Scope (IN)

- **S1** — The entry direction. In `check_feature_anchors` (`tools/memory-tree/annotations.py`,
  `TOOL-dLinkedLibrary-4` S8), an `accepted` entry whose `anchors` string no line in the tree carries is
  red, as before. A `proposed` entry in that state prints `annotations: feature: <path>:0 · proposed
  <entry tag> · anchor gov:feature <name> not yet in the tree` and does not red. A `rejected` entry is
  not graded in this direction. Observed by AC1 and AC2.
- **S2** — The anchor direction, unchanged: every `gov:feature <tag>` line is named by an entry in any
  state (LR-6), a second line for one name reds, and an anchor in an unprofiled file reds. Observed by
  AC1.
- **S3** — The summary line counts the listed proposals:
  `annotations: feature: <n> rows · <k> findings · <p> proposed awaiting an anchor`, so a run over 82
  unanchored proposals reads as 82 waiting, never as a green count over them. Observed by AC2 and AC3.
- **S4** — The proposal listing. `reuse_entries.py`'s `proposed` listing (`TOOL-dLinkedLibrary-1` S3), the
  one the owner reads before `accept`, names under each proposal whose anchor no line carries
  `anchor not in the tree — accepting it reds the annotations leg until the line is written`.
  Observed by AC4.
- **S5** — The page. `help/annotations.md` (`TOOL-dLinkedLibrary-4` S12) says the entry-to-anchor
  direction binds an accepted entry and lists a proposed one. Observed by AC5.

## 3. Non-goals (OUT)

- Writing `gov:feature` lines for the 32 features: placing an anchor is the owner's act with the
  acceptance, and choosing a file per feature is a judgement no derivation makes.
- Proposing without `--anchor`: `TOOL-dLinkedLibrary-1` S1 requires the six `reuse` facts, `anchors`
  among them.
- The `notes` and `every-comment-ref` populations of the resolve arm: `TOOL-dLinkedLibrary-44`'s.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-4` — `check_feature_anchors` and its summary line, whose entry-to-anchor direction S1 narrows to accepted entries (id 2)
- **consumes-from** `TOOL-dLinkedLibrary-19` — the 82 proposals `dossier_move.py apply` files, each anchored `gov:feature <feature>`, the population AC3 runs over (id 2)
- **hands-off** `TOOL-dLinkedLibrary-64` — AC4's observation, which unit 64 re-points onto `accept` (ids 6, 20 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- `TOOL-dLinkedLibrary-4` S8 joins entries in any state for the anchor direction (LR-6) and
  `accepted` or `proposed` ones for the entry direction; its AC11 runs `check --only feature` over the
  tree after its pass.
- `TOOL-dLinkedLibrary-19` S3 proposes with `--anchor "gov:feature <feature>"`, and its §3 writes no
  anchor line.
- At base `git grep -n -E "gov:feature\b" -- tools skills .githooks` returns no line
  (`TOOL-dLinkedLibrary-4` §4 Evidence).

### The two directions after S1

| Entry state | Anchor line carrying its `anchors` | Verdict |
|---|---|---|
| `accepted` | none | red |
| `proposed` | none | listed, counted, not red |
| `rejected` | any | not graded |
| any | a `gov:feature` line no entry names | red (S2) |

### Files touched (estimate)

- `tools/memory-tree/annotations.py`: S1 to S3, and the plants of §6
- `tools/memory-tree/reuse_entries.py`: S4
- `help/annotations.md`: S5

### Alternatives rejected

- **Each dossier's anchor written by this unit or by unit 19.** A feature spans many files, and which
  one carries its single anchor is a judgement with no rule to derive it; 32 such lines would be
  anchors nobody chose.
- **Proposed entries graded and the arm left off the leg.** It turns the both-ways join off for every
  accepted entry too.

## 5. Production-readiness checklist

- security — read-only, as `TOOL-dLinkedLibrary-4` §5.
- perf / scale — the same join; one more state test per entry.
- error / empty / loading states — with no anchor and no entry the arm still prints `unarmed`.
- observability — every waiting proposal prints a line, and the summary counts them.
- risks — a proposal accepted with no anchor reds the leg; S4 says so before `accept`.
- testing — the plants of §6 under `annotations.py --selftest`.
- migration — none.
- user docs — `help/annotations.md`, S5.

## 6. Acceptance criteria

- **AC1** — When `python annotations.py --fixture --plant proposed-unanchored` runs
  `check --only feature` over a tree holding one proposed entry and no anchor line, it exits 0 printing
  the `proposed … not yet in the tree` line; `--plant accepted-unanchored`, the same entry accepted,
  exits 1 naming it.
  Red when: a proposal reds the arm, or an accepted entry with no anchor passes.
- **AC2** — When the plant `proposed-unanchored` runs, its summary line reads
  `0 findings · 1 proposed awaiting an anchor`.
  Red when: the waiting proposal is not counted.
- **AC3** — When `python annotations.py check --only feature` runs at this pass's tip, after
  `TOOL-dLinkedLibrary-19`'s proposals, it exits 0 and its summary counts every live proposal with no
  anchor line.
  Red when: an unanchored proposal reds the tree, or the count reads 0 over proposals that exist.
  figure: DERIVED at the pass from `read_reuse_entries`; 82 seam lines at `5fede642`.
- **AC4** — When `python reuse_entries.py proposed` runs over the plant `proposed-unanchored`, the
  proposal's block names `anchor not in the tree`.
  Red when: the owner's listing hides the missing anchor.
- **AC5** — When `grep -n "proposed" annotations.md` runs over the help page, it finds the sentence on the
  entry-to-anchor direction.
  Red when: the page says a proposed entry needs its anchor line.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/annotations.py · covers AC1 AC2 AC4 · the `proposed-unanchored` and `accepted-unanchored` plants, the failing case staged by grading `proposed` entries in the entry direction · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 4 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — How does the arm meet 82 unanchored proposals?** Options: (a) grade accepted entries only,
  listing proposed ones; (b) propose without an anchor; (c) write each feature's anchor. (b) fails
  `TOOL-dLinkedLibrary-1` S1's six required facts (veto 1); (c) writes 32 lines no rule places (veto 3, an
  unpriced write over product code). RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the one
  survivor. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 2
  (HIGH, item R3).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.

## 10. Reuse audit

The seam extended is `TOOL-dLinkedLibrary-4`'s `check_feature_anchors` over `compute_coverage`
(`coverage_join.py`, PLAY-dOrderedCharter-19 S9), which already reads each entry's state through
`read_reuse_entries`; S1 adds a state test, not a second join. `python
tools/codebase-map/reuse_lookup.py "count the parts of a feature's reuse entries"` ranked `counts` and
`measure_typed_counts`, neither a join over entry states, so no existing seam fits beyond the arm being
repaired.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
```

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@d0fd5776490d class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@d0fd5776490d class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-4 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-39-1-prompt-writer.md]
