<!-- gov:kit roles@1.47 -->
# roles — the role catalogue: one agent definition per role, the workflow table, and the checker

A governed session runs its LLM work through twelve declared WORKFLOWS — `orient`, `research`, `reuse`,
`handoff`, `spec-write`, `spec-review`, `build`, `closing-review`, `gate-bar`, `bookkeeping`, `plan`
and `design` —
each driven by an agent ROLE, a harness, a program or the main loop. A role is an agent-definition
file under `agents/`: a CONSTANT block its agent starts from, plus front matter saying which
workflow it serves, which inputs it reads, which path class it may write, which sections of the
governing doc it needs, when it is mandatory and where its output goes. The workflow table, `workflows.toml`, says which roles drive each workflow,
which harness stage spawns as which role, and what refuses a bypass. The library, `roles_lib.py`, is
the one reader of all of it and the one composition of a role with the overlay units selecting it
(`render_role`): every route that hands a role to an agent goes through it, so a role reaches an
agent the same way by every route.

## Editing a role

A project's own rules for a role are LEVEL-5 UNITS OF THE OVERLAY, `.governance/instructions.toml`,
selecting the role, never an edit of the base file under `agents/`. The base block is the kit's and is
overwritten on update; the overlay is yours and is kept. Write a unit through the overlay's door,
the playbook kit's `instructions_edit.py add --manifest overlay`: `type = "adopter-rule"`, `level = 5`,
`scope = ["role.<role>"]`, `budget = "block"`, its rules in `text`. `render_role` reads the overlay at
HEAD through the playbook kit (`roles_lib.read_role_units`) and places each unit selecting the role
after the base block, between `<!-- gov:repo -->` and `<!-- /gov:repo -->`; a role no unit selects
adds nothing. A unit's text carries no `#` or `##` heading and no render token but
`{{MEMORY_ROOT}}`, and selects a role a role file defines: R10 names each that does not by its tag.
Its size is printed on every check run. The house text files `house/<role>.md` the kit once seeded
are read by no render: the upgrade step `roles/house-overlays-to-instructions`, its program under
govkit's `steps/`, moves each into one `repo.house.<role>` unit, and the checker prints one note per
file still there (TOOL-dBoundRoles-19).
The `mandatory` and `output` keys ride the base file, as `writes` does, so an overlay cannot change
them, and so do `never` and `return` (TOOL-dBoundRoles-2). The keys a role file may carry, and which
each role must, are the rows of `role-schema.toml`, which `roles_lib.load_role_schema` reads; a
later key is one row there. Each row's `shape` is one of this closed table (TOOL-dBoundRoles-43 S7, S8):

| shape | a value is |
|---|---|
| `slot` | the role's slot, its file stem |
| `text` | free text on one line |
| `list` | comma-separated entries |
| `class` | one write class |
| `bool` | `true` or `false` |
| `entries` | `;`-separated `<limit> — <enforcer>` entries |
| `template` | the typed return template |
| `int` | a non-negative decimal integer |
| `tag` | a tag of the namespace the row's `ns` key names |
| `choice` | one value of the list the row's `values` key holds, or of the `roles_lib.py` constant it names |

- `never` holds the role's limits, `;`-separated, each `<limit> — <enforcer>`. The enforcer is a
  script whose first word names a `.js`, `.py` or `.sh` file in the tool root or one directory
  under it (`scratch-guard.js role arm`), a gate leg (`leg: memory hygiene`), or a stated absence
  (`unenforced — <why>`). R13 grades every entry and the summary counts the `unenforced` ones. A
  body line carrying `never`, `do not`, `don't` or `must not` is an R5 defect: the limit moves to
  `never`, and the body keeps the job.
- `return` is the typed return template, `<field>:<type>[?]` entries comma-separated, a type one of
  `text`, `sha`, `path`, `list`, `int` or a closed set of values `a|b`, a bare word being a set of
  one; a `?` marks a field optional. Every template holds a required `outcome` whose type is a
  closed set. The body says what each field means.
  Every role's template closes with the shared fields: each `[return.<name>]` table of `role-schema.toml`
  declaring no `outcome` is a table of `fields`, composed after the role's own by
  `roles_lib.load_return_template`, so a role naming one itself is an R2 defect (TOOL-dFurnishedOrders-19).
  One ships, `establishes:list`: what the return establishes for the work after it, one
  `<row id> · <kind> · <text>` per member, the id a tag segment unique in the return and the kind one of
  `roles_lib.ESTABLISH_KINDS`. An empty list says it establishes nothing; an absent one is a defect.
  Beside its own template every role's return carries each ARM of `role-schema.toml`: one
  `[return.<arm>]` table declaring an `outcome`, composed by `roles_lib.derive_return_arms` in file
  order and rendered under `## Return` as `Or <lead>, returning outcome: <outcome>; <fields>.`
  (TOOL-dFurnishedOrders-15). A table holds `lead`, `outcome` and `fields`, and a closed set for a
  field under `<field>s`; a new arm is one table and no code. Three ship: `refused`, the refusal;
  `contradicted`, a handed fact found false, under "The repaired fact"; and `probe`, `outcome: probe`, by which any role
  asks for a test, naming its `subject`, its `question` and its `kind`,
  `verification`, `reproduction` or `experiment`. The driver opens a `probe` return with the loop kit's
  `probe.py trigger --cause raised`, which the policy key `probe.raise` may refuse, and pins it with its
  question and kind. R2 refuses a role whose own `outcome` set holds an arm's outcome, so a role file of
  your own that spells `probe` there drops it on update.
- `layer` is the `layer.<seg>` tag of the playbook kit's `layers.toml` row the role belongs to, and
  `acts-as` is `item`, a role that acts in a loop item, or `cycle`, one that serves the cycle and acts
  in none (TOOL-dBoundRoles-1). R2 joins `layer` to a row of that register where it resolves, and
  prints a note where it does not; the summary counts the roles per layer and per `acts-as`. Every
  role carries both, so a role file of your own that lacks them is an R2 defect on update, and the
  role factory, `core.py new role`, writes them from its `--layer` and `--acts-as` flags. The twelve
  core roles sit at `layer.roles`. The expansion roles, the
  deployer and the maintainer, have no file here: the playbook kit's layer rows register them, and
  the loop kit refuses a core item naming one.
- `shapes` is the workflow kinds the role runs in, comma-separated, each one of the five under "The
  workflow shapes" (TOOL-dBoundRoles-16), required on every agent role and graded by R2. R9 refuses a
  stage row whose kind the role does not declare, one line per role and kind naming every such
  stage. A role file of your own that lacks it is an R2 defect on update; `core.py new role` writes
  the kind of its `--workflow` entry, and refuses, writing nothing, where that entry carries none.
  The role index, `.claude/roles.json`, lists each role's `shapes`.
- `verifies` is the input classes the role re-checks, comma-separated, each one of `subject` (the pinned
  artifact a reviewer reads), `claim` (a finding a skeptic judges, or a claimed probe verdict a tester
  judges) and `verdict` (a red a tester judges),
  or `none` alone (TOOL-dFurnishedOrders-5). A role with a class is a verifier; every other role acts on
  what it is handed. It is required on every role and graded by R2, which refuses a class outside the set,
  `none` beside a class and a class named twice. A role file of your own that lacks it is an R2 defect on
  update; `core.py new role` writes `none`. The role index lists it, an empty list for `none`.
- `subject-reads` names the slots a verifier re-checks: the `input:` slots its subject arrives in, comma-separated,
  each one its `reads` lists, or `none` (TOOL-dFurnishedOrders-22). With `input:code`, which every verifier may read
  again and which this key never lists, they are the only reads the answered-calls hook
  never refuses it, so a slot holding its criterion stays off the list: the tester's `input:spec` is one. Write an
  entry as `input:diff`, the spelling of a work order's heading, never `field.input.diff`. R3 refuses an entry that
  is no such key, that `reads` lacks or that is named twice, `none` on a verifier, and a slot on a role that
  verifies nothing. An entry may be a group, two or more slots joined by `|` (TOOL-dFurnishedOrders-32): it names
  one subject, the first slot the work order hands, and R3 holds each member to the same rules and refuses a group
  of one. The reviewer's `input:diff|input:spec` is one: a diff review's subject is its diff and the spec beside it
  the criterion, while a spec review, handed no diff, has its spec as subject. It is required on every role, so a role file of your own that lacks it is an R2 defect on
  update; `core.py new role` writes `none`. The role index lists it under the same name, an empty list for `none`.
- `effort` is the role's declared reasoning effort, one of the five levels under "The effort
  policy" at or above the floor `medium`, required on every agent role and graded by R2
  (TOOL-dBoundRoles-21, TOOL-dBoundRoles-23). It is the last step
  of the effort order, read only where no policy key is set and no house file is present, so a role
  file of your own that lacks it is an R2 defect on update; `core.py new role` writes `medium`. No
  role file may be named `default`: that slot is reserved, since `roles.effort.default` is the
  blanket key and `roles.effort.<role>` would read a role of that name as it.
- `gates` is the gate legs the role may run, comma-separated, a trailing `?` marking one optional, as
  a `[gates]` row of the house file spells them. Where a role carries it, its house row is not read.
  gov's two grants live here, on `gov-spec-writer` and `gov-builder`. A leg name holding a comma
  cannot be granted through the field; it stays a `[gates]` row.

A rendered role closes with `## Never`, `## Ceiling` (its tools, its write class and the gate legs
its grant gives it, its `gates` field else its house `[gates]` row), `## Return` and `## Trust`, by every
route that renders a role. `## Trust` (TOOL-dFurnishedOrders-5) states what the role acts on as given, when
a claim counts as verified, and what its `verifies` names. Two policy keys word it, each read once per
render. `roles.trust` is `keyed`, the default, under which every keyed fact is acted on as given, or
`witnessed-only`, under which an upstream role's claimed fact is re-checked first. `roles.verifier-context`
is `cold`, the default, or `warm`, and adds one line to a verifier's block alone, saying whether its packet
may hold the author's reasoning. With no policy kit the two defaults render and one note names the kit. After
setting either key, commit it and run `render_agents.py --write`. A role's `budget` prices the block as the
defaults render it, and the `witnessed-only` line is longer, so under that value a role with little headroom
can pass its `budget`: raise it with an `amends`.

**The items a role acts in** (TOOL-dFurnishedOrders-9). After the role's own sections `render_static_block` puts an
`## Items` block: one `- <item tag>` line per loop item the role acts in, with the item's inputs and its return
beneath. The row is the role's own out of the loop kit's `loop_items.py matrix --json`, run once per process by
`roles_lib.read_item_matrix`, and no other role's items reach the file. A role acting in no item renders no block. With
no loop kit no file renders one, and stderr holds one `roles: note — items unresolved: no loop kit` line; a loop kit
whose verb does not answer refuses the render, and is one R5 defect of the checker. An edit to an item's actor,
inputs or return, or to a role's `reads` or `return`, stales the agent files, which `render_agents.py --check` names.
The other direction, that every role acting as `item` acts somewhere, is R8's `check_role_acts`.

A base block POINTS at the document that owns a rule — the spec format, the build method, the
review protocol, all under `{{MEMORY_ROOT}}` — and never restates it. Stage protocol (return
schemas, driver verbs, commit trailers, the severity rubric, the probe rules) stays in the harness
that parses the return, because the harness owns its return contract.

`gov-tester` plays four acts, one per loop item (TOOL-dFurnishedOrders-15): it attributes a red,
`test.attribute`, returning `code-miss` or `spec-wrong`; answers the Test step's question, `test.reason`,
returning `answered`; designs a pinned probe, `probe.design`, returning `designed` with its method and the
outcome that would make it lose, written before anything runs; and judges a probe verdict held as claimed,
`probe.judge-claimed`, returning `judged`. It holds `Write` and `Edit` for an experiment's files under the
scratch path its task names, and its `writes` is `none`, so the hooks kit's role arm refuses it every path in the
repository. A visual check runs only where the harness grants a browser tool; no harness declares one yet, so the
tester designs such a check as unrunnable.

## Where the enforcement points live

Each workflow's `enforced-by` names, by description, what refuses a bypass once the catalogue is
wired: the kickoff kit's card writer for `orient`; the hooks kit's write gate, keyed on a role's
`writes`, for `spec-write` and `build`, beside the routed-commits leg for `build`; this kit's
spawn guard for `research`, `spec-review` and `closing-review`; the pre-push hook for `gate-bar`;
the memory-tree hygiene leg for `bookkeeping`. `handoff` and `reuse` read `none` with the reason.
The checker grades that each entry names something, not that the thing exists.

### The spawn guard

`spawn-guard.js` is this kit's `PreToolUse` hook on `Workflow|Agent`, wired by `settings-merge.py`, whose
default fragment is `spawn-guard.fragment.json` beside it (TOOL-dBoundRoles-25). It holds every rule the
hooks kit's agent limit hook ran until that hook retired, in this order: every `--only=` argument refused;
rule 6, the rendered handoff on an `Agent` call and harness admission on a `Workflow` call; rule 8, the
effort level; rule 7, the settings in force against the landed agent limit; rule 9, the item in flight
(`actions.free`); then the spec-audit opt-in pack's presence. Each refusal opens `BLOCKED by spawn-guard:`. A declared harness is admitted only where its
working-tree blob, through the repository's clean filters, is its blob at the landed revision the policy
kit's `readLandedRevision` names: an edited harness, committed or not, waits until it lands, so the merge
bar has read it before it runs. Every declared harness it nests through its own `workflow()` call, and every
one those nest, is held the same way, whatever the call's `args` (TOOL-dBoundRoles-88); the refusal names the
callee and the harness that runs it, and a nested call naming no quoted declared harness refuses. A swap to
the landed bytes covers every nested harness for the whole call, since a nested one is loaded when the script
reaches it. The scan reads text: it does not see a nested call not spelled `workflow(`, one on a line opening
`//` that a template literal or a block comment spans, a second `scriptPath` key or a spread in the same
literal, or a nested file edited after admission. The pack reads the role index, card, fence, marker
and args readers from the hooks kit's `scratch-guard.js` exports, found through its own `resolveKitDir` port; where that file does not
resolve it refuses every call, as it does where the policy kit cannot name the landed revision. Its suite,
`spawn-guard.test.sh`, is withheld from adopters and runs as the leg `spawn-guard self-test`. An adopter's
wiring moves from the retired hook to the pack through the hooks kit's upgrade step
`agent-cap/spawn-guard-to-roles-pack-2`, which wires the pack before it unwires the old command.

### The answered-call hook

`answered-calls.js` is this kit's `PreToolUse` hook on `Read|Grep|Bash`, wired from `answered-calls.fragment.json`
beside it by `settings-merge.py --fragment` (TOOL-dFurnishedOrders-6). It judges a role agent's call against the work
order its transcript opens with, and only one carrying a single `gov:handoff` marker; the main loop, an agent type the
role index does not name and an agent a harness prompted without a rendered work order are never judged. Three calls are
answered: a read whose every line sits inside a handed `blob:` range at the blob the file holds now; a `Read` of a whole
method document while the task's `### Method slices` block holds one of its slices in full; and one of four read-only git
commands, `rev-parse`, `branch --show-current`, `merge-base` and `ls-files`, whose handed `cmd:` value still holds when
the hook runs it again. A read of a range handed under a `### <slot>` heading the role's `subject-reads` lists is a
verifier's own subject and runs, unrecorded; a role index entry with no such list exempts no slot by that
key (TOOL-dFurnishedOrders-23). Of a group entry only the first slot with a heading in the work order is the subject, and a
read under another member's heading is judged as any other (TOOL-dFurnishedOrders-32). A range handed under
`### input:code` is a subject of every role whose `verifies` names a class, with nothing to declare; a role that verifies
nothing is refused it (TOOL-dFurnishedOrders-73). That slot is the only one an order keys by lines today: no renderer
keys a `subject-reads` slot so, and that half of the exemption waits for one that does, as the method slice and the git
command wait for theirs.

The policy key `roles.answered-calls` decides an answered call, as the landed revision sets it: `refuse`, the default,
refuses it naming the block and the key; `warn` runs it with one stderr line, which the runtime kit's dispatcher does not
show; `record` runs it and says nothing. Each decision is one JSON line in
`<git common dir>/gov/answered-calls/<session_id>.jsonl`, and `roles_lib.read_answered_calls(root, session_id)` reads
them back as records and a count of malformed lines, or None where the session has no file. A failure of the hook itself
is a `hook-failed` line there, a policy read past its 5 seconds on a busy machine included: the call runs below
Claude Code 2.1.295 and where the version is not readable. From that version the hook exits 1, so
`runtime.hook-failure` decides where a policy source sets it, and the fragment's own `failure`, `open`, where none does.
An install with no hooks kit is no failure: nothing is judged, one stderr line names the kit and the call runs, while a
`scratch-guard.js` that is there and does not load is one (TOOL-dFurnishedOrders-29).

A method slice reaches the hook only through the work order: one rendered into an agent file is not read, since the file
on disk does not prove what the running agent was started with. The file's header lists the reads it does not see. Its
suite, `answered-calls.test.sh`, is withheld from adopters and runs as the leg `answered-calls self-test`.

## The handoff renderer

`python handoff.py render --role <name> --build <slug> [--unit <id>] [--card <path>]
[--input <key>=<value>]... [--upstream <rows file>] [--out <path> | --stdout | --stand-in] [--part full|task|pointer]`
turns a role and one task
into the prompt its agent is handed (TOOL-aOrientedCast-2). The file holds the role as `render_role`
renders it under `## Role`, then `## Task`: one block per key of the role's `reads`, in declared
order. The charter's blocks ride once, in the role's agent file (described under "The agent types"),
never in the prompt, and a stand-in, the main loop, holds the whole charter already
(PLAY-dOrderedCharter-5 S3); the render still grades the role's `rules` tags, and their library notes
print on stderr as `handoff: note — `. **The single carry** (TOOL-dBoundRoles-15): the policy key
`instructions.task-charter` selects whether a task carries the charter blocks, read once per render
through `read_policy_setting` and checked by `check_single_carry` before any file is written. The
harness kind is `static` where a file the backend loads carries the charter at spawn: the agent file
for a spawned type, and the charter file for a `--stand-in` or an `agent: false` render, which the
main loop does. `inline` is a backend that loads neither file, and only an `inline` task carries the
blocks; no route of today's one adapter derives it. So `when-not-static`, the default, puts no charter
in any task, and `always` refuses with exit 1, naming the key, the role and the file carrying its
charter, since the charter would reach the agent twice. With no policy kit the render prints one
`instructions.task-charter unread` note and takes `when-not-static`. The section order is the work-order
template's, `templates/work-order.template.md`, which holds the two headings and the slots `role`,
`practices`, `opening` and `reads`, each `<!-- slot: <name> -->` on its own line. Where the playbook
kit's document registry reads, each block sits in the envelope of its level, opened under its section's
heading (PLAY-dOrderedCharter-5 S2): the `## Role` body in the agent file's registry row, level 5; first
under `## Task`, the `practices` block at level 0, its doc `<charter>#practices-at-<step>` and its
direction the charter row's; then the rest of the task at level 6, its doc the prompt file's path. The
level-0 block sits inside `## Task` because the spawn guard hands a native agent only the marker and
that section. With no playbook kit the prompt renders unranked and one `envelope — unarmed` note
prints; a registry that does not read refuses, naming it. The
`practices` slot is a `### Practices at <step>` block, one `- [<name>] <reach>` line per active practice
whose catalogue row reaches the reach word of the role's workflow, which the playbook kit's load-set check
prints in the run it already makes; a word of `none`, no playbook kit, no loop kit or a workflow with no
row there leaves it empty (PLAY-dOrderedCharter-21). The reach word is the loop definition's, the loop
kit's `loop.toml`: the workflow row's `reach` there, else the last segment of its `step`, else `none`
(TOOL-dDeclaredLoop-1). A `task:` key is read from the session card's `## task`
field by the kickoff checker's field grammar, a `card:` key from that card's section, a `brief:` key
from the build's brief record, `brief:prompt` from its `## The prompt` section and every other one
from its `### <sub-head>` under `## The brief`, an `input:` key from `--input`, and the `upstream:`
family's one key, `upstream:rows`, from the rows file `--upstream` names, the loop kit's `upstream.py
rows` output, followed by `UPSTREAM_CONTRACT`, the line each row id is answered by in the return's
`## Upstream` section (TOOL-dDeclaredLoop-29). The catalogue checker's R3 admits that key only as
`upstream:rows?`, since only an item naming upstream items is handed rows; `--upstream` for a role not
reading it is refused, an empty rows file supplies nothing, and a line of it that is no
`<upstream item>#<row id> · <kind> · <text>` row refuses naming it (TOOL-dFurnishedOrders-19). `gov-builder` reads
the key; another role is handed rows once its `reads` names it. A required key
that resolves to nothing, an empty value or a placeholder refuses by name and writes nothing; an
optional one is named on the task block's `Not supplied` line. A key may be spelled as its tag,
`field.task.title` for `task:title`, which `roles_lib.parse_read_key` folds to the native key before R3,
the render or its `--input` check reads it, so the block keeps its native heading (TOOL-dBoundRoles-14).

The card is `--card`, else the file the kickoff checker's `--card --path` prints for
`CLAUDE_CODE_SESSION_ID`, so the card's location stays that checker's rule. The brief record is
`--input prompt=`, else the one file under the build's `prompts/` folder carrying both a
`## The prompt` and a `## The brief` line; two such files refuse.

**Inputs handed as content** (TOOL-dBoundRoles-13). Every `reads` value is handed as its content, never
as a path the role must open: `--input spec=` and `--input prompt=` hand the file's text, CRLF folded,
as `input:code` already did. Each block opens with one fact line, `<!-- gov:fact key=<key>
class=<class> -->`, `roles_lib.FACT_RE`'s grammar, then the content. The key is
`roles_lib.derive_fact_key`'s, the one deriver: `record:<path>@<sha12>` for `input:spec`,
`input:prompt`, a `brief:` value and the `upstream:rows` file, its contract after the rows unkeyed;
`record:card/<session id>` for a `task:` or `card:` value, a `--card` inside the repository keyed by its
own path and one outside by `card/<stem>`; `blob:<path>@<blob12>:1-<n>` for `input:code`, the tree's own
bytes cut whole; and `cmd:<argv12>:<out12>` for a typed `question` or `diff`, over the fixed argv
`--input`, NUL, `<name>`. `blob12` and `sha12` are the first 12 hex digits of the git blob id of the
source's bytes with CRLF folded, so one fact keys one way on every checkout. The class is
`roles_lib.derive_fact_class(key, root)`'s, read off the key and its source, so no agent types one:
`decided` for `.governance/policy.toml`, `<MEMORY_ROOT>/DECISIONS.md` and a record whose status header
tail carries `ratified <date>`; `claimed` for any other `record:` key and a typed argument; `witnessed`
for any other `blob:` or `cmd:` key. A `claimed` `record:` fact whose file is older than a source it
cites carries ` stale=<source path>@<blob12>` after the class, or `@absent` where HEAD holds no such
source (TOOL-dFurnishedOrders-1): the codebase-map kit's `map_diff.py --stale-records` answers it, asked
once per render. The mark is evidence for the reader and refuses nothing; the key and the class are
unchanged by it. With no codebase-map kit, or a run that fails, each such fact carries ` stale=unchecked` and one
`recall unchecked: <why>` note says why, and so does a record the verb could not measure
(TOOL-dFurnishedOrders-29); a card's fact is never checked and carries no mark.
The hooks kit's spawn guard re-derives each `blob:` and `record:`
key at the spawn and refuses one whose source moved; a handoff rendered before this carries no fact
line and is admitted as before. `python handoff.py facts --build <slug> [--unit <id>] --input
<key>=<value>...` prints the same cut, one line of JSON, the list `[{name, key, class, text}]` in the
order the inputs were given, each `text` inside its handed fence, refusing as `render` refuses: the unit harness's caller cuts
`--input prompt=<briefPath> --input spec=<specPath>` immediately before each call and passes it as
`facts`, which that harness requires wherever `roles.builder` travels. It reads no charter. A path
holding whitespace refuses, since `FACT_RE` could not read its key back. What it does not check: that
a fact is true, only where it was cut from; a `cmd:` key is never re-run.

**A builder's work order waits for the unit's committed brief row** (TOOL-aPunctualBrief-2). Before it reads an
input, a render for a role that writes `product` asks the unattended kit's `brief_row.py at <slug> <unit> --tree HEAD`,
and so does `facts` with a `--unit`; `frame` and a `--for` render, one unit or a batch, ask through the order they
render. Where the run record at HEAD holds no usable brief row, the call exits 1, writes nothing and names the two
commands that repair it: `unattended.sh --brief <slug> --unit <unit> --path <the brief>`, then a records commit of
`RUN.md` and the brief ending `Pass: none`. HEAD and not the index, since a row that is only staged lands beside the
pass it should precede. A build with no live run owes no row. With no unattended kit, or a reader that did not answer, the
order is cut beside one `no brief row was asked for: <why>` note. A `--for` render drops that note, as it does every note of
its destination's, and `frame` prints it. What it does not check: a prompt typed by hand, which the spawn guard refuses, and
a unit the main session builds itself, whose commit the unattended kit's `commit-msg` check grades.

**The handed range and what it answers** (TOOL-dFurnishedOrders-14). A file's text is handed under the key
`blob:<path>@<blob12>:<lo>-<hi>`, its lines 1-based and inclusive, CRLF folded; a whole file is `1-<n>`. The hook's
`readHandedRanges` in `answered-calls.js` reads those keys back off a rendered work order, and
`roles_lib.check_answered_range` says whether a read is answered by one: the same path, the same blob and the
whole read inside its lines, so a partial overlap and a moved file are not. `answered-calls.js` holds the
JavaScript copy of that matcher, and `deriveCallRead`, the range a `Read`, a `Grep` in content mode over one file or a
one-command `Bash` reader makes, the last from the hooks kit's `SHELL_READERS`. The same file is the hook that
judges a call by them, described under "The answered-call hook".

**The handoff by reference** (TOOL-dFreeFlow-4). The policy key `roles.handoff-inputs` chooses what the
two verbs hand for a path input and the card, read once per `render` and once per `facts` by
`handoff.read_handoff_mode` with its catalogue default; no policy kit reads `reference`, and any other
value refuses naming the key. Under `reference`, the default, `input:spec` and `input:prompt` keep the
`record:` fact line above and hand, inside the fence, one line in place of the file: `Handed by reference,
not copied: read <path> whole before you act on it; the fact key above names the blob it was cut at.`
`derive_input_facts` makes that cut, so `facts` prints the same fenced line and the unit harness hands it
unedited. The card is neither copied nor pinned: no key is cut from it and the task carries no `## Card`
block, so appending to the card no longer refuses a rendered handoff. `card:route` is the derived line
`build <slug> · unit <unit> · spec <path>`, `-` for a missing unit or spec, card or no card; any other
`card:` or `task:` value the card holds is one line naming the section or field and the card's path. Both
are authored text with no fact line, and the card is resolved only where such a pointer needs its path,
so the builder's render runs no kickoff checker. A `brief:` value, `input:code`, `upstream:rows` and
`input:work-order` are content under both values. Under `content` the render is the one before the key,
byte for byte: set `roles.handoff-inputs = "content"` in `.governance/policy.toml` to keep it. What
`reference` does not check: that the role reads the file the line names, that the file is unchanged
between the spawn and that read (on the harness route no spawn guard re-cuts it, as before), and that a
pointer's card still holds its section when the role reads it. The session card still reaches every
spawned agent through the hooks kit's SubagentStart context, its path and its `## route` lines.

**The builder's divergence rule** (TOOL-dFreeFlow-2). `gov-builder`'s text states what it does where its
spec and the code disagree under each value of the policy key `build.divergence`, which its task names:
under `proceed-recorded`, the default, it builds what the spec's goal and acceptance criteria require,
writes each mismatch as one entry of `deviations` in its pass file, from which `close_pass.py` writes one deviation
record each into the pass commit, and returns each record's path in its optional `deviations` return field; under `hand-back` it returns without a commit, as before the key.
A spec whose goal and criteria cannot hold together is returned under both. The unit harness carries
the value as `divergence` and shape-checks `deviations`; the workflows kit's README states that half.
Its `budget` is the bytes its static block measures with that text. A role body gov ships may also carry
`{{KIT_DIR}}`, rendered as this kit's repo-relative folder, so a role holds a command line it can run; an overlay unit may
not (TOOL-aStraightErrand-1). The render route hands the value too
(TOOL-dFreeFlow-13): `handoff.py render` writes a `### build.divergence` block, a blank line and the value
`roles_lib.read_policy_setting` answers with its catalogue default, for each key of
`roles_lib.HANDED_POLICY_KEYS` whose backticked spelling the role's text holds. The block is authored, with
no fact line, so a policy edit after the render refuses nothing at the spawn; with no policy kit no block is
written and the role falls back to its stated default. The catalogue checker grades the tuple as R17, and finds
a cited key with the function the render uses, `roles_lib.scan_cited_keys` (TOOL-dGradedGrowth-2). The render
reads the role's whole text, so a key of the tuple that only an overlay unit cites is handed too; a key outside
the tuple that an overlay unit cites is not, and the checker prints a note naming the unit.

**Handed content is fenced** (TOOL-dBoundRoles-38). Each handed block is its `### <key>` heading, a
blank line, its fact line, a blank line, and the content inside a backtick fence that
`roles_lib.render_handed_fence` writes: an opening and a closing line of backticks and nothing else, one
backtick longer than the longest backtick run anywhere in the content and at least three, so no line of
the content can close it, the content's bytes unchanged inside. The fact line sits outside its fence. A
fact line or a `gov:handoff` marker line inside a fence is content, never a fact or a marker: every reader
of either walks `roles_lib.read_unfenced_lines`, the one fence walker (a fence opens on at most three
spaces of indent and three or more backticks or tildes, and closes only on a run of the same character at
least as long with nothing after it but whitespace), as `extract_prompt_marker` and the playbook kit's
`read_handoff_edges` do, and this kit's spawn guard walks its copy, `readUnfencedLines`. So a spec
that quotes a fact line, a heading-then-fact pair or a marker is handed whole and read as text. Because
handed content is fenced, a reader of a file's own marker takes the first marker line outside every fence,
`roles_lib.extract_unfenced_marker`, which `check_handoff`, the `agents` verb, R15 and R16 all call, and a
text the walk ends inside a fence has no marker at all, there or in `extract_prompt_marker`
(TOOL-dBoundRoles-50). Both walkers keep CommonMark's info-string rule: a backtick run whose line holds a
backtick after it is an inline span and opens no fence. The
practices block, the `## Card` block and the work-order blocks other than `### inputs`' sub-blocks are no
handed value and are not fenced. The section is checked block by block (TOOL-dBoundRoles-48): every block
opens outside a fence, and a handed block's heading and fact line lie outside every fence and its content
inside its own, checked at render and at spawn. `roles_lib.check_block_fences` walks the composed section once
and reads each block's extents from the parts the render placed, never from the section's own headings or
fences, so a framing or other authored block that flips the fence state across a handed one refuses even when
the walk ends balanced; a refusal names the block and the line of the `## Task` section, and no file is
written. A walk that ends inside a fence refuses too, naming the block the fence opened in. The hooks kit's
spawn guard holds the file to the same rule. A handoff rendered before this unit
carries unfenced content, whose lines are read as before; a re-render fences it. But a typed input is authored
(TOOL-dBoundRoles-45): `input:question` and `input:diff`, `handoff.py`'s `TYPED_INPUTS`, are written unfenced, a
render is refused naming `input:<name>` and the line when a line of the value would read as a heading, a fact line, a
marker line or a `Framed by:` line, or when a fence it opens never closes (`roles_lib.check_authored_lines`), and
the anchor check grades the value whole.

**Anchors resolve to handed facts** (TOOL-dBoundRoles-24). A task points at a handed fact by its key, in
backticks, never by retyping it: that span is an anchor. `roles_lib.ANCHOR_RE` reads a backticked span whose text
opens with `blob:`, `record:` or `cmd:`, and a well-formed anchor is the whole key of its form, the forms
`derive_fact_key` writes: `blob:<path>@<12 hex>:<lo>-<hi>` with `lo <= hi`, both positive, `record:<id>@<12 hex>` or
`cmd:<12 hex>:<12 hex>`; a span the prefix opens with any other shape is malformed, never skipped.
`roles_lib.check_anchors(text, handed)` returns one line per anchor span that is malformed,
``anchor `<span>` — malformed: <form expected>``, or names no key in `handed`, ``anchor `<span>` — resolves to no
fact this work order hands``, each span once in first-seen order, and writes nothing. `render_handoff` calls it over
the graded text, after the fence check and before the marker is hashed, `handed` the keys of the facts that work
order hands, so a planted anchor to nothing refuses the render with exit 1, naming every such anchor, and no file is
written; the key refusals raise first, before the section is assembled. The graded text is the composed
`## Task` section with the content of every handed block left out, cut by `roles_lib.render_graded_section` over the
one extents record `handoff.derive_block_extents` builds and `check_block_fences` reads too (TOOL-dBoundRoles-41,
TOOL-dBoundRoles-58): the authored text is graded, the opening, every `### framing:` block, the upstream rows
block, the item's
blocks around their inputs, and the value of every typed `--input`, so a grammar span quoted in a typed value such as
`--input diff=` is graded and refuses, since that value is authored for the order; its remedy is to hand the file as
`input:spec` or to fence the quotation. The handed content is left out of the graded text, each handed block keeping
its `### <key>` heading and its fact line: the content of a path input (`spec`, `prompt`, `code`), of a card `task:`
or `card:` value, of a `brief:` section, of every excerpt an item's `### inputs` block holds, of `input:work-order`,
and the practices and card blocks that lead the task, each kept as its first line alone. A handed spec quoting the key
grammar in its prose therefore renders, whether or not its fence parses. The marker still hashes the whole section.
A handed block's own fact line is no backticked span, so a correct order refuses nothing. WHAT THIS DOES NOT SEE: a
reference without the key shape, such as "see the spec's §4", which is prose; whether the fact behind a resolving
anchor says what the task claims of it; an anchor written inside handed content, which is not the order's to author;
the `## Role` section, the role's static text; a span inside a fenced block, read by `read_unfenced_lines`, so an
example key belongs in a fence, and so the upstream rows, inside their fence, are not graded either; and a span whose
closing backtick is not on its line.

The file is written under the build's `prompts/` folder as
`<date>-prompt-<id>-<n>-<role without gov->.md`, `<n>` one above the highest that date and id use there. The file is
created only where none stands: when another render took the name first, `render` and `frame` render again under the
next number, so two started together leave two files (TOOL-aSharpLatch-2, `handoff.write_prompt_file`). A path given
with `--out` is overwritten. The file's `gov:handoff` marker line carries a hash of
each section: `<!-- gov:handoff role=<slot> build=<slug> unit=<id|-> item=<item.step.name|-> path=<rel>
role-sha=<12hex> task-sha=<12hex> -->`. `item=` names the item the work order was cut for, the
`--item <tag>` flag's value or `-` without it; a tag outside `item.<step>.<name>` refuses with exit 1
and writes nothing, and only the shape is checked (TOOL-dBoundRoles-17). A marker written before
`item=` still parses, every reader taking its fields by group name. A research return names the work
order it answers on a `**Answers:** <work order path> task-sha=<12hex>` line beside its `**Serves:**`
line, the value `roles_lib.derive_answers_value` writes, and the catalogue checker grades both as R16.
THE WORK ORDER PER ITEM (TOOL-dBoundRoles-3): with `--item <tag>` the render reads the item's declaration
from the loop kit, running its `loop_lib.py declaration --item <tag> --json --root <the repository>` in a
subprocess under a bound, the kit found by `resolve_kit_dir("loop", "loop_lib.py", ...)`, so the row it reads is
the repository's composed one, its overlay's items, patches and roles included (TOOL-dBoundRoles-91). It refuses
with exit 1, writing nothing, a tag no composed row declares, a composition that refuses, an item whose actor names
another slot than `--role`'s, `role:adopter.<name>` naming the slot `<name>`, and no loop kit. The
task then closes, after the `reads` blocks, with the five blocks of `roles_lib.WORK_ORDER_BLOCKS` and the two of
`roles_lib.WORK_ORDER_LAUNCH_BLOCKS`: `### item`
(the tag, its step and its outcome set), `### inputs` (each of the item's inputs handed as content, one
sub-block each on a level-3 `### <field tag>` heading with its fact line two lines below, an optional one
the render cannot resolve named on the `Not supplied` line, and an input the role's `reads` blocks already
handed left out, each named in the item's order on the one ``Handed above: `<key>`.`` line the block then
opens with, TOOL-dFreeFlow-4), `### allowance`, `### script` and `### allow` (the item's `script` and `allow`,
the harness script its act calls and the shell commands that act may run, one `- <entry>` line each, `none`
where the item declares none; they show the two values, and the runtime kit's named call, never this text, is
what enforces them, TOOL-dWellOiledMachine-1001), `### return` (the item's
resolved `returns`) and `### witness` (its witness class and `by`). They sit inside `## Task`, so the
marker's `task-sha` covers them. THE ALLOWANCE RULE: `roles_lib.derive_allowance` turns the item's write
class into repo-relative path prefixes, read from `WRITE_FOLDERS` with `{{MEMORY_ROOT}}` and `<slug>`
filled: `none` renders `none`, `spec` and `review` the build's `spec/` and `reviews/` folders, `records`
the memory root, and `product` each path a repeated `--allowance <path>` grants, each under a
`ROUTED_PATHS` entry of the conf (an entry ending `/` covers the paths under it, any other names one
file). A `product` item granted none, a granted path under no entry, absolute or climbing through `..`,
a path granted to any other class and `--allowance` without `--item` each refuse. Pass the unit's
`--dispatch --writes` set: a caller granting a whole `ROUTED_PATHS` entry is admitted, and nothing here
can tell. THE BINDING: this kit's spawn guard admits a work order whose marker's `item=` is a tag only
in a session whose orientation card routes the marker's `unit=`, the stand-in binding record until
dWellOiledMachine's. `python handoff.py check <file>` refuses a work order with `item=` set that lacks
any of the five blocks of `WORK_ORDER_BLOCKS`, naming it; one lacking `### script` or `### allow`, as every work
order rendered before them does, passes. The record kind is `roles_lib.WORK_ORDER_KIND`: its folder, its name
grammar, its door, its parts and its readers, `check_handoff`, rule 6 and R16.
THE PROMPT WRITER'S CYCLE (TOOL-dBoundRoles-4, TOOL-aCountedHours-26): render the prompt writer with `--for`,
spawn it, and spawn the destination with the two lines and the description it returns. A written `--for` render's
last material block is `### destination`, a block of its own: the destination's arguments as one JSON object, and the
`frame` call over the order's own path. `handoff.derive_destination_args` records them under the keys of
`handoff.DESTINATION_KEYS`: `role`, then `input`, a map of `prompt`, `code` and every other `--input` the destination
reads, so `question` is kept for a destination that reads `input:question` and dropped for any other; `item`;
`allowance`, only beside an `item`; `card`; `upstream`, only where the destination reads `upstream:rows`; and `read`.
Each is present only where given.
`python handoff.py frame <own handoff>` reads the framing on standard input as one JSON object, grades the file by
`check_handoff`, reads the arguments, grades the framing with `handoff.check_framing_return`, the one rule
`--framed-by` applies too, renders the destination and prints its two pointer lines, the description on stderr
(`handoff.print_framed_spawn`). It exits 1 on a refusal with nothing written, and 2 on a refused `--read`. The
session hook's `checkFrameCaller` holds it to the prompt writer (the hooks kit's README). Its return carries `spawn`
and `description`; one carrying `job` and `nostop` instead is the fallback, taken up by `--framed-by`. NOT CHECKED
by `frame`: who called it, that the arguments still suit the build, or that the prompt writer returns the lines it
printed, which the spawn guard's line-2 rule sees. `render --role gov-prompt-writer --for <role>` fills the `reads` key
`input:work-order`, which `READ_FAMILIES` lists and `INPUT_NAMES` leaves out, so `--input work-order=` is
refused and the key unsupplied names `--for`: its content, `handoff.render_for_work_order`'s, is the
destination's own `## Role` and `## Task` sections as `render_handoff` renders them, unranked, from the same
build, unit, card, inputs, rows file, item and allowance, the inputs the destination reads admitted beside the
prompt writer's own; with no `--item`, `### allowance` (`roles_lib.derive_allowance` over the role's write
class and the `--allowance` paths, which `--for` admits, a `product` role granted none named so) and
`### return`, its template, close it. It is keyed `cmd:` over the argv `--for`, NUL, `<role>`, and the
prompt writer's own marker carries `item=-`. `render --role <dest> --framed-by <agent id>` reads the prompt
writer's return mechanically, `handoff.read_framing`: `agent-<id>.jsonl` under the `subagents` folder of the
session `resolve_session_file` finds with no `--session`, the id in `PATH_ID_RE`'s shape, its `.meta.json`
`agentType` `gov-prompt-writer`, its first record's marker a `gov-prompt-writer` work order of the same build,
and its last assistant text passing `roles_lib.check_return` against that work order with `outcome` `framed`,
`job` and `nostop`; each failed condition refuses with exit 1, writing nothing. So does a framed return written
as `key: value` lines that holds a line outside every field, such as prose before the first one or a field
named twice: the refusal names each such line by its number in the reply (TOOL-dUncutBrief-2). That text is
`handoff.load_agent_transcript`'s `last`, the one walk of an agent transcript, where a `SubagentHandback`
tool use's string `message` counts as the agent's last assistant text, a later hand-back winning over an
earlier text and a later text over an earlier hand-back, and a non-string message adding nothing
(TOOL-dQuickFold-3): a prompt writer spawned in the background returns that way. `agent-return --agent <id>`
prints the same `last` as its `text`, so the loop kit's `placement.py place --agent` binds a hand-back return
too. The destination's `reads`
fill then closes with `handoff.render_framing_blocks`: `### framing:job`, `### framing:open`,
`### framing:population`, `### framing:added` and `### framing:no-stop`, one per field the return carries, `job`,
`open`, `population`, `added` and `nostop`, each verbatim, authored text checked by the fence walk, and `### framing:job` closing with
`Framed by: <prompt path> task-sha=<12hex>`, all inside the bytes the task-sha covers. `--framed-by` on the
prompt writer, and `--for` naming it, refuse: its own task is the driver's details, unframed. While the policy
key `prompts.author` is `prompt-writer`, this kit's spawn guard admits a spawn of any other role only
with that framing (its `checkFraming`). WHAT THIS DOES NOT CHECK: that the framing says anything the work
order supports, of which TOOL-dBoundRoles-24's anchor check grades only that each anchor resolves to a handed fact,
nor that a line following a field was meant for it.
THE COMPLETE ORDER (TOOL-aLeanOrder-1): an order of `gov-spec-writer` for one unit whose spec is still the scaffold
`gov_record.py new spec` writes opens with a paragraph saying it is complete, and carries `### closing the pass`, the form
of every section and the return object, and `### your budget`, the calls a pass takes. `handoff.render_scaffold_texts`
adds them on both routes and in the prompt writer's copy, where no `--item` is given, `check-spec-tokens.py` stands beside
this kit and an unfenced line of the one spec holds `handoff.SCAFFOLD_MARKER`; any other order is what it was without them.
The writer then runs no checker. The return's `summary` names the command that is owed, and
THE DISPATCHER RUNS IT, `python <prefix>/check-spec-tokens.py --run-checks <spec path>`: where it exits other than 0, the
dispatcher sends the red lines back to the same agent and runs it again after the fix.
Where the return holds the unit in `refused` as blocked, the dispatcher reads what is missing, supplies it and sends the same agent on.
For a fork it left open, which `summary` names, ask `handoff.py owner-question --kind fork --build <slug>` again. On `resolve`, settle it by `principle.p18` with its record. On any other answer it is the owner's. NOT CHECKED: that the dispatcher runs it, nor that the agent obeys the
texts; the commit hook's hygiene check refuses a spec whose form is broken, and the bar runs the rest.
THE ENTRY POINTS (TOOL-aCountedHours-27): the framing's `open` lists what the destination opens first, `- <path>` or
`- <path>#<symbol>` a line, placed as `### framing:open` after the handed inputs. `handoff.check_entry_points`, at the
one site both routes place a framing, refuses with exit 1 a path git does not track or the working tree lacks, a
symbol the playbook kit's `positional.read_symbol_defs` does not find defined in the file, a symbol on a file that is
no py, sh or js, any other line, and none or more than `roles_lib.FRAME_LIST_BOUND` entries; each refusal names the
entry or the count. With no playbook kit the paths are graded and one note says the symbols were not. `frame` refuses
a framing with no `open` where the recorded arguments hold a `spec`; `--framed-by` renders one without it.
THE DRIFT BLOCK (TOOL-aCountedHours-27, TOOL-aCountedHours-30): a `--for` render given `--input spec=` fills, where
the destination's `writes` is `product` and for no other, so that `gov-spec-writer` sent to repair a stale spec is not
refused for its drift, the prompt writer's `input:spec-drift`, which `INPUT_NAMES` leaves out as it does `input:work-order`, keyed `cmd:` over the argv
`--spec-drift`, NUL, the spec's path. `handoff.render_spec_drift` finds the commit that minted the spec's current
`rev-<N>` (`handoff.read_spec_commit`: a status flip or a re-rendered records region is no new start), then lists the
paths under `### Files touched` gone since, those absent then and now, and the commits since that touch one, newest
first, at most twelve under a whole count. A commit whose subject names one unit id, the first the spec's first line
names, is the unit's own: it stands under `this unit's own commits`, and a path whose newest deletion it is under
`gone by this unit's own commits`, neither of them staleness; where that line names no id, one `not told apart` line
says so and every commit is listed as drift. A state it cannot measure is one line, `unarmed — ` with no memory-tree kit,
else `unmeasured — ` and why, and never a refused render. The prompt writer judges the block: a spec that no longer
matches the tree comes back as the refusal arm with `actor` `producer`, before any destination prompt exists, and
`route-refusal` prints `route driver`, since no upstream row names an item: the driver spawns `gov-spec-writer` on the
spec the `remedy` names. NOT CHECKED: that an entry point is useful or was opened, that the prompt writer judged the
block well, a path the spec cites outside `### Files touched`, an own commit whose subject names no id or several, which is listed
as drift, and in a shallow clone the true minting commit.
THE BATCH (TOOL-dFurnishedOrders-2): the policy key `prompts.batch` says how many tasks one prompt-writer call frames,
`per-batch`, its default, one step's tasks of one role, or `per-task`, one. Under `per-batch`, `render --role
gov-prompt-writer --for <role> --item <tag>` with `--unit` given once per unit writes one batch work order: a
`### input:work-order:<unit id>` block per unit, each the content above for that unit, in one file whose marker carries
`unit=-`. A unit's spec is the one file under the build's `spec/` folder whose first line defines its id,
`handoff.resolve_unit_spec`, so `--input spec=` beside several units refuses; every other flag reaches each block alike.
`handoff.check_batch_bound` refuses, exit 1, a second unit under `per-task` or with no policy kit, a batch with no `--item`,
one whose role `roles_lib.read_item_matrix` does not list at that item, one of more units than
`runtime.agents-in-flight`, and one whose matrix or limit nobody answers; one render per unit is always open. The prompt
writer returns `tasks`, one `{"unit", "job", "nostop"[, "population"][, "added"]}` per unit, in JSON; a return
framing one unit may be `key: value` lines, since an optional `list` field forces no JSON. THE SPLIT: `render --role <dest> --unit <id> --framed-by <agent id>` finds the
batch by those heads, `roles_lib.read_batch_units`, and places that unit's entry alone, each destination's `Framed by:`
naming the one batch file. The batch is joined by the return check (TOOL-dFurnishedOrders-29): the order's
`### return-schema` shapes `tasks` over its units, required on the prompt writer's own outcome alone, and
`roles_lib.check_return` reads the units off the work order and names each fault `tasks · dropped · <unit>`, `doubled` or
`invented`, or the schema's own line for an entry of the wrong shape, so the return goes back to be corrected and the
split refuses it again. Each framing field meets the authored-line rule at the split, so one failing entry refuses every
destination, and the prompt writer is rendered again. WHAT THIS DOES NOT CHECK: that an entry frames its own
unit's work and not a sibling's.
THE FRAME (TOOL-dBoundRoles-23): the work-order template's `reads` fill is one frame, aScoutedSeam's prompt
skeleton. `roles_lib.FRAME_SLOTS` names its nine slots in order, `role`, `material`, `boundaries`,
`population`, `upstream`, `contract`, `added`, `no-stop` and `return`; every block the render adds carries
one, `handoff.FRAME_BLOCK_SLOTS` naming each fixed block's (`### item` and `### framing:job` in `role`, each
`reads` block, `### inputs` and `### framing:open` in `material`, `### upstream:rows` in `upstream`, `### allowance`, `### script` and
`### allow` in `boundaries` with `### bug-classes` and `### instructions`, `### closing the pass` and `### return-schema` in `contract`, `### return`, `### witness` and `### your budget` in `return`), and `roles_lib.derive_frame` sorts the fill by
slot, stably, so blocks of one slot keep their arrival order and the return contract is last. A block with
no slot, or one outside `FRAME_SLOTS`, is a RolesError naming it; a slot with no block renders nothing. The
practices, the card's block and the opening line stay ahead of the frame in their own template slots and
carry none. THE SLOTS AN OPTIONAL COMPONENT FILLS (TOOL-dFurnishedOrders-4): `roles_lib.render_slot(point, state, body)`
is the one spelling of such a block, `### <point>` and then `slot <point> · <state>`, the point one of
`ORDER_SLOTS` and the state one of `SLOT_STATES`: `filled`, a blank line and the body after it; `searched-empty`;
`not-installed: <fallback>`; or `not-seeded: <why>`. Any other point or state is a RolesError. `### bug-classes` is the first: every order
rendered for a unit carries it, over the classes the spec `--input spec=` hands lists under its `### Bug classes`
(`roles_lib.read_bug_class_names`), filled by the memory-tree kit's `gotchas.py --for-names`, universals first. A `gov-spec-writer` order handed no spec carries
instead the classes the newest `seams` record of the unit names under `## Bug classes`, which
`roles_lib.read_scout_bug_class_names` reads through that kit's `gen_build_index.py --reuse-scouts <slug> --bug-classes <id>`
(TOOL-dIndexedDesign-14); while that kit's `BUG_CLASS_CAP` is 0 it hands none, so the slot reads `searched-empty`. A class
that kit holds no record of, or a bullet opening with no backticked name, exits 1 naming the spec, or the scout record, and writes nothing.
WHAT THIS DOES NOT CHECK: that the spec names the right classes, or that the agent acts on them.
THE MATERIAL SLOTS (TOOL-dFurnishedOrders-11): four more of them, all in `material`. `### memory` and `### code-notes`
close every order's material and `### legacy` follows them where the role's `writes` is `product`; `### house-index` opens
the material of `gov-reuse-scout` alone. `roles_lib.render_memory_slot` writes the `reads:` list `--read` prices, and
`not-installed` where no `record_find.py` resolves. `roles_lib.render_code_notes_slot(rows, rest)` cuts `rows` at
`CODE_NOTES_BYTES` and reads `not-installed` for None, with `rest` as the reason where a bundle refused; its rows are the bundles of "THE FEATURES' UNITS AND NOTES" below. `roles_lib.render_legacy_slot` takes `handoff.read_item_seed`'s
paths, the loop kit's `loop_lib.py seed`, and asks the memory-tree kit's `legacy_ledger.py` by subprocess for
`registrations --json` and each seeded population's rows, one line per path, within `retrofit.slot-bytes`. It reads
`not-seeded` where a population has no armed ledger and no row is held, so an unarmed check never reads as clean, and
`not-installed` where a read failed and no row is held. `roles_lib.derive_slot_cut` makes every cut: whole rows in order,
then one line saying how many are left out and where they are read. A command on such a line, or handed in place of a
text, names its script by `roles_lib.render_script_path`, so it runs as printed from the repository root; the legacy
line's `<population>` is yours to fill (TOOL-dFurnishedOrders-73). `handoff.read_house_index_slot` follows
`roles.orientation.house-index`: `handed` runs the codebase-map kit's `house_index.py` under `HOUSE_INDEX_BOUND_S` and
carries its output in a handed fence, so its headings are content; `pointer` writes the command; `off` writes nothing.
Give a caller of the scout's render a timeout above that bound. Both keys are read by `roles_lib.read_slot_setting`, which
falls back with a note only where no policy kit answers. Every slot's reader is one `roles_lib.run_slot_reader` run under
the bound its caller passes; a run that failed without a word is named `<script> exited <n>`, and one cut off names its
bound (TOOL-dFurnishedOrders-29). Such a slot reads `not-installed` with that reason and never `searched-empty`, but a
refused map, a bug-class lookup and an item matrix that did not answer refuse the render. WHAT THIS DOES NOT CHECK: that a role reads what it is
handed, or a ledger row naming its path in a key field that is neither `path` nor the first.
THE PROJECT MAP (TOOL-dFurnishedOrders-12): `### map` closes the material of a role `roles_lib.derive_role_set(value, roles)`
puts in the set `memory.project-map` names: a `ROLE_SETS` row, `structural-roles` or `working-roles`, a slot of it the
composed roles do not hold left out with one note, which `check_roles.py` reds as R8 where no role file holds it and
`instructions.exclude` does not name it (TOOL-dFurnishedOrders-29); `every-role`, each role whose `acts-as` is `item`; or
`owner-only`, none. Under `structural-roles` an order for an item carries it only where the item's row reads
`map = "base"`, which the loop kit's `declaration` verb prints. `roles_lib.render_map_slot` hands the memory-tree kit's
`gov_map.py`, level 0 and then one level 1 per unfold, inside one handed fence; `roles_lib.derive_map_unfolds` answers
`memory.map-unfold`: the item's `unfolds`, none, or every `ns` the playbook kit's `gov_tag.py namespaces --json` prints,
`unarmed` where no such kit resolves and the slot `not-installed` with the reason where that verb did not answer. The renderer alone applies `memory.map-budget`: its exit 1 refuses the render naming that key. No renderer,
any other failure or an empty output reads `not-installed` with the unfolds the role would get. WHAT THIS DOES NOT CHECK:
a map read outside the order, which the runtime kit's `map_reads.py` counts by each role's `writes`, not by this set.
THE CODE AROUND THE SEED (TOOL-dFurnishedOrders-17): `### code` follows `### map` for each role `derive_role_set` puts in the
set `memory.code-roles` names. `roles_lib.render_code_slot` takes `handoff.read_item_seed`'s paths, keeps those HEAD tracks,
and hands the rows the playbook kit's `code_record.py neighbourhood` prints for them, each one of `CODE_ROW_RE`:
`<path>:<line>-<end> · <kind> <name> · def`, the same closing `caller`, `callee` or `test` and the seed's definition, or
`<path> · sibling`, in `CODE_RELATIONS`' order. A line outside that grammar, a body line among them, is never handed and is
counted on the last line. `memory.code-budget`, `<n>k` of 1,024 bytes a `k`, caps the body through `derive_slot_cut`, whose
line gives the `neighbourhood` command over the seed paths it has room for and counts the rest after it; the
load-set check reads the same key at 1,000 a `k` for the text `--input code=` hands, which is another block. No item, an
unarmed seed, a git or a reader that did not answer, each named, or no reader reads `not-installed`; a seed with no row, or one HEAD holds nothing of, reads
`searched-empty`. `gov-prompt-writer` is in no set: `render --for <role>` carries that role's `### map` and `### code` inside
`### input:work-order`. WHAT THIS DOES NOT CHECK: that a row is true, which is the code record's to hold.
THE PROBLEMS ON THE SEED (TOOL-dFurnishedOrders-20): `### problems` closes the material of every order rendered with `--item`.
`handoff.read_order_problems` hands the same seed paths to the unattended driver's `--problems-for <item>` on stdin, which
reads `refs/gov/problems/*` afresh by one bounded fetch and prints a state line, then `- problem#<id> · finding · <subject> —
<text>` per problem whose subject is a seed path, holds one or sits inside one. The rows ride in a handed fence, being
another session's words, and their ids join the upstream ids in `### return-schema`, so `roles_lib.check_return` sends back a
return that leaves one out; `roles_lib.read_upstream_rows` reads both blocks. The driver's state is the slot's: a register it
did not read, `RUN_CLAIMS` off or a silent remote, reads `not-installed` naming why, as do an unarmed seed, no bash and no
unattended kit, and only a register that was read reads `searched-empty`. WHAT THIS DOES NOT CHECK: that a problem still
holds, since no record carries a closed state; the text for secrets, which is dTotalRecall's; and a problem whose subject is
no path, which the driver counts `non-path` on its own state line and the order does not show.
THE FEATURES' UNITS AND NOTES (TOOL-dFurnishedOrders-18): two blocks are filled from the order's `feature.<name>` tags, the
`features` argument of `handoff.render_handoff`. No reader hands an order its feature tags yet and no flag takes one, so
both read `not-installed` today. `### instructions` closes the `boundaries` of every order rendered with `--item`.
`handoff.render_order_instructions` runs the playbook kit's `load_sets.py derive --feature <tag>` for the role and the item
and hands each unit of its `feature · <unit tag> · <text>` lines, those the feature part adds to the set, so a unit the
role's own block already carries is not repeated: its text where `instructions.slices` is `handed`, the `gov_tag.py show`
command where it is `pointer`. An unarmed selector or a run that refused reads `not-installed` naming why, and an armed one
that adds no unit `searched-empty`.
`### code-notes` follows the policy key `annotations.delivery`: `work-order` (the default), `on-demand` or `off`. The first
inlines each tag's `gov_tag.py bundle` rows in tag order, in a handed fence since they are file content, cut once at
`CODE_NOTES_BYTES` with the cut line naming each tag's query; the second hands those queries and inlines nothing; the third
leaves the block out of the order. A bundle that refuses reads `not-installed` with its reason. WHAT THIS DOES NOT CHECK: that a feature is
the order's own, which the reader that fills the argument is to hold, or that a note is true.
THE RETURN SCHEMA (TOOL-dFurnishedOrders-19): every order carries `### return-schema`, the JSON Schema of its own
return, `roles_lib.render_return_schema(role, rows, kit_dir)` as one fenced `json` line, so the task-sha covers it. Each
outcome is one branch of its `anyOf` (TOOL-dFurnishedOrders-24): the template's branch requires each field of the
role's own template that is not optional, and each arm's, `refused` and `probe`, requires that arm's fields, on its own
outcome only. The one `allOf` member is shared by every branch: it requires `establishes`, and where the order hands
upstream rows also `upstream`, `[{id, answer, reason}]`, in which each handed id is an allowed value, the
array is no longer than the rows and one `contains` per row says each is answered, so a row dropped, invented or
answered twice fails it. It is written in the keywords of `roles_lib.SCHEMA_KEYWORDS`, which are all
`check_return_schema` evaluates; any other is a RolesError, never passed over. A return no branch admits is
one failure, `anyOf`, naming its outcome and the outcomes the branches name; which field it missed is `check_return`'s to
say, and a retry's defect line takes the field from there.
`check_return` holds a refusal and a probe to the same rows. `python handoff.py return-schema --role
<slot> [--upstream <rows file>] [--part rows]` prints the same schema as one JSON line, and with `--part rows` its
`establishes` and `upstream` properties alone, which the unit harness takes as `returnRows` since a workflow script
reads no file. WHAT THIS DOES NOT CHECK: that the rows file handed to the verb is the one the unit's work order hands,
nor an arm field's value set, an `actor` or a `kind`, which `check_return` alone grades; nor does `check_return` refuse
an arm's return for an absent `establishes`.
THE BOUNDS: `roles_lib.FRAME_LIST_BOUND` is 12, pinned from the night pass two's "at most twelve
seams". `### framing:population`'s entries are its lines opening with `- `; past the bound it renders its
text up to the thirteenth entry and closes with `… and <n> more; the full list is <the prompt writer's
transcript>`. A population adds `### row contract` (per member, id, evidence of search, a verdict from the
role's `outcome` set or the escape `undecided`, a reason) and a line defining "incomplete" against it at the
end of `### framing:no-stop`. An item's `### return` closes with `<field>: at most <n> entries`
(`roles_lib.RETURN_BOUND_LINE`) for each `list` field of the role's template, `n` the population's entry
count where it has entries, else the bound; then the `answers` value's shape; then, with rows handed,
`UPSTREAM_CONTRACT` again, the one spelling of the `## Upstream` rule. `roles_lib.check_return`, given a work
order, reads those lines back from the work order's last `### return` block (`read_return_bounds`) and
refuses a longer list, naming the field and the bound. `--item` with `--framed-by` refuses a framing with no
`population`, naming `framing:population`: no item declares a population lister, so the prompt writer's
needs-then-sketch steps are the population. WHAT THIS DOES NOT CHECK: a bound in a work order cut for no
item, which carries no `### return` block, nor a lister an item declares, which no loop kit schema holds.
`python handoff.py check <file>` re-derives both hashes and the marker's path, then
grades the envelopes: every one opened closes, and their levels never decrease down the `## Role` part
or the `## Task` part, each failure naming the envelope; it prints each part's levels in order, and a
file holding no envelope, a prompt record rendered before them, reads `unranked` and passes;
`--part pointer` prints the two lines a typed agent spawn carries, the marker and the line sending the agent to the
written file from its `## Task` line on (TOOL-aCountedHours-25); with `--stdout`, which writes no file, it is a usage
error. `--part task` prints the marker and the task section alone, which the spawn guard admits too and which an
agent started in another worktree needs, since that checkout does not hold the file. A pointer leaves one gap a full
prompt does not: the agent reads the file after the spawn, so an edit between the two reaches it unchecked, and
nothing checks that it read the file. Outside `--stand-in`, `render` also prints one stderr line, `handoff: description — <name>`,
after its notes: the spawn's name, `<build> · <unit> · <workflow>` with the role's catalogue
`workflow`, or `<build> · <workflow>` with no `--unit`. The `Agent` call passes it as `description`,
and this kit's spawn guard derives the same name from the marker and the role index and refuses
a call carrying any other (TOOL-aOrientedCast-27). stdout does not change in any mode.
That `Agent` call also carries `effort` (TOOL-aProfiledEffort-3): its role's value in the JSON
`python handoff.py role-efforts --model <id>` prints, one line mapping every role whose `agent` is
true to its level. The rule is the same for every model: where no profile matches the id, the value
equals the agent type's own `effort:` line, so passing it changes nothing. The spawn guard refuses a
call whose level is not the one this verb prints for the model in use (TOOL-aGuardedEffort-1): it
reads the model from the call's `model`, else from the session's transcript, and the levels from
the `effort` key `render_agents.py` writes into the role index. It does not check the agents a
harness spawns itself, the `committer` and `probe` stages, which workflow a call to a harness
serving two runs, a model no transcript names or two profiles match, an `Agent` call where
`CLAUDE_CODE_EFFORT_LEVEL` is set, a configured default subagent model, an effort ceiling in
settings, or an index edited by shell.
`python handoff.py harness-args <harness>` prints the `roles` object a harness takes: the
union of the stage maps of every workflow whose harness is that script, as one line of JSON, each
map `key → role` of the workflow's stage rows, read through `roles_lib.derive_stage_map`.
`python handoff.py stage-efforts <workflow> --model <id>` prints the `efforts` object a harness call
takes for one workflow. What `<id>` is, and what each verb prints without the flag, is the next
section's.
`python handoff.py experiment-args <workflow>` prints what the experiment harness takes as `table`, for one
entry of kind `experiment` (TOOL-dIndexedDesign-5): one line of sorted JSON, `{"blocks", "stages", "table"}`,
the entry's `[workflow.experiment]` table as the composition holds it, its stage map, and each `## ` section of
the variants file beside the `cases` file, `<cases stem>-variants.md`, one per variant with `Returns` and
`Losing`. It refuses an entry of another kind, a variants file absent, untracked or modified since HEAD, and a
section missing, empty, repeated or extra. It grades no table, which R9 does.
Exit 0, 1 on a refusal, 2 on usage or an unarmed tree; the script's header states what it does not
check.

`python handoff.py roster` prints the charter's roles section, one line per role, every role
included, `agent: false` too (TOOL-aOrientedCast-17):
``- `<slot>`: <description> <when>. Output: <output>.``, where `<when>` is `Optional` for a
`mandatory` of `no`, `Optional, <text>` for `no — <text>`, and `Mandatory <value>` otherwise, and
`{{MEMORY_ROOT}}` is the conf's value. The order is the workflow table's: by the file position of
the entry a role's `workflow` names, then by its place in that entry's `roles`, with a role naming
no entry last. A line past 200 characters, the playbook's one-line rule limit, refuses naming the
role and its length, as do a missing key and an empty catalogue, with nothing printed: exit 1. No
repository or no `MEMORY_ROOT` exits 2. It reads no charter, since on a first install the playbook
render writes the charter; the playbook kit's derived roster placeholder is its consumer.

## Closing a pass

`python <prefix>/roles/close_pass.py <pass file> --build <slug> --unit <id>` is a builder's last act
(TOOL-aStraightErrand-1). It stages the pass file's `files` by name, widens the `shell-role` row of each shell file that
grew, writes the acceptance ledger and one deviation record per entry through the memory-tree kit's record door, removes
a record its own earlier run wrote that no entry asks for and HEAD does not hold, runs the playbook kit's `positional.py
check` and `writing_practice.py check pinned-facts` over the staged files, renders the codebase map with that kit's
`gen_map.py --write` where a file outside the memory tree is staged, stages its generated folder, and its README where the
renderer says it wrote it, and commits through the hooks. A shell file is what
the population counts, `check_shell_source`: a `.sh`, or an extensionless file with a shell shebang. What an earlier run
of the same pass file staged and the file no longer lists is unstaged, and each uncommitted widen of an earlier run is
taken back, record and row, before the run widens anew. The git variables of `commit_trailers.GIT_ENV_LEAKS` are dropped
first, so every act lands in the repository at the working directory. Each check and
record is the owning kit's program: the `Risk` set is read from `build_records.KINDS` and the last trailer from the
charter through `commit_trailers.read_charter_trailer`. A step after a fault still runs, the commit apart, so exit 1
carries every fault. At exit 0 each line of the commit's output that opens as one of `RELAYED` is a `note:` line, so what the
commit-msg hook could not check reaches the caller. The program's docstring holds the exits, the pass file's keys and what it does not check;
`help/roles.md`, "How a builder closes its pass", is the user's account.

THE JOIN. A sub-agent's command is moved to the background while the commit hooks run, and an agent inside a `Workflow`
gets no turn when it ends, so the same line run again is the wait. `<pass file>.mark` is refreshed while a run is alive.
A call that finds it fresh waits for that run's answer, prints it and starts nothing. One that finds it stale, or none,
prints the answer kept in `<pass file>.state.json` where that still answers the call and else starts anew. A kept commit
answers while HEAD holds it and its files are unchanged. A kept fault answers only where no call printed it within
`JOIN_S` of its start, since its fix may lie in a file the call cannot see, and it then ends in the `REPLAYED` line, which
says that nothing was run. One run is bounded, and
is cut as a fault naming its step. The bounds are the constants at the head of `close_pass.py`.

A pass file path may be used again, for another unit or a later pass (TOOL-aStraightErrand-8). The state file names its
repository root, build and unit, and a call that differs in any one starts from an empty state, so another unit's
uncommitted records are left on disk. The path of a ledger HEAD holds is dropped once the pass file has changed, so a fix
pass writes the next number; a ledger HEAD does not hold is rewritten in place. A record the state names is written or
removed only where `check_state_record` finds it to be the unit's own, in the build's `build/` folder; any other is left
alone, with one `note:` line.

R19 of `check_roles.py` holds the wiring: a role file the kit ships whose `writes` is `product` names
`{{KIT_DIR}}/close_pass.py` in its body, and the kit holds that file. The checker's summary counts the roles it
graded, and with none it prints an unarmed note. The render self-test's `check_close_pass_arm` runs the command over a
fixture repository, and `check_close_kits_arm` over one that holds the real kits whose output it reads, or prints one
`SKIP` line where one does not resolve.

## The agent lines

`python handoff.py agents (--handoff <path> | --run <run-id>) [--session <file>] [--write]` prints
the governing doc's `agent` line for each agent the selector names, then its `returned` line once
it has returned (TOOL-aOrientedCast-20). The two shapes are read from the doc's micro-format fence
by `roles_lib.extract_microformat_shapes`, each marker a whole line and the last definition of a
head winning, as the hooks kit's format guard reads the fence, and filled by placeholder name. A
missing shape, or a placeholder the verb does not derive, refuses. `--handoff` names a direct spawn:
every `Agent` call whose prompt opens with that file's marker line as the spawn guard reads it,
through `roles_lib.extract_prompt_marker`, and whose result names an agent. `--run`
names a harness run: one agent per `started` entry of its journal. The session is `--session`, else
the transcript `CLAUDE_CODE_SESSION_ID` names under the Claude projects folder, found by the run-log
kit's rule.

Every agent a declared harness spawns carries the label `<slug> · <scope> · <stage>`: a spec writer
serving a group names all its unit ids, so its line reads the label rather than one unit
(TOOL-aOrientedCast-27). A harness run's own title is not the agent's to set: the tool fixes it from
the script's `meta` block, so it reads `unattended-build`, `unattended-unit` or `tier2-review`. The
run's identity, its build, scope and action, is its first log line and the leading `identity` field
of its return.

| Field | From | When nothing answers |
|---|---|---|
| role | the agent's meta `agentType`; for a direct spawn, else the marker's `role` | `unknown` |
| effort | the agent transcript's last `effort` | `unknown` |
| model | the `model` of the transcript's last `message`; for a direct spawn, else the call's `resolvedModel` | `unknown` |
| unit or label | the marker's `unit`, else the meta's `description`; for a harness agent, the one unit id its journal label names, else the label | `unknown` |
| prompt | the handoff and its marker's `path`; for a harness agent, the call's `briefPath`, else its `scriptPath` | `unknown` |
| writes, gates | the role index's `writes` and `gates` for the role | `none` |
| outcome | `failed`, a notification status that is not `completed`, `committed <sha>` or `not committed` from the unit harness's result, else `wrote <n> files`; then the return's harness notices | — |
| wall | the transcript's first `timestamp` to its last, as `45s`, `7m47s` or `1h02m` | `unknown` |
| tokens | the sum, over distinct message ids, of the largest `output_tokens`, as `812` or `41.2k` | `unknown` |

A direct spawn has returned when a notification names its call or its result says `completed`; a
harness agent when its journal holds a `result` or `failed` entry for it.

**The notices** (TOOL-dFurnishedOrders-3). A `returned` line's outcome closes with
` + notice <class> <label>,<label>` once per class of harness notice: those its call came back with, for
a direct spawn, and those of the agent's own transcript. `security` is the injection guard's match and
names the patterns, `failure` an MCP server that did not connect, and `other` any other notice. The run-log
kit reads them, as `runlog.py notices`, and the policy key `notices.record` says which it prints; its
default `none` leaves the line as it was. Where that verb cannot be run or refuses, no suffix is written
and one `handoff: note — notices unread: <why>` line says so. Only this verb reads them: `run-state` and
the return check do not.

**The ledger.** Only with `--write`, each printed line holding no `unknown` field is added to the
build's one `<MEMORY_ROOT>/builds/<build>/build/<date>-build-<id>-agent-ledger.md`, created on first
use; without it the verb writes nothing and one note names the held lines and `--write`, so a call
made mid-pass leaves the tree as it found it. Pass `--write` only at a bookkeeping step, when no pass
is running (TOOL-aOrientedCast-25). It is
added only if no line already carries the same head and the same last field, its `run` token. A line
held back for an `unknown` field is added by a later run. In the ledger the prompt link is re-rooted
at the ledger's folder. The ledger's `**Serves:**` line lists every unit id the build's specs define
on their first line, and it is re-derived on every write. The build is the marker's `build`, else the
`Workflow` call's `slug`, else the session card's last `## route`. A build with no folder or no
specced id writes nothing and says why.

**The metrics** (TOOL-dFurnishedOrders-10). At the same step `write_role_metrics` adds each returned agent whose
role the role index holds to the build's one `<date>-build-<id>-role-metrics.tsv` beside the ledger, found and
named by the ledger's rule, `resolve_build_ledger`. The file opens with `# **Serves:** log <ids>`, re-derived on
every write, and `# **Caused-by:** <first id>`, then the column line, then the rows. Commit it as written: the
memory hygiene gate reads those two lines, so re-render the build index with the file, as for the ledger. A `#` line
is never a row, and a file without the two lines gains them on its next write. One tab-separated row reads
`role · item · task-sha · agent · class · count`, `item` and `task-sha` from the handoff's marker, each `-` where it
carries none, as for a harness agent. A row is added once per `agent · class` and never edited. The classes are
closed, `METRIC_CLASSES`, and come from three sources:

| Classes | Counted from |
|---|---|
| `state`, `locate`, `method`, `content` | the agent's tool calls, as the run-log kit's `runlog.py orientation` classes them |
| `answered-refused`, `answered-warned`, `answered-recorded`, `hook-failed` | the answered-call hook's record of the session, through `roles_lib.read_answered_calls` |
| `notice-security`, `notice-failure` | the notices on the agent's `returned` line, where `notices.record` admits them |

The rows of a source are written together, zeros included, and only where that source was read for the agent, so
a missing row means "not measured" and never "none". A later `--write` that reads the source adds them. Why a source
went unread is one `handoff: note —` line; `notices.record` at `none`, and an agent with no transcript file, leave
none. Each `role · item` pair is looked up
in the matrix `loop_items.py matrix --json` prints: a pair that is no cell is written and noted `off-matrix`, and
with no loop kit the note reads `matrix unarmed`. Not checked: that a row's count was right when it was added.

**The record** (TOOL-aTrimmedWait-7). The verb keeps what it parsed from the session file in one
JSON record per file, `<git-common-dir>/handoff-calls/<first 16 hex of sha256 of the file's resolved
path>.json`, holding `handoff.py`'s own sha256, the resolved path, the bytes consumed, the sha256 of
those bytes, and the parsed calls, notifications and unparsed-line count. A call whose record holds
in every key re-hashes the consumed bytes, and on a match parses only the complete lines after them;
the record is rewritten when that moved the offset, and a torn last line is parsed after the write,
so no record holds it. Any other record is a miss and a read from byte 0, and an unwritable folder
is a miss on every call. The output is byte-identical either way, so the folder may be deleted at
any time to clear it. Records are never pruned. Not checked: a record forged with a matching prefix
hash and parser hash, whose calls are trusted as the transcript's own lines are, and a transcript
rewritten so its consumed bytes keep their sha256.

Exit 0 on lines printed, notes or none; 1 on a refusal: no marker in the handoff, no matching call,
no run journal, a missing shape, an underived placeholder, or two ledgers or metrics files in one build. Exit 2 with
no repository, `MEMORY_ROOT`, `CHARTER`, session file or `.claude/roles.json`.

## The return check

A direct spawn's return is checked against its role's typed `return` template at `SubagentStop`
(TOOL-dBoundRoles-5), the channel a harness stage already has through its schema. `roles_lib.check_return(role,
text, root=None, work_order=None)` is the one checker, shared interface I16: it reads the role's template
through `load_roles` and `load_return_template` and returns a list of defect lines, each naming a field,
or `return object`, and the rule, an empty list being a valid return. The return object is the reply's last
fenced `json` block, else the reply itself where it parses as one JSON object, else, for a template with no
required `list` field, the `key: value` lines naming the template's fields. In those lines a `text` field holds its
opening line and every line after it, up to the next line outside a fence that names a field of the template
(TOOL-dUncutBrief-2): blank lines, fenced blocks and a `note:` line naming no field are kept, and only the blank
lines at the value's two ends are cut. Every other field is one line, `answers` too. A line before the first
field, after a one-line field, or naming a field a second time is said to belong to no field:
`extract_return_object` names it beside the object, `check_return` does not report it, and
`handoff.read_framing` refuses on it. The refusal arm's `rule`, `remedy` and `actor` are read the same way, so
one wrapped over two lines is a defect naming the field. A value passes by its type: `text` a
non-empty string; `sha` 7 to 40 hex digits that `git cat-file -e <sha>^{commit}` resolves in `root`; `path`
a repo-relative string with no `..` segment naming a file under `root`; `list` a JSON array; `int` a JSON
integer; a closed set one of its values. A field the template does not name is a defect, `answers`
excepted where a work order is given; an `answers` value must read `<work order path> task-sha=<12 hex>`,
`ANSWERS_RE`'s body without its bold key, and with a work order it must be the value
`derive_answers_value` writes for it. A return whose `outcome` is an arm's, `refused` or `probe`, is read
against that arm instead of the template: an empty field, or a value outside the field's set, is a defect
naming the field.

THE ROWS (TOOL-dFurnishedOrders-19). Each `establishes` row off its grammar, of a kind outside the six or repeating an
earlier row's id is a defect. Where the work order hands rows, `read_upstream_rows` of its `### upstream:rows` block,
the return's `upstream` is held to the `upstream` property of the order's schema, and each failure is one
`upstream · <class> · <row id>` line in the loop kit's classes: `dropped`, `doubled`, `invented`, `bad-answer` and
`no-reason`. It reads alike whether the item's edge is `record` or `measured`: the edge's gate decides what the loop
kit's join does with a sent-back return's last answer, not whether the return is well formed. A return with no JSON
holds both fields as its `## Establishes` and `## Upstream` sections of `- ` lines. A `refused` or `probe` return need
carry neither. WHAT IT DOES NOT CHECK: that a row says anything true, or that the answer to one is honest.

The hook is `return-check.sh`, wired by `return-check.fragment.json` (event `SubagentStop`, matcher
`*`, interpreter `bash`). It resolves a python with the inline resolver and runs `handoff.py
check-return` with the payload on stdin. `check-return` grades a direct spawn's return only
(TOOL-dBoundRoles-39), by two tests run first, before the role is loaded or any record is read:
a direct spawn's `agent_transcript_path`, separators folded to `/`, holds no `/subagents/workflows/` pair,
the harness folder under which `handoff.resolve_agent_transcript` places a run's agent, the file's one spelling of
the session layout,
and a direct spawn's first `user` record opens with a marker line `roles_lib.extract_prompt_marker` parses.
A harness stage's return is graded by its stage schema instead: its stop, and any stop failing either test,
one with no transcript path or an unreadable first record included, exits 0 printing nothing, writes no
record and holds no attempt. Then the role from `agent_type`, an `agent`-true slot; the return from
`last_assistant_message`, else the agent transcript's last assistant text, a `SubagentHandback` message
counting as it; the work order from the
marker the route test read. On defects, while the attempts recorded for the agent
are fewer than the policy key `roles.retries` (default 3, read through `read_policy_setting`), it prints
a `block` decision whose reason names every defect and the template and asks for one corrected `json`
block; once they reach it, the stop goes ahead with one stderr line. Each checked stop rewrites
`<git common dir>/return-check/<agent_id>.json` with `attempts`, `valid` and `defects`, the record a
driver routes a return that stays invalid on, since a stop hook's exit code is no witness. Every failure
of the hook or the verb exits 0, so a broken check never blocks a stop.

WHAT IT DOES NOT CHECK: what a `text` value says or which commit a `sha` names; that an `answers` is
present, which the catalogue checker's R16 grades for a record return; and that the platform continues
a subagent whose stop was blocked, for which the record still reads one attempt and invalid; and a spawn whose
prompt was written by hand with no marker, which goes ungraded, though the spawn guard's rule 6 refuses it.

**A return read from a file** (TOOL-dBoundRoles-12). `python handoff.py check-return-file --role <slot> --file
<file>` is the same checker for a caller in another kit, which runs it as a subprocess since a kit imports no
sibling kit: the loop kit's `placement.py place --return` runs it with `--role gov-orienter` before it reads a
key, so no placement block is written from an untyped return. It prints each line of `check_return(<slot>,
<text>, root, work_order)`, `work_order` the pair a well-formed `answers` names, then the answered work order's:
the return names a work order in its `answers` field, that file reads under the repository root, and its first
`MARKER_RE` line outside a fence carries `role=<slot>`. A return naming none, a file that does not read or
carries no marker, and one answering another role's work order each print one `answers — ` line, so neither
another role's return nor text a driver typed passes as the slot's. Exit 0 printing nothing, 1 with a line
per defect, 2 on a slot the catalogue lacks or outside a repository. A return is `key: value` lines or one JSON
object, fenced or the whole text, and a sent-back return is the JSON: with `--object` (TOOL-dBoundRoles-89), exit
0 prints the object it graded on one line where the return is JSON and nothing where it is lines, and
`placement.py place` passes the flag and reads that object, so both kits hold one answer to which shape a
return is; an object holding a lone surrogate exits 2. WHAT IT DOES NOT CHECK: that the
return's `task-sha` is the answered marker's, or that the agent which wrote the file was spawned from that
work order, since a file carries no transcript.

## Standing in for a role

Work goes to its role agent. The one exception is a tool or run that cannot spawn a sub-agent at all:
there the main loop does the role's work itself, as a stand-in, and the owner grants that by a dated
waiver row (TOOL-aOrientedCast-19). A waiver relaxes the `[roles]` rule for one role in one build. It
never admits a write a hook refuses and never removes a leg from the bar; in Claude Code a sub-agent
can always be spawned, so the hooks read no waiver row.

**The registry** is `<MEMORY_ROOT>/project/role-stand-in-waiver.txt`, written by the owner and by
nobody else. No tree holds it until the first row, and an absent registry waives nothing. Blank lines
and lines opening `#` are ignored; every other line is one row of five TAB-separated fields, split at
the first four TABs so the reason may hold anything:

```
<date>	owner <who>	<role>	<build>	<reason>
```

The date is a `YYYY-MM-DD` calendar date, the attribution `owner ` and one token, the role a role
file whose `agent` is not `false`, the build a slug of letters, and the reason non-empty. A second row
for the same build and role is a defect naming the line it repeats.

**The declaration.** A stand-in renders its role's handoff with
`python handoff.py render --role <role> --build <slug> ... --stand-in` and follows it, so the role's
text reaches it exactly as it would reach an agent. Before the registry is read, the render reads the
policy key `roles.no-spawn` through `roles_lib.read_policy_setting`, with its catalogue default
(TOOL-dBoundRoles-10, `check_no_spawn` in `handoff.py`). `refuse` exits 1, naming the key, and writes
nothing. `executor-role-session`, the default, exits 1 too, naming the route that is always open, the
role spawned through an `Agent` call or a listed harness, and the executor role session that is
dWellOiledMachine's. `recorded-stand-in`, or no policy kit, goes on to the registry, so a waiver row
admits a stand-in only once the owner sets that value through `policy_edit.py`. R15's join of rows
and declarations reads no key. With no valid row for that build and role the
render exits 1, naming the registry and the row the owner writes, and writes nothing; otherwise the
file takes the derived name with a `-stand-in` tail before `.md`. `--stand-in` excludes `--out` and
`--stdout`: a handoff printed to stdout declares nothing.

**R15** in the checker joins the two both ways: a `*-stand-in.md` file under a build's `prompts/`
whose marker's build and role no row covers is a defect, a tailed file with no marker is a defect,
and a row no declaration consumes is stale and a defect, as the sibling registries red a stale row.
Every valid row prints as one `roles: note: stand-in waiver` line on every run, green included, and
the summary carries both counts. R15 does not check that the tool truly could not spawn, that the
signer is the owner, or that the reason says anything, and it cannot see a stand-in nobody declared.

## The effort policy

A role's level and model are read in this order (TOOL-dBoundRoles-21), the first that yields winning:

1. the policy key `roles.effort.<workflow>.<stage>`, for a harness stage;
   step 1a, `review.design.effort`, for a design review's stage: the stage keys of `spec-review`, in that
   workflow and in `spec-write`, whose AUDIT stage runs it (TOOL-dIndexedDesign-3);
2. `roles.effort.<role>`;
3. `roles.effort.default`;
4. `house/policy.toml`, where present, as the rest of this section reads it;
5. for a harness stage, its stage row's `effort` in `workflows.toml` (TOOL-dBoundRoles-22);
6. the role file's declared `effort`.

Step 5 is read only where no key is set and no house file is present, since the house file's
`default` gives every stage a level; step 6 remains for a role's own agent type, which has no stage.
Step 1a's workflows are `roles_lib.DESIGN_REVIEW_WORKFLOWS`. `closing-review` shares two of those stage keys and
is the Build review, so the key never reaches it. A value outside `EFFORT_LEVELS` refuses the whole call, naming
the key and the levels, and one below the floor refuses as any source but a `roles.effort.*` key does.

THE FLOOR (TOOL-dBoundRoles-23): `roles_lib.EFFORT_FLOOR` is `medium`, beside `EFFORT_LEVELS`, and
`roles_lib.check_effort_floor(level, source, root)` holds every level `resolve_effort` and
`resolve_stage_efforts` take to it, by its source. A level from steps 1 to 3, a `roles.effort.*` key of
`.governance/policy.toml`, passes below the floor only while `policy-file.guard`, read the same way, is
`owner-only`, under which the owner's terminal commit writes that file; under `agents-with-reason` or
`agents-within-mandate` it refuses, naming the guard. A level below the floor from any other source
refuses, naming the level, its source, the floor and the owner, who sets the key instead: the house file
(R12, `load_policy`'s `check_level`, every profile's levels included), a role's declared `effort` (R2), and
a stage row's own `effort` at resolve. WHAT THE FLOOR DOES NOT CHECK: whose commit wrote a policy-file level.
The policy guard answers that at the commit: under `owner-only` it refuses a live run's change to the policy
file (TOOL-dBoundRoles-95), within the limits its header lists. A level an agent wrote while the key read
another value stays after the owner sets `owner-only` again, and the floor reads it as the owner's.

The keys are read through the policy kit's one reader, `policy.py get <key> --json`, run by
`roles_lib.read_policy_setting` in the repository at its landed revision, so an uncommitted edit of
the policy file moves no level. An unset key, whose catalogue row carries a derived default,
yields nothing, and with no policy kit installed every key reads unset with one note. The model an
agent type declares is `roles.model.<role>.claude-code` where set, else the role file's `model`; a
key for another harness is never read by this render. Set a key, then `render_agents.py --write` and a
new session, as for the house file.

`house/policy.toml` sets the reasoning effort every role agent runs at where no key is set
(TOOL-aOrientedCast-10). It is
seeded: an adopter receives it once and owns it, and `update` never rewrites it, so it is yours to
edit. `roles_lib.load_policy` is its one reader and validator; `check_roles.py` reports its defects as
R12 and every render refuses it with exit 2, so no level falls back silently. An absent file is an
empty fallback, no defect: each level then falls to the keys and the declared `effort`.

- `[effort]` holds `default`, the level of every role and stage the file does not name.
- `[effort.roles]` holds one entry per role slot whose `agent` is true. `render_agents.py` writes the
  resolved level into that agent type as `effort: <level>`, the line before `omitClaudeMd: true`.
- `[effort.stages.<workflow>]` overrides a stage of one workflow, keyed by that workflow's stage
  rows' `key`s. `handoff.py stage-efforts <workflow> --model <id>` prints each stage's level, its entry here
  else its slot's, and a harness call passes that JSON as `efforts`, which wins over the agent
  type's level. That is how `gov-synthesizer` runs at `medium` in spec review and `high` in closing
  review on a model no profile matches.
- `[effort.profiles.<name>]` is a profile for one model family (TOOL-aProfiledEffort-1). It holds
  `match` and `default`, and optionally `[effort.profiles.<name>.roles]` and
  `[effort.profiles.<name>.stages.<workflow>]` in the grammar of the tables above. The seeded
  `[effort.profiles.fable]` names no role and no stage, so every role and every stage row of a
  workflow runs at `medium` on any Claude Fable version. Adding a profile is adding one such table: no code changes, and
  `check_roles.py` grades it as R12. A matched profile is read ALONE: the role and stage entries of
  the tables above do not reach a model a profile matches.

**How a profile reaches an agent.** At dispatch, and only there: a harness call's `efforts` from
`handoff.py stage-efforts <workflow> --model <id>`, or a direct spawn's `effort` from
`handoff.py role-efforts --model <id>`. It never reaches an agent type's `effort:` line, which
`render_agents.py` resolves with no model, so a profile takes effect on the next call, with no
re-render and no new session. `<id>` is the model in use: the session's own model id, exactly as
the session's environment states it, read again at each call and never remembered from an earlier
one. Every agent type declares `model: inherit` and no harness passes a model, so the session's id
is the agent's. An id is matched by its words, so a provider prefix or a version suffix changes no
answer.

**The limits.** The script does not check the id a caller types. A session that cannot name its
model leaves the flag off, never passes an empty one, which exits 2, and gets the tables above. A
spawn that is passed no level runs at its agent type's level, else the session's: a harness stage
the workflow table gives no key, which today is
`committer` and `probe`: `committer` of `unattended-build.js` and `probe` of `tier2-review.js`; and
a direct spawn from a session whose `Agent` tool offers no `effort` parameter. Nothing refuses a
call made without the flag or under a misnamed model; the `agent` line, under "The agent lines",
prints the effort and the model each agent's transcript records, and `unknown` for an effort it
does not record.

The levels are `low`, `medium`, `high`, `xhigh` and `max`, the names Claude Code 2.1.292 reads on both
an agent type and a `Workflow` `agent()` call; the integer form only the agent loader takes is
refused. The CLI silently runs `xhigh` and `max` as `high` on a model that lacks them. A changed level
reaches an agent type after `render_agents.py --write` and a NEW session, since a session reads its
agent registry at start; a harness `efforts` takes effect on the next call. The main session's own
effort is the owner's setting, which no file here reaches.

`[gates]` (TOOL-aOrientedCast-11) names, per role slot whose `agent` is true, the gate legs that role
may run, by their name in the tool root's `gate-legs.json`; every other role runs none, because gates
are the main session's at the merge or push threshold. `load_policy` refuses a key naming no role
file or an `agent: false` role, a value that is not a list of strings, and a name the manifest holds
no leg for, which it checks only when the manifest reads. A name ending in `?` is optional
(TOOL-aOrientedCast-13): a leg the manifest lacks is then a note rather than a refusal, for a leg
whose kit a target may not install, and the `?` is taken off before anything reads the name; a bare
name still refuses, so a misspelt required leg is caught. A row here applies only to a role whose
file carries no `gates` field (TOOL-dBoundRoles-21), and `load_policy` returns the merged grant, the
field else the row, graded alike by `check_gate_names`; gov seeds no row, its grants being fields.
`render_agents.py` writes each role's list
into the index as `gates`, empty where neither names any, and the manifest's path as
`gates.manifest`; the hooks kit's scratch guard reads both and refuses a role agent any other gate.
An adopter that received this file before the table existed gains it only by its own edit, and until
then every role's list is empty, the strict reading.

## The agent types

`python render_agents.py --write | --check | --selftest` renders each role whose `agent` is true
into a Claude Code agent type, `.claude/agents/<name>.md` (TOOL-aOrientedCast-3). Its front matter
is the role's Claude keys, then `omitClaudeMd: true`, then the role's `workflow` and `writes` for
the hooks to read. Its body is the role's static block, `render_static_block`'s one composition
(TOOL-dBoundRoles-15): `## Charter` and `render_charter_blocks` for the role
(TOOL-aOrientedCast-16), then `render_role`'s output. The agent file is the `static` carrier of the
role's charter, so `instructions.task-charter` keeps the charter out of every task, as "The handoff
renderer" says, and the checker's R5 measures this whole block against the role's `budget`. The charter blocks are a `### Charter rules` block holding the
practice lines whose tag the role's `rules` key cites, in charter order, then the charter's
`## Facts` section whole, under a `### ` heading, then the role's method slices. Where the playbook kit's
document registry reads, the charter part sits in the envelope of the charter's registry row, level 0,
and the whole body in the agent file's own level-5 envelope (PLAY-dOrderedCharter-5 S1); with no
playbook kit the body renders unranked, the role first and the charter after it, with one
`envelope — unarmed` note, and a registry that does not read refuses the render naming it. `parse_charter` reads only the span between the `gov:playbook` region markers
when the doc holds them, so an adopter's own sections around the region never reach an agent. Inside
it the rule lines are those between the `<!-- gov:practices -->` and `<!-- /gov:practices -->` lines
(PLAY-dOrderedCharter-2), so a tag resolves to its practice line whatever the headings say; a charter
seeded before the markers is read under its numbered first heading until it is reseeded. An
agent started with the charter omitted holds only its system prompt and its task, so a harness that
hands it no handoff would otherwise give it no charter at all; the agent file is the one copy, since
a handoff carries none. A pre-tag (v3.x) charter, with
`## §<n> — ` headings and no rule tag, renders every type with no `## Charter` and prints one note
asking for a reseed; a doc of neither shape refuses.

**The method slices** (TOOL-dFurnishedOrders-8). A role carries no list of whole protocol documents: its
`slices` key names the protocol sections its body cites, each by the section tag `doc.<name>#<seg>` the
playbook kit's `gov_tag.py show` resolves, and `roles_lib.resolve_slices` hands the lines and the text of that tag's
`section` row, so the tag index is the one cutter of a section (TOOL-dFurnishedOrders-29). They render under `### Method slices`, as the policy key `instructions.slices`
says: `handed`, the default, puts each section's text there under
`#### <tag> — <path>:<first line>-<last line>`; `pointer` puts one line per section naming its tag, its path and
its lines. A role with no `slices` renders no such heading. Editing a sliced section, or adding a line above
one, stales every role file that carries it until `python render_agents.py --write` runs, and
`render_agents.py --check` names each. A tag that resolves to no section refuses the render, exit 2, and reds as
R3. With no tag resolver installed, or a document whose kit is not installed here, the render prints one note and
the slice is its tag alone, `not installed:` and why. The first resolve in a fresh clone builds the tag index,
which can take a minute.

Beside the types sits `.claude/roles.json`, the generated index the hooks read: every role
with its `workflow`, `writes`, `agent`, `layer`, `acts-as`, `verifies` and `subject-reads`, `agent: false` roles included,
its `role-sha`, and `harnesses`, the
repo-relative scripts of every workflow whose `driver` is `workflow` that this install holds, an unheld
one printed and left out (TOOL-dBoundRoles-20 S8); a repository role of the composition carries
`origin: repository` and an empty `role-sha`. `role-sha` is
`roles_lib.derive_section_sha` of the `## Role` section `roles_lib.render_role_section` composes, the
one composition `handoff.py render` writes into a handoff and hashes into its marker: the work-order
template's role part under the kit, filled with the rendered role, its `### Drive` lines from the
charter, and the agent file's envelope where the playbook kit's registry ranks it. So a handoff and
its agent type agree exactly when both were rendered from one role text, and the hooks kit's spawn
guard refuses a handoff whose marker's `role-sha` is not the index's, naming both values, and an index
holding none for the type, naming its re-render (TOOL-dBoundRoles-6). The index and every agent file
it names are written by `render_agents.py --write` alone: the hooks kit's write gate refuses a tool
write to them for every writer, the policy kit's `guarded-paths.txt` names them so its commit guard
admits them only as `--write` leaves them with `--check` exiting 0, and a tree whose `.claude/agents/`
keeps a render while its index is gone is refused by both hooks until the index is re-rendered. A role
added to the catalogue renders an agent file no list line names, so its commit is unguarded until the
role's line lands in `guarded-paths.txt`. The kit resolver finds a
harness govkit rendered from its template through that file's `rendered` receipt row, so a kit
landed under its id rather than its home is listed where it sits. A harness the tree does not hold
is listed where the resolver places it. Where a file of its name sits directly inside a directory
under the tool root beside a mark of its kit, the harness's template `<stem>.template<suffix>` or a
`kit.toml` declaring the home its listed path names, its kit holds it where the index does not look:
it prints on a `misplaced` line naming each such file, and `--check` exits 1 (TOOL-dRenderedAnchor-1,
TOOL-dRenderedAnchor-2). The scan reads the disk, never the receipt. A file of its name beside
neither mark is not counted as its kit's, so like no file at all it prints on a `note` line and
refuses nothing.

**Ownership.** The renderer owns the types its catalogue names plus every name the on-disk index
lists, which is the set a previous render wrote. `--write` unlinks an owned type the catalogue no
longer renders and rewrites the index last; it never touches any other file under
`.claude/agents/`, where your own definitions may live. `--check` writes nothing, names every
`missing`, `drift` or `stale` owned path and the remedy, and strips carriage returns from the
on-disk side, so a CRLF checkout of a correct render reads fresh. The adopter's `--check` runs it
beside the Skill's compare as the `roles render wiring` leg, so editing a role, an overlay, a
cited rule line or a carried section without a re-render reds the bar: a rule edit stales exactly
the types whose role cites its tag, and a carried-section edit stales every type.
`--selftest` runs the renderer's arms over a catalogue it builds in a temporary directory and is the
`roles render selftest` leg. Exit 0, 1 on drift or a failed arm, 2 on usage, a library refusal or a
zero-role catalogue.

**Restart.** Claude Code reads its agent registry when a session starts, so a type written, changed
or unlinked is not spawnable as changed by a session started before the write. `--write` prints one
line saying so whenever an agent type moved, and `unchanged` when nothing did. After a re-render or
a pull that moved a type, start a new session before spawning one.

**The CLI floor.** The trim was measured on Claude Code 2.1.292: a type with `omitClaudeMd: true`
reports its own name as `agent_type` in the hook payloads and starts without the governing doc. The
CLI omits it only while a server flag it reads stays on and the caller supplies no user context of
its own, so a later CLI or a flag flip can re-admit the charter silently; the agent-type probe
record in the build that shipped this renderer is the instrument to re-run.

## Adopting

`roles` is in govkit's default selection (TOOL-aOrientedCast-8), so `govkit apply` installs it and
`govkit update --write` installs it where a receipt predates it, printing `default-gained`. It
requires the kickoff kit, whose card writer every `task:` and `card:` input is read from, the
memory-tree kit, whose `.memory-tree.conf` names the memory root and, by `CHARTER`, the governing
doc the roles' rule tags resolve against, and the loop kit, whose `loop.toml` holds each workflow's
build order and step (TOOL-dDeclaredLoop-1).

**A role's `rules` tags.** A tag every v4.x charter template carries outside any `when:` or `kit:`
block is cited bare. A tag a target's charter may lack is cited with a trailing `?` — `spec`, which v4.0
and the first v4.1 template lack — so a charter without it prints a note instead of refusing. `portable`
is cited bare: a `drop_blocks` member `cross-os` cuts only the toolchain section and leaves it
active. Write the tags in charter order, and name a protocol in a body by its name ("the build
method's M6"), never by its file: the checker refuses the file name of any protocol the charter's
Protocols section lists.

- The base role files, the workflow table, the library, the checker, the renderers, the adopter and
  this README are the kit's, overwritten on every update.
- The effort policy `house/policy.toml` is SEEDED: you receive it once and own it afterwards, and an
  update never rewrites it. Your project's rules for a role go in your overlay,
  `.governance/instructions.toml`, as level-5 units selecting the role, written through the overlay's
  door, never in a file of the kit.
- The adopter, `bash adopt-roles.sh --scaffold`, runs at install and again at every update unless
  `GOVKIT_RERENDER=0` declines it. It renders the `/build` Skill, one agent type per agent role
  under `.claude/agents/` and the role index `.claude/roles.json`, the file the role-aware write
  gate and spawn guard arm on. `--check` grades all three and is the `roles render wiring` leg.
- Start a new session after an install or an update that moved an agent type: a running session
  cannot spawn a type written after it started.
- `/build` drives the harnesses `workflows.toml` names, which ship in the `review-harness`
  kit, not a default. Without it the role agents, the handoffs and the gates still work, and the
  catalogue checker, the agent render and `check-wiring.sh` each print a `note` per absent harness,
  which `.claude/roles.json` does not list. The agent render is the one reader that prints `misplaced`, for a harness its kit holds elsewhere
  under the tool root; `check-wiring.sh`'s note names `adopt-roles.sh --check` as the command that
  says which.

With no governing doc at `CHARTER` the adopter renders the Skill alone and exits 3, naming the doc
and the key; the descriptor accepts that exit as `no-governing-doc`, so the install succeeds and no
agent type or role index is written until the doc exists and `--scaffold` runs again.

`check-wiring.sh` reports an install whose render is absent as `UNWIRED  roles`, naming the
`--scaffold` remedy, a missing governing doc by its path and the `CHARTER` key, and a CRLF agent
type or role index on its eol line. Once the render is current its roles arm grades the return
check's `SubagentStop` fragment through the per-fragment grader the scratch arm calls: `ok` where
`.claude/settings.json` dispatches `return-check.sh`, else `UNWIRED  roles` naming the
`settings-merge.py --fragment` remedy. govkit's apply and update merge the landed fragment, as they
merge every kit's; this adopter merges none.

## The repaired fact

A role that reads a fact its work order handed it and finds it false uses the fact it read and says so in its
return (TOOL-dFurnishedOrders-7). It stops with the arm `[return.repair]`, `outcome: contradicted` with `handed`,
`found` and `read`; or it finishes and adds one `establishes` row of the kind `repair` per fact, its text
`handed=<key> · found=<one line> · read=<key>`. `handed` and `read` are fact keys of the three forms
`roles_lib.derive_fact_key` writes, and `found` is one line free of ` · ` and ` → `. `roles_lib.parse_repair_line`
is the one reader of that text, and the return check refuses a malformed one, naming the row and the field. Such a
table's `row-kind`, `row-text` and `note` render as one more line under its arm.

`handoff.py route-repair --return <file> --build <slug>` prints one JSON line per repair: its `actor`, `route`,
`reoffer`, `producer`, `family`, `handed` and `read` keys. The policy key `roles.on-contradiction` names the actor,
`roles_lib.derive_repair_route`, and the refusal's own table answers its route: `repair-and-record` asks the producing
build, `return` goes back to the producing item, or to the driver where the work order names none, and `ask` goes to
the owner. The producing build is the one whose folder the `handed` key's path lies under, else the work order's
own; a key naming a slug with no build README is refused before anything is written. With `--row <n> --id <ask id> --filed <date>` it prints instead the three backlog rows the unattended driver's
`--repaired` files for that repair, rendered by the memory-tree kit's `backlog.py render --json`. The verb writes
nothing.

Until the producer's record is fixed, every work order that cuts the fact carries the repair
(TOOL-dFurnishedOrders-14). `render` reads the asks once through the memory-tree kit's `gen_build_index.py --asks
--json` and hands each repair with the first fact it covers. An excerpt whose key is the repaired one is replaced by the
finding, under its own heading. A wider excerpt at the same blob, and a record handed whole, keep their text and are
followed by a `### repair:<ask id>` block. The block's fact line is keyed by the ask's last `read=` key and always
`claimed`, with ` stale=<path>@<blob12>` where that source moved since, or `@absent`; its body is `handed <key> · found
<line> · ask <id>`. The spawn guard holds such a line to the blob its `stale=` names, so an open repair does not refuse
every spawn. The carry ends when the ask is CLOSED or WONTDO. A verb that does not answer carries nothing and
leaves one `repairs unread:` note. `facts`, and so the unit harness that takes its output, carries no repair.

## Who answers an owner question

`python handoff.py owner-question --kind <kind> [--build <slug>] [--session <sid>] [--since <utc>]` prints `<answer> ·
<source>`: `run.on-owner-question`'s answer while the owner is away, `owner` while he attends, `roles_lib.derive_attended`'s
reading. With `--since`, the run's start as `YYYY-MM-DDTHH:MM:SSZ`, he attends only by a turn after the run started, never by
the prompt that launched it, unless the `attendance` value in force adds `ask-live`; a value of another shape exits 2.
With `--build` and no `--since`, `handoff.read_run_start` takes the start from `lease-utc` of that build's `RUN.md`, only while its
phase is neither held, landing nor terminal and its `session` is the one that asks; nothing checks that such a run is running.

## The `/build` Skill

`bash adopt-roles.sh --scaffold | --check` renders `SKILL.template.md` into
`.claude/skills/build/SKILL.md`, the router for a build the owner asked, in words he typed, to attend
(KICK-aOrientedCast-2, TOOL-aProppedDoor-4). It opens the build's run held, with the unattended kit's
`--open-build <slug> --attended`, and hands the build to `run.py` once his own record is there. Only for
a build with no run, where none can open, does it ask for the owner's go and for his ask before a merge or a
push. It walks this catalogue's workflows in the loop definition's order and points at the carriers
`/unattended` already follows (the build method, the verbs guide, the two build harnesses, in their attended
mode for a build with no run, the review harness) instead of restating them; every agent it orders is spawned from a `handoff.py render` and every harness call carries `handoff.py harness-args` and
`handoff.py stage-efforts <workflow> --model <id>`. Its Stage 1 is the driver's one orientation step
(TOOL-dBoundRoles-12 S4): an orientation scout's `placed` return is recorded with the loop kit's `placement.py
place --request <content key> --return <file>`, then `placement.py check --request <content key>`. A `refused`
return goes through `handoff.py route-refusal --return <file>`, and the scout is spawned again only on a `self`
route, a malformed return or a refusal of either command.

`route-refusal` writes one thing. A return whose `breaker` reads `open`, the field the runtime kit's refusal breaker
adds to the refusal it writes, ended its act, so the door draws one `re-dispatch` on the rework budget of the build
the answered work order's marker names, through the loop kit's `budget.py draw`, and its line closes
`draw none · budget drawn`, or `draw none · budget exhausted` once that budget is spent
(TOOL-dWellOiledMachine-1006). Run it once per return: each run draws. A draw it cannot make exits 2 and prints no
route.

The render substitutes three tokens literally: `{{KIT_DIR}}` and `{{TOOL_ROOT}}`, derived by the
same `.git` walk the unattended adopter uses, and `{{MEMORY_ROOT}}`, read from `.memory-tree.conf`.
An empty derivation, an absent conf or a blank key exits 2; a `{{` surviving the render exits 1
naming its line.

Before the plain `{{TOOL_ROOT}}` substitution, each `{{TOOL_ROOT}}<home>/<file>` citation that
`roles_lib.resolve_cited_paths` holds is replaced by the path it resolves, one whole citation at a
time, so a held citation never rewrites a longer one it prefixes (TOOL-dRenderedAnchor-2,
TOOL-dRenderedAnchor-3). Only a `workflow`-driver harness of the workflow table resolves through the
role index's call, from the tool root, so the Skill names each harness where the role index lists
it, a kit govkit landed under its id behind a `rendered` receipt row included. Every other
citation, the merge bar's among them, resolves from the roles kit directory, the call
`derive_kit_paths` makes: a receipt row can place it, and its probes stop at `<tool root>/<home>/`,
so at a prefixed install an adopter's file at the repository root is never named. The plain
substitution answers a citation neither call holds. In this repository every citation is held at
`<tool root>/<home>/`, so the render is unchanged. The
answer reads the disk at render time: `apply` runs the adopter before the harnesses are rendered, so
a first install names the plain path, `--check` reads the Skill out of sync, and the next
`--scaffold`, which `govkit update` runs, corrects it. A failed citation pass exits 2.

The render also BINDS the Skill's stages to the loop definition, the loop kit's `loop.toml`, read
through `roles_lib.read_workflow_order` (TOOL-dDeclaredLoop-1): each `## Stage <n> — <workflow>`
heading must name a workflow whose `order` there is `<n>`, the headings ascend strictly, and every
workflow of order 1 or more is named by exactly one heading. A disagreement exits 1 naming the
heading and the entry; no loop kit, a definition that does not read, or one placing zero workflows
exits 2. `--check`
renders in memory and byte-compares with the file on disk, carriage returns stripped from both, so
it grades exactly what `--scaffold` would write.

**Restart.** Whether a running session lists a Skill written after it started is unverified on this
CLI. `--scaffold` prints one line saying so when it creates the file: start a new session before
invoking `/build`.

## The checker

`python check_roles.py [--root <dir>] [--write]`, run as the `roles catalogue` gate leg. It grades
the role files, the overlays and the workflow table against each other in both directions, and every
`rules` tag against the practice tags of the governing doc, which it locates through the
memory-tree conf's `CHARTER` key; a body or an overlay spelling a protocol's file name reds as R5 or
R10, and a `slices` entry that is no section tag, resolves to no section or is named twice as R3. R5 also
measures every role's whole static block, `render_static_block`'s bytes with its
`## Charter`, its granted gate legs and its registry envelopes, against the role's `budget`
front-matter key, the byte ceiling a role file declares, `agent: false` roles included; a role with no
`budget` reds by name, and the `role-body` cap's `budgets.enforce` mode makes a breach a defect or a
`BUDGET WARN` line (TOOL-dBoundRoles-15). Under `warn`, R5's growth rule still reds a role over its budget
whose source the repository owns and grew since the compare base, the memory-tree kit's
`resolve_compare_base` reached through the loop kit and read once, which is why the leg declares `reads.base`
(TOOL-dFreeFlow-14 S5, TOOL-dFurnishedOrders-42 S7). The source
is measured at the base and in the tree with its front matter's `budget` key left out and carriage returns
removed, so a raised budget is never growth, and a body line opening `budget:` counts; the defect names both
byte counts and the base. The install receipt `.governance/install.json` decides ownership: the repository owns
every role source where the receipt's `mode` is `source`, as gov's is, and otherwise a source whose receipt row
has the role `adopter-owned` or the evidence `unattributed`, since that row records the adopter's own bytes
(TOOL-dGradedGrowth-11), or whose bytes differ from the ones its row records, line endings apart. The base is read
from the repository at `--root`, whatever `GIT_DIR` the run inherits. So an install or update of the kit is never a
growth defect, and a role file the base lacks beside a roles kit it holds grew from 0. Everywhere else the
`BUDGET WARN` line stays and adds `growth not graded: ` with one of seven reasons, asked in this order
(TOOL-dGradedGrowth-1):

1. the source lies outside the repository at `--root`;
2. no install receipt reads, so no record says who owns the source;
3. the receipt records no bytes for the source;
4. the source is kit-owned, its bytes the ones the receipt records;
5. the compare base does not resolve, in `resolve_compare_base`'s words, such as no remote, or in the loop kit's
   where that kit or the memory-tree kit does not load;
6. the base holds no roles kit, its `roles_lib.py` not where this one is;
7. a git call failed at the base, with git's first line, or passed its bound.

Two files an adopter edited read as kit-owned until their next edit. An update merged into one re-stamps its row.
An adoption can also record a local edit as gov's: the file was adopted with `--pin`, or while the edit was
unstaged. The playbook kit's load-set check reads the same `budget`. A role called mandatory under a workflow whose `enforced-by` names no hook script, without an
`unenforced — <why>` clause, reds as R13, as does a `never` entry naming no enforcer, a script no
kit holds or a leg the manifest lacks; a writer role whose `output` lacks its class's folder reds
as R14. The workflow table is joined with the loop definition by workflow name, both ways, as R6: a
workflow's build order and step are that definition's, so a `stage` or `step` key in the table reds
as unknown (TOOL-dDeclaredLoop-1).
A `workflow` driver declares its stages as ordered `[[workflow.stages]]` rows, each naming its `key`,
`role`, `fan`, `cap`, `effort`, `receives` and `returns` (TOOL-dBoundRoles-22), graded as R9: a key
outside its pattern or repeated, a role the entry does not list, a fan or cap below 1, an effort
outside the five levels, a row kind outside the loop kit's set, and a `cap` above
`runtime.agents-in-flight`, the policy key read once per run. Where the loop kit prints no row kinds
the lists are graded by the `seg` shape with one note, and with no policy kit the cap arm prints one
note calling it unarmed; the summary counts the rows and names the limit they were graded against.
Each entry's shape is graded as R9 too, as "The workflow shapes" says.
A stand-in declaration and the owner's waiver rows are joined as R15, under "Standing in for
a role". Work orders and returns are graded as R16 (TOOL-dBoundRoles-17): a work order, a file under
a build's `prompts/` named as `handoff.py render` names one, whose marker is absent or carries no
`item=`; a `research` record under a build's `build/` naming exactly one work order's file name, with
no `**Answers:**` line, one naming another path, or one whose `task-sha` is not that work order's
marker's. The paths `<MEMORY_ROOT>/project/work-order-legacy.txt` lists, exact paths, are skipped; a
row that no longer offends is counted stale and never red. That home is seeded once, absent-only, by
the memory-tree kit's `legacy_ledger.py seed --home <home> -- python check_roles.py --legacy-rows
--out {out}`, which `adopt-roles.sh --scaffold` runs; `--legacy-rows` stamps HEAD's full sha on the
home's `#` header. With no home, one `roles: note: R16 unarmed` line names that command and nothing
is graded. A policy key a role cites is graded as R17 (TOOL-dFreeFlow-13): a key of the policy kit's
catalogue, read through `read_register_field` as R2 reads the layer register, that gov's own text of the role,
its body and closing sections, holds in backticks is a citation. It is red when `roles_lib.HANDED_POLICY_KEYS`
does not hold the key, so `handoff.py render` does not hand it; when a held workflow harness whose stage row
maps to the role never spells it; and when a member of the tuple names no catalogue key, or none any role file
gov ships cites, one the repository excludes included. A key an overlay unit's text cites is a note and never a
defect (TOOL-dGradedGrowth-2): one `roles: note:` line per unit and key names the unit's tag and each route that
spawns the role without handing the value, so the unit states the value itself; it counts in no total. With no
catalogue, one `roles: note: R17 unarmed` line and nothing graded; the summary counts gov's citations and the
routes. R17 grades spelling, not that a harness hands the value, and sees no route beside the render and the
stage rows, such as the build Skill's steps. The brief's sub-heads are graded as R18 (TOOL-dTwinnedHeads-1):
the ones the kickoff checker's `--brief-skeleton` prints under `## The brief` are joined, ignoring case, with
the `brief` family of `roles_lib.READ_FAMILIES`, and `prompt` with the `## The prompt` section. It is red when a
sub-head is no key and `roles_lib.UNHANDED_BRIEF_HEADS` does not declare it with a reason; when a key has no
sub-head, or no role file gov ships names it in its `reads`; and when a declaration has a blank reason, names a
sub-head the skeleton does not write, or names a key the family holds. A `### Prompt` sub-head is refused whatever is
declared, and a declaration of it is a defect, since `prompt` is read from `## The prompt`: the remedy for each is
to remove it. A checker that fails, does not answer in its bound or prints no sub-head is one defect. With no
kickoff checker or no bash, one `roles: note: R18 unarmed` line and nothing graded; the summary
counts the sub-heads, the keys and the declarations. R18 does not see a new `## ` section, whether a declared reason is true, or whether the right roles read a key. A role file gov ships that writes `product` and does not name `close_pass.py`, or
names it where the kit holds none, is red as R19 (TOOL-aStraightErrand-1); the summary counts the roles graded, and none is an unarmed note. The checker prints one line per defect naming the file and the rule (the rules are listed in its
header, with what it does not check), then a summary of every count it graded, the charter's shape among
them. Exit 0 clean, 1 on a defect or an empty catalogue (DEAD PROBE), 2 when the conf, its
`CHARTER` or its `MEMORY_ROOT` is missing, or the doc is no charter this kit reads. `--write` re-renders the region below from the table and the front matter, and nothing
else; the check compares the two on every run.

THE COMPOSITION (TOOL-dBoundRoles-20). From R2 on the checker grades the role and workflow kinds as
`roles_lib.build_roles` and `build_workflows` compose them: these files with the overlay's
`[[role]]` and `[[workflow]]` rows, `.governance/instructions.toml` at HEAD, through the playbook kit's
`overlay_rows.py compose`, which the loop kit's `composition.read_composition_at` runs. Each kind's row
schema sits beside this file, `role-row-schema.toml` and `workflow-schema.toml`; R2 joins the first to
`role-schema.toml` key for key, and R6 the second to the entry keys. No closed set of workflow names or
role slots sits in the checker: R6 refuses a missing gov entry through the loop definition's own rows.
A repository row is graded by every field rule, its body arms aside, and the region below renders gov's
own table and roles alone. `render_agents.py` lists a repository role in `.claude/roles.json` with
`origin: repository` and renders no agent type for it, and `handoff.py` reads the same composition.
`--check-actor-patch <file>` and `--scenario-rows <file>` are the checker's two composed verbs, for the
loop kit's item check and for a build's scenario rows; the help page on roles, its section "Adding
your own role or workflow", is the adopter's account.

## The workflow shapes

Each entry that lists a role declares its whole execution shape (TOOL-dBoundRoles-16): its `kind`, its
`checklist` and its `orientation`, and optionally its `merge`, its `twin` rule and, on a `twin` entry,
`of`, the entry it runs twice. The five kinds are `[[kind]]` rows above the first entry of
`workflows.toml`, each holding the `fan`, `cap`, `merge` and `twin` its entries and their stage rows
default to:

- `single`, one agent; `per-unit`, one agent per unit, up to the bound; `panel`, finders, verifier
  batches and one synthesizer, merged `synth` and twinned by the policy key `review.twin`; `twin`,
  two runs of the entry `of` names, merged `defect-map`; and `experiment`, variants over frozen
  cases, scored, whose fan and cap are its entry's `[workflow.experiment]` table's `fan`.
- A stage row may omit `fan` and `cap`, and carry its own `kind` where it differs from its entry's,
  as `spec-write`'s three audit rows are `panel` inside a `per-unit` entry.
  `roles_lib.derive_stage_rows(entry, kinds)` is the one place a default is applied, over the map
  `roles_lib.load_workflow_kinds` reads, and `derive_stage_map` reads its output.
- Every kind's `cap` is at or under `runtime.agents-in-flight`, graded once at its `[[kind]]` row, and
  a cap a row sets is graded at the row. No harness reads the rows yet: `panel`'s 5 is
  `tier2-review`'s `MAX_VERIFIERS`, and `per-unit`'s 5 sits at or under `SPEC_WRITERS`, the agent
  limit's render.
- `checklist` and `orientation` are `none` or the tag of an instruction unit; R9 joins each tag to a
  unit the playbook kit's `read_units` reads, and prints one note calling the join unarmed where that
  kit does not resolve. This kit's `instructions.toml` holds the units gov's entries name:
  `unit.orient.producer`, `unit.orient.verifier-cold`, `unit.orient.reader`,
  `unit.checklist.for-paths`, `unit.checklist.for-diff` and the build entry's `unit.checklist.named`.
- An `experiment` entry carries a `[workflow.experiment]` table, refused on any other: `cases`, a
  tracked file; `variants`, distinct words; `fan`, from 1 to the agent limit; exactly one of
  `scorer`, an `INSTANCES` key of the workflows kit's `replay_scorer.py` (a note where that kit does
  not resolve), and `judge`, a tracked label-key file; and `reruns`, keyed `<variant>.<level>`, each
  variant at least once. Gov ships no experiment entry.

`core.py new workflow` writes `kind = "single"`, with `checklist` and `orientation` at `none`, where
its `--roles` lists a slot, and none of the three where it lists none, as `bookkeeping` carries
none. The summary counts the entries per kind and the unit tags resolved. What R9 does not check
here: what a merge or a twin does, which the harnesses own; that a listed role of a stage-less entry
declares the entry's kind, since R9 grades a role's kind per stage row; and the policy value a `twin`
key holds.

<!-- gen:roles-catalogue -->
**Workflows**, from `workflows.toml`:

| name | driver | harness | roles | stages | enforced-by | trigger | kind | checklist | orientation | merge | twin | of | experiment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orient | agent | /session-kickoff | gov-orienter | — | manifest-check.sh --card --append | once per session, at session start, in a sidechain, before the first work-unit is opened | single | none | unit.orient.reader | — | — | — | — |
| reuse | agent | none | gov-reuse-scout | — | memory-hygiene check 32 grades the seams record the scout returns | before a new behaviour is designed, when kickoff asks for a scout | single | none | unit.orient.reader | — | — | — | — |
| spec-write | workflow | {prefix}/workflows/unattended-build.js | gov-spec-writer, gov-builder, gov-reviewer, gov-skeptic, gov-synthesizer | specWriter → gov-spec-writer, disposal → gov-spec-writer, builder → gov-builder, specFinder → gov-reviewer, skeptic → gov-skeptic, synthesis → gov-synthesizer | scratch-guard.js role arm | once per build, after orientation, for every unit whose spec is missing or thin | per-unit | unit.checklist.for-paths | unit.orient.producer | — | — | — | — |
| spec-review | workflow | {prefix}/workflows/tier2-review.js | gov-reviewer, gov-skeptic, gov-synthesizer | specFinder → gov-reviewer, skeptic → gov-skeptic, synthesis → gov-synthesizer | spawn-guard.js spawn guard, on the build harness's Workflow call whose roles carry the audit's review keys | after the spec set is written, where the build or its project declares a spec audit | panel | none | unit.orient.verifier-cold | — | — | — | — |
| build | workflow | {prefix}/workflows/unattended-unit.js | gov-builder | builder → gov-builder | scratch-guard.js role arm, routed commits name a specced unit | once per unit, in stage order, after its spec is READY | per-unit | unit.checklist.named | unit.orient.producer | — | — | — | — |
| closing-review | workflow | {prefix}/workflows/tier2-review.js | gov-reviewer, gov-skeptic, gov-synthesizer | diffFinder → gov-reviewer, skeptic → gov-skeptic, synthesis → gov-synthesizer | spawn-guard.js spawn guard | once per build, after the last unit is terminal, over the cumulative diff | panel | unit.checklist.for-diff | unit.orient.verifier-cold | — | — | — | — |
| gate-bar | program | bash {prefix}/run-gates/run-gates.sh | gov-tester | — | the pre-push hook | once, after the closing review, at the close or the push boundary | single | unit.checklist.for-diff | unit.orient.verifier-cold | — | — | — | — |
| research | workflow | {prefix}/workflows/experiment.js | gov-researcher | researcher → gov-researcher | spawn-guard.js spawn guard | any time a design must choose between candidates that no existing seam decides | single | none | unit.orient.reader | — | — | — | — |
| handoff | program | python {prefix}/roles/handoff.py render | gov-prompt-writer | — | none — a session-to-session message is no tool call the spawn guard sees | any time work passes to another session of this repository | single | none | unit.orient.reader | — | — | — | — |
| bookkeeping | main-loop | none | — | — | memory hygiene | any time a record, an index or the run state is updated | — | — | — | — | — | — | — |
| plan | workflow | {prefix}/workflows/plan-streams.js | gov-planner | planner → gov-planner | spawn-guard.js spawn guard | any time a build's plan is drafted, judged or recorded, before its specs are written | single | unit.checklist.for-paths | unit.orient.producer | — | — | — | — |
| design | agent | none | gov-architect | — | spawn-guard.js spawn guard | any time a build's scope is inventoried or decomposed into units, before its specs are written | single | unit.checklist.for-paths | unit.orient.producer | — | — | — | — |

**Roles**, from `agents/*.agent.md`:

| role | workflow | writes | reads | rules | agent | return |
|---|---|---|---|---|---|---|
| `gov-architect` | design | records | field.input.question, field.input.spec?, field.brief.goal?, field.brief.non-goals?, field.brief.limitations?, field.task.reuse? | yagni, reuse, core, derive, verify, small, memory | true | outcome:inventoried\|decomposed\|fact-fork\|goal-fork, record:path?, reason:text |
| `gov-builder` | build | product | field.input.spec, field.card.route?, field.brief.non-goals?, field.brief.limitations?, field.upstream.rows? | yagni, reuse, core, derive, verify, gate, docs, security, portable, tools | true | outcome:committed\|returned, commit:sha?, why:text?, checks:list, deviations:list? |
| `gov-orienter` | orient | none | field.input.question, field.input.prompt? | small, ids, memory, tokens, tools | true | outcome:oriented\|placed, card:text?, disposition:text?, build:text?, breakpoint:text?, playbook:text?, reason:text?, evidence:text?, observations:text?, scenarios:text?, facts:text? |
| `gov-planner` | plan | records | field.input.question, field.brief.goal?, field.brief.non-goals?, field.brief.limitations?, field.card.route? | yagni, reuse, derive, verify, memory | true | outcome:select\|defer\|retire\|refuse\|drafted\|research\|owner-question\|review\|no-review\|grouped, record:path?, reason:text |
| `gov-prompt-writer` | handoff | none | field.input.question, field.input.work-order, field.input.spec-drift? | small, ids, tokens | true | outcome:framed, job:text?, open:text?, population:text?, added:text?, nostop:text?, spawn:text?, description:text?, tasks:list? |
| `gov-researcher` | research | none | field.input.question, field.brief.goal?, field.brief.non-goals?, field.brief.limitations? | reuse, verify, class, memory | true | outcome:picked\|none, candidates:list, pick:text?, reason:text |
| `gov-reuse-scout` | reuse | none | field.input.question, field.task.in?, field.card.reuse? | reuse | true | outcome:seam\|none-fits, matches:text, index:text, seam:path?, evidence:text |
| `gov-reviewer` | closing-review | none | field.input.spec?, field.input.diff?, field.brief.goal?, field.brief.non-goals?, field.brief.limitations? | spec?, verify, gate, class, docs, left-shift, security, risk, portable | true | outcome:findings\|clean, findings:list |
| `gov-skeptic` | closing-review | none | field.input.diff?, field.input.spec? | verify, class, risk | true | outcome:judged, verdicts:list |
| `gov-spec-writer` | spec-write | spec | field.brief.prompt, field.brief.goal, field.brief.items, field.brief.acceptance, field.brief.gates, field.brief.non-goals, field.brief.limitations?, field.input.spec?, field.task.reuse?, field.card.route? | yagni, reuse, core, contract, derive, one-fact, spec?, verify, gate, class, small, docs, security | true | outcome:done, authored:list, alreadyPresent:list, refused:list, summary:text |
| `gov-synthesizer` | closing-review | review | field.input.diff?, field.input.spec? | left-shift, risk, signal | true | outcome:reported, report:path, items:list |
| `gov-tester` | gate-bar | none | field.input.spec, field.input.diff?, field.input.question? | verify, spec, gate, class, risk | true | outcome:code-miss\|spec-wrong\|answered\|designed\|judged, evidence:text, answer:text?, method:text?, losing:text? |

<!-- /gen:roles-catalogue -->
