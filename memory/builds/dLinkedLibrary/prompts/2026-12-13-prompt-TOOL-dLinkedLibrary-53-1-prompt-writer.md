**Serves:** log TOOL-dLinkedLibrary-53
**Caused-by:** TOOL-dLinkedLibrary-53

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-53

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-53 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-53-1-prompt-writer.md role-sha=05124eca6a8e task-sha=87729a67a35c -->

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
[memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-53-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-53`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:83d9afed9766 class=claimed -->

Frame unit 53's rev-5: which rows the brief's B1 keeps as observations, which gaps B2 to B4 leave to build, and whether retirement is a live fork

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:dbe56d4b1246 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-53`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-53-rev5-brief.md@4108281a4777 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-53-rev5-brief.md@4108281a4777 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-53.md` (rev-4) to rev-5 at the run
branch's head `e550e0966`, so its build pass builds only the gaps still open and observes each row against the tree
as it now stands. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-53-rev5-brief.md@4108281a4777 class=claimed -->

```
- **B1 — what already holds.** S5: `tools/memory-tree/marker-words.toml` holds the `legacy` row
  (TOOL-dLinkedLibrary-23, `213b6ea27`), and the `marker` row of `namespaces.toml` holds no `legacy` member, as the
  main loop observed when it retired TOOL-dLinkedLibrary-40 (`51efd6fa8`). S7: TOOL-dLinkedLibrary-5 is CLOSED at
  rev-5 and its section 7 leg line already carries `policy fixtures`, so S7's rev bump is owed by nobody. Restate
  both as observations kept, not builds.
- **B2 — S6 names a file that moved, and a class wider than its list.** `tools/dead-path-waivers.txt` does not
  exist; the waivers live in `memory/project/dead-path-waivers.txt`, which `tools/check-dead-paths.sh` reads.
  `bash tools/check-dead-paths.sh` exits 1 at `e550e0966`, and every carrier it names spells a basename
  TOOL-dLinkedLibrary-3 took out of the tree: the step program `tools/govkit/steps/retire_reuse_lookup.py`, the
  receipt fixture, `tools/govkit/registry.toml`, `help/reuse.md`, and also `tools/codebase-map/kit.toml`,
  `.governance/install.json`, `tools/memory-tree/check-memory-hygiene.sh`, its `.test.sh`,
  `tools/memory-tree/record-kinds.toml` and `tools/memory-tree/HYGIENE.template.md`, which S6's list omits (the
  carriers and their hit counts are DERIVED by that run). Re-run it, gate the class rather than the instance: each
  carrier the check names either keeps the name for a stated reason, with a waiver row, or is repointed at what
  replaced the file, and S6's criterion is that run exiting 0. The `WIRE-INTO-PROJECT.md` lines S6 cites by number no
  longer hold the harness files: find the passage by content, or drop the clause if none remains.
- **B3 — S8 is open.** `.gitattributes` holds no line for `memory/project/code-purpose-pending.txt` or
  `memory/project/code-purposes.tsv`.
- **B4 — S11 needs its observation re-checked.** `memory/guides/UNATTENDED-PROTOCOL.md` is larger than its row in
  `tools/template-size-highwater.txt` (both DERIVED: `wc -c` and the row), while `bash tools/check-template-size.sh`
  prints OK naming only the charter template. Read what that check measures for the guide before keeping S11's
  criterion, and say which it is.
- S1 to S4, S9 and S10 are observations: re-check each against `e550e0966` and keep, narrow or drop it, and keep F3's
  resolution as written.
- Update Files touched from B2 to B4. If B1 to B4 leave nothing to build, settle retirement as a fork under the
  delegated mandate and say so in section 1 and section 9: the main loop runs `--rescope`.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List B1 to B4 and this brief in the section 9 rev-5 line, with any Edges mirror moved.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-53-rev5-brief.md@4108281a4777 class=claimed -->

```
- Unit 53 is at rev-5; its section 9 rev-5 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-53` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-53-rev5-brief.md@4108281a4777 class=claimed -->

```
Run no gate leg, no suite and no bar beyond the checks above, save the read-only `tools/check-dead-paths.sh` and
`tools/check-template-size.sh` runs B2 and B4 name.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-53-rev5-brief.md@4108281a4777 class=claimed -->

```
- Code. A builder runs after this, or the unit retires.
- Any spec but unit 53, save an Edges mirror the revision moves, named in the return.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-53.md@afd9dfaeb933 class=claimed -->

```
# TOOL-dLinkedLibrary-53 — the records-and-observations half of the round-1 audit's minors: 11 findings closed by a criterion, a waiver row or a declaration

**Status:** DEFERRED · rev-4 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 27 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-53-deviation-531.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-53-deviation-531.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
50 MEDIUM and 14 LOW findings. `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` batches them, and they split into two disjoint write sets
by M6: `TOOL-dLinkedLibrary-52` takes the 53 that change built code, a kit file, a generated map artifact
or the decision log, and this unit the 11 that touch none of these.

This unit's findings, each its own scope item, by report id: MEDIUM 12, 26, 13, 16, 35, 43, 56, 76; LOW
10, 27, 57. Most close a criterion a unit wrote that cannot pass or cannot fail on a correct build: this
unit observes what that criterion meant to, and the unit's acceptance ledger answers the criterion
AMENDED, naming this unit and the item. It lands after every unit (order 27): its items land on several
units, so it repairs none in particular.

## 2. Scope (IN)

- **S1** — id 12, R21. `TOOL-dLinkedLibrary-3` AC1's allowed hits include the succession row its S7
  writes in `tools/govkit/registry.toml`, id `codebase-map/reuse-lookup`; this unit's AC1 greps with
  that row allowed. Observed by AC1.
- **S2** — id 26, R21. The same allowance covers the generated `memory/map/generated/symbols.json` where
  it lists the step program's `retire_reuse_lookup`, an artifact rendered from a kept carrier. Observed by
  AC1.
- **S3** — id 13, R22. gap-mem-22, owned by this build, is observed: once TOOL-dTotalRecall-21 has landed,
  no per-worktree recall cache remains under `<git-common-dir>/recall/cache/`, and the one index file
  `<git-common-dir>/gov/index-s3.db`, the path `tools/playbook/tag_index.py#derive_index_path` derives
  from `INDEX_SCHEMA`, is smaller than the 477 MB cache (DERIVED, gap-mem-22) the gap measured; both figures go into this
  unit's ledger. As landed, TOOL-dTotalRecall-21 writes no `recall/cache` (no tracked code under `tools/`
  names it but the README's removal command), and it leaves the directory to its owner,
  `tools/memory-recall/README.md` stating `rm -rf "$(git rev-parse --git-common-dir)/recall/cache"`;
  the one index holds the tag rows, the code facts and recall's `fts_*` tables together. What AC2
  observes in its place is §8 F3, open. Observed by AC2.
- **S4** — id 16, R25. `TOOL-dLinkedLibrary-6` AC7 compares the research view's count with one source
  predicate, `git grep -l '^kind: research-return$'` over the record folders, and its 72-record floor
  separately; this unit's AC3 makes that comparison. Observed by AC3.
- **S5** — id 35, R34. The `legacy` row sits in `marker-words.toml` and the `marker` namespace row holds
  no member list, as `TOOL-dLinkedLibrary-40` lands them; this unit observes both. Observed by AC4.
- **S6** — id 43, R37. Each carrier `TOOL-dLinkedLibrary-3` keeps that spells a basename its S1 takes out
  of the tree, the receipt fixture `tools/govkit/fixtures/adopter-ic-2cff5855.receipt.json` (:64-69), the
  step program, the succession row and `help/reuse.md`'s section, carries a row in
  `tools/dead-path-waivers.txt` with its reason; `WIRE-INTO-PROJECT.md:527-535` is rewritten to name none
  of the three harness files. Observed by AC5.
- **S7** — id 56, R46. `TOOL-dLinkedLibrary-5`'s §7 leg line carries `policy fixtures`, the leg its Files
  touched trips through `tools/memory-tree/check-memory-hygiene.sh`: a rev bump of that spec with its §9
  line, at that unit's own pass or this one, whichever comes first. Observed by AC6.
- **S8** — id 76, R56. `.gitattributes` gives `memory/project/code-purpose-pending.txt` `merge=ours`, its
  `[[generated]]` row re-rendering it at landing; above the line for `memory/project/code-purposes.tsv` a
  comment says a conflict there is resolved by re-running `TOOL-dLinkedLibrary-15` S4's write, since
  `merge-rows.py` keys no TAB row and `union` duplicated rows in this repository before. Observed by AC7.
- **S9** — id 10, R60. `TOOL-dLinkedLibrary-25` AC8's failing case is planted: a scratch build holding a
  parsed spec header and a README `status:` key, over which `gen_build_index.py --check` names the key.
  Observed by AC8.
- **S10** — id 27, R60. The tree-level half of that criterion is a derived figure: the count of
  `memory/builds/*/README.md` carrying `status:` whose build holds a parsed spec, 0 at base, printed at
  this pass. Observed by AC8.
- **S11** — id 57, R69. `TOOL-dLinkedLibrary-3` S5's rewrite of `tools/unattended/PROTOCOL.template.md`
  leaves `memory/guides/UNATTENDED-PROTOCOL.md` at or under its high-water row in
  `tools/template-size-highwater.txt`, or the move is recorded by `check-template-size.sh --bump` naming
  that unit. Observed by AC9.

## 3. Non-goals (OUT)

- Every item that changes code, a kit file, a map artifact or the decision log:
  `TOOL-dLinkedLibrary-52`'s.
- Rewriting a closed spec's criteria: an item here observes the meaning, and the unit's ledger answers
  AMENDED. S7 is the one spec edit, a §7 leg line, since the leg join grades a live spec.
- Deleting the kept carriers of S6: `TOOL-dLinkedLibrary-3` keeps them as records of what an adopter was
  installed with.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-3` — AC1's allowed hits, the kept carriers of its deletion and S5's protocol rewrite, which S1, S2, S6 and S11 observe (ids 12, 26, 43, 57)
- **consumes-from** `TOOL-dLinkedLibrary-6` — AC7's comparison, which S4 restates (id 16)
- **consumes-from** `TOOL-dLinkedLibrary-40` — the `legacy` row of `marker-words.toml` and the member-free namespace row, which S5 observes (id 35)
- **consumes-from** `TOOL-dLinkedLibrary-5` — its §7 leg line, which S7 completes (id 56)
- **consumes-from** `TOOL-dLinkedLibrary-15` — `code-purposes.tsv` and `code-purpose-pending.txt`, whose merge lines S8 writes (id 76)
- **consumes-from** `TOOL-dLinkedLibrary-25` — S6 and AC8, whose failing case and figure S9 and S10 restate (ids 10, 27)
- **consumes-from** external — TOOL-dTotalRecall-21's move of recall's FTS tables into the one index file, `index-s3.db` at HEAD, which S3 measures
- **hands-off** `TOOL-dLinkedLibrary-64` — AC1, AC3 and AC8, which unit 64 re-observes after unit 52 (id 7 of the spec audit of units 37 to 53)

## 4. Design

### Why this half is disjoint

Its write set is `.gitattributes`, `tools/dead-path-waivers.txt`, `WIRE-INTO-PROJECT.md`,
`TOOL-dLinkedLibrary-5`'s spec, `tools/template-size-highwater.txt` where S11 records a move, and this
unit's acceptance ledger. `TOOL-dLinkedLibrary-52` writes none of them and reads none as a contract, and
this unit reads nothing that unit writes; neither touches a shared record of M6's condition 3.

### Evidence

- `tools/dead-path-waivers.txt` keys a row `<path>\t<ordinal>\t<line-text>\t<reason>`, and the leg
  `dead-path carriers (deleted files still named)` (`tools/gate-legs.json@89d28238:1368`) runs
  `tools/check-dead-paths.sh`, whose `--list` prints every hit, waived or not.
- `WIRE-INTO-PROJECT.md:527-535` names `replay-phrases.py`, `rank_harness.py` and `scen-adversarial.json`.
- `.gitattributes:70` records that `merge=union` introduced a duplicate in 147 of 151 historical merges,
  and `merge.ours.driver` is configured.
- `wc -c memory/guides/UNATTENDED-PROTOCOL.md` printed 66859 at HEAD `823440497` against its high-water
  row of 66860.
- At base, `query.py`'s `cache_dir` was `<git-common-dir>/recall/cache/<key>`; at HEAD `query.py` names no
  `recall/cache`, and `tools/memory-recall/README.md` holds the one command that removes the old tree.

### Files touched (estimate)

- `tools/dead-path-waivers.txt`, `WIRE-INTO-PROJECT.md`: S6
- `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-5.md`: S7
- `.gitattributes`: S8
- `tools/template-size-highwater.txt`: S11, only where the render grew

### Alternatives rejected

- **These items folded into `TOOL-dLinkedLibrary-52`.** That unit would pass the 49152-byte live-spec
  ceiling, and these eleven share no path with it, so M4 admits the split.
- **`merge=union` for the purposes file.** `.gitattributes:70` measured it duplicating rows.

## 5. Production-readiness checklist

- security — waiver rows and merge drivers only; `merge=ours` on a generated file is the house pattern.
- perf / scale — none.
- error / empty / loading states — S3 records the absence of the cache directory, never a zero size of a
  path not found.
- observability — each figure goes into the ledger with its command.
- risks — a waiver row hides a carrier that should have been rewritten; each row carries its reason.
- testing — AC1 to AC9 by probe and plant.
- migration — none.
- user docs — `WIRE-INTO-PROJECT.md`, S6.

## 6. Acceptance criteria

- **AC1** — When `git grep -n -E "reuse_lookup|reuse-lookup" -- . ':!memory/builds'` runs at this pass's
  tip, every hit sits in a file `TOOL-dLinkedLibrary-3` §4 keeps, in `tools/govkit/registry.toml`'s
  `[[retired]]` row, or in `memory/map/generated/symbols.json`.
  Red when: a live reader of the retired lookup remains, or a kept carrier is counted as one.
- **AC2** — When `git rev-parse --git-common-dir` locates the common dir, `ls <common>/recall/cache` finds
  no per-worktree cache, and `wc -c <common>/gov/index-s3.db` prints fewer bytes than 477 MB (DERIVED, gap-mem-22).
  Red when: a per-worktree cache survives, or the one index is not smaller than the cache it replaced.
  fixture: TOOL-dTotalRecall-21 landed in this tree; until it lands the ledger records the criterion
  waiting, never green.
- **AC3** — When `python gen_build_index.py --check` prints the research view's count and
  `git grep -l '^kind: research-return$' -- 'memory/builds/*/build/'` counts the records, the two are
  equal, and the count is 72 or more.
  Red when: the view and its one source predicate disagree.
- **AC4** — When `grep -n 'word = "legacy"' marker-words.toml` runs in `tools/memory-tree`, it prints the
  row, and `grep -n "members" namespaces.toml` in `tools/playbook` prints no line in the `marker` row.
  Red when: the word is unregistered, or the namespace row carries members.
- **AC5** — When `bash tools/check-dead-paths.sh --list` runs at this pass's tip, each kept carrier of S6
  prints as waived, and `grep -c "rank_harness" WIRE-INTO-PROJECT.md` prints 0.
  Red when: a kept carrier is unwaived, or the runbook names a deleted file.
- **AC6** — When `grep -n "policy fixtures" memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-5.md`
  runs, it prints the §7 leg line, and that spec's §9 names the revision.
  Red when: the leg its Files touched trips is absent from its leg line.
- **AC7** — When `grep -n "code-purpose" .gitattributes` runs, it prints the `merge=ours` line for the
  pending file and the comment above the purposes file's resolution.
  Red when: either file is left without a stated merge behaviour.
- **AC8** — When `python gen_build_index.py --fixture --plant readme-status` runs over a scratch build
  holding a parsed spec and a README `status:` key, it exits 1 naming the key; and the tree count of S10
  prints 0.
  Red when: the planted key passes, or the figure is pinned rather than derived.
- **AC9** — When `wc -c memory/guides/UNATTENDED-PROTOCOL.md` runs at this pass's tip, it prints a figure
  at or under the high-water row `grep -n "UNATTENDED-PROTOCOL" tools/template-size-highwater.txt` prints,
  or that row names `TOOL-dLinkedLibrary-3`.
  Red when: the render grew past its row with no recorded move.

## 7. Gates

`dead-path carriers (deleted files still named)` · `unattended protocol size` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of a repaired unit's clause. (b) splits clauses the
  repaired units carry whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3,
  the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — How is gap-mem-22 observed?** Options: (a) a criterion measuring the recall cache after
  TOOL-dTotalRecall-21; (b) a deviation moving the gap to dTotalRecall and the owned-gap list amended. (b)
  edits the README's goal statement, which a run may not amend (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`). RESOLVED (agent,
  2026-10-26, delegated): (a), rung 1. widens: none · relaxes: none
- **F3 — What does AC2 observe, now that TOOL-dTotalRecall-21 landed?** F2's pick, a criterion, stands.
  AC2 as written is red on both halves at HEAD: on node d four per-worktree directories, 1.8 GB by
  `du -sh`, remain under `recall/cache`, since TR-21's §4 leaves them for their owner, and the one
  index, `index-s3.db`, measured 5,489,971,200 bytes, DERIVED by `ls -la` of it, because it holds tag rows and code facts
  beside recall's tables (record `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row 32).
  Options: (a) AC2 observes what TR-21 delivers: `git grep -n "recall/cache" -- tools/` prints only the
  README's removal command, and after the pass runs that command `ls <common>/recall/cache` finds
  nothing; its size half measures recall's `fts_*` tables alone, by SQLite's page counts per table,
  against the 477 MB (DERIVED, gap-mem-22); (b) as (a) for the first half, and gap-mem-22's size half recorded as not closed
  by size, a deviation naming the shared index, with no size criterion; (c) AC2 kept as written, red
  until the index shrinks, which no unit plans. Recommendation: (a): both of the gap's halves stay
  observed, each on the thing TR-21 changed. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, 8
  MEDIUM and 3 LOW findings batched, split by write set from `TOOL-dLinkedLibrary-52`.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-12-03 · §2 S3 · §3 Edges · §4 Evidence · §6 AC2 · §8 F3 added, open · the one index file is named `index-s3.db`, as `tools/playbook/tag_index.py#derive_index_path` derives it; S3 states that TOOL-dTotalRecall-21 writes no `recall/cache` and leaves the old tree to the README's removal command, the index holding tag rows and code facts beside recall's tables; the base-only `cache_dir` evidence is restated; what AC2 observes in place of its two red halves is the open fork F3, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 32.
- rev-4 · 2026-12-03 · §8 F3 · the `index-s3.db` size is marked DERIVED on its line, naming `ls -la` as the command that re-derives it; nothing else moved, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-5-gate-reds-brief.

## 10. Reuse audit

Each item uses the seam its finding names: the dead-path waiver file and its `--list`, the house's
`merge=ours` driver, `gen_build_index.py --check`'s README refusal and the template high-water record;
nothing new is minted. `python tools/codebase-map/reuse_lookup.py "count the parts of a feature's reuse
entries"` ranked `counts` and `measure_typed_counts`, neither one of these mechanisms, so no existing
seam fits beyond the ones each item extends.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
```

### task:reuse

<!-- gov:fact key=cmd:dd39c511b5dc:c765d688840e class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-53

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@0a060eef839f class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-85 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````

### task:reuse

<!-- gov:fact key=cmd:24902fb024ff:c765d688840e class=witnessed -->

```
not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-53

authored: each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```
[/memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-53-1-prompt-writer.md]
