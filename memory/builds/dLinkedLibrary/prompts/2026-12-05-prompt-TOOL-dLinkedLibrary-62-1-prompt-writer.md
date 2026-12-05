**Serves:** log TOOL-dLinkedLibrary-62
**Caused-by:** TOOL-dLinkedLibrary-62

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-62

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-62 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-1-prompt-writer.md role-sha=05124eca6a8e task-sha=c3ffc5672a93 -->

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
- unit: TOOL-dLinkedLibrary-24 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-62`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:1436e8f90aed class=claimed -->

Frame the rev-2 revision of TOOL-dLinkedLibrary-62: re-ground the owned-row reader rule on the spec_ids ownership set, the reader spellings and the selftest case list unit 48 built in annotations.py, state the docstring and README text this unit narrows, and re-cite every bare line citation.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:92d1f764bdee class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-24 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-62`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-revision-brief.md@b930ab9c876f class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-revision-brief.md@b930ab9c876f class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-62.md` (rev-1, base
`5fede642`) so it can be built as written at HEAD. The unit it repairs, TOOL-dLinkedLibrary-48, is CLOSED
at `5cd929022`, and its precondition TOOL-dLinkedLibrary-12 is CLOSED too. The defect still holds at HEAD:
`tools/memory-tree/annotations.py#read_marker_words` sets a `{prefix}/` reader the tree does not track as
`absent` with no owner test, and `#check_marker_words` prints `not installed` for every absent row. Fold
each item below, and re-read every other claim the spec makes about code at HEAD. Settle each fork under
the delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
principle.p18), and record it as an §8 item RESOLVED (agent) with its fork record. The status stays
`DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-revision-brief.md@b930ab9c876f class=claimed -->

```
- **G1 — the ownership test as unit 48 built it.** "Owned" is no longer "names a unit of a build whose
  folder this repository holds". It is membership in the set `gen_build_index.spec_ids` returns,
  computed inside `tools/memory-tree/annotations.py#check_marker_words` and only on a run whose `stale`
  list is non-empty. Restate S1 and the §4 verdict table against that: the one owned set both the
  appears-nowhere grade and the absent-reader grade read, and when it is computed now that an absent
  reader also needs it.
- **G2 — the reader spellings as unit 12 built them.** An untracked repository-path reader is already
  refused for every row, owned or not (`#read_marker_words`); only a `{prefix}/` reader can read
  `not installed`. Narrow S2 and S3 to the `{prefix}/` spelling, and say where the owned-row refusal
  line is emitted, since `read_marker_words` holds no owner set.
- **G3 — the selftest as built.** `tools/memory-tree/annotations.py#run_selftest` holds its cases as
  one list of tuples over a `clean` tree, with a scratch spec that makes `TOOL-dLinkedLibrary-12` owned
  in the `never-written` cases. Restate AC1 and AC2 against that list: name the new cases, the files
  and conf each lays over `clean`, and say whether the existing `untracked-prefix-reader` and
  `adopter-memory-tree-only` cases keep their expected lines unchanged, and why.
- **G4 — the docs this unit owes.** The module docstring of `annotations.py` and the registry paragraph
  of `tools/memory-tree/README.md` state `not installed` with no owner condition, and both carry a
  "WHAT IT DOES NOT CHECK" clause that names this unit as the one that lifts it. Restate S4 and AC3 so
  both texts state the two rows and that clause is narrowed. Read what the `docs` leg checks, and say on
  §5's user-docs line whether a `help/` page is owed.
- **G5 — every other code claim.** Re-cite each bare `:NNN` (the spec-12 and backlog.py citations
  among them) as `path#symbol` or blob-pinned. Read which guard each touched file trips in
  `tools/gate-legs.json` and make §7's leg line match. Touch no `KIT_*_VERSION` constant and no
  `gov:kit` marker: the lander mints versions (`tools/push-main.sh` head comment, TOOL-aMendedFleet-65).
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-2 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-revision-brief.md@b930ab9c876f class=claimed -->

```
- The spec is at rev-2, with a §9 line naming G1 to G5 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-62` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-revision-brief.md@b930ab9c876f class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: `lexicon.py
--suggest` for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check
pinned-facts` over the revised spec. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):`
exactly, outside any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> ·
admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-revision-brief.md@b930ab9c876f class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-48 and -12 included: they are CLOSED.
- Re-opening a resolved fork beyond what G1 to G5 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-62.md@46ae20a0e839 class=claimed -->

```
# TOOL-dLinkedLibrary-62 — an unresolved reader stays red on a row this repository's own builds own; only rows owned outside read `not installed`

**Status:** DEFERRED · rev-1 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 5 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-20 |
| [2026-10-27-build-TOOL-dLinkedLibrary-62-deviation-621.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-62-deviation-621.md) | deviation | — |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-20 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-62-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-revision-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-64 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 37 to 53
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md`) confirmed
finding **id 26 at HIGH**, report item **H6**. No other id shares the item.

`TOOL-dLinkedLibrary-48` S1 makes any `reader` that resolves to nothing read `not installed` and exit 0,
in every tree, gov's own included: its verdict table's row `| any | no | any | any | not installed,
announced |` has no owner condition. Its S2 splits rows by owner only for the "appears nowhere"
direction. `TOOL-dLinkedLibrary-12` S1 refuses a `reader` that is not a tracked path and its AC4 expects
exit 1, and spec 48 never amends that criterion. So in gov a reader deleted or renamed, which unit 3
does to files in this very build, prints one announcement line, the unguarded `annotations` leg stays
green, and the registry certifies readers that no longer exist.

This unit applies 48's owned-row rule to the reader too: for a row whose `owner` names a unit of a build
this repository's memory root holds, an unresolved reader is red as unit 12 S1 says; only a row owned
outside the repository reads `not installed`. It repairs `TOOL-dLinkedLibrary-48` and builds one step
after it (order 5).

## 2. Scope (IN)

- **S1** — One ownership test. `annotations.py` derives a row's ownership once, `owned` when its `owner`
  names a unit of a build whose folder `<memory root>/builds/<slug>/` this repository holds, and both
  `TOOL-dLinkedLibrary-48`'s S1 and S2 read that one result. Observed by AC1 and AC2.
- **S2** — The owned row's reader. Where a row is `owned` and its `reader`, neither `none` nor resolved
  through the install by 48's S1, resolves to nothing, `check --only markers` exits 1 naming the row and
  the reader, `TOOL-dLinkedLibrary-12` S1's refusal; no `not installed` line is printed for it. Observed
  by AC1.
- **S3** — The row owned outside. Where a row is not `owned`, an unresolved reader reads `not installed`
  and is announced as 48's S4 states, exit 0. Observed by AC2.
- **S4** — The verdict table. The row of 48's §4 table `| any | no | any | any | not installed, announced
  |` is read, from this unit on, as two rows: owned and unresolved, red; owned outside and unresolved,
  `not installed`. The table in `tools/memory-tree/README.md`'s registry paragraph, which 48's §5 adds,
  states the two. Observed by AC3.

## 3. Non-goals (OUT)

- The resolution itself through `resolve_kit_dir`: `TOOL-dLinkedLibrary-48` S1, unchanged.
- The "appears nowhere" and "unregistered" directions: 48's S2 and S3, unchanged.
- The registry's rows and their owners: `TOOL-dLinkedLibrary-12`'s and the units that add rows.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-48` — S1's `not installed` reading and S2's owned-row split, which this unit's S1 joins and S2 narrows (id 26)
- **consumes-from** `TOOL-dLinkedLibrary-12` — S1's refusal of a reader that is not a tracked path and its AC4, which S2 keeps live for owned rows (id 26)

## 4. Design

### Evidence

- `TOOL-dLinkedLibrary-48` §4 "The verdicts after S1 and S2": the `not installed` row carries `any` in the
  owner column.
- `TOOL-dLinkedLibrary-12` S1 (its spec :36-41) and AC4 (:197-199): an untracked reader exits 1 naming the
  row.
- `TOOL-dLinkedLibrary-48` S2: "owned" is a row whose `owner` names a unit of a build whose folder this
  repository's memory root holds.

### The verdicts after S2 and S3

| Row owned here | Reader resolves | Verdict |
|---|---|---|
| yes | yes | graded as 48 states |
| yes | no | red: the reader names nothing, unit 12 S1 |
| no | yes | graded as 48 states |
| no | no | `not installed`, announced |

### Files touched (estimate)

- `tools/memory-tree/annotations.py`: S1 to S3, and the `owned-reader-gone` and `owned-outside-reader-gone`
  selftest cases
- `tools/memory-tree/README.md`: S4's two rows

### Alternatives rejected

- **A standing arm in gov that greps every reader path.** It duplicates the check S2 makes live, and a
  second reader of one registry can disagree with the first.
- **`not installed` kept everywhere, with 48's AC1 run at every pass.** AC1 is a one-time observation;
  a criterion is not a gate.

## 5. Production-readiness checklist

- security — read-only.
- perf / scale — one ownership test per row, already computed for 48's S2.
- error / empty / loading states — an owned row's missing reader exits 1 naming both; an adopter's rows
  owned outside keep their announcement.
- observability — the refusal names the row's word, its reader and its owner.
- risks — a gov unit that deletes a reader must edit its row in the same pass; the leg tells it so.
- testing — AC1 and AC2 by the module's `--selftest` scratch tree, unit 12's harness, since the
  `--fixture --plant` flags are minted by `TOOL-dLinkedLibrary-4` at order 12.
- migration — none.
- user docs — none under `help/`: `tools/memory-tree/README.md`, S4.

## 6. Acceptance criteria

- **AC1** — When `python annotations.py --selftest` runs, its `owned-reader-gone` case,
  `check --only markers` over the selftest's scratch tree with a registry row owned by a unit of a build
  that tree's memory root holds and its `reader` file deleted, sees exit 1 naming the row and the reader
  and no `not installed` line for it, and the selftest prints the case `ok`.
  Red when: an owned row's missing reader reads `not installed`.
- **AC2** — When the same `--selftest` run reaches the `owned-outside-reader-gone` case, the same row
  owned by `TOOL-dElsewhere-1`, the check exits 0 printing `not installed` for it; and
  `TOOL-dLinkedLibrary-48`'s `adopter-memory-tree-only` case, wherever that unit's pass hosts it, stays
  green.
  Red when: the adopter envelope reds on a reader its install never received.
- **AC3** — When `grep -n "not installed" tools/memory-tree/README.md` runs, it prints the two rows of S4.
  Red when: the README states `not installed` with no owner condition.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/annotations.py · covers AC1 AC2 · the `owned-reader-gone` and `owned-outside-reader-gone` selftest cases, the failing case staged by 48's rev-1 `not installed` for every row · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 12 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 37 to 53, id 26 (HIGH, item
  H6).

## 10. Reuse audit

The seam extended is `TOOL-dLinkedLibrary-48`'s owned-row test in `tools/memory-tree/annotations.py`,
derived once and read by both directions, and its reader resolution through `resolve_kit_dir`
(`tools/memory-tree/backlog.py@0ed0e6c1:1758`). `python tools/codebase-map/reuse_lookup.py "resolve a marker word
reader through the install receipt"` ranked `read`, `read_text`, `resolve` and `resolve_kit_dir`; the
last is the resolution 48 already calls, and none tests a row's owner, so no existing seam fits beyond
the check being narrowed.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding repair a spec-audited unit at the next order step" --terms "spec-audit promoted high finding repairs order inline parity block tree-kill witness before-image"`
```

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@2cbf729d92d0 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@2cbf729d92d0 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-24 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-1-prompt-writer.md]
