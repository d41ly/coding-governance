**Serves:** log TOOL-dLinkedLibrary-48
**Caused-by:** TOOL-dLinkedLibrary-48

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-48

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-48 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-48-1-prompt-writer.md role-sha=05124eca6a8e task-sha=b0fca91511d4 -->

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
- unit: TOOL-dLinkedLibrary-22 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-22.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-48-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-48`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:700236f5fa53 class=claimed -->

Frame the spec-writer's rev-3 revision of TOOL-dLinkedLibrary-48 from the revision brief: fold R1 to R4 so the spec builds at HEAD against TOOL-dLinkedLibrary-12 as built.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:21979c6295e1 class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-22 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-22.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-48`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-48-revision-brief.md@06fe467448d3 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-48-revision-brief.md@06fe467448d3 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-48.md` (rev-2, base `5fede642`)
so it can be built as written at HEAD. It repairs TOOL-dLinkedLibrary-12, which is CLOSED at `fbdeb0aee` and
red-fixed at `15e4f5beb`. That build settled part of what this spec designs. Fold each change below, and
re-read every other claim the spec makes about code at HEAD. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record
it as an §8 item RESOLVED (agent). The status stays `DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-48-revision-brief.md@06fe467448d3 class=claimed -->

```
- **R1 — the reader spelling as unit 12 built it.** S1 says a row's `reader` keeps gov's spelling,
  `tools/<home>/<file>` or `tools/<file>`, and resolves it through `resolve_kit_dir`. Unit 12 landed a
  different spelling: the header of `tools/memory-tree/marker-words.toml` and
  `tools/memory-tree/annotations.py#read_marker_words` spell a reader under the tool root as
  `{prefix}/<path under the tool root>`, joined onto `tree_lib.kit_rel()`'s directory, and a reader outside
  the tool root as its repository path. Restate S1 against that code: what a `{prefix}/` reader resolves to
  in an adopter's install, whether `resolve_kit_dir` is still the seam or the `{prefix}/` join already
  answers it, and what "not installed" means for each spelling. Keep one resolution rule.
- **R2 — the refusal as unit 12 built it.** `read_marker_words` refuses a row whose reader is neither
  `none` nor a tracked path, naming the row and its reader as written; that refusal is what S1's
  `not installed` reading replaces for a reader absent from this install. State which absent readers
  become `not installed` and which stay refused (a malformed spelling, say). The unit-12 fixture
  `untracked-prefix-reader` asserts the refusal text today: state what S5's plant and that fixture each
  expect after this unit, so the two do not contradict.
- **R3 — "appears nowhere" and the owner test.** Read `tools/memory-tree/annotations.py#check_marker_words`
  at HEAD. Restate S2's owned-rows test against the code: how a row's `owner` is matched to a build whose
  folder this repository's memory root holds, by which reader, and whether a seam already answers
  "does this unit id belong to a build here".
- **R4 — every other code claim.** Re-read at HEAD each `path:line` and symbol the spec cites, among them
  `tools/memory-tree/backlog.py#resolve_kit_dir`, the memory-tree `kit.toml` `include` rule, and
  `.governance/install.json`'s shape for S5's plant. Re-cite each as `path#symbol` or blob-pinned. If §7's
  leg line misses a leg a touched file's guard trips, add it.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-3 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-48-revision-brief.md@06fe467448d3 class=claimed -->

```
- The spec is at rev-3, with a §9 line naming R1 to R4 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-48-revision-brief.md@06fe467448d3 class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check pinned-facts`
over the revised spec.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-48-revision-brief.md@06fe467448d3 class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Re-opening a resolved fork beyond what R1 to R4 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-48.md@a4934a1fd635 class=claimed -->

```
# TOOL-dLinkedLibrary-48 — the marker registry in an adopter: a reader resolved through the install, and "appears nowhere" graded only on this repository's own rows

**Status:** DEFERRED · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 4 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-48-deviation-481.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-48-deviation-481.md) | deviation | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-48-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-48-revision-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 59 at HIGH**, report item **R12**. No other id shares the item.

`TOOL-dLinkedLibrary-12`'s `tools/memory-tree/marker-words.toml` holds gov's 21 words with readers at gov
paths, and ships as `engine` through the memory-tree kit's `include = "**"` rule
(`tools/memory-tree/kit.toml@eeb2a8c0:20-22`). Its S1 refuses a row whose reader is untracked, and its S3 refuses a
registered word no file carries. The spec never addresses adopters. In an adopter without the unattended
kit, or where gov-only suites such as `tools/lib/resolve-python.test.sh` are withheld, the `markers` arm,
and so the unguarded `annotations` leg, is red from install on.

This unit states the adopter envelope: a row's reader is resolved through the install, an absent reader
reads `not installed`, and the "appears nowhere" direction grades only rows this repository's own builds
own. It repairs `TOOL-dLinkedLibrary-12` and builds one step after it (order 4).

## 2. Scope (IN)

- **S1** — The reader, resolved. A row's `reader` keeps gov's spelling, `tools/<home>/<file>` or
  `tools/<file>`. `read_marker_words` (`tools/memory-tree/annotations.py`) resolves it in this install
  with `resolve_kit_dir(<home>, <file>, here)` (`tools/memory-tree/backlog.py@0ed0e6c1:1758`), or, for a file at
  the tool root, `<here>/../<file>`; a reader that resolves to nothing reads `not installed`, and the
  row stays registered. A `reader` that is neither `none` nor that shape is refused, naming the row.
  Observed by AC1 and AC2.
- **S2** — "Appears nowhere", owned rows only. `check_marker_words` reds a registered word no file
  carries only when the row's `owner` names a unit of a build whose folder this repository's memory
  root holds; every other row prints one line, `annotations: markers: <n> row(s) owned outside this
  repository — appears-nowhere not graded`. Observed by AC2 and AC3.
- **S3** — "Unregistered" stays live everywhere. A `gov:` word no row declares reds in any install,
  since every word a shipped kit file carries has a row. Observed by AC4.
- **S4** — The announcements. Each `not installed` reader prints `annotations: markers: not installed —
  <word>: <reader>` once per run, never as a green count. Observed by AC1.
- **S5** — The plant. `annotations.py --fixture --plant adopter-memory-tree-only` builds a scratch
  adopter holding only the memory-tree kit's files, a `.governance/install.json` naming them and one
  tracked file carrying `gov:kit`; `check --only markers` exits 0 printing S2's and S4's lines.
  Observed by AC2.

## 3. Non-goals (OUT)

- An adopter's own `gov:` words: the prefix is gov's, and S3 refuses one as it refuses any unregistered
  word.
- The registry's shipping role: it stays `engine`, gov's vocabulary, overwritten on update.
- The `legacy`, `note`, `feature` and `end` rows: `TOOL-dLinkedLibrary-40`'s and
  `TOOL-dLinkedLibrary-4`'s, read by S1 and S2 as every other row.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-12` — `read_marker_words`, `check_marker_words` and `marker-words.toml`, whose reader resolution S1 and owned-row rule S2 change (id 59)
- **hands-off** `TOOL-dLinkedLibrary-62` — S1's `not installed` reading and S2's owned-row split, which unit 62 joins so an owned row's missing reader stays red (id 26 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-64` — `adopter-memory-tree-only` and the README sentence, which unit 64 re-hosts and completes (ids 5, 21 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- `tools/memory-tree/kit.toml@eeb2a8c0:20-22` ships `include = "**"` as `engine`, and the kit declares `requires =
  []` (:7): an adopter may hold memory-tree alone.
- `TOOL-dLinkedLibrary-12` §4's census puts readers in the unattended kit, the hooks kit,
  `tools/lib/resolve-python.test.sh` (gov-internal), `tools/memory-tree/check-memory-hygiene.test.sh` and
  `tools/workflows/unattended-build.test.sh`, and its S1 and S3 refuse both an untracked reader and a word
  no file carries.
- `resolve_kit_dir` (`tools/memory-tree/backlog.py@0ed0e6c1:1758`) reads the install receipt, then probes
  `<here>/<home>/<anchor>` and `<here>/../<home>/<anchor>`, and raises `LookupError` naming the places
  looked, never a guessed prefix.

### The verdicts after S1 and S2

| Row | Reader resolves | Owner's build in this tree | Word carried | Verdict |
|---|---|---|---|---|
| any | yes | yes | no | red: registered and appears nowhere |
| any | yes | no | no | counted under "owned outside" |
| any | no | any | any | `not installed`, announced |
| any | any | any | yes | registered |
| none | — | — | a word with no row | red: unregistered |

### Files touched (estimate)

- `tools/memory-tree/annotations.py`: S1 to S5

### Alternatives rejected

- **A project-owned registry shipped empty.** Every `gov:kit` marker a shipped kit file carries would
  then be unregistered in every adopter, unless the install seeded it per kit, a second registry beside
  gov's.
- **A `kit` column on each row.** The reader's path already names its home; a second column can
  disagree with it.

## 5. Production-readiness checklist

- security — read-only; the resolver reads the receipt and probes, and follows no path outside the tree.
- perf / scale — one resolver call per row, 21 rows (PINNED at `5fede642`) and the rows later units add.
- error / empty / loading states — S4 announces each absent reader; an unreadable receipt falls back to
  the probe, as `resolve_kit_dir` does.
- observability — one line per absent reader and one count of unowned rows.
- risks — a stale row owned outside the repository is never graded "appears nowhere" in an adopter; gov
  grades it in its own tree.
- testing — the plants of §6.
- migration — none.
- user docs — none under `help/`: `tools/memory-tree/README.md`'s registry paragraph gains the two
  sentences.

## 6. Acceptance criteria

- **AC1** — When `python annotations.py check --only markers` runs in this repository at the pass tip, it
  exits 0 and prints no `not installed` line.
  Red when: a reader gov tracks reads as absent.
- **AC2** — When `python annotations.py --fixture --plant adopter-memory-tree-only` runs, it exits 0,
  prints `not installed` for the unattended kit's readers and the owned-outside count line.
  Red when: the memory-tree-only adopter reds on an absent reader or an unowned row.
- **AC3** — When a row `word = "never-written"` owned by a unit of a build this tree holds is planted in a
  scratch clone, the check exits 1 naming it; owned by `TOOL-dElsewhere-1`, it is counted and not red.
  Red when: an owned stale row passes, or an unowned one reds.
- **AC4** — When the adopter plant gains a tracked file carrying `gov:planted-word`, composed at runtime
  so no tracked file spells it, the check exits 1 naming it.
  Red when: the adopter envelope disarms the unregistered direction.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/annotations.py · covers AC2 AC3 AC4 · the `adopter-memory-tree-only` plant with its stale-row and planted-word variants, the failing case staged by `read_marker_words` refusing an unresolved reader · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 12 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — What is the adopter envelope?** Options: (a) readers resolved through the install and
  "appears nowhere" graded on owned rows; (b) a project-owned registry seeded per installed kit; (c) a
  `kit` column per row. (b) needs a seeding step in every installer, a write surface the clause does not
  price (veto 3); (c) spells a fact the reader's path already holds. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 3, the most feature-rich survivor, tie-broken by reuse of `resolve_kit_dir`.
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 59
  (HIGH, item R12).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-62, TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.

## 10. Reuse audit

The seam extended is `resolve_kit_dir` (`tools/memory-tree/backlog.py@0ed0e6c1:1758`), the one reader of where an
installed kit's file sits, inlined in memory-tree; S1 calls it rather than probing paths of its own.
`python tools/codebase-map/reuse_lookup.py "find which kit directory an installed file lives in"` ranked
`resolve_kit_dir`, `kit_rel` and `kit_dir`, and the first is that seam.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
```

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@4ad25a64fc65 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@4ad25a64fc65 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-22 · spec memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-22.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-48-1-prompt-writer.md]
