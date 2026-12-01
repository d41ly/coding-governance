# TOOL-dBoundRoles-111 — the reading roles scoped by a roles-kit orientation unit

**Status:** CLOSED · rev-1 · 2026-12-01 · node a · Tier-1 · base 1ca2866ef · streams tooling · order 51

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-30-build-TOOL-dBoundRoles-111-change-6.md](../build/2026-11-30-build-TOOL-dBoundRoles-111-change-6.md) | change | — |
| [2026-12-01-build-TOOL-dBoundRoles-111-override-6.md](../build/2026-12-01-build-TOOL-dBoundRoles-111-override-6.md) | override | — |
| [2026-12-01-build-TOOL-dBoundRoles-111-red-fix-91.md](../build/2026-12-01-build-TOOL-dBoundRoles-111-red-fix-91.md) | red-fix | — |
| [2026-12-01-build-TOOL-dBoundRoles-111-widen-59.md](../build/2026-12-01-build-TOOL-dBoundRoles-111-widen-59.md) | widen | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-111-1-prompt-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-1-prompt-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-111-2-spec-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-2-spec-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-111-3-prompt-writer.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-3-prompt-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-dBoundRoles-111-4-builder.md](../prompts/2026-11-30-prompt-TOOL-dBoundRoles-111-4-builder.md) | log | — |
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
