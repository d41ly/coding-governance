**Serves:** log TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

# gov-spec-writer handoff — TOOL-aDeferredReader-1

<!-- gov:handoff role=gov-spec-writer build=aDeferredReader unit=TOOL-aDeferredReader-1 item=- path=memory/builds/aDeferredReader/prompts/2026-11-30-prompt-TOOL-aDeferredReader-1-6-spec-writer.md role-sha=5ce6294ca2bd task-sha=b33ba8fb787a -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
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
  then GREEN at the close.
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
[/.claude/agents/gov-spec-writer.md]

## Task

[AGENTS.md#practices-at-design · Level 0 · Non-negotiable project instructions, always enforced unless the owner explicitly overrides them; the override is recorded]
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
[/AGENTS.md#practices-at-design]

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: aDeferredReader
- unit: TOOL-aDeferredReader-3 · spec memory/builds/aDeferredReader/spec/2026-11-29-spec-TOOL-aDeferredReader-3.md
- brief: memory/builds/aDeferredReader/prompts/2026-11-29-prompt-TOOL-aDeferredReader-3-brief.md
[/.claude/orientation-card.md]
[memory/builds/aDeferredReader/prompts/2026-11-30-prompt-TOOL-aDeferredReader-1-6-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aDeferredReader`, unit `TOOL-aDeferredReader-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Revise the TOOL-aDeferredReader-1 spec at memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md from rev-8 to rev-9. The revision closes the two items of the round-5 review, in the form brief:items states them: item 1 is the design_lib load, item 2 is the gotcha. Carry brief:acceptance and brief:gates into the spec's criteria and gates, and hold to brief:non-goals.

Framed by: memory/builds/aDeferredReader/prompts/2026-11-30-prompt-TOOL-aDeferredReader-1-5-prompt-writer.md task-sha=9f2f1128a6a3

### brief:prompt

<!-- gov:fact key=record:memory/builds/aDeferredReader/prompts/2026-11-30-prompt-TOOL-aDeferredReader-1-revision-8.md@d933858bfc66 class=claimed -->

```
> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Fix pass now (Recommended)

> Fix pass for both
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aDeferredReader/prompts/2026-11-30-prompt-TOOL-aDeferredReader-1-revision-8.md@d933858bfc66 class=claimed -->

```
Revise `memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md` from rev-8 to rev-9, then build it. The revision closes both items of `memory/builds/aDeferredReader/reviews/2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round5.md`, CLEAN WITH FIXES, with the fixes their skeptics judged sound.
- Item 1, medium: `read_key_carriers` loads `design_lib` through `policy.load_design_lib` (`tools/policy/check_policy.py@0494bb8a:768`). That resolves the kit with `policy.py`'s own `resolve_kit_dir` (`tools/policy/policy.py@92e58bd5:1264`). The `kit-root-threaded` sub-case swaps only check_policy's global (`tools/policy/check_policy.py@0494bb8a:4712`), so the swap never guards the `design_lib` load.
- Item 2, low: the round-4 fix added no record to `memory/gotchas/rule-stated-with-no-check-that-fails.md`. That gotcha has no rule that a rule of several clauses needs one red per clause.
- The owner chose to fix item 1 here, although the original brief left the `kit-root-threaded` bypass out of scope. The full-fixture-run bypass that rev-4's non-goal names stays out of scope.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aDeferredReader/prompts/2026-11-30-prompt-TOOL-aDeferredReader-1-revision-8.md@d933858bfc66 class=claimed -->

```
1. **The design_lib load (spec, then builder).**
   - Load `design_lib` through a check_policy-local loader that reads the module-global `resolve_kit_dir`, for example `load_design_lib(kit)` beside `load_tree_lib`. `read_key_carriers` calls it through `load_or_refuse`.
   - Staged alone, the load reverted to `load_or_refuse(policy.load_design_lib, KIT)` makes `reader-coverage-carried`'s `kit-root-threaded` sub-case red as `refused`, naming the non-copy root. Unbroken, it holds.
   - The README's kit-root-threaded sentence then holds for the `design_lib` load.
2. **The gotcha (spec; builder).**
   - `memory/gotchas/rule-stated-with-no-check-that-fails.md` gains a `## Where it bit` paragraph for aDeferredReader's round 4, item 1 (TOOL-aDeferredReader-1 rev-7 to rev-8).
   - It gains a `## The fix` bullet: a rule made of several clauses gets one sub-case per clause, each seen red with that clause alone dropped, and one full revert does not count.
   - `memory/gotchas/INDEX.md` is re-rendered.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aDeferredReader/prompts/2026-11-30-prompt-TOOL-aDeferredReader-1-revision-8.md@d933858bfc66 class=claimed -->

```
- `python tools/policy/check_policy.py --fixture reader-coverage-carried` exits 0 with 0 WRONG, run alone.
- With `read_key_carriers`' load reverted to `load_or_refuse(policy.load_design_lib, KIT)`, uncommitted, that run prints `kit-root-threaded` WRONG and exits 1.
- `python tools/policy/check_policy.py --fixture reader-coverage-deferred` still exits 0 with 0 WRONG, run alone.
- `python tools/policy/check_policy.py` exits 0 on the tree with `arm_reader_coverage · 0 finding(s)` and the three dTotalRecall dispositions.
- The gotcha's new paragraph and bullet are present, and `python tools/memory-tree/gotchas.py --check` exits 0.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aDeferredReader/prompts/2026-11-30-prompt-TOOL-aDeferredReader-1-revision-8.md@d933858bfc66 class=claimed -->

```
The `policy check` leg, `policy fixtures` (the reader fixtures run alone), and the full bar (`bash tools/run-gates/run-gates.sh`).
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aDeferredReader/prompts/2026-11-30-prompt-TOOL-aDeferredReader-1-revision-8.md@d933858bfc66 class=claimed -->

```
- The `kit-root-threaded` bypass in the full fixture run, which rev-4's non-goal names.
- Both left-shift gate suggestions of the round-5 review: an arm over direct `policy.load_*` calls, and a `memory hygiene` arm over class dispositions.
- Changing `read_spec_token`, the disposition, its printed line, or which keys it disposes.
- TOOL-aDeferredReader-3, `tools/policy/policy.py`, `tools/memory-tree/gen_build_index.py`, `tools/loop/position.py` and `tools/memory-tree/routed_commits.py`.
```

### task:reuse

<!-- gov:fact key=record:card/d21223e6-95a7-4a7e-84cb-dd51bea5b147@1c57f430112c class=claimed -->

```
`design_lib.CARRY` / `parse_binding_lines` (`tools/memory-tree/design_lib.py@0a82987f:121`, `:386`) for the node binding, reached through `policy.load_design_lib`; `tree_lib.HDR_RE` and `tree_lib.TERMINAL` for the status token, as `derive_landed_builds` reads them (`tools/policy/check_policy.py@8874852d:793`); the existing `disposed` lines of `check_reader_coverage` (`:976`).
```

### card:route

<!-- gov:fact key=record:card/d21223e6-95a7-4a7e-84cb-dd51bea5b147@1c57f430112c class=claimed -->

```
- build: aDeferredReader
- unit: TOOL-aDeferredReader-3 · spec memory/builds/aDeferredReader/spec/2026-11-29-spec-TOOL-aDeferredReader-3.md
- brief: memory/builds/aDeferredReader/prompts/2026-11-29-prompt-TOOL-aDeferredReader-3-brief.md
```

### framing:added

Write the spec only. The builder builds from it afterwards, so the "then build it" in brief:goal is not part of this pass.

### framing:no-stop

The job is complete when the rev-9 spec holds both items of brief:items, carries a rev bump and its revision-log line, and has every section its format requires. Your three gates must also run clean over it: the naming lexicon, `check-memory-hygiene.sh --only 12 --spec <path>` and `check-spec-tokens.py --spec <path>`.
[/memory/builds/aDeferredReader/prompts/2026-11-30-prompt-TOOL-aDeferredReader-1-6-spec-writer.md]
