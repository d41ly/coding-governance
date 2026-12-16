**Serves:** log TOOL-dLinkedLibrary-44
**Caused-by:** TOOL-dLinkedLibrary-44

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-44

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-44 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-44-1-prompt-writer.md role-sha=05124eca6a8e task-sha=a6226b8f76b6 -->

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
[memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-44-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-44`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:c444235e7273 class=claimed -->

Revise unit 44 to rev-2 against the tree and unit 4 rev-7: re-verify each name it takes from unit 4's resolve arm, scan and lexer half, and re-cite its two positional code cites by symbol.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:0c324e237777 class=witnessed -->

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

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-44`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-44-alignment-brief.md@717480493439 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-44-alignment-brief.md@717480493439 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-44.md` (rev-1) to rev-2 so its build pass
can build it as written against the tree at `88e32930e` and against TOOL-dLinkedLibrary-4 at rev-7, which builds now.
Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as an
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-44-alignment-brief.md@717480493439 class=claimed -->

```
- **R1 — its producer moved after rev-1.** TOOL-dLinkedLibrary-4 is at rev-7. Re-verify by symbol every name this
  spec takes from it: `check_resolve(root, conf)` (its S7, whose `every-comment-ref` population is the comment lines
  of the files S3 scans), `scan_annotations` and its `gov:` narrowing (S3), `extract_comment_spans` and
  `resolve_lex_profile` (S4), and the summary and `unarmed` contract of its S9, which exits 0. A claim that
  diverges is an R item of its own.
- **R2 — positional cites.** Section 4 cites code as a bare `path:line` (2 hits DERIVED by
  `grep -c -E '[.](py|sh|js|toml|md):[0-9]'` on the spec at `88e32930e`); re-cite each as `path#symbol`, or
  blob-pinned where no symbol fits, and re-read the figure each cites.
- **R3 — the section 8 fork F1.** Keep its resolution unless R1 voids its premise.
- Re-verify every other claim the spec makes about current code at `88e32930e` and cite it as `path#symbol`; a
  claim that no longer holds is an R item of its own, named in the revision line. Name each hand-off change to the
  units its Edges block lists, in that line.
- List the items and this brief in the section 9 rev-2 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-44-alignment-brief.md@717480493439 class=claimed -->

```
- Unit 44 is at rev-2 with every item folded; its section 9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names, a name TOOL-dLinkedLibrary-4 rev-7
  mints excepted where the spec says it is unit 4's.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-44` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-44-alignment-brief.md@717480493439 class=claimed -->

```
Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-44-alignment-brief.md@717480493439 class=claimed -->

```
- Code. The builder runs after this.
- Any spec but unit 44.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-44.md@18d4618f5e7c class=claimed -->

```
# TOOL-dLinkedLibrary-44 — the resolve arm's default population: every comment line of every profiled file, not only files that carry a note

**Status:** DEFERRED · rev-1 · 2026-10-26 · node d · Tier-2 · base 5fede642 · streams tooling · order 13 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-44-deviation-441.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-44-deviation-441.md) | deviation | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 22 at HIGH**, report item **R8**. No other id shares the item.

`TOOL-dLinkedLibrary-4` S3 limits the scanned files to those `git grep -l "gov:(note|feature|end)"`
returns, and its S7 grades only comment lines of scanned files, yet its Rollout says the default
`every-comment-ref` grades the existing comment citations. At base no tracked file outside the memory
root carries those words, so the default resolve arm grades nothing. `TOOL-dLinkedLibrary-11` seeds
`annotation-resolve-legacy` from it, an empty seed, and deletes drift's
`source_cited_ids_resolving_to_no_record`, which scans every tracked non-memory file and holds 2
findings today: a green gate over an empty population takes the place of a signal that read the
citations.

This unit gives `every-comment-ref` its own population, every comment line of every tracked file
outside the memory root the lexer can profile, and keeps the `gov:` narrowing for note rows alone. It
repairs `TOOL-dLinkedLibrary-4` and builds one step after it (order 13).

## 2. Scope (IN)

- **S1** — The population. `scan_comment_lines(root, rev=None)` in `tools/memory-tree/annotations.py`
  yields `(path, line, text)` for every comment line, through `extract_comment_spans`, of every tracked
  file outside the memory root whose profile `resolve_lex_profile` finds by extension or shebang
  (`TOOL-dLinkedLibrary-4` S4), with no `gov:` narrowing. Observed by AC1 and AC3.
- **S2** — The arm. Under `every-comment-ref`, `check_resolve` (`TOOL-dLinkedLibrary-4` S7) grades S1's
  lines; under `notes` it grades `refs=` of the rows `scan_annotations` returns, whose `gov:` narrowing
  (`TOOL-dLinkedLibrary-4` S3) is unchanged and applies to note rows only. Observed by AC1 and AC2.
- **S3** — The summary says what it read. Under `every-comment-ref` the arm prints `annotations: resolve:
  <n> comment line(s) over <f> file(s) · <k> findings`; it prints `unarmed` only when no tracked file
  outside the memory root has a profile, or, under `notes`, when no note exists. Observed by AC2 and
  AC3.
- **S4** — The seed is not empty. At this pass's tip, `annotations.py check --only resolve` under the
  default reads a non-zero count of comment lines, so `TOOL-dLinkedLibrary-11`'s seed reads the
  citations the drift signal read in comments. Observed by AC3.

## 3. Non-goals (OUT)

- The citation grammar of a `memory/` path in prose (globs, placeholders, `:line` tails): id 68's item
  in `TOOL-dLinkedLibrary-52`.
- The defined-id set `check_resolve` compares against: id 31's item in `TOOL-dLinkedLibrary-52`.
- Citations outside comment lines: `TOOL-dLinkedLibrary-4` S7 grades comment lines, which is the
  clause's population; an id in a string literal is not a citation.
- The legacy ledger and the deletion of the drift builder: `TOOL-dLinkedLibrary-11`'s.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-4` — `check_resolve`, `scan_annotations` and `extract_comment_spans`, whose default population S1 and S2 widen (id 22)
- **hands-off** `TOOL-dLinkedLibrary-11` — `scan_comment_lines`, the non-empty default population its `annotation-resolve-legacy` seed reads (id 22)
- **hands-off** `TOOL-dLinkedLibrary-52` — `scan_comment_lines`, the population unit 52's citation cut reads (id 68)

## 4. Design

### Evidence

- `TOOL-dLinkedLibrary-4` §4 Evidence: `git grep -n -E "gov:(note|feature|end)\b" -- tools skills
  .githooks` returns no line at base.
- `build_source_cited_ids_with_no_record` (`tools/drift-audit/drift_report.py:2204`) reads every tracked
  file outside the memory root (:2236-2250), and its pin is
  `"source_cited_ids_resolving_to_no_record": 2` (`tools/drift-audit/drift_signals.py:308`).
- At HEAD `823440497`, `git ls-files` lists 473 tracked files outside `memory/`, 262 of them `.py`,
  `.sh`, `.js` or `.ts`, the population S1 profiles (PINNED at that commit).

### The two scopes

| `annotations.resolve-scope` | Lines graded | Population read by |
|---|---|---|
| `notes` | each note's `refs=` | `scan_annotations`, narrowed to files carrying `gov:` |
| `every-comment-ref` (default) | each id and `memory/` path in any comment line | `scan_comment_lines`, every profiled tracked file |

### Files touched (estimate)

- `tools/memory-tree/annotations.py`: S1 to S3, and the plants of §6

### Alternatives rejected

- **Narrowing the default to files with a note, and saying so.** It leaves the drift signal's
  population ungraded once unit 11 deletes that signal, the empty-gate shape the finding names.
- **Reading whole files, as the drift builder does.** The clause grades comment citations; a whole-file
  scan reads string literals and fixtures as citations.

## 5. Production-readiness checklist

- security — read-only over tracked blobs, through the lexer, no shell.
- perf / scale — the lexer over every profiled file once per run, 262 source files at `823440497`; the
  `annotations` leg's ceiling bounds it.
- error / empty / loading states — S3: `unarmed` only over a tree with no profiled file.
- observability — the summary prints lines, files and findings.
- risks — existing dangling comment citations red until unit 11's legacy holds them, as
  `TOOL-dLinkedLibrary-4` §5 already says; no leg runs the arm before that unit.
- testing — the plants of §6.
- migration — none.
- user docs — `help/annotations.md` already names the two scopes; no sentence changes.

## 6. Acceptance criteria

- **AC1** — When `python annotations.py --fixture --plant comment-ref-no-note` runs `check --only resolve`
  over a tree holding no `gov:` line and one plain comment citing an undefined id of an anchored slug,
  it exits 1 naming that line.
  Red when: the default grades nothing in a tree with no note.
- **AC2** — When the same plant runs under a planted `annotations.resolve-scope = "notes"`, it prints
  `annotations: resolve: unarmed` and exits 0.
  Red when: `notes` grades plain comments, or an empty note population prints a green count.
- **AC3** — When `python annotations.py check --only resolve` runs at this pass's tip under the default,
  its summary names a non-zero count of comment lines and files.
  Red when: the default reads zero lines over a tree holding profiled source files.
  figure: DERIVED at the pass; 262 profiled source files at `823440497`.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/annotations.py · covers AC1 AC2 · the `comment-ref-no-note` plant under both scopes, the failing case staged by narrowing `every-comment-ref` to files carrying `gov:` · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 4 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 22
  (HIGH, item R8).

## 10. Reuse audit

The seams extended are `TOOL-dLinkedLibrary-4`'s `extract_comment_spans` and `resolve_lex_profile` in
the lexer block, read for every profiled file rather than re-implemented, and `check_resolve`, whose
population S2 selects by scope. `python tools/codebase-map/reuse_lookup.py "read the paths a shell
command reads"` ranked `read`, `read_text` and `read_conf`, none a comment scanner, so no existing seam
fits beyond the lexer block.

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
[/memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-44-1-prompt-writer.md]
