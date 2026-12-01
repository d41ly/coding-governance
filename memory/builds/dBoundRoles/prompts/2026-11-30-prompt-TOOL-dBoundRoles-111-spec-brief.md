**Serves:** journal TOOL-dBoundRoles-111
**Caused-by:** TOOL-dBoundRoles-111

# Brief — dBoundRoles: TOOL-dBoundRoles-111, the five unscoped roles each select a kit unit

## The prompt

> Scope them per unit

— the owner's answer on 2026-11-30, typed in this session, to "For the tags red, how should the five roles that
select no unit be handled?", the two choices being "Scope them per unit" and "Exempt optional roles". It is the
owner's ruling that every declared role selects a unit, and that the tags join is not relaxed.

## The brief

### Goal

Write a new Tier-1 micro-spec, `memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-111.md`, by
`memory/TEMPLATE-SPEC.md`: status `OPEN`, `rev-1`, dated 2026-11-30, node a, base `1ca2866ef`, `streams tooling`, and the
tail `order 51`. It binds by `**Derived:** PLAY-dClosedLoop-2`, the line this build's promoted units carry. The unit
makes each of `role.gov-orienter`, `role.gov-prompt-writer`, `role.gov-researcher`, `role.gov-reuse-scout` and
`role.gov-session` named in the `scope` of a roles-kit instruction unit, so the tags leg's join reads green.

### The gap

The tags leg reds five lines of one shape, from `tools/playbook/tag_index.py#check_namespace_joins`:
`tags: tools/roles/agents/gov-orienter.agent.md:2 · join · ``role.gov-orienter`` is declared and selects no unit`,
and the same for gov-prompt-writer, gov-researcher, gov-reuse-scout and gov-session. The `role` namespace is a
`selects` namespace, so every declared role must be named in some unit's `scope`. The roles kit's units,
`tools/roles/instructions.toml`, are scoped to the roles that run in a `tools/roles/workflows.toml` entry naming
them as its `orientation` or `checklist`; the `orient`, `reuse`, `research` and `handoff` entries, the only ones
these five roles run in, name `none` for both. Cause: TOOL-dBoundRoles-16 (the workflow entries and their units)
and TOOL-dBoundRoles-19 (the house units' move into the overlay, which left these roles with no unit).

### Items

1. Probe at HEAD that the join still reds as quoted, by the tags leg's own command (read it from
   `tools/gate-legs.json`). If it is green, say what you ran and return.
2. One scope item: a new kit unit in `tools/roles/instructions.toml`, the orientation of a role that reads and
   returns without changing the work it serves, scoped to exactly the five roles, in the grammar and with the
   fields the existing rows carry (`tag`, `level`, `type`, `scope`, `trigger`, `budget`, `text`, `help`,
   `owner`); its tag in the `unit.orient.` family. Its text holds for all five roles' declared `never:` lists
   in their `tools/roles/agents/*.agent.md`; read them and say so per role.
3. The `orientation` of the `orient`, `reuse`, `research` and `handoff` entries in `tools/roles/workflows.toml`
   names that unit, so the file's header rule holds: each unit scoped to the roles that run in an entry naming it.
4. Name every file the change makes stale and the writer of each, by reading the renderers (the rendered agent
   types under `.claude/agents/`, and anything else `render_role` or the roles kit renders from these two
   files); the unit includes each render, by its own writer, and no hand edit of a generated file.
5. §6 criteria each name the command that observes them: the tags join prints no `selects no unit` line;
   `check_roles.py` (the roles catalogue leg's command) prints no new defect for the four entries or the unit.
6. §7 lists every leg Files touched trips (`python tools/check-spec-tokens.py --list` prints them).
7. §10 reuse audit, naming `unit.orient.verifier-cold` and `unit.orient.producer` as the seam, with
   `python tools/codebase-map/reuse_lookup.py "<behaviour>"` and a recall query, each named with its terms.
8. Cite code as `path#symbol` or `path@<blob8>:<line>`, never a bare `path:line`; pin any count on its own line;
   never set a number before a counted noun in prose, and never write a section number beside one.
9. `python tools/check-spec-tokens.py --spec memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-111.md` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec memory/builds/dBoundRoles/spec/2026-11-30-spec-TOOL-dBoundRoles-111.md`
   exit 0 before you return.

### Acceptance

The spec exists, OPEN at rev-1, and both checks exit 0. The built unit's tags join prints no `selects no unit`
line, and the roles catalogue prints no defect the unit adds.

### Gates

memory hygiene · spec tokens (a spec's own names resolve) · tags (the resolver's checks) · roles catalogue

### Non-goals

No other spec, no record but this spec. No change to the tags join, `tag_index.py`, `check_roles.py` or the
namespace registry; no exemption of any role. No house unit in `.governance/instructions.toml`. No change to
`tools/memory-tree/routed_commits.py`, `tools/loop/position.py` or `tools/policy/`. No `GATE_SELFTESTS=1`, and no
merge bar or suite.

### Limitations

The spec writer's write grant is the spec file alone. Work at HEAD of this worktree; do not merge or read another
branch. Run only the spec checks named above and read-only probes, never a full bar.

### Reuse

`unit.orient.verifier-cold` and `unit.orient.producer` in `tools/roles/instructions.toml`, the two orientation
units whose rows the new one copies in shape; `render_role`'s read of a role's units.

## Owner confirmation

Asked: For the tags red, how should the five roles that select no unit be handled?
Answer: Scope them per unit
