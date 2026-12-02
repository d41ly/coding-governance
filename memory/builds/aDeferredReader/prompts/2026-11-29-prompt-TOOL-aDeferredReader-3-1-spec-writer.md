**Serves:** log TOOL-aDeferredReader-3
**Caused-by:** TOOL-aDeferredReader-3

# gov-spec-writer handoff — TOOL-aDeferredReader-3

<!-- gov:handoff role=gov-spec-writer build=aDeferredReader unit=TOOL-aDeferredReader-3 path=memory/builds/aDeferredReader/prompts/2026-11-29-prompt-TOOL-aDeferredReader-3-1-spec-writer.md role-sha=91ec0ce505aa task-sha=bdcc1046f3da -->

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
- build: aDeferredReader
- unit: TOOL-aDeferredReader-2 · spec memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-2.md
- brief: memory/builds/aDeferredReader/prompts/2026-11-28-prompt-TOOL-aDeferredReader-2-brief.md
[/.claude/orientation-card.md]
[memory/builds/aDeferredReader/prompts/2026-11-29-prompt-TOOL-aDeferredReader-3-1-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aDeferredReader`, unit `TOOL-aDeferredReader-3`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### brief:prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Extend this build

> Extend the scan (Recommended)

### brief:goal

`origin/main` at `03ef4e6c0` reds `arm_reader_coverage` on four dBoundRoles keys whose readers exist:
- `prompts.author`
- `roles.effort.<role>`
- `roles.effort.<workflow>.<stage>`
- `roles.effort.default`

The scan misses each read, because the key reaches the read call through a name that `MODULE_CONSTANT` does not bind. `READER_SHAPES` should follow those names, so the arm finds the four readers and the merged tree's `policy check` exits 0.

### brief:items

1. **A JS module constant passed by name.**
   - `tools/roles/spawn-guard.js@03ef4e6c:405` binds `const PROMPTS_AUTHOR_KEY = 'prompts.author'`, and `:409` reads `readPolicy(PROMPTS_AUTHOR_KEY, { repo: root })`.
   - The by-name shape and its binding cover `.js`, `.mjs` and `.cjs` files, as they now cover `.py`.
2. **A Python name bound inside a function to a literal, or to a literal joined with a name**, then passed to a call.
   - `tools/roles/roles_lib.py@03ef4e6c:2082-2086` binds `source = "roles.effort." + slot` and `source = "roles.effort.default"`, then reads `read_policy_setting(source, root)`.
   - The joined text is spelled as the existing joined shape spells it, the name spliced in as `{name}`.
3. **A Python name bound by a `for` over a tuple of literals.**
   - `tools/roles/roles_lib.py@03ef4e6c:2125-2126` reads `for source in (f"roles.effort.{name}.{key}", f"roles.effort.{slot}", "roles.effort.default"):` and then `read_policy_setting(source, root)`.
   - Each literal of the tuple is a text the name binds.
4. **A fixture sub-case per new shape.**
   - Each is a planted repository whose only read of its key goes through the shape.
   - Each is green with the shape and red when the shape is dropped, so the arm reports `has no reader`.
5. **The docs.** The page that lists the reader shapes names each new one, and so does the kit README's table of them.

### brief:acceptance

- On the tree that merges `origin/main` into this branch, `python tools/policy/check_policy.py` exits 0. `arm_reader_coverage` reads `0 finding(s)`, and none of the four dBoundRoles keys prints `has no reader`.
- Each new sub-case is green at the built commit and red on its staged break, which drops its shape.
- The three dTotalRecall dispositions still print.
- The `reader-coverage`, `reader-coverage-declared`, `reader-coverage-relocated`, `reader-quoted-pattern`, `reader-coverage-carried` and `reader-coverage-deferred` fixtures each still exit 0, run alone.

### brief:gates

The `policy check` leg, `policy fixtures` run on demand for the reader-coverage cases (it is a held kit self-test), and the full bar (`bash tools/run-gates/run-gates.sh`).

### brief:non-goals

- Editing `tools/roles/roles_lib.py`, `tools/roles/spawn-guard.js` or any other reader's code.
- Editing `tools/policy/catalogue.toml`, `presets.toml`, `unsummarised-keys.txt` or `unscanned-readers.txt`.
- Changing the deferred disposition, landed-owner derivation or the landed revision.
- Following a name across files, or through a call's return value.
- `tools/loop/position.py` and `tools/memory-tree/routed_commits.py`.
- The `kit-root-threaded` bypass.

### task:reuse

`design_lib.CARRY` / `parse_binding_lines` (`tools/memory-tree/design_lib.py@0a82987f:121`, `:386`) for the node binding, reached through `policy.load_design_lib`; `tree_lib.HDR_RE` and `tree_lib.TERMINAL` for the status token, as `derive_landed_builds` reads them (`tools/policy/check_policy.py@8874852d:793`); the existing `disposed` lines of `check_reader_coverage` (`:976`).

### card:route

- build: aDeferredReader
- unit: TOOL-aDeferredReader-2 · spec memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-2.md
- brief: memory/builds/aDeferredReader/prompts/2026-11-28-prompt-TOOL-aDeferredReader-2-brief.md
[/memory/builds/aDeferredReader/prompts/2026-11-29-prompt-TOOL-aDeferredReader-3-1-spec-writer.md]
