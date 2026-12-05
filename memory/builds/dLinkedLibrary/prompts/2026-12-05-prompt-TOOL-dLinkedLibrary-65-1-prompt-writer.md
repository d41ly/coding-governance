**Serves:** log TOOL-dLinkedLibrary-65
**Caused-by:** TOOL-dLinkedLibrary-65

# gov-prompt-writer handoff — TOOL-dLinkedLibrary-65

<!-- gov:handoff role=gov-prompt-writer build=dLinkedLibrary unit=TOOL-dLinkedLibrary-65 item=- path=memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-1-prompt-writer.md role-sha=05124eca6a8e task-sha=20a83c61ff3a -->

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
- unit: TOOL-dLinkedLibrary-62 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-62.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-build-brief.md
[/.claude/orientation-card.md]
[memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-65`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:7eecd3550712 class=claimed -->

Frame the rev-2 revision of TOOL-dLinkedLibrary-65: re-ground the micro-format gate's region guard on the inline block unit 43 built, re-point the edges and gates after unit 54 retired and unit 66 was superseded by unit 55's arm, and re-cite every bare line citation.

### input:work-order

<!-- gov:fact key=cmd:e16d0f92ef11:1d2678c715c7 class=witnessed -->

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
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-62 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-62.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-build-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dLinkedLibrary`, unit `TOOL-dLinkedLibrary-65`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### brief:prompt

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-revision-brief.md@0fdd985127c6 class=claimed -->

```
> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-revision-brief.md@0fdd985127c6 class=claimed -->

```
Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-65.md` (rev-1, base
`5fede642`) so it can be built as written at HEAD. The unit it repairs, TOOL-dLinkedLibrary-54, is retired
WONTDO (`e81f2014e`); TOOL-dLinkedLibrary-66, which this spec names as the standing arm, is WONTDO and
superseded by TOOL-dLinkedLibrary-55 (`aa21f79cf`), CLOSED at `165108ea7`. The defect still holds at HEAD:
`tools/check-microformats.sh` reads `block=$(region ...)` with no test that `region` is defined, so a copy
whose inline `region_sh` block is absent exits 2 naming the fence pair, the wrong cause. Fold each item
below, and re-read every other claim the spec makes about code at HEAD. Settle each fork under the
delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
principle.p18), and record it as an §8 item RESOLVED (agent) with its fork record. The status stays
`DEFERRED`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-revision-brief.md@0fdd985127c6 class=claimed -->

```
- **H1 — the block as unit 43 built it.** The inline `region_sh` block in `tools/check-microformats.sh`
  is TOOL-dLinkedLibrary-43's (its S3), and it defines `region` and `splice`. Restate §1, S1, the §3
  non-goal on the block's body, the §4 evidence and the "read after S1" sketch against the gate at HEAD,
  including the refusal text the `block=$(region ...)` line prints today.
- **H2 — the edges after 54's retirement and 66's supersession.** Re-point every edge, non-goal and §7
  line that names 54 or 66. Read what TOOL-dLinkedLibrary-55 built in `tools/check-microformats.test.sh`
  for the stripped-block copy, and say whether that arm already observes this unit's refusal or whether
  this unit owes a `New arm:` line asserting its wording. Read TOOL-dLinkedLibrary-74's spec and say
  whether the hand-off to it still holds.
- **H3 — every other code claim.** Re-cite each bare `:NNN` (the gate's exit table and set line, the
  `check-unattended.sh` body, the gate's refusals) as `path#symbol` or blob-pinned. Read which guard
  `tools/check-microformats.sh` trips in `tools/gate-legs.json` and make §7's leg line match. Touch no
  `KIT_*_VERSION` constant and no `gov:kit` marker: the lander mints versions (`tools/push-main.sh` head
  comment, TOOL-aMendedFleet-65).
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-2 line.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-revision-brief.md@0fdd985127c6 class=claimed -->

```
- The spec is at rev-2, with a §9 line naming H1 to H3 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-65` admits it.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-revision-brief.md@0fdd985127c6 class=claimed -->

```
Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-revision-brief.md@0fdd985127c6 class=claimed -->

```
- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-74 included: its own revision is separate.
- Re-opening a resolved fork beyond what H1 to H3 move.
```

### input:spec

<!-- gov:fact key=record:memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-65.md@23525480cfd4 class=claimed -->

````
# TOOL-dLinkedLibrary-65 — the micro-format gate refuses by name when its inline region reader is absent

**Status:** DEFERRED · rev-1 · 2026-10-27 · node d · Tier-2 · base 5fede642 · streams tooling · order 5 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-65-deviation-651.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-65-deviation-651.md) | deviation | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-65-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-revision-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-74 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 54 to 64
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md`) confirmed
finding **id 24 at HIGH**, report item **H1**. Id 33 shares the item and is its own unit,
`TOOL-dLinkedLibrary-66`. Item M1 (ids 1 and 34) is the same defect at medium, batched in
`TOOL-dLinkedLibrary-74`.

`TOOL-dLinkedLibrary-54` AC3 stages the red half of its lib-less check by inserting `.
"$(dirname "$0")/lib/region.sh"` after `set -u`. The gate runs `set -u` with no `set -e`
(`tools/check-microformats.sh@6062a55e:23`), so a failed `.` prints an error and the script carries on, and 54's
inline `region_sh` block still defines `region`: the staged copy exits 0, as the audit reproduced. The
break that matters is the one `TOOL-dLinkedLibrary-43` would ship, the inline block absent and a source
line in its place. Under it `region` is undefined, and 54's read (`block=$(region …) || { …; exit 2; }`,
54 §4) exits 2 saying the fence pair is not one open above one close, which names the wrong cause.

This unit has the gate check that its reader is defined before it reads, and refuse naming the absent
block, so 54's isolation is observed on the real break. It repairs `TOOL-dLinkedLibrary-54` and builds
one step after it (order 5).

## 2. Scope (IN)

- **S1** — The guard. Below its `# <<< region_sh` marker and above the read, `tools/check-microformats.sh`
  runs `declare -F region >/dev/null || { echo "check-microformats: the inline region_sh block is absent,
  so this gate has no region reader, and the gov library directory never ships with it"; exit 2; }`. The
  line names no path under the library directory. Observed by AC1 and AC2.
- **S2** — The staged break. The red case of the gate's isolation is a copy holding, where the lines
  from `# >>> region_sh` to `# <<< region_sh` stood, only the line `. "$(dirname "$0")/lib/region.sh"`. At a prefix holding no library directory that copy exits 2 printing S1's line; beside a
  copy of the canonical `region.sh` in that directory it exits 0. Observed by AC2.

## 3. Non-goals (OUT)

- The standing arm that runs this break in the suite that ships with the gate:
  `TOOL-dLinkedLibrary-66` (id 33).
- Unit 54's acceptance ledger answer for its AC3: `TOOL-dLinkedLibrary-74`'s item for id 34.
- `set -e`: unchanged. It would turn every unguarded failing command into an exit the gate's exit table
  (:22) does not name.
- The `region_sh` block's body: `TOOL-dLinkedLibrary-18`'s, carried by 54 unchanged.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-54` — S1's inline `region_sh` block and AC3's staged break, which S1 guards and S2 re-stages as the stripped block (id 24)
- **hands-off** `TOOL-dLinkedLibrary-74` — the guard's `region_sh` line, which unit 74 records in unit 54's ledger (id 34 of the spec audit of units 54 to 64)

## 4. Design

### Evidence

- `tools/check-microformats.sh@6062a55e:22-23`: "Exit 0 = every definition satisfies the grammar · 1 = an
  offender · 2 = could not run", then `set -u`; the file sets no `-e` and no `-o`.
- `tools/unattended/check-unattended.sh@b27a8544:211-216`: the `region` body the factory carries defines one
  function, `region`, so `declare -F region` answers exactly whether the block ran.
- The audit's reproduction (finding id 33): the base gate copied to a lib-less prefix with the source line
  inserted printed `No such file or directory`, then `microformats OK`, rc 0.

### The read after S1

```bash
# <<< region_sh
declare -F region >/dev/null || {
  echo "check-microformats: the inline region_sh block is absent, so this gate has no region reader, and the gov library directory never ships with it"; exit 2; }
block=$(region "$FILE" "$OPEN" "$CLOSE") || {
  echo "check-microformats: the fence pair in $FILE is not one open above one close"; exit 2; }
```

### Files touched (estimate)

- `tools/check-microformats.sh`: S1

### Alternatives rejected

- **`. "$(dirname "$0")/lib/region.sh" || exit 2` as the staged line.** It exits 2 too, but it names
  nothing and S2 would then stage a line the shipped gate must never hold.
- **Keeping 54's inserted source line as the break.** It exits 0 on a correct gate, so the criterion
  is red on every correct build.

## 5. Production-readiness checklist

- security — read-only gate; the guard runs before any line of the charter is graded.
- perf / scale — one builtin call.
- error / empty / loading states — an absent reader exits 2 naming the block, never a misleading pair
  message and never a clean set.
- observability — the refusal line names `region_sh`.
- risks — none beyond 54's: the guard reads only a function the block defines.
- testing — AC1 and AC2 by probe and a scratch install.
- migration — none: an adopter receives the guard on update.
- user docs — none under `help/`: the gate's header states its exits.

## 6. Acceptance criteria

- **AC1** — When `grep -n 'declare -F region' tools/check-microformats.sh` and `grep -n '^# <<< region_sh'
  tools/check-microformats.sh` run at this pass's tip, each prints one line, the guard's number the
  greater.
  Red when: the guard is absent, or sits above the block it tests.
- **AC2** — When the gate at this pass's tip is copied alone to the prefix `gov` of a scratch git
  repository under `%TEMP%/mf65` holding `coding-governance-agents.template.md`, and `bash` runs that copy
  from the repository's root: the copy as shipped exits 0; S2's stripped copy exits 2 and prints `region_sh
  block is absent`; and the stripped copy with the canonical `region.sh` placed in the prefix's library
  directory exits 0.
  Red when: the stripped copy exits 0 at a lib-less prefix, or exits 2 with another cause.

## 7. Gates

`micro-format definitions` · `micro-format gate selftest` · `govkit acceptance matrix` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

No new arm: `TOOL-dLinkedLibrary-66` re-stages the shipped arm on S2's break, and AC2 is this pass's
probe.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 18 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 54 to 64, id 24 (HIGH, item
  H1).

## 10. Reuse audit

The seam extended is unit 54's inline `region_sh` block and the gate's own exit-2 refusals
(`tools/check-microformats.sh@6062a55e:38-57`); the guard adds one test of a function the block defines. `python
tools/codebase-map/reuse_lookup.py "refuse a micro-format gate whose inline region reader is missing"`
ranked `read`, `read_text`, `read_conf`, `read_journal` and `region` (`tools/unattended/check-unattended.sh`,
the body being carried), none a definition guard, so no existing seam fits beyond the block and the gate.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding of a spec audit repair a unit at the next order step" --terms "spec-audit promoted high finding repairs order staged break conf reader row grammar census indirection"`
````

### task:reuse

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@0e9ae83ef548 class=claimed -->

```
each spec's §10 names its seam; the harnesses tools/workflows/unattended-build.js and unattended-unit.js drive the passes.
```

### card:route

<!-- gov:fact key=record:card/1f60312d-68a7-4435-8d63-cdaff146e165@0e9ae83ef548 class=claimed -->

```
- build: dLinkedLibrary
- unit: TOOL-dLinkedLibrary-62 · spec memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-62.md
- brief: memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-build-brief.md
```

### allowance

- memory/builds/dLinkedLibrary/spec/

### return

outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text
`````
[/memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-1-prompt-writer.md]
