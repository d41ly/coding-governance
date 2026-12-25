# TOOL-aCountedHours-27 — the prompt writer orients the prompt: checked entry points, and a stale spec sent back before a builder starts

**Status:** CLOSED · rev-2 · 2026-12-22 · node a · Tier-2 · base dcfa9270 · streams tooling · order 3 · closes TOOL-aCountedHours-27

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md](../build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md) | research | TOOL-aCountedHours-25 TOOL-aCountedHours-26 |
| [2026-12-22-build-TOOL-aCountedHours-27-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-aCountedHours-27-1-acceptance-ledger.md) | log | — |
| [2026-12-22-build-TOOL-aCountedHours-27-deviation-10.md](../build/2026-12-22-build-TOOL-aCountedHours-27-deviation-10.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-27-deviation-11.md](../build/2026-12-22-build-TOOL-aCountedHours-27-deviation-11.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-27-deviation-8.md](../build/2026-12-22-build-TOOL-aCountedHours-27-deviation-8.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-27-deviation-9.md](../build/2026-12-22-build-TOOL-aCountedHours-27-deviation-9.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-27-red-fix-2.md](../build/2026-12-22-build-TOOL-aCountedHours-27-red-fix-2.md) | red-fix | — |
| [2026-12-22-prompt-TOOL-aCountedHours-25-brief.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-25-brief.md) | research | TOOL-aCountedHours-25 TOOL-aCountedHours-26 |
| [2026-12-22-prompt-TOOL-aCountedHours-33-fold.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-33-fold.md) | research | TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-29 TOOL-aCountedHours-30 TOOL-aCountedHours-31 TOOL-aCountedHours-33 |
| [2026-12-22-review-TOOL-aCountedHours-25-diff-review-round1.md](../reviews/2026-12-22-review-TOOL-aCountedHours-25-diff-review-round1.md) | diff-review | TOOL-aCountedHours-25 TOOL-aCountedHours-26 |

<!-- /gen:spec-records -->

## 1. Goal

The prompt writer composes a task from two blocks and opens none of the files they name, so the next
role starts with no first file to open and a spec the tree has moved past reaches the builder. This
unit has the writer read its named sources, list entry points the renderer checks against the tree,
and judge one derived block of what moved under the spec, returning a stale spec to its producer.

## 2. Scope (IN)

- **S1** — The framing field `open`: one entry per line, `- <path>` or `- <path>#<symbol>`, placed in
  the destination's task as the block `### framing:open`, in the frame's `material` slot. The role's
  `return` template gains `open:text?`. Observed by AC1.
- **S2** — One check of that field, `check_entry_points` in `tools/roles/handoff.py`, run on both
  routes a framing takes, unit 26's `frame` verb and `--framed-by`. It refuses a path git does not track, a
  symbol its file does not define, a line of any other shape, no entry at all, and more than
  `roles_lib.FRAME_LIST_BOUND` entries. Observed by AC2 and AC3.
- **S3** — `frame` refuses a framing with no `open` where the recorded render arguments hand the
  destination a `spec`. `--framed-by` accepts one without it, as today. Observed by AC2 and AC3.
- **S4** — The read key `input:spec-drift`, filled by the render alone when `--for` is given with
  `--input spec=`, its text `render_spec_drift`'s: the commits since the spec's current revision that
  touch a path under its `### Files touched`, and each of those paths that is gone.
  `--input spec-drift=` is refused as `--input work-order=` is. Observed by AC4 and AC5.
- **S5** — The role text of `tools/roles/agents/gov-prompt-writer.agent.md`: read the spec, the brief
  and any previous return the work order names by path, within twelve tool calls; write `open`; judge
  `input:spec-drift`; return the refusal arm with the actor `producer` where the spec no longer
  matches the tree. The role's static block stays inside its present `budget`. Observed by AC6 and AC8.
- **S6** — The driver's side, in `tools/roles/SKILL.template.md`: `input:question` names a previous
  return by its path. The kit's README and `help/roles.md` describe `open`, the drift block and the
  refusal. The rendered copies are re-rendered. Observed by AC7.
- **S7** — One self-test arm in `tools/roles/render_agents.py`, `check_orienting_arm`, holding the
  cases of AC1 to AC5. Observed by AC1, AC2, AC3, AC4 and AC5, whose probe runs that function alone.
  One older arm changes with it. `check_frame_cases`, unit 26's cases in arm 24, also stages `spec.md` in
  its fixture repository and gives its good framing an `open` naming it, since that fixture hands the
  builder a spec and S3 refuses its framing without one.

## 3. Non-goals (OUT)

- The `frame` verb, the recorded render arguments, the typed field the writer returns and the caller
  check, which are TOOL-aCountedHours-26's. The pointer lines are TOOL-aCountedHours-25's.
- Known bug classes and stale-record marks in a prompt, which the live build dFurnishedOrders adds.
- A machine verdict of staleness. The render states what moved and the writer judges it.
- A hook that counts the writer's tool calls. The number is stated and unenforced.
- A new route for the `producer` actor. `route-refusal` keeps the table it has.
- The harness route, `prompts.author` and its default, and batching several framings into one call.
- A hand edit of `KIT_ROLES_VERSION`. The lander mints kit versions at the landing.

### Edges

- **consumes-from** `TOOL-aCountedHours-26` — the `frame` verb, the framing JSON it reads, the recorded
  arguments with their `input` map, and the one call site where both routes place a framing. Without
  them S2 has one route and S3 has no place to run.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| The role composes the task from `input:question` and `input:work-order` "alone" | `tools/roles/agents/gov-prompt-writer.agent.md` |
| The framing fields and their block keys are one tuple, each field optional in the loop that renders them | `tools/roles/handoff.py#FRAMING_FIELDS`, `tools/roles/handoff.py#render_framing_blocks` |
| Each fixed block's frame slot is one map, and the frame sorts stably by slot | `tools/roles/handoff.py#FRAME_BLOCK_SLOTS`, `tools/roles/roles_lib.py#derive_frame` |
| Every framing field is refused where a line reads as a heading, fact, marker or framing line | `tools/roles/handoff.py#read_framing` |
| `work-order` is the one read key no `--input` fills | `tools/roles/handoff.py#RENDER_FILLED_INPUTS` |
| A `spec` and a `prompt` are handed by reference, so the writer's work order holds their paths | `tools/roles/handoff.py#render_reference_line` |
| The `cmd:` fact key of a renderer-composed text, over a fixed argv | `tools/roles/handoff.py#render_handoff` |
| The words under a spec's `### Files touched` have one Python reader | `tools/memory-tree/design_lib.py#read_spec_writes` |
| The symbols a py, sh or js file defines have one reader, which grades `parser=<path#symbol>` | `tools/playbook/positional.py#read_symbol_defs` |
| A refusal by `producer` routes to an upstream item, else to the driver | `tools/roles/roles_lib.py#resolve_refusal_route` |

### The entry points

`open` is authored text, one `- ` line per entry, most useful first. It joins `FRAMING_FIELDS` after
`job`, so `render_framing_blocks` places it and the authored-line check covers it with no new code.
`FRAME_BLOCK_SLOTS` gives `### framing:open` the slot `material`. The frame's sort is stable, so the
block stands after every handed input and before the boundaries.

`check_entry_points(root, text, notes)` returns one refusal line per bad entry, each naming the entry:

1. A non-blank line that is not `- ` and one word is refused, naming the two shapes admitted.
2. The path is what stands before the first `#`. One `git ls-files -z` call under
   `--literal-pathspecs` lists the tracked paths of all entries. An entry whose path it does not print
   exactly, or whose file is absent from the working tree, is refused. A directory is refused by the
   same comparison.
3. A symbol is looked up in `read_symbol_defs` of that file's text, the reader found through
   `lib.resolve_kit_dir("playbook", "positional.py", KIT_DIR)`. A symbol the file does not define is
   refused. A symbol on a suffix outside that module's `SYMBOL_EXTENSIONS` is refused, saying to name
   the path alone.
4. With no playbook kit the path is graded and the symbol is not, and one note says so, as the
   document registry's absence prints one.
5. No entry, or more than `lib.FRAME_LIST_BOUND`, is refused. The list is never cut, since the writer
   can shorten it.

It is called in `render_handoff` just before `render_framing_blocks`, the one site where unit 26 places
a framing whichever route it took, so neither route can place an unchecked list. S3's rule is one
test in unit 26's `print_framed_spawn`, after it grades the framing: the recorded `input` map holds
`spec` and the framing holds no `open`. Each refusal is exit 1 with nothing written, which unit 26's
role text already tells the writer to correct and run again.

### The drift block

`READ_FAMILIES`' `input` row gains `spec-drift`, `RENDER_FILLED_INPUTS` gains it beside `work-order`,
and the role reads `field.input.spec-drift?`. `render_handoff` fills it in the branch that fills
`input:work-order`, only where `inputs` holds a `spec`. Its fact key is `cmd:` over the argv
`--spec-drift`, NUL, `<spec path>`, so `derive_fact_class` calls it `witnessed`. It is handed content
inside a fence, because a commit subject is text no one graded. With no spec the key is named on the
`Not supplied, optional:` line, as any optional key is.

`render_spec_drift(root, rel)` runs four steps:

1. Read the token `· rev-<N> ·` from the spec's status header.
2. Find the commit that minted that revision: `git log -1 --format=%H -S"· rev-<N> ·" -- <spec>`,
   `read_spec_commit`. §8 F1 says why this and not the spec's last commit.
3. Read the declared paths: `read_spec_writes` through `lib.resolve_kit_dir("memory-tree",
   "design_lib.py", KIT_DIR)`, keeping a word of path characters that holds a `/` or ends in an
   extension, does not open with a `/`, holds no `..` segment and is no one-segment directory such as
   `tools/`. Git refuses a pathspec outside the repository, so one absolute word would leave the whole
   spec unmeasured.
4. List `git log --format="%h %s" <commit>..HEAD -- <paths>`, and test each path at `HEAD` with
   `git cat-file -e`, then at the minting commit where `HEAD` lacks it.

The text it returns, with fixture values:

```
spec memory/builds/xFix/spec/s.md · rev-2 · minted at 1a2b3c4d5e6f · 3 declared path(s)
gone since: 1
- src/old.py
absent then and now: 1
- src/new.py
commits since on a declared path: 14, newest first
- 9f8e7d6 build(X-1): the reader moved
… and 2 more; git log --oneline 1a2b3c4d5e6f..HEAD -- <the declared paths> lists them
```

A path absent then and now is one the spec creates, or a misspelling, and the writer tells which.
The commit list stops at `lib.FRAME_LIST_BOUND` lines and the count is always whole. Each heading
prints with its `0`, so a clean spec is told from a render that measured nothing.

Where the measurement cannot be made the text is one line, and the render goes on:

| State | Line |
|---|---|
| no memory-tree kit resolves | `unarmed — no memory-tree kit holds design_lib.py, so nothing was measured` |
| no rev token in the header | `unmeasured — <spec> carries no status header with a rev` |
| no commit minted the rev | `unmeasured — no commit in this clone minted rev-<N> of <spec>` |
| no `### Files touched`, or no path in it | `unmeasured — <spec> declares no path under Files touched` |
| git refuses a read | `unmeasured — git <verb>: <its first line>` |

Cost: 0.4 to 1.8 seconds per spec over ten real specs, PINNED 2026-12-22 by a read-only probe of the
four steps at d6b74e25.

### The role

The role reads what its work order names by path, then judges. The text states:

- The reads: the spec, the brief and any previous return, each where the work order names it.
- The number: twelve tool calls, `frame` among them. PINNED 2026-12-22, chosen and not measured:
  three reads, up to six searches or range reads for entry points and drift, and three `frame` calls.
- The judgment: a path the spec cites is gone, or a commit changed what the spec describes, so the
  return is the refusal arm. Its `actor` is `producer`. Its `remedy` names the spec, what no longer
  holds, and the commit or path. A commit that moved nothing the spec cites is no refusal.
- `open`: each entry one the writer opened or found by a search.

The `never` entry "adds a requirement the driver did not hand it" is reworded to its sources: the
driver's details, the work order and the files they name.

The return keeps unit 26's two shapes of `framed`. `open` joins the second, `job` with `nostop`, which
serves `--framed-by`; on the `frame` route it travels in the framing JSON alone.

`budget` stays 6144. The static block measured 5932 bytes at base, PINNED 2026-12-22. A draft body
holding all of the above and unit 26's steps measured 6059 bytes, PINNED 2026-12-22 by
`render_static_block` over a scratch copy of the kit. The builder rewrites the body, never appends.

### How the refusal travels

The writer returns the refusal before it calls `frame`, so no destination prompt exists and no builder
can be spawned from it. The driver reads it with `handoff.py route-refusal`. The writer's own work
order holds no `upstream:rows` block outside a fence, so the route printed is `driver`, whose `item
none` field says the driver performs the remedy. The remedy names the spec, so that act is one spawn
of `gov-spec-writer` on it.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `check_entry_points`, `render_spec_drift`, `read_spec_commit` | functions, `tools/roles/handoff.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `check_orienting_arm` | function, `tools/roles/render_agents.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `open` | framing field and return field | none |
| `framing:open` | block key | none |
| `input:spec-drift` | read key, its tag `field.input.spec-drift` derived from `READ_FAMILIES` | none |

Each new function carries a docstring whose first sentence is its purpose.

### What it does not check

- That an entry point is useful, or that the writer opened it. The tree check grades existence alone.
- That the writer read the drift block, or judged it well. A wrong pass reaches the builder, whose own
  divergence route still stands.
- A path the spec cites outside `### Files touched`. The writer reads the spec and can follow one.
- A commit that lands between the writer's render and the destination's spawn.
- A revision bumped with no design change, which hides older movement, or a design changed with no
  bump, which the spec format forbids.

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/roles_lib.py`
- `tools/roles/render_agents.py`
- `tools/roles/agents/gov-prompt-writer.agent.md`
- `tools/roles/SKILL.template.md`
- `tools/roles/README.md`
- `help/roles.md`
- `.claude/agents/gov-prompt-writer.md`
- `.claude/roles.json`
- `.claude/skills/build/SKILL.md`
- `memory/map/generated/symbols.json`
- `memory/builds/aCountedHours/BACKLOG.md`

The backlog gains one KEEP row for each ask that derives OPEN, 24 of them, PINNED 2026-12-22. No ask's status
changes. This unit is the build's last open one, so its CLOSED header closes the build, and the pre-commit
hook's check 9 refuses a closed build whose open asks carry no KEEP row. The commit also holds this unit's
ledger, its deviation records, its spec's status header, and each generated index that hook asks for.

dFurnishedOrders edits `tools/roles/handoff.py` and `tools/roles/roles_lib.py` on an unmerged branch.
The shared lines this unit edits there are one entry in each of `FRAMING_FIELDS`, `FRAME_BLOCK_SLOTS`,
`RENDER_FILLED_INPUTS` and `READ_FAMILIES`, one branch of `render_handoff` and one call of the entry
check. Everything else is new functions.

### Alternatives rejected

- **`open` typed `list`.** Unit 26 rejects that type for `spawn`, and its reason holds here.
  `population` is already a list written as `- ` lines of text, and `open` takes the same shape.
- **A whole-word search for the symbol.** It passes a name a comment still mentions after its
  definition is gone, which is the case the check exists for.
- **The unattended driver's `--path-tokens --files-touched`.** It is the shell reader of the same
  sub-head. One call took 3.7 seconds against 0.2 for `read_spec_writes`, PINNED 2026-12-22, and the
  roles kit requires the memory-tree kit and not the unattended one.
- **The renderer refusing a spec with a path gone.** A path can be gone because a sibling renamed it
  while the spec still holds. The brief gives the judgment to the writer.
- **`open` owed on every framing.** A destination handed no spec can have nothing in the tree to open
  first, and an owed field would then be filled with a guess.

## 5. Production-readiness checklist

- **security** — No new write path. Commit subjects are handed inside a fence no line can close, and
  entry paths reach git after `--` under `--literal-pathspecs`, never a shell. An entry's file is read
  only once git lists it, so no path outside the repository is opened.
- **perf / scale** — About two seconds at most per writer render with a spec, and one `git ls-files`
  call plus one parse per symbol-bearing file per `frame` call.
- **error / empty / loading states** — The §4 table: each unmeasured state is one stated line, and a
  zero is printed as a zero.
- **observability** — The drift block sits in the writer's committed handoff, so what the writer was
  told is on record beside what it returned.
- **risks** — A writer that over-refuses costs one spec turn. The role text says a commit that moved
  nothing the spec cites is no refusal, and AC8 watches a live one.
- **testing** — One arm, §7, each case seen red by the main loop.
- **migration** — None. A handoff rendered before this unit carries no drift block and stays valid.
- **user docs** — `help/roles.md`, step 5 of its task section, and the kit README.

## 6. Acceptance criteria

One probe observes AC1 to AC5, run from `tools/roles`: a Python call of
`render_agents.check_orienting_arm(state)` with `state = {"n": 0, "fail": []}`, which must end with an
empty `fail` and `n` above zero. It runs `handoff.main` in process over a fixture repository, because
unit 26's caller check refuses `frame` in a pass's shell.

- **AC1** — When `frame` is given a framing whose `open` holds a tracked path and a `<path>#<symbol>`
  its file defines, the destination's file holds one `### framing:open` block with both lines
  verbatim, after the last input block and before `### framing:no-stop`.
  Red when: `open` is missing from `FRAMING_FIELDS`, or its slot is not `material`.
- **AC2** — When `frame` is given `open` naming in turn an untracked path, a tracked directory, a symbol
  the file does not define, a symbol on a `.md` file, a line with no `- `, no entry, and thirteen
  entries, it exits 1 naming the entry or the count, and the build's `prompts/` folder is unchanged.
  With no `open` and a recorded `spec` it exits 1 naming `open`.
  Red when: `check_entry_points` returns `[]` for any one of them, or the `spec` condition is dropped.
- **AC3** — When `--framed-by` reads a return carrying the untracked path, the render exits 1 naming
  it. A return with no `open` renders as today, with no `### framing:open` block.
  Red when: the check sits on the `frame` route alone, or `open` is owed on both routes.
- **AC4** — When the writer is rendered with `--for` over a fixture spec at rev-2 declaring one path
  changed since, one deleted since, and one never made, `### input:spec-drift` lists the deletion under
  `gone since: 1`, the third under `absent then and now: 1`, and the later commits newest first. A
  later commit that rewrites only the spec's records region changes none of those lines.
  Red when: `read_spec_commit` answers the spec's last commit, which empties the commit list and
  moves the deleted path under `absent then and now`.
- **AC5** — When the fixture spec has no rev token, an uncommitted rev, or no `### Files touched`,
  `render_spec_drift` answers its `unmeasured — ` line and the render exits 0. With no memory-tree kit
  it answers the `unarmed — ` line. `--input spec-drift=x` exits 2.
  Red when: an unmeasured state prints a zero count, or refuses the render.
- **AC6** — When a probe reads `render_static_block` for `gov-prompt-writer` over the built kit, its
  byte count is at most the role's `budget`, 6144. `grep -c "twelve tool calls"
  .claude/agents/gov-prompt-writer.md` prints at least 1, and the same `grep` for `input:spec-drift`
  and for `producer` each prints at least 1.
  Red when: the body is appended to rather than rewritten, or the rendered agent file is stale.
  figure: 6144 is the role file's own `budget`, PINNED at base.
- **AC7** — When `grep -l "framing:open" help/roles.md tools/roles/README.md` runs, it prints both
  paths, and `grep -c "previous return" .claude/skills/build/SKILL.md` prints at least 1.
  Red when: a page still lists four framing blocks, or the Skill was not re-rendered.
- **AC8** — When the main loop spawns a real `gov-prompt-writer` for `gov-builder` over a scratch
  spec whose declared path was deleted after its rev was minted, the return is `outcome: refused` with
  `actor: producer` and a `remedy` naming that path, and `handoff.py route-refusal` prints a line
  opening `refusal — producer`.
  Red when: the writer frames the task, or refuses with another actor.
  cost: one medium-effort agent.
  permission: the main loop's own observation, since a unit pass spawns no agent.
  fixture: a scratch build folder the main loop makes and removes; the tree holds none today.

## 7. Gates

`memory hygiene` · `roles catalogue` · `roles render wiring` · `roles render selftest` · `roles adopter self-test` · `spawn-guard self-test` · `lexicon naming predicates` · `check-wiring self-test` · `recall floor` · `recall floor arms` · `unattended-build self-test` · `policy fixtures`

New arm: tools/roles/render_agents.py · covers AC1 AC2 AC3 · `check_orienting_arm`, the entry-point cases on both routes, staged by a `check_entry_points` returning `[]` · none
New arm: tools/roles/render_agents.py · covers AC4 AC5 · `check_orienting_arm`, the drift cases, staged by `read_spec_commit` answering the spec's last commit · none

No pass runs a suite. The main loop observes each arm red on its staged break and green restored.

## 8. Open questions

- **FACT-QUESTION · F1 — Which commit does "since the spec's last commit" start at?** Options: (a) the
  last commit that touched the spec file; (b) the commit that minted its current `rev-<N>`. The brief
  says the first in words. Every record bound to a unit re-renders the records region inside its spec,
  and a status flip rewrites its header, so (a) moves on commits that change no design. The spec format
  bumps the rev on any material change, so (b) is the last one that did. Probe: both starts over real
  specs, counting the commits each reports on the declared paths. It decides for (b) if any spec's
  count from (a) is lower than from (b), and for (a) if none is. Observation, 2026-12-22 at d6b74e25:
  over ten specs, five counted fewer from (a). `TOOL-dWellOiledMachine-1015` counted 0 against 4, so
  (a) would have called a moved spec clean. Liveness: the other five counted the same from both, so the
  probe can answer no.
  RESOLVED (agent, 2026-12-22): (b), the commit that minted the current revision.
  options: (b) > (a) · pick: (b) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft, from `2026-12-22-prompt-TOOL-aCountedHours-25-brief` item 3.
- rev-2 · 2026-12-22 · S7 · §4 The drift block, Files touched · folds four deviation records, with no design
  change:
  `2026-12-22-build-TOOL-aCountedHours-27-deviation-8` (an absolute word is no declared path),
  `2026-12-22-build-TOOL-aCountedHours-27-deviation-9` (arm 24's fixture lists an entry point),
  `2026-12-22-build-TOOL-aCountedHours-27-deviation-10` (the records in the commit),
  `2026-12-22-build-TOOL-aCountedHours-27-deviation-11` (the KEEP rows).

## 10. Reuse audit

No reuse scout record of aCountedHours exists: `house_index.py --slot` answered `not searched` for this
unit. No existing seam fits the entry-point check as a whole, and each half of it has one, named here
by path. The framing seam is `FRAMING_FIELDS` with `render_framing_blocks` in
`tools/roles/handoff.py`. The render-filled key follows `input:work-order` there. The declared paths
come from `read_spec_writes` in `tools/memory-tree/design_lib.py`, and the symbols from
`read_symbol_defs` in `tools/playbook/positional.py`, which was probed from the roles kit on
2026-12-22 and answered yes for `read_framing`, no for a planted name, and yes for one js and one sh
definition.

`measure_dossier_staleness` in `tools/codebase-map/map_lib.py` asks a near question of dossiers. It
answers fresh or stale, and the writer needs the commits and paths to judge, so it is not extended.
TOOL-dFurnishedOrders-1 plans to extract its rule for recalled records, which this unit does not touch.

`gotchas.py --for-paths` over the kit files selects `invariant-held-on-one-admission-path`, answered by
the one call site both routes share (AC3), and `vacuous-any-over-an-empty-input`, answered by refusing
an `open` with no entry (AC2).

Recall terms used: prompt-writer framing framed-by entry points read first stale spec files touched render work-order task-sha facts moved producer refusal
