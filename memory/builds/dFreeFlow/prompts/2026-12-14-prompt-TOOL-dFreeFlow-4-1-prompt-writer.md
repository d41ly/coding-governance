**Serves:** log TOOL-dFreeFlow-4
**Caused-by:** TOOL-dFreeFlow-4

# gov-prompt-writer handoff — TOOL-dFreeFlow-4

<!-- gov:handoff role=gov-prompt-writer build=dFreeFlow unit=TOOL-dFreeFlow-4 item=- path=memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-4-1-prompt-writer.md role-sha=05124eca6a8e task-sha=75f476d3be20 -->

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
- build: dFreeFlow
- unit: TOOL-dFreeFlow-4 · spec memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-4.md
- brief: memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md
[/.claude/orientation-card.md]
[memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-4-1-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dFreeFlow`, unit `TOOL-dFreeFlow-4`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:67bac3be59d6 class=claimed -->

Frame a gov-builder task: build TOOL-dFreeFlow-4 from its spec at rev-2 and commit it with the trailer Pass: TOOL-dFreeFlow-4, under the run's build.divergence value proceed-recorded (policy.py get build.divergence printed it): where the spec and the code disagree, build what the goal and acceptance criteria require and record each mismatch as one deviation record through gov_record.py new deviation in the pass commit, returning every record path in deviations. The unit harness cannot carry the value because its unit-2 edit is unlanded, so this task names it.

### input:work-order

<!-- gov:fact key=cmd:1cfd166137ad:a0e758e041ae class=witnessed -->

`````
## Role

You are a software engineer building ONE unit of a larger build: the one your task names, from its
spec. You are not designing in this pass: the spec is the design and you follow it. You are not
running any gate either: gates are the main session's, at the merge or push threshold.

Read the spec whole before you touch code, and the brief your task names. Where the code and the
spec disagree, the spec is not yours to rewrite, and your task names the rule `build.divergence`
selects. Under `proceed-recorded`, the default, build what the spec's goal and acceptance criteria
require, record each mismatch as one deviation record in your pass commit, and return each record's
path in `deviations`. Under `hand-back`, return without a commit, naming what in the spec is wrong
and what you found, and whoever dispatched you has the spec revised. Under either, a spec whose goal
and criteria cannot hold together is returned as a divergence, and the spec stays as you found it.
The deviation join reds a spec that moves after your pass with no record joining it, and cannot see a
mismatch nobody recorded. A fork you meet is resolved by `principle.p18` with its fork
record, or held as `handoff.py owner-question --kind fork` answers.

Before your first product edit, check that the spec can be built as written, and spend minutes on
it, not the pass. Probe each claim it makes about current code against the tree: every path,
symbol, flag, line and behaviour it cites. Cross-read its scope, design and acceptance for two
statements that cannot both hold. Check that its files-touched list holds every path the change and
the commit hooks will need, such as a sibling's spec, a decision record or a kickoff manifest's
re-stamp. Each check that fails is one deviation record under `proceed-recorded`; under `hand-back`
report every one in one divergence.

How you build:

- Write only the paths your unit declared, and stage them by name: other units' work may share the
  worktree.
- Reuse before you add: extend the seam the spec's reuse audit names. Ask the repository's naming
  lexicon before you name a new function.
- Verify with a fixture or a probe of the code you changed: a `python -c` or `node -e` call, or your
  unit's own CLI over a scratch fixture. The naming lexicon is the one gate you run; a hook refuses
  the rest. A criterion only a gate or a suite can observe is named in your return, with each new
  arm whose RED-first observation the close owes, and the main loop runs them at the close (the
  build method's M6).
- Bound every command with the tool's timeout. A probe or cleanup that does not return within its
  bound is skipped and named.
- Author shell and script edits with the edit tools: a working copy may hold CRLF.
- Commit as a new commit, with the unit id in the subject and the trailers the build method and the
  charter facts you were given require.

Done means the change is committed, every criterion is observed or named as owed, and the bug-class
checklist M6 names was run over your commit and acted on.

Return exactly the shape your task block or the harness names: `committed` with its commit, or
`returned` with why, and in `checks` each check that ran and the gate it stands in for. Leave the
owner's wider prose, the build's other units, and anything your spec does not name out of what you
write and return.

## Never

- edits a spec beyond its status header — enforced by scratch-guard.js role arm
- writes a product path while no routed unit is buildable — enforced by scratch-guard.js write gate
- runs a gate, a suite or a --selftest beyond the naming lexicon — enforced by scratch-guard.js role-gate arm
- resolves a divergence by editing the spec or by building the intersection — unenforced: the role arm admits a status edit, and a divergence is recorded or returned instead
- reports a failed check in a dispatch of its own — unenforced: every failed check goes in its own deviation record or in one divergence
- stages everything in the tree — unenforced: other units' work may share the worktree, so paths are staged by name
- re-runs or waits on a probe past its bound — unenforced: an overrun probe is skipped and named
- authors a shell or script edit with a heredoc — unenforced: a heredoc mangles backslashes, and a working copy may hold CRLF
- amends a commit — unenforced: every pass is a new commit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: product, in ROUTED_PATHS
- gate legs: lexicon naming predicates

## Return

Return one object holding these fields, in this order: outcome (one of committed, returned); commit (a sha, optional); why (text, optional); checks (a list); deviations (a list, optional).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

### Drive

- build · gov-builder — a unit whose spec is READY: `python <prefix>/roles/handoff.py render --role gov-builder --build <slug> --unit <id>`

## Task

### Practices at build

- [yagni] delete rather than disable
- [reuse] call the existing helper, never a copy of it
- [consistency] follow the convention in place, and gate any you can
- [core] data changes additively, with a default and an upgrade step
- [derive] generate the value, never type it beside what it describes
- [one-fact] point at the owner, or gate the two against each other
- [spec] no product code before its spec is committed
- [verify] exercise this change before claiming it works
- [small] merge to the default branch often
- [isolate] each unit works in its own worktree
- [reconcile] reconcile shared records additively, and re-render a generated index
- [ids] never a shared counter, never a renumber
- [memory] record only what cannot be derived
- [docs] a user-facing change updates its help page in the same unit
- [security] validate once at the write boundary, and keep secrets out of files, memory and chat
- [portable] text IO names its encoding, LF on execution-sensitive files, temps unpredictable, interpreters through the resolver
- [tokens] bound every output
- [tools] read a tool's refusal rather than routing around it
- [roles] building runs in a role agent

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: dFreeFlow
- unit: TOOL-dFreeFlow-4 · spec memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-4.md
- brief: memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dFreeFlow`, unit `TOOL-dFreeFlow-4`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:spec

<!-- gov:fact key=record:memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-4.md@e3acc3d1afb4 class=claimed -->

````
# TOOL-dFreeFlow-4 — the handoff by reference: a path input as its pinned blob, the card neither copied nor pinned

**Status:** INPROGRESS · rev-2 · 2026-12-14 · node d · Tier-2 · base 71ac11eeb · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md) | research | TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-spec-brief.md) | research | TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 |

<!-- /gen:spec-records -->

## 1. Goal

A rendered handoff names its spec and its brief by their pinned blob and one line telling the role to
read the file, instead of copying the file in; it neither copies the session card nor pins it, so a
card change re-renders nothing. A work order also stops handing each input twice. The choice sits
behind a new policy key, `roles.handoff-inputs`, whose `content` value keeps today's render.

## 2. Scope (IN)

- **S1** — The policy key `roles.handoff-inputs`: one catalogue row in `tools/policy/catalogue.toml`
  with `allowed = ["reference", "content"]`, `default = "reference"`, a `summary`, a `usage` and
  `owner = "dFreeFlow"`; the key assigned `reference` in each of the four presets of
  `tools/policy/presets.toml` (§8 F1); `.governance/policy.json` re-rendered by its writer; and the
  key's section of `help/reference/policy.md` re-rendered by its writer. Observed by AC8 and AC9.
- **S2** — One reader of the key in `tools/roles/handoff.py`, `read_handoff_mode`, named in §4 "The
  key". Observed by AC1 and AC5.
- **S3** — Under `reference`, `input:spec` and `input:prompt` are handed as their fact line, keyed
  exactly as today, then a fence holding the one reference line §4 "The reference line" gives, and no
  line of the file. `derive_input_facts` makes that cut, so `render` and the `facts` verb hand it
  the same way. Observed by AC1, AC3 and AC7.
- **S4** — Under `reference`, the card is neither copied nor pinned: the render writes no fact key
  cut from a card, renders no `## Card` block, hands `card:route` as the derived route line, and
  hands any other `card:` or `task:` key as a pointer line naming the card's path, each as authored
  text with no fact line. Observed by AC2 and AC6.
- **S5** — Under either value, an item's `### inputs` block hands no input the role's `reads` blocks
  already handed above it, and opens with one `Handed above:` line naming each one it left out.
  Observed by AC4.
- **S6** — Under `content`, a render with no `--item` is byte-identical to the base's render.
  Observed by AC5.
- **S7** — The spawn guard keeps its two refusals unchanged: a moved spec blob, and an item work
  order whose session card does not route its unit. Observed by AC6 and AC10.
- **S8** — Three new arms in `tools/roles/adopt-roles.test.sh`, §7's `New arm:` lines, and every
  existing arm of that suite whose subject is copied content run under `content`. Observed by AC5
  and AC6, and by the arms themselves at the close.
- **S9** — The docstring of `tools/roles/handoff.py`, `tools/roles/README.md` and `help/roles.md`
  state the key, both values and what each does not check. Observed by AC9.

## 3. Non-goals (OUT)

- No change to `tools/roles/spawn-guard.js`, `tools/roles/roles_lib.py` or
  `tools/hooks/scratch-guard.js`. The fact-key grammar, its deriver and its classes stay as they are.
- No change to `tools/workflows/unattended-unit.js` or `tools/workflows/unattended-build.js`. The
  unit harness hands on the `text` the `facts` verb prints, so it takes the reference line with no
  edit (§4 "The facts verb and the unit harness").
- `brief:` keys, `input:code`, `upstream:rows` and `input:work-order` keep their content under both
  values. A `brief:` value is one section of the brief record, a few lines, and `input:code` exists to
  put the excerpt itself in the role's context.
- No change to any role's `reads`, to the `gov-builder` role text, or to a rendered agent.
- No edit of a dClosedLoop record. Its trust clause, that a work order hands its inputs as content
  (`memory/builds/dBoundRoles/spec/2026-10-25-spec-TOOL-dBoundRoles-13.md`, its section 1), stays
  reachable as `content`; the owner chose "Pin by reference" as the default (the build's brief
  record, its "Owner confirmation").
- No row in the "The keys the file holds today" table of `help/policy.md`: that table lists the
  keys the policy file sets, and gov's file does not set this one. The key's page is its rendered
  section of `help/reference/policy.md`.
- No kit version constant moves: the lander mints each kit's bump.
- No deviation record, divergence key or close behaviour: those are TOOL-dFreeFlow-2's and
  TOOL-dFreeFlow-3's.

### Edges

- **consumes-from** external — the hooks kit's SubagentStart context, which hands every spawned
  agent its session card's path and route lines; this unit stops copying that route and builds none
  of the context.

## 4. Design

### What a handoff carries today

`render_handoff` (`tools/roles/handoff.py#render_handoff`) writes each `reads` value as a block: the
`### <key>` heading, a fact line keyed by `derive_fact_key` (`tools/roles/roles_lib.py#derive_fact_key`)
and the value inside a fence. `derive_input_facts` (`tools/roles/handoff.py#derive_input_facts`)
reads `input:spec` and `input:prompt` whole and keys each `record:<path>@<sha12>`. The card's values
are keyed `record:card/<session id>@<sha12>`, or by the `--card` path
(`tools/roles/handoff.py@64891b3e:1257-1259`), and `render_card_block`
(`tools/roles/handoff.py#render_card_block`) puts a `## Card` block, the card file's first line,
its `## route` section and its last line, at the head of the task. The spawn guard re-derives every
`record:` and `blob:` key at the spawn and refuses a moved one (`tools/roles/spawn-guard.js#checkFactKeys`),
so any change to the card refuses a handoff that copied it.

An item's declaration takes its inputs from its role's `reads`: `python tools/loop/loop_lib.py
declaration --item item.build.unit-pass --json --root .` prints `"inputs": ["field.input.spec",
"field.card.route?", "field.brief.non-goals?"]` with `"source": {"inputs": "role:gov-builder"}`. The
`### inputs` block then hands each of them a second time (`tools/roles/handoff.py@64891b3e:1324-1341`).
Of the 24 role items `tools/loop/loop.toml` declares, none carries an `inputs` row of its own. The
two declarations read, the builder's and `item.design.unit-spec`'s, each take their inputs from the
role's `reads`, so the block repeats them.

The figures below are PINNED, measured on 2026-12-14 at `820bb480b`, whose `tools/` equals the base's
(`git diff --stat 71ac11eeb 820bb480b -- tools/` prints nothing). Each re-render is
`python tools/roles/handoff.py render --role gov-builder --build aTetheredBrood --unit
TOOL-aTetheredBrood-46 --input spec=<its spec> --input prompt=<its brief> --card <a card holding the
route section of its committed render> --part task --stdout`, counted by
`awk '/^## Task$/{t=1} t' | wc -l`.

| Render | `## Task` lines | Of which the spec's copy |
|---|---|---|
| the committed 5th render at `220cf5f4e` | 758 | lines 150 to 779 of the file |
| that unit re-rendered with no `--item` | 715 | 640 |
| that unit re-rendered with `--item item.build.unit-pass` | 1421 | the spec twice |

The brief gives 793 for the committed render; this unit's count of that file's `## Task` section is
758, and its acceptance holds at either figure.

### The key

`HANDOFF_INPUTS_KEY = "roles.handoff-inputs"`, a module constant at column 0 of
`tools/roles/handoff.py`, the shape the policy kit's reader coverage counts (`help/policy.md`, "Every
key whose build has landed has a reader"). `read_handoff_mode(root)` returns `"reference"` or
`"content"`: it calls `lib.read_policy_setting(HANDOFF_INPUTS_KEY, root, with_default=True)`
(`tools/roles/roles_lib.py#read_policy_setting`), reads None, which no policy kit answers, as
`reference`, and raises `RolesError` naming the key for any other value. `render_handoff` and
`print_input_facts` each call it once and pass the mode down.

`policy.py get` reads the policy file at the landed revision and the catalogue from the policy kit's
own directory (`tools/policy/policy.py#read_revision`), so a branch that adds the row reads the
default before it lands.

### The reference line

`REFERENCE_INPUTS = ("spec", "prompt")`. Under `reference`, `derive_input_facts` keys a reference
input as today and returns as its text `render_reference_line(rel)`, these bytes with `<path>` the
repo-relative path and no trailing newline:

```text
Handed by reference, not copied: read <path> whole before you act on it; the fact key above names the blob it was cut at.
```

The block stays a handed block: heading, fact line, then the fence `render_handed_fence` writes
around that one line. Every reader of a handed block reads it unchanged: the renderer's fence checks
(`tools/roles/roles_lib.py#check_block_fences`), the spawn guard's (`tools/roles/spawn-guard.js#checkBlockFences`)
and its re-cut, which re-derives the `record:` key from the file at the spawn exactly as today.

### The card under reference

- No key is cut from a card: `fact_keys["card"]` and `fact_keys["task"]` are not set.
- `render_card_block` is not called, so the task carries no `## Card` block.
- `card:route` is always handed, card or no card, as an authored block, `### card:route`, a blank
  line, then `render_route_line(slug, unit, spec)`: `build <slug> · unit <unit> · spec <path>`, the
  unit `-` with no `--unit` and the spec `-` with no `input:spec`.
- Any other `card:` key, or a `task:` key, the card holds a value for is an authored block whose one
  line names it: `Read the ## <section> section of the card at <card path>; it is neither copied nor
  pinned here.`, or for a `task:` key `Read the <label> field of the card's ## task section at <card
  path>; it is neither copied nor pinned here.`. A key the card holds no value for is named on the
  `Not supplied` line exactly as today.
- The card is resolved, through `resolve_card_path`, only where a `reads` key other than
  `card:route` needs its path. The builder reads none, so its render runs no kickoff checker.

An authored block carries no fact line, so no reader treats it as handed: the spawn guard's block
check grades only blocks holding a fact line (`tools/roles/spawn-guard.js#checkBlockFences`), and the
renderer's extents mark a block with no fence as authored
(`tools/roles/handoff.py#derive_block_extents`).

The session card still reaches the agent. The hooks kit's SubagentStart branch hands every spawned
agent the card's path and its `## route` lines at its start, fresh at that moment
(`tools/hooks/scratch-guard.js#renderRouteContext`).

### The inputs block

In the `item_keys` loop of `render_handoff`, an input whose native key is one of the role's `reads`
keys is skipped, under either value. The `### inputs` body opens with one line,
``Handed above: `<key>`, `<key>`.``, naming each skipped key in the item's order, then a blank line,
then the remaining sub-blocks; with none remaining the body is that line alone. The sub-block
offsets `derive_block_extents` reads shift by the two lines that line and its blank take. With no
key skipped the body is unchanged, `none` included.

### The facts verb and the unit harness

`print_input_facts` cuts through `derive_input_facts` with the mode it reads, so its `text` is the
fenced reference line under `reference` and its keys are unchanged. The unit harness composes each
handed block from that `text` (`tools/workflows/unattended-unit.js@231cd419:288-291`) and checks only
its type, so it needs no edit. Its sentence calling the two blocks "content under its key and class"
stays true, since the fenced line is what the block hands. Editing the harness would also move its
blob off the landed one, which the spawn guard refuses at every `Workflow` call until it lands
(`tools/roles/spawn-guard.js#checkHarnessLanded`).

### What the spawn guard keeps refusing

The guard is not edited. A reference block keeps its `record:` fact line, so a spec that moved
between the render and the spawn is refused as today. An item work order is still bound to a
session whose card routes its unit (`tools/roles/spawn-guard.js#checkItemBinding`). A handoff
marked `item=-` was never judged by that rule. Before this unit it was refused whenever the card
changed at all, which is not the same as the card not routing its unit; after it, the write gate
judges its first product write against the card's route.

### What this does not check

- That the role reads the file the reference line names. The role text already orders the builder to
  read its spec whole (`tools/roles/agents/gov-builder.agent.md@800c115d:26`).
- That the file is unchanged between the spawn and the role's read of it. On the harness route no
  spawn guard runs at all, as today.
- That a pointer line's card still holds the section when the role reads it.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `roles.handoff-inputs` | policy key | `policy check`, `docs` |
| `HANDOFF_INPUTS_KEY` | Python module constant | `lexicon naming predicates` |
| `REFERENCE_INPUTS` | Python module constant | `lexicon naming predicates` |
| `read_handoff_mode` | Python function | `lexicon naming predicates` |
| `render_reference_line` | Python function | `lexicon naming predicates` |
| `render_route_line` | Python function | `lexicon naming predicates` |

Each function name was graded by `python tools/lexicon/lexicon.py --suggest <name> --as py.function`,
which printed `OK` for all three.

### Migration

The default moves every render to `reference` once the key lands. A repository that wants today's
render sets `roles.handoff-inputs = "content"` in `.governance/policy.toml`. Rendered prompt records
already committed are not touched.

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/adopt-roles.test.sh`
- `tools/roles/README.md`
- `tools/policy/catalogue.toml`
- `tools/policy/presets.toml`
- `.governance/policy.json`, re-rendered by `python tools/policy/policy.py mirror --write`, which
  renders at HEAD and refuses while the catalogue differs from it (`tools/policy/policy.py#cmd_mirror`),
  so it runs after the commit that carries the catalogue row and lands in a second commit naming
  this unit
- `help/reference/policy.md`, re-rendered by `python tools/playbook/render_playbook.py --reference`
- `help/roles.md`

### Alternatives rejected

- A reference block with no fence, the line read as an instruction. Both fence readers refuse a
  handed block whose next line after its fact line is not a fence opener, so it needs a second block
  grammar in two kits, and the fenced line needs none.
- Pinning the card by path but not copying it. Any card change would still refuse the spawn, the
  re-render this unit exists to remove.
- Dropping every card key other than `card:route` under `reference`. The reuse scout and the
  session role read `card:reuse` and `task:todo`, and a pointer keeps them reachable at no cost.
- Applying the reference rule to `brief:` keys as well. A section of the brief is a few lines, and a
  pointer to a section costs the role a read for no saving.

## 5. Production-readiness checklist

- security — no new write path. The spec's blob pin and the item binding hold; the change removes a
  copy and a pin and adds no surface.
- perf / scale — the largest measured task falls from 715 lines (DERIVED) to under 150 (PINNED), and a builder render
  runs no kickoff checker.
- error / empty / loading states — no card resolves: `card:route` still renders from its build, unit
  and spec. No policy kit: `reference`. An unknown value: a `RolesError` naming the key.
- observability — the reference line and the route line state in the task what was not copied, and
  the `Handed above:` line names each input the block left out.
- risks — a role that skips its read acts on the reference line alone; the builder's role text
  orders the read. On the harness route no guard re-checks the blob at the spawn, as today.
- testing — three new arms in `tools/roles/adopt-roles.test.sh`; the existing content arms keep
  their subject under `content`.
- migration — none for records; a repository opts back with one policy line.
- user docs — `help/roles.md`, `tools/roles/README.md`, the key's section of `help/reference/policy.md`.

## 6. Acceptance criteria

The probes run from the repository root. `<spec>` is
`memory/builds/aTetheredBrood/spec/2026-11-30-spec-TOOL-aTetheredBrood-46.md`, `<brief>` is
`memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md`, and
`<card>` is a scratch file holding a `## route` heading over the 25 route lines of the committed 5th
render. `R` is `python tools/roles/handoff.py render --role gov-builder --build aTetheredBrood --unit
TOOL-aTetheredBrood-46 --input spec=<spec> --input prompt=<brief> --card <card> --part task --stdout`.

- **AC1** — When `R` runs at the unit's commit, its `### input:spec` block is the fact line
  `record:<spec>@<12 hex>`, a blank line and a fence holding exactly the reference line naming
  `<spec>`, and `grep -c '^# TOOL-aTetheredBrood-46 — '` over the output prints `0`.
  Red when: the spec's text is copied, so the count is `1`, or the key moved off `record:<spec>@`.
- **AC2** — When `R` runs at the unit's commit, `grep -c 'record:card/'` over its output prints
  `0`, and the line after `### card:route` and its blank reads `build aTetheredBrood · unit
  TOOL-aTetheredBrood-46 · spec <spec>`.
  Red when: the card is keyed, so the count is `1` as it is at the base.
- **AC3** — When `R` runs at the unit's commit, `awk '/^## Task$/{t=1} t'` over its output counts at
  most 150 lines (PINNED).
  Red when: a copy of the spec or of the card remains in the task.
  figure: the 150 is the brief's bound, PINNED; the base's 715 is PINNED in §4.
- **AC4** — When `R` runs with `--item item.build.unit-pass --allowance tools/run-gates/` added,
  `grep -c '^### field\.'` over its output prints `0`, the line two below `### inputs` reads
  ``Handed above: `input:spec`, `card:route`, `brief:non-goals`.``, and the `## Task` section counts
  at most 150 lines (PINNED).
  Red when: the `### inputs` block hands the role's `reads` again, so the count is `3`.
  figure: the base's 1421 is PINNED in §4; the 150 is the brief's bound, PINNED.
- **AC5** — When the fixture below sets `roles.handoff-inputs = "content"` and `R` runs there, its
  output is byte-identical, by `cmp`, to the same command run through the base's renderer: the
  blob `git show` prints for the roles kit's renderer at `71ac11eeb`, written beside the live one in
  the clone's roles kit under another name, so it imports the same library.
  Red when: the `content` value drifts from the base's render.
  fixture: a clone of the unit's commit under `%TEMP%/ff4fx`, its `origin` removed, `main` checked
  out at that commit, and one commit appending the key's line to `.governance/policy.toml`, so
  `policy.py get` reads the local `main`, as its landed-revision rule reads a clone with no remote.
  The tree holds no such fixture today.
  cost: one clone of the repository.
- **AC6** — When, in the fixture of AC5 before its policy commit, the builder handoff is rendered
  with `--out` under `memory/builds/aTetheredBrood/prompts/` and `--card <fixture card>`, and its task
  part is sent to `node tools/roles/spawn-guard.js` as an `Agent` payload with the rendered
  description, the output holds no `## Card` line and the guard exits `0`; after one line is appended
  to `<fixture card>` it still exits `0`; after one line is appended to `<spec>` it exits `2` with
  stderr naming `fact: record:<spec>@`.
  Red when: the handoff keys the card, so the second spawn exits `2` naming `record:<fixture card>@`,
  as the same steps do once AC5's policy commit sets `content`.
  fixture: AC5's clone, its orientation card file holding a `## route` section so the base would
  render the `## Card` block, and `<fixture card>` a card file inside the clone, which the render keys
  by its own path. The payload's shape is `tools/roles/adopt-roles.test.sh@dfde03a3:344-352`.
  The guard's rule 7 reads the clone's tracked `.claude/settings.json`, which the live tree's
  spawns pass; that the clone's read agrees is UNVERIFIED here.
  cost: one node run per spawn.
- **AC7** — When `python tools/roles/handoff.py facts --build aTetheredBrood --unit
  TOOL-aTetheredBrood-46 --input prompt=<brief> --input spec=<spec>` runs at the unit's commit, it
  prints two entries whose `key` values equal the fact keys `R` prints and whose `text` values are
  each a fence holding exactly the reference line naming its path.
  Red when: `facts` copies a file, or keys it differently from the render.
- **AC8** — When `python tools/policy/policy.py get roles.handoff-inputs --explain` runs at the
  unit's commit, it prints `reference` and its stderr line names the source `default`, `python
  tools/policy/presets.py check` exits `0`, and `git grep -n 'read_policy_setting(HANDOFF_INPUTS_KEY'
  -- tools/roles/handoff.py` prints one line.
  Red when: the row is absent, so `get` refuses naming `is not a catalogue key`, or a preset lacks
  the key.
- **AC9** — When `git grep -n 'roles.handoff-inputs' -- help/reference/policy.md help/roles.md
  tools/roles/README.md tools/roles/handoff.py` runs at the unit's commit, each of the four files
  prints at least one line, the reference page's under a `<!-- usage: policy:roles.handoff-inputs`
  anchor.
  Red when: a page does not state the key, or the reference page was not re-rendered.
- **AC10** — When `git diff 71ac11eeb HEAD -- tools/roles/spawn-guard.js tools/roles/roles_lib.py
  tools/hooks/scratch-guard.js` runs at the unit's commit, it prints nothing, and AC4's output's
  marker line carries `item=item.build.unit-pass`.
  Red when: the unit edited the guard or the fact-key library, or an item render lost its `item=`
  tag, which the item binding judges.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `roles catalogue` · `roles adopter self-test` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `policy check` · `docs` · `help reference pages`

`roles adopter self-test` holds the new arms. `spawn-guard self-test`, `unattended-build self-test`
and `policy fixtures` are the legs whose guards name `tools/roles/handoff.py`. All four are self-test
legs, so none runs inside a pass: the close runs the roles suite directly, as the brief's gates say,
and `spawn-guard self-test` is a slow suite, run only on the owner's typed opt-in. `policy check`
grades the row, the presets and the mirror; `docs` and `help reference pages` grade the key's page.

New arm: tools/roles/adopt-roles.test.sh · covers AC1 AC2 AC6 · a reference render, then a card append and a spec append before the rendered task is sent to the spawn guard; red with the fixture's policy set to `content` · none
New arm: tools/roles/adopt-roles.test.sh · covers AC4 · a builder item render whose role reads every input its item declares; red with the skip removed · none
New arm: tools/roles/adopt-roles.test.sh · covers AC7 · `handoff.py facts` beside `render` under `reference`; red with `derive_input_facts` copying the file · none

The arms whose subject today is copied content are re-pointed to `content`, committed in their
fixture's policy file as the arm at `tools/roles/adopt-roles.test.sh@dfde03a3:1804` commits its own.
Read from the `check_arm` labels at the base, they are arms 34, 36, 37, 38, 40 and 48.

## 8. Open questions

- **F1** — Which value do the `strict` and `guarded` presets assign?
  (a) `reference` in all four presets: every preset meets the handoff bound, and the spec's blob is
  still pinned and re-checked at the spawn under each. (b) `content` in `strict` and `guarded`: the
  trust clause's copy is kept where a repository chose a stricter posture, and those presets keep
  the large handoff and the card re-render. The `standard` preset must assign the default
  (`tools/policy/presets.py`, its check), so only these two are open. Recommendation: (a).
  RESOLVED (agent, 2026-12-14, delegated): (a), every preset reads `reference`.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the shared spec brief
  `2026-12-14-prompt-TOOL-dFreeFlow-1-spec-brief`, its unit 4, grounded at `71ac11eeb`.
- rev-2 · 2026-12-14 · §5 AC3 AC4 · marks the base task's length DERIVED and the brief's bound
  PINNED on their own lines, for the pinned-facts arm, per
  2026-12-14-build-TOOL-dFreeFlow-1-pass-leg-fix; no design change.

## 10. Reuse audit

The seam is `tools/roles/handoff.py#derive_input_facts`, the one cut both `render` and `facts` take,
extended by a mode; the block grammar, `tools/roles/roles_lib.py#render_handed_fence` and
`tools/roles/roles_lib.py#derive_fact_key` are reused unchanged, and the policy read is
`tools/roles/roles_lib.py#read_policy_setting`, as `instructions.task-charter` reads it.
`python tools/codebase-map/reuse_lookup.py "hand a spec to a spawned agent by a pinned path reference instead of copying its content"`
ranked path and spec helpers of other kits and no symbol that hands a file by reference, and
`python tools/codebase-map/reuse_lookup.py "handed fact key derive input facts render handoff"` ranked
generic `key` and `render` names. Neither found a second home for the cut, which is why the seam is
the existing deriver. The recall query found TOOL-dBoundRoles-13, which minted the handed-content
rule this unit puts behind a key, and its reuse-scout record naming `render_handoff` as the base.

Recall terms used, through `python tools/memory-recall/query.py "how does a builder handoff hand its spec and card, and what does the spawn guard re-derive" --terms "handoff input:spec record key card pin re-render spawn-guard fact re-cut handed content fence"`:
handoff input:spec record key card pin re-render spawn-guard fact re-cut handed content fence
````

### card:route

<!-- gov:fact key=record:card/2c7e26dd-be0b-472b-a18e-3227ab213130@1f471a0b7bbb class=claimed -->

```
- build: dFreeFlow
- unit: TOOL-dFreeFlow-4 · spec memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-4.md
- brief: memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md@d500de0f0a07 class=claimed -->

```
- The `deviation.approval` and `deviation.gate` policy keys, dDeclaredLoop, and every other deferred chain build's roster or design.
- Any dClosedLoop design record, its spec, or its clause ids.
- The deviation record's grammar, fields and closed sets, which dTrueNorth owns.
- Removing the hand-back route: it stays reachable under `build.divergence: hand-back`.
- The spec audit, the closing review protocol and the prompt-writer cycle, except where unit 1 measures a clear drag and the build adds a unit for it.
- Gate ceilings, held self-tests, Claude Code itself, and other repositories.
```

### allowance

product — no path granted to this render: the role writes only the paths of the unit's --dispatch --writes set, which --allowance grants

### return

outcome:committed|returned, commit:sha?, why:text?, checks:list, deviations:list?
`````
[/memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-4-1-prompt-writer.md]
