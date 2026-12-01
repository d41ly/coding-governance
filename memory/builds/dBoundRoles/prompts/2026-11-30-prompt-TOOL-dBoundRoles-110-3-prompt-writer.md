**Serves:** log TOOL-dBoundRoles-110
**Caused-by:** TOOL-dBoundRoles-110

# gov-prompt-writer handoff — TOOL-dBoundRoles-110

<!-- gov:handoff role=gov-prompt-writer build=dBoundRoles unit=TOOL-dBoundRoles-110 item=- path=memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-3-prompt-writer.md role-sha=05124eca6a8e task-sha=5761cdf9a8c2 -->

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
- unit: TOOL-dBoundRoles-110 · spec memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-110.md
- brief: memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-spec-brief.md
[/.claude/orientation-card.md]
[memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-3-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dBoundRoles`, unit `TOOL-dBoundRoles-110`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:0eb7dba5d91f class=claimed -->

Frame the builder's task for TOOL-dBoundRoles-110 from its spec: run the two writers the spec names, keep exactly what they write, and commit once with no Red-fix trailer.

### input:work-order

<!-- gov:fact key=cmd:1cfd166137ad:2dbf16b03a50 class=witnessed -->

````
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
- unit: TOOL-dBoundRoles-110 · spec memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-110.md
- brief: memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-spec-brief.md
[/.claude/orientation-card.md]

This handoff is for build `dBoundRoles`, unit `TOOL-dBoundRoles-110`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### item

item.build.unit-pass · step.build · outcomes: committed, spec-wrong, interface-change, fork, probe

### input:spec

<!-- gov:fact key=record:memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-110.md@7f6e2d06461a class=claimed -->

```
# TOOL-dBoundRoles-110 — the record-kinds region of the HYGIENE template re-rendered by its own writer

**Status:** INPROGRESS · rev-1 · 2026-11-30 · node a · Tier-1 · base de38d6718 · streams tooling · order 50

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-30-prompt-TOOL-dBoundRoles-110-1-prompt-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-1-prompt-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-110-2-spec-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-2-spec-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-110-spec-brief.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-spec-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The `record-kinds` leg reds at `6f91da16a` because the `gen:record-kinds` region of
`tools/memory-tree/HYGIENE.template.md` is no longer what `record_kinds.py --write` writes. The
registry gained the `return-check` row at `9b1f1a115`, and TOOL-dBoundRoles-1 and TOOL-dBoundRoles-9
changed the roles and loop items the region's `Read by` and `Written by` cells are derived from. This
unit runs the region's own writer, keeps exactly what it writes, and carries the region into
`memory/HYGIENE.md` by that file's own render, so the leg reads green. The owner chose a Tier-1 unit
over an L1 override on 2026-11-30, because the rewrite is over the red-fix lane's line bound.

## 2. Scope (IN)

- **S1** — Run `python tools/memory-tree/record_kinds.py --write` from the repo root and keep exactly
  what it writes. It writes `tools/memory-tree/HYGIENE.template.md` alone: `write_kind_region` reads
  the registry, splices `render_kind_region`'s output over the marker span and writes that one path
  (`tools/memory-tree/record_kinds.py#write_kind_region`). Observed by AC1, AC2 and AC3.
- **S2** — `memory/HYGIENE.md` carries the same region, byte-identical to the template's at
  `de38d6718`, and is rendered from the template by `adopt-memory-tree.sh --render`
  (`tools/memory-tree/README.md@1da5c218:328` names that render as the region's carrier). Run
  `bash tools/memory-tree/adopt-memory-tree.sh --render` after S1 and keep exactly what it writes;
  its `render_all` replaces a destination only where the render differs
  (`tools/memory-tree/adopt-memory-tree.sh@a125ead8:657`), so it re-renders `memory/HYGIENE.md` alone.
  Observed by AC4 and AC5.
- **S3** — Land S1 and S2 as one commit with no `Red-fix:` trailer, its message naming
  TOOL-dBoundRoles-110 and citing TOOL-dBoundRoles-1 and TOOL-dBoundRoles-9 as the cause. Observed by
  AC5.

## 3. Non-goals (OUT)

- No hand edit of either generated region, and no line of either file outside the region.
- No change to `tools/memory-tree/record-kinds.toml`, `tools/memory-tree/record_kinds.py`, the roles
  kit, the loop items or any other reader the region's cells are derived from.
- No memory-tree version bump. Moving the template's bytes owes one, and the lander mints it at the
  push boundary (`tools/govkit/govkit.py#cmd_epoch`, `tools/govkit/govkit.py#cmd_mint`); a branch owes
  none.
- No change to `tools/memory-tree/routed_commits.py`, `tools/loop/position.py`, `tools/policy/` or
  anything on `origin/main`.
- No record but this spec, no index regeneration, no other spec.
- No merge bar, no suite and no `GATE_SELFTESTS=1` run inside the unit; the main loop runs the legs
  at its close.
- No help page: the unit changes no behaviour a user reaches, only a generated table.

## 4. Design

### Evidence

The leg itself is refused to the spec writer's role, so the red was re-derived from the data the
writer reads. `render_kind_region` writes the region's third line as the row count, then `kinds`,
then the pending-purpose count (`tools/memory-tree/record_kinds.py#render_kind_region`), and
`--check` compares the region line by line with that render and names the first line that differs
(`tools/memory-tree/record_kinds.py@ce07553f:1446`). At `de38d6718` the third line of the region
(`tools/memory-tree/HYGIENE.template.md@bcfe9c68:849`) reads `58 kinds · 29 purposes pending`. A
`tomllib` read of the registry (`tools/memory-tree/record-kinds.toml@a1cc7710`) gives the figures
below, PINNED on 2026-11-30 at `de38d6718`:

- registry rows: 59
- rows with a pending purpose: 29

The row the region lacks is `return-check` (`tools/memory-tree/record-kinds.toml@a1cc7710:886`).
The region therefore differs at its third line, the line the quoted red names, and the leg still
reds at this base. The region spans `tools/memory-tree/HYGIENE.template.md@bcfe9c68:847` through
`:912`, and `memory/HYGIENE.md@0fc25966` carries it at the same lines, byte for byte.

### Mechanism

The builder runs S1, then S2, then inspects `git status --short`. The `--write` run prints an
`unarmed` line where a join does not resolve, and the region would then carry `unarmed` cells that
`--check` reds; the builder stops and reports instead of committing such a region. The adopter's
render reads the `gov:kit memory-tree@` marker on `memory/HYGIENE.md` first
(`tools/memory-tree/adopt-memory-tree.sh@a125ead8:126`), which the file carries at its first line,
and refuses before any write if a template of its set is missing
(`tools/memory-tree/adopt-memory-tree.sh#render_all`). Its three sibling docs are in parity at the
base, so `cmp` keeps them unwritten. Should the render rewrite any other path, the builder stops and
reports rather than committing it.

### Alternatives rejected

- `kit-dogfood-parity.test.sh --render` writes the same four destinations. It is the parity suite's
  own script, and it rewrites every destination whether or not it differs, so the adopter's narrow
  verb is the render this unit uses.
- A one-commit L1 override with an override record: the owner chose this unit instead.

### Files touched (estimate)

`tools/memory-tree/HYGIENE.template.md`
`memory/HYGIENE.md`

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/record_kinds.py --check` runs at the unit's commit, it
  exits 0 and prints no `region gen:record-kinds` red.
  Red when: the region was hand-edited, written from a registry or role read other than the commit's,
  or carries `unarmed` cells.
- **AC2** — When `python tools/memory-tree/record_kinds.py --write` runs again at the unit's commit,
  it prints `record-kinds: region current` and no `unarmed` line, and `git status --short` lists
  nothing it wrote.
  Red when: the committed region is not byte for byte what the writer writes.
- **AC3** — When `git diff -U0 HEAD~1 HEAD -- tools/memory-tree/HYGIENE.template.md` is read at the
  unit's commit, every hunk lies between the `<!-- gen:record-kinds -->` and
  `<!-- /gen:record-kinds -->` markers.
  Red when: a line of the template outside the region changed.
- **AC4** — When `bash tools/memory-tree/adopt-memory-tree.sh --render` runs again at the unit's
  commit, it prints no `re-rendered` line, and every hunk of
  `git diff -U0 HEAD~1 HEAD -- memory/HYGIENE.md` lies between the region's markers.
  Red when: `memory/HYGIENE.md` was not re-rendered, or was edited outside the region.
- **AC5** — When `git show --stat --format=%B HEAD` is read at the unit's commit, it lists
  `tools/memory-tree/HYGIENE.template.md` and `memory/HYGIENE.md` and no other path, and its message
  names TOOL-dBoundRoles-110 and carries no `Red-fix:` line.
  Red when: the render moved a sibling doc, the registry or a reader moved, or the commit is filed as
  a red fix.

## 7. Gates

`record-kinds` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms`

`record-kinds` is the leg this unit turns green. `kit/dogfood doc parity`, `recall floor` and
`recall floor arms` are the legs whose guards `memory/HYGIENE.md` trips; the template path trips
only broad guards, which the guards join excludes. No new arm.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-30 · initial draft.

## 10. Reuse audit

The seam is the region's own writer, `tools/memory-tree/record_kinds.py#write_kind_region`, with the
adopter's `tools/memory-tree/adopt-memory-tree.sh#render_all` carrying the template into
`memory/HYGIENE.md`; the unit extends neither and runs both. The red-fix lane
(`help/red-fix-lane.md`) is not the seam, because the rewrite is over its line bound and the owner
routed it here. `ratchet.py widen` and `gen_build_index.py --write` move no pin and no index here.
`python tools/codebase-map/reuse_lookup.py "re-render the gen:record-kinds region of the HYGIENE template"`
ranked `read_record_kinds` and `RecordKindsError` of `tools/memory-tree/record_kinds.py` among its
seams, the writer's own module, and no other module writes this region. The recall query below
found the same route already run: TOOL-dTotalRecall-1's acceptance ledger
(`memory/builds/dTotalRecall/build/2026-11-22-build-TOOL-dTotalRecall-1-2-acceptance-ledger.md`)
records `record_kinds.py --write` rendering the template's region and `adopt-memory-tree.sh --render`
re-rendering `memory/HYGIENE.md`, and TOOL-aIndexedAnchor-4 carries the same pair as its S2.

Recall terms used, through `python tools/memory-recall/query.py "how is the stale gen:record-kinds region of the HYGIENE template re-rendered and carried into memory/HYGIENE.md" --terms "record-kinds region HYGIENE.template --write re-render stale return-check purposes-pending dogfood parity adopt-memory-tree --render" --k 8`:
record-kinds region HYGIENE.template --write re-render stale return-check purposes-pending dogfood
parity adopt-memory-tree --render
```

### card:route

<!-- gov:fact key=record:card/c552a57c-37f9-4810-a319-28c7b2f4a96a@62b9ed7ba38a class=claimed -->

```
- build: dBoundRoles
- unit: TOOL-dBoundRoles-110 · spec memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-110.md
- brief: memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-spec-brief.md
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-spec-brief.md@2bd1adfc4be9 class=claimed -->

```
No other spec, no product code beyond the writer's own output, no record but this spec. No change to
`tools/memory-tree/routed_commits.py`, `tools/loop/position.py`, `tools/policy/` or anything on `origin/main`. No
`GATE_SELFTESTS=1`, and no merge bar or suite.
```

### inputs

### field.input.spec

<!-- gov:fact key=record:memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-110.md@7f6e2d06461a class=claimed -->

```
# TOOL-dBoundRoles-110 — the record-kinds region of the HYGIENE template re-rendered by its own writer

**Status:** INPROGRESS · rev-1 · 2026-11-30 · node a · Tier-1 · base de38d6718 · streams tooling · order 50

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-30-prompt-TOOL-dBoundRoles-110-1-prompt-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-1-prompt-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-110-2-spec-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-2-spec-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-110-spec-brief.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-spec-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The `record-kinds` leg reds at `6f91da16a` because the `gen:record-kinds` region of
`tools/memory-tree/HYGIENE.template.md` is no longer what `record_kinds.py --write` writes. The
registry gained the `return-check` row at `9b1f1a115`, and TOOL-dBoundRoles-1 and TOOL-dBoundRoles-9
changed the roles and loop items the region's `Read by` and `Written by` cells are derived from. This
unit runs the region's own writer, keeps exactly what it writes, and carries the region into
`memory/HYGIENE.md` by that file's own render, so the leg reads green. The owner chose a Tier-1 unit
over an L1 override on 2026-11-30, because the rewrite is over the red-fix lane's line bound.

## 2. Scope (IN)

- **S1** — Run `python tools/memory-tree/record_kinds.py --write` from the repo root and keep exactly
  what it writes. It writes `tools/memory-tree/HYGIENE.template.md` alone: `write_kind_region` reads
  the registry, splices `render_kind_region`'s output over the marker span and writes that one path
  (`tools/memory-tree/record_kinds.py#write_kind_region`). Observed by AC1, AC2 and AC3.
- **S2** — `memory/HYGIENE.md` carries the same region, byte-identical to the template's at
  `de38d6718`, and is rendered from the template by `adopt-memory-tree.sh --render`
  (`tools/memory-tree/README.md@1da5c218:328` names that render as the region's carrier). Run
  `bash tools/memory-tree/adopt-memory-tree.sh --render` after S1 and keep exactly what it writes;
  its `render_all` replaces a destination only where the render differs
  (`tools/memory-tree/adopt-memory-tree.sh@a125ead8:657`), so it re-renders `memory/HYGIENE.md` alone.
  Observed by AC4 and AC5.
- **S3** — Land S1 and S2 as one commit with no `Red-fix:` trailer, its message naming
  TOOL-dBoundRoles-110 and citing TOOL-dBoundRoles-1 and TOOL-dBoundRoles-9 as the cause. Observed by
  AC5.

## 3. Non-goals (OUT)

- No hand edit of either generated region, and no line of either file outside the region.
- No change to `tools/memory-tree/record-kinds.toml`, `tools/memory-tree/record_kinds.py`, the roles
  kit, the loop items or any other reader the region's cells are derived from.
- No memory-tree version bump. Moving the template's bytes owes one, and the lander mints it at the
  push boundary (`tools/govkit/govkit.py#cmd_epoch`, `tools/govkit/govkit.py#cmd_mint`); a branch owes
  none.
- No change to `tools/memory-tree/routed_commits.py`, `tools/loop/position.py`, `tools/policy/` or
  anything on `origin/main`.
- No record but this spec, no index regeneration, no other spec.
- No merge bar, no suite and no `GATE_SELFTESTS=1` run inside the unit; the main loop runs the legs
  at its close.
- No help page: the unit changes no behaviour a user reaches, only a generated table.

## 4. Design

### Evidence

The leg itself is refused to the spec writer's role, so the red was re-derived from the data the
writer reads. `render_kind_region` writes the region's third line as the row count, then `kinds`,
then the pending-purpose count (`tools/memory-tree/record_kinds.py#render_kind_region`), and
`--check` compares the region line by line with that render and names the first line that differs
(`tools/memory-tree/record_kinds.py@ce07553f:1446`). At `de38d6718` the third line of the region
(`tools/memory-tree/HYGIENE.template.md@bcfe9c68:849`) reads `58 kinds · 29 purposes pending`. A
`tomllib` read of the registry (`tools/memory-tree/record-kinds.toml@a1cc7710`) gives the figures
below, PINNED on 2026-11-30 at `de38d6718`:

- registry rows: 59
- rows with a pending purpose: 29

The row the region lacks is `return-check` (`tools/memory-tree/record-kinds.toml@a1cc7710:886`).
The region therefore differs at its third line, the line the quoted red names, and the leg still
reds at this base. The region spans `tools/memory-tree/HYGIENE.template.md@bcfe9c68:847` through
`:912`, and `memory/HYGIENE.md@0fc25966` carries it at the same lines, byte for byte.

### Mechanism

The builder runs S1, then S2, then inspects `git status --short`. The `--write` run prints an
`unarmed` line where a join does not resolve, and the region would then carry `unarmed` cells that
`--check` reds; the builder stops and reports instead of committing such a region. The adopter's
render reads the `gov:kit memory-tree@` marker on `memory/HYGIENE.md` first
(`tools/memory-tree/adopt-memory-tree.sh@a125ead8:126`), which the file carries at its first line,
and refuses before any write if a template of its set is missing
(`tools/memory-tree/adopt-memory-tree.sh#render_all`). Its three sibling docs are in parity at the
base, so `cmp` keeps them unwritten. Should the render rewrite any other path, the builder stops and
reports rather than committing it.

### Alternatives rejected

- `kit-dogfood-parity.test.sh --render` writes the same four destinations. It is the parity suite's
  own script, and it rewrites every destination whether or not it differs, so the adopter's narrow
  verb is the render this unit uses.
- A one-commit L1 override with an override record: the owner chose this unit instead.

### Files touched (estimate)

`tools/memory-tree/HYGIENE.template.md`
`memory/HYGIENE.md`

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/record_kinds.py --check` runs at the unit's commit, it
  exits 0 and prints no `region gen:record-kinds` red.
  Red when: the region was hand-edited, written from a registry or role read other than the commit's,
  or carries `unarmed` cells.
- **AC2** — When `python tools/memory-tree/record_kinds.py --write` runs again at the unit's commit,
  it prints `record-kinds: region current` and no `unarmed` line, and `git status --short` lists
  nothing it wrote.
  Red when: the committed region is not byte for byte what the writer writes.
- **AC3** — When `git diff -U0 HEAD~1 HEAD -- tools/memory-tree/HYGIENE.template.md` is read at the
  unit's commit, every hunk lies between the `<!-- gen:record-kinds -->` and
  `<!-- /gen:record-kinds -->` markers.
  Red when: a line of the template outside the region changed.
- **AC4** — When `bash tools/memory-tree/adopt-memory-tree.sh --render` runs again at the unit's
  commit, it prints no `re-rendered` line, and every hunk of
  `git diff -U0 HEAD~1 HEAD -- memory/HYGIENE.md` lies between the region's markers.
  Red when: `memory/HYGIENE.md` was not re-rendered, or was edited outside the region.
- **AC5** — When `git show --stat --format=%B HEAD` is read at the unit's commit, it lists
  `tools/memory-tree/HYGIENE.template.md` and `memory/HYGIENE.md` and no other path, and its message
  names TOOL-dBoundRoles-110 and carries no `Red-fix:` line.
  Red when: the render moved a sibling doc, the registry or a reader moved, or the commit is filed as
  a red fix.

## 7. Gates

`record-kinds` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms`

`record-kinds` is the leg this unit turns green. `kit/dogfood doc parity`, `recall floor` and
`recall floor arms` are the legs whose guards `memory/HYGIENE.md` trips; the template path trips
only broad guards, which the guards join excludes. No new arm.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-30 · initial draft.

## 10. Reuse audit

The seam is the region's own writer, `tools/memory-tree/record_kinds.py#write_kind_region`, with the
adopter's `tools/memory-tree/adopt-memory-tree.sh#render_all` carrying the template into
`memory/HYGIENE.md`; the unit extends neither and runs both. The red-fix lane
(`help/red-fix-lane.md`) is not the seam, because the rewrite is over its line bound and the owner
routed it here. `ratchet.py widen` and `gen_build_index.py --write` move no pin and no index here.
`python tools/codebase-map/reuse_lookup.py "re-render the gen:record-kinds region of the HYGIENE template"`
ranked `read_record_kinds` and `RecordKindsError` of `tools/memory-tree/record_kinds.py` among its
seams, the writer's own module, and no other module writes this region. The recall query below
found the same route already run: TOOL-dTotalRecall-1's acceptance ledger
(`memory/builds/dTotalRecall/build/2026-11-22-build-TOOL-dTotalRecall-1-2-acceptance-ledger.md`)
records `record_kinds.py --write` rendering the template's region and `adopt-memory-tree.sh --render`
re-rendering `memory/HYGIENE.md`, and TOOL-aIndexedAnchor-4 carries the same pair as its S2.

Recall terms used, through `python tools/memory-recall/query.py "how is the stale gen:record-kinds region of the HYGIENE template re-rendered and carried into memory/HYGIENE.md" --terms "record-kinds region HYGIENE.template --write re-render stale return-check purposes-pending dogfood parity adopt-memory-tree --render" --k 8`:
record-kinds region HYGIENE.template --write re-render stale return-check purposes-pending dogfood
parity adopt-memory-tree --render
```

### field.card.route

<!-- gov:fact key=record:card/c552a57c-37f9-4810-a319-28c7b2f4a96a@62b9ed7ba38a class=claimed -->

```
- build: dBoundRoles
- unit: TOOL-dBoundRoles-110 · spec memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-110.md
- brief: memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-spec-brief.md
```

### field.brief.non-goals

<!-- gov:fact key=record:memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-spec-brief.md@2bd1adfc4be9 class=claimed -->

```
No other spec, no product code beyond the writer's own output, no record but this spec. No change to
`tools/memory-tree/routed_commits.py`, `tools/loop/position.py`, `tools/policy/` or anything on `origin/main`. No
`GATE_SELFTESTS=1`, and no merge bar or suite.
```

### allowance

- tools/memory-tree/HYGIENE.template.md

### return

outcome:committed|returned, commit:sha?, why:text?, checks:list

checks: at most 12 entries
answers: the path and task-sha this work order's marker line names, as `<path> task-sha=<12 hex>`

### witness

history · the commit, resolved by the executor
````
[/memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-3-prompt-writer.md]
