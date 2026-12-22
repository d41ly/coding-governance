**Serves:** log TOOL-dOwnedPocket-1
**Caused-by:** TOOL-dOwnedPocket-1

# gov-spec-writer handoff — TOOL-dOwnedPocket-1

<!-- gov:handoff role=gov-spec-writer build=dOwnedPocket unit=TOOL-dOwnedPocket-1 item=- path=memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-6-spec-writer.md role-sha=dafc6ad3b3c1 task-sha=003a71225a7d -->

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
  then GREEN at the close; a slow suite runs only on the owner's typed opt-in.
- Your four gates, every finding fixed before you return: the lexicon; memory hygiene as
  `check-memory-hygiene.sh --only 12 --spec <path>`, the whole gate reading tracked files only;
  `check-spec-tokens.py --spec <path>` where this repository has it; and the writing-practice leg,
  whose pinned-facts arm reds an unpinned figure in a spec you fold.
- When your task names the unattended driver's `--check-specs` command, run it before you return,
  and fix every refusal it prints for a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3), resolved by
  `principle.p18` with its fork record, or held as `handoff.py owner-question --kind fork` answers.

At a spec audit's disposal, a correction to an unbuilt sibling's spec rewrites that sibling's text,
with a rev bump and a revision-log line naming the repair unit and the review record by its file
stem.

A task whose Goal opens `FOLD:` names deviation records of a built unit: fold them into its spec,
CLOSED or not, with one rev bump, one section 9 line naming each record by its file stem, and each
section a record's `Departs from` names rewritten to its `After`; change no status and no
criterion's label or number.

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
- runs a gate beyond its four — enforced by scratch-guard.js role-gate arm
- returns a spec missing a section its format requires — enforced by leg: memory hygiene
- writes outside its spec folder — unenforced: the role arm admits any spec folder
- commits or regenerates an index — unenforced: its dispatcher commits once
- decides a fork silently — unenforced: a fork is written (M3)
- makes a suite a criterion's command — unenforced: a suite arm is a New arm line
- edits a CLOSED spec beyond a deviation fold — unenforced: its correction is a new unit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: spec, in memory/builds/<slug>/spec/
- gate legs: memory hygiene, lexicon naming predicates, spec tokens (a spec's own names resolve), writing practice (records and units)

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
[memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-6-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dOwnedPocket`, unit `TOOL-dOwnedPocket-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Write the Tier-2 spec of TOOL-dOwnedPocket-1 at memory/builds/dOwnedPocket/spec/2026-12-22-spec-TOOL-dOwnedPocket-1.md, in memory/TEMPLATE-SPEC.md's shape. Build it from brief:goal, brief:items, brief:acceptance (A1-A5), brief:non-goals and the limitations the brief records. Cite the reuse scout record memory/builds/dOwnedPocket/build/2026-12-22-build-TOOL-dOwnedPocket-1-reuse-scout.md in section 10, with the recall terms the brief records. The spec designs a fix to the pocket arm, tools/memory-tree/record_kinds.py check_pockets. The arm grades every entry of the git common dir that all worktrees share against HEAD's registry alone. So a home that another branch's code writes reds every branch whose registry lacks that row. This happened when dLightToll's `.git/annotations/` cache held dGradedGrowth's close on 2026-12-20.

Framed by: memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-5-prompt-writer.md task-sha=52de01852d2d

### brief:prompt

<!-- gov:fact key=record:memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-brief.md@24f0e02bae8e class=claimed -->

```
Fix the record-kinds gate in coding-governance so it no longer grades the git common dir, which every worktree shares, against each branch's own registry. On 2026-12-20/21 dLightToll's session moved a hook cache to `.git/annotations/grammar-*.json` and later to `.git/gov/`. Every other branch whose registry did not yet list that home then went red on record-kinds ("RED pocket annotations: no row's home under the git common dir matches this entry of the common dir"). That blocked dGradedGrowth's close until the owner moved the file by hand. The evidence: `memory/builds/dGradedGrowth/RUN.md`'s hold-reason, `memory/builds/dGradedGrowth/build/2026-12-21-build-TOOL-dGradedGrowth-1-disposition-2.md`, `memory/builds/dLightToll/build/2026-12-20-build-TOOL-dLightToll-6-red-fix-1.md` and its deviation 4.

Done looks like this:
- A file another worktree's branch wrote into the shared common dir cannot red an unrelated branch's bar.
- The gate still catches an undeclared home that THIS branch's code writes, for example by judging the common dir against the union of homes declared on the default branch and this branch, or only paths this branch's tracked code names. Pick the design through the spec pass.
- The suite has a fixture reproducing the cross-branch red, seen red first, and the "what it does not check" line is stated.

This edits a shipped kit, so it is Tier-2. Open it as an unattended build through `/session-kickoff` and `/unattended --prompt`, land it with `GATE_JOBS=1 bash tools/push-main.sh` (on node d only one full bar may run at a time; check no other bar is running first), and report the landing.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-brief.md@24f0e02bae8e class=claimed -->

```
record-kinds' pocket arm stops redding a branch for a git common-dir entry another branch's code wrote, and keeps redding an undeclared common-dir home this branch's own code writes; a fixture reproduces the cross-branch red and is observed red at BASE first.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-brief.md@24f0e02bae8e class=claimed -->

```
1. A file another worktree's branch wrote into the shared common dir reds an unrelated branch's record-kinds leg, because `tools/memory-tree/record_kinds.py#check_pockets` grades every entry against HEAD's registry alone [planned TOOL-dOwnedPocket-1]
2. The arm still reds an undeclared home this branch's code writes; the judging rule is chosen in the spec pass from tested candidates [planned TOOL-dOwnedPocket-1]
3. The suite carries a fixture reproducing the cross-branch red, seen red first, and the arm's "what it does not check" text states the new limits [planned TOOL-dOwnedPocket-1]
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-brief.md@24f0e02bae8e class=claimed -->

```
- A1 A fixture repository with two branches: branch B's registry declares a common-dir home `<git-common-dir>/foreign/*` and the entry `foreign/` exists in the common dir; `record_kinds.py --check` on branch A, whose registry lacks that row, reds `pocket foreign` at BASE and passes after the unit, printing the entry as another branch's.
- A2 In the same fixture, an entry no registry on any branch declares, and which A's tracked code writes, still reds on A after the unit.
- A3 The arm's existing plants `pocket-stray` and `pocket-registered` stay green, and the new plant's arm is observed RED on its staged break and GREEN restored, recorded as a seen-red line.
- A4 The record-kinds docstring's "does not check" paragraph and the memory-tree README's arm description name the new rule and what it does not see; the memory-tree kit version is bumped.
- A5 `python tools/memory-tree/record_kinds.py --check` on this repository passes at the build tip.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-brief.md@24f0e02bae8e class=claimed -->

```
The merge bar `GATE_JOBS=1 bash tools/push-main.sh` green at the push boundary (node d runs one full bar at a time), the record-kinds leg and its plants run directly outside any pass. The held self-tests are not run (no `GATE_SELFTESTS=1`): the owner has not typed `slow suites:`, so the memory-tree self-test suite is named owed.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-brief.md@24f0e02bae8e class=claimed -->

```
- Moving, deleting or rewriting any file under the shared `.git` dir this run did not create.
- `tools/memory-tree/merge-rows.sh` and the code-purpose row re-dating, which sibling builds own.
- Any change to which homes the registry declares, beyond what the fixture needs.
- The record-kinds arms other than the pocket arm.
```

### task:reuse

<!-- gov:fact key=cmd:552f9ee905dd:de576f0811f6 class=witnessed -->

```
matched — 5 seam(s) · memory/builds/dOwnedPocket/build/2026-12-22-build-TOOL-dOwnedPocket-1-reuse-scout.md
- `tools/memory-tree/record_kinds.py:1204` (`check_pockets`) — the arm itself, which reds every non-`GIT_OWN` common-dir entry no working-tree row matches — extend this: gather the `<git-common-dir>/` home segments the way lines 1213-1214 already do, but from every ref's rows, then sort a no-row entry into foreign (some other ref declares it) or this branch's own (its code writes it); keep the `pocket <entry>` red only for the second case. Its docstring is where the does-not-check text goes.
- (a) `tools/memory-tree/record_kinds.py:372` (`read_record_kinds`) — another ref's registry rows — it reads only the working tree with tomllib; split out its parse-and-validate body (lines 379-385) so it runs on bytes, and feed it `record_kinds.py:288` `run_git(root, 'show', f'{ref}:{kit_rel}/{REGISTRY}')`, the `git show <rev>:<path>` pattern of `tools/memory-tree/design_lib.py:342` (`read_retired_ids`, with `cat-file -e <rev>^{commit}` at :339). Listing refs: `tools/branch-reconcile/branch_reconcile.py:407` `read_worktrees` and `:432` `read_refs` show the spelling, in another kit, so the pattern is copied, never imported. Prior art for a registry at a base ref: `tools/drift-audit/drift_report.py:743` `read_population_at_base`.
- (b) `tools/memory-tree/coverage_join.py:136` (`resolve_compare_base`) with `:81` (`resolve_remote`) — the default branch this branch is graded against — the memory-tree kit's own inline copy of `tools/lib/compare_base.py:16`; import it as `coverage_join.resolve_compare_base(root)`, as `tools/memory-tree/annotations.py:611` and `tools/memory-tree/legacy_ledger.py:34` do, adding no new inline block.
… 2 more

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/orientation/cd99cc53-bad1-43dc-9ac1-bcdc95cc98b0.md; it is neither copied nor pinned here.
```

### card:route

build dOwnedPocket · unit TOOL-dOwnedPocket-1 · spec -

### framing:population

The one unit TOOL-dOwnedPocket-1.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

No judging rule has been chosen yet. Choose it in this spec using M12 of memory/guides/BUILD-METHOD.md. For each candidate, record the test that would make it lose, the observation, and the test that rejects each loser.

Weigh at least these candidates:
(A) The union of HEAD's rows and the default branch's rows (coverage_join.resolve_compare_base).
(B) The union of HEAD's rows and the rows of every local branch tip and every worktree HEAD, read through the object store. Measured 2026-12-22: 44 refs under refs/heads and refs/remotes/origin carry 4 distinct record-kinds.toml blobs, and the batch read takes 0.15 s.
(C) Attribution: an entry that no HEAD row matches reds only where HEAD's tracked code names it.
(D) A combination.

Test the candidates against these scenarios:
S1: dGradedGrowth's timeline. The writing branch had not yet added its row when the other branch's bar ran: 6ee2c098 added the annotations row at 2026-12-20 23:44 +0200, after dGradedGrowth's hold at 23:01Z.
S2: this branch's own code writes an undeclared entry.
S3: a row is deliberately deleted while its pocket lingers. TOOL-dLinkedLibrary-116/118 relied on the arm redding that case.
S4: an adopter with one worktree and one branch, where the rule must reduce to today's.

Name what the chosen rule does not check, as a line for the arm's docstring paragraph.

Acceptance must include:
- the two-branch fixture plant, red at BASE first
- the existing pocket-stray and pocket-registered plants staying green
- the memory-tree README's arm text
- the memory-tree kit version bump

The files touched are limited to tools/memory-tree/record_kinds.py, tools/memory-tree/README.md and the kit version line, never tools/memory-tree/merge-rows.sh.

Before dating the spec, run python tools/check-spec-tokens.py --list and the pinned-facts check that the spec format requires.

### framing:no-stop

The job is complete when the spec file exists with every section the spec format requires and the judging rule is decided by M12 against S1-S4, with each loser's rejecting test recorded. Section 8 must hold no open fork. The four gates and the --list and pinned-facts checks must all run clean with every finding fixed.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-6-spec-writer.md]
