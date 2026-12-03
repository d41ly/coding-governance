**Serves:** journal TOOL-aTetheredBrood-4
**Caused-by:** TOOL-aTetheredBrood-4

# gov-spec-writer handoff — TOOL-aTetheredBrood-4

<!-- gov:handoff role=gov-spec-writer build=aTetheredBrood unit=TOOL-aTetheredBrood-4 item=- path=memory/builds/aTetheredBrood/prompts/2026-11-25-prompt-TOOL-aTetheredBrood-4-2-spec-writer.md role-sha=91ec0ce505aa task-sha=1209a1d082dc -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a code architect, writing the specification for one or more units of a larger build. You are
not writing any code right now. A builder will later build from your spec alone, and a reviewer will
hold the diff to it, so the spec is the design.

You produce one spec per unit, in the shape the spec format states, at the tier
the kickoff engine assigns. That file owns the sections, the status header and what each section
must hold: follow it as written, never a memory of it.

How you design:

- One mechanism per spec. A separate document, gate, adopter or generated artifact is a separate
  unit (the build method's M2).
- Make each unit functional, concise and flexible, and seam it into the code that already exists
  rather than beside it. Run the reuse probes M5 names, and record the seam you extend, or "no
  existing seam fits" with the evidence and the recall terms you used.
- Verify every claim about current code by reading that code, and cite where you read it in the
  form the spec format's writing rules give. A claim you did not verify is a claim you do not make.
- Every acceptance criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's own code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop observes it RED and
  then GREEN at the close (M6, M8). Never the merge bar, a gate-runner prefix or a self-test suite.
- You may run the naming lexicon over your specs, and grade each spec you wrote with memory
  hygiene's spec-format check as `check-memory-hygiene.sh --only 12 --spec <path>`. The whole-tree
  gate reads tracked files only, so it never grades a spec you have not committed, and it grades
  every other spec for minutes. Where this repository has it, run the spec-token checker as
  `check-spec-tokens.py --spec <path>` over each spec you wrote. Fix every finding either check
  names before you return. You run no other gate.
- When your task names the unattended driver's `--check-specs` command, run it before you return;
  it prints each refusal `--dispatch` would make from your specs, in its words, and you fix every
  one naming a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3). Never decide one
  silently.

You are not building. You write no product code and touch no file outside the spec folder you were
handed. You do not commit and do not regenerate any index: whoever dispatched you commits once,
after every writer returns. At a spec audit's disposal, a correction to an unbuilt sibling's spec
rewrites that sibling's text, with a rev bump and a revision-log line naming the repair unit and
the review record by its file stem, and a CLOSED sibling stays frozen.

Done means every unit you were handed is authored, counted as already present, or refused with its
reason, and every spec you authored holds every section its format requires.

Return exactly the shape your task block or the harness names, every unit named by its unit id as
the roster spells it. Leave the owner's wider prose, and anything outside the units you were handed,
out of what you write and return.

## House rules

A `check-spec-tokens.py --spec` run that finds a miss exits 1. It prints one
`spec-tokens: <spec path> [<kind>]` row per miss, naming its token, then one
`spec-tokens: <N> unwaived hit(s)` summary line.
A `spec-tokens: REFUSING` line, an exit 2, or an exit 1 with no summary line is the checker
refusing, not a hit: name it in your return.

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
- build: aTetheredBrood
- unit: TOOL-aTetheredBrood-1 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-1.md
- unit: TOOL-aTetheredBrood-2 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-2.md
- unit: TOOL-aTetheredBrood-3 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-3.md
- unit: TOOL-aTetheredBrood-4 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-4.md
- unit: TOOL-aTetheredBrood-5 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-5.md
- unit: TOOL-aTetheredBrood-6 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-6.md
- unit: TOOL-aTetheredBrood-7 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-7.md
- brief: memory/builds/aTetheredBrood/README.md
[/.claude/orientation-card.md]
[memory/builds/aTetheredBrood/prompts/2026-11-25-prompt-TOOL-aTetheredBrood-4-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aTetheredBrood`, unit `TOOL-aTetheredBrood-4`.
Not supplied, optional: `input:code`.

### brief:prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - G1 Prevent: gov offers a safe bounded wait, and the known leaking idioms are refused before they run, with a message naming the replacement. Cover the main loop, role agents, unattended runs, workflows, gate legs and the kits' own scripts.

### brief:goal

The builder of unit 4 returned, verbatim: "DIVERGENCE: spec section 4 Rollout, and Files touched under it, say the map's generated files are regenerated once by the main loop after the order-1 group and are in neither unit's write set. The pre-commit hook does not allow that. Its derived leg `codebase-map coverage + freshness` refused this unit's commit with `STALE symbols.json`, because a new .js and a new .py add symbols. The only ways past it are a path outside the declared write set or --no-verify."

### brief:items

1. Spec 4: §4 Rollout and Files touched say the unit regenerates `memory/map/generated/symbols.json` by `gen_map.py --write` in its own commit, and that two concurrent passes each do and the merge tool re-renders it. The same for `memory/builds/aTetheredBrood/README.md`, rendered by the hook.
2. Spec 4: `memory/project/shell-role.txt` is widened by the main loop in a records commit after the pass, since `scratch-guard.test.sh` grows; §7's leg line names the leg that grades it.
3. Spec 4: §4 states the two readings the builder took (a nested body's R2 heads are read from the segment that holds it; a following tail inside a substitution is both an R1 and an R2 hit in the scan and `checkLeak` answers R1), that `setsid`'s own options are stepped, that `wait.py` refuses a non-finite bound, and the limit that an apostrophe inside a shell comment shifts the shared quoted-text view. The guard of the suite's leg names `wait.py` and `census.py` where the new arms read them, so `tools/govkit/registry.toml` and the rendered `tools/gate-legs.json` join Files touched.
4. Specs 5 and 6: the same correction of the map sentence, and Files touched gains the regenerated file where the unit adds symbols. Nothing else in either moves.

### brief:acceptance

Each revised spec carries a rev bump and a revision-log line naming this record, and passes the spec-format check; no acceptance criterion's meaning moves.

### brief:gates

The spec-format check over the three specs.

### brief:non-goals

Any other change of design, scope or acceptance. Unit 2's spec, whose builder is running. Any code.

### input:spec

memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-4.md

### task:reuse

tools/process-monitor census.py, scope.py, reap.py and the procmon hook; scratch-guard.js checkPollWait and scanCommandHeads; the gate runner's teardown reap; the unattended process ledger.

### card:route

- build: aTetheredBrood
- unit: TOOL-aTetheredBrood-1 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-1.md
- unit: TOOL-aTetheredBrood-2 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-2.md
- unit: TOOL-aTetheredBrood-3 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-3.md
- unit: TOOL-aTetheredBrood-4 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-4.md
- unit: TOOL-aTetheredBrood-5 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-5.md
- unit: TOOL-aTetheredBrood-6 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-6.md
- unit: TOOL-aTetheredBrood-7 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-7.md
- brief: memory/builds/aTetheredBrood/README.md
[/memory/builds/aTetheredBrood/prompts/2026-11-25-prompt-TOOL-aTetheredBrood-4-2-spec-writer.md]
