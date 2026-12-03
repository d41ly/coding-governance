**Serves:** log TOOL-aHoistedArms-4
**Caused-by:** TOOL-aHoistedArms-4

# gov-prompt-writer handoff — TOOL-aHoistedArms-4

<!-- gov:handoff role=gov-prompt-writer build=aHoistedArms unit=TOOL-aHoistedArms-4 item=- path=memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-4-4-prompt-writer.md role-sha=05124eca6a8e task-sha=6eaa3835caef -->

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
- build: aHoistedArms
- unit: TOOL-aHoistedArms-5 · spec memory/builds/aHoistedArms/spec/2026-12-02-spec-TOOL-aHoistedArms-5.md
- brief: memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-5-brief.md
[/.claude/orientation-card.md]
[memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-4-4-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aHoistedArms`, unit `TOOL-aHoistedArms-4`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:60eeff916586 class=claimed -->

Revise TOOL-aHoistedArms-4's spec, memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-4.md, from rev-2 to rev-3 as the revision record's items say: the checker's clean-line figures, the blob and line citations and S4's seed text re-read at d6688718a, the measured table re-run there. Write the spec only.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:a835482a5794 class=witnessed -->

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

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: aHoistedArms
- unit: TOOL-aHoistedArms-5 · spec memory/builds/aHoistedArms/spec/2026-12-02-spec-TOOL-aHoistedArms-5.md
- brief: memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-5-brief.md
[/.claude/orientation-card.md]

This handoff is for build `aHoistedArms`, unit `TOOL-aHoistedArms-4`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `task:reuse`, `card:route`, `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-4-revision-2.md@7ed8e05dca45 class=claimed -->

```
> Yes, fix the spec

The owner's answer, 2026-12-02, to "Fix unit 4's stale parity count in its spec now?", asked after aHoistedArms
landed at `d6688718a`. TOOL-aHoistedArms-5's builder and spec writer both flagged it: AC3 and AC4 still expect
`parity 34 verb(s) rowed`, measured at `76d287f9e`, and the merge of origin/main plus TOOL-aHoistedArms-5's twelve rows
moved the count to 49 (observed at `8b9d6a159`).
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-4-revision-2.md@7ed8e05dca45 class=claimed -->

```
TOOL-aHoistedArms-4 can be built as written at `d6688718a`: every figure, line citation, blob and seed text in it that
was read at `76d287f9e` or `73f5ec3f` is re-read at `d6688718a`, so no criterion expects output the tree no longer
produces.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-4-revision-2.md@7ed8e05dca45 class=claimed -->

```
1. The checker's clean-line figures: `parity 34 verb(s) rowed` in §4's measured table, AC3 and AC4, and `parity 7
   verb(s) rowed` in that table and AC1, re-measured on scratch copies at `d6688718a` with S3's awk where the table
   says so, each marked PINNED with the sha it was measured at.
2. Every `@<blob>:<line>` citation in §4 and §6, and S4's seed text (the closing row `a malformed SPEC_FOLD_CUTOFF, rc
   2`, the `--overlaps` row), re-read at `d6688718a`. A seed that no longer matches the tree is rewritten to the
   tree's text, and the measured table re-run for it.
3. A revision-log line naming this record by its file stem; rev bumped to rev-3.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-4-revision-2.md@7ed8e05dca45 class=claimed -->

```
No figure, blob or line in the spec predates `d6688718a` unless it is labelled as history; the measured table's rows
were re-run at `d6688718a`; the spec's three gates are clean.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-4-revision-2.md@7ed8e05dca45 class=claimed -->

```
The spec writer's three gates. No suite run.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-4-revision-2.md@7ed8e05dca45 class=claimed -->

```
No build of TOOL-aHoistedArms-4. No change to its design, to F1's resolution (rev-2) or to TOOL-aHoistedArms-5's spec.
```

### input:spec

<!-- gov:fact key=record:memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-4.md@64eaa818b354 class=claimed -->

````
# TOOL-aHoistedArms-4 — the closing review's four minors: two refusal arms, the last parity row, the matrix floors, one padding

**Status:** SPECCED · rev-2 · 2026-12-02 · node a · Tier-1 · base 76d287f9e · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-17-prompt-TOOL-aHoistedArms-4-1-spec-writer.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-4-1-spec-writer.md) | journal | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-4-review-brief.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-4-review-brief.md) | research | — |
| [2026-12-02-prompt-TOOL-aHoistedArms-4-1-prompt-writer.md](../prompts/2026-12-02-prompt-TOOL-aHoistedArms-4-1-prompt-writer.md) | log | — |
| [2026-12-02-prompt-TOOL-aHoistedArms-4-3-spec-writer.md](../prompts/2026-12-02-prompt-TOOL-aHoistedArms-4-3-spec-writer.md) | log | — |
| [2026-12-02-prompt-TOOL-aHoistedArms-4-revision.md](../prompts/2026-12-02-prompt-TOOL-aHoistedArms-4-revision.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

Close items M1, M2, M3 and L1 of the closing review round 1,
`2026-11-17-review-TOOL-aHoistedArms-1-implementation-diff-round1`, each by that record's Fix
paragraph, M1 by the skeptics' corrected fix. The two unarmed refusals of the populations checker get
arms, its parity read finds a verb row that closes `PARITY_ROWS`, unit 3's matrix arms are counted in
the driver suite's floors, and the `rescope)` row gets its padding back.

## 2. Scope (IN)

- **S1** (M1) — `tools/unattended/check-driver-populations.test.sh` gains a `check_refusal` arm on
  the driver copy, edit `s/^VERBS_SLUG=/VERBS_SLUGX=/`, expecting
  `driver-populations: REFUSED — parity: no VERBS_SLUG= or VERBS_INLINE= line, or no word on them, in `.
  Observed by AC1.
- **S2** (M1) — The same suite gains a `check_refusal` arm on the suite copy, edit
  `/^PARITY_ROWS="/q`, expecting
  `driver-populations: REFUSED — parity: the PARITY_ROWS block has no closing line in `.
  Observed by AC2.
- **S3** (M2) — The checker's parity awk, on the line that closes the block, drops the unescaped
  closing `"` from its copy of the line before it normalises the `|` spacing and prints, then
  exits. Observed by AC3 and AC4.
- **S4** (M2) — The same suite gains one arm that seeds a copy whose last `PARITY_ROWS` line is the
  `--overlaps` row ending in `"`, and asserts exit 0. Observed by AC3.
- **S5** (M1, M2) — The suite's `FLOOR_ASSERTIONS` rises by 5 over the pin the build finds, 22 -> 27
  at `b87a784d3`, and the
  `unattended driver-populations selftest` row of `tools/run-gates/selftest-budgets.txt` counts
  thirteen checker runs on its ESTIMATE basis, its budget figure unchanged at 60. Observed by AC5
  and AC6.
- **S6** (M3) — In `tools/unattended/unattended.test.sh`, the build raises `FLOOR_ASSERTIONS` and
  `FLOOR_SHARD_2` each by 25 over the pin it finds, each under a RAISED line naming
  TOOL-aHoistedArms-3 and the count's sources. At the close, on the owner's typed opt-in to the slow
  suite, AC8's first shard run measures region two's executed count N, and the main loop re-declares
  `FLOOR_SHARD_2` as floor(0.85 x N), the suite's usual per-shard headroom, under a RE-DECLARED line
  naming N, the commit and the node. Observed by AC7 and AC8.
- **S7** (L1) — The `rescope)` row of `run_hostile_verb` regains its original padding,
  `    rescope)      run --rescope tRun ...`, six spaces after the label. Observed by AC9.

## 3. Non-goals (OUT)

- The review's three left-shift gates: a harness-arms read of the checker's `REFUSED —` literals, a
  floor-raise bar check, and a whitespace-only-hunk check. Each is its own mechanism.
- Any other change to the checker's populations, refusals or output lines.
- Spec TOOL-aHoistedArms-1's AC5 list and its S4 and S10 claims. That spec is CLOSED, so it stays
  frozen. This spec's AC1 and AC2 are where the two added edits are observed.
- Re-declaring `FLOOR_ASSERTIONS`, or any shard floor but `FLOOR_SHARD_2`, from a measured count.
  F1's answer names `FLOOR_SHARD_2` alone.
- The `ARMS_FLOORS` pair `tools/unattended/check-driver-populations.sh@803e3ab3:3:3` in `.memory-tree.conf`.
  It counts the checker's three `status=1` misses, and S3 adds no fail branch and no refusal site.
- TOOL-aTrimmedWait-15, -16 and -17.
- No kit version bump by hand. The lander's mint moves the kit version.

## 4. Design

### What the code does today

Read at `76d287f9e`: the checker's blob `803e3ab3`, its suite's `6ef3cc94`, the driver suite's
`73f5ec3f`, the driver's `bd50734b` and the budget file's `fa1a3fa3`.

- The verb-line refusal is `tools/unattended/check-driver-populations.sh@803e3ab3:51`. It exits 2
  when either verb line is missing or wordless. The verb lines are
  `tools/unattended/unattended.sh@bd50734b:117` and `:120`.
- The parity awk is `tools/unattended/check-driver-populations.sh@803e3ab3:55`. Its second rule
  (`:57`) prints the closing line with the `"` kept, then exits with `c = 1`. Its `END` exits 4 when
  no closing line was seen, and the `*)` branch at `:62` turns that into the refusal. The member
  test is `:92`, `case $rows in *"| $v "*)`.
- The suite's `check_refusal` is `tools/unattended/check-driver-populations.test.sh@6ef3cc94:61`,
  with five calls at `:67` to `:76`, two assertions each. `FLOOR_ASSERTIONS=22` is `:80`, and it
  excludes AC6's two SKIP-able assertions.
- `PARITY_ROWS` opens at `tools/unattended/unattended.test.sh@73f5ec3f:2433`. The `--overlaps` row
  is `:2470`, and the closing row, `a malformed SPEC_FOLD_CUTOFF, rc 2 | ... | --status tRun"`, is
  `:2474`.
- The matrix loop is `tools/unattended/unattended.test.sh@73f5ec3f:4589`, the exit-status loop
  `:4671`, the exemption-member loop `:4683`, and S5's `hit` `:4690`. All four sit inside
  `if in_shard 2; then` at `:3636`, which runs to `:5301`. `same`, `hit` and `miss` each add 1 to `n`
  (`:278` to `:280`).
- The `rescope)` row is `tools/unattended/unattended.test.sh@73f5ec3f:4572`, with five spaces after
  the label.
- The budget row is `tools/run-gates/selftest-budgets.txt@fa1a3fa3:137`. At `b87a784d3` it is
  `@766a0ab9:184`, its text unchanged.

### The floors after the merge

Re-read at `b87a784d3`, where the driver suite's blob is `169a3f47`, unchanged at `78d342245`. No
floor figure in this spec is read before that merge.

- `FLOOR_ASSERTIONS=4207` is `tools/unattended/unattended.test.sh@169a3f47:25901`, and
  `FLOOR_SHARD_2=200` is `:26103`, each under the merge's LOWERED line. The shadowed
  `FLOOR_ASSERTIONS=675` is `:25283`.
- TOOL-aHoistedArms-5 builds first, and its S6 raises both again
  (`2026-12-02-spec-TOOL-aHoistedArms-5`, rev-1). This unit's raise is a delta over the pin the build
  finds, whatever that unit lands.
- The suite's usual per-shard headroom is the proportional discount its floor block declares, ~15 %
  (`tools/unattended/unattended.test.sh@169a3f47:26005` to `:26006`), so a re-declared floor is
  floor(0.85 x N). The same block's header says the next measured executed count of a shard
  re-declares its floor at that headroom (`:26095` to `:26096`). F1's option (b), which the owner chose, named
  15 %.
- A region's executed count is the `n` its `PASS ($n assertions)` line prints (`:26282`).
- The populations checker's suite blob is `6ef3cc94` at `b87a784d3`, so its
  `FLOOR_ASSERTIONS=22` (`tools/unattended/check-driver-populations.test.sh@6ef3cc94:80`) stands after
  the merge. TOOL-aHoistedArms-5 touches only the driver suite.
- S6's sources at `169a3f47`: the matrix loop is `:4748`, the exit-status loop `:4830`, the
  exemption-member loop `:4842` and S5's `hit` after `bcopen` `:4849`, all inside region two, `:3781`
  to `:5460`. `same`, `hit` and `miss` each add 1 to `n` (`:348` to `:350`). The loops keep the shape
  the count below reads.

### Measured at writing

On scratch copies of the checker and its three inputs at `76d287f9e`, node a, 2026-11-17:

| seed | checker | exit | line |
|---|---|---|---|
| `s/^VERBS_SLUG=/VERBS_SLUGX=/` on the driver | as tracked | 2 | the verb-line refusal |
| the same | `:51`-`:52` cut | 0 | the clean line, `parity 7 verb(s) rowed` |
| `/^PARITY_ROWS="/q` on the suite | as tracked | 2 | the no-closing-line refusal |
| the same | the `*)` line at `:62` cut | 2 | the matrix refusal, `no _rf_matrix=" line` |
| S4's seed | as tracked | 1 | `the verb --overlaps has no row in PARITY_ROWS` |
| S4's seed | with S3's awk | 0 | the clean line, `parity 34 verb(s) rowed` |
| the tracked inputs | with S3's awk | 0 | the clean line |
| the first two seeds | with S3's awk | 2 | each one's refusal, unchanged |

### The change

- **S1 and S2**, two calls after the fifth `check_refusal`:
  ```bash
  check_refusal "a renamed VERBS_SLUG line" unattended.sh 's/^VERBS_SLUG=/VERBS_SLUGX=/' \
    "driver-populations: REFUSED — parity: no VERBS_SLUG= or VERBS_INLINE= line, or no word on them, in "
  check_refusal "a PARITY_ROWS block with no closing line" unattended.test.sh '/^PARITY_ROWS="/q' \
    "driver-populations: REFUSED — parity: the PARITY_ROWS block has no closing line in "
  ```
- **S3**, the awk's second rule becomes two lines, and the comment above the awk adds that the
  closing line's unescaped `"` is dropped first:
  ```awk
    f { line = $0; if ($0 ~ /"$/ && $0 !~ /\\"$/) { sub(/"$/, "", line); c = 1 }
        gsub(/\| */, "| ", line); print line " "; if (c) exit }
  ```
- **S4**, one arm after S2's call and before `FLOOR_ASSERTIONS`:
  ```bash
  # ---- AC2 · parity: a verb row that closes PARITY_ROWS is a row (TOOL-aHoistedArms-4)
  seed_next_kit
  sed -i -e '/^overlaps | : | --overlaps$/d' \
    -e 's/^\(a malformed SPEC_FOLD_CUTOFF, rc 2 .*\)"$/\1\noverlaps | : | --overlaps"/' "$K/unattended.test.sh"
  o=$(bash "$K/check-driver-populations.sh"); rc=$?
  check_same "AC2 a verb row that closes PARITY_ROWS is found (TOOL-aHoistedArms-4)" "$rc" "0"
  ```
- **S5**, the floor and its RAISED line:
  `# RAISED 22 -> 27 by TOOL-aHoistedArms-4: the two refusal arms' 4 and the closing verb row's 1.`
  The budget row's basis text changes from ten runs to thirteen: the tracked tree, three breaks,
  seven refusals, the closing verb row and AC6's revision. 13 x 0.6 s is 7.8 s, x1.5 is 11.7,
  floored at 60. Any reading of 3 s or under gives 60 (DERIVED: 60 / 1.5 / 13 is 3.08). The close's
  2.3 s reading of one run (`2026-11-17-build-TOOL-aHoistedArms-1-2-close-observations`, AC1) is
  under that, so the figure stays 60. The row keeps its ESTIMATE wording and its re-declare clause,
  and adds TOOL-aHoistedArms-4 beside TOOL-aHoistedArms-1.
- **S6**, the count, DERIVED from the region's lines at `73f5ec3f` and re-read at `169a3f47`:

  | source | per form | forms | total |
  |---|---|---|---|
  | `record-round` in the matrix loop: the chain-record `same`, the phase-line `same`, the carriage-return `n`, the default phase `same` | 4 | 3 | 12 |
  | `wake` in the matrix loop: the last three of those | 3 | 3 | 9 |
  | the exit-status loop over `_rf_matrix` | - | - | 2 |
  | the exemption-member loop over `_rf_exempt` | - | - | 1 |
  | S5's `hit` after `bcopen` | - | - | 1 |
  | **total** | | | **25** |

  The count assumes the run-state file exists after each call, which is read from code and not
  measured. `record-round` refuses before any byte is written, and `wake` writes nothing. Both run
  on the run that `dispatch`'s preflight opened. AC8's second run confirms it.
  The build's RAISED lines, each directly above its assignment, wrapped as the file's other RAISED
  lines are. `<P>` is the `FLOOR_ASSERTIONS` pin the build finds and `<Q>` the `FLOOR_SHARD_2` pin,
  each read off the file at the build's base and written as figures:
  ```bash
  # RAISED <P> -> <P+25> by TOOL-aHoistedArms-4 for TOOL-aHoistedArms-3: the hostile-value matrix's
  # record-round and wake arms, 25 executed assertions in region two - 12 and 9 across the matrix
  # loop's three forms, 2 in the exit-status loop, 1 in the exemption-member loop and S5's 1 `hit` -
  # counted off the block's own lines; no suite ran, and the close's shard runs observe it.
  ```
  ```bash
  # RAISED <Q> -> <Q+25> by TOOL-aHoistedArms-3's matrix arms: the same 25 region-two assertions, see FLOOR_ASSERTIONS.
  ```
  The close's re-declaration, after AC8's first run on the owner's typed opt-in, in one commit of
  this unit, directly above `FLOOR_SHARD_2` and below the RAISED line:
  ```bash
  # RE-DECLARED <Q+25> -> floor(0.85 x N) by TOOL-aHoistedArms-4 on <date>: region two executed N at
  # <sha8> on node <tag>, a frozen clone, on the owner's typed opt-in (fork F1, option b), at the
  # ~15 % per-shard headroom declared above.
  ```
  The line and the assignment carry the computed figure, never the formula. When floor(0.85 x N) is
  not above `<Q+25>`, the main loop stops and asks the owner, because a re-declaration that lowers a
  floor is not what F1's answer chose.
- **S7** restores one space.

### What the fixes do not check

- S1 stages only a renamed `VERBS_SLUG=`. A renamed `VERBS_INLINE=`, or a verb line with no words,
  takes the same branch and has no arm of its own.
- S2's copy is cut after the opening line, so it also lacks `_rf_matrix=`. With the `*)` branch cut,
  the checker still exits 2, from the matrix read. That arm therefore reds on its message assertion
  alone, and its exit assertion stays green.
- S3 does not treat the opening line as a possible closing line. A one-line
  `PARITY_ROWS="... | --x"` still reads to the next quoted line. A closing line ending in `\"` is
  still not a closing line.
- S4's seed matches today's closing row by its text. If that row stops closing the block, the seed
  deletes the `--overlaps` row and adds nothing, and the arm reds with exit 1. That is a false red,
  never a false pass.
- S6's re-declared `FLOOR_SHARD_2` sits 0.15 x N under region two's count, so it reds on a stranded
  block only when that block holds more than 0.15 x N assertions. For any N above 166 (DERIVED:
  25 / 0.15 is 166.7) the loss of this unit's 25 leaves it green, and AC8's second run is what
  observes them. What (b) buys is a floor that tracks the measured count, so a stranding larger than
  0.15 x N reds. The raised `FLOOR_ASSERTIONS` is read only by an unsharded run, which no pass makes.
- The re-declaration is not observed without the owner's typed opt-in to the slow suite. Until AC8's
  first run, `FLOOR_SHARD_2` stands at the build's raise.
- S7 is whitespace only and changes no behaviour.

### Inventory

No file, function, flag or key is minted. The new suite labels are the three in "The change".

### Files touched (estimate)

- `tools/unattended/check-driver-populations.sh`
- `tools/unattended/check-driver-populations.test.sh`
- `tools/unattended/unattended.test.sh`
- `tools/run-gates/selftest-budgets.txt`

### Alternatives rejected

- **Stripping the closing quote from the last row as M1's second arm**, the finders' fix. A skeptic
  measured it: the awk reads on to the next quoted line and the checker exits 0.
- **`/^a malformed SPEC_FOLD_CUTOFF, rc 2 /,$d` as S2's edit.** The skeptic judged it equal. `q` on
  the opening line does not depend on the last row's text.
- **A second, message assertion on S4's arm.** An exit of 0 already excludes every miss line. The
  red against today's checker is the exit 1 that names `--overlaps`.

## 5. Acceptance criteria

Each probe copies `tools/unattended/check-driver-populations.sh` and its three inputs into a fresh
scratch dir `$K`, applies the named edit there, and runs `bash "$K/check-driver-populations.sh"`.

- **AC1** — With `s/^VERBS_SLUG=/VERBS_SLUGX=/` applied to `$K/unattended.sh`, the checker exits 2
  printing `driver-populations: REFUSED — parity: no VERBS_SLUG= or VERBS_INLINE= line`.
  Red when: the refusal at `:51`-`:52` is cut from the copy's checker, which then exits 0 with
  `parity 7 verb(s) rowed`.
  figure: 7 is PINNED, measured at writing.
- **AC2** — With `/^PARITY_ROWS="/q` applied to the copy of the driver suite, the checker exits 2 printing
  `driver-populations: REFUSED — parity: the PARITY_ROWS block has no closing line`.
  Red when: the `*)` branch is cut from the copy's parity `case`, so the output names `_rf_matrix`
  instead.
- **AC3** — With S4's two `sed` expressions applied to the copy of the driver suite, so that
  `overlaps | : | --overlaps"` is the block's last line, the checker exits 0 and prints
  `driver-populations: parity 34 verb(s) rowed`.
  Red when: the copy's checker lacks S3's `sub(/"$/, "", line)`, and it exits 1 naming `--overlaps`.
  figure: 34 is PINNED, measured at writing.
- **AC4** — `bash tools/unattended/check-driver-populations.sh` at the unit's commit exits 0 and its
  last line opens `driver-populations: parity 34 verb(s) rowed`.
  Red when: S3 breaks the read of the tracked block, so a row goes unfound or the awk exits 4.
- **AC5** — `grep -n '^FLOOR_ASSERTIONS=' tools/unattended/check-driver-populations.test.sh` prints
  `FLOOR_ASSERTIONS=27`, below a RAISED line naming TOOL-aHoistedArms-4. A GREEN run of the suite
  where AC6 skips prints `PASS (27 assertions)`.
  Red when: S1, S2 or S4 sits below the floor line or past an exit, so the count falls under 27.
  figure: 27 is DERIVED, the pin found plus 2 x 2 + 1; the pin is 22 at `b87a784d3`
  (`tools/unattended/check-driver-populations.test.sh@6ef3cc94:80`), and a moved pin moves 27 with it.
- **AC6** — `grep -c 'Thirteen checker runs' tools/run-gates/selftest-budgets.txt` prints 1, and that
  row's budget field is still `60`.
  Red when: the basis still counts ten runs.
- **AC7** — `grep -nE '^FLOOR_(ASSERTIONS|SHARD_2)=' tools/unattended/unattended.test.sh` prints
  three lines: the shadowed `FLOOR_ASSERTIONS=675` line unchanged, then `FLOOR_ASSERTIONS=<P+25>`,
  where `<P>` is the pin the build found, under a RAISED line naming TOOL-aHoistedArms-3, then
  `FLOOR_SHARD_2=<floor(0.85 x N)>`, under a RE-DECLARED line naming N, its commit and its node, with
  the build's `<Q> -> <Q+25>` RAISED line above that. Before AC8's first run the last line is
  `FLOOR_SHARD_2=<Q+25>` under that RAISED line.
  Red when: `FLOOR_ASSERTIONS` is not the found pin plus 25, the RAISED line names another unit, or
  the re-declared figure is not floor(0.85 x N) for the N its line names.
  figure: 25 is DERIVED from the table in §4; `<P>` and `<Q>` are read off the file at the build's
  base, 4207 and 200 at `b87a784d3` (§4) before TOOL-aHoistedArms-5 moves them; N is PINNED by AC8's
  first run, with its commit, node and date.
- **AC8** — On the owner's typed opt-in to the slow suite, the driver suite's region two
  (`--shard 2/8`), on a frozen clone at the unit's commit, prints its PASS line, and its executed
  count is N, the figure S6 re-declares from. On a second frozen clone with `record-round` and `wake`
  taken out of the `_rf_matrix=` line, the same region prints
  `FAIL the exemption list names --record-round, which the matrix does not drive`, and its executed
  count is exactly 23 lower than N.
  Red when: the difference is not 23, so §4's count of 25 is wrong. The 23 is the 25 less the
  exemption-member loop's `record-round` pass and S5's `hit`, which both still run.
  permission: the driver suite runs only from the main loop, on a frozen clone, and only after the
  owner types the opt-in. No pass runs it.
  cost: two shard runs. The shard's budget row allows 2357 s each (PINNED,
  `tools/run-gates/selftest-budgets.txt@766a0ab9:156`, read at `b87a784d3`).
  figure: 23 is DERIVED from §4's table. N is PINNED by this run.
- **AC9** — `grep -c '^    rescope)      run --rescope ' tools/unattended/unattended.test.sh` prints 1.
  Red when: the row keeps five spaces after its label.

## 6. Gates

`driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `harness arms (fail branches armed or pinned)` · `shell hygiene (a loop fed by a command substitution)` · `shell hygiene (a fork spent on builtin work)` · `every held leg is budgeted, every budget row resolves` · `lexicon naming predicates` · `spec tokens (the pass's own spec)`

New arm: tools/unattended/check-driver-populations.test.sh · covers AC1 AC2 · S1's and S2's `check_refusal` arms; RED on a scratch checker with `:51`-`:52` cut (exit 0) and with the `*)` branch at `:62` cut (the message assertion fails) · `FLOOR_ASSERTIONS` 22 -> 27, shared with the next line

New arm: tools/unattended/check-driver-populations.test.sh · covers AC3 · S4's closing-verb-row arm; RED against the checker at `803e3ab3`, which exits 1 naming `--overlaps` · the same raise

New arm: tools/unattended/unattended.test.sh · covers AC8 · no new assertion; the region-two floor pair raised by 25, and the count observed by dropping `record-round` and `wake` from `_rf_matrix` on a frozen clone · `FLOOR_ASSERTIONS` and `FLOOR_SHARD_2` each +25 over the pin the build finds, then `FLOOR_SHARD_2` re-declared as floor(0.85 x N) from AC8's first run

The close runs the bar once, without the self-test suites, after this unit is terminal. This spec's
author ran no gate but the spec-token checker's `--spec`, memory hygiene check 12 and the
pinned-facts check over this file at rev-1, and the naming lexicon, check 12 and the spec-token
checker at rev-2.

## 7. Open questions

- **F1 — Should `FLOOR_SHARD_2` be re-declared from the close's measured count, so that a stranded
  matrix block reds on it?**
  - (a) Raise both floors by 25, as the review's Fix paragraph says and as the file's RAISED
    convention does. The pin records the arms, but with the region's count far above it, it cannot
    red on their loss. AC8's exemption-arm FAIL and its 23-lower count are what observe the block.
  - (b) Also re-declare `FLOOR_SHARD_2` from AC8's measured count, at the suite's usual headroom.
    The header beside the floors says "The next measured executed count of a shard re-declares its
    floor". At 15 % headroom a 25-assertion loss still leaves the floor green unless N is under 167,
    and the file rejects pinning at 100 % of observation.
  - Recommendation at rev-1: (a).
  - RESOLVED (owner, 2026-12-02): (b). The owner's answer, asked under `/build` because the open
    fork held the build loop ahead of TOOL-aHoistedArms-5:
    > (b) Re-declare from count

    Recorded in `2026-12-02-prompt-TOOL-aHoistedArms-4-revision`. S6, AC7 and AC8 carry it.

No other fork is open.

## 8. Revision log

- rev-1 · 2026-11-17 · initial draft from brief `2026-11-17-prompt-TOOL-aHoistedArms-4-1-spec-writer`,
  over review `2026-11-17-review-TOOL-aHoistedArms-1-implementation-diff-round1`, items M1, M2, M3
  and L1. Grounded at `76d287f9e`.
- rev-2 · 2026-12-02 · §3 §4 §5 §6 §7 S5 S6 AC5 AC7 AC8 · F1 resolved by the owner, (b), from
  revision record `2026-12-02-prompt-TOOL-aHoistedArms-4-revision`: S6 raises both floors by 25 over
  the pin the build finds and re-declares `FLOOR_SHARD_2` as floor(0.85 x N) from AC8's first run,
  on the owner's typed opt-in; every floor figure re-read at `b87a784d3`; the pre-merge region-two
  estimate dropped. The four minors' design is unchanged.

## 9. Reuse audit

The seams are the suite's own `check_refusal` and `seed_next_kit`
(`tools/unattended/check-driver-populations.test.sh@6ef3cc94:61`), the checker's parity awk, and
the driver suite's RAISED-line convention above each floor. S1 and S2 are two more calls to the
helper. S4 copies the AC2 arm's shape. No existing seam fits beyond these.
`tools/codebase-map/reuse_lookup.py` "a refusal arm on a seeded copy of the checker's inputs"
returned only name-stem matches (`check`, `arm`, `seed`, `refusal`). Recall's first hit was
TOOL-aSparedSpawn-21, the open ask for a floor-raise check, which is the left-shift this unit leaves
out.

Recall terms used: `python tools/memory-recall/query.py "floor raised for a matrix arm in region two" --terms "FLOOR_SHARD_2 RAISED check_refusal PARITY_ROWS closing quote seeded copy liveness refusal floor"`
````

### allowance

- memory/builds/aHoistedArms/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-4-4-prompt-writer.md]
