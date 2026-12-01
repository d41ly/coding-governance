**Serves:** log TOOL-dBoundRoles-111
**Caused-by:** TOOL-dBoundRoles-111

# gov-prompt-writer handoff — TOOL-dBoundRoles-111

<!-- gov:handoff role=gov-prompt-writer build=dBoundRoles unit=TOOL-dBoundRoles-111 item=- path=memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-3-prompt-writer.md role-sha=05124eca6a8e task-sha=b65104528677 -->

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
- build: dBoundRoles
- unit: TOOL-dBoundRoles-111 · spec memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-111.md
- brief: memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-spec-brief.md
[/.claude/orientation-card.md]
[memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-3-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dBoundRoles`, unit `TOOL-dBoundRoles-111`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:ed5ba4f9977b class=claimed -->

Frame the builder's pass of TOOL-dBoundRoles-111 from the spec handed as spec: S1 to S5 in order, every render by its own writer, its change record written by build_records.py as S2 says, one commit, AC1 to AC5 observed before it returns.

### input:work-order

<!-- gov:fact key=cmd:1cfd166137ad:1901be2beeb9 class=witnessed -->

`````
## Role

You are a software engineer building ONE unit of a larger build: the one your task names, from its
spec. You are not designing in this pass: the spec is the design and you follow it. You are not
running any gate either: gates are the main session's, at the merge or push threshold.

Read the spec whole before you touch code, and the brief your task names. Where the code and the
spec disagree, the spec is not yours to rewrite: return without a commit, naming what in the spec is
wrong and what you found, and whoever dispatched you has the spec revised. A divergence is reported,
and the spec stays as you found it. A fork you meet is resolved by `principle.p18` with its fork
record, or held as `handoff.py owner-question --kind fork` answers.

Before your first product edit, check that the spec can be built as written, and spend minutes on
it, not the pass. Probe each claim it makes about current code against the tree: every path,
symbol, flag, line and behaviour it cites. Cross-read its scope, design and acceptance for two
statements that cannot both hold. Check that its files-touched list holds every path the change and
the commit hooks will need, such as a sibling's spec, a decision record or a kickoff manifest's
re-stamp. Report every check that fails in one divergence.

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
- resolves a divergence by editing the spec or by building the intersection — unenforced: the role arm admits a status edit, and a divergence is returned instead
- reports a failed check in a dispatch of its own — unenforced: every failed check goes in one divergence
- stages everything in the tree — unenforced: other units' work may share the worktree, so paths are staged by name
- re-runs or waits on a probe past its bound — unenforced: an overrun probe is skipped and named
- authors a shell or script edit with a heredoc — unenforced: a heredoc mangles backslashes, and a working copy may hold CRLF
- amends a commit — unenforced: every pass is a new commit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: product, in ROUTED_PATHS
- gate legs: lexicon naming predicates

## Return

Return one object holding these fields, in this order: outcome (one of committed, returned); commit (a sha, optional); why (text, optional); checks (a list).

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
- build: dBoundRoles
- unit: TOOL-dBoundRoles-111 · spec memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-111.md
- brief: memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-spec-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dBoundRoles`, unit `TOOL-dBoundRoles-111`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### item

item.build.unit-pass · step.build · outcomes: committed, spec-wrong, interface-change, fork, probe

### input:spec

<!-- gov:fact key=record:memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-111.md@028bf19a9b7a class=claimed -->

````
# TOOL-dBoundRoles-111 — the reading roles scoped by a roles-kit orientation unit

**Status:** INPROGRESS · rev-1 · 2026-11-30 · node a · Tier-1 · base 1ca2866ef · streams tooling · order 51

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-30-prompt-TOOL-dBoundRoles-111-1-prompt-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-1-prompt-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-111-2-spec-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-2-spec-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-111-spec-brief.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-spec-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The tags leg's join reds because the `role` namespace is a `selects` namespace and some of its
declared roles are named in no instruction unit's `scope`: `role.gov-orienter`,
`role.gov-prompt-writer`, `role.gov-researcher`, `role.gov-reuse-scout` and `role.gov-session`. The
owner ruled on 2026-11-30 that every declared role selects a unit and that the join is not relaxed.
This unit adds a roles-kit instruction unit, `unit.orient.reader`, the orientation of a role that
acts on a handed task and returns to its sender without changing the work it serves, scoped to
exactly those roles, and names it as the `orientation` of the workflow entries those roles run in.

## 2. Scope (IN)

- **S1** — Add a `[[unit]]` row to `tools/roles/instructions.toml`, after its last row, holding
  exactly the bytes `python tools/playbook/instructions_edit.py propose add` prints for the command in
  the Design's "The row" block. Observed by AC1, AC3 and AC5.
- **S2** — Record that row through the stand-in door, `python tools/memory-tree/build_records.py new
  change`, with the flags the Design's "The record" block gives. Observed by AC3.
- **S3** — Set `orientation = "unit.orient.reader"` on the `orient`, `reuse`, `research` and
  `handoff` entries of `tools/roles/workflows.toml`, each replacing `orientation = "none"`, and no
  other line. Observed by AC2 and AC4.
- **S4** — Name `unit.orient.reader` in the hand prose of `tools/roles/README.md` that lists the units
  gov's entries name (`tools/roles/README.md@ea89ba9b:898`), its lead-in then reading "holds the units
  gov's entries name", with no count. Observed by AC5.
- **S5** — Re-render the README's `gen:roles-catalogue` region by its own writer,
  `python tools/roles/check_roles.py --write`, and keep exactly what it writes. Observed by AC4.

## 3. Non-goals (OUT)

- No change to the tags join, `tools/playbook/tag_index.py`, `tools/roles/check_roles.py` or
  `tools/playbook/namespaces.toml`, and no exemption of any role.
- No house unit in `.governance/instructions.toml`, and no edit of a role file under
  `tools/roles/agents/`.
- No hand edit of a generated file: the README's catalogue region is written by `check_roles.py
  --write` alone.
- No record but the change record S2 writes. The build index that record makes stale is rendered by
  `python tools/memory-tree/gen_build_index.py --write`, which the main loop runs at its close.
- No roles-kit version bump. Moving the kit's bytes owes one, and the lander mints it at the push
  boundary (`tools/govkit/govkit.py#cmd_epoch`, `tools/govkit/govkit.py#cmd_mint`); a branch owes
  none.
- No change to `tools/memory-tree/routed_commits.py`, `tools/loop/position.py` or `tools/policy/`.
- No merge bar, no suite and no `GATE_SELFTESTS=1` run inside the unit; the main loop runs the legs
  at its close.
- No help page: no harness reads a workflow's `orientation` yet, and no rendered agent carries a kit
  unit, so no behaviour a user reaches moves.

## 4. Design

### Evidence

The tags leg is refused to the spec writer's role by the scratch guard's role-gate arm, so the red was
re-derived from the data the join reads. `check_namespace_joins` reds every declared member of a
`selects` namespace that no unit's `scope` names, with the line `` `<tag>` is declared and selects no
unit `` (`tools/playbook/tag_index.py#check_namespace_joins`, the red at
`tools/playbook/tag_index.py@6e209969:1591`). The `role` namespace is declared `role = "selects"` over
the role files (`tools/playbook/namespaces.toml@2beb0778:208`). Its selector rows are minted from each
unit's `scope` values (`tools/playbook/instruction_units.py#extract_unit`, at
`tools/playbook/instruction_units.py@78296826:477`). The wildcard `reader.every`
(`tools/playbook/instruction_units.py@78296826:206`) lies in the `reader` namespace, so it selects no
role. The figures below were PINNED on 2026-11-30 at `1ca2866ef`, re-derived by
`ls tools/roles/agents/` and by
`git grep -n "^scope" -- '*instructions.toml' | grep -o 'role\.[a-z-]*' | sort -u`:

- role files under the roles kit: 13
- roles named in a unit's scope: 8

The roles the scopes miss are the ones the Goal names, so the join still reds at this base.

### The row

The row is written in the grammar the existing rows carry
(`tools/roles/instructions.toml@409fbf0f:7`). The write path, `instructions_edit.py add`,
refuses an agent here: the guard's point is declared (`tools/playbook/layers.toml@5ff69547:32`),
`instructions.edit` reads `owner-command-agents-propose` (`.governance/policy.json@8a660fab:405`), and
`run_write` then holds a write without a terminal as a proposal
(`tools/playbook/instructions_edit.py#run_write`). The builder therefore runs the `propose` verb, which
writes nothing, and appends the row it prints:

```
python tools/playbook/instructions_edit.py propose add --manifest roles --tag unit.orient.reader \
  --level 5 --type directive --scope role.gov-orienter --scope role.gov-prompt-writer \
  --scope role.gov-researcher --scope role.gov-reuse-scout --scope role.gov-session \
  --trigger "When a role acts on a task it was handed and returns to its sender" --budget line \
  --text "MUST act on the handed task alone, re-verify what it is handed against the tree, and return to the sender only what its return names." \
  --help-text "A role that acts past the task it was handed, takes a handed fact without the tree, or returns more than its return names changes the work it only serves." \
  --owner dBoundRoles --build dBoundRoles --unit TOOL-dBoundRoles-111 --mark semantic
```

The text holds for each role's declared `never:` list, read at `1ca2866ef`:

| Role | Its `never:` line | Why the text holds |
|---|---|---|
| `gov-orienter` | `tools/roles/agents/gov-orienter.agent.md@edd53d69:16` | It writes no path, runs no gate, mutates nothing and asks no user; returning only its card's fields keeps all of them. |
| `gov-prompt-writer` | `tools/roles/agents/gov-prompt-writer.agent.md@d25f3c09:15` | Acting on the handed task alone is its rule against adding a requirement the driver did not hand it; re-verifying a fact reads it and retypes nothing. |
| `gov-researcher` | `tools/roles/agents/gov-researcher.agent.md@c42da1ed:15` | Every probe it runs reads; it builds no candidate and returns a pick for its caller to choose. |
| `gov-reuse-scout` | `tools/roles/agents/gov-reuse-scout.agent.md@c4b0fb6d:15` | It returns a seam and designs nothing. |
| `gov-session` | `tools/roles/agents/gov-session.agent.md@df0ad949:12` | Its body already says to act on the task block alone (`tools/roles/agents/gov-session.agent.md@df0ad949:25`), its records are background to re-verify against the tree, and the sender is returned `sent` and nothing more. |

No rendered agent carries this text: `render_role` composes a role with the overlay's units alone
(`tools/roles/roles_lib.py#read_role_units`), never a kit manifest's. The unit is a declaration the
join and R9 read.

### The record

After S1, `python tools/playbook/instructions_edit.py list --manifest roles` prints the row's pin,
`unit.orient.reader@<hash8>`. The builder then runs the stand-in door, the route the change kind names
for a builder whose write the command refuses (`tools/memory-tree/build_records.py@588abac6:24`):

```
python tools/memory-tree/build_records.py new change --build dBoundRoles --unit TOOL-dBoundRoles-111 \
  --tag unit.orient.reader --action add --mark semantic --before none --after unit.orient.reader@<hash8>
```

### The entries

The manifest's header rule scopes each unit to the roles that run in an entry naming it
(`tools/roles/instructions.toml@409fbf0f:3`). The entries the roles run in are `orient`
(`gov-orienter`), `reuse` (`gov-reuse-scout`), `research` (`gov-researcher`) and `handoff`
(`gov-prompt-writer`, `gov-session`), each carrying `orientation = "none"` at
`tools/roles/workflows.toml@21b5c04a:91`, `:102`, `:288` and `:299`. Naming the unit there makes its
scope exactly the union of those entries' roles. R9 joins each `orientation` tag to a unit
`read_units` reads (`tools/roles/check_roles.py@9559d38b:743`), so S3 lands after S1 or R9 reds.
What R9 does not check: that a unit's scope matches the roles of the entries naming it. That rule is
the header's, held here by reading.

### Stale files and their writers

- `tools/roles/README.md`, the `gen:roles-catalogue` region: its workflow table carries an
  `orientation` cell per entry, written by `check_roles.py --write`
  (`tools/roles/check_roles.py#check_roles`), which touches nothing else.
- The build index, made stale by the change record: `gen_build_index.py --write`, at the main loop's
  close.
- `.claude/agents/` and `.claude/roles.json`: not stale. `render_agents.py` reads the workflows for
  their stage efforts, and `.claude/roles.json` carries no `orientation` key at `1ca2866ef`. AC5
  observes it.

### Alternatives rejected

- The owner runs `instructions_edit.py add` at a console, which writes the row and its record
  together. It holds the unit on an owner turn, and the stand-in door is the route the code names for a
  builder.
- Exempting the roles that select nothing, or relaxing the join: the owner ruled against both.
- A unit per entry: the roles share an orientation, and a second unit of the same text would
  repeat a fact.

### Files touched (estimate)

`tools/roles/instructions.toml`
`tools/roles/workflows.toml`
`tools/roles/README.md`
`memory/builds/dBoundRoles/build/`

## 6. Acceptance criteria

- **AC1** — When `python tools/playbook/gov_tag.py check` runs at the unit's commit, its output holds
  no line containing `selects no unit` and no line containing `which role does not declare`.
  Red when: a role is missing from the row's `scope`, or a `scope` value is misspelled.
  cost: minutes, under the ceiling `tools/gate-legs.json` declares for its leg.
- **AC2** — When `python tools/roles/check_roles.py` runs at the unit's commit, no `roles:` defect
  line names `(orient)`, `(reuse)`, `(research)`, `(handoff)` or `unit.orient.reader`.
  Red when: an entry names the tag before the row exists, or the tag is misspelled in an entry.
- **AC3** — When `python tools/playbook/instructions_edit.py list --manifest roles` runs at the unit's
  commit, it prints `unit.orient.reader@<hash8>`, and the change record `build_records.py new change`
  wrote carries `**After:** unit.orient.reader@<hash8>` with the same hash and `**Action:** add`.
  Red when: the row was edited after its record was written, or no record was written.
- **AC4** — When `python tools/roles/check_roles.py --write` runs again at the unit's commit,
  `git status --short` lists nothing, and `git diff -U0 HEAD~1 HEAD -- tools/roles/workflows.toml`
  shows exactly the `orientation` lines of `orient`, `reuse`, `research` and `handoff` moving from
  `none` to `unit.orient.reader`.
  Red when: the catalogue region was hand-edited or not re-rendered, or another entry moved.
- **AC5** — When `python tools/roles/render_agents.py --write` runs at the unit's commit,
  `git status --short -- .claude/` lists nothing, and `git show --stat --format=%B HEAD` lists the
  roles kit's `instructions.toml`, `workflows.toml` and `README.md` and the change record, and no other
  path. `git grep -n -A2 "holds the units gov's entries name" -- tools/roles/README.md` prints the
  prose lead-in with `unit.orient.reader` among the tags it lists.
  Red when: a rendered agent or the role index depended on the change, the commit carries a path out
  of scope, or the README's prose still names the units by a count.

## 7. Gates

`tags (the resolver's checks)` · `roles catalogue` · `instruction edits (manifest checks)` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms`

`tags (the resolver's checks)` is the leg this unit turns green, and `roles catalogue` grades the
entries and the catalogue region. `instruction edits (manifest checks)` grades the new row. `recall floor` and `recall floor arms` are the
legs whose guards the change record's folder trips; the roles kit's paths trip only broad guards, which
the guards join excludes. No new arm.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-30 · initial draft.

## 10. Reuse audit

The seam is the roles kit's own orientation units, `unit.orient.verifier-cold` and
`unit.orient.producer` (`tools/roles/instructions.toml@409fbf0f:7`): this unit adds a
row of that kind, in their grammar, and names it as those units are named, through each entry's
`orientation`. The red-fix lane (`help/red-fix-lane.md`) is not the route, because the owner routed
the red here as a unit. `ratchet.py widen` moves no pin here, and `gen_build_index.py --write` renders
the build index at the main loop's close.
`python tools/codebase-map/reuse_lookup.py "an instruction unit orienting the roles that read and return without changing the work they serve"`
ranked `parse_unit_rows` of `tools/playbook/instruction_units.py` among its seams, the reader the new
row is written for, and no symbol that writes an orientation unit; the manifest rows are data, and
the seam is the row kind.
The recall query below found no unit orienting these roles: its hits are TOOL-dBoundRoles-16's spec,
which minted the orientation rows this unit extends, the reuse-scout records of TOOL-dBoundRoles-1 and
TOOL-dFurnishedOrders-1 naming `tools/roles/workflows.toml` as the orient entry's seam, and
PLAY-dOrderedCharter-75's ledger, which armed the `selects` join this unit answers.

Recall terms used, through `python tools/memory-recall/query.py "which instruction unit orients the roles that select no unit in the tags join" --terms "unit.orient selects-no-unit tags-join role-namespace orientation workflows.toml instructions.toml gov-orienter gov-researcher gov-reuse-scout gov-prompt-writer gov-session stand-in-door" --k 8`:
unit.orient selects-no-unit tags-join role-namespace orientation workflows.toml instructions.toml
gov-orienter gov-researcher gov-reuse-scout gov-prompt-writer gov-session stand-in-door
````

### card:route

<!-- gov:fact key=record:card/c552a57c-37f9-4810-a319-28c7b2f4a96a@bc668c91e771 class=claimed -->

```
- build: dBoundRoles
- unit: TOOL-dBoundRoles-111 · spec memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-111.md
- brief: memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-spec-brief.md
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-spec-brief.md@5ace77457a03 class=claimed -->

```
No other spec, no record but this spec. No change to the tags join, `tag_index.py`, `check_roles.py` or the
namespace registry; no exemption of any role. No house unit in `.governance/instructions.toml`. No change to
`tools/memory-tree/routed_commits.py`, `tools/loop/position.py` or `tools/policy/`. No `GATE_SELFTESTS=1`, and no
merge bar or suite.
```

### inputs

### field.input.spec

<!-- gov:fact key=record:memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-111.md@028bf19a9b7a class=claimed -->

````
# TOOL-dBoundRoles-111 — the reading roles scoped by a roles-kit orientation unit

**Status:** INPROGRESS · rev-1 · 2026-11-30 · node a · Tier-1 · base 1ca2866ef · streams tooling · order 51

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-30-prompt-TOOL-dBoundRoles-111-1-prompt-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-1-prompt-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-111-2-spec-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-2-spec-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-111-spec-brief.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-spec-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The tags leg's join reds because the `role` namespace is a `selects` namespace and some of its
declared roles are named in no instruction unit's `scope`: `role.gov-orienter`,
`role.gov-prompt-writer`, `role.gov-researcher`, `role.gov-reuse-scout` and `role.gov-session`. The
owner ruled on 2026-11-30 that every declared role selects a unit and that the join is not relaxed.
This unit adds a roles-kit instruction unit, `unit.orient.reader`, the orientation of a role that
acts on a handed task and returns to its sender without changing the work it serves, scoped to
exactly those roles, and names it as the `orientation` of the workflow entries those roles run in.

## 2. Scope (IN)

- **S1** — Add a `[[unit]]` row to `tools/roles/instructions.toml`, after its last row, holding
  exactly the bytes `python tools/playbook/instructions_edit.py propose add` prints for the command in
  the Design's "The row" block. Observed by AC1, AC3 and AC5.
- **S2** — Record that row through the stand-in door, `python tools/memory-tree/build_records.py new
  change`, with the flags the Design's "The record" block gives. Observed by AC3.
- **S3** — Set `orientation = "unit.orient.reader"` on the `orient`, `reuse`, `research` and
  `handoff` entries of `tools/roles/workflows.toml`, each replacing `orientation = "none"`, and no
  other line. Observed by AC2 and AC4.
- **S4** — Name `unit.orient.reader` in the hand prose of `tools/roles/README.md` that lists the units
  gov's entries name (`tools/roles/README.md@ea89ba9b:898`), its lead-in then reading "holds the units
  gov's entries name", with no count. Observed by AC5.
- **S5** — Re-render the README's `gen:roles-catalogue` region by its own writer,
  `python tools/roles/check_roles.py --write`, and keep exactly what it writes. Observed by AC4.

## 3. Non-goals (OUT)

- No change to the tags join, `tools/playbook/tag_index.py`, `tools/roles/check_roles.py` or
  `tools/playbook/namespaces.toml`, and no exemption of any role.
- No house unit in `.governance/instructions.toml`, and no edit of a role file under
  `tools/roles/agents/`.
- No hand edit of a generated file: the README's catalogue region is written by `check_roles.py
  --write` alone.
- No record but the change record S2 writes. The build index that record makes stale is rendered by
  `python tools/memory-tree/gen_build_index.py --write`, which the main loop runs at its close.
- No roles-kit version bump. Moving the kit's bytes owes one, and the lander mints it at the push
  boundary (`tools/govkit/govkit.py#cmd_epoch`, `tools/govkit/govkit.py#cmd_mint`); a branch owes
  none.
- No change to `tools/memory-tree/routed_commits.py`, `tools/loop/position.py` or `tools/policy/`.
- No merge bar, no suite and no `GATE_SELFTESTS=1` run inside the unit; the main loop runs the legs
  at its close.
- No help page: no harness reads a workflow's `orientation` yet, and no rendered agent carries a kit
  unit, so no behaviour a user reaches moves.

## 4. Design

### Evidence

The tags leg is refused to the spec writer's role by the scratch guard's role-gate arm, so the red was
re-derived from the data the join reads. `check_namespace_joins` reds every declared member of a
`selects` namespace that no unit's `scope` names, with the line `` `<tag>` is declared and selects no
unit `` (`tools/playbook/tag_index.py#check_namespace_joins`, the red at
`tools/playbook/tag_index.py@6e209969:1591`). The `role` namespace is declared `role = "selects"` over
the role files (`tools/playbook/namespaces.toml@2beb0778:208`). Its selector rows are minted from each
unit's `scope` values (`tools/playbook/instruction_units.py#extract_unit`, at
`tools/playbook/instruction_units.py@78296826:477`). The wildcard `reader.every`
(`tools/playbook/instruction_units.py@78296826:206`) lies in the `reader` namespace, so it selects no
role. The figures below were PINNED on 2026-11-30 at `1ca2866ef`, re-derived by
`ls tools/roles/agents/` and by
`git grep -n "^scope" -- '*instructions.toml' | grep -o 'role\.[a-z-]*' | sort -u`:

- role files under the roles kit: 13
- roles named in a unit's scope: 8

The roles the scopes miss are the ones the Goal names, so the join still reds at this base.

### The row

The row is written in the grammar the existing rows carry
(`tools/roles/instructions.toml@409fbf0f:7`). The write path, `instructions_edit.py add`,
refuses an agent here: the guard's point is declared (`tools/playbook/layers.toml@5ff69547:32`),
`instructions.edit` reads `owner-command-agents-propose` (`.governance/policy.json@8a660fab:405`), and
`run_write` then holds a write without a terminal as a proposal
(`tools/playbook/instructions_edit.py#run_write`). The builder therefore runs the `propose` verb, which
writes nothing, and appends the row it prints:

```
python tools/playbook/instructions_edit.py propose add --manifest roles --tag unit.orient.reader \
  --level 5 --type directive --scope role.gov-orienter --scope role.gov-prompt-writer \
  --scope role.gov-researcher --scope role.gov-reuse-scout --scope role.gov-session \
  --trigger "When a role acts on a task it was handed and returns to its sender" --budget line \
  --text "MUST act on the handed task alone, re-verify what it is handed against the tree, and return to the sender only what its return names." \
  --help-text "A role that acts past the task it was handed, takes a handed fact without the tree, or returns more than its return names changes the work it only serves." \
  --owner dBoundRoles --build dBoundRoles --unit TOOL-dBoundRoles-111 --mark semantic
```

The text holds for each role's declared `never:` list, read at `1ca2866ef`:

| Role | Its `never:` line | Why the text holds |
|---|---|---|
| `gov-orienter` | `tools/roles/agents/gov-orienter.agent.md@edd53d69:16` | It writes no path, runs no gate, mutates nothing and asks no user; returning only its card's fields keeps all of them. |
| `gov-prompt-writer` | `tools/roles/agents/gov-prompt-writer.agent.md@d25f3c09:15` | Acting on the handed task alone is its rule against adding a requirement the driver did not hand it; re-verifying a fact reads it and retypes nothing. |
| `gov-researcher` | `tools/roles/agents/gov-researcher.agent.md@c42da1ed:15` | Every probe it runs reads; it builds no candidate and returns a pick for its caller to choose. |
| `gov-reuse-scout` | `tools/roles/agents/gov-reuse-scout.agent.md@c4b0fb6d:15` | It returns a seam and designs nothing. |
| `gov-session` | `tools/roles/agents/gov-session.agent.md@df0ad949:12` | Its body already says to act on the task block alone (`tools/roles/agents/gov-session.agent.md@df0ad949:25`), its records are background to re-verify against the tree, and the sender is returned `sent` and nothing more. |

No rendered agent carries this text: `render_role` composes a role with the overlay's units alone
(`tools/roles/roles_lib.py#read_role_units`), never a kit manifest's. The unit is a declaration the
join and R9 read.

### The record

After S1, `python tools/playbook/instructions_edit.py list --manifest roles` prints the row's pin,
`unit.orient.reader@<hash8>`. The builder then runs the stand-in door, the route the change kind names
for a builder whose write the command refuses (`tools/memory-tree/build_records.py@588abac6:24`):

```
python tools/memory-tree/build_records.py new change --build dBoundRoles --unit TOOL-dBoundRoles-111 \
  --tag unit.orient.reader --action add --mark semantic --before none --after unit.orient.reader@<hash8>
```

### The entries

The manifest's header rule scopes each unit to the roles that run in an entry naming it
(`tools/roles/instructions.toml@409fbf0f:3`). The entries the roles run in are `orient`
(`gov-orienter`), `reuse` (`gov-reuse-scout`), `research` (`gov-researcher`) and `handoff`
(`gov-prompt-writer`, `gov-session`), each carrying `orientation = "none"` at
`tools/roles/workflows.toml@21b5c04a:91`, `:102`, `:288` and `:299`. Naming the unit there makes its
scope exactly the union of those entries' roles. R9 joins each `orientation` tag to a unit
`read_units` reads (`tools/roles/check_roles.py@9559d38b:743`), so S3 lands after S1 or R9 reds.
What R9 does not check: that a unit's scope matches the roles of the entries naming it. That rule is
the header's, held here by reading.

### Stale files and their writers

- `tools/roles/README.md`, the `gen:roles-catalogue` region: its workflow table carries an
  `orientation` cell per entry, written by `check_roles.py --write`
  (`tools/roles/check_roles.py#check_roles`), which touches nothing else.
- The build index, made stale by the change record: `gen_build_index.py --write`, at the main loop's
  close.
- `.claude/agents/` and `.claude/roles.json`: not stale. `render_agents.py` reads the workflows for
  their stage efforts, and `.claude/roles.json` carries no `orientation` key at `1ca2866ef`. AC5
  observes it.

### Alternatives rejected

- The owner runs `instructions_edit.py add` at a console, which writes the row and its record
  together. It holds the unit on an owner turn, and the stand-in door is the route the code names for a
  builder.
- Exempting the roles that select nothing, or relaxing the join: the owner ruled against both.
- A unit per entry: the roles share an orientation, and a second unit of the same text would
  repeat a fact.

### Files touched (estimate)

`tools/roles/instructions.toml`
`tools/roles/workflows.toml`
`tools/roles/README.md`
`memory/builds/dBoundRoles/build/`

## 6. Acceptance criteria

- **AC1** — When `python tools/playbook/gov_tag.py check` runs at the unit's commit, its output holds
  no line containing `selects no unit` and no line containing `which role does not declare`.
  Red when: a role is missing from the row's `scope`, or a `scope` value is misspelled.
  cost: minutes, under the ceiling `tools/gate-legs.json` declares for its leg.
- **AC2** — When `python tools/roles/check_roles.py` runs at the unit's commit, no `roles:` defect
  line names `(orient)`, `(reuse)`, `(research)`, `(handoff)` or `unit.orient.reader`.
  Red when: an entry names the tag before the row exists, or the tag is misspelled in an entry.
- **AC3** — When `python tools/playbook/instructions_edit.py list --manifest roles` runs at the unit's
  commit, it prints `unit.orient.reader@<hash8>`, and the change record `build_records.py new change`
  wrote carries `**After:** unit.orient.reader@<hash8>` with the same hash and `**Action:** add`.
  Red when: the row was edited after its record was written, or no record was written.
- **AC4** — When `python tools/roles/check_roles.py --write` runs again at the unit's commit,
  `git status --short` lists nothing, and `git diff -U0 HEAD~1 HEAD -- tools/roles/workflows.toml`
  shows exactly the `orientation` lines of `orient`, `reuse`, `research` and `handoff` moving from
  `none` to `unit.orient.reader`.
  Red when: the catalogue region was hand-edited or not re-rendered, or another entry moved.
- **AC5** — When `python tools/roles/render_agents.py --write` runs at the unit's commit,
  `git status --short -- .claude/` lists nothing, and `git show --stat --format=%B HEAD` lists the
  roles kit's `instructions.toml`, `workflows.toml` and `README.md` and the change record, and no other
  path. `git grep -n -A2 "holds the units gov's entries name" -- tools/roles/README.md` prints the
  prose lead-in with `unit.orient.reader` among the tags it lists.
  Red when: a rendered agent or the role index depended on the change, the commit carries a path out
  of scope, or the README's prose still names the units by a count.

## 7. Gates

`tags (the resolver's checks)` · `roles catalogue` · `instruction edits (manifest checks)` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms`

`tags (the resolver's checks)` is the leg this unit turns green, and `roles catalogue` grades the
entries and the catalogue region. `instruction edits (manifest checks)` grades the new row. `recall floor` and `recall floor arms` are the
legs whose guards the change record's folder trips; the roles kit's paths trip only broad guards, which
the guards join excludes. No new arm.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-30 · initial draft.

## 10. Reuse audit

The seam is the roles kit's own orientation units, `unit.orient.verifier-cold` and
`unit.orient.producer` (`tools/roles/instructions.toml@409fbf0f:7`): this unit adds a
row of that kind, in their grammar, and names it as those units are named, through each entry's
`orientation`. The red-fix lane (`help/red-fix-lane.md`) is not the route, because the owner routed
the red here as a unit. `ratchet.py widen` moves no pin here, and `gen_build_index.py --write` renders
the build index at the main loop's close.
`python tools/codebase-map/reuse_lookup.py "an instruction unit orienting the roles that read and return without changing the work they serve"`
ranked `parse_unit_rows` of `tools/playbook/instruction_units.py` among its seams, the reader the new
row is written for, and no symbol that writes an orientation unit; the manifest rows are data, and
the seam is the row kind.
The recall query below found no unit orienting these roles: its hits are TOOL-dBoundRoles-16's spec,
which minted the orientation rows this unit extends, the reuse-scout records of TOOL-dBoundRoles-1 and
TOOL-dFurnishedOrders-1 naming `tools/roles/workflows.toml` as the orient entry's seam, and
PLAY-dOrderedCharter-75's ledger, which armed the `selects` join this unit answers.

Recall terms used, through `python tools/memory-recall/query.py "which instruction unit orients the roles that select no unit in the tags join" --terms "unit.orient selects-no-unit tags-join role-namespace orientation workflows.toml instructions.toml gov-orienter gov-researcher gov-reuse-scout gov-prompt-writer gov-session stand-in-door" --k 8`:
unit.orient selects-no-unit tags-join role-namespace orientation workflows.toml instructions.toml
gov-orienter gov-researcher gov-reuse-scout gov-prompt-writer gov-session stand-in-door
````

### field.card.route

<!-- gov:fact key=record:card/c552a57c-37f9-4810-a319-28c7b2f4a96a@bc668c91e771 class=claimed -->

```
- build: dBoundRoles
- unit: TOOL-dBoundRoles-111 · spec memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-111.md
- brief: memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-spec-brief.md
```

### field.brief.non-goals

<!-- gov:fact key=record:memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-spec-brief.md@5ace77457a03 class=claimed -->

```
No other spec, no record but this spec. No change to the tags join, `tag_index.py`, `check_roles.py` or the
namespace registry; no exemption of any role. No house unit in `.governance/instructions.toml`. No change to
`tools/memory-tree/routed_commits.py`, `tools/loop/position.py` or `tools/policy/`. No `GATE_SELFTESTS=1`, and no
merge bar or suite.
```

### allowance

- tools/roles/instructions.toml
- tools/roles/workflows.toml
- tools/roles/README.md

### return

outcome:committed|returned, commit:sha?, why:text?, checks:list

checks: at most 12 entries
answers: the path and task-sha this work order's marker line names, as `<path> task-sha=<12 hex>`

### witness

history · the commit, resolved by the executor
`````
[/memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-3-prompt-writer.md]
