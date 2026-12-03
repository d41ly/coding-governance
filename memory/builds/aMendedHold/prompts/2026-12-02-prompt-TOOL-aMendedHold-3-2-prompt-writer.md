**Serves:** log TOOL-aMendedHold-3
**Caused-by:** TOOL-aMendedHold-3

# gov-prompt-writer handoff — TOOL-aMendedHold-3

<!-- gov:handoff role=gov-prompt-writer build=aMendedHold unit=TOOL-aMendedHold-3 item=- path=memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-3-2-prompt-writer.md role-sha=05124eca6a8e task-sha=db43a012ae99 -->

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
- build: aMendedHold
- unit: TOOL-aMendedHold-3 · spec memory/builds/aMendedHold/spec/2026-12-02-spec-TOOL-aMendedHold-3.md
- brief: memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md
[/.claude/orientation-card.md]
[memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-3-2-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aMendedHold`, unit `TOOL-aMendedHold-3`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:a1da4f0f5edc class=claimed -->

Revise the spec at rev-2 so its code citations name the blobs and lines the builder's divergence lists, changing nothing else of the design

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:fdaa5ce0ce3d class=witnessed -->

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
- build: aMendedHold
- unit: TOOL-aMendedHold-3 · spec memory/builds/aMendedHold/spec/2026-12-02-spec-TOOL-aMendedHold-3.md
- brief: memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md
[/.claude/orientation-card.md]

This handoff is for build `aMendedHold`, unit `TOOL-aMendedHold-3`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-3-revision-1.md@de59eb9da9e1 class=claimed -->

```
> Revise the spec of TOOL-aMendedHold-3 at rev-2 so that its code citations name the blobs and
> lines the builder's divergence lists, and change nothing else of its design.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-3-revision-1.md@de59eb9da9e1 class=claimed -->

```
DIVERGENCE: spec section 4 (Design, "The cause, and where the defect sits" and "The fix") and section 5 (AC3's `figure:` line) pin their code citations to blobs that are not the files they name, and three cited gate lines are wrong. Nothing was written; the tree is as I found it.

1. `tools/workflows/check-review-join.sh@a1cc7710` — the oid `a1cc7710` is `tools/memory-tree/record-kinds.toml`. The gate's blob at HEAD and at base `41554698` is `36a91f7a`.
2. `tools/workflows/check-review-join.test.sh@ce07553f` (the two table rows, the "35 call sites ... at blob `ce07553f`" sentence, and AC3's `figure:` line) — the oid `ce07553f` is `tools/memory-tree/record_kinds.py`. The suite's blob at HEAD and at base is `f7a6fea1`. Both wrong oids are unit 1's files.
3. Gate line numbers, read at `36a91f7a`: `SELF_EXCLUDE` is defined at line 38 (spec says 40), the population filter is at line 120 (spec says 119), and the empty refusal's `echo` is at line 125 (spec says 124).

What the spec would have to say: section 4 cites `tools/workflows/check-review-join.sh@36a91f7a:38`, `:120` and `:125`, and `tools/workflows/check-review-join.test.sh@f7a6fea1:470` and `:507`; section 4's "35 `arm '` call sites" sentence and AC3's `figure:` line name blob `f7a6fea1`.

I returned rather than built because closing the spec freezes it, and the builder may not correct the citations.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-3-revision-1.md@de59eb9da9e1 class=claimed -->

```
1. Each unit of the build README's roster names one leg, or the legs that share one cause, and the
   leg's first failing reading. The spec diagnoses that reading to its cause.
2. The spec says whether the defect is in the product code or in the suite, and why.
3. The fix lands at the cause. Where the product is wrong the product changes; where the suite's
   fixture or expectation went stale against a deliberate product change, the suite changes to
   assert the current contract at least as strictly.
4. A leg that can close only by one of the forbidden moves is not fixed: the spec states the
   evidence, and the unit's outcome is a row of the owner-decision record.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-3-revision-1.md@de59eb9da9e1 class=claimed -->

```
The leg's argv from `tools/gate-legs.json`, with `{prefix}` = `tools`, run alone exits 1 at the
build's base `41554698f` and 0 at the fix commit. The count of assertions the suite prints at the
fix commit is not below the count at the base. A unit over several legs holds for each of them.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-3-revision-1.md@de59eb9da9e1 class=claimed -->

```
Each in-scope leg, alone. The pass legs after each unit's commit. No merge bar is run in this build
unless the owner asks for one.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-3-revision-1.md@de59eb9da9e1 class=claimed -->

```
No speed-up of a slow leg. Not the twelve legs that reach their ceiling alone, nor any leg over
1000 s (PINNED) (TOOL-aDietedBar-1). Not the seven standing owner decisions: `routed commits name a specced unit`, `portability
(shell lines only shrink)`, `shell hygiene (a quoting hazard)`, `slow suites carry the opt-in
block`, `roles catalogue`, `writing practice (records and units)`, `instruction envelopes`. Not
`govkit acceptance matrix`, `routed commits`, `spawn budget` or `leak shapes`, which two sibling
branches own. No charter change.
```

### input:spec

<!-- gov:fact key=record:memory/builds/aMendedHold/spec/2026-12-02-spec-TOOL-aMendedHold-3.md@4ee7f8623d92 class=claimed -->

```
# TOOL-aMendedHold-3 — the review-join suite's empty fixtures are empty again

**Status:** INPROGRESS · rev-1 · 2026-12-02 · node a · Tier-1 · base 41554698 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-13 TOOL-aMendedHold-14 |

<!-- /gen:spec-records -->

## 1. Goal

Two fixture trees of `tools/workflows/check-review-join.test.sh` are meant to hold no JavaScript in
the gate's population, and since TOOL-dBoundRoles-25 each holds one file. The fixtures are repaired
so both empty-refusal arms observe the refusal again, with every assertion unchanged.

## 2. Scope (IN)

- **S1** — The `$E` fixture of `tools/workflows/check-review-join.test.sh` no longer receives
  `script-views.js`, so its population is empty when the arm
  `discovery: an empty population is still not a pass` runs. Observed by AC1 and AC2.
- **S2** — The `$H4` fixture receives `script-views.js` only after the arm
  `an empty refusal names both directories` has run, and before the two arms that need the
  predicate. Observed by AC1 and AC2.
- **S3** — No assertion of the suite moves: the diff holds fixture-copy lines and comments only.
  Observed by AC3.

## 3. Non-goals (OUT)

- `tools/workflows/check-review-join.sh` and `tools/workflows/check-review-join.js`. The gate is
  right and is not edited; `SELF_EXCLUDE` in particular does not grow.
- Whether the empty refusal can still fire in a complete install, where the kit's own
  `script-views.js` is always in the population. That is a question about the gate's design, it is
  not this leg's red, and this unit does not answer it.
- The `$D` and `$N` fixtures, whose arms hold at the base.
- A new arm, and any change to an arm's label, expected substring or exit reading.

## 4. Design

### The cause, and where the defect sits

The defect is in the suite: two fixtures went stale against a deliberate product change.

The gate's population is every `*.js` git can see under the kit's prefix or `.claude/workflows/`,
less `SELF_EXCLUDE`, which names the three `check-review-join` files by basename
(`tools/workflows/check-review-join.sh@a1cc7710:40` and `:119`). An empty population prints
`the population is empty, which is not a pass` and exits 1 before the predicate is loaded
(`tools/workflows/check-review-join.sh@a1cc7710:124`).

Until commit `00a96bb43` (TOOL-dBoundRoles-25) the predicate read its views from a hook, which each
fixture carried under `.claude/hooks/`, outside the population. That commit moved the views to
`script-views.js` beside the predicate and changed both fixture copies to bring it along:

| Fixture | Line at the base | What it now holds in the population |
|---|---|---|
| `$E` | `tools/workflows/check-review-join.test.sh@ce07553f:470` | `<prefix>/workflows/script-views.js`, untracked |
| `$H4` | `tools/workflows/check-review-join.test.sh@ce07553f:507` | `scripts/<kit>/script-views.js`, committed by the fixture's `git add -A` |

`script-views.js` is not in `SELF_EXCLUDE`, so each population holds one file, the gate judges it
clean and exits 0, and both arms fail. That matches the base reading: the first arm did not see its
substring, and the second printed `rc=0`.

A read-only probe on 2026-12-02 built both fixture shapes in a throwaway repository and ran the
gate copy in each, with and without the views module:

| Fixture shape | Without `script-views.js` | With it |
|---|---|---|
| `$E`: one committed README, gate and predicate copied in | the empty refusal naming `tools/ or .claude/workflows/`, exit 1 | `clean`, exit 0 |
| `$H4`: gate and predicate under `scripts/workflows/`, a hook under `.claude/hooks/` | the empty refusal naming `scripts/ or .claude/workflows/`, exit 1 | `clean`, exit 0 |

The product is right. The views module is ordinary kit JavaScript and the gate should judge it;
excluding it would make the gate check less. The fixtures are wrong: they stopped being empty.

### The fix

- `$E` is used by one arm only, and that arm's refusal fires before the predicate loads. Its copy
  line drops `"$KIT_REL/script-views.js"` and keeps the gate and `check-review-join.js`.
- `$H4` is used by three arms. The first needs an empty population; the second and third need the
  predicate to run, so they need the views. The copy of `script-views.js` into
  `$H4/scripts/$WFK/` moves from the fixture's setup line to directly after the first arm's `case`,
  beside the two `bracket.js` copies. It is then untracked, which the population's `--others` read
  admits, and it is judged clean, so the second arm still sees only `.claude/workflows/review.js`.
- A comment at each site says why the views module is absent or late, naming TOOL-aMendedHold-3.

The arm labels, expected substrings and `rc` readings are untouched. The suite prints one `arm ok`
or `arm FAIL` line per arm, and the arm population does not change: 35 `arm '` call sites, PINNED
and measured 2026-12-02 at blob `ce07553f`, plus the `case` arms and the rule-5 pair.

### Files touched (estimate)

- `tools/workflows/check-review-join.test.sh`

### Alternatives rejected

- Adding `script-views.js` to `SELF_EXCLUDE` in the gate: it removes a file from the gate's
  population so the suite's red goes away, which this build forbids.
- A `.gitignore` line in each fixture hiding `script-views.js`: it does not hide the file in `$H4`,
  where `git add -A` has already tracked it, and it spends the escape hatch another arm of the same
  suite exists to test.
- Rewording the two arms to expect `clean`: it deletes the empty-population assertion.

## 5. Acceptance criteria

- **AC1** — When a throwaway repository under `%TEMP%/amh3` is built in the two shapes the fixed
  suite builds at the moment each empty arm runs, and `bash` runs each fixture's own copy of
  `tools/workflows/check-review-join.sh` from that fixture's root, the first prints
  `no JavaScript under tools/ or .claude/workflows/`, the second prints
  `no JavaScript under scripts/ or .claude/workflows/`, and each exits 1.
  Red when: `script-views.js` is still copied before the arm, so each prints `clean` and exits 0,
  observed 2026-12-02 at `41554698`.
  fixture: the probe builds both repositories and removes them; the tree holds none. The gate file
  is run as a copy inside the fixture, never over this repository.
- **AC2** — When `grep -n 'script-views.js" "\$E/' tools/workflows/check-review-join.test.sh` runs,
  it prints nothing. When `grep -n 'script-views.js\|an empty refusal names both directories' tools/workflows/check-review-join.test.sh`
  runs, the one line that copies `script-views.js` into `$H4/scripts/$WFK/` has a higher line
  number than the `arm ok` line carrying `an empty refusal names both directories`, and a lower one
  than the line assigning `out` for the second `$H4` run.
  Red when: either copy is left where it is at the base, so the first grep prints line 470 or the
  `$H4` copy sits on the setup line above the arm.
- **AC3** — When `git diff 41554698 -- tools/workflows/check-review-join.test.sh | grep -E '^[-+][^-+]' | grep -vcE '^[-+] *(mkdir|cp|#)'`
  runs, it prints 0, and `grep -c "^arm '" tools/workflows/check-review-join.test.sh` prints 35.
  Red when: an arm, a `case` reading or an expected substring is added, removed or reworded, so the
  first count is above 0 or the second is not 35.
  figure: 35 is PINNED, measured 2026-12-02 at blob `ce07553f`.

## 6. Gates

The main loop, not a pass, runs the leg alone: `review-join self-test` exits 1 at `41554698` with
two `arm FAIL` lines and 0 at the fix commit, and the count of `arm ok` lines it prints at the fix
commit is the base's count plus two. Both readings land in a record under `build/`. The legs named
below are the ones the path's guards trip; each is a suite, and none is run inside a pass.

`review-join self-test` · `tier2-review self-test` · `unattended-build self-test` · `spawn-guard self-test` · `verifier fan-out self-test`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 9. Reuse audit

`tools/codebase-map/reuse_lookup.py "self-test fixture repo whose gate population is empty refuses rather than passes"`
ranked name-token neighbours only and named no seam for this. The seam is the suite's own two
fixture blocks, `$E` and `$H4`, and its `arm` helper, all in
`tools/workflows/check-review-join.test.sh`; the fix reorders two copies inside them. No existing
seam fits a wider change, and none is made.

Recall terms used: record-kinds pocket witness row common-dir suite-grants review-join script-views empty population fixture
```

### task:reuse

<!-- gov:fact key=record:card/b4e95877-f742-4a40-be50-4bc10429b28d@d9b851d15efc class=claimed -->

```
each leg's own suite and the code it grades, argv from tools/gate-legs.json; the alone-run driver memory/builds/aDietedBar/build/2026-12-02-build-TOOL-aDietedBar-1-alone.py; no new mechanism is planned.
```

### card:route

<!-- gov:fact key=record:card/b4e95877-f742-4a40-be50-4bc10429b28d@d9b851d15efc class=claimed -->

```
- build: aMendedHold
- unit: TOOL-aMendedHold-3 · spec memory/builds/aMendedHold/spec/2026-12-02-spec-TOOL-aMendedHold-3.md
- brief: memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md
```

### allowance

- memory/builds/aMendedHold/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/aMendedHold/prompts/2026-12-02-prompt-TOOL-aMendedHold-3-2-prompt-writer.md]
