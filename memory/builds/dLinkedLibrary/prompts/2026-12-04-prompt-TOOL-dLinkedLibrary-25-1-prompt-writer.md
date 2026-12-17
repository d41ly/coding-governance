**Serves:** log TOOL-dLinkedLibrary-25
**Caused-by:** TOOL-dLinkedLibrary-25

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-25

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-25 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-1-prompt-writer.md role-sha=05124eca6a8e task-sha=9f1ed246f6d1 -->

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

[memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-25`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:4c6733eea11b class=claimed -->

Revise this spec so its builder can build it: fold the three divergences and two smaller points the revision brief's Goal names, one rev bump and one revision-log line, no code, no commit.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:4bffc7f03d73 class=witnessed -->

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

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-25`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `card:route`, `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-revision-brief.md@ff0e736e75d2 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-revision-brief.md@ff0e736e75d2 class=claimed -->

```
DIVERGENCE: memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-25.md cannot be built as written at HEAD 2c43aa99. Three things in it disagree with the tree:

(1) §2 S9, §6 and §4 Files touched. S9 bumps KIT_MEMORY_TREE_VERSION and KIT_CODEBASE_MAP_VERSION on the branch. The repo's rule says otherwise: `tools/push-main.sh` (head comment, TOOL-aMendedFleet-65) says "KIT VERSIONS ARE MINTED HERE, NOT ON A BRANCH … A branch therefore owes no bump", and `tools/govkit/govkit.py#cmd_mint` writes the bump at landing. The precedent commit is 63f049dd6, "mint: kit versions onto origin/main …". Even taken as written, S9's carriers that `tools/check-kit-versions.sh` grades include `tools/memory-tree/BUILD-METHOD.template.md` and `memory/guides/BUILD-METHOD.md`. Every `*.template.md` marker and its dogfood render must agree. Neither file is in Files touched, and BUILD-METHOD is a governance carrier that no F4 grant names. The spec needs to drop S9, since the lander mints it, or name both BUILD-METHOD paths and the grant.

(2) §6 AC5. The criterion diffs against `5fede642:memory/DECISIONS.md` and expects "exactly five pairs". Since 5fede642, 45 rows have landed in memory/DECISIONS.md, all additions with none removed (measured with the AC5 command at HEAD). So after S3 and S4 the diff prints those 45 additions as well as the five re-keyed pairs, and the criterion cannot hold. DECISIONS.md is unchanged between the build base 1f80ac23 and HEAD, so AC5 needs that base, or the records commit's parent, in place of 5fede642. Its `figure: PINNED` line should be re-pinned to match.

(3) §2 S8 Readers and Files touched. The Readers line says an adopter's `kind: note` record is READER NOT IN TREE. But `tools/memory-tree/check-memory-hygiene.test.sh` has a fixture, the one placed before case 217 (`printf … kind: note … > memory/gotchas/treader-quote.md`), that writes a `kind: note` gotcha and then runs `gotchas.py --write` with its output silenced. Once `note` is refused, that fixture's INDEX write fails silently and the fixture tree changes under the hygiene suite. The spec needs to name that file as a reader, add it to Files touched, and say what its fixture becomes, for example `kind: class` with a `No machine gate.` body.

Two smaller points for the same revision:
- `.memory-tree.conf`'s check-20 comment says "the three are rows of `memory/project/row-duplicates.txt`". F5(a)'s drain makes that false, and F5 took `.memory-tree.conf` out of Files touched. It is the same stale-record class this unit corrects.
- §4 Evidence says the rendered map README differs from the copy "in exactly the `codebase-map/` spellings". At HEAD it also differs on lines 9 and 10 (the "a ledger population" wording). S1's `--write` covers this either way.

Nothing was written or committed. The only change in the tree is the staged RUN.md row that was there before this pass. No draft patch exists.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-revision-brief.md@ff0e736e75d2 class=claimed -->

```
- This is dLinkedLibrary's build run. Its spec run landed every spec DEFERRED, and this run builds them in the
  build-order table's order from base `1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1`. Nothing else is in flight in
  this working tree: commit directly here, on `branch/nifty-jennings-f8bf80`.
- Built so far: nothing of this build; this is build order 1.
- This spec's section 8 carries forks the run resolved on 2026-12-04 under the mandate (marks reading
  `RESOLVED (agent, 2026-12-04, delegated)`, the brief `2026-12-04-prompt-TOOL-dLinkedLibrary-25-fork-sweep-brief`).
  Each pick was the spec's own recommendation and its fork text says what that option builds: build the pick,
  and where a Scope step, Files touched or a criterion still describes the state before the fork, the resolved
  fork governs. If the two cannot both hold, return a DIVERGENCE naming the sections rather than choosing.
- `memory/DECISIONS.md` is in `.unattended.conf`'s `SHARED_RECORDS`, which no `--dispatch` may declare. So S3 and
  S4, with F5's drain of `memory/project/row-duplicates.txt`, land in ONE commit of their own BEFORE the pass
  commit: subject `records(dLinkedLibrary): TOOL-dLinkedLibrary-25 S3 and S4 — the decision log's strays and
  duplicate ids corrected`, final trailer block `Pass: none` beside the `Co-Authored-By:` line. Every other item
  lands in the pass commit, and the acceptance ledger names that records commit's sha for AC4 to AC6.
- Verify each claim about current code against source before building on it, and hand a claim that no longer
  holds back as a divergence rather than building around it. Cite code in every record you write as
  `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line.
- `tools/gate-legs.json` is GENERATED by `leg_factory.py --write`, never hand-edited. Keep logic in Python and
  call bash only as a thin shim.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-revision-brief.md@ff0e736e75d2 class=claimed -->

```
- One pass commit, its subject naming `TOOL-dLinkedLibrary-25`, its FINAL trailer block carrying `Pass: TOOL-dLinkedLibrary-25` beside
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only,
  never `git add -A`. Commit `memory/builds/dLinkedLibrary/RUN.md` with the pass, since `--dispatch` stages rows in it.
- The spec's status is already `INPROGRESS`; move it to `CLOSED` only in the pass commit, after every edit has
  landed. Run `python tools/memory-tree/gen_build_index.py --write` after staging and commit every file it rewrites.
- Write the acceptance ledger `memory/builds/dLinkedLibrary/build/2026-12-04-build-TOOL-dLinkedLibrary-25-acceptance-ledger.md`
  in the pass commit: one line per section 6 criterion, each leading with a backticked token that criterion
  itself spells; a criterion whose observation is a gate leg or a `New arm:` RED-first observation is owed to
  the close.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-revision-brief.md@ff0e736e75d2 class=claimed -->

```
Run no gate leg, no suite, no bar. Verify with a fixture or a probe of the code you changed; a new suite's own
file may be run directly to stage its refusals RED. The pre-commit hook can run past two minutes: give every
`git commit` a 600000 ms tool timeout. The main loop declared the spec's Files touched in `--dispatch` before
your spawn; a path beyond that list (the ledger excepted) needs its own `--dispatch` with `--writes` before you
stage it. A staged file on the kickoff manifest's `watch:` list needs `memory/guides/SESSION-KICKOFF.md`
re-stamped in the same commit; new Python symbols owe `python tools/codebase-map/gen_map.py --write`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-revision-brief.md@ff0e736e75d2 class=claimed -->

```
- A change the spec did not state is a deviation record in `build/`, as the build README's rules say; its
  values are `report` and `author-recorded`.
- Return a divergence (your `why` opening `DIVERGENCE:`) when the spec cannot be built as written; save any draft
  as a patch under the scratch directory and name it.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-25.md@65e49b3527ca class=claimed -->

````
# TOOL-dLinkedLibrary-25 — eight records that contradict the code, each corrected at its source

**Status:** INPROGRESS · rev-3 · 2026-10-26 · node d · Tier-2 · base 5fede642 · streams tooling · order 1 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0500@84eb6d7a whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-25-build-brief.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-build-brief.md) | journal | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-25-fork-sweep-brief.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-fork-sweep-brief.md) | journal | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-25-revision-brief.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |

<!-- /gen:spec-records -->

## 1. Goal

Eight records tell a reader something the code does not do (gap-mem-11, the library round's
`[gaps-proposed]`): the map README names a kit path that does not exist, `backlog.py` says it ships dark,
the DEPL section of the decision log holds rows of other families, three decision ids are written twice,
the spec template points at security models no decision row holds, a README could type a status its
specs already derive, the `ANNOTATION-STYLE` guide says nothing reads a comment citation, and
`HYGIENE.md` lists a `note` kind no record uses. This unit corrects each at the source the record
describes, and where the record is a generated copy, makes the generator own it.

## 2. Scope (IN)

Each item corrects one record. The figures were measured at base `5fede642` by the commands in §4
"Evidence"; each criterion re-derives its own at the pass.

- **S1** — The map README. `memory/map/README.md` is rendered from `gen_map._README`
  (`tools/codebase-map/gen_map.py@e895e47f:92-134`) only by `--scaffold` (:236-244), so the dogfood copy kept
  the old kit spelling `codebase-map/` while `m.kit_rel()` (`tools/codebase-map/map_lib.py@b732f517:143`) now
  answers `tools/codebase-map`. The README joins `_artifacts()` (:137-152): `--write` renders it from
  the literal with the same four inputs the scaffold passes, and `--check` prints `STALE:` for it as for
  `generated/MAP.md`. The copy is re-rendered in the same commit. Observed by AC1 and AC2.
- **S2** — `backlog.py`'s claim. The docstring paragraph opening "THE MODULE SHIPS DARK"
  (`tools/memory-tree/backlog.py@0ed0e6c1:11-13`) is rewritten to state what is true: `BACKLOG_MODE` selects where asks
  live, blank or absent reads `shards` (:2266), the example conf ships it blank
  (`tools/memory-tree/.memory-tree.conf.example:404`), this repo declares `builds`
  (`.memory-tree.conf:734`), and the generator, the hygiene gate and the merge driver import the module.
  No count is typed. Observed by AC3.
- **S3** — The DEPL section. Its rows of other families (81 `TOOL`, 13 `PLAY` at base, among 6 `DEPL`,
  under `## DEPL — deployer` at `memory/DECISIONS.md:140`) move byte-identical to the end of their own
  family sections, in their present relative order, by TOOL-cSpliceWarden-4's rule: supersession plus
  evacuation, never a silent rewrite. A note under the DEPL heading, in the shape of the file's
  rotation note (:3), states the false claim, the count moved and this unit's id. The DEPL section then
  moves, with its rows and its note, above `## TOOL — tooling`, so a row appended at the end of the file
  lands in the TOOL section (§8 F2). Observed by AC4 and AC5.
- **S4** — The duplicated ids. `TOOL-aUnmannedHelm-5` and `-6` (lines 46 and 50, 47 and 51) and
  `TOOL-aWrittenMethod-1` (lines 58 to 61) are each written more than once, five surplus rows, pinned at base by
  `ROW_DUPLICATE_PIN="3"`, a conf key that left `.memory-tree.conf` with TOOL-dWitnessedBar-17 S1:
  at HEAD the three ids are the three rows of the shrink-only `row-duplicates` ledger
  `memory/project/row-duplicates.txt`, keyed by shard and id. Each surplus row keeps its position and its bytes
  after the id, and its id takes the revision suffix the row grammar already admits
  (`tools/memory-tree/row_grammar.py@06de7516:194-200`): `-5b`, `-6b`, `-1b`, `-1c`, `-1d` in file order. A note
  under the TOOL heading names each re-keyed row by its old id, its line and its new id. The pin is
  lowered to `0` in the same commit, the direction that ledger admits;
  `tools/drift-audit/drift_signals.py#RATCHETS` holds no row for it now, its conf-pin rows having
  left with their keys. How AC6 and Files touched spell the lowering is §8 F5, open. Observed by AC6.
- **S5** — The spec template's security-model line. `tools/memory-tree/SPEC-TEMPLATE.template.md:414`
  says each guarded surface keeps a written security model in the decision log, and no decision row
  carries one (`grep -ci "security model" memory/DECISIONS.md` prints `0`). The line is rewritten to
  name where a model is written today: the `security` row of §5 in each spec that built or extended the
  surface, which check 12 requires on every Tier-2 spec past `READINESS_ROWS_CUTOFF`. The template is the
  edit; `memory/TEMPLATE-SPEC.md` is its render. Observed by AC7.
- **S6** — The typed README statuses. `gen_build_index.py`'s `derive_status`
  (`tools/memory-tree/gen_build_index.py@a5a8adc4:801-822`) refuses a `status:` front-matter key beside a parsed
  spec header. At base no README is in that state: 19 carry the key and none of their builds has a
  parsed spec header. The unit takes the key out of every `memory/builds/*/README.md` whose build holds
  a spec with a parseable `**Status:**` header at the pass, this build's own README first, and the
  refusal stays the class's gate. Observed by AC8.
- **S7** — The `ANNOTATION-STYLE` guide. `tools/memory-tree/ANNOTATION-STYLE.template.md:7-8` says no
  gate reads a comment citation. That is true of gates and false of signals: where the drift-audit kit
  is installed, its report-only signal `source_cited_ids_resolving_to_no_record`
  (`build_source_cited_ids_with_no_record`, `tools/drift-audit/drift_report.py@6f773f7e:2204`) reads every id a
  tracked source file cites, and `open_asks_cited_by_product_source` (:2107) its live asks. The
  sentence is rewritten to name both signals and say that neither blocks a merge. The template is the
  edit; `memory/guides/ANNOTATION-STYLE.md` is its render, and the two move together
  (`tools/memory-tree/kit-dogfood-parity.test.sh@ddb1994d:61`). Observed by AC9.
- **S8** — `HYGIENE.md`'s `note` kind. The catalogue's kind sentence
  (`tools/memory-tree/HYGIENE.template.md:783`) and `gotchas.KINDS` (`tools/memory-tree/gotchas.py@82d6698b:75`)
  list `note`; no record under `memory/gotchas/` carries it (148 `kind: class`, 3 `kind: invariant` at
  base, `memory/gotchas/INDEX.md:169`). `note` is retired from both: `parse_front_matter` (:233-259) refuses `kind: note` with a remedy
  naming `kind: class` and `No machine gate`, the INDEX summary drops its `note` count, and the selftest
  record that used it becomes a `superseded` one. `memory/gotchas/INDEX.md` is re-rendered. Observed
  by AC10.
  **Readers:** by name: `tools/memory-tree/gotchas.py` (`KINDS` :75, the summary line :475, the
  selftest fixture :1017 and its arm :1060), `tools/memory-tree/HYGIENE.template.md:783`,
  `memory/HYGIENE.md:783`, `memory/gotchas/INDEX.md` (the note count of its summary line) · by value: the
  `kind not in KINDS` refusal (`tools/memory-tree/gotchas.py@82d6698b:254`) and the INDEX render's count
  (:475); an adopter's own `kind: note` record is READER NOT IN TREE, answered by the refusal's remedy.
- **S9** — The kit versions. `KIT_MEMORY_TREE_VERSION` (`tools/memory-tree/check-memory-hygiene.sh`)
  and `KIT_CODEBASE_MAP_VERSION` (`tools/codebase-map/map_lib.py`) each move one step with their
  `gov:kit` markers, as `check-kit-versions.sh` reads them. NOT OBSERVED by a criterion here: the `kit
  version markers` leg observes it at the close.

## 3. Non-goals (OUT)

- A gate refusing a decision row filed outside its family's section. That is a new check, a second
  mechanism (`doc.build-method#m2-the-spec-set-decompose-detect-classify-act`); S3's section order lowers the recurrence and TOOL-dLinkedLibrary-1
  reshapes the log by kind.
- Editing the text of any landed decision row. S4 changes five ids and nothing after them; every other
  row moves byte-identical or stays.
- The `superseded` kind, which no record uses either: the clause names `note` only.
- The README routing in `gen_map._README`'s `reuse_lookup.py` sentence: TOOL-dLinkedLibrary-3 rewrites
  it when it retires the lookup; S1 makes that edit reach the copy through `--write`.
- Annotation grammar: the guide's rewrite into a grammar is TOOL-dLinkedLibrary-4's.
- The chain READMEs' `status:` key outside this build: PLAY-dClosedLoop-31 is that ask.

### Edges

- **consumes-from** external — nothing unbuilt: every source this unit corrects exists at base.
- **hands-off** `TOOL-dLinkedLibrary-52` — the S3 and S4 edits of `memory/DECISIONS.md`, which unit 52 restores to their landed bytes, and the S7 and S8 sentences it re-points (ids 7, 18, 28, 34)
- **hands-off** `TOOL-dLinkedLibrary-53` — S6 and AC8's README `status:` key, whose failing case unit 53 plants; this unit's ledger answers AC8 AMENDED (ids 10, 27)

## 4. Design

### Evidence

Each figure in §2 was read at base by one of these, and each criterion re-runs its own:

```bash
python - <<'EOF'   # S1: render the literal and diff it against the copy
import sys; sys.path.insert(0, "tools/codebase-map")
import gen_map as g, map_lib as m
c = m.load_conf()
print(g._README.format(map_root=c["MAP_ROOT"], kit=m.kit_rel(), regen=m.regen_cmd(), diff_cmd=g._diff_cmd(c)))
EOF
awk 'NR>140 && /^- /' memory/DECISIONS.md | sed -E 's/^- (\*\*)?([A-Z]+)-.*/\2/' | sort | uniq -c   # S3
python tools/memory-tree/row_grammar.py --report        # S4: `duplicates   : 3`
git grep -l '^status:' -- 'memory/builds/*/README.md'   # S6
git grep -h '^kind:' -- memory/gotchas | sort | uniq -c # S8
```

The rendered README differs from the copy in exactly the `codebase-map/` spellings at its lines 4, 5,
17, 23, 35 and 36; its line 25 already reads `tools/codebase-map/map_diff.py`, because `_diff_cmd`
derives it.

### The decision log after S3 and S4

```
# decisions — index
> **Rotated 2026-08-10** — …                      (unchanged)
## PLAY — playbook      … its rows, then the 13 PLAY rows from DEPL, in their order
## KICK — kickoff       (unchanged)
## DEPL — deployer
> **Evacuated <date>** — 94 rows (PINNED at `1f80ac23`) of the TOOL and PLAY families sat here because this was the file's
> last section; moved byte-identical to their own sections by TOOL-dLinkedLibrary-25, under
> TOOL-cSpliceWarden-4's rule. This section now sits above TOOL, so a row appended at the end lands there.
… the 6 DEPL rows
## TOOL — tooling
> **Re-keyed <date>** — five surplus rows of three ids took a revision suffix: TOOL-aUnmannedHelm-5
> (line 50) → -5b, … ; each row's text after its id is unchanged (TOOL-dLinkedLibrary-25).
… its rows with the five re-keyed in place, then the 81 TOOL rows from DEPL, in their order
```

A note's lines open with `> `, so `derive_row_re` (`tools/memory-tree/row_grammar.py@06de7516:204-213`) never
reads one as a row, and the ids it names are prose. Check 27 grades each re-keyed row as ADDED and finds
its old row at the base as its top hit; the two share the slug, so the hit is counted own-session and
not graded (`row_grammar.py`'s arm "a top hit of the added row's own slug"). Check 28 keys each
surplus row's text under one identity, the new id, so no content key is held twice. Check 24 grades
archives only, and none moves.

### The README as an artifact

`_artifacts()` gains one entry, `map_root() / "README.md"`, rendered by the format call `--scaffold`
already makes; `--scaffold` keeps writing it first, and the loop at :266-274 then writes or compares it
like every other artifact. An adopter whose README predates a literal change reads one `STALE:` line
naming `--write`, the same remedy a renderer change already costs for `generated/MAP.md`.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `TOOL-aUnmannedHelm-5b`, `-6b`, `TOOL-aWrittenMethod-1b`, `-1c`, `-1d` | revision-suffixed decision ids | none |
| the README entry of `_artifacts()` | generated artifact | none |

### Migration

None for adopters beyond S1's one `--write`, which `--check` names. S8's refusal names its remedy for
an adopter record of `kind: note`, which this tree does not hold.

### Rollout

One commit per item is the builder's choice; S3 and S4 land in one commit because both rewrite
`memory/DECISIONS.md` and its pin.

### Files touched (estimate)

- `tools/codebase-map/gen_map.py`: S1's artifact entry
- `memory/map/README.md`: S1's render
- `tools/codebase-map/selftest.py`: the arm the §7 line declares
- `tools/codebase-map/map_lib.py`: `KIT_CODEBASE_MAP_VERSION`
- `tools/memory-tree/backlog.py`: S2's docstring
- `memory/DECISIONS.md`: S3 and S4
- `.memory-tree.conf`: `ROW_DUPLICATE_PIN` to `0`
- `tools/memory-tree/SPEC-TEMPLATE.template.md`, `memory/TEMPLATE-SPEC.md`: S5
- `memory/builds/dLinkedLibrary/README.md`, and any other `memory/builds/*/README.md` S6's probe names
- `tools/memory-tree/ANNOTATION-STYLE.template.md`, `memory/guides/ANNOTATION-STYLE.md`: S7
- `tools/memory-tree/HYGIENE.template.md`, `memory/HYGIENE.md`: S8's sentence
- `tools/memory-tree/gotchas.py`, `memory/gotchas/INDEX.md`: S8
- `tools/memory-tree/check-memory-hygiene.sh`: `KIT_MEMORY_TREE_VERSION`

### Alternatives rejected

- **Re-render the README once by hand.** It fixes today's copy and leaves the next literal change
  (TOOL-dLinkedLibrary-3's) to rot it again; a generated file with no `--check` is the class
  `[derive]` names.
- **Delete the surplus rows and quote them in a note.** Five decisions would leave the log; the
  revision suffix keeps each one live under a unique key.
- **Re-key the surplus rows with fresh ids of this build.** It mints ids in this build's family that
  sibling writers could also mint, and hides which unit decided each row.

## 5. Production-readiness checklist

- security — no new write path: `gen_map.py --write` writes one more file under the map root it
  already writes; the other edits are records and docstrings.
- perf / scale — one more string format and compare per `gen_map.py` run.
- error / empty / loading states — S8's refusal names its remedy; a README the map root lacks is
  written by `--write` and reported `STALE:` by `--check`, as an absent `MAP.md` is.
- observability — `--check` names the stale README; `row_grammar.py --report` prints the duplicate
  count.
- risks — S3 moves 94 rows (PINNED at `1f80ac23`) in a file the merge driver governs; a branch forked before it that appends at
  the end of the file may meet a whole-file conflict the driver refuses (`no_misfiled_rows`,
  `tools/memory-tree/merge-rows.py@71062f47:121`). That branch takes main's side and re-appends its own rows.
  S3 and S4 land first in this build (order 1) for that reason.
- testing — AC1 to AC10 by a pass; the two arms of §7 at the close.
- migration — §4.
- user docs — no page under `help/` covers the map README, the decision log or the bug-class kinds.

## 6. Acceptance criteria

- **AC1** — When `python tools/codebase-map/gen_map.py --check` runs at the pass tip, it exits 0, and
  `grep -cE "(^|[^/])codebase-map/" memory/map/README.md` prints `0`, every kit path the README names
  spelled `tools/codebase-map/`.
  Red when: the README still names `codebase-map/` at the root, or `--check` does not compare it.
- **AC2** — When the README is staged with one `tools/codebase-map/` spelling turned back into
  `codebase-map/`, `python tools/codebase-map/gen_map.py --check` exits 1 printing `STALE:` and the
  README's path, and `--write` restores it byte for byte.
  Red when: `--check` exits 0 over the staged README.
- **AC3** — When `sed -n 1,30p tools/memory-tree/backlog.py` runs, the docstring carries no "SHIPS DARK"
  and names `BACKLOG_MODE`, its blank reading `shards`, and the example conf as the shipped value.
  Red when: the docstring still says the module ships dark or reads nothing.
- **AC4** — When `awk '/^## DEPL/,/^## TOOL/' memory/DECISIONS.md | grep -cE '^- \**(TOOL|PLAY|KICK)-'`
  runs, it prints `0`, and the `## DEPL` heading's line number is below `## KICK`'s and above
  `## TOOL`'s.
  Red when: a row of another family remains under `## DEPL`, or the section still closes the file.
- **AC5** — When `diff <(git show 5fede642:memory/DECISIONS.md | grep '^- ' | sort) <(grep '^- '
  memory/DECISIONS.md | sort)` runs, it prints exactly five pairs, each a surplus row and its re-keyed
  twin differing only in the id's suffix.
  Red when: a moved row's bytes changed, or a row was lost.
  figure: PINNED, five surplus rows at `5fede642`.
- **AC6** — When `python tools/memory-tree/row_grammar.py --report` runs, it prints `duplicates   : 0`,
  and `grep '^ROW_DUPLICATE_PIN=' .memory-tree.conf` prints `ROW_DUPLICATE_PIN="0"`.
  Red when: any id is still held twice in `memory/DECISIONS.md`, or the pin was not lowered with it.
- **AC7** — When `grep -n "security model" tools/memory-tree/SPEC-TEMPLATE.template.md
  memory/TEMPLATE-SPEC.md` runs, both files print one identical line naming the §5 `security` row, and
  neither says "decision log".
  Red when: the line still points at the decision log, or the render differs from its template.
- **AC8** — When `for f in $(git grep -l '^status:' -- 'memory/builds/*/README.md'); do git grep -l
  '^\*\*Status:\*\*' -- "$(dirname "$f")/spec"; done` runs, it prints nothing, and `python
  tools/memory-tree/gen_build_index.py --check` raises no "Delete the 'status:' key" refusal.
  Red when: a README whose build holds a parsed spec header still types its status.
  figure: DERIVED at the pass; at base none was in that state.
- **AC9** — When `grep -n "source_cited_ids_resolving_to_no_record"
  tools/memory-tree/ANNOTATION-STYLE.template.md memory/guides/ANNOTATION-STYLE.md` runs, each file
  names the signal and `open_asks_cited_by_product_source` in its first section, and neither says that
  nothing reads a comment citation.
  Red when: the guide still claims no reader, or its render differs from the template.
- **AC10** — When `python tools/memory-tree/gotchas.py --check` runs over a scratch copy of
  `memory/gotchas/` holding one record of `kind: note`, it exits 1 naming the record and the remedy
  `kind: class`; over the tree it exits 0, and `grep "record(s):" memory/gotchas/INDEX.md` prints a
  summary line with no `note` count.
  Red when: `kind: note` is still admitted, or the HYGIENE sentence still lists it.

## 7. Gates

`codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `codebase-map coverage + freshness` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `transition-audit arms` · `straggler-guard arms` · `policy fixtures` · `memory hygiene` · `gotchas selftest` · `row-grammar selftest` · `kit version markers` · `spec tokens (a spec's own names resolve)` · `branch-guard self-test` · `drift-audit selftest`

New arm: tools/codebase-map/selftest.py · covers AC2 · a fixture map whose README carries the old kit spelling, the failing case `--check` exiting 0 over it · none

New arm: tools/memory-tree/gotchas.py · covers AC10 · its selftest's scratch catalogue holding a `kind: note` record, the failing case the record parsing clean · none

## 8. Open questions

- **F1 — How do the five surplus rows leave the duplicate count without a landed row's text being
  edited?** Options: (a) each surplus row's id takes a revision suffix in place, its text unchanged,
  with a note naming each; (b) the surplus rows are evacuated to `memory/archive/` with a note; (c) the
  surplus rows are deleted and quoted in a note. (b) fails check 24's exclusivity under
  `ROTATION_MODE="cut"` (`tools/memory-tree/row_grammar.py@06de7516:822-907`), since each id stays live in the index (veto 1). (c)
  drops five live decisions. (a) keeps every decision live, lowers the pin to `0` and needs no new
  surface; the row grammar admits the suffix (`tools/memory-tree/row_grammar.py@06de7516:194-200`). Recommendation (a). Rung 3.
  RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — Where does the DEPL section sit once its strays leave?** Options: (a) where it is, last;
  (b) above `## TOOL — tooling`, so the end of the file is the TOOL section. Under (a) the next TOOL row
  appended at the end lands in DEPL again, the way 94 did. (b) moves six rows and a heading
  byte-identical and makes the commonest append land in its own section. Both satisfy AC4's
  membership half. Recommendation (b), the option meeting more of the clause's "corrected": the record
  stays correct after the next append. Rung 3. RESOLVED (agent, 2026-10-26, delegated): (b).
  widens: none · relaxes: none
- **F3 — Does the README join the generated set, or is it re-rendered once?** Options: (a) one
  re-render by `--scaffold`'s format call, run by hand; (b) the README joins `_artifacts()`, rendered by
  `--write` and compared by `--check`. (a) leaves TOOL-dLinkedLibrary-3's edit of the same literal to
  rot the copy again, and leaves shared interface I26's "re-render once, after both" to a person. (b)
  makes the copy derived and changes what an adopter's map check compares, one file more, a change the
  clause names ("the map README's path"). Recommendation (b). Rung 3, the grant lifting veto 2 for the
  adopter-facing check. RESOLVED (agent, 2026-10-26, delegated): (b). grants: PLAY-dClosedLoop-3 the map
  README joins gen_map.py's generated artifacts. widens: none · relaxes: none
- **F4 — Are the spec template, the hygiene catalogue and the annotation guide edited here?** Each is a
  governance carrier (`doc.build-method#m11-where-everything-else-lives-read-these-do-not-restate-them`), and the clause names all three: the spec template's
  security-model line, the `ANNOTATION-STYLE` guide and its template, `HYGIENE.md`'s `note` kind.
  Options: (a) edit each through its kit template; (b) park each for an owner turn. (b) fails the
  clause (veto 1). Recommendation (a). Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a).
  grants: PLAY-dClosedLoop-3 the spec template's security line, the annotation guide's reader sentence
  and the hygiene catalogue's kind sentence. widens: none · relaxes: none
- **F5 — How is the duplicate pin lowered, now that it is a ledger?** AC6's second half greps
  `^ROW_DUPLICATE_PIN=` in `.memory-tree.conf`, and Files touched sets that key to `0`. The key left the
  conf with TOOL-dWitnessedBar-17 S1, and the three duplicated ids are the rows of
  `memory/project/row-duplicates.txt`, whose header declares `direction shrink-only`. Options: (a) S4's
  commit drains the three ledger rows beside the re-key, AC6's second half reads that the ledger holds
  no row under its header, and Files touched names the ledger in place of the conf key; (b) the ledger
  is left to drain by the ratchet pack after landing, and AC6 keeps its `duplicates   : 0` half alone,
  which drops half a criterion; (c) the conf key is restored to carry the pin, a second home for one
  population. Recommendation: (a): the population and its rows leave in one commit, in the direction
  the ledger admits, and AC6 keeps two observations. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 25, gap-mem-11, the brief's I26, and
  scout A's "Clause 25 sources", each source re-read at base `5fede642`.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-52, TOOL-dLinkedLibrary-53, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-12-03 · §2 S4 · §7 · §8 F5 added, open · the leg line gains `branch-guard self-test` and `drift-audit selftest`, whose guards `tools/memory-tree/check-memory-hygiene.sh` and `tools/memory-tree/backlog.py` trip; S4's RATCHETS citation is re-cited as `tools/drift-audit/drift_signals.py#RATCHETS`, which holds no row for the pin at HEAD, the pin restated as the `row-duplicates` ledger TOOL-dWitnessedBar-17 S1 moved it into, and how AC6 and Files touched spell its lowering is the open fork F5, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.

## 10. Reuse audit

The seams extended are `gen_map._artifacts()` and its write-or-compare loop
(`tools/codebase-map/gen_map.py@e895e47f:137-152`, :266-274), the README literal and the scaffold's format call
(:92-134, :236-244); the row grammar's revision suffix and its duplicate pin
(`tools/memory-tree/row_grammar.py@06de7516:185-213`, `.memory-tree.conf:693`); TOOL-cSpliceWarden-4's
supersession-plus-evacuation rule (`memory/DECISIONS.md:26`); `derive_status`'s refusal
(`tools/memory-tree/gen_build_index.py@a5a8adc4:801-822`); and `parse_front_matter`'s kind refusal
(`tools/memory-tree/gotchas.py@82d6698b:233-259`). `python tools/codebase-map/reuse_lookup.py "re-render a
generated readme from its source literal and byte-compare it at check"` ranked name stems (`check`,
`render`, `readme` in a test file, `render_map_md`); `render_map_md` is the sibling artifact S1 joins,
so the seam is the artifact table it sits in, and no other candidate renders a README. Scout A's row
read "81 rows of other families" (PINNED, the crosscheck record) as the gap's figure; at base the DEPL section holds 81 TOOL and 13
PLAY rows, 94, and §2 S3 uses the measured figure. The recall query returned scout A's "Clause 25
sources", the brief's I26 and TOOL-cSpliceWarden-4's row, which S3 follows.

Recall terms used: `python tools/memory-recall/query.py "how are records that contradict the code corrected at their source without editing a landed row" --terms "supersession evacuation landed row ROW_DUPLICATE_PIN DECISIONS.md DEPL family section gen_map _README re-render note kind"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@273f76995657 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-1-prompt-writer.md]
