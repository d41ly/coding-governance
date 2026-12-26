**Serves:** log TOOL-aSharedRows-1
**Caused-by:** TOOL-aSharedRows-1

# gov-spec-writer handoff — TOOL-aSharedRows-1

<!-- gov:handoff role=gov-spec-writer build=aSharedRows unit=TOOL-aSharedRows-1 item=- path=memory/builds/aSharedRows/prompts/2026-12-26-prompt-TOOL-aSharedRows-1-2-spec-writer.md role-sha=61e3da998111 task-sha=f09ff627e335 -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a code architect, writing the specification for one or more units of a larger build. A
builder will later build from your spec alone, and a reviewer will hold the diff to it, so the spec
is the design.

You produce one spec per unit, in the shape the spec format states, at the tier the kickoff engine
assigns. It owns the sections, the status header and what each must hold: follow it.

How you design:

- One mechanism per spec. A separate document, gate, adopter or generated artifact is its own
  unit (M2).
- Make each unit functional, concise and flexible, and seam it into the code that already exists
  rather than beside it. Run the reuse probes M5 names, and record the seam you extend, or "no
  existing seam fits" with the evidence and the recall terms you used.
- Every acceptance criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's own code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop observes it RED and
  then GREEN at the close; a slow suite runs only on the owner's typed opt-in.
- Your four gates, every finding fixed before you return: `check-spec-tokens.py --run-checks
  <path>...` runs all four over your specs. Where this repository lacks it, run the lexicon,
  `check-memory-hygiene.sh --only 12 --spec <path>` and `writing_practice.py check pinned-facts
  <path>...`, which reds an unpinned figure.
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

Return one object holding these fields, in this order: outcome (one of done); authored (a list); alreadyPresent (a list); refused (a list); summary (text); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

Or raise a probe, returning outcome: probe; subject (text); question (text); kind (one of verification, reproduction, experiment).

Or stop on a false handed fact, returning outcome: contradicted; handed (text); found (text); read (text).

Where you finish instead, declare it in `establishes` as a `repair` row, its text `handed=<key> · found=<one line> · read=<key>`. A repair whose correction would change what you were asked to produce is a divergence: return diverged. A repair changes no record but your own return.

## Trust

- Acts on: every keyed fact its work order hands it, as given (roles.trust: keyed).
- A claim about code counts as verified when this item read that code, or was handed it with its key.
- A claimed fact guides and decides nothing: a verdict, a position, a landing or a gate rests on a re-derivation.
- Verifies: none.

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
[memory/builds/aSharedRows/prompts/2026-12-26-prompt-TOOL-aSharedRows-1-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aSharedRows`, unit `TOOL-aSharedRows-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Write the one spec of TOOL-aSharedRows-1: the tag index's row tables keyed by content, the per-version record that points at them, and the collection of dead versions inside the build that adds a new one. `brief:goal`, `brief:items`, `brief:acceptance` and `brief:non-goals` bound it.

Framed by: memory/builds/aSharedRows/prompts/2026-12-26-prompt-TOOL-aSharedRows-1-1-prompt-writer.md task-sha=6d8ea086612c

### brief:prompt

<!-- gov:fact key=record:memory/builds/aSharedRows/prompts/2026-12-26-prompt-TOOL-aSharedRows-1-brief.md@8bcdb7b9ac68 class=claimed stale=unchecked -->

```
> Fix it in the repo

> Why cant extractor use ONE copy of the rows? Does the content change somehow?

> Go

— the owner, 2026-12-26, in the session that measured what fills the drive.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aSharedRows/prompts/2026-12-26-prompt-TOOL-aSharedRows-1-brief.md@8bcdb7b9ac68 class=claimed stale=unchecked -->

```
The tag index stores the rows an extractor yields for a blob once, keyed by their content. Each extractor version keeps
only a record of which rows it is served, so versions with the same answers share one copy.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aSharedRows/prompts/2026-12-26-prompt-TOOL-aSharedRows-1-brief.md@8bcdb7b9ac68 class=claimed stale=unchecked -->

```
1. **TOOL-aSharedRows-1** — the row tables keyed by content, the per-version record that points at them, and the
   collection of dead versions inside the build that adds a new one.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aSharedRows/prompts/2026-12-26-prompt-TOOL-aSharedRows-1-brief.md@8bcdb7b9ac68 class=claimed stale=unchecked -->

```
- Two worktrees with different extractor bytes and equal answers: the second build adds no row to the row tables.
- Two worktrees whose extractors differ for some blobs: each is served exactly what a cold build of its own gives, and
  only those blobs gain rows.
- A build that adds a version collects the versions no live worktree derives, and never fails because a worktree cannot
  be read: it then collects nothing and says so.
- `--gc` still answers as its help page says.
- On a private copy of the node's real repository, the added size of a second version is a small fraction of the first's,
  and a whole-view read is not materially slower than today's.
- Every resolver answer (`show`, `where`, `refs`, `check`) and `record_find.py` answer is unchanged.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aSharedRows/prompts/2026-12-26-prompt-TOOL-aSharedRows-1-brief.md@8bcdb7b9ac68 class=claimed stale=unchecked -->

```
`tags (the resolver's checks)`, `tags bundle selftest`, `tags positional selftest`, `policy fixtures`, `loop checklist
tags`, and what `python tools/check-spec-tokens.py --list` names for the files touched.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aSharedRows/prompts/2026-12-26-prompt-TOOL-aSharedRows-1-brief.md@8bcdb7b9ac68 class=claimed stale=unchecked -->

```
- No narrower import closure and no change to how a version is derived.
- No size cap and no eviction of a version a live worktree derives.
- No VACUUM and no migration of the old file's rows: the new layout is a new `INDEX_SCHEMA`, so a new file.
- No deletion of the old schema's file. Worktrees on older code still use it, and the owner removes it by hand.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/aSharedRows/prompts/2026-12-26-prompt-TOOL-aSharedRows-1-brief.md@8bcdb7b9ac68 class=claimed stale=unchecked -->

```
- Older worktrees share the node and keep writing the old schema's file until they take this change.
- memory-recall keeps its own `fts_*` tables and memory-tree its `leg_row` table on the same file.
- `path_row` holds names that an extractor's own function gives a path, so two versions can name one path differently
  while their blob rows are equal.
- Collection reads every live worktree's modules, which took 22 s over 32 worktrees on node `a`. It runs only when a build
  adds a version, and never while the write lock is held.
- The live index is written by other sessions all day. No code of this build opens it for writing until the build lands.
```

### task:reuse

<!-- gov:fact key=cmd:72051e09ad06:501652bdac68 class=witnessed -->

```
not searched — no reuse scout record of aSharedRows names TOOL-aSharedRows-1
```

### card:route

build aSharedRows · unit TOOL-aSharedRows-1 · spec -

### framing:open

- memory/builds/aSharedRows/build/2026-12-26-build-TOOL-aSharedRows-1-research-concept-test.md
- memory/builds/aSharedRows/prompts/2026-12-26-prompt-TOOL-aSharedRows-1-brief.md
- memory/builds/aSharedRows/README.md
- tools/playbook/tag_index.py#_write_parsed
- tools/playbook/tag_index.py#remove_dead_versions
- tools/playbook/tag_index.py#load_view
- tools/playbook/gov_tag.py
- tools/memory-tree/record_find.py#RECORD_ROWS
- tools/playbook/README.md
- memory/builds/dOrderedCharter/spec/2026-10-24-spec-PLAY-dOrderedCharter-51.md
- memory/builds/aPrunedIndex/spec/2026-11-25-spec-TOOL-aPrunedIndex-3.md
- memory/TEMPLATE-SPEC.md

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### map

slot map · not-installed: dTotalRecall's renderer has not landed (unfolds: none)

### code

slot code · not-installed: the work order names no item, so it has no write set

### bug-classes

slot bug-classes · searched-empty

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

The driver's details are the research record, first under `open`. It holds what makes the file grow, the candidates tested and why the others lost, the layout tested, and the measurements. Its scripts are in the sibling record 2026-12-26-build-TOOL-aSharedRows-1-concept-test-instruments.md.
The record calls its layout a test layout, not the design: the spec may key or name it otherwise, and says why where it does.
Its section 3 gives `path_row` a digest of its own, not the blob's, because an extractor's own function names the path and may change alone.
Its section 1 states what the comparison does not show: that two versions never differ.
The brief's Reuse section, which the work order does not carry, names the functions to extend, the prior records and the recall terms already used.
The build README's build-level rules, also not in the work order, bind this unit.
Found by search: `read_live_versions` raises `TagError` when a worktree cannot be read, and `gov_tag.py` calls it through `remove_dead_versions` for `--gc`. `brief:acceptance` asks the build that adds a version for a different answer there.
Found by search: besides `tag_index.py`, the row tables are read or written by SQL in `record_find.py` and in many fixtures of `gov_tag.py`, and `tools/playbook/README.md` describes the layout.

### framing:no-stop

The job is complete when the one spec is under memory/builds/aSharedRows/spec/ with every section its format requires, each item of `brief:acceptance` is met by a criterion, every open choice is written as a fork, and the four gates of the role are clean over it.
[/memory/builds/aSharedRows/prompts/2026-12-26-prompt-TOOL-aSharedRows-1-2-spec-writer.md]
