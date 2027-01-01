#!/usr/bin/env python3
"""handoff.py — a role and one task's inputs, rendered into one hashed prompt file (TOOL-aOrientedCast-2).

    python handoff.py render --role <name> --build <slug> [--unit <id>] [--item <tag> [--allowance <path>]...]
                             [--card <path>]
                             [--input <key>=<value>]... [--upstream <rows file>] [--read <key>]...
                             [--for <role> [--unit <id>]... | --framed-by <agent id>]
                             [--out <path> | --stdout | --stand-in]
                             [--part full|task|pointer]
    python handoff.py facts --build <slug> [--unit <id>] --input <key>=<value>...
    python handoff.py harness-args <harness>
    python handoff.py stage-rows <harness>
    python handoff.py stage-efforts <workflow> [--model <id>]
    python handoff.py shape-digest <harness> <workflow> [--model <id>] [--json]
    python handoff.py role-efforts [--model <id>]
    python handoff.py check <file>
    python handoff.py frame <the prompt writer's own handoff> < <its framing, one JSON object>
    python handoff.py roster
    python handoff.py agents (--handoff <path> | --run <run-id>) [--session <file>] [--write]
    python handoff.py agents --run <run-id> [--session <file>] --json
    python handoff.py run-state --session <file> [--from <byte>]
    python handoff.py shape-line <head> --doc <path> [--field <name>=<value>]...
    python handoff.py check-return < <SubagentStop hook payload>
    python handoff.py check-return-file --role <slot> --file <return file> [--object]
    python handoff.py return-schema --role <slot> [--upstream <rows file>] [--part rows]
    python handoff.py owner-question --kind <fork|owner-gate|ratification|owner-write|refusal> [--build <slug>] [--session <sid>] [--since <utc>]
    python handoff.py route-refusal --return <return file> [--budget-spent]
    python handoff.py route-repair --return <return file> --build <slug> [--row <n> [--asks <file>] [--id <ask id> --filed <date>]]
    python handoff.py agent-return --agent <agent id> [--session <file>]
    python handoff.py send --to build:<slug>|unit:<id> --build <slug> --for <role> --input question=<file>
                           [--input goal|todo|route=<file>]...
    python handoff.py send --unit <id>

THE CATALOGUE `render`, `harness-args`, `stage-rows`, `stage-efforts`, `shape-digest`, `role-efforts` and `roster` read their roles and
workflow entries from is the COMPOSITION (TOOL-dBoundRoles-20 S3), `load_composition`: gov's roles and table with the overlay's `[[role]]` and
`[[workflow]]` rows at HEAD, through `roles_lib.build_roles` and `build_workflows`. `render` and
`--for` refuse a repository row, which carries no body, and `roster` marks one as `(repository)`.

`render` fills the work-order template, `templates/work-order.template.md` in this kit, whose slots are
`role`, `roles_lib.render_role`'s output, closing with the role's `## Never`, `## Ceiling` and `## Return`
sections, the ceiling's gate legs the merged grant, the role's `gates` field else the house file's
`[gates]` row (TOOL-dBoundRoles-2 S6, TOOL-dBoundRoles-21 S6), and its `## Trust` block under the policy keys
`roles.trust` and `roles.verifier-context` (TOOL-dFurnishedOrders-5), then a `### Drive` block holding the charter's drive lines for the
role where it has any (PLAY-dOrderedCharter-6); `opening`; `reads`, a block per input the role's `reads`
declares, in that order, then the optional `input:code` every role carries (PLAY-dOrderedCharter-27): the
text of the file `--input code=` names, measured against `memory.code-budget` by the load-set check; and
`practices`, a `### Practices at <step>` block
of one `- [<name>] <reach>` line per active practice reaching the step its workflow row names, the lines the
load-set check's run prints under `--reach` (PLAY-dOrderedCharter-21). A slot with nothing to fill leaves no line.
The charter's blocks ride once, in the role's agent file, never in the prompt; the render still grades the
role's `rules` tags, each library note printed on stderr as `handoff: note — ` (PLAY-dOrderedCharter-5 S3).
THE SINGLE CARRY (TOOL-dBoundRoles-15): the policy key `instructions.task-charter` selects whether a task
carries the charter blocks, read once per render through `roles_lib.read_policy_setting` and checked by
`roles_lib.check_single_carry` before any file is written. The harness kind is `static` where a file the
backend loads carries the charter at spawn, the agent file for a spawned type and the charter file for a
`--stand-in` or an `agent: false` render, which the main loop does; `inline` is a backend loading neither,
and only an `inline` task carries the blocks. Every route of today's one adapter is `static`, so
`when-not-static`, the default, puts no charter in any task, and `always` refuses with exit 1, naming the
key, the role and the file that carries its charter, since the charter would reach it twice. With no
policy kit the render prints one `instructions.task-charter unread` note and takes `when-not-static`.
THE HANDED POLICY KEYS (TOOL-dFreeFlow-13): each key of `roles_lib.HANDED_POLICY_KEYS` whose backticked
spelling the role's rendered text holds, as `roles_lib.scan_cited_keys` finds it and an overlay unit's text
included, is handed in the task as an authored `material` block, `### <key>`, a
blank line and the value `roles_lib.read_policy_setting` answers with its catalogue default, so a builder
rendered here finds the `build.divergence` value its text names. The block carries no fact line, so a policy
edit after the render refuses nothing at the spawn; with no policy kit no block is written; a refused read
refuses the render as the reader raises it. `render_policy_blocks` writes them, and the catalogue checker's
R17 grades the tuple against the citations of gov's own role text, found by the same function; a key an overlay
unit cites adds no member to the tuple, and one no route hands is a note there (TOOL-dGradedGrowth-2).
Where the playbook kit's document registry reads, each block sits in the envelope of its level
(PLAY-dOrderedCharter-5 S2), opened under its section's heading: the `## Role` body in the agent file's row,
level 5; first under `## Task` the practices block at level 0, doc `<charter>#practices-at-<step>` and the
charter row's direction; then the rest of the task at level 6, doc the prompt file's path. With no playbook
kit it renders unranked and prints one `envelope — unarmed` note; a registry that does not read refuses.
It writes the file under the build's `prompts/` folder, printing its repo-relative path; a derived name another
render took first is rendered again under the next number (TOOL-aSharpLatch-2). `--part task` prints
the marker line, a blank line and the `## Task` section instead; `--stdout` writes nothing and prints.
`--part pointer` writes the file and prints the two lines a direct spawn passes as its prompt (TOOL-aCountedHours-25):
the marker line and `render_pointer_prompt`'s line naming the file and where its task starts. With `--stdout`
it is a usage error, exit 2, since the line would name a file never written.
Outside `--stand-in` it prints one stderr line after the notes, `handoff: description — <name>`, the
spawn's name `<build> · <unit> · <workflow>`, the unit part left out with no `--unit`: the `Agent`
call passes it as `description`, and the hooks kit's spawn guard derives the same name and refuses
any other (TOOL-aOrientedCast-27). stdout is unchanged by it in every mode.
`--read <key>`, repeated, hands a memory record or `<key>#<tag>` section by key (TOOL-dTotalRecall-9 S8):
before anything is rendered the memory-tree kit's `gov_record.py budget` measures the set against
`memory.item-budget`, outside the load-set budget, and the work order's `### memory` slot carries a `reads:` list,
one key per line with its bytes and any `superseded-by` mark; its over-budget report prints as a note, and its refusal
refuses the render, exit 2, nothing written.
`--stand-in` declares that the main loop does the role's work itself, because its tool cannot spawn
a sub-agent (TOOL-aOrientedCast-19). First it reads the policy key `roles.no-spawn` through
`roles_lib.read_policy_setting` (TOOL-dBoundRoles-10 S4): `refuse` and the default `executor-role-session`
refuse with exit 1, writing nothing, the latter naming the `Agent` route and the executor role session
that is dWellOiledMachine's; `recorded-stand-in`, or no policy kit, goes on. Then it refuses with exit 1,
writing nothing, unless a valid row of
the owner's `<MEMORY_ROOT>/project/role-stand-in-waiver.txt` names the role and the build, and
otherwise writes the derived name with a `-stand-in` tail before `.md`, which the catalogue
checker's R15 joins with that row. It does not check that the tool truly cannot spawn, nor relax
any hook or gate.
The marker is `<!-- gov:handoff role=<slot> build=<slug> unit=<id|-> item=<tag|-> path=<rel> role-sha=<12hex>
task-sha=<12hex> -->` (TOOL-dBoundRoles-17 S1): `item=` names the item the work order was cut for, `--item`'s
tag in the `item.<step>.<name>` shape or `-` without it, a malformed tag refused with exit 1 writing nothing;
the shape is checked first. A marker written before `item=` still parses, every reader taking its fields
by group name.
THE WORK ORDER PER ITEM (TOOL-dBoundRoles-3): with `--item`, the render reads the item's declaration from the
loop kit, its `loop_lib.py declaration --item <tag> --json --root <the repository>` run in a subprocess under a
bound, the kit found by `resolve_kit_dir`, so the item is the repository's composed one (TOOL-dBoundRoles-91), and
refuses with exit 1, writing nothing, an item no composed row declares, a composition that refuses, one whose actor
names another slot than `--role`'s, `role:adopter.<name>` naming the slot `<name>`, and no loop kit. The task then closes, after the `reads` blocks, with
seven blocks, `roles_lib.WORK_ORDER_BLOCKS` and `roles_lib.WORK_ORDER_LAUNCH_BLOCKS`, in the frame's order:
`### item`, the tag, its step and its outcome set; `### inputs`,
each of the item's inputs handed as content under its own `### <field tag>` heading, its fact line two below
and its content fenced after it, an optional one the render cannot resolve named on the `Not supplied` line,
and an input the role's `reads` blocks already handed left out and named, in the item's order, on the one
``Handed above: `<key>`, `<key>`.`` line the block then opens with (TOOL-dFreeFlow-4 S5); `### allowance`, the path
prefixes `roles_lib.derive_allowance` gives the item's write class: none, the build's `spec/` or `reviews/`
folder, the memory root, or for a `product` item each path `--allowance` grants, which must sit under a
`ROUTED_PATHS` entry, a `product` item granted none refused, so pass the unit's `--dispatch --writes` set and
never the whole of `ROUTED_PATHS`; `### script` and `### allow`, the harness script the item's act calls and the
shell commands it may run, one `- <entry>` line each, `none` where the item declares none, which show what the
act's named call enforces and grant nothing (TOOL-dWellOiledMachine-1001); `### return`, the item's resolved
return; and `### witness`, its witness class and `by`. All seven sit inside `## Task`, so `task-sha` covers
them. `--allowance` without `--item`
refuses. The hooks kit's spawn guard admits such a work order only in a session whose card routes its unit.
A research return names the work order it answers on a `**Answers:** <path> task-sha=<12hex>` line,
`roles_lib.derive_answers_value`'s value, which the catalogue checker's R16 grades.
THE PROMPT WRITER'S CYCLE (TOOL-dBoundRoles-4): render `gov-prompt-writer` with `--for <role>`, spawn it, and it
runs `frame` itself, below; the fallback renders the role with `--framed-by <its agent id>`. `--for` fills
`input:work-order`, which no `--input` supplies (`INPUT_NAMES` leaves it out), with `render_for_work_order`'s content: the role's `## Role`
and `## Task` sections as this render composes them for it, unranked, from the same build, unit, card, the
inputs that role reads, rows file, item and allowance, and with no `--item` its `### allowance` and its
`### return` template after them; the inputs and the rows file the role reads are admitted beside the prompt
writer's own, `--allowance` too, and the prompt writer's marker carries `item=-`. A role reading
`input:work-order` rendered with no `--for` refuses naming it; `--for` on a role not reading it is a usage
error. `--framed-by` reads the prompt writer's return off its own transcript, `read_framing`, and refuses with
exit 1, writing nothing, naming each failed condition: an id off `PATH_ID_RE`, no session, no
`agent-<id>.jsonl` in its `subagents` folder, a `.meta.json` type other than `gov-prompt-writer`, a first record
opening with no marker of a `gov-prompt-writer` work order of this build, no return text (a `SubagentHandback`
message counting as the agent's last assistant text, TOOL-dQuickFold-3), a return
`roles_lib.check_return` refuses, an outcome other than `framed`, a return written as `key: value` lines holding
a line that belongs to no field, each named by its number (TOOL-dUncutBrief-2), and a return lacking `job` or
`nostop`. A framing field of such a return holds every line up to the next field, `roles_lib.extract_return_object`'s
read. The task's `reads` fill then carries `render_framing_blocks`: `### framing:job`, `### framing:open`,
`### framing:population`, `### framing:added` and `### framing:no-stop`, one per field the return carries, each
verbatim, the first closing with `Framed by: <the prompt writer's prompt path> task-sha=<12hex>`, inside the bytes `task-sha`
covers. The prompt writer's own task is framed by no prompt writer: `--framed-by` on it and `--for` naming it
refuse.
THE FRAME VERB (TOOL-aCountedHours-26): a `--for` render closes the prompt writer's task with `### destination`,
`derive_destination_args`' value as one line of ASCII JSON, the arguments its `input:work-order` was rendered from,
then the command to run, both inside the bytes the task-sha covers. `frame <that prompt file>` reads the framing on
stdin, renders the role with those arguments, build and unit off the marker, writes its file and prints the two
`--part pointer` lines, the notes and the `description —` line on stderr. It refuses with exit 1, writing nothing, a
file `check_handoff` refuses, one that is no prompt writer's or sits outside its build's `prompts/` folder, one with
no single `### destination` block, a framing `check_framing_return` refuses, the rule `--framed-by` applies, a
population past `roles_lib.FRAME_LIST_BOUND`, which the prompt writer returns for the `--framed-by` route instead,
and whatever the role's own render refuses, a refused `--read` set with exit 2. The hooks kit's scratch guard admits
the verb from a `gov-prompt-writer` agent alone, since this script cannot see who runs it.
THE ENTRY POINTS AND THE DRIFT BLOCK (TOOL-aCountedHours-27): the framing's `open` lists what the role opens first,
`- <path>` or `- <path>#<symbol>` a line. On both routes `check_entry_points` refuses, exit 1, a path git does not
track, a symbol the file does not define, any other line, and none or more than `roles_lib.FRAME_LIST_BOUND` of them;
`frame` refuses a framing with no `open` where the recorded arguments hold a `spec`, and `--framed-by` admits one.
A `--for` render given `--input spec=` also fills `input:spec-drift`, which no `--input` supplies, where the role
`--for` names writes `product` and for no other, so the spec writer sent to repair a stale spec is framed without it
(TOOL-aCountedHours-30). Its text is `render_spec_drift`'s: the paths under the spec's `### Files touched` gone since
the commit that minted its current revision, those absent then and now, and the commits since that touch one, then
the spec's own unit's commits and the paths they deleted, set apart as no staleness. Where that cannot be measured
the text is one `unarmed — ` or `unmeasured — ` line and the render goes on. The renderer judges none of it: the
prompt writer returns a stale spec as a refusal by `producer`.
THE BATCH (TOOL-dFurnishedOrders-2): under the policy key `prompts.batch` at `per-batch`, its default, `--for <role>`
with `--unit` given several times hands one `### input:work-order:<unit id>` block per unit, each the content above for
that unit, its spec found by `resolve_unit_spec`, in one work order whose marker carries `unit=-`. `check_batch_bound`
refuses one under `per-task` or with no policy kit, with no `--item`, beside `--input spec=`, of a role the item does not
seat, or of more units than `runtime.agents-in-flight`, and where no loop kit or no limit answers. The prompt writer
returns `tasks`, one `{"unit", "job", "nostop"[, "population"][, "added"]}` per unit; `--framed-by` with one `--unit` of the
batch places that unit's entry, once every entry passes `lib.check_return` over the batch and the authored-line rule.
THE FRAME (TOOL-dBoundRoles-23): every block of the `reads` fill carries a slot of `roles_lib.FRAME_SLOTS`,
`FRAME_BLOCK_SLOTS` naming each fixed block's, and `roles_lib.derive_frame` sorts the fill by them, stably:
`role` (`### item`, `### framing:job`), `material` (the `reads` blocks, `### inputs`, `### framing:open`), `boundaries`
(`### allowance`, `### script`, `### allow`, `### bug-classes`, `### instructions`), `population`
(`### framing:population`), `upstream` (`### upstream:rows`), `contract`
(`### row contract`, with a population, then `### return-schema`), `added`, `no-stop`, then `return` (`### return`, `### witness`)
last; a slot with no block renders nothing. Every order rendered for a unit carries `### bug-classes`
(TOOL-dFurnishedOrders-4), `roles_lib.render_slot`'s block over the classes the handed spec names under its
`### Bug classes`, or, in a `gov-spec-writer` order handed no spec, over those the unit's newest scout record names
(TOOL-dIndexedDesign-14): `filled` with the memory-tree kit's `gotchas.py --for-names` checklist, `searched-empty`
where neither names one, `not-installed: <fallback>` with no such kit; a name that kit refuses is exit 1, writing
nothing. An item's order closes the slot with `### instructions`
(TOOL-dFurnishedOrders-18), the instruction units the order's feature tags add to the role's load set, as
`instructions.slices` says. THE MATERIAL SLOTS (TOOL-dFurnishedOrders-11): every order closes its material
with `### memory`, the `--read` list, and `### code-notes`, the bundles of the order's feature tags as
`annotations.delivery` says, `off` leaving the block out (TOOL-dFurnishedOrders-18), then, for a role whose
`writes` is `product`, `### legacy`, the rows each baseline ledger tolerates under the item's seed, within `retrofit.slot-bytes`; the reuse scout's opens
it with `### house-index`, as `roles.orientation.house-index` says. After them come `### map`, for the roles
`memory.project-map` names (TOOL-dFurnishedOrders-12), and `### code`, for those `memory.code-roles` names
(TOOL-dFurnishedOrders-17): the ranges and names around the item's seed, within `memory.code-budget`; last, in every
item's order, `### problems` (TOOL-dFurnishedOrders-20): the rows the unattended driver's `--problems-for` prints for
the seed, read from the remote at this render and in a handed fence, each `problem#<id>` answered in the return as an
upstream row is. Each is `roles_lib.render_slot`'s block, so an absent source is a state with its reason and never a
missing block. A population lists at most `roles_lib.FRAME_LIST_BOUND` entries,
its lines opening with `- `, then `… and <n> more; the full list is <the prompt writer's transcript>`. An
item's `### return` states `<field>: at most <n> entries` for each `list` field, `n` the population's entry
count or the bound, which `roles_lib.check_return` reads back; with rows handed, it restates
`UPSTREAM_CONTRACT`. `--item` with `--framed-by` refuses a framing carrying no `population`, naming
`framing:population`: no item hands a population lister, so the prompt writer's needs-then-sketch steps are
the population.
THE RETURN SCHEMA (TOOL-dFurnishedOrders-19): every order closes its contract with `### return-schema`, the JSON
Schema `roles_lib.render_return_schema` renders for the role's return over the ids of the rows this order hands, its
problems' included, as one fenced `json` line inside the bytes the task-sha covers: `establishes`, the rows the return declares for the
orders after it, and with rows handed `upstream`, each handed id an allowed value answered once, both shared by every
outcome; then one branch per outcome, the template's and each arm's (TOOL-dFurnishedOrders-24). `return-schema`
prints the same schema for a caller composing no order, as one JSON line, and with `--part rows` its `establishes`
and `upstream` properties alone, the unit harness's `returnRows`; its `--upstream` is read as `render`'s is, and a
line of either file that is no `<upstream item>#<row id> · <kind> · <text>` row refuses naming it, exit 1.
`roles_lib.check_return` grades a direct return against the order's own block, so a handed row dropped, invented or
doubled is a defect `check-return` sends back.
The marker carries two hashes, each the first 12 hex digits of the SHA-256 of one section's bytes
with CRLF folded to LF: `## Role` up to the byte before the `## Task` line, and `## Task` to the end
of the file. `check` re-derives both and compares the marker's `path` with the file's own, and for a
marker whose `item=` is a tag refuses a task missing any of the five blocks of `WORK_ORDER_BLOCKS`, naming it,
and never one missing `### script` or `### allow`, which an older work order lacks; then every
envelope opened must close, and the levels must never decrease down each part, `## Role` and `## Task`,
each failure naming the envelope; it prints each part's levels in order, or `unranked` for a file holding
no envelope, which passes (PLAY-dOrderedCharter-5 S4).
`harness-args` prints, as one line of sorted JSON, the union of the stage maps, `key → role` of each
`[[workflow.stages]]` row, of every workflow whose harness names that script. `handoff.py stage-rows <harness>`
prints, as one line of sorted JSON keyed by workflow name and never unioned, each such workflow's
own `driver`, its `order` from the loop definition (`null` where it places none) and its `keys`, each stage
key's `role`, `fan` and `cap` with its kind row's defaults applied, `null` where neither gives one; the two
verbs share one harness selector, `derive_harness_workflows` (TOOL-dWellOiledMachine-975). `stage-efforts`
prints, the same way, the reasoning effort resolved for every stage row of ONE workflow: a harness
call passes it as its `efforts` argument (TOOL-aOrientedCast-10). The order is TOOL-dBoundRoles-21's
with TOOL-dBoundRoles-22's step: the policy keys `roles.effort.<workflow>.<stage>`,
`roles.effort.<role>` and `roles.effort.default` of the working directory's repository, then
`house/policy.toml` where present, then the stage row's `effort`, then the role's declared `effort`.
`role-efforts` prints, the same way,
the level of every role whose `agent` is true, and a direct spawn passes its role's value. With
`--model <id>` the two verbs resolve the levels the policy's profiles give that model id; without
the flag, or for an id no profile matches, they resolve the default tables, so `stage-efforts`
with no flag prints what it printed before the flag existed, and each `role-efforts` value is that
role's rendered `effort:` line (TOOL-aProfiledEffort-2). `shape-digest <harness> <workflow>` prints the
workflow's resolved shape as 12 hex, `derive_section_sha` of the sorted compact JSON `{"efforts": E, "fan": F,
"roles": R}`: `R` what `harness-args <harness>` prints, `E` what `stage-efforts <workflow>` prints, `--model`
passed through, and `F` each stage key's `fan` from `derive_stage_rows`, the row's own else its kind row's,
`null` where neither gives one; `--json` prints `{"shape": <hex>, "shape-parts": <that JSON>}` instead. An
`experiment` entry's JSON adds `"experiment": {"cases", "fan", "reruns", "variants"}`, `cases` the blob id of
its table's cases file at HEAD (TOOL-dWellOiledMachine-30 S1). It
exits 1 where the workflow is no entry the harness serves (TOOL-dWellOiledMachine-19 S1). `roster` prints the charter's roles
section, one line per role, ``- `<slot>`: <description> <when>. Output: <output>.``, where `<when>`
is `Optional` for a `mandatory` of `no`, `Optional, <text>` for `no — <text>`, else `Mandatory
<value>`, `{{MEMORY_ROOT}}` is the conf's value, and the order is the workflow table's; a line past
200 characters, a missing key or an empty catalogue refuses with nothing printed. It reads no
charter (TOOL-aOrientedCast-17).

`agent-return --agent <id>` prints one JSON object, `{"agent", "type", "text"}`: the agent's id, its
`.meta.json` `agentType` and its last assistant text, a `SubagentHandback` message counting as that text
(TOOL-dQuickFold-3), its transcript `subagents/agent-<id>.jsonl` beside the
session `agents` finds, the id reaching a path only in `PATH_ID_RE`'s shape; exit 1 naming the id, the
session or the transcript it does not find (TOOL-dBoundRoles-43 S56). The loop kit's `placement.py place
--agent` runs it, so a placement is bound to the orientation scout's own words.

`agents` prints the governing doc's `agent` line for each agent its selector names, then its
`returned` line once it has returned, each shape read from the doc's micro-format fence and filled
by placeholder name from the session's own records and the role index; a field
nothing answers prints `unknown` (TOOL-aOrientedCast-20). `--handoff` names a direct spawn, every
`Agent` call whose prompt opens with the file's marker line as the hooks kit's spawn guard reads it,
through `roles_lib.extract_prompt_marker` (TOOL-aOrientedCast-25); `--run` a harness run, one agent
per `started` entry of its journal. The session is `--session`, else the transcript
CLAUDE_CODE_SESSION_ID names. A harness agent's unit is the one unit id its journal label names, else
the label (TOOL-aOrientedCast-27). With `--write`, each line holding no `unknown` is added, once, to the
build's one `<MEMORY_ROOT>/builds/<build>/build/*-agent-ledger.md`, its prompt link re-rooted at
that folder; without it nothing is written and one note names the held lines and `--write`, so a
mid-pass call leaves the tree as it found it. Pass `--write` only at a bookkeeping step, when no
pass is running. A `returned` line's outcome closes with ` + notice <class> <label>,<label>` for each
class of harness notice its agent's return carried, the injection guard's match and the agent's failed
MCP servers, as the run-log kit's `runlog.py notices` admits them under the policy key `notices.record`,
whose default `none` adds nothing (TOOL-dFurnishedOrders-3 S4); where that verb cannot be run or
refuses, no suffix is written and one `notices unread` note says why. `--write` also adds, once per agent and
class, a returned agent's rows to the build's one `*-role-metrics.tsv` beside the ledger, `role`, `item`,
`task-sha`, `agent`, `class` and `count` tab-separated: its tool calls by orientation class, as the run-log kit's
`runlog.py orientation` counts them, its answered calls by the hook's verdict, and its security and failure
notices. A source not read for an agent writes none of its rows, so a missing row is never a zero, and says why in
a note, but for a `notices.record` of `none` or an agent with no transcript file; a role and item the loop kit's matrix does not join is written
and noted `off-matrix` (TOOL-dFurnishedOrders-10). The session's parsed calls are
kept in one record per session file under
`<git-common-dir>/handoff-calls/`, keyed by this file's sha256, the file's resolved path and the
sha256 of the bytes it consumed, so a later call parses only the lines appended since; any other
record is a miss and a read from byte 0, and deleting the folder clears it (TOOL-aTrimmedWait-7).
`agents --run <run-id> --json` prints instead one line of sorted JSON per started agent, in journal
order, `{"id", "label", "type", "effort", "tokens"}`: the journal's label and the transcript's fields as
read, `tokens` the integer and never its rendered text, each `null` where its record holds none
(TOOL-dWellOiledMachine-975). The text and JSON forms read one walk, `load_run_agents`. It reads no
conf, charter or role index, writes nothing, and refuses `--handoff` and `--write`.
`handoff.py shape-line <head> --doc <path> --field <name>=<value>...` prints one line of the micro-format fence of
the doc at `--doc`, a relative path opened against the working directory: the shape whose head keyword is `<head>`,
filled through `render_shape_line` from the `--field` values, each name spelled as between the angle brackets, the
line's `- ` marker kept, written as UTF-8 bytes (TOOL-dWellOiledMachine-991). An optional `[ · …]` group,
`SHAPE_GROUP_RE`, prints with its brackets cut when every field in it is given, and is cut whole when none is or it
holds no field. It reads no repository, conf, charter or role index, and writes nothing.
`handoff.py run-state --session <file>` prints one line of sorted JSON per `Workflow` call of the session,
in call order, `{"id", "notified", "run", "status"}`: the call's tool-use id, its result's `runId` (`null`
where it is no string), whether a `<task-notification>` names the id, and that notification's `<status>`,
`null` where none arrived or it carries none; a notified run has ended. Its last line is `{"offset": <n>}`,
the end of the last complete line within the file's size read at the start, so an unterminated line is
read whole next time. `--from <byte>`, a line start (0, or a byte at most the size whose preceding byte is
a line feed), prints only the calls whose call, result or notification sits in a complete line from it on,
each with its whole-file values (TOOL-dWellOiledMachine-982). It reads the whole file through the same
`handoff-calls` record as `agents`, and no conf, charter or role index.

`check-return` is the direct route's return check (TOOL-dBoundRoles-5 S2, S3), run by the `SubagentStop`
hook `return-check.sh` with the hook payload on stdin. It grades a direct spawn's return only, by a route
test run first, before the role is loaded or any record is read (TOOL-dBoundRoles-39 S1): the payload's
`agent_transcript_path`, separators folded to `/`, holds no `/subagents/workflows/` pair, the harness
layout, and that transcript's first `user` record opens with a marker line `roles_lib.extract_prompt_marker`
parses. Any other stop, a harness stage's whose return its stage schema grades, a stop with no transcript
path or an unreadable first record included, exits 0 printing nothing and writing no record, so it never
reaches the retry count. Its role is the payload's `agent_type`, an `agent`-true slot of
`roles_lib.load_roles`; a payload naming none prints nothing. Its return is the payload's
`last_assistant_message`, else the last assistant text of that transcript, a `SubagentHandback` message
counting as it, and its work order the
marker the route test read.
`roles_lib.check_return` grades the return; on defects, while the attempts recorded for the agent are
fewer than the policy key `roles.retries`, read by `roles_lib.read_policy_setting` with its catalogue
default, it prints `{"decision": "block", "reason": …}`, the reason naming every defect, the role's
template and the order to return one corrected `json` block; once they reach it, it prints nothing and
one stderr witness line. The record `<git common dir>/return-check/<agent_id>.json`, the id admitted
only in `PATH_ID_RE`'s shape, is rewritten on every checked stop with `attempts`, `valid` and
`defects`: the witness the driver reads, since a stop hook's exit code is none. It exits 0 on every
path, a role file that does not parse, an unreadable transcript and an id off the shape included, so a
broken check never blocks a stop.

`check-return-file` is the same check read from a file (TOOL-dBoundRoles-12 S2, S3), for a caller in another
kit, which runs it as a subprocess since a kit imports no sibling kit: the loop kit's `placement.py place
--return` runs it with `--role gov-orienter` before it reads a key. It prints each line of
`roles_lib.check_return(<slot>, <the file's text>)`, handed as its work order the pair a well-formed `answers`
names, so a JSON return may carry the field, then the answered work order's: the return's `answers`
value, read off the return object as `check_return` reads it, must name a file under the repository root
whose first marker line outside a fence, `roles_lib.MARKER_RE`'s, carries `role=<slot>`. A return naming no
work order, an answered file that does not read or carries no marker, and one answering another role's work
order each print one `answers — ` line naming what was found, so no other role's return and no text a driver
typed passes as the slot's. A relative `--file` is read from the repository root. Exit 0 printing nothing
for a return passing both, 1 with a line per defect, an unreadable return file one, and 2 on a slot the
catalogue lacks or outside a repository. A return is `key: value` lines or one JSON object, fenced or the whole
text, and a sent-back one is the JSON: with `--object` (TOOL-dBoundRoles-89 S3), exit 0 prints that object on one
line where the return is JSON and nothing where it is lines, the object `roles_lib.extract_return_object`'s over
the very text graded, so a caller reads the shape the check read; an object holding text UTF-8 cannot write, a
lone surrogate, exits 2.

`send` hands work to another session as one mailbox message of kind `intake` (TOOL-dWellOiledMachine-42 S3),
where a retired role once wrote a prose prompt. Its body is one `for: <role>` line, the role the receiving driver
frames the work order for, then each `--input` given, `question` required, then `goal`, `todo` and `route`, as a
`<name>:` line and the text of the file it names. It posts through the unattended kit's `--mail post <--build's
slug> --to <recipient> --kind intake --subject <the question's first line>`, the kit found by `resolve_kit_dir`
and run under `MAIL_BOUND_S`, and prints `handoff — sent · intake · <message id> · <to>`, exit 0; any other
outcome relays the writer's lines and exit, so a recipient it refuses prints its `mail — refused · recipient`
line. `--to` takes `build:<slug>` or `unit:<id>` (§8 F4), the forms the receiving driver's boundary read
surfaces; a `node:` or `project` recipient is refused here. The receiving driver renders the work order with
`render --role gov-prompt-writer --for <the for: line's role> --input question=<the body>`, then the role with
`--framed-by`. `send --unit <id>` is refused, exit 1, printing `handoff — refused · a unit is offered:
unit_holder.py offer <slug> <id> --to <target>`: a unit's work moves by the runtime kit's offer, never as a
message. It reads no conf, charter or role index; whether `--for` names a role of the receiving catalogue is
the receiving render's refusal.

`route-refusal` is the driver's door to the outcome table (TOOL-dBoundRoles-26 S3, S4). It reads the return in
`--return`'s file, a relative path read from the repository root, as a refusal: its `outcome` the refusal arm's,
`roles_lib.load_refusal_arm`'s `refused`, and its `rule`, `remedy` and `actor` passing
`roles_lib.check_refusal_arm`. It prints one line, `refusal — <actor> · route <route> · re-offer
<bounded|never>`, then the route's own fields, from `roles_lib.resolve_refusal_route`: `self` is `route retry ·
re-offer bounded` with the `roles.retries` bound and the role; `producer` is `route route-back · re-offer never ·
item <tag>`, the item of the first upstream row of the work order the return's `answers` names, and with no
such item `route driver`, its `item none — ` field saying why; `driver` is `route driver`; `owner` is `route
owner` with the owner-question reader's answer for the kind `refusal`, the owner away, and with
`--budget-spent`, the build's rework budget spent as the loop kit's `budget.py` states it, an answer of
`best-effort-recorded` is `choose-ending · endings park-item > park-build > stop-run`; `build:<slug>` is `route
ask build:<slug>`. Every route but `retry` re-offers `never`, and each line closes with `build <slug>`, the
answered marker's or `-`, and the rework draw the caller is to make. It performs no remedy, and its one write is
the draw of a return the refusal breaker ended (TOOL-dWellOiledMachine-1006): where the return's `breaker` reads
`open`, it runs the loop kit's `budget.py draw --build <build> --cause re-dispatch --item <item>` once, the build
and item the answered marker's, `run_breaker_draw`, and its line then closes `draw none · budget drawn`, or over a
spent budget, the route resolved as under `--budget-spent`, `draw none · budget exhausted`. What `budget.py` prints
goes to stderr. A second run over one such return draws a second time. Exit 0 printing the line, 1 with one line per
defect for a return that does not read or is no valid refusal, and 2, naming it and printing no route, where the arm
or a reader the route asks refuses, or a breaker's return answers no work order, its marker names no build or no
item, no loop kit resolves, or the draw is refused or does not answer.

`route-repair` routes each repair of a handed fact a return declares (TOOL-dFurnishedOrders-7), the driver's
`--repaired` its caller. A repair is a `contradicted` return's three fields or a `repair` row of its `establishes`,
each read by `roles_lib.parse_repair_line`; two saying the same are one. It prints one JSON line per repair, `{n, actor, route,
reoffer, fields, producer, family, handed, read}`: the route `roles_lib.derive_repair_route` gives the value of
`roles.on-contradiction`, `repair-and-record` where no policy kit answers, `fields` the outcome table's own; `producer`
the build `roles_lib.derive_repair_producer` names, the answered work order's build, else `--build`, for a key under no
build folder; and `family` the first of the roster the memory-tree kit's `gen_build_index.py --print-front-matter`
derives for it, `null` on a route that files nothing. With `--row <n>` it prints for repair `n` one line instead, `new - <claimant key>`,
`reused <ask id> <claimant key>` where an open ask of `--asks`, the producer's `--asks --json` listing, repairs the same `handed`
key with the same found line, or `against <ask id> <claimant key>` where one repairs it with another; the claimant
key is twelve hex digits of the repair's three fields. With `--id` and `--filed` too it prints the ask's three
rows, the ask, its SEV and its KEEP, rendered by the memory-tree kit's `backlog.py render --json`: the ask's `seen` is
the return, so a return outside the repository is refused; its `data` holds the two keys, and the ` stale=` mark
the answered work order hands the fact with; and against an open ask it carries both found lines and both `read=`
keys. It writes nothing. A return with no repair prints nothing, exit 0; one that does not read, a malformed repair,
an unknown policy value or a producer with no roster family is one line naming it, exit 1.

Sources, by key family: `task:` the card's `## task` field, read by the kickoff checker's grammar
(stated above its `check_card_task`, and ported here because that one is shell) under the labels
that checker's `--task-skeleton` prints, so a skeleton that does not yield eight refuses; `card:` the lines
under the card's last `## <heading>`; `brief:` the `### <sub-head>` under the brief record's
`## The brief`, and `brief:prompt` that record's `## The prompt` section; `input:` the `--input`
argument; `upstream:rows` the rows file `--upstream` names, the loop kit's `upstream.py rows` output,
then `UPSTREAM_CONTRACT`, the line every row id is answered by, an empty file supplying nothing
(TOOL-dDeclaredLoop-29); a rule tag the governing doc's practices. The card is `--card`, else the file the
kickoff checker's `--card --path` prints for CLAUDE_CODE_SESSION_ID, so the card's location stays
that checker's rule. A required key resolving to nothing, an empty value or a placeholder refuses
and writes nothing; an optional one is named on the `Not supplied` line. A relative path
given to `--card`, `--out`, an `--input`, `--upstream` or `check` is read from the repository root.

Every value is handed as content (TOOL-dBoundRoles-13), but what `roles.handoff-inputs = "reference"` hands by
reference, below: its block opens with a fact line,
`<!-- gov:fact key=<key> class=<class> -->`, `roles_lib.FACT_RE`'s grammar, then the content inside a fence of
backticks one longer than its longest backtick run and at least three, `roles_lib.render_handed_fence`'s, so a
fact or marker line the content quotes is content to every reader, each of which walks
`roles_lib.read_unfenced_lines` (TOOL-dBoundRoles-38); a task section whose walk reads a block's first line
inside a fence, a handed block's heading or fact line inside one or its content outside its own, or ends
inside one, refuses, naming the block and the line, and writes nothing (`roles_lib.check_block_fences`,
TOOL-dBoundRoles-48, and `roles_lib.check_open_fence`). A typed input, `TYPED_INPUTS`, is authored text and
is written unfenced: a line of it that reads as a heading, a fact line, a marker line or a `Framed by:`
line, or a fence it never closes, refuses naming `input:<name>` and the line (TOOL-dBoundRoles-45). The key is
`roles_lib.derive_fact_key`'s: `record:<path>@<sha12>` for `input:spec`, `input:prompt`, a brief value and the
`upstream:rows` file, `record:card/<session id>` for a card value (a `--card` inside the repository keys by
its own path, else `card/<stem>`), `blob:<path>@<blob12>:1-<n>` for `input:code`, and `cmd:<argv12>:<out12>`
over the fixed argv `--input`, NUL, `<name>` for a typed argument; the class is `roles_lib.derive_fact_class`'s,
so no agent types one. A `record:` fact of class `claimed` whose file is older than a source it cites carries
` stale=<source path>@<blob12>` after the class, `@absent` where HEAD holds no such source (TOOL-dFurnishedOrders-1
S6): the codebase-map kit's `map_diff.py --stale-records` answers it, run once per render under CHECKER_BOUND_S, and
where that kit, the run or the answer fails a `recall unchecked: <why>` note says so and each such fact, the card's
aside, carries ` stale=unchecked` (TOOL-dFurnishedOrders-29 S23). The hooks kit's spawn guard
re-derives each `blob:` and `record:` key at the spawn and
refuses a moved one. `facts` prints, as one line of JSON, the list `[{name, key, class, text}]` of each
`--input` as `render` hands it, refusing as it refuses; a caller that cannot spawn through the guard, the
unit harness's caller, passes it on.
THE HANDOFF BY REFERENCE (TOOL-dFreeFlow-4): the policy key `roles.handoff-inputs`, read once per `render` and
once per `facts` by `read_handoff_mode` through `roles_lib.read_policy_setting` with its catalogue default, None
reading `reference` and any value but `reference` or `content` refused naming the key. Under `reference`, the
default, `input:spec` and `input:prompt` keep their `record:` fact line and hand, inside the fence, the one
`render_reference_line`, `Handed by reference, not copied: read <path> whole before you act on it; the fact key
above names the blob it was cut at.`, no line of the file; `derive_input_facts` makes that cut for both verbs.
The card is neither copied nor pinned: no key is cut from it, the task carries no `## Card` block, `card:route` is
`render_route_line`'s `build <slug> · unit <unit|-> · spec <path|->`, card or no card, and any other `card:` or
`task:` value the card holds is one line naming the section or field and the card's path; each is authored text
with no fact line, and the card is resolved only where such a key needs its path. `brief:` keys, `input:code`,
`upstream:rows` and `input:work-order` are handed as content under both values. Under `content` every value is
handed as content, as before the key. What `reference` does not check: that the role reads the file its
reference line names, that the file is unchanged between the spawn and that read, which on the harness route no
spawn guard re-cuts, and that a pointer line's card still holds the section when the role reads it.

THE REPAIR'S CARRY (TOOL-dFurnishedOrders-14): each open ask whose `data` opens `handed=`, the repair `--repaired`
files, read once per `render` through the memory-tree kit's `gen_build_index.py --asks --json` (`read_open_repairs`),
is handed in every work order that cuts the fact it repairs (`derive_repair_carry`), once each: in place of a `blob:`
excerpt whose key is the repair's own, else after the block of a wider excerpt at the same blob, or of the record or
other value handed whole, as a `### repair:<ask id>` block. Its fact line is keyed by the ask's last `read=` key and is
always `claimed`, with ` stale=<path>@<blob12|absent>` where that source moved since, and its fenced body is `handed <key> ·
found <line> · ask <id>`. An ask that closes ends it. Where the verb does not answer, or its rows hold no `data`,
nothing is carried and one `repairs unread: <why>` note says so. `facts` carries none.

Exit 0 on success, 1 on a refusal naming its key, file, role or missing waiver row, 2 on usage or an unarmed
environment: no repository, no MEMORY_ROOT, no CHARTER (`roster`, `facts` and `route-repair` need none). `agents` exits 1
on no marker in the handoff, no matching call, no run journal, a missing shape, an underived
placeholder, or two ledgers or two metrics files in one build, and 2 with no session file or role index as well; its `--json`
form exits 1 on no run journal and 2 with no session file or with `--handoff` or `--write`. `run-state`
exits 1 on a `--from` that is no line start, naming it, and 2 with no session file or no `--session`. `stage-rows`
exits 1 when no workflow's harness is the script, naming it, or when no loop kit places the workflows.
`shape-line` exits 2, printing nothing on stdout, on a doc that does not read, a doc with no fence, an undefined
head, a field the shape does not name, a group given in part and a field outside every group left out, each
naming it; a `--field` with no `=`, an empty name or value, or a name given twice is a usage error, exit 2.

WHAT THIS DOES NOT CHECK: whether a card or brief value says anything true, since a value present,
single and not a placeholder is copied verbatim; whether a rendered role is current against the
catalogue, since `check` hashes the file's own bytes and nothing more; and whether a secret sits in
a card or a brief, which the charter's `[security]` rule guards and this script does not. For
`agents`: the transcript format is no contract, so a renamed field reads as `unknown`, and as `null`
under `--json`; an `effort`
or a `model` is what the transcript records, not proved to be what the API applied; an effort no
transcript record carries prints `unknown`, never the agent type's `effort:` line, which is the
default tables' level and not the level a profile dispatched (TOOL-aProfiledEffort-4); a file written
through Bash is not counted as written; the session read may not be the one the build ran in; and
a ledger line edited by hand passes, since nothing re-derives the ledger; a `handoff-calls` record
forged with a matching prefix and parser hash is trusted as the transcript's own lines are, and a
transcript rewritten so its consumed bytes keep their sha256 resumes from the stale record.
For `--model`: the id is not checked to be the model the session or the spawned agent runs, since
the caller types it, and an id no profile matches answers the default levels with no note. For
`--allowance`: that a granted path exists or is the unit's dispatched write set, since the caller passes it,
so a caller granting a whole `ROUTED_PATHS` entry is admitted. For `--framed-by`: whether the framing says
anything the work order supports, a heading, fact or marker line inside a framing field, which only the fence
walk reads, and whether the session read is the one that spawned the prompt writer. For `frame`: who ran it, which
the hooks kit reads, and that a source is unchanged since the prompt writer's render, whose facts it cuts again. For
`open`: that an entry point is useful or was opened. For `input:spec-drift`: that the prompt writer read it or judged
it well, and a commit landing after the render. For `check-return-file`:
that the return's `task-sha` is the answered marker's, and that the agent which wrote the file was spawned
from the work order it names, since the file carries no transcript. For `route-refusal`: that the actor a
refusal names can truly perform its remedy, which its writer declares, that `--budget-spent` is true of the
build, which the driver reads, and that the work order's upstream rows are current. For `stage-rows`: that a
row's `fan` or `cap` is a valid value, which the catalogue checker's R9 grades, and that the harness script
exists, since `<harness>` is compared with the table's tokens and never joined to a path. For `run-state`:
the transcript format is no contract, so a renamed `runId` reads `null` and a renamed notification tag reads
as not notified; whether a notified run's work is sound, since only its `<status>` is read; and a line
appended after the size was read can show in a printed value, so the next `--from` prints that call again.
For `shape-line`: the shape's own grammar, which `check-microformats.sh` grades; a repeated tail ending in ` …`,
whose every `<leg>` takes the one value given and whose `…` prints as written; and parity of `SHAPE_GROUP_RE` with
the hooks kit's format guard, which both cut a group at its first `]` and nothing compares. For `return-schema`:
that the rows file is the one the unit's work order hands, or that the role reads `upstream:rows`. For
`route-repair`: that a repair is true, that its `read` key resolves, or that the `--asks` listing is the producer's.
"""
import argparse
import collections
import datetime
import functools
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

KIT_DIR = pathlib.Path(__file__).absolute().parent
sys.path.insert(0, str(KIT_DIR))
import roles_lib as lib  # noqa: E402  (the kit's own library, beside this file)

#: The build's interface 6: the `task:` field keys, in order. Their card labels are NOT typed here:
#: each render reads them off the kickoff checker's `--task-skeleton` and zips them with these
#: (TOOL-aOrientedCast-15 S3), so the checker that grades a card is the one source of its labels. The keys
#: are the `task` family of the closed `reads` vocabulary, never typed here (TOOL-dBoundRoles-43 S54).
TASK_FIELDS = lib.READ_FAMILIES["task"]
#: The inputs only a render fills, which no `--input` supplies: `work-order` and `spec-drift`, `render --for`'s
#: (TOOL-dBoundRoles-43 S45, S54; TOOL-aCountedHours-27 S4).
RENDER_FILLED_INPUTS = ("work-order", "spec-drift")
#: Every role's `code` slot (PLAY-dOrderedCharter-27): derived for each role, never written into its `reads`,
#: so its key is read as optional and the CLI admits it for any role; its block holds the file's text.
CODE_INPUT = "code"
#: The `--input` names: the `input` family of the `reads` vocabulary less the render-filled ones, then the
#: `code` slot, which no `reads` value names. The typed names are the library's `ARGUMENT_INPUTS`, which
#: `derive_fact_class` reads (TOOL-dBoundRoles-13).
INPUT_NAMES = tuple(n for n in lib.READ_FAMILIES["input"] if n not in RENDER_FILLED_INPUTS) + (CODE_INPUT,)
PATH_INPUTS = ("spec", "prompt", CODE_INPUT)
#: The typed inputs (TOOL-dBoundRoles-45 S1): the names whose value is the caller's argument, derived from the two
#: constants above and never typed a third time. Each is authored text, written unfenced under the
#: authored-line rule, `lib.check_authored_lines`.
TYPED_INPUTS = tuple(n for n in INPUT_NAMES if n not in PATH_INPUTS)
#: The `upstream:rows` key (TOOL-dDeclaredLoop-29): its block is the rows file `--upstream` names, then this
#: contract, so the return answers exactly the ids the block lists.
UPSTREAM_KEY = lib.UPSTREAM_ROWS_KEY
UPSTREAM_CONTRACT = ("Answer every row id above exactly once, in a `## Upstream` section of your return, one line "
                     "per row: `- <row id> · used|bypassed|not-applicable · <reason>`, a reason on every line, "
                     "and no row id this block does not list. `used` means your work honours the row, "
                     "`bypassed` that it departs from it, and `not-applicable` that the row does not bear on it.")
#: The prompt writer's cycle (TOOL-dBoundRoles-4): its slot; the `reads` keys only `--for <role>` fills, the
#: destination's resolved work order and what moved under its spec (TOOL-aCountedHours-27), which `INPUT_NAMES`
#: leaves out so no `--input` supplies one; the blocks a framing appends to the destination's task, each `(return
#: field, block key)` in this order; and the line `### framing:job` closes with, naming the prompt writer's work order.
PROMPT_WRITER = "gov-prompt-writer"
WORK_ORDER_KEY, FRAMING_FIELDS = lib.WORK_ORDER_KEY, lib.FRAMING_FIELDS
SPEC_DRIFT_KEY = "input:spec-drift"
FRAMED_BY_LEAD = "Framed by:"
#: One entry point of the `open` field, `- <path>` or `- <path>#<symbol>`: the entry, its path and its symbol.
ENTRY_POINT_RE = re.compile(r"^- (([^\s#]+)(?:#(\S+))?)\s*$")
#: The revision token of a spec's status header, and a word under `### Files touched` that reads as a path: path
#: characters, no leading slash, and a `/` inside it or an extension (TOOL-aCountedHours-27 §4 "The drift block").
SPEC_REV_RE = re.compile(r"^\*\*Status:\*\*.*?(· rev-[0-9]+ ·)", re.M)
DECLARED_PATH_RE = re.compile(r"^(?=.*/.|.*\.[A-Za-z][A-Za-z0-9]*$)[A-Za-z0-9_.-][A-Za-z0-9_./-]*$")
#: The block a `--for` render closes the prompt writer's task with and `frame` reads (TOOL-aCountedHours-26 S1).
DESTINATION_HEAD = "### destination"
#: Every key that block may record, in its order: `derive_destination_args` walks it and `frame` reads each back.
DESTINATION_KEYS = ("role", "input", "item", "allowance", "card", "upstream", "read")
#: The frame (TOOL-dBoundRoles-23 §4 "The slots"): each fixed block's slot, keyed by its heading; a `reads`
#: block takes `material`, the rows file's `upstream`. `lib.derive_frame` sorts the `reads` fill by them.
ROW_CONTRACT_HEAD = "### row contract"
#: The block holding the order's own return schema (TOOL-dFurnishedOrders-19 S7), and its one line of text, naming
#: where a return with no JSON answers what the schema requires.
RETURN_SCHEMA_HEAD = "### return-schema"
RETURN_SCHEMA_LEAD = ("The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines "
                      "of a `## %s` section, empty where you establish none.")
#: What says a spec is still the scaffold `gov_record.py new spec` writes (TOOL-aLeanOrder-1): the slot opener the
#: memory-tree kit's `gen_build_index.FILL_MARKER` names, spelled here since that import loads the whole index
#: generator. Arm 79 of this kit's adopter self-test reads a real scaffold, so a marker that moves reds it.
SCAFFOLD_MARKER = "<fill:"
#: The program `render_scaffold_texts` looks for beside this kit, whose commands the texts below name.
SPEC_CHECKER = "check-spec-tokens.py"
#: The three texts of a spec writer's order over an unfilled scaffold (TOOL-aLeanOrder-1 §4 "The texts"), as they were
#: tested: that unit's trial-instruments record holds the originals and its spec lists every departure, so a reworded line
#: is an untested one. Arm 79 fills a scaffold by `CLOSING_TEXT`.
COMPLETE_TEXT = """\
This order is complete. Your role text says who you are. No step, check, record or reading that it names is owed for this job unless this order
names it too, and where the two differ this order wins."""
CLOSING_HEAD = "### closing the pass"
CLOSING_TEXT = CLOSING_HEAD + """

The spec file is scaffolded with every heading it needs. Replace each `%(marker)s ...>` and add bullets where a section needs more; add, rename and
drop no `##` heading. You run no checker and write no other file. The harness runs every check on the spec after you return, and comes back
to you only with a fault. Read no guide, no template and no older spec to learn the form. These lines are all of it:

- **Header**: the status OPEN becomes SPECCED and the date becomes today's. Nothing else on that line changes.
- **Scope**: `- **S1** — <what is built>. Observed by AC1.`, or `NOT OBSERVED: <why>` in place of the criterion.
  An item that retires, removes or replaces a backticked name adds `**Readers:** by name: <each file or name that spells it, in backticks, a path with no #symbol, or READER NOT IN TREE and why> by value: <each reader of its value, in backticks, or NO VALUE READERS and why>`.
- **Files touched**: one backticked path a bullet, all of them, tests and help pages too.
- **Acceptance**: `- **AC1** — When `<command>` runs, <what it shows>.` and under it `  Red when: <the break that turns it red>.` No criterion runs
  a whole suite. No other line of the file starts with `AC1` or another criterion's label.
- **Gates**: one line of backticked leg names and `·`, holding every leg that `python %(checker)s --legs-for <each file touched>` prints without the word `broad`. Where it prints none, or refuses because every path is new, name one leg of `%(legs)s` that grades the change. A leg with no guard will do, and the line is never empty. A new test arm adds a line
  `New arm: <suite path> · covers <AC ids> · <what stages its failing case> · <floor to move, or none>`.
- **Open questions**: one bullet a fork, or `none`. A fork is a choice you cannot derive from the goal, the code or the records. State each one here, never in the design alone, its options ranked most feature-rich first. Before you settle any, run `python %(handoff)s owner-question --kind fork --build %(slug)s`, once.
  Where it prints `resolve`, the first option is the pick:
  `- **F1** — <question> (a) <option>. (b) <option>. RESOLVED (agent, <date>, delegated): (a) — <why>. options: (a) > (b) · pick: (a) · admitted-by: principle.p18`
  On any other answer, a refusal too, the fork is not yours: leave it open, and name it in `summary`:
  `- **F1** — <question> (a) <option>. (b) <option>. Recommended: (a) — <why>.`
- A claim about code cites `path#symbol`. Every number with a unit, a second or a count of files, has PINNED and its date on its own line.

Return one JSON object, and nothing after it:
`{"outcome": "done", "authored": ["%(unit)s"], "alreadyPresent": [], "refused": [], "summary": "<two sentences> Owed by the dispatcher: python %(checker)s --run-checks %(spec)s. Send red lines back to this same agent.", "establishes": [<rows by the schema below, or none>]}`
A handed fact you found false and worked past is a `repair` row there."""
BUDGET_HEAD = "### your budget"
BUDGET_TEXT = BUDGET_HEAD + """

A pass like this takes 15 to 25 calls. At call 30 stop, leave what stands in the file, and return with `authored` empty and the unit in `refused` as `<unit> · blocked: <what is missing and what it needs>`. `summary` still ends with the owed command.
Read what the order names and what the design changes. Probe a claim where the design falls if it is wrong, and take the rest from the
code you read. A fixture that runs for minutes is the builder's: name it in the criterion and do not run it whole."""
FRAME_BLOCK_SLOTS = {**dict(zip(lib.WORK_ORDER_BLOCKS, ("role", "material", "boundaries", "return", "return"))),
                     **dict.fromkeys(lib.WORK_ORDER_LAUNCH_BLOCKS, "boundaries"), "### bug-classes": "boundaries",
                     "### instructions": "boundaries",
                     "### framing:job": "role", "### framing:open": "material",
                     "### framing:population": "population",
                     "### framing:added": "added", "### framing:no-stop": "no-stop",
                     ROW_CONTRACT_HEAD: "contract", RETURN_SCHEMA_HEAD: "contract", "### " + UPSTREAM_KEY: "upstream",
                     CLOSING_HEAD: "contract", BUDGET_HEAD: "return"}
#: A population entry is a line opening with this (main-loop decision 2026-11-23, item 1); past
#: `lib.FRAME_LIST_BOUND` entries the block closes with the overflow line, naming where the full list is.
POPULATION_ENTRY = "- "
POPULATION_OVERFLOW = "… and %d more; the full list is %s"
#: The row contract's escape verdict, beside the closed set the role's `outcome` declares (S1, slot 6).
ROW_ESCAPE = "undecided"
INCOMPLETE_LINE = ("Incomplete means a member of the population, its full list included, left with no row: the "
                   "task is not done while one is left.")
ANSWERS_LINE = ("answers: the path and task-sha this work order's marker line names, as `<path> "
                "task-sha=<12 hex>`")
PLACEHOLDERS =("…", "...", "tbd", "todo", "n/a", "none", "-", "?")
KICKOFF_HOME, KICKOFF_CHECKER = "session-kickoff", "manifest-check.sh"
CHECKER_BOUND_S = 30
#: The bound on the loop kit's `declaration` verb, which reads the loop definition and the role catalogue, and on
#: its `seed` verb, which runs the unattended driver.
DECLARATION_BOUND_S = 60
#: The bound on the unattended kit's `--problems-for` (TOOL-dFurnishedOrders-20), whose one fetch it bounds itself at
#: a third of this.
PROBLEMS_BOUND_S = 180
#: The bound on one feature tag's bundle (TOOL-dFurnishedOrders-18), whose first run may build the tag index it reads.
BUNDLE_BOUND_S = 180
#: Why an order holds no feature unit while nothing fills `render_handoff`'s `features` (TOOL-dFurnishedOrders-18 S3).
NO_FEATURES = "no feature tags for this order; no reader maps an order to its features yet"
#: The bound on a bare `house_index.py` run (TOOL-dFurnishedOrders-11 S4), about three times the slower of two runs
#: over this repository on a busy node, PINNED 2026-12-22 at `e8a857f6c9`. A caller's own timeout must exceed it.
HOUSE_INDEX_BOUND_S = 180
#: The one role whose work order carries the house index.
REUSE_SCOUT = "gov-reuse-scout"
#: `send` (TOOL-dWellOiledMachine-42 S3): the unattended kit's mailbox writer it posts through, the kind it posts,
#: the inputs a hand-off carries in this order, `question` required, the recipient forms it takes (§8 F4), and
#: the bound on the post, whose fetch the writer bounds itself.
MAIL_HOME, MAIL_SCRIPT, INTAKE_KIND = "unattended", "unattended.sh", "intake"
SEND_INPUTS = ("question", "goal", "todo", "route")
SEND_RECIPIENTS = ("build:", "unit:")
MAIL_BOUND_S = 300
#: The unattended kit's reader of a brief row (TOOL-aPunctualBrief-2), and what its one refusing line opens with.
BRIEF_ROW_SCRIPT, BRIEF_ROW_UNUSABLE = "brief_row.py", "brief-row: unusable · "
#: The run-log kit's verb printing one transcript's harness notices (TOOL-dFurnishedOrders-3 S4), its bound per run,
#: and what the one note opens with where the notices are not read.
NOTICES_HOME, NOTICES_SCRIPT, NOTICES_BOUND_S = "runlog", "runlog.py", 30
NOTICES_UNREAD = "notices unread: "
#: What the note opens with where that kit's `orientation` verb is not read (TOOL-dFurnishedOrders-10 S2).
CALLS_UNREAD = "calls unread: "
#: A repair ask's texts (TOOL-dFurnishedOrders-7 §4 "The ask"): the lead of its text, what joins two found lines that
#: disagree, its `accept` clause, and the reasons of its SEV and KEEP rows, the last over the filing build.
REPAIR_LEAD = "A HANDED FACT WAS FOUND FALSE. "
REPAIR_JOIN = "; ANOTHER ROLE FOUND: "
REPAIR_ACCEPT = "the record behind the handed key states what was found, or a unit supersedes it"
REPAIR_SEV = ("LOW", "a handed fact in this build's record is repaired in work orders until the record is fixed")
REPAIR_KEEP = "filed by a repairing return of %s; outside that build's goal"
#: How long `route-refusal`'s draw may take: on a build with a transition log it is a git commit, hooks and all.
DRAW_BOUND_S = 300
ROLE_SLOT_RE = re.compile(r"^[a-z][a-z0-9-]*$")
SLUG_RE = lib.SLUG_RE
UNIT_RE = lib.load_slug_pattern(lambda g: r"^[A-Z]+-((?:" + g.slug_class + r"))-[0-9]+$")
READY_RE = re.compile(r"^(- )?READY — ")
BLANK_EDGES_RE = re.compile(r"\A\s*\n|\n\s*\Z")
WORK_ORDER = KIT_DIR / lib.WORK_ORDER_REL
MARKER_RE = lib.MARKER_RE
ROLE_HEAD_RE, TASK_HEAD_RE = re.compile(r"^## Role$", re.M), re.compile(r"^## Task$", re.M)
PROMPT_HEAD_RE = re.compile(r"^## The prompt[ \t]*$", re.M)
BRIEF_HEAD_RE = re.compile(r"^## The brief[ \t]*$", re.M)
# ponytail: the playbook's one-line region refuses a rendered rule past 200 characters; spelled
# again because a kit file may not import a sibling kit. A drift fails closed either way.
ROSTER_LINE_MAX = 200
#: `load_sets.py check --reach`'s line opening, one per reach unit, then `role.<name> · <tag> · <reach>`.
REACH_LINE = "load-set — reach · "
#: The note a render prints where no policy kit answers `instructions.task-charter` (TOOL-dBoundRoles-15 §8 F2).
TASK_CHARTER_NOTE = "instructions.task-charter unread: no policy kit; the single carry takes when-not-static"
#: The ranked handoff (PLAY-dOrderedCharter-5 S2): the practices block's envelope doc, which leads the task
#: part at level 0 as `lib.WORK_ORDER_LEAD_SLOTS` names it, and the task's own level and direction.
PRACTICES_DOC = "%s#practices-at-%s"
TASK_LEVEL = 6
TASK_DIRECTION = "The task: this unit's goal, scope and acceptance; yields to levels 0 to 5"
#: PLAY-dOrderedCharter-8 S7: the card file the kickoff checker renders into each session tree, at level 1
CARD_FILE_REL = ".claude/orientation-card.md"
#: `agents` (TOOL-aOrientedCast-20): the ledger's file-name tail, the value of a field nothing
#: answers, and the tool uses whose paths a `returned` line counts as written.
LEDGER_TAIL = "-agent-ledger.md"
#: The role metrics (TOOL-dFurnishedOrders-10 §4 "The rows"): the file's name tail, its columns, and the closed list
#: of its classes by the source counting them: each source's own word to the class its row carries.
METRICS_TAIL = "-role-metrics.tsv"
METRIC_FIELDS = ("role", "item", "task-sha", "agent", "class", "count")
METRIC_CLASSES = {
    "calls": {c: c for c in ("state", "locate", "method", "content")},
    "answered": {"refused": "answered-refused", "warned": "answered-warned", "recorded": "answered-recorded",
                 "hook-failed": "hook-failed"},
    "notices": {"security": "notice-security", "failure": "notice-failure"},
}
UNKNOWN = "unknown"
WRITE_TOOLS = ("Write", "Edit", "MultiEdit", "NotebookEdit")
#: TOOL-dQuickFold-3 S1: the harness's hand-back tool, whose `input.message` is a background agent's return.
HANDBACK_TOOL = "SubagentHandback"
SESSION_ID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
#: A run id or an agent id reaches a path only in this shape.
PATH_ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
# The session folder a harness run's agents sit under, `subagents/<this>/<run_id>/`: the same name scratch-guard.js
# exports as WORKFLOW_RUNS_DIR, kept as one constant so no path below spells it.
WORKFLOW_RUNS_DIR = "workflows"
LABEL_UNIT_RE = lib.load_slug_pattern(lambda g: r"[A-Z]+-(?:" + g.slug_class + r")-[0-9]+")
SHAPE_FIELD_RE = re.compile(r"<([^<>]+)>")
# an optional `[ · …]` group, cut at its first `]` as the hooks kit's format guard's buildShapeRegex cuts it
SHAPE_GROUP_RE = re.compile(r"\[ · [^\]]*\]")
NOTIFICATION_RE = re.compile(r"<task-notification>(.*?)</task-notification>", re.S)
#: The session file's lines worth parsing: every other line is skipped unparsed, by its bytes.
SESSION_LINE_TOKENS = (b'"Agent"', b'"Workflow"', b"toolUseResult", b"task-notification")
#: TOOL-aTrimmedWait-7: the folder under the git common dir holding one parsed-calls record per
#: session file, and the record's keys, every one checked by read_session_record before use.
SESSION_CACHE_DIR = "handoff-calls"
SESSION_RECORD_KEYS = frozenset(("parser", "session", "offset", "prefix", "calls", "notified", "bad"))
#: TOOL-dBoundRoles-5 S3: the folder under the git common dir holding one return-check record per agent,
#: and the policy key bounding how often a failed return is sent back.
RETURN_CHECK_DIR = "return-check"
RETRIES_KEY = lib.RETRIES_KEY
#: TOOL-dBoundRoles-10 S4: the policy key saying what an item a role must perform becomes when no agent
#: can be spawned, read before `--stand-in`'s waiver check.
NO_SPAWN_KEY = "roles.no-spawn"
#: TOOL-dFreeFlow-4 S1 S2: the policy key choosing how a render hands its path inputs and the card, and the path
#: inputs `reference` hands as their pinned blob and one reference line instead of a copy (S3).
HANDOFF_INPUTS_KEY = "roles.handoff-inputs"
REFERENCE_INPUTS = ("spec", "prompt")
#: TOOL-dTotalRecall-4 S6: `builds.agent-root`'s catalogue default, applied where no reader answers, and
#: the `## Task` opening's root line per value; `%s` is the build README's path.
AGENT_ROOT_DEFAULT = "work-order"
AGENT_ROOT_LINES = {
    "work-order": "Your root is this work order: read past it only for what your own work produces from.",
    "readme": "Your root is %s: its routing region names each record by purpose.",
}


def read_git_stdout(repo: pathlib.Path, *args: str) -> str:
    text, why = lib.run_slot_reader(args, repo, lib.CODE_BOUND_S, program="git")
    if why:
        raise subprocess.CalledProcessError(1, ["git", *args], stderr=why)
    return text


git = read_git_stdout  # the name the inlined common_git_dir block calls


# >>> common_git_dir -- canonical copy: common_dir.py in the gov lib dir (byte-identical; gated)
def common_git_dir(repo: pathlib.Path) -> pathlib.Path:
    """The MAIN repository's git directory, shared by every worktree.

    ``--git-dir`` in a linked worktree is ``.git/worktrees/<name>``, which ``git worktree remove``
    deletes outright -- taking the query log with it. It is also RELATIVE (bare ``.git``) when run
    at the repo root and absolute elsewhere, so the raw value is not a usable path either way.
    """
    raw = git(repo, "rev-parse", "--git-common-dir").strip()
    p = pathlib.Path(raw)
    return p.resolve() if p.is_absolute() else (repo / raw).resolve()
# <<< common_git_dir


def check_placeholder(value):
    """True when a value is empty or a placeholder by the kickoff grammar: whitespace collapsed, one of
    … ... tbd todo n/a none - ? in any case, only `.` and `…`, or one `<slot>` with no inner bracket."""
    v = " ".join(value.split())
    return (v.lower() in PLACEHOLDERS or not v.replace(".", "").replace("…", "")
            or re.fullmatch(r"<[^<>]*>", v) is not None)


def check_no_spawn(root):
    """None where `--stand-in` may go on to its waiver check, else the refusal naming the policy key
    `roles.no-spawn`, its value and the remedy with its actor (TOOL-dBoundRoles-10 S4, S6). The value is
    read through `roles_lib.read_policy_setting` with its catalogue default, the landed revision's: none
    where no policy kit answers, and `recorded-stand-in`, keep today's waiver-backed stand-in; `refuse`
    refuses every stand-in; `executor-role-session`, the default, refuses it too, naming the route that
    is always open, a role spawned through `Agent` or a listed harness, and the executor that starts a
    role session for the item, which is dWellOiledMachine's (§8 F3). A refused read raises RolesError."""
    value = lib.read_policy_setting(NO_SPAWN_KEY, root, with_default=True)
    if value in (None, "recorded-stand-in"):
        return None
    owner = ("or the owner sets %s = \"recorded-stand-in\" through the policy file's one door, the loop "
             "kit's policy_edit.py, after which a waiver row admits a stand-in" % NO_SPAWN_KEY)
    spawn = ("the driver spawns the role through an Agent call or a listed harness, the route that is "
             "always open")
    if value == "refuse":
        return ("--stand-in: %s is refuse, so no stand-in is rendered and no role's work is done inline: %s; "
                "%s" % (NO_SPAWN_KEY, spawn, owner))
    if value == "executor-role-session":
        return ("--stand-in: %s is executor-role-session, so an item no agent can take goes to a role session "
                "the executor starts, which is dWellOiledMachine's and not yet built, and no inline stand-in "
                "is rendered: %s; %s" % (NO_SPAWN_KEY, spawn, owner))
    return ("--stand-in: %s reads %r, none of executor-role-session, recorded-stand-in and refuse, so no "
            "stand-in is rendered: %s; %s" % (NO_SPAWN_KEY, value, spawn, owner))


def render_spawn_name(slug, unit, workflow):
    """A direct spawn's name, `<build> · <unit> · <workflow>`, the unit part left out for no unit or
    `-` (TOOL-aOrientedCast-27). The hooks kit's spawn guard derives the same string from the marker
    and the role index, its own copy because a kit file imports no sibling kit."""
    return " · ".join(p for p in (slug, "" if unit in (None, "-") else unit, workflow) if p)


def extract_label_unit(label):
    """The one distinct unit id a harness agent's label names, else None: a spec writer serving a
    group names several and so no one unit (TOOL-aOrientedCast-27)."""
    hits = set(LABEL_UNIT_RE.findall(label or ""))
    return hits.pop() if len(hits) == 1 else None


def extract_card_section(text, heading):
    """The lines under the card's LAST `## <heading>`, up to the next `## ` heading or READY line,
    verbatim with blank edges trimmed; None when the card has no such heading. It also reads a
    brief record's `## The prompt` (TOOL-dPavedRoad-3)."""
    found = cur = None
    for line in text.split("\n"):
        if line.rstrip() == "## " + heading:
            found = cur = []
        elif cur is not None and (line.startswith("## ") or READY_RE.match(line)):
            cur = None
        elif cur is not None:
            cur.append(line)
    return None if found is None else BLANK_EDGES_RE.sub("", "\n".join(found))


def extract_task_fields(text, labels):
    """`{field: value}` for each field of `labels`, a `{card label: field}` map, that the card's
    `## task` carries exactly once. `labels` None keys each field by its own label, in the order the
    section first names it: how `render_handoff` reads the label set off `--task-skeleton`.

    The kickoff checker's grammar: a line loses its leading whitespace, its `>` run and one `- ` or
    `* `; a line then opening `<!--` or `UNVERIFIED — ` is skipped; a line opening `**` is a field
    whose label runs to the first `:**` when that precedes the first closing `**`, else to that
    `**`, and its value is the rest plus each line up to the next field line. The value keeps its
    line breaks; it is trimmed and loses one leading balanced `(…)` qualifier and one leading `:`.
    A field absent or repeated is left out; emptiness and placeholders are the caller's verdict.
    """
    section = extract_card_section(text, "task")
    raw, count, cur = {}, {}, None
    for line in (section or "").split("\n"):
        s = re.sub(r"^[-*] ", "", re.sub(r"^(> ?)+", "", line.lstrip()))
        if s.startswith(("<!--", "UNVERIFIED — ")):
            continue
        rest, b = s[2:], s[2:].find("**")
        if s.startswith("**") and b >= 0:
            k = rest.find(":**")
            label, tail = (rest[:k], rest[k + 3:]) if 0 <= k < b else (rest[:b], rest[b + 2:])
            cur = label.strip() if labels is None else labels.get(label.strip())
            if cur:
                count[cur] = count.get(cur, 0) + 1
                raw.setdefault(cur, tail)
        elif cur and count[cur] == 1:
            raw[cur] += "\n" + s
    fields = {}
    for field, v in raw.items():
        if count[field] != 1:
            continue
        v, depth = v.strip(), 0
        if v.startswith("("):
            for i, ch in enumerate(v):
                depth += (ch == "(") - (ch == ")")
                if ch == ")" and depth == 0:
                    v = v[i + 1:]
                    break
        v = v.strip()
        fields[field] = (v[1:] if v.startswith(":") else v).strip()
    return fields


def extract_brief_section(text, sub_head):
    """The first `### <sub-head>` under the record's `## The brief`, matched ignoring case, up to the
    next `###` or `##` heading, verbatim with blank edges trimmed; None when it is absent."""
    in_brief, found, cur = False, None, None
    for line in text.split("\n"):
        if line.startswith("## "):
            in_brief, cur = line.rstrip() == "## The brief", None
        elif line.startswith("### "):
            cur = [] if in_brief and found is None and line[4:].strip().lower() == sub_head else None
            found = cur if cur is not None else found
        elif cur is not None:
            cur.append(line)
    return None if found is None else BLANK_EDGES_RE.sub("", "\n".join(found))


# >>> resolve_bash_py -- canonical copy: resolve_bash.py in the gov lib dir (byte-identical; gated)
BASH_NAMES = ("bash.exe", "bash")


def wrong_shell_at(path, wsl):
    """True when `path` is a Windows checkout under WSL: `wsl` set and `path` under a single-letter
    `/mnt/<drive>/`, WSL's mount of a Windows drive (TOOL-dWitnessedBar-27). The twin of the shell
    block `refuse_wrong_shell`'s `wrong_shell_at` in `refuse-wrong-shell.sh` in the gov lib dir; a
    WSL path on its own disk, and any path where no WSL marker is set, is green."""
    p = str(path)
    return bool(wsl) and len(p) > 6 and p.startswith("/mnt/") and "a" <= p[5] <= "z" and p[6] == "/"


def scan_bash(script="", host=""):
    r"""`(found, tried, refusal)`: the bash to run, found by RUNNING each candidate, never by its name.

    GOV_BASH first, and when it is set nothing after it is tried; then Git's own `bin/bash.exe`, the
    third parent of `git --exec-path`; then each PATH directory's BASH_NAMES, a System32 or
    WindowsApps launcher reported and never run. A candidate passes when one run prints `uname -s` as
    its first line and exits 0, `test -f` on `script` included when one is given; on a `windows` host
    the answer must start MINGW or MSYS, so WSL's launcher, which answers `Linux` and drops `$1`, is
    refused under any name (gotcha subprocess-resolves-a-different-shell). Past GOV_BASH every
    candidate is run, `tried` holding one `<candidate>: <why>` for each and a repeat never twice;
    `found` is the first that passed, or "" with `refusal` naming every `tried` line, and the bare name
    `bash` is never returned. `host` is `windows` or `posix`, this host's when empty. No memo: an
    adapter keeps its own, so this stays a function a truth table can call twice. On a `posix` host
    the hosting file is judged first: WSL running it from a Windows checkout under `/mnt/` returns
    no `found`, an empty `tried` and the wrong-shell refusal, before any candidate is tried."""
    host = host or ("windows" if os.name == "nt" else "posix")
    if host == "posix":
        here = os.path.abspath(__file__)
        wsl = bool(os.environ.get("WSL_DISTRO_NAME")) or os.path.exists("/proc/sys/fs/binfmt_misc/WSLInterop")
        if wrong_shell_at(here, wsl):
            return "", [], ("WSL is running " + here + " from a Windows checkout under /mnt/; "
                            "run it with Git's bash (C:/Program Files/Git/bin/bash.exe)")
    tried, seen = [], set()

    def run_probe(cand):
        try:
            r = subprocess.run([cand, "-c", 'uname -s && { [ -z "$1" ] || test -f "$1"; }', "_", str(script)],
                               stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            return "did not run"
        u = r.stdout.decode("utf-8", "replace").replace("\x00", "").split("\n")[0].strip()
        if not u:
            return "did not run"
        if host == "windows" and not u.startswith(("MINGW", "MSYS")):
            return "answered " + u
        return "runs" if r.returncode == 0 else "cannot see " + str(script)

    def check_candidate(cand):
        key = cand.lower() if host == "windows" else cand
        if key in seen:
            return False
        seen.add(key)
        low = cand.lower()
        why = "a launcher" if "/system32/" in low or "/windowsapps/" in low else run_probe(cand)
        tried.append(cand + ": " + why)
        return why == "runs"

    gov = os.environ.get("GOV_BASH", "")
    if gov:
        why = run_probe(gov)
        tried.append(gov + ": " + why)
        if why == "runs":
            return gov, tried, ""
        return "", tried, ("GOV_BASH is set to '" + gov + "' and " + why + ", so nothing after it is tried: "
                           "an override that is set and unusable is refused, never a fall-through")
    try:
        r = subprocess.run(["git", "--exec-path"], stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        ex = r.stdout.decode("utf-8", "replace").strip().replace("\\", "/") if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        ex = ""
    found = ""
    if not ex:
        tried.append("git --exec-path: did not run")
    else:
        cand = "/".join(ex.rstrip("/").split("/")[:-3]) + "/bin/bash.exe"
        if not os.path.isfile(cand):
            tried.append(cand + ": absent")
        elif check_candidate(cand):
            found = cand
    for d in os.environ.get("PATH", "").split(os.pathsep):
        for name in BASH_NAMES:
            cand = (d.rstrip("/\\") + "/" + name).replace("\\", "/")
            if d and os.path.isfile(cand) and check_candidate(cand):
                found = found or cand
    if found:
        return found, tried, ""
    return "", tried, ("no bash runs" + (" that can see " + str(script) if script else "") + ": "
                       + "; ".join(tried) + "; set GOV_BASH to Git's bash")
# <<< resolve_bash_py


def resolve_bash():
    """The bash the one `resolve_bash_py` block above finds, GOV_BASH first and each candidate RUN, a
    System32 or WindowsApps launcher refused (the different-shell gotcha class); None when none is
    found, which leaves the card absent and named."""
    return scan_bash()[0] or None


def resolve_kickoff_checker(root, kit_dir=None):
    """The kickoff checker: through the inline kit resolver from the tool root of `kit_dir`, this kit where
    none is given, else the ONE file of that name the repository tracks — gov homes that kit under
    `skills/`, which no probe walks to, and keeps no receipt. None when neither answers, or the index names
    two. `check_roles.py`'s R18 passes the kit it grades (TOOL-dTwinnedHeads-1 S5)."""
    kit_dir = KIT_DIR if kit_dir is None else pathlib.Path(kit_dir)   # KIT_DIR at call time: the arms rebind it
    try:
        return lib.resolve_kit_dir(KICKOFF_HOME, KICKOFF_CHECKER, kit_dir.parent) / KICKOFF_CHECKER
    except LookupError:
        pass
    text, why = lib.run_slot_reader(["ls-files", "--", KICKOFF_CHECKER, "*/" + KICKOFF_CHECKER], root, lib.CODE_BOUND_S,
                                    program="git")
    hits = [] if why else [ln for ln in text.splitlines() if ln.strip()]
    return root / hits[0] if len(hits) == 1 and (root / hits[0]).is_file() else None


def run_kickoff_checker(root, bash, checker, *argv):
    """The finished run of the kickoff checker `checker` with `argv`, under `bash` in `root`, stdin closed: a
    `CompletedProcess` whose `stdout` and `stderr` are text with every line end folded to LF. OSError where it
    does not start; past `CHECKER_BOUND_S`, read at call time, TimeoutExpired (TOOL-dTwinnedHeads-2 S1). R18 of
    `check_roles.py` calls it, since that rule tells a start that failed, an expired bound and an exit code
    apart, which `lib.run_slot_reader` folds into one line. The run is `lib.run_bounded`'s: its output goes to
    files and its tree is killed, but the kill does not reach a process an MSYS bash forked."""
    argv = [bash, str(checker), *argv]
    status, out, err = lib.run_bounded(argv, root, CHECKER_BOUND_S)
    if status == "TIMEOUT":
        raise subprocess.TimeoutExpired(argv, CHECKER_BOUND_S)
    return subprocess.CompletedProcess(argv, status, out, err)


def resolve_card_path(root, card_arg, sid=None):
    """`(path, why)`: the card file, or None and why there is none. `--card` when given; else the
    path the kickoff checker's `--card --path` prints for the session `sid`, CLAUDE_CODE_SESSION_ID when None, run
    with stdin closed and a bound, so the card's location is never re-derived here (§8 F1)."""
    if card_arg is not None:
        p = pathlib.Path(os.path.normpath(root / card_arg))
        return (p, None) if p.is_file() else (None, "--card names no file, %s" % p.as_posix())
    sid = sid or os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not sid:
        return None, "CLAUDE_CODE_SESSION_ID is unset and no --card was given"
    checker, bash = resolve_kickoff_checker(root), resolve_bash()
    if checker is None or bash is None:
        return None, "no %s resolved to locate the card" % ("kickoff checker" if checker is None else "bash")
    text, why = lib.run_slot_reader([checker, "--card", "--path", "--session", sid], root, CHECKER_BOUND_S, program=bash,
                                    answers=True)
    out = text.strip()
    if why or not out:
        return None, "the kickoff checker's --card --path did not answer: %s" % (
            out.split("\n")[-1] or why or "it printed nothing")
    m = re.match(r"^/([A-Za-z])/(.*)$", out) if os.name == "nt" else None
    p = pathlib.Path("%s:/%s" % (m.group(1), m.group(2)) if m else out)  # an MSYS bash prints /c/…
    return (p, None) if p.is_file() else (None, "the kickoff checker printed %s, which names no file" % out)


def resolve_brief_record(prompts_dir, prompt_path):
    """The brief record: `--input prompt=` when given, else the ONE file under the build's `prompts/`
    carrying both a `## The prompt` and a `## The brief` line; None when none does. Two or more
    refuse, naming each, since a guess would hand an agent another build's brief."""
    if prompt_path is not None:
        return prompt_path
    hits = [p for p in sorted(prompts_dir.glob("*.md"))
            if PROMPT_HEAD_RE.search(text := lib.load_text(p)) and BRIEF_HEAD_RE.search(text)]
    if len(hits) > 1:
        raise lib.RolesError("%s holds %d brief records (%s); name one with --input prompt=<path>" % (
            prompts_dir.as_posix(), len(hits), ", ".join(p.name for p in hits)))
    return hits[0] if hits else None


def derive_prompt_name(prompts_dir, date, unit_id, role, tail=""):
    """`<date>-prompt-<id>-<n>-<role without gov-><tail>.md`, `<n>` one above the highest that date
    and id already use under the folder, by any role. Two renders at one moment derive one name, so it is
    `write_prompt_file`'s exclusive open that keeps a file from being overwritten, not this number."""
    stem = "%s-prompt-%s-" % (date, unit_id)
    # in any letter case, as a Windows or macOS folder matches: a taken name left uncounted would be derived again for
    # ever. The folder is listed whole, since `glob` minds the case on macOS
    seq_re = re.compile(re.escape(stem) + r"([0-9]+)-", re.IGNORECASE)
    used = [int(m.group(1)) for p in (prompts_dir.iterdir() if prompts_dir.is_dir() else ()) if (m := seq_re.match(p.name))]
    return "%s%d-%s%s.md" % (stem, max(used, default=0) + 1,
                             role[4:] if role.startswith("gov-") else role, tail)


def render_card_block(root):
    """PLAY-dOrderedCharter-8 S7: `## Card`, holding the card file's first line, the `## route` section of
    what that line opens and its last line, the file's own envelope copied and never typed here; "" when
    `<root>/.claude/orientation-card.md` is absent or carries no route."""
    path = root / CARD_FILE_REL
    if not path.is_file():
        return ""
    lines = lib.load_text(path).rstrip("\n").split("\n")
    route = extract_card_section("\n".join(lines[1:-1]), "route") if len(lines) > 2 else None
    return "## Card\n\n%s\n%s\n%s" % (lines[0], route, lines[-1]) if route else ""


def read_repo_file(root, name, value):
    """`(rel, bytes, text)` of the file `value` names under `root`, its text UTF-8 with CRLF folded; a value
    naming no file inside the repository, or one that does not read as UTF-8, raises RolesError naming `name`."""
    p = pathlib.Path(os.path.normpath(root / value))
    if root not in p.parents or not p.is_file():
        raise lib.RolesError("%s — %s names no file inside the repository" % (name, value))
    try:
        raw = p.read_bytes()
        return p.relative_to(root).as_posix(), raw, raw.decode("utf-8").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError) as e:
        raise lib.RolesError("%s — %s cannot be read as UTF-8: %s" % (name, value, e))


def read_handed_rows(root, value):
    """`(rel, bytes, rows, ids)` of the rows file `value` names, `read_repo_file`'s: `rows` its text less its edge line
    breaks and `ids` the ids it hands, `lib.extract_row_ids`' (TOOL-dFurnishedOrders-19 S3). RolesError naming the first
    line that is no row, since a row the return schema cannot name is one no return is held to."""
    rel, raw, text = read_repo_file(root, UPSTREAM_KEY, value)
    rows = text.strip("\n")
    stray = next((ln for ln in rows.split("\n") if ln.strip() and not lib.extract_row_ids([ln])), None)
    if stray is not None:
        raise lib.RolesError("%s — the line %r of %s is no row `<upstream item>#<row id> · <kind> · <text>`"
                             % (UPSTREAM_KEY, stray[:80], rel))
    return rel, raw, rows, lib.extract_row_ids(rows.split("\n"))


def render_return_schema_block(role, ids, units=()):
    """The `### return-schema` block of an order cut for `role` handing the row ids `ids` (TOOL-dFurnishedOrders-19
    S7) and framing the batch `units`: the lead line, then `lib.render_return_schema`'s schema as one fenced `json` line."""
    return "%s\n\n%s\n\n```json\n%s\n```" % (RETURN_SCHEMA_HEAD, RETURN_SCHEMA_LEAD % lib.ESTABLISHES_HEAD, json.dumps(
        lib.render_return_schema(role, ids, KIT_DIR, units), ensure_ascii=False))


def print_return_schema(root, role, upstream, part):
    """`return-schema`'s one line (TOOL-dFurnishedOrders-19 S7): the schema of the return of `role` for an order handing
    the rows file `upstream`, None for none, as JSON; with `part` `rows` its `establishes` and `upstream` properties
    alone, for a caller that reads no file. RolesError as the two readers raise."""
    ids = read_handed_rows(root, upstream)[3] if upstream else []
    schema = lib.render_return_schema(role, ids, KIT_DIR)
    if part == "rows":
        schema = {k: v for k, v in schema["allOf"][0]["properties"].items()
                  if k in (lib.ESTABLISHES_FIELD, lib.UPSTREAM_FIELD)}
    write_json_line(schema)


def read_handoff_mode(root):
    """`reference` or `content`, the value of `HANDOFF_INPUTS_KEY` in the repository at `root` (TOOL-dFreeFlow-4 S2),
    read through `lib.read_policy_setting` with its catalogue default; None, which no policy kit answers, reads as
    `reference`. Any other value raises RolesError naming the key, and a refused read raises as the reader does."""
    value = lib.read_policy_setting(HANDOFF_INPUTS_KEY, root, with_default=True)
    if value is None:
        return "reference"
    if value not in ("reference", "content"):
        raise lib.RolesError("%s reads %r, neither reference nor content, so no input can be handed; set it to "
                             "one of the two in .governance/policy.toml" % (HANDOFF_INPUTS_KEY, value))
    return value


def render_policy_blocks(root, role_text):
    """The `### <key>` blocks the task hands for the policy keys the role cites (TOOL-dFreeFlow-13 S2): for each
    member of `lib.HANDED_POLICY_KEYS` `lib.scan_cited_keys` finds in `role_text`, in order, its heading, a blank
    line and the value `lib.read_policy_setting` answers with its catalogue default. A value of None, which no
    policy kit answers, adds no block; a refused read raises RolesError as the reader raises it."""
    blocks = []
    for key in lib.scan_cited_keys(role_text, lib.HANDED_POLICY_KEYS):
        value = lib.read_policy_setting(key, root, with_default=True)
        if value is not None:
            blocks.append("### %s\n\n%s" % (key, value))
    return blocks


def render_reference_line(rel):
    """The one line a `reference` block hands in place of the file `rel` names, no trailing newline (TOOL-dFreeFlow-4
    §4 "The reference line"): the role reads the file itself, and the block's fact line names the blob it was cut at."""
    return ("Handed by reference, not copied: read %s whole before you act on it; the fact key above names the blob "
            "it was cut at." % rel)


def render_pointer_prompt(text):
    """The two-line prompt of a direct spawn, from a prompt file's `text` alone (TOOL-aCountedHours-25): its marker line, then
    the line sending the agent to the marker's `path` from the file's first `## Task` line on. The spawn guard's
    `renderPointerLine` spells the second line again, a kit file importing no script of another language."""
    marker = lib.extract_unfenced_marker(text)
    line = text.count("\n", 0, TASK_HEAD_RE.search(text).start()) + 1
    return ("%s\nYour task is in %s, from line %d, its \"## Task\" line, to the end of the file. Read all of it, in as "
            "many reads as it takes, before you act.\n" % (marker.group(0), marker.group("path"), line))


def render_route_line(slug, unit, spec):
    """`build <slug> · unit <unit> · spec <path>`, the `card:route` value a `reference` render derives instead of
    copying the card (TOOL-dFreeFlow-4 §4 "The card under reference"): the unit `-` with no `--unit` and the spec
    `-` with no `input:spec`."""
    return "build %s · unit %s · spec %s" % (slug, unit or "-", spec or "-")


def derive_input_facts(root, inputs, mode):
    """`{"input:<name>": (key, text)}` of each `--input`, in the order given (TOOL-dBoundRoles-13 S3): `spec`
    and `prompt` hand the file's text keyed `record:<path>@<sha12>`, `code` the file's text keyed
    `blob:<path>@<blob12>:1-<n>` (§8 F4), and a typed argument its value keyed `cmd:` over the fixed argv
    `--input`, NUL, `<name>`. Under `mode` `reference` a `REFERENCE_INPUTS` file keys the same way and its text
    is `render_reference_line`'s, no line of the file (TOOL-dFreeFlow-4 S3). `render_handoff` and the `facts`
    verb both cut here, so one input keys and hands one way by either route; a path input naming no file inside
    the repository raises RolesError naming it."""
    out = {}
    for name, v in inputs.items():
        if name in PATH_INPUTS and v:
            rel, raw, text = read_repo_file(root, "input:" + name, v)
            key = lib.derive_fact_key("blob" if name == CODE_INPUT else "record", rel, raw)
            if mode == "reference" and name in REFERENCE_INPUTS:
                text = render_reference_line(rel)
        else:
            text, key = v, lib.derive_fact_key("cmd", ["--input", name], v)
        out["input:" + name] = (key, text.replace("\r\n", "\n"))
    return out


def print_input_facts(root, memory_root, slug, inputs):
    """S5 of TOOL-dBoundRoles-13: one line of JSON, the list `[{name, key, class, text}]` of each `--input` as
    `render_handoff` hands it, the text with its blank edges trimmed and fenced by `lib.render_handed_fence` as a
    block's is, so no line of it is read as a heading or a marker (TOOL-dBoundRoles-92); the build folder that does
    not exist, an input naming no file and an empty or placeholder value refuse as the render refuses. The text is
    cut under `read_handoff_mode`'s value, so a `reference` spec or prompt is its fenced reference line
    (TOOL-dFreeFlow-4 S3)."""
    build_dir = root / memory_root / "builds" / slug
    if not build_dir.is_dir():
        raise lib.RolesError("the build folder %s does not exist" % build_dir.as_posix())
    facts = []
    for name, (key, text) in derive_input_facts(root, inputs, read_handoff_mode(root)).items():
        text = BLANK_EDGES_RE.sub("", text)
        if check_placeholder(text):
            raise lib.RolesError("%s — not supplied; pass --input %s=<value>" % (name, name[6:]))
        line = lib.FACT_RE.match(lib.render_fact_line(key, root))
        facts.append({"name": name, "key": key, "class": line.group("class"), "text": lib.render_handed_fence(text)})
    write_json_line(facts)


def read_item_declaration(item, role, root):
    """The declaration of the item `item` as the loop kit's `loop_lib.py declaration --item <tag> --json --root <root>`
    prints it, the item as the repository at `root` composes it (TOOL-dBoundRoles-91 S5), run in a subprocess with
    stdin closed under `DECLARATION_BOUND_S`, the kit found by `resolve_kit_dir("loop", "loop_lib.py", KIT_DIR)`
    (TOOL-dBoundRoles-3 S1, §8 F5, F6). RolesError naming the loop kit where none resolves, the tag with the verb's
    last line where it does not answer, and the item's actor where the slot
    `lib.derive_repository_slot` derives from it is not `role`, so `role:adopter.<name>` is the role `<name>`'s."""
    try:
        script = lib.resolve_kit_dir("loop", "loop_lib.py", KIT_DIR) / "loop_lib.py"
    except LookupError as e:
        raise lib.RolesError("--item %s: no loop kit declares the item — %s" % (item, e))
    text, why = lib.run_slot_reader([script, "declaration", "--item", item, "--json", "--root", pathlib.Path(root).absolute()],
                                    root, DECLARATION_BOUND_S)
    try:
        declaration = None if why else json.loads(text)
    except ValueError:
        declaration = None
    if not isinstance(declaration, dict):
        raise lib.RolesError("--item %s: the loop kit's declaration verb did not answer: %s"
                             % (item, why or "its output is no JSON object"))
    actor = str(declaration.get("actor"))
    if not actor.startswith("role:") or lib.derive_repository_slot("role." + actor[len("role:"):]) != role:
        raise lib.RolesError("--item %s is the item of %s, not role:%s: a work order is cut only for the role its "
                             "item names" % (item, actor, role))
    return declaration


def render_work_order_blocks(item, declaration, prefixes, inputs, contract=()):
    """The seven blocks an item's work order closes its task with, `lib.WORK_ORDER_BLOCKS` in order, then
    `lib.WORK_ORDER_LAUNCH_BLOCKS` (TOOL-dBoundRoles-3 S2, §4 "The blocks"): the tag, its step and its
    outcome set; `inputs`, the rendered
    sub-blocks, or `none`; the allowance's `prefixes` as one `- <path>` line each, or `none`; the declaration's
    `returns`, then each paragraph of `contract`, `render_return_contract`'s (TOOL-dBoundRoles-23 S3, S4);
    its witness's class and `by`; and the declaration's `script`, then its `allow` as one `- <entry>` line each
    (TOOL-dWellOiledMachine-1001). Each text opens with its own head, which a caller reads off it. A field the
    declaration leaves empty reads `none`."""
    witness = declaration.get("witness") if isinstance(declaration.get("witness"), dict) else {}
    bodies = ("%s · %s · outcomes: %s" % (item, declaration.get("step") or "none",
                                          ", ".join(declaration.get("outcomes") or ()) or "none"),
              "\n\n".join(inputs) or "none",
              "\n".join("- " + p for p in prefixes) or "none",
              "\n\n".join([declaration.get("returns") or "none"] + list(contract)),
              "%s · %s" % (witness.get("class") or "none", witness.get("by") or "none"),
              declaration.get("script") or "none",
              "\n".join("- " + rule for rule in declaration.get("allow") or ()) or "none")
    return ["%s\n\n%s" % (head, body)
            for head, body in zip(lib.WORK_ORDER_BLOCKS + lib.WORK_ORDER_LAUNCH_BLOCKS, bodies)]


def render_return_contract(template, bound, upstream):
    """The paragraphs a work order's `### return` block closes with (TOOL-dBoundRoles-23 S3, S4, slot 9): one
    line per `list` field of the role's parsed return `template`, `lib.RETURN_BOUND_LINE` at `bound`, with
    `ANSWERS_LINE` after them; then, where `upstream` is true, the `## Upstream` answer rule, `UPSTREAM_CONTRACT`
    itself, the text the `### upstream:rows` block closes with, so it has no second spelling."""
    lines = [lib.RETURN_BOUND_LINE % (name, bound) for name, kind, _optional in template if kind == "list"]
    return ["\n".join(lines + [ANSWERS_LINE])] + ([UPSTREAM_CONTRACT] if upstream else [])


def render_row_contract(template):
    """The `### row contract` block (TOOL-dBoundRoles-23 §4 slot 6): per member of the population, one row of
    id, evidence of search, a verdict from the closed set the role's `outcome` declares in its parsed return
    `template`, or `ROW_ESCAPE`, and a one-line reason."""
    outcomes = next((kind for name, kind, _o in template if name == "outcome" and isinstance(kind, tuple)), ())
    said = ", ".join("`%s`" % v for v in outcomes)
    return ("%s\n\nPer member of the population, in its order, one row: `<member id> · <evidence of search> · "
            "<verdict> · <one-line reason>`. The verdict is one of %s, the set your return's `outcome` declares, "
            "or `%s`, the escape, where your evidence of search decides none of them."
            % (ROW_CONTRACT_HEAD, said or "your return's `outcome` values", ROW_ESCAPE))


def measure_population_entries(text):
    """The line indexes of the entries of a `population` text, each a line opening with `POPULATION_ENTRY`, in
    order (TOOL-dBoundRoles-23 S3; main-loop decision 2026-11-23, item 1)."""
    return [n for n, line in enumerate(str(text).split("\n")) if line.startswith(POPULATION_ENTRY)]


def derive_block_extents(section, lead, opening, blocks, fences):
    """`(key, first, last, fence, handed)` of every block of the task part `section`, the one extents record
    `lib.check_block_fences`, `lib.check_open_fence` and `lib.render_graded_section` read (TOOL-dBoundRoles-48 S2,
    §8 F3; TOOL-dBoundRoles-58 S17): the parts `lead` of the practices fill, the `opening` and the `blocks` of
    the reads fill, each fill found as an exact string in slot order, each search starting where the previous
    fill ended, and each part's first line counted from the lengths of the parts before it in its fill.
    `fences` maps a block's index in `blocks` to the `(line offset, fence)` of each handed block it holds,
    whose fence opens four lines below its heading; the record's last item, the classification of
    TOOL-dBoundRoles-45 §4, is True for each of those and for the practices fill, cut from the charter and the
    card, and False for authored text. A key is the part's first line where that is a heading,
    else the fill's name. No heading or fence of `section` is read; RolesError where a fill is not found."""
    out, at = [], 0
    for name, parts in (("practices", lead), ("opening", [opening]), ("reads", blocks)):
        texts = [str(p).rstrip("\n") for p in parts]
        fill = "\n\n".join(t for t in texts if t)
        if not fill:
            continue
        start = section.find(fill, at)
        if start < 0:
            raise lib.RolesError("the task's %s is not in the ## Task section render_work_order_section composed, so "
                                 "its blocks' extents cannot be read; nothing is written" % name)
        at, line = start + len(fill), section.count("\n", 0, start) + 1
        for i, text in enumerate(texts):
            if not text:
                continue
            rows = text.split("\n")
            spans = [(off, off + 4 + bar.count("\n"), (off + 4, off + 4 + bar.count("\n")))
                     for off, bar in (fences.get(i, ()) if name == "reads" else ())]
            if not spans or spans[0][0]:   # the block itself, unless it is one handed block
                spans.insert(0, (0, len(rows) - 1, None))
            for off, end, bar in spans:
                head, handed = rows[off], bar is not None or name == "practices"
                out.append((head if head.startswith("#") else "the task's %s" % name, line + off, line + end,
                            bar and (line + bar[0], line + bar[1]), handed))
            line += len(rows) + 1
    return out


def derive_destination_args(dest, reads, card_arg, inputs, upstream, item, allowance, memory_reads):
    """The destination `dest`'s own render arguments, `reads` its `reads` value (TOOL-aCountedHours-26): `role`, then each
    other key of `DESTINATION_KEYS` that render would take, left out where it was not given, where `dest` does not
    read it, and an allowance with no item, which a render refuses. A path is kept as given. `render_for_work_order` renders from this value and `### destination` records it, so what the prompt
    writer reads and what `frame` renders are one set of arguments."""
    read = {lib.parse_read_key(x)[0] for x in (reads or "").split(",") if x.strip()}
    given = {"role": dest,
             "input": {n: v for n, v in inputs.items() if n in ("prompt", CODE_INPUT) or "input:" + n in read},
             "item": item, "allowance": list(allowance) if item is not None else [], "card": card_arg,
             "upstream": upstream if UPSTREAM_KEY in read else None, "read": list(memory_reads)}
    return {k: given[k] for k in DESTINATION_KEYS if given.get(k)}


def render_destination_block(root, args, rel):
    """The `### destination` block of the prompt file `rel` (TOOL-aCountedHours-26 S1): `args`, `derive_destination_args`'
    value, as one line of ASCII JSON, which opens with `{` and so stands as no heading, fact line, marker or fence,
    then the `frame` command over `rel`, spelled with this kit's own path."""
    script = KIT_DIR / "handoff.py"
    script = script.relative_to(root).as_posix() if root in script.parents else script.as_posix()
    return ("%s\n\n%s\n\nWhen the framing is ready, run this with it on stdin as one JSON object:\npython %s frame %s"
            % (DESTINATION_HEAD, json.dumps(args), script, rel))


def read_destination_args(task):
    """The render arguments the `### destination` block of a prompt writer's `## Task` section `task` records, the
    first filled line under that heading read as JSON (TOOL-aCountedHours-26). The heading is looked for outside every fence.
    RolesError, saying to render the prompt writer again with `--for`, for no such heading, two or more, and a
    line that is no JSON object naming a `role`."""
    lines = [line.rstrip() for _n, line in lib.read_unfenced_lines(task) if line is not None]
    heads = [n for n, line in enumerate(lines) if line == DESTINATION_HEAD]
    args = None
    if len(heads) == 1:
        try:
            args = json.loads(next((line for line in lines[heads[0] + 1:] if line), ""))
        except (ValueError, RecursionError):
            args = None
    if not isinstance(args, dict) or not isinstance(args.get("role"), str):
        raise lib.RolesError("the prompt writer's work order carries %s, so the role to render is not known; render "
                             "the prompt writer again with --for <role>" % (
                                 "%d `%s` blocks, not one" % (len(heads), DESTINATION_HEAD) if len(heads) != 1 else
                                 "a `%s` block whose first line is no JSON object naming a role" % DESTINATION_HEAD))
    return args


def render_for_work_order(root, memory_root, charter_path, dest, slug, unit, card_arg, inputs, upstream, item,
                          allowance, memory_reads=(), features=()):
    """`(args, content)`: the destination's render arguments, `derive_destination_args`', and its resolved work
    order rendered from them, the content `--for <dest>` hands the prompt writer under
    `input:work-order` (TOOL-dBoundRoles-4 S1): `render_handoff`'s `## Role` and `## Task` sections for `dest`,
    cut from the same build, unit, card, `--input` values the role reads, rows file, item and allowance,
    rendered unranked, so no envelope line of the destination's reaches the prompt writer's own levels. The
    `--read` keys, `memory_reads`, are recorded and their list is not shown there. A
    work order cut for no item then closes with `### allowance`, `lib.derive_allowance`'s prefixes over the
    role's write class and the paths `--allowance` grants, one `- <path>` line each, `none` for a role writing
    nothing, and a `product` role granted no path one line saying so; and `### return`, the role's `return`
    template verbatim (TOOL-dBoundRoles-2). An item's work order carries its own seven blocks. RolesError
    naming the slot for a role outside the catalogue or the prompt writer itself, and any refusal the
    destination's own render makes."""
    roles = load_composition(root)[0]
    if dest not in roles or roles[dest].get("origin", "gov") != "gov":
        raise lib.RolesError("--for %s: no role '%s' with a body in the catalogue; its slots are %s"
                             % (dest, dest, ", ".join(s for s, r in roles.items() if r.get("origin", "gov") == "gov")))
    if dest == PROMPT_WRITER:
        raise lib.RolesError("--for %s: the prompt writer's own task is its driver's details rendered as they "
                             "are, and is framed by no prompt writer (TOOL-dBoundRoles-4 F3)" % dest)
    keys = roles[dest]["keys"]
    args = derive_destination_args(dest, keys.get("reads"), card_arg, inputs, upstream, item, allowance, memory_reads)
    _path, text, _task = render_handoff(root, memory_root, charter_path, dest, keys, slug, unit, args.get("card"),
                                        args.get("input", {}), None, None, "", args.get("upstream"),
                                        item=args.get("item"), allowance=args.get("allowance", ()), ranked=False,
                                        features=features)
    body = text[ROLE_HEAD_RE.search(text).start():].rstrip("\n")
    if item is not None:
        return args, body + "\n"
    writes = keys.get("writes") or "none"
    if writes == "product" and not allowance:
        lines = ("product — no path granted to this render: the role writes only the paths of the unit's "
                 "--dispatch --writes set, which --allowance grants")
    else:
        conf = root / ".memory-tree.conf"
        lines = "\n".join("- " + p for p in lib.derive_allowance(
            {"tag": "role:" + dest, "allowance": writes}, slug, allowance, memory_root,
            lib.read_conf_key(conf, "ROUTED_PATHS") if conf.is_file() else None)) or "none"
    return args, "%s\n\n### allowance\n\n%s\n\n### return\n\n%s\n" % (body, lines, keys.get("return") or "none")


def check_framing_return(text, root, work_order, said, order="", unit=None):
    """The return object of the framing `text`, graded by the one rule both routes share, `--framed-by`'s over a
    transcript and `frame`'s over stdin (TOOL-aCountedHours-26 S3): `lib.check_return` for the prompt writer against its
    `work_order`, a `(path, task_sha)` pair, the `outcome` `framed` and not the refusal arm's, both `job` and
    `nostop`, no line of a `key: value` return left out of every field (TOOL-dUncutBrief-2 S3), and
    `lib.check_authored_lines` over each field of `FRAMING_FIELDS`, a continuation line included. The object is read
    under the template and `answers`, so a line naming a refusal-arm field stays in the framing field it follows; a
    return that is not `framed` is read again beside the arm's fields, its optional ones and `answers`, for its
    `remedy`, so a line naming any of them ends it (TOOL-dUncutBrief-3 S4). RolesError naming the first condition
    that fails, opening with `said`, the route the text came by. Where `order`, the work order's text, hands a batch,
    the object is the entry of `unit` in `tasks`, once every entry is graded (TOOL-dFurnishedOrders-2 S4)."""
    defects = lib.check_return(PROMPT_WRITER, text, root, work_order)
    if defects:
        raise lib.RolesError("%s: the prompt writer's return fails its template: %s"
                             % (said, "; ".join(defects)))
    template = lib.parse_return_template(lib.load_roles(KIT_DIR)[PROMPT_WRITER]["keys"].get("return"))
    fields, left = lib.extract_return_object(text, template + [("answers", "text", True)])
    if fields.get("outcome") != "framed":
        # TOOL-dBoundRoles-26: the prompt writer refuses through the refusal arm, so its fields are read beside the
        # template's and a refusal is named by its `remedy`
        arm = lib.load_refusal_arm()
        fields, _why = lib.extract_return_object(text, [t for t in template if t[0] not in arm["fields"]]
                                                 + [(f, "text", True) for f in arm["fields"]]
                                                 + arm["optional"] + [("answers", "text", True)])
        raise lib.RolesError("%s: the prompt writer returned outcome %s, not framed: %s"
                             % (said, fields.get("outcome"), fields.get("remedy") or "it gave no remedy"))
    if left:
        raise lib.RolesError("%s: %s, so the framing would lose text; every line of a framed return "
                             "sits under one of its fields, each named once" % (said, left))
    units = lib.read_batch_units(order)
    lacking = [] if units else [f for f in ("job", "nostop") if f not in fields]
    if lacking:
        raise lib.RolesError("%s: the prompt writer's framed return lacks %s, which every framing "
                             "carries" % (said, " and ".join(lacking)))
    entries = [("", fields)]
    if units:
        if unit not in units:
            raise lib.RolesError("%s: %s, and the prompt writer's work order is a batch of %s"
                                 % (said, "--unit %s is not in it" % unit if unit else "no --unit", ", ".join(units)))
        # the return check above joined them over the work order's file; a file since removed hands it no units
        unjoined = lib.check_upstream_answers(PROMPT_WRITER, units, fields.get("tasks", []), "tasks")
        if unjoined:
            raise lib.RolesError("%s: the prompt writer's tasks do not frame its batch, so no destination is "
                                 "rendered from them; render the prompt writer again:\n%s" % (said, "\n".join(unjoined)))
        entries = [(entry["unit"] + " ", entry) for entry in fields["tasks"]]
        fields = next(entry for entry in fields["tasks"] if entry["unit"] == unit)
    # TOOL-dBoundRoles-43 S36: a framing field is placed unfenced in the hashed task, so before any is placed a
    # line an executor reads as a heading, a fact line, a marker line or a framing line refuses, naming the field
    # and the line, through the authored-line rule a typed input meets
    forged = [ln for named, entry in entries for field, _head in FRAMING_FIELDS if field in entry
              for ln in lib.check_authored_lines(str(entry[field]).replace("\r\n", "\n"), named + field)]
    if forged:
        raise lib.RolesError("%s: the prompt writer's return places an executor-shaped line in the task, "
                             "so nothing is rendered:\n%s" % (said, "\n".join(forged)))
    return fields


def resolve_unit_spec(root, memory_root, slug, unit):
    """The repo-relative path of the unit's spec (TOOL-dFurnishedOrders-2 S1): the one file under the build's `spec/`
    folder whose first line defines `unit`, the rule `resolve_build_ledger` reads ids by; None where there is none, and
    RolesError naming both where two do."""
    folder = root / memory_root / "builds" / slug / "spec"
    found = [p.relative_to(root).as_posix() for p in sorted(folder.rglob("*.md"))
             if lib.load_text(p).startswith("# %s — " % unit)] if folder.is_dir() else []
    if len(found) > 1:
        raise lib.RolesError("input:spec — %d files define %s on their first line, %s; one unit keeps one spec"
                             % (len(found), unit, " and ".join(found)))
    return found[0] if found else None


def check_utc_stamp(value):
    """Whether `value` is a UTC stamp, `YYYY-MM-DDTHH:MM:SSZ`, the one shape `owner-question --since` takes. `strptime`
    takes an unpadded field, which the round trip refuses."""
    try:
        return datetime.datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").isoformat() + "Z" == value
    except ValueError:
        return False


def read_run_start(root, build, session=None):
    """The start of the unattended run of `build` that `session` holds, or None (TOOL-aLeanOrder-1): `lease-utc` under
    `## Run facts` of the build's `RUN.md`, `session` this process's own for None. None where `build` may name no folder, the file
    does not read, its `phase` is absent, held, landing or terminal, its `session` is another, or its stamp is of
    another shape, so the caller answers as with no run. The unattended driver passes the same two facts itself.
    WHAT THIS DOES NOT CHECK: that a run whose record still reads live is running."""
    conf = root / ".memory-tree.conf"
    memory_root = lib.read_conf_key(conf, "MEMORY_ROOT") if conf.is_file() else None
    session = session or os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not (build and session and memory_root and PATH_ID_RE.match(build)):
        return None
    try:
        text = lib.load_text(root / memory_root / "builds" / build / "RUN.md")
    except (lib.RolesError, ValueError):
        return None
    facts = {}
    for key, value in re.findall(r"(?m)^(phase|session|lease-utc): *(.*)$", extract_card_section(text, "Run facts") or ""):
        facts.setdefault(key, value.strip())
    if facts.get("phase", "") in ("", "HELD", "LANDING", "LANDED", "ABORTED") or facts.get("session") != session:
        return None
    start = facts.get("lease-utc", "")
    return start if check_utc_stamp(start) else None


def render_scaffold_texts(root, memory_root, slug, role, unit, item):
    """`(opening, blocks)`, what a spec writer's order over an unfilled scaffold adds (TOOL-aLeanOrder-1): the paragraph
    its opening leads with, `COMPLETE_TEXT`, and `CLOSING_TEXT` and `BUDGET_TEXT` as `render_handoff`'s authored blocks.
    `("", [])`, which leaves the order as it was, unless `role` is the spec writer, `item` is None, `SPEC_CHECKER` stands
    beside this kit and `resolve_unit_spec` finds one spec holding `SCAFFOLD_MARKER` on a line outside every fence; it finds
    none for a `unit` of None. Two specs of the unit are no refusal here, since such an order renders."""
    checker = KIT_DIR.parent / SPEC_CHECKER
    if role != "gov-spec-writer" or item is not None or not checker.is_file():
        return "", []
    try:
        spec = resolve_unit_spec(root, memory_root, slug, unit)
    except lib.RolesError:
        return "", []
    if spec is None or not any(SCAFFOLD_MARKER in (line or "")
                               for _n, line in lib.read_unfenced_lines(lib.load_text(root / spec))):
        return "", []
    paths = {"checker": checker, "spec": root / spec, "handoff": KIT_DIR / "handoff.py", "legs": KIT_DIR.parent / lib.GATE_MANIFEST}
    closing = CLOSING_TEXT % {"marker": SCAFFOLD_MARKER, "unit": unit, "slug": slug,
                              **{name: lib.render_script_path(root, path) for name, path in paths.items()}}
    return COMPLETE_TEXT, [(FRAME_BLOCK_SLOTS[CLOSING_HEAD], closing, None), (FRAME_BLOCK_SLOTS[BUDGET_HEAD], BUDGET_TEXT, None)]


def check_batch_bound(root, dest, item, units, inputs):
    """RolesError unless one prompt-writer call may frame every unit of `units` for the role `dest`
    (TOOL-dFurnishedOrders-2 S1 S2 S5): `prompts.batch` reads `per-batch`, a missing policy kit reading `per-task`; the
    batch names the `--item` its tasks share; no `--input spec=` stands for several units; `dest` acts at that item by
    `lib.read_item_matrix`; and the units are no more than `lib.read_agent_limit`. A matrix or a limit nobody answers
    refuses too, since an unread bound is not the absence of one."""
    route = "render one `--for %s` per unit, each with its own --unit" % dest
    unread = []
    value = lib.read_slot_setting("prompts.batch", root, "per-task", unread)
    if value != "per-batch":
        raise lib.RolesError("\n".join(["--unit given %d times: prompts.batch reads %s, so one prompt-writer call frames "
                                        "one task; %s" % (len(units), value, route)] + ["note — " + ln for ln in unread]))
    if item is None:
        raise lib.RolesError("--unit given %d times with no --item: a batch is the tasks one step sends to one role, so "
                             "pass the --item <tag> they share, or %s" % (len(units), route))
    if "spec" in inputs:
        raise lib.RolesError("--input spec= beside %d units: one path is one unit's spec, and each unit's is the file "
                             "under the build's spec/ folder whose first line defines its id; drop the flag" % len(units))
    matrix = lib.read_item_matrix(KIT_DIR)
    if matrix is None:
        raise lib.RolesError("--unit given %d times: no loop kit resolves to say whether %s acts at %s; %s"
                             % (len(units), dest, item, route))
    if not any(item in tags for tags in matrix["roles"].get(dest, {}).values()):
        raise lib.RolesError("--item %s: %s does not act at that item, so its tasks are no batch of it" % (item, dest))
    limit = lib.read_agent_limit(root)
    if limit is None or len(units) > limit:
        raise lib.RolesError("--unit given %d times: runtime.agents-in-flight %s; %s" % (
            len(units), "is unread" if limit is None else "allows %d agents at once" % limit, route))


def read_framing(root, slug, agent_id, unit=None):
    """`(fields, framed_by)` of the prompt writer whose agent id `--framed-by` names (TOOL-dBoundRoles-4 S3):
    its transcript `agent-<id>.jsonl` under the `subagents` folder of the session `resolve_session_file` finds
    with no `--session` (§8 F6), the id admitted only in `PATH_ID_RE`'s shape, as `print_agent_lines` finds one;
    its type, the `.meta.json` `agentType` `load_agent_transcript` reads, `gov-prompt-writer`; its first `user`
    record opening with the marker of a `gov-prompt-writer` work order of build `slug`, read by
    `lib.extract_prompt_marker`; and its last assistant text, `load_agent_transcript`'s `last`, passing
    `check_framing_return` against that work order. `fields` is the return object,
    `framed_by` the `<prompt path> task-sha=<12hex>` of that marker, and the third item the agent transcript's
    path, where a bounded population's full list stays (TOOL-dBoundRoles-23 S3). RolesError naming each failed
    condition.

    A BATCH (TOOL-dFurnishedOrders-2 S4): where that work order hands several units, `lib.read_batch_units`', the
    return carries `tasks` in place of the top-level `job` and `nostop`, `fields` is the entry of `unit`, and a `unit`
    outside the batch refuses. Every entry is graded, by the return check (TOOL-dFurnishedOrders-29 S13) and the
    authored-line rule, whichever unit is rendered, so one failing entry refuses every destination."""
    if not PATH_ID_RE.match(agent_id):
        raise lib.RolesError("--framed-by '%s' is not an agent id of letters, digits, '_' and '-'" % agent_id[:80])
    session, why = resolve_session_file(root, None)
    if session is None:
        raise lib.RolesError("--framed-by %s: no session transcript to find the prompt writer in — %s"
                             % (agent_id, why))
    path = resolve_agent_transcript(derive_session_dir(session), agent_id)
    if not path.is_file():
        raise lib.RolesError("--framed-by %s: no agent transcript %s; spawn the prompt writer in this session "
                             "first and pass the agent id its call returned" % (agent_id, path.as_posix()))
    turns = load_agent_transcript(path)
    kind = turns["type"]
    if kind != PROMPT_WRITER:
        raise lib.RolesError("--framed-by %s: the agent's type is %s, not %s; only the prompt writer's return "
                             "frames a task" % (agent_id, kind or "unknown, its .meta.json naming none", PROMPT_WRITER))
    first, last = turns["first"], turns["last"]
    marker = lib.extract_prompt_marker(first) if first else None
    if marker is None or marker.group("role") != PROMPT_WRITER:
        raise lib.RolesError("--framed-by %s: the transcript's first record opens with no gov:handoff marker of a "
                             "%s work order, so its return answers no rendered task" % (agent_id, PROMPT_WRITER))
    if marker.group("build") != slug:
        raise lib.RolesError("--framed-by %s: the prompt writer's work order %s is build %s's, not %s's"
                             % (agent_id, marker.group("path"), marker.group("build"), slug))
    if last is None:
        raise lib.RolesError("--framed-by %s: the prompt writer left no return text" % agent_id)
    work_order = (marker.group("path"), marker.group("task_sha"))
    # a pointer prompt's first record names the order and holds none of it, so the batch is read off the order's file
    source = root / marker.group("path")
    order = lib.load_text(source) if source.is_file() else first
    fields = check_framing_return(last, root, work_order, "--framed-by %s" % agent_id, order, unit)
    return fields, lib.derive_answers_value(*work_order), path.as_posix()


def check_entry_points(root, text, notes):
    """One refusal line per bad entry of a framing's `open` field `text`, naming the entry (TOOL-aCountedHours-27 S2);
    `[]` where every one holds. An entry is `- <path>` or `- <path>#<symbol>`, one a line, at least one and at most
    `lib.FRAME_LIST_BOUND` of them. Its path is a file git tracks under `root`, spelled exactly, and present in the
    working tree; its symbol one the playbook kit's `positional.read_symbol_defs` finds defined in that file, which
    reads py, sh and js alone. With no playbook kit the paths are graded and one line on `notes` says the symbols
    were not."""
    out, entries = [], []
    lines = [line for line in text.replace("\r\n", "\n").split("\n") if line.strip()]
    if not 1 <= len(lines) <= lib.FRAME_LIST_BOUND:
        return ["open — it lists %d entries, not 1 to %d: name the files to open first, most useful first"
                % (len(lines), lib.FRAME_LIST_BOUND)]
    for line in lines:
        m = ENTRY_POINT_RE.match(line)
        if m:
            entries.append(m.groups())
        else:
            out.append("open — `%s` is neither `- <path>` nor `- <path>#<symbol>`" % line.strip()[:120])
    if not entries:
        return out
    try:
        tracked = set(git(root, "--literal-pathspecs", "ls-files", "-z", "--", *{p for _e, p, _s in entries}).split("\0"))
    except subprocess.CalledProcessError as e:   # a path outside the repository, which git's line names
        return out + ["open — git ls-files: %s" % ((e.stderr or "").strip().split("\n")[0] or "exit %d" % e.returncode)]
    positional = None
    if any(symbol for _e, _p, symbol in entries):
        try:
            kit = str(lib.resolve_kit_dir("playbook", "positional.py", KIT_DIR))
            if kit not in sys.path:
                sys.path.insert(0, kit)
            import positional  # the playbook kit's symbol reader, found above
        except (LookupError, ImportError) as exc:
            if notes is not None:
                notes.append("open — unarmed: no playbook kit holds positional.py, so no entry point's symbol was "
                             "graded: %s" % exc)
    for entry, path, symbol in entries:
        if path not in tracked or not (root / path).is_file():
            out.append("open — `%s`: %s is no file git tracks in this tree" % (entry, path))
        elif symbol and positional is not None:
            if path.rsplit(".", 1)[-1] not in positional.SYMBOL_EXTENSIONS:
                out.append("open — `%s`: a symbol is read in %s files alone; name the path, `- %s`"
                           % (entry, ", ".join(positional.SYMBOL_EXTENSIONS), path))
            elif symbol not in positional.read_symbol_defs(
                    path, (root / path).read_text(encoding="utf-8", errors="replace")):
                out.append("open — `%s`: %s defines no %s" % (entry, path, symbol))
    return out


def read_spec_commit(root, rel, rev):
    """The full sha of the commit that minted the revision of the spec at `rel`, or None where no commit did: the
    newest one that changed how often `rev`, the header's `· rev-<N> ·`, stands in the file. The spec's last commit
    is no answer, since a status flip or a re-rendered records region moves it with no change of design
    (TOOL-aCountedHours-27 §8 F1)."""
    return git(root, "log", "-1", "--format=%H", "-S" + rev, "--", rel).strip() or None


def render_spec_drift(root, rel):
    """The text of `input:spec-drift` (TOOL-aCountedHours-27 S4): what moved under the spec at `rel` since the commit
    that minted its current revision, `read_spec_commit`'s. Its declared paths are the words the memory-tree kit's
    `design_lib.read_spec_writes` finds under `### Files touched` that `DECLARED_PATH_RE` reads as a path. It lists
    each one gone since, each absent then and now, which the spec creates or misspells, and the commits since that
    touch one, newest first, at most `lib.FRAME_LIST_BOUND` of them under a whole count. A count of none prints as
    0. TOOL-aCountedHours-30 S2: the unit's own commits, whose subject names the one id the spec's first line names,
    and each path whose newest deletion is one of them, stand under two headings of their own and in neither list
    above; a first line naming no id prints one `not told apart` line there, and every commit is listed as drift.
    Where nothing can be measured it is one line opening `unarmed — ` or `unmeasured — `, so no state refuses the
    render. WHAT IT DOES NOT CHECK: a path the spec cites elsewhere, an own commit whose subject names no id or
    several, which is listed as drift, nor a clone cut short, whose first commit reads as the one that minted every
    revision it holds."""
    try:
        kit = str(lib.resolve_kit_dir("memory-tree", "design_lib.py", KIT_DIR))
        if kit not in sys.path:
            sys.path.insert(0, kit)
        import design_lib  # the memory-tree kit's spec readers, found above
    except (LookupError, ImportError):
        return "unarmed — no memory-tree kit holds design_lib.py, so nothing was measured"
    text = lib.load_text(root / rel)
    rev = SPEC_REV_RE.search(text)
    if not rev:
        return "unmeasured — %s carries no status header with a rev" % rel
    name = rev.group(1).strip("· ")
    paths = [w for w in design_lib.read_spec_writes(text) or () if DECLARED_PATH_RE.match(w) and ".." not in w.split("/")]
    if not paths:
        return "unmeasured — %s declares no path under Files touched" % rel
    try:
        since = read_spec_commit(root, rel, rev.group(1))
        if since is None:
            return "unmeasured — no commit in this clone minted %s of %s" % (name, rel)
        own_id = LABEL_UNIT_RE.search(text.split("\n", 1)[0])
        own_id = own_id.group(0) if own_id else None

        def check_own_subject(subject):
            return own_id is not None and extract_label_unit(subject) == own_id

        def read_drift_log(*args):
            return git(root, "--literal-pathspecs", "log", *args[:-1], since + "..HEAD", "--", *args[-1])

        commits, own = [], []
        for line in filter(None, read_drift_log("--format=%h %s", paths).split("\n")):
            (own if check_own_subject(line.partition(" ")[2]) else commits).append(line)
        gone, own_gone, never = [], [], []
        for path in paths:   # held at HEAD, else at the minting commit, else at neither
            at = next((at for at in ("HEAD", since) if subprocess.run(
                ["git", "-C", str(root), "cat-file", "-e", "%s:%s" % (at, path.rstrip("/"))],
                capture_output=True, stdin=subprocess.DEVNULL).returncode == 0), None)
            if at == since:
                deleted = read_drift_log("-1", "--diff-filter=D", "--format=%s", [path])
                (own_gone if check_own_subject(deleted) else gone).append(path)
            elif at is None:
                never.append(path)
    except subprocess.CalledProcessError as e:
        verb = next(a for a in e.cmd[3:] if not a.startswith("-"))   # past `git -C <root>`
        return "unmeasured — git %s: %s" % (verb, (e.stderr or "").strip().split("\n")[0] or "exit %d" % e.returncode)

    def render_commit_list(head, lines, tail=""):
        rows = ["%s: %d%s" % (head, len(lines), ", newest first" if lines else "")]
        rows += ["- " + c for c in lines[:lib.FRAME_LIST_BOUND]]
        if len(lines) > lib.FRAME_LIST_BOUND:
            rows.append("… and %d more; git log --oneline %s..HEAD -- <the declared paths> lists them%s"
                        % (len(lines) - lib.FRAME_LIST_BOUND, since[:12], tail))
        return rows

    out = ["spec %s · %s · minted at %s · %d declared path(s)" % (rel, name, since[:12], len(paths)),
           "gone since: %d" % len(gone), *("- " + p for p in gone),
           "absent then and now: %d" % len(never), *("- " + p for p in never),
           *render_commit_list("commits since on a declared path", commits,
                               ", this unit's own commits too" if own_id else "")]
    if own_id is None:
        out.append("this unit's own commits: not told apart — %s names no unit id in its first line" % rel)
    else:
        out += [*render_commit_list("this unit's own commits, %s" % own_id, own, ", the others too"),
                "gone by this unit's own commits: %d" % len(own_gone), *("- " + p for p in own_gone)]
    return "\n".join(out)


def render_framing_blocks(fields, framed_by, transcript=None):
    """One `### <block key>` block per `FRAMING_FIELDS` field `fields` carries, in that order, each holding the
    field's text verbatim, its trailing newlines dropped, and `### framing:job` closing with the line
    `Framed by: <framed_by>` (TOOL-dBoundRoles-4 S3). The blocks are authored text, unfenced.
    TOOL-dBoundRoles-23 S3: `### framing:population` past `lib.FRAME_LIST_BOUND` entries renders its text up to
    the entry after the bound and closes with `POPULATION_OVERFLOW`, naming `transcript`, where the full list
    stays; and with a population, `### framing:no-stop` closes with `INCOMPLETE_LINE`."""
    out = []
    for field, head in FRAMING_FIELDS:
        if field in fields:
            text = str(fields[field]).replace("\r\n", "\n").rstrip("\n")
            if field == "job":
                text += "\n\n%s %s" % (FRAMED_BY_LEAD, framed_by)
            entries = measure_population_entries(text) if field == "population" else []
            if len(entries) > lib.FRAME_LIST_BOUND:
                text = "\n".join(text.split("\n")[:entries[lib.FRAME_LIST_BOUND]]).rstrip("\n")
                text += "\n\n" + POPULATION_OVERFLOW % (len(entries) - lib.FRAME_LIST_BOUND,
                                                        transcript or "the prompt writer's return")
            if field == "nostop" and "population" in fields:
                text += "\n\n" + INCOMPLETE_LINE
            out.append("### %s\n\n%s" % (head, text))
    return out


def read_agent_root(root, notes):
    """`builds.agent-root` at `root`'s landed revision (TOOL-dTotalRecall-4 S6): `work-order` or `readme`.
    The memory-tree kit is found by `resolve_kit_dir` beside this kit, as `roles_lib.read_workflow_order`
    reaches the loop kit, and its `read_policy_value` reads the key. No kit resolving (LookupError, or an
    ImportError), a reader that refuses (ValueError) or a value outside the catalogue's two applies the
    catalogue default and appends one note naming why, as `roles_lib.read_cap_answer` falls back."""
    try:
        kit = str(lib.resolve_kit_dir("memory-tree", "tree_lib.py", KIT_DIR.parent))
        if kit not in sys.path:
            sys.path.insert(0, kit)
        import tree_lib  # the memory-tree kit's policy reader, found above
        value = tree_lib.read_policy_value("builds.agent-root", root)
        if value not in AGENT_ROOT_LINES:
            raise ValueError("builds.agent-root read %r, outside %s" % (value, ", ".join(AGENT_ROOT_LINES)))
        return value
    except (LookupError, ImportError, ValueError) as exc:
        if notes is not None:
            notes.append("builds.agent-root did not read, so the root is the default %s: %s"
                         % (AGENT_ROOT_DEFAULT, exc))
        return AGENT_ROOT_DEFAULT


def read_reuse_slot(root, slug, unit, role):
    """The text of the `task:reuse` block for `unit` (TOOL-dLinkedLibrary-2 S8), or None where it hands
    none: the codebase-map kit's `house_index.py --slot` run as a subprocess under CHECKER_BOUND_S, the kit
    found by `resolve_kit_dir`, its non-empty stdout the block. No resolver, a run past the bound or a refusal
    hands `not searched — <why>` under `reuse.delivery` `rendered`, the default, and nothing under `on-demand`."""
    try:
        script = lib.resolve_kit_dir("codebase-map", "house_index.py", KIT_DIR) / "house_index.py"
        text, why = lib.run_slot_reader([script, "--slot", slug, unit, "--role", role], root, CHECKER_BOUND_S)
        text = text.strip()
    except LookupError as exc:
        why, text = str(exc).split("\n")[0], ""
    if why is not None:
        try:
            delivery = lib.read_policy_setting("reuse.delivery", root, with_default=True) or "rendered"
        except lib.RolesError:
            delivery = "rendered"
        text = "not searched — %s" % why if delivery == "rendered" else ""
    return text or None


def read_house_index_slot(root, notes=None):
    """`(block, fences)` of the reuse scout's `### house-index` slot as `roles.orientation.house-index` says
    (TOOL-dFurnishedOrders-11 S4), or None under `off`. `handed` runs the codebase-map kit's `house_index.py` bare, under
    HOUSE_INDEX_BOUND_S, and carries its whole output in `lib.render_handed_fence`, so no heading of the index is a block
    of the order; `pointer` carries the command and runs nothing. `not-installed` names why: no such program, or under
    `handed` a run that refused, printed nothing or passed the bound. `fences` is what `derive_block_extents` reads,
    None for a block with no handed content."""
    value = lib.read_slot_setting("roles.orientation.house-index", root, "handed", notes)
    if value == "off":
        return None
    try:
        script = lib.resolve_kit_dir("codebase-map", "house_index.py", KIT_DIR) / "house_index.py"
    except LookupError:
        return lib.render_slot("house-index", "not-installed",
                               "no codebase-map kit holds house_index.py in this install"), None
    if value == "pointer":
        return lib.render_slot("house-index", "filled", "python %s" % lib.render_script_path(root, script)), None
    text, why = lib.run_slot_reader([script], root, HOUSE_INDEX_BOUND_S)
    if why is None and not text.strip():
        why = "house_index.py printed nothing"
    if why is not None:
        return lib.render_slot("house-index", "not-installed", why), None
    fence = lib.render_handed_fence(text)
    return lib.render_slot("house-index", "filled", fence), [(0, fence)]


def read_item_seed(root, slug, unit, item, question=None):
    """The paths the item `item` seeds for `unit` (TOOL-dFurnishedOrders-11 S3), the loop kit's `loop_lib.py seed` run
    under DECLARATION_BOUND_S, or one str, why there are none: no item, no loop kit, an `unarmed` line, a refusal or an
    item that seeds nothing."""
    if item is None:
        return "the work order names no item, so it has no write set"
    try:
        script = lib.resolve_kit_dir("loop", "loop_lib.py", KIT_DIR) / "loop_lib.py"
    except LookupError:
        return "no loop kit to resolve the item's write set"
    more = [w for flag, v in (("--unit", unit), ("--question", question)) if v for w in (flag, v)]
    text, why = lib.run_slot_reader([script, "seed", item, "--build", slug, *more], root, DECLARATION_BOUND_S)
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if why:   # the verb prints a definition's refusal on stdout and every other on stderr
        return lines[-1] if lines else why
    if lines and lines[0].startswith("unarmed — "):
        return lines[0]
    return lines or "the item %s seeds no path" % item


def read_order_problems(root, item, read_seed):
    """`(block, fences, ids)` of the `### problems` slot of a work order cut for the item `item`
    (TOOL-dFurnishedOrders-20 S5): the problems of the remote's register whose subject meets a path `read_seed`
    answers, one `finding` row each, and the ids `problem#<id>` the return answers them by. `read_seed` answers the
    item's seed paths, or one str, why there are none, which the slot reads `not-installed` with.

    The unattended kit's `--problems-for` does the read and the meet, afresh on each call, under PROBLEMS_BOUND_S, and
    its own state is the slot's; no such kit, no bash or an answer with no state line reads `not-installed`, naming
    why, so a register nobody read is never an empty one. A row's text is another session's, so the rows sit in one
    handed fence, where no line of them is a heading or an anchor of this order; `fences` is what the render's extents
    read, None with no row. WHAT THIS DOES NOT CHECK: that a problem still holds; and a problem filed on a subject that
    is no path, which the verb counts on its own state line and this slot does not show."""
    def render_absent(why):
        return lib.render_slot("problems", "not-installed", why), None, []
    seed = read_seed()
    if isinstance(seed, str):
        return render_absent(seed)
    try:
        script = lib.resolve_kit_dir(MAIL_HOME, MAIL_SCRIPT, KIT_DIR) / MAIL_SCRIPT
    except LookupError:
        return render_absent("no unattended kit reads the problem register")
    bash = resolve_bash()
    if not bash:
        return render_absent("no bash runs the unattended kit's --problems-for")
    text, why = lib.run_slot_reader([script.as_posix(), "--problems-for", item], root, PROBLEMS_BOUND_S, program=bash,
                                    stdin="".join(p + "\n" for p in seed))
    lines, lead = text.split("\n"), "problems-for %s · " % item
    at = next((n for n, ln in enumerate(lines) if ln.startswith(lead)), None)
    if at is None:   # a refusal of the driver's own, on stdout, or why it gave no answer
        return render_absent(next((ln.strip() for ln in lines if ln.strip()), why or "--problems-for printed nothing"))
    state, _, reason = lines[at][len(lead):].partition(": ")
    if state == "not-installed":
        return render_absent(reason)
    rows = [ln for ln in lines[at + 1:] if lib.extract_row_ids([ln])]
    if not rows:
        return lib.render_slot("problems", "searched-empty"), None, []
    fence = lib.render_handed_fence("\n".join(rows))
    return lib.render_slot("problems", "filled", fence), [(0, fence)], lib.extract_row_ids(rows)


def read_stale_records(root, keys, notes):
    """`{fact key: "<source path>@<blob12|absent>"}` for each of `keys` that is a `claimed` `record:` key of a file
    older than a source it cites (TOOL-dFurnishedOrders-1 S6): the codebase-map kit's `map_diff.py
    --stale-records`, found by `resolve_kit_dir` and run once under CHECKER_BOUND_S over every such record, the
    card's `card/<session id>` left out. No such key runs nothing. A record nobody checked reads
    `lib.FACT_UNCHECKED` (TOOL-dFurnishedOrders-29 S23), so it never passes for a fresh one: every one of them with no
    kit, a run past the bound or a refusal, which appends one `recall unchecked: <why>` note, and each one the verb
    prints as `unmeasured`, with a note of its own."""
    held = {k: k[len("record:"):].rsplit("@", 1)[0] for k in keys if k.startswith("record:")
            and not k.startswith("record:card/") and lib.derive_fact_class(k, root) == "claimed"}
    if not held:
        return {}
    try:
        script = lib.resolve_kit_dir("codebase-map", "map_diff.py", KIT_DIR) / "map_diff.py"
        text, why = lib.run_slot_reader([script, "--stale-records", *sorted(set(held.values()))], root, CHECKER_BOUND_S)
    except LookupError as exc:
        text, why = "", str(exc).split("\n")[0]
    said = [] if why else text.splitlines()
    if notes is not None:
        notes += ["recall unchecked: %s" % ln for ln in ([why] if why else said) if why or " unmeasured: " in ln]
    marks = dict(ln.split(" stale=", 1) for ln in said if " stale=" in ln)
    for path in set(held.values()):
        if why or any(ln.startswith(path + " unmeasured: ") for ln in said):
            marks[path] = lib.FACT_UNCHECKED
    return {k: marks[path] for k, path in held.items() if path in marks}


def read_open_repairs(root, notes):
    """The open repairs a render carries (TOOL-dFurnishedOrders-14 S6): `extract_repair_asks` over the memory-tree
    kit's `gen_build_index.py --asks --json`, each `{"id", "handed", "found", "read"}`, `read` the last `read=` key the
    ask holds, the newest finding's. The verb leaves out an ask that is CLOSED or WONTDO, and every other status is
    carried, since a unit that picked the ask up has not fixed the record yet. A verb that does not answer, or rows that
    hold no `data`, carry nothing and append one note to `notes`, when a list is given; so does each ask whose keys
    `lib.check_repair_fields` refuses, left out."""
    said, out = [], []
    try:
        held = extract_repair_asks(root, run_memory_tool(root, "gen_build_index.py", "--asks", "--json"))
    except lib.RolesError as e:
        held, said = [], ["repairs unread: %s" % str(e).split("\n")[0]]
    for ask in held:
        repair = {"id": ask["id"], "handed": ask["handed"], "found": ask["text"], "read": (ask["reads"] or [None])[-1]}
        defects = lib.check_repair_fields(repair)
        if defects:
            said.append("the repair ask %s is not carried: %s" % (ask["id"], defects[0]))
        else:
            out.append(repair)
    if notes is not None:
        notes.extend(said)
    return out


def derive_repair_carry(repairs, key):
    """`(own, beside)` of the fact keyed `key` against `repairs`, `read_open_repairs`' (TOOL-dFurnishedOrders-14 §4 "The
    carry"), each one returned taken out of `repairs`, so an order hands it once: `own` the repair handed in the
    fact's place, or None, and `beside` those handed after it. A `blob:` excerpt whose key is the repair's `handed` is
    replaced. A wider excerpt `lib.check_answered_range` finds covering it at the same blob, the `record:` of its file at
    that blob, and any other key equal to it, a value handed whole, keep their text and take the repair beside."""
    own, beside, cut = None, [], lib.parse_blob_key(key)
    for repair in list(repairs):
        at = lib.parse_blob_key(repair["handed"])
        if cut and own is None and key == repair["handed"]:
            own = repair
        elif key == repair["handed"] or (at and (
                key == "record:%s@%s" % (at["path"], at["blob12"])
                or (cut and lib.check_answered_range([cut], at["path"], at["blob12"], at["lo"], at["hi"])))):
            beside.append(repair)
        else:
            continue
        repairs.remove(repair)
    return own, beside


def derive_repair_stale(root, key):
    """`<source path>@<blob12|absent>` where the source of the fact key `key`, a repair's `read=`, no longer holds the
    blob it was cut at, else None (TOOL-dFurnishedOrders-14 S6). The key was typed by an agent, so a path leaving the
    repository reads as absent, as a missing file and a session with no card do; a `cmd:` key names no source."""
    form, _, rest = key.partition(":")
    if form == "cmd":
        return None
    ref, _, cut = rest.rpartition("@")
    if form == "record" and ref.startswith("card/"):
        source = resolve_card_path(root, None, ref[5:])[0] if PATH_ID_RE.match(ref[5:]) else None
    else:
        source = pathlib.Path(os.path.normpath(root / ref))
        source = source if root in source.parents and source.is_file() else None
    now = lib.derive_fact_key("record", ref, source.read_bytes()).rsplit("@", 1)[1] if source else "absent"
    return None if now == cut[:12] else "%s@%s" % (ref, now)


def render_repair_part(root, head, repair):
    """`(text, fence)` of a carried repair's block under the heading `head` (TOOL-dFurnishedOrders-14 S6): its fact line,
    keyed by what the finding role read and always `claimed`, a correction being a judgment until the producer's record
    is fixed, then the fenced finding."""
    fence = lib.render_handed_fence("handed %s · found %s · ask %s" % (repair["handed"], repair["found"], repair["id"]))
    line = lib.render_fact_line(repair["read"], root, derive_repair_stale(root, repair["read"]), "claimed")
    return "### %s\n\n%s\n\n%s" % (head, line, fence), fence


def read_bug_class_slot(root, inputs, role=None, slug=None, unit=None):
    """The `### bug-classes` block of a unit's work order (TOOL-dFurnishedOrders-4 S4): `lib.render_slot` over the
    classes the spec that `inputs` hands names, `searched-empty` where it hands none or the spec names none. A
    `gov-spec-writer` order handed no spec carries the classes the unit's newest scout record names instead
    (`lib.read_scout_bug_class_names`, TOOL-dIndexedDesign-14 S11). The memory-tree kit's `gotchas.py --for-names`,
    found by `resolve_kit_dir` and run by `lib.run_slot_reader` under CHECKER_BOUND_S, fills it; no such kit is
    `not-installed`. A name the lookup refuses, or a lookup that does not answer, raises RolesError naming the spec or
    the scout record and why, so an unknown class is never an empty slot."""
    head = lib.BUG_CLASS_HEAD
    try:
        if inputs.get("spec"):
            rel, _raw, text = read_repo_file(root, "input:spec", inputs["spec"])
            try:
                names = lib.read_bug_class_names(text)
            except lib.RolesError as exc:
                raise lib.RolesError("%s: %s" % (rel, exc))
        elif role == "gov-spec-writer":
            head = "## Bug classes"
            rel, names = lib.read_scout_bug_class_names(root, slug, unit)
        else:
            names = []
        if not names:
            return lib.render_slot("bug-classes", "searched-empty")
        script = lib.resolve_kit_dir("memory-tree", "gotchas.py", KIT_DIR) / "gotchas.py"
    except LookupError:
        return lib.render_slot("bug-classes", "not-installed", "no memory-tree kit; read the %s's %s"
                               % ("spec" if inputs.get("spec") else "newest scout record", head))
    said, why = lib.run_slot_reader([script, "--for-names", *names], root, CHECKER_BOUND_S,
                                    "%s: the lookup of its %s refused" % (rel, head))
    if why or not said.strip():
        raise lib.RolesError("%s: its %s could not be looked up — %s" % (rel, head, why or "gotchas.py printed nothing"))
    return lib.render_slot("bug-classes", "filled", said.strip())


def render_tag_command(root, kit, verb, tag):
    """The command line that runs `verb` of the tag reader in the playbook kit at `kit` over `tag`, its script's path
    `lib.render_script_path`'s."""
    return "python %s %s %s" % (lib.render_script_path(root, kit / "gov_tag.py"), verb, tag)


def render_order_instructions(root, role, item, features):
    """The `### instructions` block of the work order the slot `role` is cut for `item` (TOOL-dFurnishedOrders-18 S2):
    each instruction unit the tags `features` add to the role's load set, one line per unit as `instructions.slices`
    says, its text under `handed` and the command that shows it under `pointer`.

    The units are the `feature · ` lines of the playbook kit's `load_sets.py derive`, so one that another part of the
    set also selects, already in the role's static block, is not repeated. `searched-empty` where the part adds none;
    `not-installed`, naming why, with no feature, no such kit, an unarmed selector or a run that refused. WHAT THIS DOES
    NOT CHECK: that the features are the order's own, which is their reader's to hold."""
    def render_absent(why):
        return lib.render_slot("instructions", "not-installed", why)
    if not features:
        return render_absent(NO_FEATURES)
    try:
        kit = lib.resolve_kit_dir("playbook", "load_sets.py", KIT_DIR)
    except LookupError:
        return render_absent("no playbook kit selects a feature's instruction units")
    asked = [w for tag in features for w in ("--feature", tag)]
    text, why = lib.run_slot_reader([kit / "load_sets.py", "derive", "--root", root, "--reader", "role." + role,
                                     "--item", item, *asked], root, DECLARATION_BOUND_S)
    lines = [ln for ln in text.split("\n") if ln.strip()]
    if why:   # the verb prints its refusals on stdout
        return render_absent(lines[-1] if lines else why)
    unarmed = next((ln for ln in lines if ln.startswith("feature — unarmed — ")), None)
    if unarmed:
        return render_absent(unarmed)
    units = [ln.split(" · ", 2)[1:] for ln in lines if ln.startswith("feature · ")]
    if not units:
        return lib.render_slot("instructions", "searched-empty")
    pointer = lib.read_slice_mode(root) == "pointer"
    return lib.render_slot("instructions", "filled", "\n".join(
        "- %s · %s" % (tag, render_tag_command(root, kit, "show", tag) if pointer else said) for tag, said in units))


def read_code_notes(root, features, delivery="work-order"):
    """`(rows, rest)` for `lib.render_code_notes_slot`, the notes of the tags `features` (TOOL-dFurnishedOrders-18 S4 S5):
    `rest` the command per tag that prints its whole bundle, and `rows` one text per printed row of the playbook kit's
    `gov_tag.py bundle`, tag by tag, its path and span with its content lines under it, or under the `delivery`
    `on-demand` those commands alone. None for `rows` with no feature, no such kit or a bundle that refused, `rest`
    then why, empty for the first two. Each
    bundle inlines at most the slot's cap, and nothing is cut here: the slot's renderer makes the one cut."""
    try:
        kit = lib.resolve_kit_dir("playbook", "gov_tag.py", KIT_DIR) if features else None
    except LookupError:
        kit = None
    if kit is None:
        return None, ""
    queries = [render_tag_command(root, kit, "bundle", tag) for tag in features]
    rest, rows = "; ".join(queries), []
    if delivery == "on-demand":
        return queries, rest
    for tag in features:
        text, why = lib.run_slot_reader([kit / "gov_tag.py", "bundle", tag, "--inline", "--bytes",
                                         lib.CODE_NOTES_BYTES], root, BUNDLE_BOUND_S)
        if why:
            return None, why
        for ln in text.split("\n"):
            if ln.startswith("tags:     | "):   # a content line of the row above it
                rows[-1] += "\n" + ln[len("tags:     "):]
            elif ln.startswith("tags:   "):
                rows.append(ln[len("tags:   "):])
    return rows, rest


class ReadRefused(lib.RolesError):
    """TOOL-dTotalRecall-9 S8: the memory read set refused, so the render is refused, exit 2."""


def check_memory_reads(root, role, keys):
    """`(reads, report)` of `--read`'s keys (TOOL-dTotalRecall-9 S8): the memory-tree kit's `gov_record.py
    budget` run as a subprocess, the kit found by `resolve_kit_dir` as the load-set check finds its kit;
    `reads` its `read` lines less the word, `report` its over-budget line where it printed one. Its refusal,
    or no kit, raises ReadRefused naming why. The slices sit outside the load-set budget and its
    route-back: their one cap is `memory.item-budget`."""
    try:
        kit = lib.resolve_kit_dir("memory-tree", "gov_record.py", KIT_DIR)
    except LookupError as exc:
        raise ReadRefused("--read — no memory-tree kit to measure the read set: %s" % exc)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    try:
        argv = [sys.executable, str(kit / "gov_record.py"), "budget", "--role", role, *keys]
        status, out, err = lib.run_bounded(argv, str(root), 600, env=env)
        if status == "TIMEOUT":
            raise subprocess.TimeoutExpired(argv, 600)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ReadRefused("--read — the read budget did not run: %s" % exc)
    lines = [ln for ln in (out + err).splitlines() if ln.strip()]
    if status != 0:
        raise ReadRefused("\n".join(lines) or "--read — the read budget exited %d" % status)
    return ([ln[len("read "):] for ln in lines if ln.startswith("read ")],
            [ln for ln in lines if ln.startswith("memory over budget:")])


def check_brief_row(root, slug, unit, notes):
    """RolesError unless the run record at HEAD holds a usable brief row for `unit`, or owes it none
    (TOOL-aPunctualBrief-2): the unattended kit's `brief_row.py at <slug> <unit> --tree HEAD` answers, its line closing
    the refusal. HEAD and not the index: a row that is only staged lands beside the pass it should precede. Only the
    reader's own refusing line refuses, never a traceback's exit 1. With no such kit, or no answer, one line on `notes`
    says nobody asked; a `--for` render keeps no note of its destination's, and `frame` prints it. WHAT IT DOES NOT
    CHECK: a prompt typed by hand, which the spawn guard refuses, and a unit the main session builds itself."""
    try:
        script = lib.resolve_kit_dir(MAIL_HOME, BRIEF_ROW_SCRIPT, KIT_DIR) / BRIEF_ROW_SCRIPT
        said, why = lib.run_slot_reader([script, "at", slug, unit, "--tree", "HEAD"], root, CHECKER_BOUND_S)
    except LookupError as exc:
        said, why = "", str(exc)
    if why and said.startswith(BRIEF_ROW_UNUSABLE):
        home = script.parent.relative_to(root) if root in script.parents else script.parent
        raise lib.RolesError("%s has no usable brief row in the run record at HEAD, so no work order is cut for it. Run "
                             "bash %s/unattended.sh --brief %s --unit %s --path <the brief>, then commit RUN.md and the brief "
                             "in a records commit ending 'Pass: none': %s" % (unit, home.as_posix(), slug, unit, said.strip()))
    if why and notes is not None:
        notes.append("no brief row was asked for: %s" % why)


def render_handoff(root, memory_root, charter_path, role, keys, slug, unit, card_arg, inputs, out_path,
                   notes=None, tail="", upstream=None, item=None, allowance=(), for_role=None, framed_by=None,
                   ranked=True, memory_reads=(), framed=None, features=(), batch=()):
    """`(path, text, task_part)` of the prompt file; raises RolesError naming every key that refused.
    The charter library's notes are appended to `notes` when a list is given; `tail` goes before
    the derived name's `.md`; `upstream` is the rows file `--upstream` names, the `upstream:rows` source;
    `item` the item tag the marker's `item=` carries, `-` when None (TOOL-dBoundRoles-17 S3), a tag
    outside `ITEM_VALUE_RE` refused before anything is read. With `item`, its declaration is read from the loop
    kit and the task closes with `render_work_order_blocks`' texts (TOOL-dBoundRoles-3 S2), its allowance
    `lib.derive_allowance`'s over `allowance`, the paths `--allowance` grants. With `for_role`, `--for`'s
    destination (TOOL-dBoundRoles-4 S1), `input:work-order` is `render_for_work_order`'s, the item and the
    allowance are the destination's, and this marker carries `item=-`. With `framed_by`, `--framed-by`'s agent
    id (S3), the task's `reads` fill carries `render_framing_blocks` over `read_framing`'s return. `ranked`
    False renders every block unranked, as with no playbook kit, and prints no note of it. The `reads` fill is
    the frame, `lib.derive_frame` over every block's slot (TOOL-dBoundRoles-23 S1): an item's return states its
    list bounds, a population adds `### row contract`, and `item` with `framed_by` refuses a framing with no
    `population` (S2). Every anchor of the composed `## Task` section, `lib.check_anchors`', resolves to the key of
    a fact this work order hands, or the render refuses naming each one (TOOL-dBoundRoles-24 S3). The check reads
    the graded text, `lib.render_graded_section`'s, that section with the content of every handed block left out and
    its heading and fact line kept, so only the text the order authors is graded (TOOL-dBoundRoles-41 S1 S3).
    `memory_reads` the `--read` keys, measured before anything else and written as a `reads:` list
    (TOOL-dTotalRecall-9 S8), the body of the `### memory` slot (TOOL-dFurnishedOrders-11 S1). `framed`, the
    `(fields, answers, transcript)` triple `read_framing` returns, is a framing already read and graded, so no
    transcript is read: `print_framed_spawn`'s route (TOOL-aCountedHours-26). With `for_role` and one unit the task
    closes with `render_destination_block`; a batch carries none, since `frame` renders one role's one order.
    `features` the order's `feature.` tags, which fill `### instructions` and `### code-notes`: the command passes none,
    since no reader maps an order to its features yet, and no flag takes one (TOOL-dFurnishedOrders-18 S3).
    `batch` the units of a `--for` render framing several, `unit` then None (TOOL-dFurnishedOrders-2 S1): one
    `### input:work-order:<unit>` block each, in that order, its spec `resolve_unit_spec`'s, once `check_batch_bound`
    admits them. An order for the spec writer over an unfilled scaffold carries `render_scaffold_texts`' texts too
    (TOOL-aLeanOrder-1). A role writing `product` for a unit waits for that unit's committed brief row, `check_brief_row`'s
    (TOOL-aPunctualBrief-2), asked before any input is read."""
    if item is not None and not lib.ITEM_VALUE_RE.match(item):
        raise lib.RolesError("--item '%s' is not an item tag item.<step>.<name>, each segment lowercase "
                             "letters, digits and '-'" % item)
    build_dir = root / memory_root / "builds" / slug
    if not build_dir.is_dir():
        raise lib.RolesError("the build folder %s does not exist" % build_dir.as_posix())
    if unit is not None and keys.get("writes") == "product":
        check_brief_row(root, slug, unit, notes)
    if batch:
        check_batch_bound(root, for_role, item, batch, inputs)
    # TOOL-dBoundRoles-4 S3 F3: the prompt writer's own task is the driver's details, rendered unframed
    framing, bound = [], lib.FRAME_LIST_BOUND
    if framed_by is not None or framed is not None:
        said = "frame" if framed_by is None else "--framed-by %s" % framed_by
        if role == PROMPT_WRITER:
            raise lib.RolesError("%s: %s's own task is its driver's details rendered as they are, "
                                 "and is framed by no prompt writer (TOOL-dBoundRoles-4 F3)" % (said, role))
        fields, answers, transcript = framed or read_framing(root, slug, framed_by, unit)
        # TOOL-dBoundRoles-23 S2: no item hands a population lister, so an item's framing carries the population
        if item is not None and for_role is None and "population" not in fields:
            raise lib.RolesError("%s: the item %s's work order hands no population lister, so its "
                                 "framing carries framing:population, the needs-then-sketch steps, and the "
                                 "prompt writer's return holds no population" % (said, item))
        # TOOL-aCountedHours-27 S2: both routes place a framing here, so neither places an ungraded entry point
        bad = check_entry_points(root, str(fields["open"]), notes) if "open" in fields else []
        if bad:
            raise lib.RolesError("\n".join("%s: %s" % (said, line) for line in bad))
        framing = render_framing_blocks(fields, answers, transcript)
        bound = len(measure_population_entries(fields.get("population", ""))) or bound
    # TOOL-dBoundRoles-3 S1 S3: the item's declaration and its allowance, refused before any value is read;
    # under `--for` both are the destination's, read by its own render
    declaration = prefixes = None
    if item is not None and for_role is None:
        declaration = read_item_declaration(item, role, root)
        conf = root / ".memory-tree.conf"
        prefixes = lib.derive_allowance(declaration, slug, allowance, memory_root,
                                        lib.read_conf_key(conf, "ROUTED_PATHS") if conf.is_file() else None)
    elif allowance and for_role is None:
        raise lib.RolesError("--allowance %s: only an item's work order takes an allowance; pass --item <tag>"
                             % allowance[0])
    # TOOL-dBoundRoles-13 S3: every `reads` value is handed as content under the key it was cut by, the
    # rows file's `record:` key (§8 F4) on its rows, the renderer's contract after them unkeyed
    read_lines, report = check_memory_reads(root, role, list(memory_reads)) if memory_reads else ([], [])
    if notes is not None:
        notes.extend(report)
    values, fact_keys = {}, {}
    row_ids = []
    if upstream:
        rel, raw, rows, row_ids = read_handed_rows(root, upstream)
        if rows.strip():   # an empty rows file hands nothing, so the key reads as not supplied
            values[UPSTREAM_KEY] = rows + "\n\n" + UPSTREAM_CONTRACT
            fact_keys[UPSTREAM_KEY] = lib.derive_fact_key("record", rel, raw)
    # TOOL-dFreeFlow-4 S2 S3: the key read once per render, a `reference` spec or prompt handed as its reference line
    mode = read_handoff_mode(root)
    for name, (key, text) in derive_input_facts(root, inputs, mode).items():
        values[name], fact_keys[name] = text, key
    # TOOL-dBoundRoles-4 S1: the destination's resolved work order, handed as content keyed by the fixed argv
    # `--for`, NUL, `<role>` over the text, which the renderer composed and no agent typed
    # TOOL-dFurnishedOrders-2 S1: a batch hands one such block per unit, its key and its argv naming the unit
    for uid in (batch or (unit,)) if for_role is not None else ():
        key, argv, handed_inputs = WORK_ORDER_KEY, ["--for", for_role], inputs
        try:
            if batch:
                spec = resolve_unit_spec(root, memory_root, slug, uid)
                key, argv = "%s:%s" % (WORK_ORDER_KEY, uid), argv + ["--unit", uid]
                handed_inputs = dict(inputs, spec=spec) if spec else inputs
            dest_args, values[key] = render_for_work_order(
                root, memory_root, charter_path, for_role, slug, uid, card_arg, handed_inputs, upstream, item, allowance,
                memory_reads, features)
        except lib.RolesError as e:
            if not batch:
                raise
            raise lib.RolesError("\n".join("--unit %s: %s" % (uid, ln) for ln in str(e).split("\n"))) from None
        fact_keys[key] = lib.derive_fact_key("cmd", argv, values[key])
    # PLAY-dOrderedCharter-11 S4: the role's load set and its block's budget, before any card or brief is read;
    # a supplied code block is measured beside it, CR stripped (PLAY-dOrderedCharter-27 S4)
    # TOOL-dBoundRoles-2 S6: the role closes with its never list, its ceiling and its return, the ceiling's
    # gate legs the policy's merged grant (TOOL-dBoundRoles-21 S6), loaded as `print_role_efforts` loads
    # it, so both routes render one block
    roles, workflows = load_composition(root)
    # TOOL-aCountedHours-27 S4: what moved under the spec, for the prompt writer to judge, and only where the
    # destination writes `product` (TOOL-aCountedHours-30 S1): any other builds nothing from the spec, and the
    # spec's own repairer would be refused for the drift it is sent to repair
    if for_role is not None and inputs.get("spec") and roles[for_role]["keys"].get("writes") == "product":
        spec_rel = pathlib.Path(os.path.normpath(root / inputs["spec"])).relative_to(root).as_posix()
        values[SPEC_DRIFT_KEY] = render_spec_drift(root, spec_rel)
        fact_keys[SPEC_DRIFT_KEY] = lib.derive_fact_key("cmd", ["--spec-drift", spec_rel], values[SPEC_DRIFT_KEY])
    doc = charter_path.relative_to(root).as_posix() if root in charter_path.parents else charter_path.as_posix()
    # TOOL-dBoundRoles-15 S6: the single carry, read once per render and checked before any file is written;
    # every route of today's one adapter is `static`, so no task carries the charter and `always` refuses
    stand_in = tail == lib.STAND_IN_TAIL
    carry = lib.read_policy_setting("instructions.task-charter", root)
    if carry is None and None in lib._POLICY_ANSWERS and notes is not None:   # no policy kit answered
        notes.append(TASK_CHARTER_NOTE)
    kind, carrier = lib.derive_harness_kind(keys, stand_in, doc)
    lib.check_single_carry(carry, kind, role, carrier)
    granted = lib.load_policy(KIT_DIR, roles, workflows).get("gates", {})
    # TOOL-dFurnishedOrders-5 S3: the two trust keys once per render, so the role's `## Trust` and its hash are the
    # agent type's
    posture = lib.read_role_posture(root)
    role_text = lib.render_role(KIT_DIR, role, memory_root, granted.get(role, ()), posture)
    charter_text = lib.load_text(charter_path)
    try:   # a doc that is no charter refuses where it always has, after the load set and the reads
        charter, charter_error = lib.parse_charter(charter_text, doc), None
    except lib.RolesError as e:
        charter, charter_error = None, e
    if charter is not None and charter["shape"] == "legacy" and notes is not None:
        notes.append(lib.LEGACY_NOTE % doc)
    try:
        rows = lib.load_document_registry(KIT_DIR)
    except LookupError as exc:   # no playbook kit: the roles kit does not require it (F4)
        rows = None
        if notes is not None:
            notes.append(lib.UNRANKED_NOTE % exc)
    # TOOL-dBoundRoles-4 S1: a work order handed as content is composed unranked, its load set measured as ranked
    shown_rows = rows if ranked else None
    # PLAY-dOrderedCharter-5 S3: the charter rides once, in the agent file; the render still grades the tags,
    # here, where the load-set check measures the whole static block (TOOL-dBoundRoles-15 §8 F7)
    # TOOL-dFurnishedOrders-8 S4: that block holds the role's slices, resolved so its measure is the agent file's;
    # no task carries one
    block, tag_refusals = role_text, []
    if charter is not None:
        try:
            slices = lib.resolve_role_slices(root, {role: roles[role]}, KIT_DIR, notes)[role]
            block = lib.render_static_block(KIT_DIR, role, roles[role], memory_root, charter, notes,
                                            granted.get(role, ()), (), rows, doc, slices, lib.read_slice_mode(root),
                                            posture)
        except lib.RolesError as e:
            tag_refusals = str(e).split("\n")
    code = values.get("input:" + CODE_INPUT)
    refused, gate = lib.check_load_set(root, KIT_DIR, [(role, len(block.encode("utf-8")))],
                                       [(CODE_INPUT, len(code.replace("\r", "").encode("utf-8")))] if code else [],
                                       reach=True)
    if refused:
        raise lib.RolesError("\n".join(gate))
    # PLAY-dOrderedCharter-21 S3: the role's reach units, off the same run and out of the notes
    reach = [ln[len(REACH_LINE):].split(" · ", 2) for ln in gate if ln.startswith(REACH_LINE)]
    gate = [ln for ln in gate if not ln.startswith(REACH_LINE)]
    missing = [ln for ln in gate if ln.startswith("Missing required unit:")]
    gaps = [ln for ln in gate if ln.startswith("**Load gaps:**")]
    if notes is not None:
        notes.extend(ln for ln in gate if ln not in missing and ln not in gaps)
    unit_id = batch[0] if batch else unit
    if unit_id is None:
        fm = lib.FRONT_MATTER_RE.match(lib.load_text(build_dir / "README.md")) \
            if (build_dir / "README.md").is_file() else None
        ids = re.search(r"^ids:[ \t]*(\S+)", fm.group(1), re.M) if fm else None
        if not ids:
            raise lib.RolesError("no --unit, and %s/README.md names no ids: in its front matter"
                                 % build_dir.as_posix())
        unit_id = ids.group(1)
    path = out_path or build_dir / "prompts" / derive_prompt_name(
        build_dir / "prompts", datetime.date.today().isoformat(), unit_id, role, tail)
    rel = path.relative_to(root).as_posix()
    refusals = []
    # TOOL-dBoundRoles-14 S4: each entry in either spelling, read as its native key, so a `field.` tag
    # dispatches to its family and its block keeps the native `### <key>` heading
    reads = [k + "?" * o for k, o in (lib.parse_read_key(x) for x in keys.get("reads", "").split(",") if x.strip())]
    if not any(k.rstrip("?") == "input:" + CODE_INPUT for k in reads):
        reads.append("input:%s?" % CODE_INPUT)  # the derived optional key every role carries
    if batch:   # TOOL-dFurnishedOrders-2 S1: one key per unit, where the one work order would stand
        at = [k.rstrip("?") for k in reads].index(WORK_ORDER_KEY)
        reads[at:at + 1] = ["%s:%s" % (WORK_ORDER_KEY, uid) for uid in batch]
    # TOOL-dBoundRoles-3 S2: the item's inputs, each read as its native key, so every source either list names is read
    item_keys = [k + "?" * o for k, o in (lib.parse_read_key(x) for x in (declaration or {}).get("inputs") or ()
                                         if isinstance(x, str) and x.strip())]
    wanted = reads + item_keys
    # TOOL-dLinkedLibrary-2 S8: a named unit's reuse slot is the `task:reuse` block of every role it is handed to,
    # the card's authored `**Reuse:**` value after it; a role reading no `task:` key reads the card for that value
    # only where a kickoff checker resolves to name its labels
    reuse = read_reuse_slot(root, slug, unit, role) if unit else None
    if reuse is not None:
        if any(k.startswith("task:") for k in wanted) or (resolve_kickoff_checker(root) and resolve_bash()):
            wanted.append("task:reuse?")
        if "task:reuse" not in [k.rstrip("?") for k in reads]:
            reads.append("task:reuse?")
    card = brief = None
    why, labels = {}, {}
    if any(k.startswith("task:") for k in wanted):
        # The card labels, read off the checker that grades a card rather than typed beside it
        # (TOOL-aOrientedCast-15 S3): the same bounded, stdin-closed run `resolve_card_path` makes.
        checker, bash = resolve_kickoff_checker(root), resolve_bash()
        if checker is None or bash is None:
            raise lib.RolesError("task: — no %s resolved to read the card labels from --task-skeleton"
                                 % ("kickoff checker" if checker is None else "bash"))
        text, unread = lib.run_slot_reader([checker, "--task-skeleton"], root, CHECKER_BOUND_S, program=bash)
        if unread:
            raise lib.RolesError("task: — the kickoff checker %s --task-skeleton did not answer: %s"
                                 % (checker.as_posix(), unread))
        derived = list(extract_task_fields("## task\n" + text, None))
        if len(derived) != len(TASK_FIELDS):
            raise lib.RolesError("task: — the kickoff checker %s --task-skeleton printed %d field labels, and the task "
                                 "fields are %d" % (checker.as_posix(), len(derived), len(TASK_FIELDS)))
        labels = dict(zip(derived, TASK_FIELDS))
    # TOOL-dFreeFlow-4 S4: under `reference` no key is cut from the card. `card:route` is the derived route line,
    # card or no card, and any other card or task value the card holds is a pointer line naming the card; each is
    # authored text with no fact line, kept in `pointers`. The card is resolved only where such a key needs its path.
    pointers = set()
    if mode == "reference" and any(k.rstrip("?") == "card:route" for k in wanted):
        spec = inputs.get("spec")
        values["card:route"] = render_route_line(
            slug, unit, spec and pathlib.Path(os.path.normpath(root / spec)).relative_to(root).as_posix())
        pointers.add("card:route")
    if any(k.startswith(("task:", "card:")) and k.rstrip("?") not in pointers for k in wanted):
        card, why["card"] = resolve_card_path(root, card_arg)
        card_text = lib.load_text(card) if card else ""
        if card and mode == "content":
            # the session's card is `card/<session id>`; a `--card` inside the repository its own path, else
            # `card/<stem>` (TOOL-dBoundRoles-13 S1)
            ref = (card.relative_to(root).as_posix() if card_arg is not None and root in card.parents else
                   "card/%s" % (card.stem if card_arg is not None else os.environ.get("CLAUDE_CODE_SESSION_ID", "")))
            fact_keys["task"] = fact_keys["card"] = lib.derive_fact_key("record", ref, card.read_bytes())
        held = {"task:" + f: v for f, v in extract_task_fields(card_text, labels).items()}
        for k in wanted:
            if k.startswith("card:") and card and k.rstrip("?") not in pointers:
                section = extract_card_section(card_text, k.rstrip("?")[5:])
                if section is not None:
                    held[k.rstrip("?")] = section
        if mode == "reference" and card:
            shown = card.relative_to(root).as_posix() if root in card.parents else card.as_posix()
            label = {f: l for l, f in labels.items()}
            for key, v in list(held.items()):
                if check_placeholder(BLANK_EDGES_RE.sub("", v)):
                    continue   # a value the card does not fill is named on the `Not supplied` line as before
                held[key] = ("Read the %s field of the card's ## task section at %s; it is neither copied nor pinned "
                             "here." % (label.get(key[5:], key[5:]), shown) if key.startswith("task:") else
                             "Read the ## %s section of the card at %s; it is neither copied nor pinned here."
                             % (key[5:], shown))
                pointers.add(key)
        values.update(held)
    if reuse is not None:
        authored = BLANK_EDGES_RE.sub("", values.get("task:reuse", ""))
        values["task:reuse"] = reuse + ("\n\nauthored: %s" % authored if not check_placeholder(authored) else "")
        fact_keys["task:reuse"] = lib.derive_fact_key("cmd", ["--slot", slug, unit, "--role", role],
                                                      values["task:reuse"])
        pointers.discard("task:reuse")   # derived from the slot command, so a fact line, not a pointer
    if any(k.startswith("brief:") for k in wanted):
        prompts = build_dir / "prompts"
        brief = resolve_brief_record(prompts, inputs.get("prompt") and pathlib.Path(
            os.path.normpath(root / inputs["prompt"])))
        why["brief record"] = None if brief else (
            "no file under %s carries both a '## The prompt' and a '## The brief' line" % prompts.as_posix())
        brief_text = lib.load_text(brief) if brief else ""
        if brief:
            fact_keys["brief"] = lib.derive_fact_key("record", brief.relative_to(root).as_posix(), brief.read_bytes())
        for k in wanted:
            if k.startswith("brief:") and brief:
                # TOOL-dPavedRoad-3: the owner's words are the record's own `## The prompt` section,
                # read as a card section is; every other brief key is a sub-head of `## The brief`.
                field = k.rstrip("?")[6:]
                section = (extract_card_section(brief_text, "The prompt") if field == "prompt"
                           else extract_brief_section(brief_text, field))
                if section is not None:
                    values[k.rstrip("?")] = section
    # TOOL-dFurnishedOrders-1 S6: the moved sources of the claimed records, asked once, every key cut by here
    stale = read_stale_records(root, list(fact_keys.values()), notes)
    # TOOL-dFurnishedOrders-14 S6: the open repair asks, read once, each handed with the first fact here it covers
    repairs = read_open_repairs(root, notes) if fact_keys else []
    sources = {"task": ("card", card), "card": ("card", card), "brief": ("brief record", brief),
               "input": ("arguments", None), "upstream": ("arguments", None)}
    # TOOL-dBoundRoles-48 S2: each block is `(slot, text, fences)`, `fences` the `(line offset, fence)` of each
    # handed block it holds, so the extents are the render's own; a block with None is authored. Its
    # slot is the frame's (TOOL-dBoundRoles-23 S1), and the role's parsed return template feeds slots 6 and 9.
    # TOOL-dBoundRoles-24 S3: the keys of the facts this work order hands, each added where its block is placed
    blocks, absent, reasons, handed_keys = [], [], [], set()
    if role == REUSE_SCOUT:   # TOOL-dFurnishedOrders-11 S4: the first material block, before the `reads` loop's
        index = read_house_index_slot(root, notes)
        blocks += [("material", *index)] if index else []
    # TOOL-dFreeFlow-14 S1: the `reads` keys whose block this loop appended, the set the item loop's skip tests
    handed_reads = set()
    try:
        template = lib.parse_return_template(keys.get("return"))
    except lib.RolesError:   # the catalogue checker's R2 names it; the frame then states no bound and no set
        template = []
    for k in reads:
        key = k.rstrip("?")
        v = BLANK_EDGES_RE.sub("", values.get(key, ""))
        if key in pointers and not check_placeholder(v):
            # TOOL-dFreeFlow-4 S4: a route or pointer line is authored text under its heading, no fact line above it
            blocks.append((FRAME_BLOCK_SLOTS.get("### " + key, "material"), "### %s\n\n%s" % (key, v), None))
            handed_reads.add(key)
            continue
        if not check_placeholder(v):
            # TOOL-dBoundRoles-13 S3: the fact line, then the content, under the `reads` key's heading; the content
            # inside a fence no line of it can close, the fact line outside it (TOOL-dBoundRoles-38 S2); a typed
            # input is authored text, written unfenced and refused where a line would stand as an executor line
            # or its fence never closes (TOOL-dBoundRoles-45 S1 S2)
            fact = fact_keys.get(key) or fact_keys[key.split(":")[0]]
            handed_keys.add(fact)
            typed = key.startswith("input:") and key[6:] in TYPED_INPUTS
            if typed:
                refusals += lib.check_authored_lines(v, key)
            own, beside = derive_repair_carry(repairs, fact)
            if own:
                part, fence = render_repair_part(root, key, own)
            else:
                fence = None if typed else lib.render_handed_fence(v)
                part = "### %s\n\n%s\n\n%s" % (key, lib.render_fact_line(fact, root, stale.get(fact)), v if typed else fence)
            # TOOL-dBoundRoles-23 S1: each block carries its frame slot and its handed fences
            slot = FRAME_BLOCK_SLOTS.get("### " + key, "material")
            blocks.append((slot, part, None if typed else [(0, fence)]))
            for repair in beside:
                part, fence = render_repair_part(root, "repair:" + repair["id"], repair)
                blocks.append((slot, part, [(0, fence)]))
            handed_keys |= {r["read"] for r in [own, *beside] if r}
            handed_reads.add(key)
            continue
        src, held_at = sources[key.split(":")[0]]
        what = ("no %s: %s" % (src, why[src])) if why.get(src) else (
            "the %s %s carries no single filled value for it: absent, repeated, empty or a placeholder"
            % (src, held_at.as_posix()) if held_at else "not supplied; pass --upstream <rows file>" if key == UPSTREAM_KEY
            else "not supplied; pass --for <role>, the role whose work order this task frames"
            if key == WORK_ORDER_KEY else "not supplied; pass --input %s=<value>" % key[6:])
        if not k.endswith("?"):
            refusals.append("%s — %s" % (key, what))
        else:
            absent.append(key)
            reasons += [what] if why.get(src) and what not in reasons else []
    # one seed read per render, shared by every slot that asks for it
    read_seed = functools.cache(lambda: read_item_seed(root, slug, unit, item, inputs.get("question")))
    problems, problem_ids = [], []
    # TOOL-dFreeFlow-13 S2: each policy key the role's text cites, its value an authored material block with no fact line
    blocks += [("material", block, None) for block in render_policy_blocks(root, role_text)]
    if declaration is not None:
        # TOOL-dBoundRoles-3 S2: each input of the item handed as content under its own level-3 heading, a `reads`
        # key spelled as its `field.` tag, its fact line two below; one it cannot resolve refuses or is not supplied.
        # TOOL-dFreeFlow-4 S5: an input the role's `reads` blocks already handed is left out, each one named, in the
        # item's order, on the one `Handed above:` line the block opens with; a pointer key is authored, unfenced.
        # TOOL-dFreeFlow-14 S1: the skip tests the keys whose block was handed, never the declared `reads`, so an
        # unresolved key falls through to the refusal or the `Not supplied, optional:` line below
        above, subs, fences = [], [], []
        for k in item_keys:
            key = k.rstrip("?")
            if key in handed_reads:
                above.append(key)
                continue
            head = lib.derive_field_tag(key) if key in lib.READ_KEYS else key
            v = BLANK_EDGES_RE.sub("", values.get(key, ""))
            fact = fact_keys.get(key) or fact_keys.get(key.split(":")[0])
            if key in pointers and not check_placeholder(v):
                fences.append(None)
                subs.append("### %s\n\n%s" % (head, v))
            elif fact and not check_placeholder(v):
                handed_keys.add(fact)
                own, beside = derive_repair_carry(repairs, fact)
                if own:
                    parts = [render_repair_part(root, head, own)]
                else:
                    fence = lib.render_handed_fence(v)
                    parts = [("### %s\n\n%s\n\n%s" % (head, lib.render_fact_line(fact, root, stale.get(fact)), fence), fence)]
                parts += [render_repair_part(root, "repair:" + r["id"], r) for r in beside]
                subs += [p[0] for p in parts]
                fences += [p[1] for p in parts]
                handed_keys |= {r["read"] for r in [own, *beside] if r}
            elif not k.endswith("?"):
                if not any(r.startswith(key + " — ") for r in refusals):
                    refusals.append("%s — the item %s's input carries no value this render resolves" % (head, item))
            elif key not in absent:
                absent.append(key)
        if above:
            subs.insert(0, "Handed above: %s." % ", ".join("`%s`" % k for k in above))
            fences.insert(0, None)
        # the `### inputs` block's sub-blocks sit two lines below its heading, a blank line between each; the
        # `Handed above:` line takes the first two
        at, offsets = 2, []
        for sub, fence in zip(subs, fences):
            if fence is not None:
                offsets.append((at, fence))
            at += sub.count("\n") + 2
        # TOOL-dFurnishedOrders-20 S5: the problems filed against the item's seed, read here because the return below is
        # held to their ids; an order already refused reads no remote
        if not refusals and not tag_refusals and charter_error is None:
            *slot, problem_ids = read_order_problems(root, item, read_seed)
            problems = [("material", *slot)]
        # TOOL-dBoundRoles-23 S3 S4: the return states each list field's bound, and restates the upstream rule
        # where the rows are handed
        contract = render_return_contract(template, bound, bool(problem_ids) or any(b[0] == "upstream" for b in blocks))
        # each head read off its text's first line, so no second list of heads can drop a block (1001 S2)
        blocks += [(FRAME_BLOCK_SLOTS.get(head), text, offsets if head == "### inputs" else None)
                   for text in render_work_order_blocks(item, declaration, prefixes, subs, contract)
                   for head in [text.split("\n", 1)[0]]]
    if unit:   # TOOL-dFurnishedOrders-4 S4: a core field, so every order for a unit carries it, whatever its state
        blocks.append((FRAME_BLOCK_SLOTS["### bug-classes"], read_bug_class_slot(root, inputs, role, slug, unit), None))
    if declaration is not None:   # TOOL-dFurnishedOrders-18 S2: the units the order's features add, closing `boundaries`
        blocks.append((FRAME_BLOCK_SLOTS["### instructions"], render_order_instructions(root, role, item, features), None))
    # TOOL-dBoundRoles-4 S3 F5: the prompt writer's framing, authored text inside the bytes the task-sha covers,
    # checked by the fence walk below as every authored block is; with a population, the row contract
    blocks += [(FRAME_BLOCK_SLOTS.get(text.split("\n", 1)[0]), text, None) for text in framing]
    if any(b[0] == "population" for b in blocks):
        blocks.append((FRAME_BLOCK_SLOTS[ROW_CONTRACT_HEAD], render_row_contract(template), None))
    complete, texts = render_scaffold_texts(root, memory_root, slug, role, unit, item)   # TOOL-aLeanOrder-1
    blocks += texts
    if template:   # TOOL-dFurnishedOrders-19 S7: after the row contract, over the rows this order's own block hands
        handed = row_ids if any(b[0] == "upstream" for b in blocks) else []
        handed = list(dict.fromkeys(handed + problem_ids))   # as `lib.read_upstream_rows` reads them back
        blocks.append((FRAME_BLOCK_SLOTS[RETURN_SCHEMA_HEAD], render_return_schema_block(role, handed, batch or ()), None))
    # TOOL-dFurnishedOrders-11 S1 S2 S3: the slots every order closes its material with, whatever their state; the
    # legacy rows only for a role that writes product code, the one that can drain them
    blocks.append(("material", lib.render_memory_slot(read_lines), None))
    # TOOL-dFurnishedOrders-18 S5: the notes as `annotations.delivery` says; a bundle's rows are file content, so they
    # ride in a handed fence, where no line of them is graded as this order's own text
    delivery = lib.read_slot_setting("annotations.delivery", root, "work-order", notes)
    if delivery != "off":
        head, filled, body = lib.render_code_notes_slot(*read_code_notes(root, features, delivery)).partition(" · filled\n\n")
        fence = lib.render_handed_fence(body) if filled and delivery == "work-order" else None
        blocks.append(("material", head + filled + (fence or body), [(0, fence)] if fence else None))
    if keys.get("writes") == "product":
        blocks.append(("material", lib.render_legacy_slot(root, read_seed(), notes), None))
    if for_role is not None and not batch:   # TOOL-aCountedHours-26 S1: what `frame` renders, inside the bytes the task-sha covers
        blocks.append(("material", render_destination_block(root, dest_args, rel), None))
    if charter_error is not None:
        raise charter_error
    refusals += tag_refusals
    if refusals:
        raise lib.RolesError("\n".join(refusals))
    # TOOL-dFurnishedOrders-12 S2: the project map for the roles `memory.project-map` names, last of the material and
    # after the refusals above, so a render that refuses anyway starts no renderer
    project_map = lib.render_map_slot(root, role, declaration, roles, notes)
    blocks += [("material", *project_map)] if project_map else []
    # TOOL-dFurnishedOrders-17 S1: the code around the item's seed, for the roles `memory.code-roles` names
    code_slot = lib.render_code_slot(root, role, read_seed, roles, notes)
    blocks += [("material", code_slot, None)] if code_slot else []
    blocks += problems
    # TOOL-dBoundRoles-23 S1: the frame, one stable sort by slot, and each handed block's fences at its new index
    frame = lib.derive_frame(blocks)
    blocks, fences = [b[1] for b in frame], {i: b[2] for i, b in enumerate(frame) if b[2] is not None}
    opening = ("This handoff is for build `%s`, unit `%s`." % (slug, unit_id) if unit
               else "This handoff is for build `%s`, and frames one task for each of the units %s."
               % (slug, ", ".join("`%s`" % uid for uid in batch)) if batch
               else "This handoff is for build `%s`, and names no single unit." % slug)
    if complete:
        opening = complete + "\n\n" + opening
    # TOOL-dTotalRecall-4 S6: the agent's root, by `builds.agent-root`.
    agent_root = read_agent_root(root, notes)
    opening += "\n" + (AGENT_ROOT_LINES[agent_root] % ("%s/builds/%s/README.md" % (memory_root, slug))
                       if agent_root == "readme" else AGENT_ROOT_LINES[agent_root])
    if missing:
        opening += "\n" + "\n".join(missing)
    if absent:
        opening += "\nNot supplied, optional: %s%s." % (
            ", ".join("`%s`" % k for k in absent), " — " + "; ".join(reasons) if reasons else "")
    step = reach[0][1].rsplit(".", 1)[1] if reach else None
    practices = ("### Practices at %s\n\n" % step + "\n".join(
        "- [%s] %s" % (tag.split(".")[1], text) for _reader, tag, text in reach)) if reach else ""
    wraps = None
    if shown_rows is not None:   # PLAY-dOrderedCharter-5 S2: each block in the envelope of its level
        wraps = {"## Task": (rel, TASK_LEVEL, TASK_DIRECTION)}
        row = lib.read_envelope_row(shown_rows, doc, memory_root)
        if practices and row is not None:
            practices = lib.render_envelope(PRACTICES_DOC % (doc, step), row[0], row[1], practices)
    # PLAY-dOrderedCharter-8 S7: the card's level-1 block leads the task part after the level-0 practices; under
    # `reference` the task carries none, so a card change re-renders nothing (TOOL-dFreeFlow-4 S4)
    card_block = render_card_block(root) if mode == "content" else ""
    lead = [practices, card_block]
    if card_block:
        practices = practices.rstrip("\n") + "\n\n" + card_block if practices else card_block
    # TOOL-dBoundRoles-6 S4: the role section is the library's one composition, the one the role index's
    # `role-sha` hashes, with its drive lines and its agent file's envelope; the task part is the template's
    role_sec = lib.render_role_section(KIT_DIR, role, memory_root, charter_text, granted.get(role, ()), shown_rows,
                                       posture)
    task_part = lib.extract_work_order_parts(WORK_ORDER)[1]
    task_sec = lib.render_work_order_section(WORK_ORDER, task_part, {
        "opening": opening, "reads": "\n\n".join(blocks), "practices": practices}, wraps) + "\n"
    # TOOL-dBoundRoles-58 S17: one extents record per block, read by the fence checks and by the graded text
    extents = derive_block_extents(task_sec, lead, opening, blocks, fences)
    # TOOL-dBoundRoles-48 S2: the fence state checked at every block's extents, the render's own, once the section
    # is composed and before the marker hashes it, so a block that opens inside a fence, a handed block's content
    # read outside its own and a walk ending inside one (TOOL-dBoundRoles-38 S5) refuse, and nothing is written
    fenced = lib.check_block_fences(task_sec, extents) + lib.check_open_fence(task_sec, extents)
    if fenced:
        raise lib.RolesError("\n".join(fenced))
    # TOOL-dBoundRoles-24 S3: every anchor the composed section points at resolves to a fact this work order hands,
    # raised as a list of its own, since the refusals above are raised before the section is assembled (§8 F4);
    # TOOL-dBoundRoles-41 S3: read over the graded text, while the marker still hashes the whole section
    unresolved = lib.check_anchors(lib.render_graded_section(task_sec, extents), handed_keys)
    if unresolved:
        raise lib.RolesError("\n".join(unresolved))
    marker ="<!-- gov:handoff role=%s build=%s unit=%s item=%s path=%s role-sha=%s task-sha=%s -->" % (
        role, slug, unit or "-", item if item is not None and for_role is None else "-", rel,
        lib.derive_section_sha(role_sec), lib.derive_section_sha(task_sec))
    # TOOL-dTotalRecall-36 S3: the cause line under the binding, ahead of any load-gaps line
    head = "**Serves:** log %s\n**Caused-by:** %s\n%s\n# %s handoff — %s\n\n%s\n\n" % (
        " ".join(batch or (unit_id,)), unit_id, "".join(g + "\n" for g in gaps), role, unit_id, marker)
    return path, head + role_sec + task_sec, marker + "\n\n" + task_sec


def check_handoff(root, path):
    """`(ok, lines)`: the marker's two hashes re-derived from the file's own bytes, CRLF folded, and
    its `path` compared with the file's repo-relative path, and for a marker whose `item=` is a tag each of
    `lib.WORK_ORDER_BLOCKS` looked for as a whole line inside `## Task` (TOOL-dBoundRoles-3 S6); one line per
    mismatch or missing block, else one line naming the path and both hashes."""
    p = pathlib.Path(os.path.normpath(root / path))
    rel = p.relative_to(root).as_posix() if root in p.parents else p.as_posix()
    try:
        with open(p, "rb") as fh:
            text = fh.read().decode("utf-8").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError) as e:
        return False, ["handoff: %s: cannot be read as UTF-8 — %s" % (rel, e)]
    marker = lib.extract_unfenced_marker(text)   # TOOL-dBoundRoles-50 S11: a fenced marker is content
    role_m = ROLE_HEAD_RE.search(text, marker.end()) if marker else None
    task_m = TASK_HEAD_RE.search(text, role_m.end()) if role_m else None
    if not task_m:
        return False, ["handoff: %s: no gov:handoff marker line followed by a '## Role' and a "
                       "'## Task' line" % rel]
    role_sha = lib.derive_section_sha(text[role_m.start():task_m.start()])
    task_sha = lib.derive_section_sha(text[task_m.start():])
    bad = ["handoff: %s: %s — the marker says %s, the file gives %s" % (rel, what, said, actual)
           for what, said, actual in (("role-sha", marker.group("role_sha"), role_sha),
                                      ("task-sha", marker.group("task_sha"), task_sha),
                                      ("path", marker.group("path"), rel))
           if said != actual]
    # TOOL-dBoundRoles-3 S6: a work order cut for an item carries the kind's five blocks inside `## Task`
    item = marker.group("item")
    if item not in (None, "-"):
        task_text = text[task_m.start():]
        bad += ["handoff: %s: item=%s — the work order lacks its '%s' block inside '## Task', a part of the %s kind"
                % (rel, item, head, lib.WORK_ORDER_KIND["kind"]) for head in lib.WORK_ORDER_BLOCKS
                if not re.search(r"^%s[ \t]*$" % re.escape(head), task_text, re.M)]
    ranked, levels = check_envelope_order(rel, text, role_m.start(), task_m.start())
    bad += ranked
    return not bad, bad or ["%s role-sha=%s task-sha=%s" % (rel, role_sha, task_sha), levels]


def write_prompt_file(render, name, mode):
    """The end of a render, `render`'s and `frame`'s (TOOL-aSharpLatch-2): what `render(notes)` answered, `(path, text,
    task)`, its text written to `path` opened with `mode`, the folder made; then each of `notes` and the spawn's `name`
    where it has one, on stderr. `mode` is `x` for a derived name, `w` for `--out`'s and None for `--stdout`, which
    writes no file. Where `x` finds the name taken the render runs again, since the path stands in the marker and in
    the hashed task; the file that took it is on disk by then, so the next number is higher and the loop ends."""
    while True:
        notes = []
        path, text, task = render(notes)
        if mode is None:
            break
        path.parent.mkdir(exist_ok=True)   # outside the catch: `prompts` being a file raises the same error for ever
        try:
            fh = open(path, mode, encoding="utf-8", newline="\n")
        except FileExistsError:
            continue
        with fh:
            fh.write(text)
        break
    for line in notes:
        print("handoff: note — %s" % line, file=sys.stderr)
    if name:
        print("handoff: description — %s" % name, file=sys.stderr)
    return path, text, task


def print_framed_spawn(root, memory_root, charter_path, path, text):
    """The `frame` verb (TOOL-aCountedHours-26 S2 S3): the destination the prompt writer's handoff `path` records, rendered
    with the framing `text` holds, its file written, and `render_pointer_prompt`'s two lines printed on stdout. The
    handoff must pass `check_handoff`, be a prompt writer's and sit under its build's `prompts/` folder;
    `read_destination_args` reads the arguments and `check_framing_return` grades the framing. A population past
    `lib.FRAME_LIST_BOUND` refuses, since no transcript named here holds the full list. RolesError on any
    refusal, the destination's own render's included, with nothing written."""
    ok, lines = check_handoff(root, path)
    if not ok:
        raise lib.RolesError("\n".join(line[len("handoff: "):] for line in lines))
    source = pathlib.Path(os.path.normpath(root / path))
    order = lib.load_text(source)
    marker = lib.extract_unfenced_marker(order)
    slug, unit = marker.group("build"), None if marker.group("unit") == "-" else marker.group("unit")
    if marker.group("role") != PROMPT_WRITER:
        raise lib.RolesError("frame: %s is a %s work order, not a %s one, so it names no role to render"
                             % (marker.group("path"), marker.group("role"), PROMPT_WRITER))
    if root / memory_root / "builds" / slug / "prompts" not in source.parents:
        raise lib.RolesError("frame: %s is not under %s/builds/%s/prompts/, the only folder the spawn guard admits a "
                             "framing's work order in" % (marker.group("path"), memory_root, slug))
    args = read_destination_args(order[TASK_HEAD_RE.search(order, marker.end()).start():])
    work_order = (marker.group("path"), marker.group("task_sha"))
    # the framing is a draft and no return: the rows every return establishes ride the one the writer ends with
    try:
        draft = json.loads(text)
    except (ValueError, RecursionError):
        draft = None
    if isinstance(draft, dict):
        text = json.dumps(dict({lib.ESTABLISHES_FIELD: []}, **draft))
    fields = check_framing_return(text, root, work_order, "frame")
    if "spec" in args.get("input", {}) and "open" not in fields:   # TOOL-aCountedHours-27 S3
        raise lib.RolesError("frame: open — the role is handed a spec and the framing lists no entry point; add "
                             "`open`, one `- <path>` or `- <path>#<symbol>` line per file to open first")
    count = len(measure_population_entries(fields.get("population", "")))
    if count > lib.FRAME_LIST_BOUND:
        raise lib.RolesError("frame: population — %d entries, past the bound of %d a task lists; return the framing "
                             "itself, `job`, `nostop` and the rest, so the driver renders the role with "
                             "--framed-by, which names where the full list is" % (count, lib.FRAME_LIST_BOUND))
    dest = load_composition(root)[0].get(args["role"], {"origin": "unknown"})
    if dest.get("origin", "gov") != "gov":
        raise lib.RolesError("frame: no role '%s' with a body in the catalogue; render the prompt writer again with "
                             "--for <role>" % args["role"])
    _out, shown, _task = write_prompt_file(
        lambda notes: render_handoff(root, memory_root, charter_path, args["role"], dest["keys"], slug, unit,
                                     args.get("card"), args.get("input", {}), None, notes, "", args.get("upstream"),
                                     item=args.get("item"), allowance=args.get("allowance", ()),
                                     memory_reads=args.get("read", ()),
                                     framed=(fields, lib.derive_answers_value(*work_order), None)),
        render_spawn_name(slug, unit, dest["keys"]["workflow"]), "x")
    sys.stdout.buffer.write(render_pointer_prompt(shown).encode("utf-8"))


def check_envelope_order(rel, text, role_at, task_at):
    """`(bad, levels)` of PLAY-dOrderedCharter-5 S4 over a prompt file's text: every envelope opened closes,
    in nesting order, and the openers' levels never decrease down each part, `## Role` from `role_at` and
    `## Task` from `task_at`, which a native agent receives apart. `levels` is the one line naming each
    part's levels in order; a file holding no envelope is `unranked` and passes, since a prompt record
    rendered before the envelopes is frozen."""
    found = lib.read_envelopes(text)
    if not found:
        return [], "%s envelopes — unranked: none carried, so no level is graded" % rel
    bad, stack = [], []
    for n, kind, doc, _level, _direction in found:
        if kind == "open":
            stack.append((n, doc))
        elif stack and stack[-1][1] == doc:
            stack.pop()
        else:
            bad.append("handoff: %s: line %d closes the envelope %s, and %s" % (
                rel, n, doc, "the open one is %s" % stack[-1][1] if stack else "none is open"))
    bad += ["handoff: %s: the envelope %s opened at line %d has no closer" % (rel, doc, n) for n, doc in stack]
    said = []
    for part, start, end in (("## Role", role_at, task_at), ("## Task", task_at, len(text))):
        first, last = text.count("\n", 0, start) + 1, text.count("\n", 0, end) + 1
        opened = [(n, doc, level) for n, kind, doc, level, _d in found if kind == "open" and first <= n <= last]
        for (_n, was, low), (n, doc, level) in zip(opened, opened[1:]):
            if level < low:
                bad.append("handoff: %s: the envelope %s at line %d opens at level %d after %s at level %d, "
                           "and levels never decrease down the %s part" % (rel, doc, n, level, was, low, part))
        said.append("%s %s" % (part[3:], " ".join(str(lv) for _n, _d, lv in opened) or "none"))
    return bad, "%s envelopes — %s" % (rel, " · ".join(said))


def write_json_line(obj):
    """One line of sorted, compact JSON on stdout: the shape a harness argument takes."""
    sys.stdout.buffer.write((json.dumps(obj, sort_keys=True, separators=(",", ":"),
                                        ensure_ascii=False) + "\n").encode("utf-8"))


def load_composition(root):
    """`(roles, workflows)` as `roles_lib.build_roles` and `build_workflows` compose gov's with the
    overlay's rows at HEAD in the repository at `root` (TOOL-dBoundRoles-20 S3), the catalogue every verb
    reading roles or workflow entries reads; each note goes to stderr, and a refused composition is a
    RolesError naming each of its lines."""
    roles, said, refused = lib.build_roles(root, "HEAD", KIT_DIR)
    workflows, wsaid, wrefused = lib.build_workflows(root, "HEAD", KIT_DIR)
    if refused or wrefused:
        raise lib.RolesError("\n".join(["the role and workflow composition is refused:"] + refused + wrefused))
    for line in said + wsaid:
        print("handoff: note — %s" % line, file=sys.stderr)
    return roles, workflows


def derive_harness_workflows(workflows, harness):
    """The composed workflow entries, in table order, whose `harness` value carries a `/`-bearing token
    whose file name without extension is `harness` (TOOL-dWellOiledMachine-975 S1): the one harness
    selector `harness-args` and `stage-rows` read. RolesError when none matches."""
    hits = [w for w in workflows
            if any(t.rsplit("/", 1)[-1].rsplit(".", 1)[0] == harness
                   for t in str(w.get("harness", "")).split() if "/" in t)]
    if not hits:
        raise lib.RolesError("no workflow's harness is the script %s" % harness)
    return hits


def derive_harness_roles(workflows, harness):
    """The union of the stage maps, `derive_stage_map` of each entry's stage rows (TOOL-dBoundRoles-22
    S2), of every workflow `derive_harness_workflows` selects for the script `harness`; RolesError when
    no workflow's harness carries it or one stage key maps to two roles."""
    union = {}
    for w in derive_harness_workflows(workflows, harness):
        for key, slot in lib.derive_stage_map(w).items():
            if union.get(key, slot) != slot:
                raise lib.RolesError("stage key %s maps to both %s and %s across the workflows of %s"
                                     % (key, union[key], slot, harness))
            union[key] = slot
    return union


def print_harness_args(harness, root="."):
    """Print `derive_harness_roles` of the composed workflows as one line of sorted JSON."""
    write_json_line(derive_harness_roles(load_composition(root)[1], harness))


def print_stage_rows(harness, root="."):
    """Print, as one line of sorted JSON keyed by workflow name, each composed workflow
    `derive_harness_workflows` selects for the script `harness` (TOOL-dWellOiledMachine-975 S2): its own
    `driver`, its `order` from the loop definition, None where it places none, and its `keys`, each stage
    key's `role`, `fan` and `cap` from `derive_stage_rows` with the kind defaults applied, None where
    neither the row nor its kind gives one. Not unioned: two workflows sharing a harness keep their own
    keys. A row whose `key` or `role` is not a string is skipped and a repeated key keeps its first row,
    as `derive_stage_map` does. RolesError on no match or no loop kit."""
    workflows = derive_harness_workflows(load_composition(root)[1], harness)
    order, kinds = lib.read_workflow_order(KIT_DIR), lib.load_workflow_kinds(KIT_DIR)
    out = {}
    for w in workflows:
        keys = {}
        for row in lib.derive_stage_rows(w, kinds):
            if isinstance(row.get("key"), str) and isinstance(row.get("role"), str):
                keys.setdefault(row["key"], {"role": row["role"], "fan": row.get("fan"), "cap": row.get("cap")})
        out[w.get("name")] = {"driver": w.get("driver"), "order": order.get(w.get("name")), "keys": keys}
    write_json_line(out)


def print_stage_efforts(workflow, model, root):
    """Print the resolved level of every stage row's key of one workflow as one line of sorted JSON
    (TOOL-aOrientedCast-10; TOOL-dBoundRoles-22 S2); RolesError on an unknown name, a workflow with no
    stage rows, or a policy defect. Keyed by workflow, not harness: a harness serving two workflows runs
    one role at two levels, which a union cannot carry. `model` goes to the resolver unchanged
    (TOOL-aProfiledEffort-2), and `root`, the repository whose policy keys it reads first
    (TOOL-dBoundRoles-21 S7)."""
    write_json_line(resolve_workflow_efforts(*load_composition(root), workflow, model, root))


def resolve_workflow_efforts(roles, workflows, workflow, model, root):
    """`{stage key: level}` of the composed workflow named `workflow`, `stage-efforts`' map; RolesError on an
    unknown name, a workflow with no stage rows, or a policy defect."""
    policy = lib.load_policy(KIT_DIR, roles, workflows)
    entry = next((w for w in workflows if w.get("name") == workflow), None)
    if entry is None:
        raise lib.RolesError("no workflow named %s in workflows.toml" % workflow)
    if not lib.derive_stage_map(entry):
        raise lib.RolesError("the workflow %s has no stage rows, so no harness stage takes a level"
                             % workflow)
    return lib.resolve_stage_efforts(policy, entry, model, root)


def derive_shape_digest(harness, workflow, root=".", model=None):
    """`(shape, parts)` of `workflow` run by the script `harness` (TOOL-dWellOiledMachine-19 S1): `parts` is
    `{"efforts": E, "fan": F, "roles": R}`, `R` `derive_harness_roles`, `E` `resolve_workflow_efforts`, `F`
    each stage key's `fan` from `derive_stage_rows` with the kind defaults applied, the first row of a key
    kept as `derive_stage_map` keeps it; `shape` is `derive_section_sha` of `parts` as sorted compact JSON.
    An `experiment` entry's parts add `experiment` (TOOL-dWellOiledMachine-30 S1): `cases`, the blob id of its
    `[workflow.experiment]` table's cases file at HEAD of `root`, and the table's `fan`, `reruns` and
    `variants`, so the frozen corpus and the reruns are bound into the shape.
    RolesError where `workflow` is no entry `harness` serves, an experiment's cases file is no file at HEAD,
    or a verb it composes refuses."""
    roles, workflows = load_composition(root)
    entry = next((w for w in derive_harness_workflows(workflows, harness) if w.get("name") == workflow), None)
    if entry is None:
        raise lib.RolesError("the workflow %s is no entry the harness %s serves" % (workflow, harness))
    fan = {}
    for row in lib.derive_stage_rows(entry, lib.load_workflow_kinds(KIT_DIR)):
        if isinstance(row.get("key"), str) and isinstance(row.get("role"), str):
            fan.setdefault(row["key"], row.get("fan"))
    parts = {"efforts": resolve_workflow_efforts(roles, workflows, workflow, model, root), "fan": fan,
             "roles": derive_harness_roles(workflows, harness)}
    if entry.get("kind") == "experiment":
        table = entry.get("experiment") if isinstance(entry.get("experiment"), dict) else {}
        text, why = lib.run_slot_reader(["rev-parse", "--verify", "-q", "HEAD:%s" % table.get("cases")], root, 60, program="git")
        if why or not text.strip():
            raise lib.RolesError("the experiment %s's cases %r is no file at HEAD" % (workflow, table.get("cases")))
        parts["experiment"] = {"cases": text.strip(), "fan": table.get("fan"), "reruns": table.get("reruns"),
                               "variants": table.get("variants")}
    return lib.derive_section_sha(json.dumps(parts, sort_keys=True, separators=(",", ":"), ensure_ascii=False)), parts


#: The two sections every variants file holds beside its variants' (TOOL-dIndexedDesign-5 S5): the one schema
#: every variant answers on, and the outcome that loses, stated before the run.
VARIANTS_SECTIONS = ("Returns", "Losing")


def read_variant_blocks(root, table, workflow):
    """`{heading: body}` of the variants file beside the `cases` file of an experiment's `table`, its bytes HEAD's:
    one `## ` section per listed variant and each of VARIANTS_SECTIONS, a heading inside a fence read as text.
    RolesError naming the file and what is wrong with it, an uncommitted edit among them, since the file is the
    experiment's pre-registration."""
    cases = pathlib.PurePosixPath(str(table.get("cases")))
    rel = cases.with_name(cases.stem + "-variants.md").as_posix()
    where = "the experiment %s's variants file %s" % (workflow, rel)
    if not (pathlib.Path(root) / rel).is_file():
        raise lib.RolesError("%s is absent" % where)
    held, _why = lib.run_slot_reader(["rev-parse", "--verify", "-q", "HEAD:" + rel], root, lib.CODE_BOUND_S, program="git")
    if not held.strip():
        raise lib.RolesError("%s is untracked at HEAD: commit it before the run" % where)
    if read_git_stdout(root, "hash-object", "--", rel).strip() != held.strip():
        raise lib.RolesError("%s is modified since HEAD: commit it before the run" % where)
    text = lib.load_text(pathlib.Path(root) / rel).replace("\r\n", "\n")
    lines, heads = text.split("\n"), [(n, ln[3:].strip()) for n, ln in lib.read_unfenced_lines(text) if ln and ln.startswith("## ")]
    blocks = {}
    for (n, head), (end, _next) in zip(heads, heads[1:] + [(len(lines) + 1, None)]):
        if head in blocks:
            raise lib.RolesError("%s repeats the section ## %s" % (where, head))
        blocks[head] = "\n".join(lines[n:end - 1]).strip()
    want = [*map(str, table.get("variants") or ()), *VARIANTS_SECTIONS]
    bad = (["holds no ## %s section, or an empty one" % head for head in want if not blocks.get(head)]
           + ["holds the section ## %s, which names no listed variant" % head for head in blocks if head not in want])
    if bad:
        raise lib.RolesError("\n".join("%s %s" % (where, what) for what in bad))
    return blocks


def print_experiment_args(workflow, root="."):
    """Print the experiment harness's `table` argument for the composed entry `workflow` as one line of sorted JSON,
    `{"blocks", "stages", "table"}` (TOOL-dIndexedDesign-5 S5). The table is printed as the composition holds it and
    never graded, which R9 does; RolesError on an unknown name, an entry of another kind, one holding no table, or
    what `read_variant_blocks` refuses."""
    entry = next((w for w in load_composition(root)[1] if w.get("name") == workflow), None)
    if entry is None:
        raise lib.RolesError("no workflow named %s in the composition" % workflow)
    if entry.get("kind") != "experiment" or not isinstance(entry.get("experiment"), dict):
        raise lib.RolesError("the workflow %s is of kind %s and holds %s [workflow.experiment] table; experiment-args reads "
                             "an experiment entry" % (workflow, entry.get("kind"), "a" if "experiment" in entry else "no"))
    write_json_line({"blocks": read_variant_blocks(root, entry["experiment"], workflow),
                     "stages": lib.derive_stage_map(entry), "table": entry["experiment"]})


def print_role_efforts(model, root):
    """Print the resolved level of every role whose `agent` is true as one line of sorted JSON
    (TOOL-aProfiledEffort-2), the policy keys of the repository at `root` read first
    (TOOL-dBoundRoles-21 S7); RolesError on a policy defect."""
    roles, workflows = load_composition(root)
    policy = lib.load_policy(KIT_DIR, roles, workflows)
    write_json_line({slot: lib.resolve_effort(policy, slot, model, root) for slot, role in roles.items()
                     if role["keys"].get("agent", "true") == "true"})


def print_roster(memory_root):
    """Print one charter line per role, `- `<slot>`: <description> <when>. Output: <output>.`, in the
    workflow table's order (TOOL-aOrientedCast-17); RolesError naming every role whose line is past
    its cap or lacks a key, and on an empty catalogue, with nothing printed.

    THE CAP OBEYS THE SWITCH (TOOL-dGroundRules-9): the census cap `roster-line`, ROSTER_LINE_MAX
    handed in as its default, answered once by `lib.read_cap_answer` in the working directory's
    repository. Under `warn` a line past it renders, and its `BUDGET WARN` line goes to stderr, never
    into the roster a render reads; under `refuse` it refuses as before, naming the rule."""
    from check_roles import NOT_MANDATORY_RE  # the checker's one reading of an optional role
    roles, workflows = load_composition(".")
    if not roles:
        raise lib.RolesError("%s holds no role file, so the roster is empty"
                             % (KIT_DIR / "agents").as_posix())
    index = {}
    for i, w in enumerate(workflows):
        index.setdefault(w.get("name"), (i, w.get("roles") if isinstance(w.get("roles"), list) else []))

    def derive_rank(slot):
        hit = index.get(roles[slot]["keys"].get("workflow"))
        if hit is None:
            return (1, 0, 0, slot)
        listed = hit[1]
        return (0, hit[0], listed.index(slot) if slot in listed else len(listed), slot)

    lines, bad, warned = [], [], []
    cap, mode, rule = lib.read_cap_answer("roster-line=default:%d" % ROSTER_LINE_MAX, ".", KIT_DIR)
    for slot in sorted(roles, key=derive_rank):
        keys = roles[slot]["keys"]
        missing = [k for k in ("description", "mandatory", "output") if not keys.get(k)]
        if missing:
            bad.append("role %s has no %s, so its roster line cannot be composed"
                       % (slot, " and no ".join(missing)))
            continue
        mandatory, output = keys["mandatory"].rstrip("."), keys["output"].rstrip(".")
        if mandatory == "no":
            when = "Optional"
        elif NOT_MANDATORY_RE.match(mandatory):
            when = "Optional, " + mandatory[len("no — "):]
        else:
            when = "Mandatory " + mandatory
        # a repository row of the composition is marked as the repository's (TOOL-dBoundRoles-20 S3)
        mark = "" if roles[slot].get("origin", "gov") == "gov" else " (%s)" % roles[slot]["origin"]
        line = ("- `%s`%s: %s %s. Output: %s." % (slot, mark, keys["description"], when, output)).replace(
            lib.MEMORY_ROOT_TOKEN, memory_root)
        if cap and len(line) > cap and mode == "warn":
            # The runner's `gate-warn` marker on the warning's next line, on its stream (TOOL-dWitnessedBar-29 S2, §8 F4).
            warned.append("BUDGET WARN — roster-line · %s · %d chars over %d · %s" % (slot, len(line), cap, rule)
                          + "\n" + lib.render_warn_marker(slot, "roster-line · %d chars over %d" % (len(line), cap)))
        elif cap and len(line) > cap:
            bad.append("roster line for %s is %d characters, past the %d a one-line charter rule may "
                       "take; shorten its description, mandatory or output (%s)" % (slot, len(line), cap, rule))
        lines.append(line)
    if bad:
        raise lib.RolesError("\n".join(bad))
    for w in warned:
        print(w, file=sys.stderr)
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("utf-8"))


def resolve_session_file(root, session_arg):
    """`(path, why)`: the session's transcript, or None and why there is none. `--session` when given,
    read from the repository root when relative; else CLAUDE_CODE_SESSION_ID, which must be a
    lowercase UUID before it reaches a path, globbed as `<projects>/*/<id>.jsonl`, the largest hit
    winning. `<projects>` is `$CLAUDE_CONFIG_DIR/projects`, else `.claude/projects` under USERPROFILE
    on Windows and HOME elsewhere. That is the run-log kit's rule for finding a session, spelled
    again here because a kit file imports no sibling kit."""
    if session_arg is not None:
        p = pathlib.Path(os.path.normpath(root / session_arg))
        return (p, None) if p.is_file() else (None, "--session names no file, %s" % p.as_posix())
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not sid:
        return None, "CLAUDE_CODE_SESSION_ID is unset and no --session was given"
    if not SESSION_ID_RE.match(sid):
        return None, "CLAUDE_CODE_SESSION_ID %r is not a lowercase UUID, and nothing else reaches a path" % sid[:80]
    if os.environ.get("CLAUDE_CONFIG_DIR"):
        projects = pathlib.Path(os.environ["CLAUDE_CONFIG_DIR"]) / "projects"
    else:
        home = (os.environ.get("USERPROFILE") or os.environ.get("HOME")) if sys.platform.startswith("win") \
            else os.environ.get("HOME")
        if not home:
            return None, "CLAUDE_CONFIG_DIR and the profile's home are both unset; pass --session"
        projects = pathlib.Path(home) / ".claude" / "projects"
    hits = sorted(projects.glob("*/%s.jsonl" % sid))
    if not hits:
        return None, "no session file %s/*/%s.jsonl; pass --session" % (projects.as_posix(), sid)
    return max(hits, key=lambda p: (p.stat().st_size, p.as_posix())), None


def parse_session_line(raw, state):
    """Fold one session-file line's bytes into `state`, `{"calls", "by_id", "notified", "bad"}`: the
    per-line body of load_session_calls, shared by its cold and its resumed read."""
    if not any(t in raw for t in SESSION_LINE_TOKENS):
        return
    try:
        rec = json.loads(raw)
    except (ValueError, RecursionError):
        rec = None
    if not isinstance(rec, dict):
        state["bad"] += 1
        return
    calls, by_id, notified = state["calls"], state["by_id"], state["notified"]
    msg = rec.get("message") if isinstance(rec.get("message"), dict) else {}
    content, texts = msg.get("content"), []
    if rec.get("type") == "user" and isinstance(content, str):
        texts.append(content)
    for b in content if isinstance(content, list) else []:
        if not isinstance(b, dict):
            continue
        if rec.get("type") == "assistant" and b.get("type") == "tool_use" \
                and b.get("name") in ("Agent", "Workflow"):
            call = {"id": b.get("id"), "name": b["name"], "result": None,
                    "input": b.get("input") if isinstance(b.get("input"), dict) else {}}
            calls.append(call)
            by_id[call["id"]] = call
        elif b.get("type") == "tool_result" and b.get("tool_use_id") in by_id \
                and isinstance(rec.get("toolUseResult"), dict):
            by_id[b["tool_use_id"]]["result"] = rec["toolUseResult"]
        elif rec.get("type") == "user" and b.get("type") == "text" and isinstance(b.get("text"), str):
            texts.append(b["text"])
    att = rec.get("attachment")
    if isinstance(att, dict) and att.get("type") == "queued_command" and isinstance(att.get("prompt"), str):
        texts.append(att["prompt"])
    if rec.get("type") == "queue-operation" and isinstance(rec.get("content"), str):
        texts.append(rec["content"])
    for block in (n for t in texts for n in NOTIFICATION_RE.findall(t)):
        tid = re.search(r"<tool-use-id>([^<]*)</tool-use-id>", block)
        status = re.search(r"<status>([^<]*)</status>", block)
        if tid:
            notified[tid.group(1).strip()] = status.group(1).strip() if status else None


def read_session_record(path, parser, session):
    """The session record at `path` (TOOL-aTrimmedWait-7), or None when it is absent, unreadable, or
    any key fails: exactly SESSION_RECORD_KEYS, `parser` and `session` equal to the given ones, `offset`
    an int from 0 to the session file's size, `prefix` 64 lowercase hex, `calls` the call dicts,
    `notified` a map of string to string or None, `bad` an int of at least 0. None is a miss."""
    try:
        with open(path, encoding="utf-8") as fh:
            rec = json.load(fh)
        size = os.path.getsize(session)
    except (OSError, ValueError, RecursionError):
        return None
    if not isinstance(rec, dict) or set(rec) != SESSION_RECORD_KEYS:
        return None
    nat = lambda v: isinstance(v, int) and not isinstance(v, bool) and v >= 0  # noqa: E731
    calls, notified = rec["calls"], rec["notified"]
    ok = (rec["parser"] == parser and rec["session"] == session and nat(rec["offset"]) and rec["offset"] <= size
          and isinstance(rec["prefix"], str) and re.fullmatch(r"[0-9a-f]{64}", rec["prefix"]) is not None
          and nat(rec["bad"]) and isinstance(calls, list) and isinstance(notified, dict)
          and all(isinstance(c, dict) and set(c) == {"id", "name", "input", "result"}
                  and not isinstance(c["id"], (list, dict)) and c["name"] in ("Agent", "Workflow")
                  and isinstance(c["input"], dict) and (c["result"] is None or isinstance(c["result"], dict))
                  for c in calls)
          and all(isinstance(v, str) or v is None for v in notified.values()))
    return rec if ok else None


def write_session_record(path, rec):
    """Write `rec` to `path` through `<path>.<pid>.tmp` and os.replace, creating its folder. Any
    OSError removes the temporary file and returns: a record not written is a later miss."""
    tmp = path.with_name("%s.%d.tmp" % (path.name, os.getpid()))
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(rec))
        os.replace(tmp, path)
    except OSError:
        try:
            os.unlink(tmp)
        except OSError:
            pass


def load_session_calls(path, cache_dir=None):
    """`(calls, notified, bad)` of one session file, read once, line by line. `calls` holds each
    `Agent` and `Workflow` call as `{"id", "name", "input", "result"}` in call order, `result` its
    record's `toolUseResult` or None; `notified` maps a tool-use id to the `<status>` (None when it
    carries none) of a `<task-notification>` naming it, delivered in a user record or still queued
    in a `queued_command` attachment or a `queue-operation` record; `bad` counts the lines that did
    not parse. Only a line whose bytes carry one of SESSION_LINE_TOKENS is parsed.
    With `cache_dir` (TOOL-aTrimmedWait-7), the record there for this file, valid by
    read_session_record and its `prefix` the sha256 of the file's first `offset` bytes, resumes the
    read at `offset`; the record is written back when the complete lines read moved `offset`, and only
    then is an unterminated last line parsed, so a record never holds a torn line."""
    state = {"calls": [], "by_id": {}, "notified": {}, "bad": 0}
    offset, h, rec, record, tail = 0, hashlib.sha256(), None, None, b""
    if cache_dir is not None:
        session = pathlib.Path(path).resolve().as_posix()
        record = pathlib.Path(cache_dir) / (hashlib.sha256(session.encode("utf-8")).hexdigest()[:16] + ".json")
        parser = hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
        rec = read_session_record(record, parser, session)
    with open(path, "rb") as fh:
        if rec is not None:
            left = rec["offset"]
            while left:
                chunk = fh.read(min(left, 1 << 20))
                if not chunk:
                    break
                h.update(chunk)
                left -= len(chunk)
            if not left and h.hexdigest() == rec["prefix"]:
                state.update(calls=rec["calls"], notified=rec["notified"], bad=rec["bad"])
                for call in state["calls"]:
                    state["by_id"][call["id"]] = call
                offset = rec["offset"]
            else:
                rec, h = None, hashlib.sha256()
                fh.seek(0)
        for raw in fh:
            if record is not None:
                if not raw.endswith(b"\n"):
                    tail = raw
                    break
                h.update(raw)
                offset += len(raw)
            parse_session_line(raw, state)
    if record is not None and (rec is None or offset != rec["offset"]):
        write_session_record(record, {"parser": parser, "session": session, "offset": offset,
                                      "prefix": h.hexdigest(), "calls": state["calls"],
                                      "notified": state["notified"], "bad": state["bad"]})
    if tail:
        parse_session_line(tail, state)
    return state["calls"], state["notified"], state["bad"]


def resolve_session_cache(root):
    """The session cache folder `load_session_calls` reads and writes, `<git common dir>/handoff-calls`, or
    None where no common dir resolves, which reads as before, with no record (TOOL-aTrimmedWait-7)."""
    try:
        return common_git_dir(root) / SESSION_CACHE_DIR
    except (OSError, subprocess.CalledProcessError):
        return None


def print_run_state(root, session_arg, start):
    """The `run-state` verb (TOOL-dWellOiledMachine-982 S2, S3): one line of sorted JSON per `Workflow` call
    of the session, in call order, `{"id", "notified", "run", "status"}`, then `{"offset": <n>}`, the end
    of the last complete line within the file's size read first. With `start` above 0, which must be a
    line start at or below that size, only the calls whose call, result or notification sits in a complete
    line from `start` on print, each with its whole-file values: the slice's `by_id` is seeded with an
    empty shell per whole-file `Workflow` call, so a result past the cut joins a call before it. Returns 2,
    printing why, where no session file is found; RolesError on a refused `start`."""
    session, why = resolve_session_file(root, session_arg)
    if session is None:
        print("handoff: %s" % why, file=sys.stderr)
        return 2
    size, line_start = os.path.getsize(session), start == 0
    if 0 < start <= size:
        with open(session, "rb") as fh:
            fh.seek(start - 1)
            line_start = fh.read(1) == b"\n"
    if not line_start:
        raise lib.RolesError("--from %d is no line start of %s, whose size is %d" % (start, session.as_posix(), size))
    calls, notified, _ = load_session_calls(session, resolve_session_cache(root))
    calls = [c for c in calls if c["name"] == "Workflow"]
    shells = {c["id"]: {"id": c["id"], "result": None} for c in calls}
    part = {"calls": [], "by_id": dict(shells), "notified": {}, "bad": 0}
    offset = 0
    with open(session, "rb") as fh:
        for raw in fh:
            if not raw.endswith(b"\n") or offset + len(raw) > size:
                break
            if start and offset >= start:
                parse_session_line(raw, part)
            offset += len(raw)
    touched = {c["id"] for c in part["calls"]} | set(part["notified"]) \
        | {i for i, s in shells.items() if s["result"] is not None}
    for c in calls:
        if start and c["id"] not in touched:
            continue
        run = c["result"].get("runId") if isinstance(c["result"], dict) else None
        write_json_line({"id": c["id"], "notified": c["id"] in notified,
                         "run": run if isinstance(run, str) else None, "status": notified.get(c["id"])})
    write_json_line({"offset": offset})
    return 0


def resolve_agent_transcript(session_dir, agent_id, run_id=None):
    """The path of one agent's transcript under a session's directory (TOOL-dBoundRoles-43 S56):
    `<session_dir>/subagents/agent-<agent_id>.jsonl` for a direct spawn, else under
    `subagents/workflows/<run_id>/` for a harness run's agent; None where `agent_id`, or a given `run_id`,
    is off `PATH_ID_RE`'s shape, since only an id in that shape reaches a path. Whether the file exists is
    the caller's to read. The one spelling of the session layout in this file (TOOL-dBoundRoles-58 S19), the run
    folder `WORKFLOW_RUNS_DIR`: `print_agent_lines` with its run's journal, `--framed-by`, `agent-return` and the
    return check's route test all resolve through here."""
    if not isinstance(agent_id, str) or not PATH_ID_RE.match(agent_id):
        return None
    if run_id is not None and (not isinstance(run_id, str) or not PATH_ID_RE.match(run_id)):
        return None
    folder = pathlib.Path(session_dir) / "subagents"
    return (folder if run_id is None else folder / WORKFLOW_RUNS_DIR / run_id) / ("agent-%s.jsonl" % agent_id)


def derive_session_dir(session):
    """The directory beside a session transcript holding its `subagents` folder: the file's path without
    its `.jsonl` suffix."""
    session = pathlib.Path(session)
    return session.with_name(session.name[:-len(".jsonl")] if session.name.endswith(".jsonl") else session.stem)


def print_agent_return(root, session_arg, agent_id):
    """The `agent-return` verb (TOOL-dBoundRoles-43 S56): one JSON object, `{"agent", "type", "text"}`, the
    agent's id, its `.meta.json` `agentType` and its last assistant text, both read by `load_agent_transcript`,
    for the loop kit's `placement.py place --agent` to bind a placement to the agent's own words. The session
    is found as `agents` finds it, `resolve_session_file`, and the transcript by `resolve_agent_transcript`.
    RolesError naming the id off its shape, no session, or no transcript."""
    session, why = resolve_session_file(root, session_arg)
    if session is None:
        raise lib.RolesError("agent-return %s: no session transcript to find the agent in — %s" % (agent_id[:80], why))
    path = resolve_agent_transcript(derive_session_dir(session), agent_id)
    if path is None:
        raise lib.RolesError("agent-return '%s' is not an agent id of letters, digits, '_' and '-'" % agent_id[:80])
    if not path.is_file():
        raise lib.RolesError("agent-return %s: no agent transcript %s" % (agent_id, path.as_posix()))
    got = load_agent_transcript(path)
    print(json.dumps({"agent": agent_id, "type": got["type"], "text": got["last"]}, ensure_ascii=False))


def derive_record_return(msg):
    """The return one `assistant` record's `message` carries, or None (TOOL-dQuickFold-3 S1): the
    `input.message` of its last `tool_use` block named HANDBACK_TOOL holding a string with a non-blank
    character, else its text, the string content or its `text` blocks joined by newlines. A hand-back whose
    `message` is no string, or is blank, adds nothing (S2): it is never coerced to text."""
    content = msg.get("content")
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return None
    for b in reversed(content):
        if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == HANDBACK_TOOL:
            said = b.get("input").get("message") if isinstance(b.get("input"), dict) else None
            if isinstance(said, str) and said.strip():
                return said
    return "\n".join(b["text"] for b in content if isinstance(b, dict) and b.get("type") == "text"
                     and isinstance(b.get("text"), str))


def run_runlog_verb(root, verb, path, unread, notes):
    """`(stdout, the lines the verb says of itself)` of the run-log kit's `runlog.py <verb> --transcript <path>
    --json`, run in `root` under NOTICES_BOUND_S, the one run `load_notices` and `load_orientation_calls` share
    (TOOL-dFurnishedOrders-10 S2). None, with one note opening `unread` in `notes`, where no run-log kit resolves or
    the run ends any way but 0; once such a note stands nothing is run again, and the answer is None."""
    if any(n.startswith(unread) for n in notes):
        return None
    try:
        script = lib.resolve_kit_dir(NOTICES_HOME, NOTICES_SCRIPT, KIT_DIR) / NOTICES_SCRIPT
        status, out, err = lib.run_bounded([sys.executable, str(script), verb, "--transcript", str(path), "--json"],
                                           str(root), NOTICES_BOUND_S, env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        said = [ln for ln in err.splitlines() if ln.startswith("runlog: ")]
        if status == 0:
            return out, said
        if status == "TIMEOUT":
            why = "%s %s did not return within %d s" % (NOTICES_SCRIPT, verb, NOTICES_BOUND_S)
        else:
            why = said[-1] if said else "%s %s exited %d" % (NOTICES_SCRIPT, verb, status)
    except (LookupError, OSError, ValueError) as e:
        why = str(e)
    notes.append(unread + why)
    return None


def load_orientation_calls(root, path, notes):
    """How many tool calls of the transcript at `path` were spent on each class of `METRIC_CLASSES["calls"]`, as the
    run-log kit's `orientation` verb counts them (TOOL-dFurnishedOrders-10 S2), so this kit classes no call itself.
    None, with one CALLS_UNREAD note, where that verb is not read or prints no such mapping."""
    got = run_runlog_verb(root, "orientation", path, CALLS_UNREAD, notes)
    if got is None:
        return None
    try:
        calls = json.loads(got[0])
        return {c: int(calls[c]) for c in METRIC_CLASSES["calls"]}
    except (LookupError, ValueError, TypeError) as e:
        notes.append(CALLS_UNREAD + "%s orientation printed no count per class: %r" % (NOTICES_SCRIPT, e))
        return None


def load_notices(root, path, notes):
    """`{call id or None: [(class, labels)]}`, the harness notices of the transcript at `path` that the policy key
    `notices.record` admits (TOOL-dFurnishedOrders-3 S4), a None key holding those no agent call came back with.
    They are the lines of the run-log kit's `runlog.py notices`, run by `run_runlog_verb`, so this kit parses no
    notice. No run-log kit, a run that ends any way but 0 and a key that verb could not read each append one
    NOTICES_UNREAD note to `notes`; once one stands, no later transcript is read, and every answer is {}. Any
    other line the verb says of itself is a note and stops nothing."""
    got, held = run_runlog_verb(root, "notices", path, NOTICES_UNREAD, notes), {}
    if got is None:
        return held
    try:
        for row in map(json.loads, got[0].splitlines()):
            held.setdefault(row["call"], []).append((row["class"], tuple(row["labels"])))
    except (LookupError, ValueError, TypeError) as e:
        notes.append(NOTICES_UNREAD + str(e))
        return {}
    notes.extend((NOTICES_UNREAD if "notices.record unread" in ln else "") + ln for ln in got[1])
    return held


def load_agent_transcript(path):
    """What one agent's transcript and the `.meta.json` beside it record, each None when nothing does:
    `type` and `description` from the meta; `effort` and `model`, the last `assistant` record's
    carrying one; `wall`, the seconds from the transcript's first `timestamp` to its last; `tokens`,
    the sum over distinct `message.id` values of the largest `output_tokens`, because one response
    is split into records each carrying its usage as it streamed, which is the run-log kit's
    per-request rule; `files`, the set of distinct paths its WRITE_TOOLS uses name; and `first` and `last`
    (TOOL-dBoundRoles-43 S55), the text of its first `user` record, the prompt the agent was handed, and the
    return of its last `assistant` record carrying one, `derive_record_return`'s: a `SubagentHandback`
    message, else the record's text, its `message.content` string or the `text` of its content blocks of type
    `text` joined by newlines, so a later hand-back wins over an earlier text and a later text over an earlier
    hand-back (TOOL-dQuickFold-3 S1); and `notices` and `calls`, None here, which `print_agent_lines` alone fills
    through `load_notices` (TOOL-dFurnishedOrders-3 S4) and `load_orientation_calls` (TOOL-dFurnishedOrders-10 S2),
    so a stop hook's read starts no second process. The one walk of an agent transcript: every reader,
    `check-return`, `--framed-by` and `agent-return` among them, takes its fields from here."""
    out = dict.fromkeys(("type", "description", "effort", "model", "wall", "tokens", "first", "last", "notices", "calls"))
    out["files"] = set()
    path = pathlib.Path(path)
    try:
        with open(path.with_name(path.name[:-len(".jsonl")] + ".meta.json"), encoding="utf-8") as fh:
            meta = json.load(fh)
    except (OSError, ValueError):
        meta = None
    for key, src in (("type", "agentType"), ("description", "description")):
        if isinstance(meta, dict) and isinstance(meta.get(src), str) and meta[src].strip():
            out[key] = meta[src].strip()
    stamps, per_id = [], {}
    try:
        with open(path, "rb") as fh:
            raw_lines = fh.read().split(b"\n")
    except OSError:
        raw_lines = []
    for n, raw in enumerate(raw_lines):
        try:
            rec = json.loads(raw) if raw.strip() else None
        except (ValueError, RecursionError):
            rec = None
        if not isinstance(rec, dict):
            continue
        try:
            stamps.append(datetime.datetime.fromisoformat(rec["timestamp"].replace("Z", "+00:00")))
        except (KeyError, AttributeError, TypeError, ValueError):
            pass
        msg = rec.get("message")
        if rec.get("type") == "user" and out["first"] is None and isinstance(msg, dict):
            # a `user` record carries no hand-back, so its return is its text, read as before
            out["first"] = derive_record_return(msg)
        if rec.get("type") != "assistant" or not isinstance(msg, dict):
            continue
        text = derive_record_return(msg)   # TOOL-dQuickFold-3 S1, S2
        if isinstance(text, str) and text.strip():
            out["last"] = text
        if isinstance(rec.get("effort"), str) and rec["effort"]:
            out["effort"] = rec["effort"]
        # ponytail: `<synthetic>` marks a record Claude Code wrote itself, which no model ran
        if isinstance(msg.get("model"), str) and msg["model"] and msg["model"] != "<synthetic>":
            out["model"] = msg["model"]
        tokens = (msg.get("usage") or {}).get("output_tokens") if isinstance(msg.get("usage"), dict) else None
        if isinstance(tokens, int) and not isinstance(tokens, bool):
            mid = msg.get("id") if isinstance(msg.get("id"), str) else ("record", n)
            per_id[mid] = max(per_id.get(mid, 0), tokens)
        for b in msg.get("content") if isinstance(msg.get("content"), list) else []:
            if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") in WRITE_TOOLS \
                    and isinstance(b.get("input"), dict):
                # ponytail: NotebookEdit names its file `notebook_path`, every other write tool `file_path`
                target = b["input"].get("file_path") or b["input"].get("notebook_path")
                if isinstance(target, str) and target:
                    out["files"].add(target)
    if stamps:
        out["wall"] = max(0, int((stamps[-1] - stamps[0]).total_seconds()))
    if per_id:
        out["tokens"] = sum(per_id.values())
    return out


def read_return_record(path):
    """The attempts one agent's return-check record holds, 0 where it is absent, unreadable or holds no
    non-negative integer `attempts` (TOOL-dBoundRoles-5 S3)."""
    try:
        with open(path, encoding="utf-8") as fh:
            rec = json.load(fh)
    except (OSError, ValueError):
        return 0
    n = rec.get("attempts") if isinstance(rec, dict) else None
    return n if isinstance(n, int) and not isinstance(n, bool) and n >= 0 else 0


def write_return_record(path, attempts, defects):
    """Rewrite one agent's return-check record, `{"attempts", "valid", "defects"}`, through a temporary
    file beside it, so a reader never meets half a record (TOOL-dBoundRoles-5 S3)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"attempts": attempts, "valid": not defects, "defects": defects}, fh, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, path)


def write_return_witness(line):
    """One `check-return:` line on stderr, the witness of a stop the check let through (TOOL-dBoundRoles-5 S3)."""
    print("check-return: %s" % line, file=sys.stderr)


#: TOOL-dWellOiledMachine-21 S5: the table a kit's refusal texts render from, each read once per run, and the
#: fill's one pattern: a declared `{name}`, every `{{...}}` span passed over whole.
MESSAGES_TABLE = "messages.json"
MESSAGE_TABLES = {}
MESSAGE_FILL_RE = re.compile(r"\{\{[^{}]*\}\}|\{([a-z-]+)\}")


def read_message_table(dir):
    """The `messages` of `messages.json` in `dir`, read once per run; LookupError naming why it is unreadable."""
    at = os.path.abspath(os.path.join(dir, MESSAGES_TABLE))
    if at not in MESSAGE_TABLES:
        try:
            with open(at, encoding="utf-8") as fh:
                data = json.load(fh)
            ok = isinstance(data, dict) and data.get("schema") == 1 and isinstance(data.get("messages"), dict)
            MESSAGE_TABLES[at] = data["messages"] if ok else "%s unreadable" % MESSAGES_TABLE
        except FileNotFoundError:
            MESSAGE_TABLES[at] = "no %s" % MESSAGES_TABLE
        except (OSError, ValueError):
            MESSAGE_TABLES[at] = "%s unreadable" % MESSAGES_TABLE
    got = MESSAGE_TABLES[at]
    if isinstance(got, str):
        raise LookupError(got)
    return got


def render_refusal(key, slots, dir):
    """The twin of the hooks kit's `render-message.js` renderRefusal, byte for byte: the message under `key`,
    `hooks.<pack>.<rule>[.<site>]`, in `dir`'s table, its declared slots filled in one pass, then the line
    `rule — <rule>`; a missing table, key or declared slot renders `BLOCKED by <pack>: message <key>
    unavailable (<why>)` before that line (TOOL-dWellOiledMachine-21 S5)."""
    parts = str(key).split(".")
    pack, rule = (parts + ["", "", ""])[1:3]
    try:
        m = read_message_table(dir).get(key)
        if not isinstance(m, dict) or not isinstance(m.get("text"), str) or not isinstance(m.get("slots"), list):
            raise LookupError("%s holds no such key" % MESSAGES_TABLE)
        miss = next((n for n in m["slots"] if slots is None or slots.get(n) is None), None)
        if miss is not None:
            raise LookupError("slot %s has no value" % miss)
        text = MESSAGE_FILL_RE.sub(lambda x: str(slots[x[1]]) if x[1] and x[1] in m["slots"] else x[0], m["text"])
    except LookupError as e:
        text = "BLOCKED by %s: message %s unavailable (%s)" % (pack, key, e.args[0])
    return "%s\nrule — %s\n" % (text, rule)


def run_return_check(stdin_text):
    """`check-return` over one `SubagentStop` payload (TOOL-dBoundRoles-5 S2, S3), as the module doc
    states; the exit status, always 0. Every refusal to check is one `check-return:` line on stderr."""
    try:
        payload = json.loads(stdin_text)
    except (ValueError, RecursionError):
        write_return_witness("the hook payload is no JSON, so no return was checked")
        return 0
    # The route test (TOOL-dBoundRoles-39 S1), before the role is loaded or any record read: a direct spawn's
    # transcript sits outside the harness layout `<session dir>/subagents/workflows/<run id>/`, and its first
    # `user` record opens with a marker line. Any other stop is not this check's, a harness stage's return
    # being graded by its stage schema, and passes silent, leaving no record and holding no attempt.
    transcript = payload.get("agent_transcript_path") if isinstance(payload, dict) else None
    harness = resolve_agent_transcript("/", "-", "-").parent.parent.as_posix() + "/"   # TOOL-dBoundRoles-58 S19
    if not isinstance(transcript, str) or not transcript or harness in transcript.replace("\\", "/"):
        return 0
    turns = load_agent_transcript(transcript)   # TOOL-dBoundRoles-43 S55: the one transcript walk
    first, last = turns["first"], turns["last"]
    marker = lib.extract_prompt_marker(first) if first else None
    if marker is None:
        return 0
    slot = payload.get("agent_type")
    if not isinstance(slot, str) or not slot.strip():
        return 0
    try:
        roles = lib.load_roles(KIT_DIR)
    except lib.RolesError as e:
        write_return_witness("the role catalogue does not load, so no return was checked: %s" % e)
        return 0
    if slot not in roles or roles[slot]["keys"].get("agent", "true") == "false":
        return 0
    agent_id = payload.get("agent_id")
    if not isinstance(agent_id, str) or not PATH_ID_RE.match(agent_id):
        write_return_witness("%s stopped with an agent_id off the shape %s, so its attempts have no record "
                             "and its return was not checked" % (slot, PATH_ID_RE.pattern))
        return 0
    top, why = lib.run_slot_reader(["rev-parse", "--show-toplevel"], ".", lib.CODE_BOUND_S, program="git")
    if why or not top.strip():
        write_return_witness("git names no repository at the working directory, so %s's return was not checked: %s"
                             % (agent_id, why or "it printed nothing"))
        return 0
    root = pathlib.Path(top.strip())
    text = payload.get("last_assistant_message")
    text = text if isinstance(text, str) and text.strip() else last
    if text is None:
        write_return_witness("%s %s left no last_assistant_message and no readable transcript text, so its "
                             "return was not checked" % (slot, agent_id))
        return 0
    work_order = (marker.group("path"), marker.group("task_sha"))
    try:
        defects = lib.check_return(slot, text, root, work_order)
    except lib.RolesError as e:
        write_return_witness("%s %s: the check did not run: %s" % (slot, agent_id, e))
        return 0
    # The count is read only for a return that fails, so a valid return's record is written even where the
    # policy reader refuses; a refused read sends nothing back and the record still holds the defects.
    try:
        retries = lib.read_policy_setting(RETRIES_KEY, root, with_default=True) if defects else 0
    except lib.RolesError as e:
        write_return_witness("%s %s: %s is unread, so a failed return is not sent back: %s"
                             % (slot, agent_id, RETRIES_KEY, e))
        retries = 0
    if not isinstance(retries, int) or isinstance(retries, bool) or retries < 0:
        write_return_witness("%s reads %r, no retry count, so a failed return is not sent back"
                             % (RETRIES_KEY, retries))
        retries = 0
    path = common_git_dir(root) / RETURN_CHECK_DIR / ("%s.json" % agent_id)
    attempts = read_return_record(path)
    block = bool(defects) and attempts < retries
    attempts += 1 if block else 0
    write_return_record(path, attempts, defects)
    # the template as the check read it, the fields every role carries after its own (TOOL-dFurnishedOrders-19 S1)
    template = ", ".join([roles[slot]["keys"].get("return", "")] + ["%s:%s%s" % (
        name, kind if isinstance(kind, str) else "|".join(kind), "?" * optional)
        for name, kind, optional in lib.load_return_fields()])
    if block:
        # TOOL-dWellOiledMachine-965 S3: the text is the roles kit's message table's, its trailing newline stripped so
        # the reason ends with its rule line.
        reason = render_refusal("hooks.return-check.return-shape", {
            "role": slot, "template": template, "count": len(defects), "defects": "; ".join(defects),
            "attempt": attempts, "retries": retries, "key": RETRIES_KEY}, KIT_DIR).rstrip("\n")
        sys.stdout.buffer.write((json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False)
                                 + "\n").encode("utf-8"))
    elif defects:
        write_return_witness("%s %s still fails its template after %d of %d send-backs (%s), left for the "
                             "driver to route: %s — the record is %s"
                             % (slot, agent_id, attempts, retries, RETRIES_KEY, "; ".join(defects),
                                path.as_posix()))
    return 0


def check_return_file(root, slot, path):
    """`check-return-file`'s defect lines for the return in the file `path`, read from `root` when relative
    (TOOL-dBoundRoles-12 S2, S3): each line `lib.check_return(slot, text, root, work_order)` gives, `work_order`
    the pair a well-formed `answers` value names and else None, then the answered work order's, as the module
    doc states; `[]` for a return passing both. With them the text graded, None where the file does not read,
    so a caller reads the same bytes: `(defects, text)`. RolesError on a slot the catalogue lacks or a role
    file that does not parse."""
    root = pathlib.Path(root)
    roles = lib.load_roles(KIT_DIR)
    if slot not in roles:
        raise lib.RolesError("no role '%s' in the catalogue; its slots are %s" % (slot, ", ".join(roles)))
    template = lib.parse_return_template(roles[slot]["keys"].get("return"))
    p = pathlib.Path(path)
    p = p if p.is_absolute() else root / p
    try:
        text = p.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError) as e:
        return ["return object — %s cannot be read as UTF-8: %s"
                % (p.as_posix(), getattr(e, "strerror", None) or e)], None
    # the `answers` field is read off the same return object `check_return` grades, whichever shape it took; a
    # well-formed one is the work order `check_return` is handed, so a JSON return may carry it beside the template
    obj, _why = lib.extract_return_object(text, [t for t in template if t[0] != "answers"]
                                          + [("answers", "text", True)])
    said = obj.get("answers") if isinstance(obj, dict) else None
    m = lib.ANSWERS_VALUE_RE.fullmatch(said) if isinstance(said, str) else None
    defects = lib.check_return(slot, text, root, (m.group("path"), m.group("task_sha")) if m else None)
    if said is None:
        return defects + ["answers — the return names no work order it answers, so no %s work order stands "
                          "behind it; the agent answers the marker's path and task-sha of the work order it "
                          "was handed" % slot], text
    rel, _order, marker, why = lib.read_answered_work_order(root, said)
    if why:
        return defects + [why], text
    if marker.group("role") != slot:
        return defects + ["answers — the return answers a %s work order, %s, not a %s one"
                          % (marker.group("role"), rel, slot)], text
    return defects, text


def run_breaker_draw(root, marker):
    """`drawn` or `exhausted`: one `re-dispatch` drawn on the build and item of the work order marker `marker`, for
    an act the refusal breaker ended (TOOL-dWellOiledMachine-1006 S2), by the loop kit's `budget.py draw` run once
    in `root` under `DRAW_BOUND_S`, its output relayed to stderr. RolesError where no loop kit resolves and where
    the draw is refused, exits any other way or does not answer. Its output goes to a file and no pipe, since a
    commit hook it started would hold a pipe open past the bound."""
    build, item = marker.group("build"), marker.group("item")
    try:
        script = lib.resolve_kit_dir("loop", "budget.py", KIT_DIR) / "budget.py"
    except LookupError as e:
        raise lib.RolesError("the breaker's draw on %s has no loop kit to run it — %s" % (build, e))
    with tempfile.TemporaryFile() as out:
        try:
            code = subprocess.run([sys.executable, str(script), "draw", "--build", build, "--cause", "re-dispatch",
                                   "--item", item], cwd=str(root), stdin=subprocess.DEVNULL, stdout=out,
                                  stderr=subprocess.STDOUT, timeout=DRAW_BOUND_S,
                                  env=dict(os.environ, PYTHONIOENCODING="utf-8")).returncode
        except subprocess.TimeoutExpired:
            raise lib.RolesError("the breaker's draw on %s did not return within %d s and may have landed: read "
                                 "`budget.py state --build %s` before running this again" % (build, DRAW_BOUND_S, build))
        except OSError as e:
            raise lib.RolesError("the breaker's draw on %s did not start: %s" % (build, e))
        out.seek(0)
        said = out.read().decode("utf-8", "replace").replace("\r\n", "\n").strip()
    if code not in (0, 3):
        raise lib.RolesError("the breaker's draw on %s exited %d: %s"
                             % (build, code, said.split("\n")[-1] or "nothing printed"))
    sys.stderr.buffer.write((said + "\n").encode("utf-8"))
    return "exhausted" if code == 3 else "drawn"


def print_refusal_route(root, path, budget_spent=False):
    """`route-refusal`'s exit status (TOOL-dBoundRoles-26 S4), as the module doc states: the refused return in
    the file `path`, read from `root` when relative, routed by `lib.resolve_refusal_route` and printed as one
    `refusal — <actor> · route <route> · re-offer <bounded|never>` line and its trailing fields; its role and
    build the marker's of the work order its `answers` names, `lib.read_answered_work_order`'s, else `-`. A
    return that does not read, is no refusal or fails `lib.check_refusal_arm` prints one line per defect and
    exits 1; a refusal of the reader the route asks, the owner-question reader's, raises RolesError. A return
    whose `breaker` reads `open` is drawn for, `run_breaker_draw`'s, after its route resolves, since a lap drawn
    before a reader refused would be drawn again by the next run; RolesError where it answers no work order, or
    one whose marker names no build or item (TOOL-dWellOiledMachine-1006 S2, S3)."""
    arm = lib.load_refusal_arm()
    p = pathlib.Path(path)
    p = p if p.is_absolute() else root / p
    try:
        text = p.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError) as e:
        print("return object — %s cannot be read as UTF-8: %s" % (p.as_posix(), getattr(e, "strerror", None) or e))
        return 1
    obj, why = lib.extract_return_object(text, [("outcome", (arm["outcome"],), False), ("answers", "text", True)]
                                         + [(f, "text", False) for f in arm["fields"]] + arm["optional"])
    if obj is None or obj.get("outcome") != arm["outcome"]:
        print("outcome — %s" % (why if obj is None else "%s is not %s, so the return is no refusal to route"
                                % (json.dumps(obj.get("outcome"), ensure_ascii=False)[:80], arm["outcome"])))
        return 1
    defects = lib.check_refusal_arm(obj, arm)
    if defects:
        sys.stdout.buffer.write(("\n".join(defects) + "\n").encode("utf-8"))
        return 1
    rel, _text, marker, why = (None, None, None, "the return names no work order it answers") \
        if obj.get("answers") is None else lib.read_answered_work_order(root, obj["answers"])
    opened = obj.get("breaker") == "open"
    if opened and not marker:
        raise lib.RolesError("the breaker's draw has no build to land on: %s" % why)
    if opened and "-" in (marker.group("build"), marker.group("item") or "-"):
        raise lib.RolesError("the breaker's draw needs a build and an item, and the marker of %s names build=%s "
                             "item=%s" % (rel, marker.group("build"), marker.group("item") or "-"))
    who = (marker.group("role"), marker.group("build")) if marker else ("-", "-")
    route = lib.resolve_refusal_route(obj, *who, root, budget_spent)
    if opened:
        answer = run_breaker_draw(root, marker)
        if answer == "exhausted":
            route = lib.resolve_refusal_route(obj, *who, root, True)
        route["fields"][-1] = "draw none · budget %s" % answer   # the route's last field is its draw
    line = "refusal — %s · route %s · re-offer %s" % (route["actor"], route["route"], route["reoffer"])
    sys.stdout.buffer.write(("".join([line] + [" · " + f for f in route["fields"]]) + "\n").encode("utf-8"))
    return 0


def run_memory_tool(root, script, *args, sent=None):
    """The stdout of the memory-tree kit's `script` run in `root` over `args`, `sent` its stdin, the kit found by
    `resolve_kit_dir`, since a kit imports no sibling kit. RolesError naming the script where no such kit resolves,
    it does not answer in DECLARATION_BOUND_S, or it exits other than 0, with its last line."""
    try:
        kit = lib.resolve_kit_dir("memory-tree", script, KIT_DIR)
    except LookupError as e:
        raise lib.RolesError("no memory-tree kit resolves to run %s: %s" % (script, e))
    text, why = lib.run_slot_reader([kit / script, *args], root, DECLARATION_BOUND_S, stdin=sent or "")
    if why:
        raise lib.RolesError("%s %s did not answer: %s" % (script, " ".join(args), why))
    return text


def read_return_repairs(root, path):
    """The repairs the return in the file `path` declares (TOOL-dFurnishedOrders-7 S6), each `{"handed", "found",
    "read"}` with the return's `answers`, and the `stale` mark the answered work order hands the fact with, where it
    holds one; and that work order's build, None with none: `(repairs, build)`. A `contradicted` return's own fields
    come first, then its `repair` rows, each distinct repair once. RolesError naming a return that does not read,
    holds no return at all, or declares a malformed repair."""
    try:
        text = path.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError) as e:
        raise lib.RolesError("return object — %s cannot be read as UTF-8: %s"
                             % (path.as_posix(), getattr(e, "strerror", None) or e))
    arm = lib.load_return_arms()["repair"]
    obj, why = lib.extract_return_object(text, [(f, "text", True) for f in ["outcome", "answers"] + arm["fields"]])
    rows = lib.read_establishes(text)
    if obj is None and rows is None:
        raise lib.RolesError("return object — %s" % why)
    if rows is not None and not isinstance(rows, list):
        raise lib.RolesError("establishes — %s is not a list of rows" % json.dumps(rows, ensure_ascii=False)[:80])
    obj, found = obj or {}, []
    if obj.get("outcome") == arm["outcome"]:
        defects = lib.check_return_arm(obj, "repair", arm) or lib.check_repair_fields(obj)
        if defects:
            raise lib.RolesError("; ".join(defects))
        found.append({f: obj[f].strip() for f in arm["fields"]})
    for row in rows or []:
        parts = row.split(lib.ROW_SEP, 2) if isinstance(row, str) else []
        if len(parts) > 1 and parts[1] == arm["row-kind"]:
            try:
                found.append(lib.parse_repair_line(parts[2] if len(parts) == 3 else ""))
            except lib.RolesError as e:
                raise lib.RolesError("the repair row %s: %s" % (parts[0], e))
    order, marker, stale = None, None, {}
    if obj.get("answers") is not None:
        _rel, order, marker, _why = lib.read_answered_work_order(root, obj["answers"])
    for _n, line in lib.read_unfenced_lines(order or ""):
        m = lib.FACT_RE.fullmatch(line or "")
        if m and m.group("stale") not in (None, lib.FACT_UNCHECKED):   # the mark names a moved source
            stale[m.group("key")] = m.group("stale")
    repairs = []
    for repair in found:
        if obj.get("answers") is not None:
            repair["answers"] = obj["answers"]
        if repair["handed"] in stale:
            repair["stale"] = stale[repair["handed"]]
        if repair not in repairs:
            repairs.append(repair)
    build = marker.group("build") if marker else None
    return repairs, build if build and SLUG_RE.match(build) else None


def extract_repair_asks(root, listing):
    """Each repair ask of `listing`, the text `gen_build_index.py --asks --json` prints (TOOL-dFurnishedOrders-7), as
    `{"id", "status", "handed", "text", "reads"}`: an ask with a `data` clause opening `handed=`, `text` its found line, or
    lines, read off the ask's row at the `file` and `line` the listing gives, and `reads` its `read=` keys in order.
    RolesError where the listing does not read as rows carrying `data`."""
    out = []
    try:
        for row in json.loads(listing)["asks"]:
            for data in row["data"]:
                keys = data.split(" stale=", 1)[0].split()
                if keys and keys[0].startswith("handed="):
                    line = (root / row["file"]).read_bytes().decode("utf-8").split("\n")[row["line"] - 1].rstrip("\r")
                    out.append({"id": row["id"], "status": row["status"], "handed": keys[0][len("handed="):],
                                "text": line.split(lib.ROW_SEP)[2].removeprefix(REPAIR_LEAD),
                                "reads": [k[len("read="):] for k in keys if k.startswith("read=")]})
    except (OSError, ValueError, KeyError, TypeError, IndexError, AttributeError) as e:
        raise lib.RolesError("the open asks do not read as a --asks --json listing carrying data: %s: %s"
                             % (type(e).__name__, e))
    return out


def read_open_repair(root, repair, asks_path):
    """`(word, id, prior)` of a repair against the open asks of the file `asks_path`, a `--asks --json` listing of the
    producer's (TOOL-dFurnishedOrders-7 §4 "Two repairs of one fact"): `reused` and the first ask repairing the same
    `handed` key with the same found line; `against` and the first repairing it with another, `prior` its `(found
    line, read keys)`; `new` with neither, or no listing. RolesError where the listing does not read, as
    `extract_repair_asks` refuses it."""
    if asks_path is None:
        return "new", None, None
    try:
        listing = pathlib.Path(asks_path).read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as e:
        raise lib.RolesError("the producer's open asks do not read: %s: %s" % (type(e).__name__, e))
    held = [(a["id"], a["text"], a["reads"]) for a in extract_repair_asks(root, listing)
            if a["status"] == "OPEN" and a["handed"] == repair["handed"]]
    for ask_id, text, _reads in held:
        if REPAIR_JOIN + repair["found"] + REPAIR_JOIN in REPAIR_JOIN + text + REPAIR_JOIN:
            return "reused", ask_id, None
    return ("against", held[0][0], held[0][1:]) if held else ("new", None, None)


def derive_return_locator(root, path):
    """The `seen` locator of the return in the file `path`, `` `<repo-relative path>`@<sha> ``: the last commit that
    touched it, else HEAD where none has yet, whose child the return's own commit is. RolesError for a return outside
    the repository, or one whose path a locator cannot spell, since the ask would point at nothing."""
    try:
        rel = pathlib.Path(os.path.realpath(path)).relative_to(os.path.realpath(root)).as_posix()
    except ValueError:
        raise lib.RolesError("the return %s is outside this repository, so an ask could not point at it: put it under "
                             "the build's prompts folder" % path.as_posix())
    if re.search(r"[`\r\n]| · | → ", rel):
        raise lib.RolesError("the return's path %s holds a backtick, a separator or a line break" % json.dumps(rel))
    try:
        sha = read_git_stdout(root, "log", "-1", "--format=%H", "--", rel).strip() \
            or read_git_stdout(root, "rev-parse", "HEAD").strip()
    except subprocess.CalledProcessError:
        raise lib.RolesError("the return %s has no commit to pin: git names none in %s" % (rel, root.as_posix()))
    return "`%s`@%s" % (rel, sha[:8])


def render_repair_rows(root, repair, build, seen, ask_id, filed, prior):
    """The three rows of a repair's ask, the ask, its SEV and its KEEP, as the memory-tree kit's `backlog.py render`
    prints them (TOOL-dFurnishedOrders-7 S6). `prior` is `read_open_repair`'s of an ask it contradicts: both found
    lines and both `read=` keys are then carried, the first filed first."""
    found, reads = prior or (None, [])
    text = REPAIR_LEAD + (found + REPAIR_JOIN if prior else "") + repair["found"]
    data = " ".join(["handed=" + repair["handed"]] + ["read=" + r for r in dict.fromkeys(reads + [repair["read"]])]
                    + (["stale=" + repair["stale"]] if "stale" in repair else []))
    if lib.ROW_SEP in data or " → " in data:
        raise lib.RolesError("the repair's keys hold a separator, which would split the ask's row: %s" % data[:80])
    return run_memory_tool(root, "backlog.py", "render", "--json", sent=json.dumps([
        {"shape": "ask", "args": {"ask_id": ask_id, "filed": filed, "text": text,
                                  "clauses": [["seen", seen], ["data", data], ["accept", REPAIR_ACCEPT]]}},
        {"shape": "sev", "args": {"target": ask_id, "level": REPAIR_SEV[0], "why": REPAIR_SEV[1]}},
        {"shape": "status", "args": {"verb": "KEEP", "target": ask_id, "why": REPAIR_KEEP % build}}]))


def print_repair_routes(root, memory_root, path, build, row=None, asks=None, ask_id=None, filed=None):
    """`route-repair`'s output (TOOL-dFurnishedOrders-7 S6), as the module doc states: one JSON line per repair of the
    return in the file `path`, read from `root` when relative; with `row`, that repair's standing against the listing
    `asks`; with `ask_id` and `filed` too, its three rows. RolesError as its readers raise, and for a `row` out of
    range."""
    path = path if path.is_absolute() else root / path
    repairs, own = read_return_repairs(root, path)
    if row is not None:
        if not 1 <= row <= len(repairs):
            raise lib.RolesError("--row %d — the return declares %d repair(s)" % (row, len(repairs)))
        repair, seen = repairs[row - 1], derive_return_locator(root, path)
        word, held, prior = read_open_repair(root, repair, asks)
        if ask_id is None:
            claim = hashlib.sha256("\0".join(repair[f] for f in lib.REPAIR_FIELDS).encode("utf-8")).hexdigest()[:12]
            out = "%s %s %s\n" % (word, held or "-", claim)
        else:
            out = render_repair_rows(root, repair, build, seen, ask_id, filed, prior)
        sys.stdout.buffer.write(out.encode("utf-8"))
        return
    value = lib.read_policy_setting("roles.on-contradiction", root, with_default=True) if repairs else None
    out = []
    for n, repair in enumerate(repairs, 1):
        producer = lib.derive_repair_producer(repair["handed"], root, memory_root, own or build)
        # S4: a None means no policy kit answered, which the reader has already noted
        route = lib.derive_repair_route(repair, value or "repair-and-record", producer, root)
        word, family = route["route"].split(" ")[0], None
        if word == "ask":
            head = run_memory_tool(root, "gen_build_index.py", "--print-front-matter", producer)
            m = re.search(r"(?m)^roster:[ \t]*([A-Z]+)", head)
            if not m:
                raise lib.RolesError("the build %s has no roster family, so no ask can be filed in it" % producer)
            family = m.group(1)
        out.append(json.dumps({"n": n, "actor": route["actor"], "route": word, "reoffer": route["reoffer"],
                               "fields": route["fields"], "producer": producer, "family": family,
                               "handed": repair["handed"], "read": repair["read"]}, ensure_ascii=False) + "\n")
    sys.stdout.buffer.write("".join(out).encode("utf-8"))


def load_run_journal(path):
    """One harness run's agents from its `journal.jsonl`, one per `started` entry in journal order, as
    `{"id", "label", "returned", "failed", "result"}`: `returned` once a `result` or `failed` entry
    names the agent, `result` that `result` entry's value. A line that does not parse is skipped."""
    agents, by_id = [], {}
    for line in lib.load_text(path).split("\n"):
        try:
            e = json.loads(line) if line.strip() else None
        except (ValueError, RecursionError):
            e = None
        if not isinstance(e, dict) or not isinstance(e.get("agentId"), str):
            continue
        if e.get("type") == "started" and e["agentId"] not in by_id:
            by_id[e["agentId"]] = {"id": e["agentId"], "returned": False, "failed": False, "result": None,
                                   "label": e["label"] if isinstance(e.get("label"), str) and e["label"] else None}
            agents.append(by_id[e["agentId"]])
        elif e.get("type") in ("result", "failed") and e["agentId"] in by_id:
            by_id[e["agentId"]].update(returned=True, failed=e["type"] == "failed" or by_id[e["agentId"]]["failed"],
                                       **({"result": e.get("result")} if e["type"] == "result" else {}))
    return agents


def load_agent_record(session_dir, agent_id, run_id=None):
    """What `load_agent_transcript` reads of one agent's transcript under `session_dir`, found by
    `resolve_agent_transcript` (TOOL-dBoundRoles-43 S56); every field None and `files` empty where the
    id, or a given `run_id`, is off `PATH_ID_RE`'s shape (TOOL-dWellOiledMachine-975 S3)."""
    p = resolve_agent_transcript(session_dir, agent_id, run_id)
    return load_agent_transcript(p) if p is not None else dict(
        dict.fromkeys(("type", "description", "effort", "model", "wall", "tokens", "first", "last", "notices", "calls")),
        files=set())


def load_run_agents(session_dir, run_id):
    """`[(journal entry, transcript record)]` of one harness run, in journal order
    (TOOL-dWellOiledMachine-975 S3): `load_run_journal` of the `journal.jsonl` beside the run's
    transcripts, each started agent's transcript read by `load_agent_record`; the one walk the text and
    JSON forms of `agents --run` read. RolesError when the journal is absent."""
    journal = resolve_agent_transcript(session_dir, "-", run_id).with_name("journal.jsonl")
    if not journal.is_file():
        raise lib.RolesError("run %s has no journal: %s is absent" % (run_id, journal.as_posix()))
    return [(e, load_agent_record(session_dir, e["id"], run_id)) for e in load_run_journal(journal)]


def print_agent_objects(root, session_arg, run_id):
    """The `agents --run <run-id> --json` form (TOOL-dWellOiledMachine-975 S4): one line of sorted JSON
    per agent `load_run_agents` returns, `{"id", "label", "type", "effort", "tokens"}`, the journal's
    label and the transcript's fields as read and unrendered, each None where its record holds none.
    It reads no charter, conf or role index. Returns 2, printing why, where no session file is found;
    a run that started no agent prints nothing and one note. RolesError on an absent journal."""
    session, why = resolve_session_file(root, session_arg)
    if session is None:
        print("handoff: %s" % why, file=sys.stderr)
        return 2
    started = load_run_agents(derive_session_dir(session), run_id)
    for e, tr in started:
        write_json_line({"id": e["id"], "label": e["label"], "type": tr["type"], "effort": tr["effort"],
                         "tokens": tr["tokens"]})
    if not started:
        print("handoff: note — run %s has started no agent yet" % run_id, file=sys.stderr)
    return 0


def render_shape_line(definition, fields):
    """`- <definition>` with each `<name>` replaced by `fields[name]`, every ` · ` inside a value made
    `, ` and every line break a space, so no value can add a field; RolesError naming a placeholder
    the dict does not hold, since a line printed from a guessed shape is no line."""
    head = definition.split(" — ", 1)[0]

    def render_field(m):
        if m.group(1) not in fields:
            raise lib.RolesError("the governing doc's %s shape names %s, a field handoff.py agents does "
                                 "not derive" % (head, m.group(1)))
        return " ".join(str(fields[m.group(1)]).splitlines()).replace(" · ", ", ")
    return "- " + SHAPE_FIELD_RE.sub(render_field, definition)


def print_shape_line(head, doc, given):
    """Print the `head` shape of `doc`'s micro-format fence filled from `given`, `{name: value}`, as UTF-8
    bytes (TOOL-dWellOiledMachine-991 S1). An optional `[ · …]` group is kept, its brackets cut, when every
    placeholder in it is given, and cut whole when none is or it holds none (§8 F1). RolesError, nothing
    printed, on an unreadable doc, no fence, an undefined head, a given name the shape lacks, a group
    given in part, or a placeholder outside every group left out."""
    shapes = lib.extract_microformat_shapes(lib.load_text(doc))
    if not shapes:
        raise lib.RolesError("%s holds no micro-format fence defining a shape, so no line can be filled" % doc)
    if head not in shapes:
        raise lib.RolesError("%s's micro-format fence defines no `%s` shape; its heads are %s"
                             % (doc, head, ", ".join(shapes)))
    definition = shapes[head]
    names = list(dict.fromkeys(SHAPE_FIELD_RE.findall(definition)))
    unknown = [n for n in given if n not in names]
    if unknown:
        raise lib.RolesError("the `%s` shape of %s names no field %s; its fields are %s"
                             % (head, doc, ", ".join(unknown), ", ".join(names)))

    def render_group(m):
        inside = list(dict.fromkeys(SHAPE_FIELD_RE.findall(m.group(0))))
        absent = [n for n in inside if n not in given]
        if absent and len(absent) < len(inside):
            raise lib.RolesError("the `%s` shape's optional group `%s` takes its fields together, and --field "
                                 "gives no %s" % (head, m.group(0), ", ".join(absent)))
        return m.group(0)[1:-1] if inside and not absent else ""
    filled = SHAPE_GROUP_RE.sub(render_group, definition)
    required = SHAPE_FIELD_RE.findall(SHAPE_GROUP_RE.sub("", definition))
    missing = list(dict.fromkeys(n for n in required if n not in given))
    if missing:
        raise lib.RolesError("the `%s` shape of %s needs --field for %s" % (head, doc, ", ".join(missing)))
    sys.stdout.buffer.write((render_shape_line(filled, given) + "\n").encode("utf-8"))


def render_outcome(failed, status, result, files):
    """What a `returned` line says the agent produced, the first that applies: `failed` for a journal
    `failed` entry, a notification's status when it is not `completed`; `committed <sha>` or `not
    committed` for a result holding a boolean `committed`, the unit harness's verdict; else `wrote
    <n> files`, the distinct paths its write tool uses name."""
    if failed:
        return "failed"
    if status and status != "completed":
        return status
    if isinstance(result, dict) and isinstance(result.get("committed"), bool):
        sha = result.get("sha")
        return "committed %s" % sha if result["committed"] and isinstance(sha, str) else "not committed"
    return "wrote 1 file" if len(files) == 1 else "wrote %d files" % len(files)


def render_notice_suffix(notices):
    """What a `returned` line's outcome closes with for its agent's `(class, labels)` pairs, ` + notice <class>
    <label>,<label>` once per class present, each label once; `` for none (TOOL-dFurnishedOrders-3 S4)."""
    held = {}
    for cls, labels in notices:
        held.setdefault(cls, {}).update(dict.fromkeys(labels))
    return "".join(" + " + " ".join(["notice", cls, ",".join(labels)]).rstrip() for cls, labels in held.items())


def render_wall(seconds):
    """`45s` under a minute, `7m47s` under an hour, `1h02m` beyond; UNKNOWN for None."""
    if seconds is None:
        return UNKNOWN
    if seconds < 60:
        return "%ds" % seconds
    if seconds < 3600:
        return "%dm%02ds" % divmod(seconds, 60)
    return "%dh%02dm" % (seconds // 3600, seconds % 3600 // 60)


def render_tokens(count):
    """A count under 1000 as is, one at or above it in thousands to one decimal; UNKNOWN for None."""
    if count is None:
        return UNKNOWN
    return str(count) if count < 1000 else "%.1fk" % (count / 1000)


def resolve_build_ledger(root, memory_root, build, tail, noun):
    """`(path, unit ids, None)` of the build's one file under `<MEMORY_ROOT>/builds/<build>/build/` whose name ends
    `tail`, else of the `<today>-build-<first id><tail>` it is created as; the ids are those the build's specs
    define on their first line, in order. `(None, None, why)` where no build, no build folder or no specced id
    names one; RolesError naming both files where two end so. `noun` is what the texts call the file."""
    if not build:
        return None, None, "no build names these agents, so no %s is written" % noun
    bdir = root / memory_root / "builds" / build
    if not bdir.is_dir():
        return None, None, "%s does not exist, so no %s is written" % (bdir.relative_to(root).as_posix(), noun)
    folder = bdir / "build"
    found = sorted(folder.glob("*" + tail)) if folder.is_dir() else []
    if len(found) > 1:
        raise lib.RolesError("%s holds %d %ss, %s; one build keeps one" % (
            folder.relative_to(root).as_posix(), len(found), noun, " and ".join(p.name for p in found)))
    id_re = re.compile(r"^# ([A-Z]+)-%s-([0-9]+) — " % re.escape(build))
    ids = set()
    for p in sorted((bdir / "spec").rglob("*.md")) if (bdir / "spec").is_dir() else []:
        m = id_re.match(lib.load_text(p).split("\n", 1)[0])
        if m:
            ids.add((m.group(1), int(m.group(2))))
    if not ids:
        return None, None, ("no spec under %s/spec defines a unit id on its first line, so the %s would serve "
                            "nothing and is not written" % (bdir.relative_to(root).as_posix(), noun))
    ids = ["%s-%s-%d" % (fam, build, num) for fam, num in sorted(ids)]
    return (found[0] if found else folder / ("%s-build-%s%s" % (datetime.date.today().isoformat(), ids[0], tail)),
            ids, None)


def set_binding_lines(text, ids, prefix=""):
    """`text` with its Serves line naming `ids` and a cause line under it, each opening with `prefix`, the comment
    marker of a file that is not Markdown (TOOL-dTaggedLuggage-1 S1). The first Serves line is replaced where it
    stands, and where there is none the line goes on top. The cause is the first id (TOOL-dTotalRecall-36 S3): one
    already present is kept and a missing one inserted, since a doubled key is a header the reader refuses."""
    serves = "%s**Serves:** log %s" % (prefix, " ".join(ids))
    if not re.search(r"(?m)^%s\*\*Caused-by:\*\*" % re.escape(prefix), text):
        serves += "\n%s**Caused-by:** %s" % (prefix, ids[0])
    line = re.compile(r"(?m)^%s\*\*Serves:\*\*.*$" % re.escape(prefix))
    return line.sub(lambda _: serves, text, count=1) if line.search(text) else serves + "\n" + text


def write_agent_ledger(root, memory_root, build, lines):
    """Add each of `lines` (already re-rooted at the ledger's folder) whose head and last field no line
    of the ledger holds, and return one note naming what happened. The ledger is the one `*-agent-ledger.md`
    `resolve_build_ledger` answers, and where that answers none its reason is the note; its Serves line is
    re-derived on every write from the unit ids the build's specs define on their first line. The file is
    rewritten whole, UTF-8 with LF line ends, only when it changes."""
    path, ids, why = resolve_build_ledger(root, memory_root, build, LEDGER_TAIL, "agent ledger")
    if path is None:
        return why
    old = lib.load_text(path) if path.is_file() else None
    if old is not None:
        text = set_binding_lines(old, ids)
    else:
        text = ("# %s — agent ledger\n\n%s\nGenerated by the roles kit's `handoff.py agents`: one line per "
                "agent dispatch and return, each added once and never edited.\n\n" % (build, set_binding_lines("", ids)))

    def derive_key(line):
        return line[2:].split(" — ", 1)[0], line.rsplit(" · ", 1)[-1]
    held = {derive_key(ln) for ln in text.split("\n") if ln.startswith("- ")}
    added = 0
    for line in lines:
        if derive_key(line) not in held:
            text = (text if text.endswith("\n") else text + "\n") + line + "\n"
            held.add(derive_key(line))
            added += 1
    if text == old or (old is None and not added):
        return "%s: 0 line(s) added" % path.relative_to(root).as_posix()
    path.parent.mkdir(exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return "%s: %d line(s) added" % (path.relative_to(root).as_posix(), added)


def derive_metric_rows(role, item, task_sha, agent, counts):
    """The METRIC_FIELDS rows of one returned agent (TOOL-dFurnishedOrders-10 S6): for each source of METRIC_CLASSES
    that `counts` maps to a count per its own words, one row per class of it, zeros included. A source at None was
    not read for the agent and gives no row, so a missing row is never read as a zero."""
    return [(role, item, task_sha, agent, cls, held.get(word, 0)) for source, classes in METRIC_CLASSES.items()
            if (held := counts.get(source)) is not None for word, cls in classes.items()]


def write_role_metrics(root, memory_root, build, rows):
    """Add each of `rows`, METRIC_FIELDS tuples, whose agent and class no row of the build's metrics file holds, and
    return one note naming what happened (TOOL-dFurnishedOrders-10 S5). The file is the one `*-role-metrics.tsv`
    `resolve_build_ledger` answers, and where that answers none its reason is the note. It opens with the two `# `
    lines of `set_binding_lines`, re-derived on every write and added to a file that lacks them, then the column
    line, then one tab-separated line per row (TOOL-dTaggedLuggage-1 S2). A `#` line is kept and is never a row. A
    row is never edited, and the file is rewritten whole, UTF-8 with LF line ends, only when it changes."""
    path, ids, why = resolve_build_ledger(root, memory_root, build, METRICS_TAIL, "metrics file")
    if path is None:
        return why
    old, columns = lib.load_text(path) if path.is_file() else None, "\t".join(METRIC_FIELDS)
    lines = [ln for ln in (old or "").split("\n") if ln.strip()]
    top = next((n for n, ln in enumerate(lines) if not ln.startswith("#")), len(lines))
    # only the head is handed to set_binding_lines, so no row can be read as a binding line
    head, body = lines[:top], lines[top + (lines[top:top + 1] == [columns]):]
    held, had = {tuple(ln.split("\t")[3:5]) for ln in body if not ln.startswith("#")}, len(body)
    for row in rows:
        # a tab or a line break inside a value would forge a column or a row
        cells = [" ".join(str(v).split()) for v in row]
        if tuple(cells[3:5]) not in held:
            held.add(tuple(cells[3:5]))
            body.append("\t".join(cells))
    added = len(body) - had
    text = set_binding_lines("".join(ln + "\n" for ln in head), ids, "# ") + "\n".join([columns, *body]) + "\n"
    if text != old and (old is not None or added):
        path.parent.mkdir(exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    return "%s: %d row(s) added" % (path.relative_to(root).as_posix(), added)


def check_metric_items(rows):
    """One note per `role · item` pair of `rows` that is no cell of the role-by-step matrix the loop kit prints
    (TOOL-dFurnishedOrders-10 S7), an item of `-` left out; or the one note saying the matrix was not read. It
    refuses nothing, since a row off the matrix is still what the agent did."""
    try:
        matrix, why = lib.read_item_matrix(KIT_DIR), "no loop kit resolves"
        if matrix is not None:
            held = {(role, tag) for role, cells in matrix["roles"].items() for tags in cells.values() for tag in tags}
            return ["%s · %s is off-matrix: the role acts in no such item" % pair
                    for pair in dict.fromkeys(row[:2] for row in rows) if pair[1] != "-" and pair not in held]
    except (lib.RolesError, LookupError, AttributeError, TypeError) as e:
        why = str(e)
    return ["matrix unarmed — %s; no metric row's item was looked up" % why]


def print_agent_lines(root, memory_root, charter_path, session, handoff_arg, run_id, write=False):
    """Print the governing doc's `agent` line for each agent the selector names, then its `returned`
    line once it has returned, filled by name from the session's records and the role index
    (TOOL-aOrientedCast-20). When `write` is true, add each line holding no UNKNOWN
    field to the build's agent ledger; else write nothing and note the held lines and `--write`
    (TOOL-aOrientedCast-25). A `returned` line's outcome closes with its agent's harness notices, those its
    return came back with and those of its own transcript, `load_notices`' (TOOL-dFurnishedOrders-3 S4).
    Beside the ledger, each returned agent whose role the role index holds gives the `derive_metric_rows` of its
    calls by orientation class, its calls the hook found answered and its notices, written through
    `write_role_metrics` and counted in that note without `write` (TOOL-dFurnishedOrders-10 S6).
    RolesError on a refusal, with nothing printed."""
    from render_agents import INDEX_REL  # the renderer's index path, as print_roster imports the checker's
    doc = charter_path.relative_to(root).as_posix() if root in charter_path.parents else charter_path.as_posix()
    shapes = lib.extract_microformat_shapes(lib.load_text(charter_path))
    for head in ("agent", "returned"):
        if head not in shapes:
            raise lib.RolesError("the governing doc %s defines no `%s` shape in its micro-format fence, so "
                                 "no %s line can be composed" % (doc, head, head))
    try:
        index = json.loads(lib.load_text(root / INDEX_REL))
    except ValueError as e:
        raise lib.RolesError("%s is not JSON — %s; re-render it with render_agents.py --write" % (INDEX_REL, e))
    held = index.get("roles") if isinstance(index, dict) and isinstance(index.get("roles"), dict) else {}
    calls, notified, bad = load_session_calls(session, resolve_session_cache(root))
    notes = ["%s: %d line(s) did not parse as JSON and were skipped" % (session.as_posix(), bad)] if bad else []
    sdir = derive_session_dir(session)

    def resolve_repo_path(value, need_file):
        p = pathlib.Path(os.path.normpath(root / value)) if isinstance(value, str) and value else None
        ok = p is not None and root in p.parents and (p.is_file() or not need_file)
        return p.relative_to(root).as_posix() if ok else None

    def read_agent_notices(aid, tr, run=None, on_return=()):
        path = resolve_agent_transcript(sdir, aid, run)
        there = path is not None and path.is_file()
        pairs = [*on_return, *(load_notices(root, path, notes).get(None, []) if there else [])]
        # TOOL-dFurnishedOrders-10 S4: `notices` stays None where the transcript was not read, and under `none` the
        # verb exits before it opens one
        if there and not any(n.startswith(NOTICES_UNREAD) for n in notes) \
                and lib.read_policy_setting("notices.record", root, True) not in (None, "none"):
            tr["notices"] = pairs
        if there:
            tr["calls"] = load_orientation_calls(root, path, notes)
        return render_notice_suffix(pairs)

    agents = []  # (agent id, transcript, role fallback, unit, prompt path, model fallback, returned, outcome)
    if handoff_arg is not None:
        hpath = pathlib.Path(os.path.normpath(root / handoff_arg))
        hrel = hpath.relative_to(root).as_posix() if root in hpath.parents else hpath.as_posix()
        marker = lib.extract_unfenced_marker(lib.load_text(hpath))
        if not marker:
            raise lib.RolesError("%s carries no gov:handoff marker line, so no Agent call can be matched to "
                                 "it" % hrel)
        hits = [c for c in calls if c["name"] == "Agent"
                and (m := lib.extract_prompt_marker(c["input"].get("prompt", ""))) and m.group(0) == marker.group(0)
                and isinstance(c["result"], dict) and isinstance(c["result"].get("agentId"), str)]
        if not hits:
            raise lib.RolesError("no Agent call in %s opens its prompt with the marker line of %s and has a "
                                 "result naming its agent" % (session.as_posix(), hrel))
        build, run = marker.group("build"), "direct"
        by_call = load_notices(root, session, notes)
        for c in hits:
            aid = c["result"]["agentId"]
            tr = load_agent_record(sdir, aid)
            unit = marker.group("unit") if marker.group("unit") != "-" else tr["description"]
            returned = c["id"] in notified or c["result"].get("status") == "completed"
            agents.append((aid, tr, marker.group("role"), unit, (hpath.name, marker.group("path")),
                           c["result"].get("resolvedModel"), returned,
                           render_outcome(False, notified.get(c["id"]), None, tr["files"])
                           + (read_agent_notices(aid, tr, None, by_call.get(c["id"], ())) if returned else "")))
    else:
        started = load_run_agents(sdir, run_id)
        wf = next((c for c in calls if c["name"] == "Workflow" and isinstance(c["result"], dict)
                   and c["result"].get("runId") == run_id), None)
        args = (wf or {}).get("input", {}).get("args")
        if isinstance(args, str):
            try:
                args = json.loads(args)
            except ValueError:
                args = None
        args = args if isinstance(args, dict) else {}
        prompt = resolve_repo_path(args.get("briefPath"), True) \
            or resolve_repo_path((wf or {}).get("input", {}).get("scriptPath"), False)
        if wf is None:
            notes.append("no Workflow call in %s has run %s, so its prompt link is unknown and its build is "
                          "the session card's" % (session.as_posix(), run_id))
        build = args.get("slug") if isinstance(args.get("slug"), str) and SLUG_RE.match(args["slug"]) else None
        if build is None and started:
            card, why = resolve_card_path(root, None)
            route = extract_card_section(lib.load_text(card), "route") if card else None
            m = re.search(r"^- build:[ \t]*(\S+)[ \t]*$", route or "", re.M)
            build = m.group(1) if m and SLUG_RE.match(m.group(1)) else None
            if build is None:
                notes.append("no build from the Workflow call's slug or the session card's last route: %s"
                             % (why or "the route names no `- build: <slug>` line"))
        if not started:
            notes.append("run %s has started no agent yet" % run_id)
        run = run_id
        for e, tr in started:
            unit =extract_label_unit(e["label"]) or e["label"] or tr["description"]
            agents.append((e["id"], tr, None, unit, (prompt.rsplit("/", 1)[-1], prompt) if prompt else (None, None),
                           None, e["returned"], render_outcome(e["failed"], None, e["result"], tr["files"])
                           + (read_agent_notices(e["id"], tr, run_id) if e["returned"] else "")))
    item, task_sha = (marker.group("item") or "-", marker.group("task_sha")) if handoff_arg is not None else ("-", "-")
    out, ledger, metered = [], [], []
    for aid, tr, role_fallback, unit, (name, path), model_fallback, returned, outcome in agents:
        role = tr["type"] or role_fallback
        level = tr["effort"]
        entry = held.get(role) if isinstance(held.get(role), dict) else {}
        if returned and role in held:
            metered.append((role, aid, tr))
        gates = entry.get("gates") if isinstance(entry.get("gates"), list) else []
        fields = {"role": role, "level": level, "model": tr["model"] or model_fallback, "unit-id|label": unit,
                  "name": name, "path": path,
                  "class": entry.get("writes") if isinstance(entry.get("writes"), str) and entry["writes"] else "none",
                  "legs|none": ", ".join(str(g) for g in gates) or "none", "run-id|direct": run, "agent-id": aid,
                  "outcome": outcome, "wall": render_wall(tr["wall"]), "tokens": render_tokens(tr["tokens"])}
        fields = {k: UNKNOWN if v is None or v == "" else v for k, v in fields.items()}
        for head in ("agent", "returned") if returned else ("agent",):
            used = SHAPE_FIELD_RE.findall(shapes[head])
            out.append(render_shape_line(shapes[head], fields))
            missing = [k for k in used if fields.get(k) == UNKNOWN]
            if missing:
                notes.append("run %s/%s: no record answers %s, so its %s line holds %s and stays out of the "
                             "ledger" % (run, aid, ", ".join(dict.fromkeys(missing)), head, UNKNOWN))
                continue
            folder = root / memory_root / "builds" / str(build) / "build"
            rooted = dict(fields, path=lib.derive_rel_path(root / path, folder)) \
                if fields["path"] != UNKNOWN else fields
            ledger.append(render_shape_line(shapes[head], rooted))
    answered = None
    if metered:
        try:
            answered = lib.read_answered_calls(root, session.stem)
            if answered is None:
                notes.append("session %s has no answered-call record, so no answered row is composed" % session.stem)
            elif answered[1]:
                notes.append("%d line(s) of session %s's answered-call record are malformed and were not counted"
                             % (answered[1], session.stem))
        except lib.RolesError as e:
            notes.append("answered calls unread: %s" % e)
    rows = []
    for role, aid, tr in metered:
        rows += derive_metric_rows(role, item, task_sha, aid, {
            "calls": tr["calls"],
            "answered": None if answered is None else collections.Counter(
                r["verdict"] for r in answered[0] if r["agent_id"] == aid),
            "notices": None if tr["notices"] is None else collections.Counter(cls for cls, _labels in tr["notices"])})
    if write:
        if ledger:
            notes.append(write_agent_ledger(root, memory_root, build, ledger))
        if rows:
            notes.append(write_role_metrics(root, memory_root, build, rows))
            notes.extend(check_metric_items(rows))
    elif ledger or rows:
        notes.append("%d complete line(s) and %d metric row(s) held, nothing written; pass --write to add them to the "
                     "agent ledger and the metrics file at a bookkeeping step, when no pass is running"
                     % (len(ledger), len(rows)))
    if out:
        sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8"))
    for line in notes:
        print("handoff: note — %s" % line, file=sys.stderr)


def render_intake_body(root, role, inputs):
    """S3: the `intake` message's body, a `for: <role>` line, then each input of `SEND_INPUTS` given, in that
    order, as a `<name>:` line and the text of the file it names, CRLF folded; a relative path is read from
    the repository root. A file that does not read as UTF-8 raises RolesError naming the input."""
    parts = ["for: %s\n" % role]
    for name in SEND_INPUTS:
        if name not in inputs:
            continue
        p = root / inputs[name]
        try:
            text = p.read_bytes().decode("utf-8").replace("\r\n", "\n").strip("\n")
        except (OSError, UnicodeDecodeError) as e:
            raise lib.RolesError("input:%s — %s cannot be read as UTF-8 text: %s" % (name, inputs[name], e))
        parts.append("%s:\n%s\n" % (name, text))
    return "\n".join(parts)


def write_intake_message(root, slug, to, role, inputs):
    """S3: one `intake` message to `to`, posted on this session's mail ref through the unattended kit's
    `--mail post <slug>`, `slug` the sender's build and the question's first non-blank line the subject.
    Prints `handoff — sent · intake · <message id> · <to>` and returns 0, or relays the writer's lines and
    returns its exit, so its `mail — refused · recipient` line is what a recipient it refuses prints."""
    body = render_intake_body(root, role, inputs)
    question = body.split("\nquestion:\n", 1)[1]
    subject = next((ln.strip() for ln in question.split("\n") if ln.strip()), "")[:120]
    try:
        sh = lib.resolve_kit_dir(MAIL_HOME, MAIL_SCRIPT, KIT_DIR) / MAIL_SCRIPT
    except LookupError as e:
        raise lib.RolesError("no unattended kit resolves beside this one, so no mailbox can be posted to: %s" % e)
    bash = resolve_bash()
    if not bash:
        raise lib.RolesError("no bash resolves, so the unattended kit's mailbox writer cannot run")
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="\n", suffix=".md", delete=False) as fh:
        fh.write(body)
    try:
        status, out, err = lib.run_bounded([bash, str(sh), "--mail", "post", slug, "--to", to, "--kind", INTAKE_KIND,
                                            "--subject", subject, fh.name], str(root), MAIL_BOUND_S)
    finally:
        os.unlink(fh.name)
    if status == "TIMEOUT":
        raise lib.RolesError("the mailbox writer did not return within %d s; nothing is known to be posted"
                             % MAIL_BOUND_S)
    posted = re.search(r"^mail — posted (\S+) · ", out, re.M)
    if status == 0 and posted:
        print("handoff — sent · %s · %s · %s" % (INTAKE_KIND, posted.group(1), to))
        return 0
    sys.stdout.write(out)
    sys.stderr.write(err)
    return status or 2


def main(argv):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(prog="handoff.py", description="Render, check and map role handoffs.")
    sub = ap.add_subparsers(dest="verb", required=True)
    r = sub.add_parser("render")
    r.add_argument("--role", required=True)
    r.add_argument("--build", required=True)
    r.add_argument("--unit", action="append", default=[])
    r.add_argument("--item")
    r.add_argument("--allowance", action="append", default=[])
    r.add_argument("--card")
    r.add_argument("--input", action="append", default=[])
    r.add_argument("--upstream")
    r.add_argument("--for", dest="for_role")
    r.add_argument("--framed-by")
    r.add_argument("--read", action="append", default=[])
    dest = r.add_mutually_exclusive_group()
    dest.add_argument("--out")
    dest.add_argument("--stdout", action="store_true")
    dest.add_argument("--stand-in", action="store_true")
    r.add_argument("--part", choices=("full", "task", "pointer"), default="full")
    fa = sub.add_parser("facts")
    fa.add_argument("--build", required=True)
    fa.add_argument("--unit")
    fa.add_argument("--input", action="append", default=[])
    sub.add_parser("harness-args").add_argument("harness")
    sub.add_parser("stage-rows").add_argument("harness")
    se = sub.add_parser("stage-efforts")
    se.add_argument("workflow")
    se.add_argument("--model")
    sd = sub.add_parser("shape-digest")
    sd.add_argument("harness")
    sd.add_argument("workflow")
    sd.add_argument("--model")
    sd.add_argument("--json", action="store_true")
    sub.add_parser("experiment-args").add_argument("workflow")
    sub.add_parser("role-efforts").add_argument("--model")
    sub.add_parser("check").add_argument("file")
    sub.add_parser("frame").add_argument("file", help="the prompt writer's own handoff; the framing is read from stdin")
    sub.add_parser("roster")
    ag = sub.add_parser("agents")
    sel = ag.add_mutually_exclusive_group(required=True)
    sel.add_argument("--handoff")
    sel.add_argument("--run")
    ag.add_argument("--session")
    ag.add_argument("--write", action="store_true")
    ag.add_argument("--json", action="store_true",
                    help="with --run: one JSON object per started agent, its id, label, type, effort and tokens")
    sub.add_parser("check-return")
    sl = sub.add_parser("shape-line")
    sl.add_argument("head")
    sl.add_argument("--doc", required=True)
    sl.add_argument("--field", action="append", default=[], help="<name>=<value>, a name as between the angle brackets")
    cf = sub.add_parser("check-return-file")
    cf.add_argument("--role", required=True)
    cf.add_argument("--file", required=True)
    cf.add_argument("--object", action="store_true")
    oq = sub.add_parser("owner-question")
    oq.add_argument("--kind", required=True)
    oq.add_argument("--build", help="the build whose attendance override is read, and whose live run gives the default "
                                    "of --since where the session asked about holds it; the policy value without it")
    oq.add_argument("--session", help="the session whose turns are read, and that has to hold the run of --build, default "
                                      "this one")
    oq.add_argument("--since", help="the run's start, YYYY-MM-DDTHH:MM:SSZ: only an owner turn after it attends; default "
                                    "the lease-utc of the live run of --build that the session holds")
    rr = sub.add_parser("route-refusal")
    rr.add_argument("--return", dest="return_file", required=True)
    rr.add_argument("--budget-spent", action="store_true")
    rp = sub.add_parser("route-repair")
    rp.add_argument("--return", dest="return_file", required=True)
    rp.add_argument("--build", required=True)
    rp.add_argument("--row", type=int)
    rp.add_argument("--asks")
    rp.add_argument("--id")
    rp.add_argument("--filed")
    sc = sub.add_parser("return-schema")
    sc.add_argument("--role", required=True)
    sc.add_argument("--upstream")
    sc.add_argument("--part", choices=("full", "rows"), default="full")
    ar = sub.add_parser("agent-return")
    ar.add_argument("--agent", required=True)
    ar.add_argument("--session")
    rs = sub.add_parser("run-state")
    rs.add_argument("--session", required=True)
    rs.add_argument("--from", dest="start", type=int, default=0,
                    help="a byte offset at a line start, as a previous call's offset line printed")
    sn = sub.add_parser("send")
    sn.add_argument("--to")
    sn.add_argument("--build")
    sn.add_argument("--for", dest="for_role")
    sn.add_argument("--unit")
    sn.add_argument("--input", action="append", default=[])
    a = ap.parse_args(argv)
    if a.verb == "send":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if a.verb == "send" and a.unit is not None:
        # TOOL-dWellOiledMachine-42 S3: a unit's work is offered at placement, never sent as a message
        m = UNIT_RE.match(a.unit)
        print("handoff — refused · a unit is offered: unit_holder.py offer %s %s --to <target>"
              % (a.build or (m.group(1) if m else "<slug>"), a.unit))
        return 1
    if a.verb == "send":
        if not a.to or not a.build or not a.for_role:
            ap.error("send takes --to build:<slug>|unit:<id>, --build <slug>, --for <role> and --input question=<file>")
        if not SLUG_RE.match(a.build):
            ap.error("--build '%s' is not a slug of letters" % a.build)
        if not ROLE_SLOT_RE.match(a.for_role):
            ap.error("--for '%s' is not a role slot" % a.for_role)
        if ":" in a.to and not a.to.startswith(SEND_RECIPIENTS):
            # §8 F4: the receiving driver's boundary read surfaces only its build's and its units' rows
            print("handoff — refused · --to %s: a hand-off is addressed to build:<slug> or unit:<id>, whose "
                  "driver's boundary read surfaces it" % a.to)
            return 1
        sent = {}
        for item in a.input:
            name, eq, value = item.partition("=")
            if not eq or not value or name not in SEND_INPUTS or name in sent:
                ap.error("--input %s: the name must be one of %s, given once as <name>=<file>"
                         % (item[:80], ", ".join(SEND_INPUTS)))
            sent[name] = value
        if "question" not in sent:
            ap.error("send takes --input question=<file>")
    if a.verb == "owner-question" and a.since is not None and not check_utc_stamp(a.since):
        ap.error("--since '%s' is not a UTC stamp, YYYY-MM-DDTHH:MM:SSZ" % a.since)
    if a.verb == "route-repair":
        if not SLUG_RE.match(a.build):
            ap.error("--build '%s' is not a slug of letters" % a.build)
        if (a.id is None) != (a.filed is None) or a.row is None and (a.id or a.asks) is not None:
            ap.error("route-repair takes --id and --filed together, and --id, --filed and --asks only with --row")
        if a.id is not None and not (UNIT_RE.match(a.id) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", a.filed)):
            ap.error("--id '%s' is no <FAMILY>-<slug>-<digits> or --filed '%s' no YYYY-MM-DD" % (a.id, a.filed))
    if a.verb == "check-return":
        # TOOL-dBoundRoles-5 S5 - a broken return check never blocks a stop: every failure exits 0.
        try:
            return run_return_check(sys.stdin.buffer.read().decode("utf-8", errors="replace"))
        except Exception as e:  # noqa: BLE001 - the fail-open boundary of a stop hook
            print("check-return: the check failed and the stop goes ahead: %s: %s" % (type(e).__name__, e),
                  file=sys.stderr)
            return 0
    if a.verb == "shape-line":
        # TOOL-dWellOiledMachine-991 S2: one fence shape filled, reading no repository, conf, charter or role index
        given = {}
        for item in a.field:
            name, eq, value = item.partition("=")
            if not eq or not name or not value or name in given:
                ap.error("--field %s: a field is <name>=<value>, both non-empty, each name given once"
                         % item[:80])
            given[name] = value
        try:
            print_shape_line(a.head, a.doc, given)
        except lib.RolesError as e:
            print("handoff: %s" % e, file=sys.stderr)
            return 2
        return 0
    if a.verb == "agents" and a.run is not None and not PATH_ID_RE.match(a.run):
        ap.error("--run '%s' is not a run id of letters, digits, '_' and '-'" % a.run)
    if a.verb == "agents" and a.json and a.run is None:
        ap.error("--json reads a harness run's agents: pass it with --run <run-id>, not --handoff")
    if a.verb == "agents" and a.json and a.write:
        ap.error("--json writes nothing: --write adds the text form's lines to the agent ledger, so drop one")
    if getattr(a, "model", None) is not None and not a.model.strip():
        ap.error("--model is empty: name the model id in use, or leave the flag off for the default levels")
    if a.verb in ("harness-args", "stage-rows", "stage-efforts", "shape-digest", "experiment-args", "role-efforts"):
        try:
            # the repository whose policy keys the levels read first (TOOL-dBoundRoles-21 S7) and whose
            # composition every verb reads (TOOL-dBoundRoles-20): the working directory's toplevel, else the
            # directory itself, where the reader refuses by name
            top, _why = lib.run_slot_reader(["rev-parse", "--show-toplevel"], ".", lib.CODE_BOUND_S, program="git")
            root = pathlib.Path(top.strip() or os.getcwd())
            if a.verb == "harness-args":
                print_harness_args(a.harness, root)
                return 0
            if a.verb == "stage-rows":
                print_stage_rows(a.harness, root)
                return 0
            if a.verb == "shape-digest":
                shape, parts = derive_shape_digest(a.harness, a.workflow, root, a.model)
                if a.json:
                    write_json_line({"shape": shape, "shape-parts": parts})
                else:
                    print(shape)
                return 0
            if a.verb == "experiment-args":
                print_experiment_args(a.workflow, root)
                return 0
            if a.verb == "stage-efforts":
                print_stage_efforts(a.workflow, a.model, root)
            else:
                print_role_efforts(a.model, root)
            return 0
        except lib.RolesError as e:
            print("handoff: %s" % e, file=sys.stderr)
            return 1
    if a.verb == "render" and a.part == "pointer" and a.stdout:
        ap.error("--part pointer names the prompt file, and --stdout writes none")
    inputs = {}
    if a.verb == "facts" and not a.input:
        ap.error("facts: name at least one --input <name>=<value>")
    if a.verb in ("render", "facts"):
        for item in a.input:
            name, eq, value = item.partition("=")
            if name in RENDER_FILLED_INPUTS:   # TOOL-dBoundRoles-43 S45: only `render --for <role>` fills it
                ap.error("--input %s: input:%s is filled only by render --for <role>, which derives it, so no "
                         "--input supplies it" % (item[:80], name))
            if not eq or name not in INPUT_NAMES or name in inputs:
                ap.error("--input %s: the name must be one of %s, given once as <name>=<value>; '%s' is not"
                         % (item, ", ".join(INPUT_NAMES), name))
            if name == "diff" and "\n" in value:
                ap.error("--input diff is one line")
            inputs[name] = value
        if not SLUG_RE.match(a.build):
            ap.error("--build '%s' is not a slug of letters" % a.build)
        units = a.unit if a.verb == "render" else [a.unit] if a.unit is not None else []
        for unit in units:
            m = UNIT_RE.match(unit)
            if not m:
                ap.error("--unit '%s' does not read <FAMILY>-<slug>-<digits>" % unit)
            if m.group(1) != a.build:
                ap.error("--unit %s carries the slug %s, not the build's %s: a slug mismatch"
                         % (unit, m.group(1), a.build))
            if units.count(unit) > 1:
                ap.error("--unit %s is given twice" % unit)
        # TOOL-dFurnishedOrders-2 S1: several units are one prompt-writer call's batch, and no other render's
        if len(units) > 1 and a.for_role is None:
            ap.error("--unit is given %d times: only `render --role %s --for <role>` frames several units"
                     % (len(units), PROMPT_WRITER))
        batch, a.unit = (tuple(units), None) if len(units) > 1 else ((), units[0] if units else None)
    top, why = lib.run_slot_reader(["rev-parse", "--show-toplevel"], ".", lib.CODE_BOUND_S, program="git")
    if why or not top.strip():
        print("handoff: git names no repository at the working directory: %s" % (why or "it printed nothing"), file=sys.stderr)
        return 2
    root = pathlib.Path(top.strip())
    if a.verb == "send":
        try:
            return write_intake_message(root, a.build, a.to, a.for_role, sent)
        except lib.RolesError as e:
            print("handoff — refused · %s" % e)
            return 1
    if a.verb == "check":
        ok, lines = check_handoff(root, a.file)
        sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("utf-8"))
        return 0 if ok else 1
    if a.verb == "check-return-file":
        try:
            lines, text = check_return_file(root, a.role, a.file)
            # TOOL-dBoundRoles-89 S3: an empty template names no field, so only a JSON return reads as an object
            obj = lib.extract_return_object(text, [])[0] if a.object and not lines else None
            shown = "\n".join(lines) if obj is None else json.dumps(obj, ensure_ascii=False)
            shown = (shown + "\n").encode("utf-8") if shown else b""
        except (lib.RolesError, UnicodeEncodeError) as e:
            print("\n".join("handoff: " + ln for ln in str(e).split("\n")), file=sys.stderr)
            return 2
        sys.stdout.buffer.write(shown)
        return 1 if lines else 0
    if a.verb == "return-schema":
        # TOOL-dFurnishedOrders-19 S7: one order's return schema, reading no conf, charter or role index
        try:
            print_return_schema(root, a.role, a.upstream, a.part)
        except lib.RolesError as e:
            print("handoff: return-schema: %s" % e, file=sys.stderr)
            return 1
        return 0
    if a.verb == "agent-return":
        # TOOL-dBoundRoles-43 S56: one agent's last text and type, for a caller binding a file to the agent
        try:
            print_agent_return(root, a.session, a.agent)
        except lib.RolesError as e:
            print("handoff: %s" % e, file=sys.stderr)
            return 1
        return 0
    if a.verb == "agents" and a.json:
        # TOOL-dWellOiledMachine-975 S4: the run's agents as objects, read before the conf, the charter and the
        # role index, none of which it needs
        try:
            return print_agent_objects(root, a.session, a.run)
        except lib.RolesError as e:
            print("handoff: %s" % e, file=sys.stderr)
            return 1
    if a.verb == "run-state":
        # TOOL-dWellOiledMachine-982 S4: a session's Workflow runs, reading no conf, charter or role index
        try:
            return print_run_state(root, a.session, a.start)
        except lib.RolesError as e:
            print("handoff: %s" % e, file=sys.stderr)
            return 1
    if a.verb == "owner-question":
        # TOOL-dBoundRoles-11 S5: the shell door of `resolve_owner_question`, printing `<answer> · <source>`, the
        # source `derive_attended`'s, and holding no rule of its own; a refusal, an unknown kind included, exits 2
        # naming it. No flag says whether the owner attends (TOOL-dFurnishedOrders-16 S3).
        # A build named with no `--since` has its run's start read here (TOOL-aLeanOrder-1).
        try:
            attended, source = lib.derive_attended(root, a.session, a.build, a.since or read_run_start(root, a.build, a.session))
            answer = lib.resolve_owner_question(a.kind, attended, root)
            sys.stdout.buffer.write(("%s · %s\n" % (answer, source)).encode("utf-8"))
        except lib.RolesError as e:
            print("handoff: owner-question: %s" % e, file=sys.stderr)
            return 2
        return 0
    if a.verb == "route-refusal":
        # TOOL-dBoundRoles-26 S4: the driver's door of `resolve_refusal_route`; a refusal of a reader it asks,
        # the arm's table or the owner-question reader, exits 2 naming it.
        try:
            return print_refusal_route(root, a.return_file, a.budget_spent)
        except lib.RolesError as e:
            print("handoff: route-refusal: %s" % e, file=sys.stderr)
            return 2
    conf = root / ".memory-tree.conf"
    memory_root = lib.read_conf_key(conf, "MEMORY_ROOT") if conf.is_file() else None
    try:
        if not memory_root:
            raise lib.RolesError("%s declares no MEMORY_ROOT, or is absent" % conf.as_posix())
        # the roster reads no charter: on a first install the playbook render writes it
        charter_path = None if a.verb in ("roster", "facts", "route-repair") else lib.resolve_charter_path(root)
    except lib.RolesError as e:
        print("handoff: %s" % e, file=sys.stderr)
        return 2
    if a.verb == "agents":
        from render_agents import INDEX_REL
        session, why = resolve_session_file(root, a.session)
        if session is None or not (root / INDEX_REL).is_file():
            print("handoff: %s" % (why or "%s is absent, so no line can name a role's write class or gate "
                                         "legs; render it with render_agents.py --write" % INDEX_REL),
                  file=sys.stderr)
            return 2
        try:
            print_agent_lines(root, memory_root, charter_path, session, a.handoff, a.run, a.write)
        except lib.RolesError as e:
            print("\n".join("handoff: " + ln for ln in str(e).split("\n")), file=sys.stderr)
            return 1
        return 0
    try:
        if a.verb == "roster":
            print_roster(memory_root)
            return 0
        if a.verb == "route-repair":
            print_repair_routes(root, memory_root, pathlib.Path(a.return_file), a.build, a.row, a.asks, a.id, a.filed)
            return 0
        if a.verb == "facts":
            notes = []
            if a.unit is not None:
                check_brief_row(root, a.build, a.unit, notes)
            for line in notes:
                print("handoff: note — %s" % line, file=sys.stderr)
            print_input_facts(root, memory_root, a.build, inputs)
            return 0
        if a.verb == "frame":
            # TOOL-aCountedHours-26 S2: the framing is read past a BOM, which a PowerShell pipe may lead it with
            print_framed_spawn(root, memory_root, charter_path, a.file,
                               sys.stdin.buffer.read().decode("utf-8-sig", errors="replace"))
            return 0
        roles = load_composition(root)[0]
        if a.role not in roles:
            raise lib.RolesError("no role '%s' in the catalogue; its slots are %s" % (a.role, ", ".join(roles)))
        if roles[a.role].get("origin", "gov") != "gov":   # TOOL-dBoundRoles-20: a repository row has no body
            raise lib.RolesError("role '%s' is a %s row of %s and carries no body, so no handoff renders for it"
                                 % (a.role, roles[a.role]["origin"], lib.OVERLAY_FILE))
        keys = roles[a.role]["keys"]
        read = {lib.parse_read_key(x)[0] for x in keys.get("reads", "").split(",") if x.strip()}
        # TOOL-dBoundRoles-4 S1: `--for` names the role whose work order fills `input:work-order`, so the inputs
        # and the rows file that role reads are admitted beside this role's own
        if a.for_role is not None:
            if WORK_ORDER_KEY not in read:
                ap.error("--for: %s is a key %s does not read" % (WORK_ORDER_KEY, a.role))
            if a.for_role not in roles:
                raise lib.RolesError("--for %s: no role '%s' in the catalogue; its slots are %s"
                                     % (a.for_role, a.for_role, ", ".join(roles)))
            read |= {lib.parse_read_key(x)[0] for x in roles[a.for_role]["keys"].get("reads", "").split(",")
                     if x.strip()}
        for name in inputs:
            if name not in ("prompt", CODE_INPUT) and "input:" + name not in read:
                ap.error("input:%s is a key %s does not read" % (name, a.role))
        if a.upstream and UPSTREAM_KEY not in read:
            ap.error("--upstream: %s is a key %s does not read" % (UPSTREAM_KEY, a.role))
        prompts = root / memory_root / "builds" / a.build / "prompts"
        out = a.out and pathlib.Path(os.path.normpath(root / a.out))
        if out and prompts not in out.parents:
            ap.error("--out %s is not under %s, the only folder the spawn guard admits a marker in"
                     % (a.out, prompts.relative_to(root).as_posix()))
        if a.stand_in:
            # TOOL-dBoundRoles-10 S4 - roles.no-spawn is read, and its refusal made, before the waiver check.
            refusal = check_no_spawn(root)
            if refusal:
                raise lib.RolesError(refusal)
            waivers, bad = lib.load_stand_in_waivers(root, memory_root, roles)
            if (a.build, a.role) not in waivers:
                raise lib.RolesError("\n".join([
                    "--stand-in: no valid row in %s/project/%s waives role %s in build %s, so this "
                    "stand-in is not the owner's; the owner adds the TAB-separated row "
                    "'<date> owner <who> %s %s <reason>'" % (memory_root, lib.STAND_IN_WAIVER, a.role,
                                                               a.build, a.role, a.build)] + bad))
        path, text, task_part = write_prompt_file(
            lambda notes: render_handoff(root, memory_root, charter_path, a.role, keys, a.build,
                                         a.unit, a.card, inputs, out, notes,
                                         lib.STAND_IN_TAIL if a.stand_in else "", a.upstream, item=a.item,
                                         allowance=a.allowance, for_role=a.for_role, framed_by=a.framed_by,
                                         memory_reads=a.read, batch=batch),
            None if a.stand_in else render_spawn_name(a.build, a.unit, keys["workflow"]),
            None if a.stdout else "w" if out else "x")
    except ReadRefused as e:
        print("\n".join("handoff: " + ln for ln in str(e).split("\n")), file=sys.stderr)
        return 2
    except lib.RolesError as e:
        print("\n".join("handoff: " + ln for ln in str(e).split("\n")), file=sys.stderr)
        return 1
    shown = (task_part if a.part == "task" else render_pointer_prompt(text) if a.part == "pointer"
             else text if a.stdout else path.relative_to(root).as_posix() + "\n")
    sys.stdout.buffer.write(shown.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
