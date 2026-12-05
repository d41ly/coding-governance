**Serves:** log TOOL-dLinkedLibrary-55
**Caused-by:** TOOL-dLinkedLibrary-55

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-55

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-55 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-1-prompt-writer.md role-sha=05124eca6a8e task-sha=0d6f0b3870c0 -->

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
- unit: TOOL-dLinkedLibrary-55 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-55.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-55`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:47b938c0333a class=claimed -->

Revise TOOL-dLinkedLibrary-55 to rev-3 per its revision brief: its build pass diverged because the inserted-source-line copy of the gate exits 0, so fold unit 66's stripped-block failing case into S2 and AC1, drop unit 74 S1's amendment, restate against the retired units 54 and 56, and re-cite every bare path:line.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:cb398273434c class=witnessed -->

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
- unit: TOOL-dLinkedLibrary-55 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-55.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-55`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-revision-brief.md@a0ead63039e6 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-revision-brief.md@a0ead63039e6 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-55.md` (rev-2, base `5fede642`)
so it can be built as written at HEAD. Its build pass returned a DIVERGENCE: S2's staged copy, the gate with
`. "$(dirname "$0")/lib/region.sh"` inserted after `set -u`, exits 0, because `tools/check-microformats.sh`
runs `set -u` with no `set -e`, bash's `.` on a missing file returns 1 and the script carries on, and the gate's
inline `region_sh` block still defines `region`. The builder reproduced it at `5fede642` and at HEAD
`6fadfdf42`; the arm as written reds the `micro-format gate selftest` leg on a correct gate. Fold each item
below, re-read every other claim the spec makes about code at HEAD, and settle each fork under the delegated
mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18),
recorded as an §8 item RESOLVED (agent). The status stays `INPROGRESS`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-revision-brief.md@a0ead63039e6 class=claimed -->

```
- **R1 — the failing case, re-staged.** `TOOL-dLinkedLibrary-66` (DEFERRED, order 5) already specs the
  repair: its S1 writes the second copy by deleting every line from `# >>> region_sh` to `# <<< region_sh`
  and writing the source line in their place; its S2 asserts exit 2 and that the output names `region`, one
  assertion, so the floor stays at 55 S3's value; its S3 reads no message wording of the gate's. BUILD-METHOD
  M4 corrects an UNBUILT sibling's spec in place, so fold 66 S1 to S3 into 55 S2 and AC1, and say in §3's
  Edges and §9 that the hand-off to 66 is folded here. State what 66 is left with (likely nothing; the main
  loop retires it as superseded by this unit).
- **R2 — unit 74 S1.** It answers 55 AC1 AMENDED naming unit 66. Once R1 folds, 55's own AC1 is the
  stripped-block form, so S1 of unit 74 has nothing to amend: say so in §3's Edges so unit 74's revision
  can drop it.
- **R3 — the retired siblings.** `TOOL-dLinkedLibrary-54` and `TOOL-dLinkedLibrary-56` are WONTDO
  (`e81f2014e`, `10573d883`): unit 43's pass put the `region_sh` block inline in the gate, and no shipped file
  sources `tools/lib/region.sh`. Restate §1, §3 and §4 Rollout and §5's risk line against that: the gate the
  arm copies is the one unit 43 left, and the arm is green at the pass tip, not "until unit 54 lands".
  `TOOL-dLinkedLibrary-65`, the gate's own guard and message, stays its own unit; S3 of R1 keeps this arm
  independent of it.
- **R4 — every other code claim.** Re-cite each bare `path:line` the spec carries as `path#symbol` or
  blob-pinned: in `tools/check-microformats.test.sh` the names `GATE`, `TMP`, `WORK`, `fixture`,
  `say_ok`, `say_fail` and `FLOOR_ASSERTIONS` (20 at HEAD `6fadfdf42`, PINNED), in
  `tools/check-microformats.sh` its `set -u` and its `git rev-parse --show-toplevel` root, and the govkit entry
  `tools/govkit/entries/check-microformats.kit.toml`. AC1's hand reproduction reads the gate at HEAD, not
  at `5fede642`, since unit 43 changed it. If §7's leg line misses a leg a touched file's guard trips, add it.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-3 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-revision-brief.md@a0ead63039e6 class=claimed -->

```
- The spec is at rev-3, with a §9 line naming R1 to R4 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-revision-brief.md@a0ead63039e6 class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: the builder's draft
`C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-55-draft.patch` and probe
`C:/Temp/claude/s/585128233364/scratchpad/probe55.sh` show the stripped copy exiting 2 at a lib-less prefix;
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-revision-brief.md@a0ead63039e6 class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Unit 66's and unit 74's own specs: the main loop retires or revises them after this lands.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-55.md@21456fc39c50 class=claimed -->

```
# TOOL-dLinkedLibrary-55 — the micro-format gate's selftest runs the gate alone at a prefix that holds no `lib/`

**Status:** INPROGRESS · rev-2 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 4 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-20 |
| [2026-10-27-build-TOOL-dLinkedLibrary-55-deviation-551.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-55-deviation-551.md) | deviation | — |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-20 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-55-build-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-build-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-64 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 37 to 53
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md`) confirmed
finding **id 12 at HIGH**, report item **H1**. Ids 3 and 17 share the item, and each is its own unit:
id 3 is `TOOL-dLinkedLibrary-54`'s and id 17 is `TOOL-dLinkedLibrary-56`'s.

Id 12 is the grounding half of the item: `TOOL-dLinkedLibrary-43` grounded its re-point of
`tools/check-microformats.sh` in gov's own tree, and its AC5 and its §7 gate line observe nothing at
another prefix. No standing arm runs the shipped gate where `<prefix>/lib/` is absent, so a gate that
sources a file under `lib/` stays green in gov and fails in every adopter.

This unit adds that arm to the suite that ships with the gate, `tools/check-microformats.test.sh`: it
copies the gate alone into a scratch prefix holding no `lib/` and runs it over the suite's passing
fixture. It repairs `TOOL-dLinkedLibrary-43` and builds one step after it (order 4).

## 2. Scope (IN)

- **S1** — The arm. `tools/check-microformats.test.sh` gains one arm after its existing ones: it copies
  `$GATE` (:12) alone into `$TMP/pfx/kits/`, a directory holding no `lib/` at any depth above the copy
  inside `$TMP`, writes the suite's passing fixture into `$WORK` (:23) with `fixture` (:29), and runs
  `bash "$TMP/pfx/kits/check-microformats.sh" charter.md` from `$WORK`; it asserts exit 0 and counts one
  assertion through `say_ok` or `say_fail`. Observed by AC1 and AC2.
- **S2** — The arm discriminates. The same arm writes a second copy with one line, `.
  "$(dirname "$0")/lib/region.sh"`, inserted after `set -u`, runs it the same way, and asserts a non-zero
  exit, so an arm whose copy step stopped isolating the gate reds rather than passing. Observed by AC1.
- **S3** — The floor. `FLOOR_ASSERTIONS` (`tools/check-microformats.test.sh@7a61e363:143`) rises by the arm's two
  assertions. Observed by AC2.

## 3. Non-goals (OUT)

- The gate's own read: `TOOL-dLinkedLibrary-54`'s inline `region_sh` block (id 3).
- A class check over every shipped file that sources `lib/`: the `install-prefix (shipped surface)` leg's
  rule 3 already reads a kit segment under a derived base, and widening it is not this unit's.
- The suite's existing arms and their fixture: unchanged.

### Edges

- **hands-off** `TOOL-dLinkedLibrary-66` — S1's lib-less arm and S2's staged copy, which unit 66 re-stages as the stripped block and asserts at exit 2 (id 33 of the spec audit of units 54 to 64)
- **hands-off** `TOOL-dLinkedLibrary-74` — AC1, which unit 74 answers AMENDED in this unit's ledger (id 1 of the spec audit of units 54 to 64)

## 4. Design

### Evidence

- `tools/check-microformats.test.sh@7a61e363:12` finds the gate beside the suite, so at every prefix the arm
  copies the gate the install received.
- `tools/check-microformats.test.sh@7a61e363:23-26` builds one scratch repository reused by every arm, and
  `fixture` (:29-41) writes a charter the gate passes.
- `tools/govkit/entries/check-microformats.kit.toml@8863a649:24-27` ships the suite beside the gate, so the arm
  runs in every adopter that holds the gate.

### Why a copy alone

The gate resolves its repository with `git rev-parse --show-toplevel` (`tools/check-microformats.sh@6062a55e:24`)
and runs from it, so a copy beside no `lib/` is the adopter's shape: the install holds the gate and its
suite, and nothing else from gov's tool root.

### Rollout

Same order as units 54 and 56, and disjoint from both: this unit writes only the suite. The arm reads
`tools/check-microformats.sh` when the suite runs, which no pass does; at the close the gate it copies
is the one unit 54 leaves, and the arm is green only if that unit carried its block inline. That is the
arm doing its work, not an ordering edge.

### Files touched (estimate)

- `tools/check-microformats.test.sh`: S1 to S3

### Alternatives rejected

- **A line on 43's §7 naming the foreign-prefix leg.** That leg runs every self-test at three prefixes
  with gov's whole tool root present, `lib/` included, so naming it observes nothing new.
- **Asserting the gate's text carries no `lib/`.** A grep passes a gate that reads a sibling file by a
  name built at run time; running the copy observes the behaviour.

## 5. Production-readiness checklist

- security — the arm writes under the suite's own `mktemp -d` scratch, removed by its trap (:13).
- perf / scale — one copy and two gate runs over the fixture already written.
- error / empty / loading states — a copy that cannot be made fails the arm naming the step.
- observability — the arm prints `arm ok` or `arm FAIL` with the exit it saw, as every arm does.
- risks — the arm reds in gov until unit 54 lands; both are order 4, and the close runs after both.
- testing — AC1 and AC2 by probe; the arm itself is the close's.
- migration — none.
- user docs — none under `help/`: the suite's header names its arms.

## 6. Acceptance criteria

- **AC1** — When the arm's two runs are reproduced by hand in a scratch git repository under `%TEMP%/mf55`
  holding the suite's passing fixture as `charter.md`, with the gate's bytes at base `5fede642` (`git show`
  of `check-microformats.sh` at that commit) copied alone into the prefix `pfx/kits`, and `bash` running
  that copy from the repository's root with `charter.md` as its one argument, it exits 0; with the line
  `. "$(dirname "$0")/lib/region.sh"` inserted after `set -u` in that copy, it exits non-zero.
  Red when: a gate that sources a sibling `lib/` file still exits 0 at a lib-less prefix.
- **AC2** — When `grep -n "pfx/kits" tools/check-microformats.test.sh` and `grep -n "^FLOOR_ASSERTIONS="
  tools/check-microformats.test.sh` run at this pass's tip, the first prints the arm's copy line and the
  second the raised floor.
  Red when: the arm is absent, or the floor does not count its two assertions.
  figure: DERIVED at the pass, the floor at base plus 2.

## 7. Gates

`micro-format gate selftest` · `micro-format definitions` · `foreign-prefix parity (every self-test at three prefixes)` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/check-microformats.test.sh · covers AC1 AC2 · the gate copied alone to a lib-less prefix, the failing case staged by a gate that sources a sibling lib/region.sh · FLOOR_ASSERTIONS raised by 2

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 18 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 37 to 53, id 12 (HIGH, item
  H1).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-66, TOOL-dLinkedLibrary-74, promoted from the spec audit of units 54 to 64; nothing else moved.

## 10. Reuse audit

The seam extended is the suite's own `arm` harness and its one reused scratch repository
(`tools/check-microformats.test.sh@7a61e363:23-63`); the arm adds a run, not a harness. `python
tools/codebase-map/reuse_lookup.py "copy-installed kit carries a shared shell function inline under a
parity row"` ranked `rows`, `row`, `resolve_kit_dir` and `kit_rel`, none a lib-less install probe, so no
existing seam fits beyond the suite being extended.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding repair a spec-audited unit at the next order step" --terms "spec-audit promoted high finding repairs order inline parity block tree-kill witness before-image"`
```

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@b57511f056e0 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@b57511f056e0 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-55 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-55.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-1-prompt-writer.md]
