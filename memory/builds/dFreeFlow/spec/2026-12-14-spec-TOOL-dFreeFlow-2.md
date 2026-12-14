# TOOL-dFreeFlow-2 — `build.divergence`: a builder records each spec mismatch as a deviation record and keeps building

**Status:** CLOSED · rev-3 · 2026-12-14 · node d · Tier-2 · base 71ac11ee · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dFreeFlow-1-runlog-5d74291e.md](../build/2026-12-14-build-TOOL-dFreeFlow-1-runlog-5d74291e.md) | log | TOOL-dFreeFlow-1 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 TOOL-dFreeFlow-13 TOOL-dFreeFlow-14 TOOL-dFreeFlow-15 |
| [2026-12-14-build-TOOL-dFreeFlow-2-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dFreeFlow-2-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dFreeFlow-2-red-fix-1.md](../build/2026-12-14-build-TOOL-dFreeFlow-2-red-fix-1.md) | red-fix | — |
| [2026-12-14-build-TOOL-dFreeFlow-2-revision-1.md](../build/2026-12-14-build-TOOL-dFreeFlow-2-revision-1.md) | research | — |
| [2026-12-14-build-TOOL-dFreeFlow-2-revision-2.md](../build/2026-12-14-build-TOOL-dFreeFlow-2-revision-2.md) | research | — |
| [2026-12-14-build-TOOL-dFreeFlow-2-widen-2.md](../build/2026-12-14-build-TOOL-dFreeFlow-2-widen-2.md) | widen | — |
| [2026-12-14-build-TOOL-dFreeFlow-2-widen-3.md](../build/2026-12-14-build-TOOL-dFreeFlow-2-widen-3.md) | widen | — |
| [2026-12-14-build-TOOL-dFreeFlow-2-widen-4.md](../build/2026-12-14-build-TOOL-dFreeFlow-2-widen-4.md) | widen | — |
| [2026-12-14-build-TOOL-dFreeFlow-2-widen-6.md](../build/2026-12-14-build-TOOL-dFreeFlow-2-widen-6.md) | widen | — |
| [2026-12-14-build-TOOL-dFreeFlow-2-widen-7.md](../build/2026-12-14-build-TOOL-dFreeFlow-2-widen-7.md) | widen | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md) | research | TOOL-dFreeFlow-1 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-spec-brief.md) | research | TOOL-dFreeFlow-1 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 |
| [2026-12-14-prompt-TOOL-dFreeFlow-2-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-2-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-2-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-2-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-2-3-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-2-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-2-4-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-2-4-spec-writer.md) | log | — |
| [2026-12-14-review-TOOL-dFreeFlow-1-closing-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dFreeFlow-1-closing-diff-review-round1.md) | diff-review | TOOL-dFreeFlow-1 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 |

<!-- /gen:spec-records -->

## 1. Goal

A typed builder that meets any mismatch between its spec and the code builds what the spec's goal and
acceptance criteria require, writes one deviation record per mismatch in its pass commit, and returns
`committed`, under a new policy key `build.divergence` whose `hand-back` value keeps today's stop one
line away. The deviation join then covers every build opened on or after a dated cutoff, so a spec
that moves after its unit's first pass with no record reds at the close.

## 2. Scope (IN)

- **S1** — The policy key `build.divergence` in `tools/policy/catalogue.toml`, owner `dFreeFlow`,
  values `proceed-recorded` (default) and `hand-back`, with its `summary` and `usage`; assigned
  `proceed-recorded` in each preset of `tools/policy/presets.toml`; its reader row in
  `tools/policy/unscanned-readers.txt`, naming `.claude/skills/build/SKILL.md`. Observed by AC1.
- **S2** — The unit harness `tools/workflows/unattended-unit.js` takes a `divergence` arg. It is
  required where `roles.builder` travels and refused elsewhere, and its value is one of the two key
  values. Under `proceed-recorded` the typed prompt orders the record-and-build rule of §4 in place of
  the hand-back sentence. Under `hand-back` the prompt is byte for byte the base's typed prompt.
  Observed by AC2, AC3 and AC4.
- **S3** — Under `proceed-recorded` the harness's schema requires, and its return carries, a
  `deviations` list of the record paths the builder committed, each shape-checked against the unit's
  own record name in its own build. Observed by AC5.
- **S4** — The parent harness `tools/workflows/unattended-build.js`, and its template, hand the main
  loop a `readDivergence` instruction in `dispatch` wherever `roles.builder` travels, and the build
  skill's dispatch step names the same read. The unattended kit's two carriers that order the unit
  harness call each say a typed call also carries `divergence` from `policy.py get build.divergence`:
  `tools/unattended/VERBS.template.md`, in the paragraph opening "A unit harness call whose `roles`
  names a `builder` also carries `facts`" (`tools/unattended/VERBS.template.md@989e577f:1354`),
  rendered to `memory/guides/UNATTENDED-VERBS.md`; and `tools/unattended/SKILL.template.md`, in the
  line naming `unattended-unit.js` with `facts` from `handoff.py facts`
  (`tools/unattended/SKILL.template.md@0094873f:146`), rendered to `.claude/skills/unattended/SKILL.md`.
  Observed by AC6.
- **S5** — The pass-commit write-set grade admits the unit's own deviation records without a
  declaration, at all three of its sites: `--check-commit`, check 23 and `pass_commit`, through one
  library predicate. Observed by AC7 and AC8.
- **S6** — The deviation join's population gains every build whose README front matter `opened:` is
  on or after the new conf key `DEVIATION_BUILDS_CUTOFF`, with one arm, a material spec revision that
  is not an ancestor of its unit's first pass. The host moves the leg's exit on such a member that no
  record joins. Observed by AC9, AC10 and AC11.
- **S7** — A builder's write of its own deviation record is admitted by the write gate at base, and
  this unit keeps it so without editing `tools/hooks/scratch-guard.js`. Observed by AC12.
- **S8** — The `gov-builder` role text, its render and the role index state the rule under each
  value. The role's `budget` front matter rises to the bytes its static block measures after the
  edit. Observed by AC13.
- **S9** — `help/roles.md` gains a section stating the key, both values, the record the builder
  writes and what the join does not see, carrying the key's usage anchor. `help/policy.md` and the
  rendered `help/reference/policy.md` point at it, and the roles, workflows, unattended and
  memory-tree kit READMEs state their part. The unattended kit's `tools/unattended/VERBS.template.md`
  and its render `memory/guides/UNATTENDED-VERBS.md`, and its `tools/unattended/SKILL.template.md` and
  its render `.claude/skills/unattended/SKILL.md`, carry S4's sentence that a typed unit-harness call
  also carries `divergence` from `policy.py get build.divergence`. Observed by AC14.

## 3. Non-goals (OUT)

- The `deviation.approval` and `deviation.gate` keys, dDeclaredLoop, and every chain build's design,
  roster or records. `build.divergence` is a separate key (owner, 2026-12-14).
- The deviation record's grammar, its fields and closed sets, and the `author-recorded` approval
  the host grades under: dTrueNorth owns them.
- Removing the hand-back route. It stays reachable under `hand-back`, and the residual hand-back of
  §4 stays under `proceed-recorded` for a spec whose goal and criteria cannot hold together.
- The untyped builder. With no `roles.builder` it keeps its order to change the spec first, and the
  harness refuses `divergence` on such a call rather than ignoring it.
- The close's listing of loosening and breaking records, the asks it files and the spec fold after a
  pass: TOOL-dFreeFlow-3.
- The handoff's spec and card content: TOOL-dFreeFlow-4.
- The join's other arms for the cutoff builds: the audit-pin, ledger, hand-back, rescope and clause
  arms stay chain-only, so a rescope `add` of TOOL-dFreeFlow-1 owes no record.
- A departure in code that moves no spec. The join reads departures from spec history, and the
  closing diff review judges code that silently departs.
- An edit of `tools/hooks/scratch-guard.js`: S7 holds at base.

### Edges

- **hands-off** `TOOL-dFreeFlow-3` — the close's listing and ask per loosening or breaking record,
  and the spec fold whose revision joins each record under S6's population
- **consumes-from** external — dTrueNorth's landed record kind, its door `gov_record.py new
  deviation` and the join module `tools/memory-tree/deviation_join.py`

## 4. Design

### Where the code was read

At HEAD `820bb480`, whose `tools/` tree is the base's.

- The typed hand-back is one sentence of `PROMPT` in `tools/workflows/unattended-unit.js#PROMPT`, and
  the return's `diverged` field tests a `why` opening `DIVERGENCE:`
  (`tools/workflows/unattended-unit.js@231cd419:534`). The file carries one top-level definition,
  `tools/workflows/unattended-unit.js#check`, and no loop, array callback or arrow by house style.
- `tools/workflows/unattended-unit.js#UNIT_SCHEMA` holds two literal `required` lists, chosen by
  `passBase`.
- The parent's dispatch object hands `cutFacts` as an instruction field beside `args`
  (`tools/workflows/unattended-build.js@cadfa22a:3243`), because a workflow script reads no file.
- The build skill's dispatch step lists each value the main loop adds to `dispatch.args`
  (`tools/roles/SKILL.template.md@3429b725:88`).
- `tools/unattended/unattended.sh#check_commit_message` subtracts the run-state file, the brief rows
  of `tools/unattended/lib-unattended.sh#read_brief_paths` and the generated outputs before it refuses
  an undeclared staged path. Check 23 subtracts the same set
  (`tools/unattended/check-unattended.sh@d72f2165:4797`), and so does
  `tools/unattended/lib-unattended.sh#pass_commit`.
- The deviation join's population is the chain builds of `DESIGN_VIEW`
  (`tools/memory-tree/deviation_join.py#read_population`). The host lists its members and never moves
  the leg's exit (`tools/memory-tree/routed_commits.py#check_deviation_join`,
  `tools/memory-tree/routed_commits.py@2b6e96da:773`).
- The write gate places a target under `<MEMORY_ROOT>/builds/<slug>/build/` in the `other` class, and
  `tools/hooks/scratch-guard.js#checkRoleClass` admits it for a role whose `writes` is `product`.
- The record door `gov_record.py new deviation` writes the next `<n>` and stages the file without
  committing it (`tools/memory-tree/gov_record.py`, its docstring).
- Builders of other builds already write records in this shape, with `Hand-off` `spec-to-code`,
  `Cause` `builder discovery`, an `author` approver and `Follow-through` `usage spec-revised`, for
  example `memory/builds/dBoundRoles/build/2026-11-23-build-TOOL-dBoundRoles-18-deviation-183.md`.

### The key

```toml
[[key]]
name = "build.divergence"
allowed = ["proceed-recorded", "hand-back"]
default = "proceed-recorded"
summary = "What a typed builder does when its spec and the code disagree: builds what the spec's goal and acceptance require and records each mismatch as a deviation record in its pass commit, or returns without a commit so the spec writer revises the spec first."
usage = 'build.divergence = "hand-back"'
owner = "dFreeFlow"
```

The row sits after `build.release-ceiling`, beside the other `build.*` rows. Each of the four
presets assigns `"build.divergence" = "proceed-recorded"`: the owner ruled that every class proceeds
and is reviewed at the close.

The reader is the main loop, which runs `policy.py get build.divergence` before the first unit
dispatch and passes the printed value. No tracked code calls the reader, so
`tools/policy/unscanned-readers.txt` gains one row naming `.claude/skills/build/SKILL.md`, the render
of `tools/roles/SKILL.template.md`, whose step 3 carries the same read. The row names the render
because a `tools/<kit>/` literal in a tracked file under the tool root is rule 2 of the install-prefix
ban (`tools/check-install-prefix.sh@8f5e3580:50`), while the tracked render lies outside that ban and
outside the files `tools/policy/check_policy.py#derive_scanned_files` opens.

### The unit harness

A new optional arg, `divergence`, graded before any spawn by three refusals in the file's existing
`throw` shape. None needs a new definition.

| Call | Refusal |
|---|---|
| `roles.builder` travels and `divergence` is absent | names `policy.py get build.divergence` as the read that fills it |
| `divergence` is neither `proceed-recorded` nor `hand-back` | names the value and the two legal ones |
| `divergence` is given and `roles.builder` is not | an untyped builder changes its spec first, so the key selects nothing |

Under `proceed-recorded` the build-folder prefix is derived from `specPath` by the pattern
`(^|/)builds/<slug>/spec/`, with `<slug>` being `cfg.slug`. A `specPath` that does not match is a
fourth refusal, because the record path cannot be named.

The typed branch's divergence sentence becomes a ternary on `divergence`. Under `hand-back` it is the
base sentence, unchanged. Under `proceed-recorded` it carries, in this order:

1. The spec is the design and you edit it only in the status header.
2. Where the spec and the code disagree, for example on a path, a symbol, a count, a line, a
   files-touched entry or a criterion, build what the spec's goal and acceptance criteria require.
   Record each mismatch as one deviation record through the memory-tree kit's record door,
   `gov_record.py new deviation --build <slug> --unit <unitId> --title <text> --caused-by <unitId>`.
   Give one `--field` for each of the following fields:
   - `Departs from`: the unit at the `rev-N` its status header carries, backticked, with an optional
     ` [<section>]` tail.
   - `Hand-off`: `spec-to-code`.
   - `Before`: what the spec says, on one line.
   - `After`: what you built, on one line with no `|`.
   - `Cause`: `builder discovery`.
   - `Reason` and `Evidence`, the evidence a `path#symbol` or a blob-pinned line.
   - `Risk`: your class, one of `editorial`, `additive`, `stricter`, `loosening` and `breaking`.
   - `Approver`: `author, the <agent type> pass of <slug> under build.divergence proceed-recorded`.
   - `Follow-through`: `usage spec-revised`.
3. Commit each record in the pass commit. These records are admitted outside the declared write set,
   and need no `--dispatch`.
4. Return `committed: true` and list every record path in `deviations`, or an empty list when the
   spec and the code agreed. No spec revision and no re-dispatch happens before your commit.
5. Where no build can satisfy the goal and the acceptance criteria together, return
   `committed: false` with a `why` opening `DIVERGENCE:`, as under `hand-back`.

The return's `diverged` field is computed as at base under both values.

The passBase branch of `tools/workflows/unattended-unit.js#DRIVER_STEPS` says "Write no path outside
it." of the declared write set (`tools/workflows/unattended-unit.js@231cd419:371`). Under
`proceed-recorded` that sentence becomes a ternary on `divergence` that excepts the unit's own
deviation records, named by the shape the return's pattern uses:
`<prefix>build/<date>-build-<unitId>-deviation-<n>.md`, with `<prefix>` the build-folder prefix the
fourth refusal derives from `specPath`. Under `hand-back` it reads as at base. The attended branch
and the branch with no `passBase` are unchanged under both values.

`pass-tree.sh --merge` needs nothing for the records. `tools/unattended/pass-tree.sh#cmd_merge_tree`
refuses a pass branch only for a change to the run-state file, a foreign fork point and a conflict it
cannot resolve to this side (`tools/unattended/pass-tree.sh@3f0e24af:53`). A record's name carries
its own unit id, so no two passes of a parallel group write one record path and no conflict arises
from them. The merge commit ends `Pass: none`, which `--check-commit` takes at its word
(`tools/unattended/unattended.sh@816b63a1:19079`), and check 23 grades the builder's own commit on
the merge's second parent, where S5's predicate admits the records.

`UNIT_SCHEMA` gains the property `deviations` (`{ type: 'array', items: { type: 'string' } }`) only
under `proceed-recorded`, as one more conditional object in its existing `Object.assign`, and its
`required` list carries `deviations` exactly under `proceed-recorded`. That makes four literal lists
chosen by two nested ternaries, kept literal and never joined by `concat`. Under `hand-back` the
schema gains neither, so the schema, the prompt and the spawn options are the base's, which AC3
compares.

The return carries `deviations` only under `proceed-recorded`. Its value is the agent's list when that
list is an array and its joined form passes one whole-string pattern, and `[]` otherwise. The joined
form is tested as `roleKeys` is tested, so no loop is needed. The pattern is one or more lines of
`<prefix>build/<date>-build-<unitId>-deviation-<n>.md` joined by `\n`, with the unit id
escaped. A refused list leaves one log line carrying the raw value, cut at 200 characters as the
`facts` refusal cuts it. The list is a role agent's free text, so only the shaped list reaches the
return a main loop acts on.

Two log lines are added: `unit <id>: divergence <value> — build.divergence` where the key is given,
and the refused-list line. The base prompt under `hand-back` is unchanged.

### The parent and the build skill

`dispatch` in `tools/workflows/unattended-build.js` and `tools/workflows/unattended-build.template.js`
gains `readDivergence` wherever `roles.builder` travels, beside `cutFacts`:

> Before the first unit's Workflow call, run `python <prefix>policy/policy.py get build.divergence` in
> the foreground and pass the value it prints as every call's `divergence`. A refusal, or a value
> other than proceed-recorded or hand-back, is binding: make no Workflow call, and act on what it
> names.

The template spells the prefix `{{TOOL_ROOT}}`, as `cutFacts` spells it for `handoff.py`. The
rendered JS file spells `tools/`. Step 3 of the build skill, in `tools/roles/SKILL.template.md` and
its render `.claude/skills/build/SKILL.md`, adds `divergence` from `policy.py get build.divergence`
to the values it lists. Step 5's `diverged: true` route stays, since both values can reach it.

### The write-set grade

One new library predicate in `tools/unattended/lib-unattended.sh`:

```bash
check_deviation_path() { # path · unit · run-state-path -> 0 when the path is that unit's own deviation record
```

It returns 0 exactly when the path, normalised by `normpath`, is
`<folder of the run-state file>/build/<date>-build-<unit>-deviation-<n>.md`, with `<n>` one or
more digits. It reads no git and no file. Each of the three sites asks it beside its
`read_brief_paths` subtraction, so the selector and the two graders forgive one set. Check 23 prints
a `report` line naming each path it excluded, as it does for a brief path. The predicate admits under
both key values, because a record is evidence either way. It admits only the pass's own unit, in its
own build.

### The join's cutoff population

`.memory-tree.conf` gains `DEVIATION_BUILDS_CUTOFF="2026-12-14"`, the day this build opened, under a
comment block saying what it arms. `tools/memory-tree/.memory-tree.conf.example` gains the key blank,
which is off. A set value that is not a real ISO date of the form `2026-12-14` is `Unmeasured`,
exit 2, naming the key.

`tools/memory-tree/deviation_join.py` gains `read_cutoff_builds(root, conf, tracked, memory_root)`. It
returns the slugs whose tracked `<memory_root>/builds/<slug>/README.md` front matter carries an
`opened:` on or after the key, read through `gen_build_index.parse_front_matter`, imported lazily as
`build_records.py` imports `gen_build_index`. A README whose header opened and does not parse is
`Unmeasured` naming it. A README with no front matter is no member. A slug that is also a chain build
stays chain-only.

`read_population` scans the cutoff builds' tracked specs with the chain specs. For a cutoff spec it
runs one arm: a material revision that is not an ancestor of its unit's first pass. The status strip,
the audit-fold exemption and the frozen-spec rule apply as they do for a chain spec. Each such member
carries `"scope": "cutoff"`, and every other member carries `"scope": "chain"`. The record population
and `derive_joins` are unchanged, so a member joins the record whose `Departs from` names
`<unit>@rev-N`, where `N` is the revision the member's commit moved off.

`read_join_state` is armed when the design keys are set. When every design key is blank and the
cutoff is set, it is `Unmeasured`, naming both, because the cutoff population rides the design
join's history read. The facts and the summary line add `cutoff builds <n>`.

`check_deviation_join` in `tools/memory-tree/routed_commits.py` returns its lines and a finding count.
The count is the WHOLE half's members of `"scope": "cutoff"` that no record joins.
`check_routed_commits` folds that count into its exit. A chain member still lists and never moves the
exit, under the chain's `report` and `author-recorded` values. A late record does not move it either.

### The builder role

The rule under each value grows the static block of `tools/roles/agents/gov-builder.agent.md`, whose
front-matter `budget` it already fills (`tools/roles/agents/gov-builder.agent.md@800c115d:19`). The
role's `budget` rises to the bytes its static block measures after the edit, as commit `db7b554c8`
raised it when that block grew last. The value is measured by the builder at its pass, never typed
here.

### What it does not check

- Whether a builder recorded every mismatch it met. A departure in code that moves no spec has no
  member, and the closing diff review judges it.
- Whether a record's `Risk` class is honest. TOOL-dFreeFlow-3 surfaces loosening and breaking records
  to the owner.
- Whether a build's `opened:` date is true. It is the README's authored field, graded by the
  front-matter check.

### Inventory

| Minted | Kind | Graded by |
|---|---|---|
| `build.divergence` | policy key | the catalogue schema, presets completeness |
| `DEVIATION_BUILDS_CUTOFF` | conf key | `check_cutoff_value`'s date rule, restated in the join |
| `divergence` | harness arg | the harness's own refusals |
| `deviations` | harness return field and schema property | the shape pattern |
| `readDivergence` | dispatch field | the build suite |
| `check_deviation_path` | `sh.function` | lexicon, answered OK on 2026-12-14 |
| `read_cutoff_builds` | `py.function` | lexicon, answered OK on 2026-12-14 |

### Alternatives rejected

- **The builder reads the key itself.** A role body may spell no path but `{{MEMORY_ROOT}}` (R5 of
  `tools/roles/check_roles.py`), and the harness spells no install path. The read would have no
  portable spelling.
- **An absent `divergence` reads the default.** A caller that forgot the key would get
  `proceed-recorded` silently. The harness refuses rather than defaults, as it does for `mode`.
- **A spec-fold `Follow-through` value.** The grammar's closed set has none, and the grammar is out of
  scope. `usage spec-revised` is the value builders already write for the same follow-through.
- **Every join arm for the cutoff builds.** The rescope arm would owe a record for each unit
  TOOL-dFreeFlow-1 adds, and the audit-pin arm grades the audit's own route. D3 asks only that a pass
  departing from its spec be recorded.
- **Arming the cutoff population with no design keys.** It would split `read_population` around a
  history read this repository always performs. The refusal names the gap, and an adopter wanting it
  owes a unit.
- **Editing `scratch-guard.js` to admit only the pass's own records.** The base admits every `other`
  path for a product role. Narrowing it would be a new refusal, which no criterion of this build
  asks for.

### Files touched (estimate)

- `tools/policy/catalogue.toml`
- `tools/policy/presets.toml`
- `tools/policy/unscanned-readers.txt`
- `tools/workflows/unattended-unit.js`
- `tools/workflows/unattended-build.js`
- `tools/workflows/unattended-build.template.js`
- `tools/workflows/unattended-build.test.sh`
- `tools/workflows/README.md`
- `tools/roles/agents/gov-builder.agent.md`
- `tools/roles/SKILL.template.md`
- `tools/roles/README.md`
- `.claude/agents/gov-builder.md`
- `.claude/roles.json`
- `.claude/skills/build/SKILL.md`
- `tools/unattended/lib-unattended.sh`
- `tools/unattended/unattended.sh`
- `tools/unattended/check-unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/check-unattended.test.sh`
- `tools/unattended/README.md`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`, re-copied from its template by
  `bash tools/unattended/adopt-unattended.sh`
- `tools/unattended/SKILL.template.md`
- `.claude/skills/unattended/SKILL.md`, re-rendered by `bash tools/unattended/adopt-unattended.sh`
- `tools/memory-tree/deviation_join.py`
- `tools/memory-tree/routed_commits.py`
- `tools/memory-tree/.memory-tree.conf.example`
- `tools/memory-tree/README.md`
- `.memory-tree.conf`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, since `.memory-tree.conf` is
  watched
- `help/roles.md`
- `help/policy.md`
- `help/reference/policy.md`, re-rendered by `python tools/playbook/render_playbook.py --reference`

## 5. Production-readiness checklist

- security — the one widened write is a path of one fixed name, the pass's own unit's record in its
  own build, admitted by a pure string test. The harness shape-checks the agent's `deviations` before
  any of it reaches a return, so a role agent's free text never reaches an instruction. No new
  outbound call.
- perf / scale — the harness adds constant work. The join adds one front-matter read per tracked
  build README and the revision arm over the cutoff builds' specs, which is one build today.
- error / empty / loading states — an absent or unknown `divergence` is refused before any spawn. An
  empty `deviations` is the answer for a pass with no mismatch. A malformed list returns `[]` with a
  log line. A bad cutoff date or an unparsable README header is `Unmeasured`, exit 2.
- observability — the harness logs the value it ran under. The join's summary line counts the cutoff
  builds. Each unrecorded cutoff member prints `recorded by nobody` and moves the leg's exit.
- risks — under the default a builder lands code that departs from its spec before anyone reads the
  record. The owner ruled that trade, and TOOL-dFreeFlow-3 surfaces the loosening and breaking ones at
  the close. A spec revision after a first pass with no record now reds this build's close, so its
  own spec folds owe records.
- testing — new arms in the build suite, the unattended suite, the check-unattended suite and the
  join's selftest plants, each seen red first as §7 says.
- migration — none. No stored data moves. Builds opened before the cutoff read as today, and AC10
  measures that.
- user docs — `help/roles.md` gains the section, and S9 names the pages that point at it.

## 6. Acceptance criteria

Each harness probe evaluates the script with stub hooks the way
`tools/workflows/unattended-build.test.sh`'s `run_wf` does: a `node -e` that reads the file, defines
`agent`, `log` and `phase`, and prints the traced prompt and the return. The probes use the typed
args of that suite's `OC_CT` with `"divergence"` added, and run from the repository root.

- **AC1** — When `python tools/policy/policy.py get build.divergence` runs in the repository, it prints
  `proceed-recorded`. When it runs in a scratch copy whose `.governance/policy.toml` sets
  `build.divergence = "hand-back"`, it prints `hand-back`. When that file sets `"later"`, it exits
  non-zero naming the two legal values.
  Red when: the catalogue row is absent, or its `allowed` list lacks a value.
- **AC2** — When the probe runs `tools/workflows/unattended-unit.js` with `divergence:
  "proceed-recorded"`, the traced prompt carries `gov_record.py new deviation`, `spec-to-code`,
  `builder discovery`, `usage spec-revised` and `deviations`. It does not carry the base sentence
  `The caller has the spec revised by the spec-writer role and dispatches this unit again`.
  Red when: the typed branch keeps the base hand-back sentence under `proceed-recorded`.
- **AC3** — When the probe runs the file with `divergence: "hand-back"`, and runs the base harness,
  read by `git cat-file -p 231cd419`, with the same args less `divergence`, the two traced `prompt:`
  lines are byte-identical, and so are the spawn options.
  Red when: the `hand-back` branch edits the base sentence or any other part of the prompt.
- **AC4** — When the probe runs a typed call with no `divergence`, a call with `divergence: "later"`,
  and an untyped call with `divergence: "hand-back"`, each prints a `THROW unattended-unit:` line and
  no `agent:` line. The first names `policy.py get build.divergence`.
  Red when: any of the three refusals is removed, so the call spawns.
- **AC5** — When the probe's agent returns `committed: true` with `deviations` holding
  `<mem>/builds/tBFix/build/2026-12-14-build-A-tBFix-1-deviation-1.md`, under `proceed-recorded` and
  `specPath` `<mem>/builds/tBFix/spec/s1.md`, the return's `deviations` holds that path. When one
  entry names another unit, another build or carries a newline-joined command, the return's
  `deviations` is `[]` and a log line names the raw list. Under `hand-back` the return carries no
  `deviations` key.
  Red when: the shape test is removed, so a foreign path reaches the return.
- **AC6** — When the probe runs `tools/workflows/unattended-build.js` to its hand-out with
  `roles.builder` set, `dispatch.readDivergence` names `policy.py get build.divergence`. Without
  `roles.builder` the dispatch carries no `readDivergence` key, and `grep -c "build.divergence"
  .claude/skills/build/SKILL.md` prints at least 1.
  Red when: the field is not emitted, or is emitted for an untyped run.
- **AC7** — When `bash tools/unattended/unattended.sh --check-commit <message file>` runs in a scratch
  fixture run whose open pass `A-tFix-1` stages its own
  `<build>/build/2026-12-14-build-A-tFix-1-deviation-1.md` undeclared, it admits the commit. The same
  fixture staging `<build>/build/2026-12-14-build-A-tFix-2-deviation-1.md`, or
  `<build>/build/notes.md`, is refused with code 49 naming the path.
  fixture: a scratch repository under `%TEMP%/<short-name>`, built as the unattended suite builds
  its check-commit fixtures.
  Red when: `check_deviation_path` is not asked at that site, so the own record is refused.
- **AC8** — When check 23 of `tools/unattended/check-unattended.sh` grades a fixture pass commit
  holding code and its own deviation record, it prints a `report` line excluding the record and no
  finding for it. Another unit's record in the same commit is still a finding.
  fixture: the check-unattended suite's check 23 fixture shape, in a scratch repository.
  Red when: check 23 and `--check-commit` forgive different sets.
- **AC9** — When `python tools/memory-tree/deviation_join.py --fixture --plant cutoff-unrecorded
  --host routed-commits` runs, the member for the cutoff build's revised spec prints `recorded by
  nobody` and the host exits 1. With `--plant cutoff-recorded` the member prints `joins` and the host
  exits 0. With `--plant cutoff-before`, the same revision in a build opened the day before the
  cutoff, no member names that build's unit. A chain member that no record joins still leaves the
  exit at 0.
  fixture: the join's own fixture, which gains two non-chain builds whose READMEs carry `opened:` on
  and before the fixture conf's `DEVIATION_BUILDS_CUTOFF`. The fixture conf arms the cutoff key and
  the four `DESIGN_*` keys.
  Red when: `read_cutoff_builds` returns no build, so the unrecorded plant exits 0.
- **AC10** — When `python tools/memory-tree/deviation_join.py` runs over this tree with
  `DEVIATION_BUILDS_CUTOFF` blank, and again with it set to `2026-12-14`, the second run's member
  lines, less those naming a `TOOL-dFreeFlow-` unit, equal the first run's member lines.
  cost: two whole-history join runs, minutes each (UNVERIFIED).
  fixture: a scratch clone under `%TEMP%/<short-name>` with the conf edited, never the worktree.
  Red when: the cutoff reads `opened:` wrongly and admits a build opened before it.
- **AC11** — When the fixture conf sets `DEVIATION_BUILDS_CUTOFF="2026-13-45"`, the join exits 2
  naming the key. When every `DESIGN_*` key is blank and the cutoff is set, it exits 2 naming both.
  Red when: either state reads as off or as green.
- **AC12** — When `node tools/hooks/scratch-guard.js` reads a `Write` payload whose `agent_type` is
  `gov-builder` and whose target is `<build>/build/2026-12-14-build-TOOL-dFreeFlow-2-deviation-1.md`,
  `<build>` being this build's folder, it prints no `BLOCKED` line. The same payload targeting this
  spec with a body change prints `BLOCKED`.
  Red when: the role arm stops placing the build folder in the `other` class.
- **AC13** — When `grep -c "deviation record" .claude/agents/gov-builder.md` runs, it prints at least
  1, and `grep -n "Return one object holding these fields, in this order:"
  .claude/agents/gov-builder.md` prints the `## Return` sentence carrying `deviations (a list`.
  Red when: the role source changed and the render was not re-run.
- **AC14** — When `grep -n "usage: policy:build.divergence" help/roles.md` and `grep -n
  "help/roles.md" help/reference/policy.md help/policy.md` run, each prints a line naming the key's
  section.
  Red when: the page or one of its pointers is missing.

## 7. Gates

The suites below are held and slow, so the main loop observes each new arm red by a direct check of
its staged break at the close and runs no suite here. The join's plants are observed through
`deviation_join.py --fixture`, which is the direct check.

`memory hygiene` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `policy check` · `policy fixtures` · `routed commits name a specced unit` · `routed-commits selftest` · `unattended-build self-test` · `spawn-guard self-test` · `scratch-guard self-test` · `check-wiring self-test` · `kit/dogfood doc parity` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `straggler-guard arms` · `recall floor` · `recall floor arms` · `transition-audit arms` · `verifier fan-out self-test` · `tier2-review self-test` · `review-join self-test`

New arm: tools/workflows/unattended-build.test.sh · covers AC2 AC3 AC4 AC5 AC6 · the typed branch with the base sentence restored, each refusal cut, the shape test cut, and the dispatch field dropped · none
New arm: tools/unattended/unattended.test.sh · covers AC7 · `check_deviation_path` cut from `check_commit_message` · none
New arm: tools/unattended/check-unattended.test.sh · covers AC8 · `check_deviation_path` cut from check 23 · none
New arm: tools/memory-tree/deviation_join.py · covers AC9 AC11 · `read_cutoff_builds` returning no build, and the date check removed · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft.
- rev-2 · 2026-12-14 · S4 · S9 · §4 · AC13 · folded `2026-12-14-build-TOOL-dFreeFlow-2-revision-1`, the
  builder's DIVERGENCE hand-back: the cited `dBoundRoles` record path corrected; the unattended kit's
  verb carrier and skill, with their renders, carry `divergence`; the passBase write-set sentence
  excepts the unit's own deviation records under `proceed-recorded`, and `pass-tree.sh --merge` needs
  nothing; `UNIT_SCHEMA` gains `deviations` only under `proceed-recorded`, so AC3 holds; AC13 greps the
  rendered `## Return` sentence.
- rev-3 · 2026-12-14 · S1 · S8 · §4 · folded `2026-12-14-build-TOOL-dFreeFlow-2-revision-2`, the
  builder's second DIVERGENCE hand-back: the reader row names `.claude/skills/build/SKILL.md`, since a
  `tools/<kit>/` literal in the unscanned-readers list reds the install-prefix ban; the `gov-builder`
  role's `budget` front matter rises to its static block's measured bytes after the edit.

## 10. Reuse audit

The seams this unit extends:

- `python tools/codebase-map/reuse_lookup.py "a builder records a spec mismatch as a deviation record and keeps building instead of handing back"`
  ranked `write_record`, `read_records` and `read_record` of `tools/memory-tree/build_records.py`,
  and the join's `read_records`.
- The record is written through the landed door `gov_record.py new deviation` over
  `tools/memory-tree/build_records.py#write_record`, and graded by
  `tools/memory-tree/deviation_join.py#read_record`. No writer is added.
- The population extends `tools/memory-tree/deviation_join.py#read_population`, and the host extends
  `tools/memory-tree/routed_commits.py#check_deviation_join`.
- The write-set admission sits beside `tools/unattended/lib-unattended.sh#read_brief_paths` at its
  three callers.
- The harness arg follows the `facts` and `mode` refusals of `tools/workflows/unattended-unit.js`,
  and the dispatch field follows `cutFacts`.
- The write gate needs no change: `tools/hooks/scratch-guard.js#checkRoleClass` already admits the
  write.
- The record shape is the one the brief's records already cite, `TOOL-dTrueNorth-4` and
  `TOOL-dTrueNorth-6`, and the one builders of `dBoundRoles` already write.
- Where a probe hit and the source disagreed: the brief lists a scratch-guard role-arm change, and the
  source shows the write admitted at base. This spec drops the edit and keeps AC12 to observe it.

Recall terms used: `divergence hand-back builder deviation record spec-to-code proceed population cutoff join first pass`
