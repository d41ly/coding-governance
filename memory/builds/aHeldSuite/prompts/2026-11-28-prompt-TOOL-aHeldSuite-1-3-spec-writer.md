**Serves:** log TOOL-aHeldSuite-1
**Caused-by:** TOOL-aHeldSuite-1

# gov-spec-writer handoff — TOOL-aHeldSuite-1

<!-- gov:handoff role=gov-spec-writer build=aHeldSuite unit=TOOL-aHeldSuite-1 path=memory/builds/aHeldSuite/prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-3-spec-writer.md role-sha=91ec0ce505aa task-sha=29c3c7343b14 -->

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
- build: aHeldSuite
- unit: TOOL-aHeldSuite-1 · spec memory/builds/aHeldSuite/spec/2026-11-28-spec-TOOL-aHeldSuite-1.md
- brief: memory/builds/aHeldSuite/prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-brief.md
[/.claude/orientation-card.md]
[memory/builds/aHeldSuite/prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-3-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aHeldSuite`, unit `TOOL-aHeldSuite-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

> Allow the one line (Recommended)

### brief:goal

Revise the spec to rev-4 and build three more inline red fixes, each followed by its red-fix record, the reds that
the close's direct runs at 743f3709c found once items 2 and 4 let both suites run further. §7 F1 (a) covers the two
drift-audit ones; the owner allowed the one `drift_report.py` line, answering "Allow the one line (Recommended)" to
"Ten drift-audit gate-health arms are red because the `--gate-health --fixture` mode in
tools/drift-audit/drift_report.py copies only build_records.py, design_lib.py and tree_lib.py into its scratch repo.
build_records.py now also needs id_grammar.py and backlog.py. The fix adds those two names to one tuple (prototyped: all
five fixture cases pass). The spec lists drift_report.py as a non-goal, so your F1 ruling says file it. Allow this
one-line fixture change in drift_report.py, or file it?" §3's Non-goal on `drift_report.py` is narrowed to admit
exactly that tuple and nothing else in the file.

Every fix below was prototyped by the main loop in a scratch copy of the tree under `%TEMP%/hsp`: each red reproduced
first, then green with the fix.

### brief:items

5. `tools/codebase-map/selftest.py#test_remedy_paths_are_real`: the e2e fixture's `(repo / ".git").mkdir()` becomes a
   real repository with one commit, made after the fixture files are written and before `--scaffold` runs:
   `git init -q`, `git add -A`, `git commit -qm "e2e fixture" --no-verify`, under an env with `GIT_CONFIG_GLOBAL`
   set to `os.devnull`, `GIT_CONFIG_NOSYSTEM=1` and author and committer names and emails set. Red at HEAD:
   `map_lib.MapError: --seed-baseline: no HEAD: fatal: not a git repository ..., so the seeded rows have no sha to
   carry` (`tools/codebase-map/gen_map.py@4f3a12aa:168`). Caused by 3a7a51471 (TOOL-dWitnessedBar-16), which made
   `--seed-baseline` read HEAD's sha; masked until item 2 by the coverage_join red at the same arm. Leg
   `codebase-map kit selftest`, record under `memory/builds/dWitnessedBar/build/`, unit TOOL-dWitnessedBar-16.
6. `tools/drift-audit/selftest.py#test_source_cited_ids`: the arm "citations: the report returns in a tree with
   drift-audit and no id grammar kit" tests `(r / resolve_grammar_name() / "id_grammar.py").exists()`, not the
   directory alone. Red at HEAD: "the fixture unexpectedly has an id grammar kit beside it". `resolve_grammar_name()`
   answers `memory-tree` since 2d03321ab, and since 3a7a51471 `make_repo` lays out `memory-tree/` for the ledger
   factory without `id_grammar.py`, so the directory exists and the kit does not. Caused by 3a7a51471. Leg
   `drift-audit selftest`, record under `memory/builds/dWitnessedBar/build/`, unit TOOL-dWitnessedBar-16.
7. `tools/drift-audit/drift_report.py`, the gate-health `--fixture` mode's copy list
   `("memory-tree", ("build_records.py", "design_lib.py", "tree_lib.py"), …)` gains `backlog.py` and `id_grammar.py`,
   sorted. Red at HEAD: ten gate-health arms, `ModuleNotFoundError: No module named 'id_grammar'`; with only
   `id_grammar.py` added, `No module named 'backlog'`, imported lazily by `tree_lib.read_policy_value` through
   `id_grammar.read_slug_policy`. Caused by 202a354a4 (TOOL-dTotalRecall-5), which made `build_records.py` import
   `id_grammar`. Leg `drift-audit selftest`, record under `memory/builds/dTotalRecall/build/`, unit TOOL-dTotalRecall-5.

### brief:acceptance

Both suites exit 0 run directly at the branch head. Items 5 to 7's arms FAIL at 743f3709c and pass after their fix.
`build_records.py join red-fix` reads 0 owed.

### brief:gates

`codebase-map kit selftest` and `drift-audit selftest`, run directly; the full bar `bash tools/run-gates/run-gates.sh`,
when no lander runs.

### brief:non-goals

No change to `coverage_join.py`, `legacy_ledger.py` or `compare_base.py`, and in `drift_report.py` nothing but item 7's
tuple. Nothing under `tools/loop/position.py`, `tools/memory-tree/routed_commits.py` or `tools/policy/`. No
`GATE_SELFTESTS=1` bar, no other held suite, no landing without the owner's explicit ask.

### input:spec

memory/builds/aHeldSuite/spec/2026-11-28-spec-TOOL-aHeldSuite-1.md

### task:reuse

each fix reuses the seam already in the file: the memory-tree copy test_shell_layer's fixture makes (tools/codebase-map/selftest.py@6bfe7f23:2636), the ledger row form memory/project/trace-waiver.txt carries, build_records.py new red-fix for the records.

### card:route

- build: aHeldSuite
- unit: TOOL-aHeldSuite-1 · spec memory/builds/aHeldSuite/spec/2026-11-28-spec-TOOL-aHeldSuite-1.md
- brief: memory/builds/aHeldSuite/prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-brief.md
[/memory/builds/aHeldSuite/prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-3-spec-writer.md]
