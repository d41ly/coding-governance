<!-- gov:kit loop@1.30 -->
# loop — the loop's definition: the gov steps, and where each workflow sits in them

A governed build runs one loop: Plan, Design, Build, Test, Deploy. This kit is where that loop is
written down. `loop.toml` holds it as data, `loop_lib.py` is its one reader, and every other kit that
needs a step or a workflow's place asks the reader. The roles kit keeps WHO does the work, its role
files and its workflow table; this kit holds WHAT runs and in which step. Contract: TOOL-dDeclaredLoop-1.

## The definition, `loop.toml`

One `[[step]]` row per gov step, in the loop's order:

| key | what it holds |
|---|---|
| `tag` | the step's tag, `step.plan` to `step.deploy`, a member of the `step` namespace |
| `order` | its place in the loop, counted from 1 |
| `state` | the build state a build holds while it is in the step |
| `exit` | the step's exit item, a tag of the `item` namespace |

One `[[workflow]]` row per workflow of the roles kit's `workflows.toml`:

| key | what it holds |
|---|---|
| `name` | the roles workflow, the join key |
| `order` | its build order, 0 for an any-time workflow; the `## Stage <n>` number in the `/build` Skill |
| `step` | the step its work sits in, a `[[step]]` tag, or `none` |
| `reach` | optional, `entry` or `review`: the word its work orders load practices under |

A workflow's `step` says where its work sits in the loop. Its reach word says which reach of each
practice its work orders carry: the row's `reach` where it has one, else the last segment of its
`step`, else `none`. The two differ on three rows: `orient` serves no gov step and loads the `entry`
reach, and the two review workflows sit in Design and Build and load the `review` reach.

## The disposition set

`[dispositions]` holds the one closed disposition set, the words a placing item returns for a
request: `continue`, `amend`, `new`, `patch`, `repeat`, `unit`, `breakpoint`, `ask` and `none`. Its
`set` is a non-empty array of single words, none given twice. Contract: TOOL-dDeclaredLoop-16.

One `[[disposition-alias]]` row per legacy word that means a member. A row's `word` is no member and
no earlier row's word, and its `means` is a member:

| `word` | `means` | why |
|---|---|---|
| `attach` | `amend` | attaching a request to a live build is its re-entry at Design |
| `defer` | `ask` | a deferred request is filed as an ask |
| `refuse-as-duplicate` | `continue` | a duplicate is re-placed onto the matched build, which carries on |

An alias hides a legacy word behind a member, so a writer resolves the word before it writes: a
record carries a member, and the join below reads the word as written.

Three vocabularies look like this set and are not it:

- the review round's exit, `fold` or `promote`: `REVIEW_DISPOSITIONS` in the unattended kit's driver;
- the per-finding report grammar of a review record: `class:`, `new:`, `gate:` and `none`;
- triage's verdicts, `select`, `defer`, `retire` and `refuse`, which move a build in planning to one
  of its terminal states. Triage's `defer` is that verdict; the alias `defer` above is Plan's draft
  word for a request filed as an ask.

**The owner's disposition record.** An owner's answer to a held item is a `disposition` record in the
build's `build/` folder, written through the memory-tree kit's door, `build_records.py new
disposition`. It carries one word, and which words are legal is the disposed item's: an `[[item]]`
row declaring `outcomes = "dispositions"` takes the set above, and any other row lists its own, such
as `ratified` and `rejected`. `check_disposition_record` is that join. It answers `None` for an item
the definition does not declare, which a caller prints as `unarmed`.

## The mail kinds

`[mail]` holds the mailbox's one closed kind set (KICK-dKeptSession-5 S3), the words a message's `kind`
may be: `confirm-request`, `confirmed`, `changed`, `overlap`, `takeover`, `landed`, `question`,
`answer`, `ack`, `intake`, `withdrawn` and `superseded`. `check_loop` grades its `kinds` where the table
is present as it grades the disposition set: an empty list, a word given twice or one outside a tag
segment's shape refuses the definition. `read_mail_kinds` returns the members, LoopError where the
table is absent, and `loop_lib.py --mail-kinds` prints one per line, exit 0, or `loop: <why>`, exit 1.
The unattended kit's `--mail post` runs that verb and refuses any other kind before it writes; the
`mail-kinds-repeated` plant holds the grade. An `answer` or an `ack` is a reply: it decides another
message's state and never waits itself.

## The attendance rows

`[[attendance]]` declares what each value of the `attendance` policy key adds (KICK-dKeptSession-17),
one row per value, its keys exactly `value` and `adds`: `unattended` adds nothing; `announce` adds
`announce` and `ask-live`; `confirm-steps` adds those and `confirm-step-exit`; `confirm-acts` adds those
and `confirm-before-act`. Every member is one of `ATTENDANCE_INTERACTIONS`, the closed set of the
owner's interactions typed in `loop_lib.py` and never in the definition, so a definition cannot widen
what attendance may do: no member names an item, an actor, the driver or a binding.
`check_attendance_rows` prints one `loop: attendance <value> · adds <members|none>` line per row and
refuses a table that is no array of tables, a row with no value, a key but `value` and `adds`, an
`adds` that is no list of strings, a member outside the set and a value given twice; `--check` runs it
after the probe lines. `read_attendance` returns `{value: adds}` once the rows hold.

`breakpoints.py` reads the key beside `autonomy` and hands the rows and the role items' tags to
`derive_breakpoints`: `confirm-step-exit` places an owner gate at each step's `exit` item and
`confirm-before-act` one before each item whose actor is a role, cause `attendance`, a position
`autonomy` already gates keeping its gate, and a value no row declares refuses the list. Each gate so
placed, one `autonomy` placed there first included, is held until the owner's confirmation of its tag in this
run, which `read_confirmation` reads from the runtime kit's `lifecycle.py attendance --confirms`; a disposition
record, which any session can write, releases it no longer (TOOL-aProppedDoor-3). `list` names those still held
on one `breakpoints: confirm · <tags>` line. Under an attended value
`list` ends with `breakpoints: attendance · <value> · adds <members>`, a member whose mechanism is unbuilt named a
stand-in for the build that owes it; none is one now. `ask-live` answers the unattended driver's `write_owner_hold`,
which holds an owner question raised while the owner attends and asks it live (TOOL-dFurnishedOrders-16); `announce` answers `step.py`, the runtime kit's `step —` announcement (TOOL-dWellOiledMachine-26). The plants `attendance-actor`,
`attendance-member` and `attendance-twice` of `loop_lib.py`, and `attendance-values`,
`attendance-missing`, `attendance-plan` and `attendance-confirm` of `breakpoints.py`, hold both halves.

## The item programs

Each gov step is a program of items (TOOL-dDeclaredLoop-12): one `[[item]]` row per item, after every
table above, transcribed from the flow-steps record's five step tables.

| key | what it holds |
|---|---|
| `tag` | `item.<step>.<name>`, a member of the `item` namespace; `item.review.<name>` for the review program's |
| `step` | the `[[step]]` tag its tag opens; `none` for an `item.review.<name>` tag, whose program sits in no step |
| `actor` | `<kind>:<name>`, one actor of one kind in `ACTOR_KINDS`, or the bare `executor` or `owner`; a role's name is its role file's stem |
| `needs` | the items it waits for: each entry a tag, or a list of tags any one of which meets it; `[]` for none |
| `inputs` | `<layer tag>:<what it reads>`, the layer a tag of the playbook kit's `layers.toml` |
| `allowance` | what it may write |
| `returns` | its return template, the record kind it writes |
| `outcomes` | its closed outcome set, a list of words, or `"dispositions"` for the set above |
| `witness` | `{ class, by }`, as a step's |
| `owner` | the build that owns it |
| `routes` | an inline table, one target per outcome: a declared item, `transition`, or `stand-in:{prefix}/<home>/<file>` |
| `script` | optional, the harness script the item's act calls, a path from the repository top |
| `allow` | optional, the shell commands that act may run from its main loop, a list of permission-rule entries |

**The launch keys** (TOOL-dWellOiledMachine-1001). `script` and `allow` travel two routes from the one composed
row. `derive_composed_declaration` passes both to the roles kit, whose work order shows them as `### script` and
`### allow`; `position.py`'s `derive_frontier` puts each on the item's entry where the row declares it, `next`
included, which the runtime kit hands the act's named call, the one place they are enforced. No gov row carries
either, so every act's shell list is empty. `check_item_declarations` grades their shape alone: that a script
exists is the named call's, and how far a rule reaches is nobody's. The same object carries the row's `map` and
`unfolds`, null where it has none, which the roles kit reads for the order's `### map` slot (TOOL-dFurnishedOrders-12).

**The actor and the role defaults** (TOOL-dDeclaredLoop-9). `check_item_declarations(items, roles,
why)` grades each row's actor: one string fullmatching `ACTOR_FORM`, `<kind>:<name>`, its kind in
`ACTOR_KINDS` (`role`, `command`, `executor`, `hook`, `owner`), or the bare `executor` or `owner`; a
list, a comma, whitespace or a second colon is refused, naming the item and the value. A non-role
item carries a non-empty `inputs`, `allowance` and `returns`. A `role:<slot>` item's slot is a role
file's stem under the roles kit's `agents/`, such as `gov-builder`, and `resolve_item_declaration`
gives its absent `inputs` the role's `reads` split on commas, its absent `allowance` the role's
`writes` and its absent `returns` the role's `return`, its typed return template (TOOL-dBoundRoles-2),
naming each field's source. The catalogue is
`read_role_defaults(kit_dir)`: the roles kit found by `resolve_kit_dir` from this directory, its
`roles_lib` imported inside the function and `load_roles` of that directory returned, or None and
why; handed a repository's root it returns that repository's composed roles instead. A role item's explicit field equal to its role's is refused as a copy, and its explicit
`allowance` may only be `none`, a narrowing: the role item's write set is its role's or nothing. A
slot the catalogue lacks prints `pending`; where the roles kit does not resolve, every role item
prints `unarmed`. Neither is a refusal, neither is green, and both are counted. The descriptor
declares no edge to the roles kit, which requires this one. Every item's `witness` is graded by
`check_witness_classes` after the steps', and joins the actor list as a step's does.

A role actor's absent `inputs`, `allowance` and `returns` are its role's. A `needs` phrase in the
step tables naming no item, such as "a select", is the any-of list of the items routing into the row;
a need on an item outside the five programs is left to the unit declaring that program. A route into
a later build names today's stand-in under `{prefix}`, which keeps the row clear of the install-prefix
ban. `routes` is inline, never an `[item.routes]` table, so the tag index reads one span per row.

`check_program(data, where, layers)` grades the rows as one needs graph, an any-of entry an edge to
each of its tags. A tag `item.review.<name>` is the breakpoint program's (TOOL-dDeclaredLoop-50), a
tag `item.probe.<name>` the probe program's (TOOL-dPlacedRequest-7), a tag `item.entry.<name>` the
entry program's, the flow's router before any step (TOOL-dPlacedRequest-3), and a tag `item.adopt.<name>`
the adopt program's, the core's own `adopt` command (TOOL-dLinkedLibrary-8), each segment one of
`PROGRAM_SEGMENTS`: its `step` is `NO_STEP`, `none`, and any other step on it is refused, while `none`
on a gov step's row stays refused. A tag `item.kits.<name>` is the distribution's (DEPL-dShippedRelease-10):
its `step` is `none`, and it sits in the `kits` program, as `item.kits.cut`, a release's tag, and `item.kits.notes-review`,
the deployer's reading of that release's notes, do (DEPL-dShippedRelease-3), and `item.kits.currency` and `item.kits.adopters`, the
two watches of an install's currency (DEPL-dShippedRelease-7), and `item.kits.offer`, an update left on an adopter's own remote
(DEPL-dShippedRelease-16), and `item.kits.install` and `item.kits.update`, the kits put into a repository and moved to a release, each with
`-attended` after it for the owner's own run of what it leaves (DEPL-dShippedRelease-17), or a gov step, and it sits in that step alone, as
`item.kits.version`, the lander's version mint, sits in `step.test`; a row naming neither is refused, the
plant `kits-no-step`. A tag `item.release.<name>` is the release program's (DEPL-dShippedRelease-15), a landed commit's
way through a project's environments, which outlives its build and so holds no step. A program with no step has no exit item,
so an `item.adopt.` row, an `item.release.` row, or an `item.kits.` row at step `none`, may route an outcome to `ROUTE_END`, `end`, and `end` on any other row is refused
naming the row, the plant `end-on-kits-step` among them; the plants `adopt-need`, an adopt row needing an undeclared item, and `end-on-step`,
`end` on a step's row, each stage a row the check refuses. It refuses a tag opening no `item.<step>.` of a gov step or a `step` other than
that one, a tag declared twice, a need naming no declared item, and a needs cycle, each cycle named
once and a self-need a cycle of one. Per item it refuses an outcome set `derive_outcome_set` refuses,
empty or with a word twice; routes that are not exactly the outcomes; a target that is no declared
item, `transition` or a stand-in; and, where `layers` is not `None`, an input whose text before its
first `:` is no layer tag. Each `[[step]]` row's `exit` must be a declared item of that step. It
returns `{step tag: [item tags in needs order]}`, one order filtered per step, and each program of
`PROGRAM_SEGMENTS` under its segment, which `--check` prints as `loop: program review`,
`loop: program probe`, `loop: program entry`, `loop: program adopt`, `loop: program kits` and `loop: program release`. A
review, probe, entry, adopt, release or step-less kits row is graded for its needs, outcomes, routes and inputs, and is no step's exit. The order and the
cycles come from the needs-graph helper, `derive_needs_order` and `scan_cycles`, the `needs_graph_py`
block this module carries inline beside govkit's and the memory-tree kit's backlog copies.

An item's instruction scope is derived, never typed: `derive_item_scope` runs the playbook kit's
`load_sets.py derive --reader reader.every --item <tag>` once per item, as a subprocess found through
`resolve_kit_dir`, so this module imports no sibling kit. While no unit's `scope` names an item tag,
each line reads `item — 0 unit(s)`. The kit's descriptor declares no edge to the playbook kit: both
reads print `unarmed` where it does not resolve.

## The witness classes

Every witness the definition declares names its class (TOOL-dDeclaredLoop-5). `[witnesses]` holds two
lists of single words, none in both: `classes`, the facts the acting agent cannot type, `history`,
`hook-record` and `remote-verdict`; and `refused`, `actor`, a fact it typed. Every `[[step]]` row
carries `witness = { class = "<class>", by = "<what>" }`; each step's exit is witnessed by its
transition record, class `history`.

One `[[witness-alias]]` row per checker word of the unattended driver's `DOD_CORE`, graded as the
disposition aliases are: `machine` means `history`, `agent` means `actor`.

`actor-witnesses.txt` beside the definition is the shrink-only list of actor witnesses, rows only,
`<site>`, `<witness>` and `<build>` separated by tabs, the build being the one whose computed witness
takes its place. A site is a step tag or `DOD_CORE`, the one declaration site the list grades. It
is seeded with the two `agent` entries of `DOD_CORE`: `keepalive-reaped` until `dWellOiledMachine`
and `parked-decisions-surfaced` until `dShippedRelease`. A row's build folder is tested only in a
tree whose `.memory-tree.conf` sets `DESIGN_RECORD`, under `<MEMORY_ROOT>/builds/`; in any other
tree each row prints `foreign build, not graded`. `DOD_EXTRA` is the adopter's own: its actor entries
need no row and are admitted, printed `adopter-declared`.

## The computed witnesses

One `[[computed-witness]]` row per witness a tool computes rather than the acting agent typing it
(TOOL-dDeclaredLoop-17): its `name`, one word; the item it `serves`, a declared `[[item]]` tag or
`none`; its `writer` today, `stand-in:{prefix}/<home>/<file>` or an actor `<kind>:<name>`; and the
build `armed-by` that writes it for real. Its class is the served item's witness class, derived and
never typed, `none` for a row serving `none`, and a served item whose class is refused is refused.
Three ship: `acceptance` serving `item.build.acceptance` and `probe-rerun` serving `none`, both written
today by `loop_witness.py` beside this file, and `red-attribution` serving `item.test.route`, written
by the bar runner.

`loop_witness.py` is the re-run stand-in. `run_witness_commands(repo, sha, commands, timeout)` adds a
detached worktree of `sha` under the host temp directory, runs each command there as `bash -c <command>`
with every name of the `GIT_ENV_LEAKS` list it carries inline, the shared `git_env_leaks` block, unset,
keeps each exit, or `timeout`, and the first twelve hex digits of the SHA-256 of its combined output
after the run-gates kit's `write_normaliser` program, and removes the worktree on every exit path.
`run_normaliser` runs that program in place: one bash, started in the worktree as each command's is, sources the kit's `lib-attribute.sh`, found by
`resolve_kit_dir` before the worktree is added, writes the program once over the worktree's path, its
realpath, the worktree as that bash's `pwd` prints it and the repository's path, and applies it with
`LC_ALL=C sed -E -f` to each output, hashed as the `.norm` file beside it; the program strips those
roots in each spelling, `tmp.` names, durations, CRs and trailing whitespace. A kit that does not
resolve, or a step that fails or passes the bound, raises `LookupError`
`witness: normaliser unavailable — <reason>`, a failing apply step's reason opening `sed:`. The bash
is the inline `resolve_bash`'s, one that can see this file, and a call with none raises `LookupError`.
Each command's output goes to `cmd-<n>.out` beside the worktree, never a pipe, read once the wait
returns; on the timeout the inline `run_tree_kill`, the `run_tree_kill_py` block the run-gates kit's
`regen.py` carries too, kills the command's tree. A worktree still on disk after the teardown is named
on stderr, `loop-witness: leaked <path>`, never raised.
`acceptance --build --unit --sha --cmd... [--root]` writes the memory-tree kit's acceptance record
through its `write_acceptance`, `Writer: stand-in`; `rerun --sha --cmd --expect...` answers each command
`confirmed`, `refuted` or `inconclusive`, printing a refused re-run's reason on stderr as
`loop-witness: inconclusive · <reason>`. Its plants are `acceptance`, `acceptance-malformed`,
`probe-rerun`, `bash-syntax`, a command only bash runs, `timeout-grandchild`, a grandchild outliving
the bound, `normalise`, one command printing its worktree and a duration re-run twice to one hash,
`normaliser-missing`, the module's `KIT` rebound to an empty directory so the re-run refuses by name
and `rerun` reads inconclusive, `sed-fails`, a stub of that kit's library whose normaliser program
`sed -E` refuses, so the re-run refuses naming its `sed:` step, and `hold-inherited`, the last running
the unattended driver, found by
`resolve_kit_dir` and run through the inline `resolve_bash`, with no edge to that kit, since it requires
this one; a kit that does not resolve exits 2, never a pass. `--selftest` runs them and this reader's
`computed-actor` and `computed-unserved` plants, and is gov's `loop computed witness` gate.

## The checklist map

One `[[checklist]]` row per handle of the unattended driver's `DOD_CORE` and `DIRECTIVES_CORE`
(TOOL-dDeclaredLoop-11): its `registry`, its `handle` as the registry spells it before its first `:`,
and the `item` tag whose witness the handle's check reads, and no other key, so no row stores a
position. `read_checklist_rows` returns the rows and `check_checklist_rows` grades them both ways.

`loop_checklist.py` is the command. `check` reads the two registry lines from the driver, found by
`resolve_kit_dir` with no edge to that kit, since it requires this one, as that kit's checker reads
them: the first `<NAME>="<members>"` line once trailing whitespace is stripped, each handle the text
before a member's first `:`. It prints a `loop: checklist` line per row and a `loop: checklist-count`
line per registry, and exits 1 on a refusal, 2 where the driver does not resolve or a registry line
is absent or empty. `show <handle>` prints `<registry> <item>` from the rows alone, exit 2 for an
unmapped handle. `--fixture --plant <case>` runs `check` with one break of `PLANTS` made in memory:
`missing-handle`, `stale-row`, `two-rows`, `undeclared-item`, `bare-item`, `numbered-row` and
`bad-registry`. `check --selftest` runs `check`, every plant and `show`, and is gov's
`loop checklist tags` gate, on every automatic bar.

```bash
python <prefix>/loop/loop_checklist.py check
python <prefix>/loop/loop_checklist.py check --selftest
python <prefix>/loop/loop_checklist.py --fixture --plant missing-handle
python <prefix>/loop/loop_checklist.py show reuse-probed
```

## The transition tables

One table per level, build, feature and unit (TOOL-dDeclaredLoop-13): `[states]` holds each level's
open states, and its `terminal` key, which is no level, the build's nine terminal states
(TOOL-dDeclaredLoop-15): a build row may enter one and no row may leave one. `feature-terminal` and
`unit-terminal`, no levels either, each list their level's terminal set, `deployed`, a member of that
level's own states, which no row of the level may leave (TOOL-dDeclaredLoop-54); `read_terminal_set(tables,
level)` reads any level's set and raises ValueError naming the level and its key where it is absent. Each `[[transition]]` row is a move, its `level`, `from` (states, `none` for the level's
entry, or `@open`), the `item` tag and `outcome` that fire it, its `to` (a state, `@prior` or
`@reentry`), its `witness`, and optionally a `disposition`, `when = "before-push"` and `draws = "none"`.
`@any` fires B11, the one row entering `@reentry`, and the ending rows, whose outcome is one of
`ENDING_OUTCOMES`: `check_transition_tables` refuses an `@any` row that is neither. `[[stand-in]]`
names the owner of each row item whose build has not landed, and `[[owed-row]]` each cross-step route
whose build row another unit or build writes; both lists only shrink. `loop_lib.py` does not read
them: `loop_table.py` does, through `read_transition_rows` and `read_stand_ins` over the parsed
definition, `read_transition_rows` splitting `terminal` and each `<level>-terminal` key, under
`level-terminal`, out of the levels and adding `step-order`, each
step's state to its order, and `derive_move` answers a
move from the rows alone, raising `TransitionRefused` where no row holds it or the state asked is a
terminal, and ValueError on an unknown level or state or a missing fact a row reads (`prior`,
`reenters`, `pushed`, `disposition`), never a default.

The rows into a terminal are T1 and T2, triage's `refuse` into refused, T3, the Deploy exit's
`closed` into landed, and T4 and T5, the owner's close request's `withdrawn` and `superseded`, each
from any open state while the landing is unpushed. That request's item, spelled below, has no
`[[item]]` row yet and stands on a stand-in row:

```text
item.life.close · dWellOiledMachine
```

P1 moves a build in designing, building or deploying back to planning on `item.deploy.parents`'s
`withdrawn`. No row enters deferred, retired, merged or answered yet; those states stay in the set.

E1 to E5 are the endings of a build whose rework budget is spent (TOOL-dDeclaredLoop-31), each on
`@any` with `draws = "none"`, so an ending is never a lap: E1 `close-incomplete` from the five step
states into incomplete while the landing is unpushed, E2 `park-for-owner` from them into parked, E3
and E4 `disposed` out of parked on the owner's `disposition` fact, `continue` to `@prior` and `none`
into incomplete while unpushed, and E5 `descope` from testing back to building. The transition
writer's backward move draws `route-back` unless the matched row reads `draws = "none"`, so E5
records on a spent budget. Which ending a build takes is `budget.py`'s `derive_ending` over
`flow.on-exhausted` and each unit's status header, and the unattended driver's `--exhausted` records
it.

`derive_direction(state, to, tables)` answers a resolved build move's direction from `step-order` and
`terminal`, never typed: `forward` into a terminal or a later step, `backward` into an earlier one, and
`lateral` where an end has no step (`none`, `paused`, `parked`) or both share one. A backward move is
recorded through the same writer and channels as a forward one.

`move` prints `move — <level> · <from> → <to> · <item>`, with `· stand-in <owner>` for a stand-in item
and `· <direction>` last for a build move, exit 0; `refused — ...: no row`, exit 1; `unanswered — ...: <why>`, exit 2. `check`, by
`check_transition_tables`, prints a `loop: table` line per level, a `loop: terminal <level> · <states>`
line per level, the build's first, a `loop: owed` line per owed row and a `loop: stand-in` line per
stand-in, and refuses a level declaring no terminal set, a row whose `from`, `@open` expanded, leaves a
terminal of its own level's set, a terminal also listed among the build's open states, an undeclared level or state, two rows for one move,
a row item that is no tag or resolves to neither an `[[item]]` row nor a stand-in, an outcome outside
its item's set, a disposition outside the set, and a stale or mis-owned stand-in. It joins every
cross-step route, an outcome routed to `transition` or to an item of another step, with the build
table both ways, an owed row standing for a row another unit writes and refused once a row covers it,
and each step's exit to a build row out of its state. It joins the build rows from `none` with the
claim's `FIRST_MOVES`, each disposition a claim admits and its first move, through `check_entry_rows`
(KICK-dKeptSession-18): forward, each disposition is a member of `[dispositions]` and exactly one row
fires its first move, the row's `disposition`, where it carries one, being that disposition; backward,
every build row from `none` fires a first move. It prints `loop: entry rows · new → planning · patch →
designing · repeat → designing`, each `to` read from the rows, `?` where no single row fires a
disposition, and each refusal opens `entry rows · `; `claim.py` is imported inside
`check_transition_tables`, and an import that fails is one refusal, never a pass. The row's `to` is
not judged: the table's source rows decide it. A `repeat` names a `record-kind.playbook` record by its
repo-relative path, held by `placement.py check`. Both verbs exit 2 where the definition does not
read or holds no transition row. `--fixture --plant <case>` runs `check` with one break of `PLANTS`
made in memory by `write_table_plant`: `bad-state`, `two-rows`, `bad-exit`, `dropped-row`,
`unrouted-row`, `owed-stale`, `stand-in`, `terminal-from` (a build row leaving landed),
`terminal-open` (landed appended to the build's open states), `unit-terminal-from` (a unit row from
`@open`, which holds deployed), `level-no-terminal` (`unit-terminal` taken out of `[states]`),
`entry-row-missing` (the build row from `none` carrying `repeat` taken out), `entry-set-missing`
(`repeat` taken out of `[dispositions]`), `entry-row-extra` (a build row from `none` on
`item.entry.claim`'s `claimed` carrying `ask`) and `entry-row-twice` (the `repeat` row appended a second
time). `check --selftest` runs `check`, every
plant, each kind of move and direction, and `direction-order`, the shipped rows with building's and
testing's orders swapped, through `run_selftest_cases`, the case loop `loop_checklist.py` shares,
and is the kit's `loop transition tables` gate leg.

The phase map (TOOL-dDeclaredLoop-52): one `[[phase]]` row per phase of the unattended driver's
`PHASES_CORE`, carrying `step`, the `[[step]]` tag whose state the phase reads, or `state`, a build
state, a terminal or `none`, where it has no step. A qualified row adds `QUALIFIERS`, `halt-code`,
`hold-code` and `ending`, each matched against the run's fact of that key: `ABORTED` with `halt-code =
"budget-exhausted"` reads incomplete, and `HELD` with `hold-code = "owner-decision"` and `ending =
"park-for-owner"` reads parked. `read_phase_map` reads the rows, `derive_phase_position(phase, facts,
phase_map=None, extra=None, tree=".")` answers `(state, step)` from the first qualified row whose every qualifier matches,
else the unqualified one, `("none", "none")` for a phase with no row that is a member of `extra`,
raising LookupError on any other; `extra` None reads `PHASES_EXTRA` through `loop_lib.py`'s
`read_driver_conf(tree, ...)`, only for a phase with no row, and `phase` without `--extra` passes None,
so it reads the conf of the work tree it runs in (TOOL-dDeclaredLoop-70); and `derive_crossed_exits(from_step,
to_step, steps)` the exits a move crosses, from the first step where `from_step` is `none`. `phase
--from <PHASE> [--to <PHASE>] [--fact k=v]...` prints `phase <PHASE> · state <state> · step <tag|none>`,
with `· to <PHASE> · crosses <tags|none>` given `--to`, exit 0, or `refused — phase <PHASE>: no row`,
exit 1. `check` runs `check_phase_rows` after `check_transition_tables`, refusing a row whose phase is
no word, an unknown key, both or neither of `state` and `step`, an undeclared step or state, an empty
qualifier and two unqualified rows of one phase, and joins the unqualified rows with the driver's
`PHASES_CORE` line both ways, read as text through `loop_checklist.py`'s `read_core_registries`; where
the driver does not resolve the join prints `unarmed`. The plants `phase-missing`, `phase-stale`,
`phase-shape` and `phase-twice` pass the shipped rows' unqualified phases in the driver's place. The
driver's `--phase` reads `phase --from --to` before its first write and refuses a move past a step exit
an owner gate `at` it holds, through `check_phase_gates`.

```bash
python <prefix>/loop/loop_table.py move --level build --from designing --item item.design.exit --outcome recorded
python <prefix>/loop/loop_table.py phase --from SPECCING --to BUILDING
python <prefix>/loop/loop_table.py check
python <prefix>/loop/loop_table.py check --selftest
python <prefix>/loop/loop_table.py --fixture --plant dropped-row
```

## The parent route

`loop_parents.py` (TOOL-dDeclaredLoop-15) answers a dependent build's route when a parent its README's
`parents:` front matter names reads withdrawn. Until a parent's `withdrawn` post lands, the stand-in
is the parent's run-state file holding a `phase` that `loop_table.py`'s `derive_phase_position` maps,
with `halt-code` and `hold-code` where set, to the state `withdrawn` (TOOL-dDeclaredLoop-56 S18), so an
`ABORTED` parent halted `budget-exhausted` reads `incomplete`, and a phase no row maps exits 2 naming the
parent. `read_withdrawn_parents` reads the front matter through the memory-tree kit's
`parse_front_matter`, the builds folder from this kit's `resolve_memory_root` (TOOL-dDeclaredLoop-116),
and the run facts through the
policy kit's `read_run_fact`, from the file at `refs/remotes/<remote>/<run-branch>` where that ref holds
it, the remote by `claims.py`'s inline ladder and the branch by the tree copy's `run-branch:` fact, else
from the tree's copy (S39); a parent with neither prints `parent <p> · not withdrawn (no run record)`
before the route. `derive_parent_route`
reads `deps.on-parent-withdrawn` through the policy kit's `resolve` at the landed revision, its
default `replan`, and takes the move from P1 by `derive_move`, so a state P1 does not admit answers
`held`:

```text
route replan · parent <p> · move <state> → planning · item.deploy.parents
route adopt-parent-work · parent <p> · move <state> → planning · item.deploy.parents
inventory <p> <sha>
route withdraw-too · parent <p> · owner-item · propose item.life.close withdrawn · left by record-kind.disposition
route <value> · parent <p> · held: <state> admits no parent row
route none
```

`adopt-parent-work` names each withdrawn parent's kept branch tip, the ref its `run-branch:` fact
names, else `branch-ref:`, as the input the design inventory takes its kept units from; a parent with
neither, or a ref naming no commit, exits 2 `no kept branch`. `withdraw-too` proposes the build's
withdrawal to the owner and moves nothing. The route writes nothing. It exits 2 on an unreadable
`parents:` slug, a state outside the build's open states or a policy refusal, and 2 `unarmed` where
the policy kit does not resolve, since this kit takes no edge to it. `--fixture --plant <case>` runs
the route over a scratch repository: `withdrawn-parent`, `no-kept-branch`, `live-parent`,
`no-parents`, `incomplete-parent`, `aborted-on-run-branch`, `no-run-record` and `parent-in-extra-phase`,
a parent in an adopter phase its scratch's `.unattended.conf` declares, read with `tree=root`, with `--value` committing the scratch's one policy revision and `--state` the child's
state, `designing` by default. `--selftest` runs every case, and is gov's `loop parent routes` leg.

```bash
python <prefix>/loop/loop_parents.py route --build <slug> --state <state> [--root <path>]
python <prefix>/loop/loop_parents.py --fixture --plant withdrawn-parent --value adopt-parent-work
python <prefix>/loop/loop_parents.py --selftest
```

## The Deploy items

`deploy_items.py` holds the programs of `step.deploy`'s items. `parents --build <slug>` (DEPL-dShippedRelease-11)
runs `item.deploy.parents`, between `item.deploy.mandate` and `item.deploy.land`; `land --build <slug>`
(DEPL-dShippedRelease-12) runs `item.deploy.land`, "The landing queue and the landing" below.

`read_parent_state(slug, root)` answers `(state, link)` at the tip the remote advertises, its heads fetched
first; `derive_parent_state` holds the test, first match wins: `absent`, `landed`, `superseded`, `withdrawn`,
`held`. `link` is the replacement's slug on `superseded`. A remote that does not answer reads `held`. The
withdrawal is `loop_parents.py`'s, `check_parent_ended` over `read_parent_run` and `read_parent_move`, the
readers `read_withdrawn_parents` is built from, given the tip's copy of the run record, or that record reading
`phase: ABORTED` under any halt code. A build status of `WONTDO`, every unit retired, reads `withdrawn` too: nothing of it is ever
landed (DEPL-dShippedRelease-106). A build status of DEFERRED is no end, so a
parent carried forward by a spec run reads `held`.

`run_deploy_parents(build, root)` prints a line per parent and the verdict, whose word maps to the item
row's outcome:

| verdict | exit | the row's outcome |
|---|---|---|
| `land` | 0 | `landed` |
| `awaiting` | 3 | `held`, or `moved` where the link was rewritten this pass |
| `route` | 4 | `withdrawn` |

A spec run's landing is exempt, by the one rule `test_spec_run_landing` (DEPL-dShippedRelease-106). The build's own README at HEAD
holds a DEFERRED row and none that reads anything but DEFERRED, `WONTDO` or `CLOSED`; a `CLOSED` one passes only where
`test_ceilings_alone` finds that the landing moves nothing outside the memory root but ceilings of gate legs; and the driver's
`--spec-run <slug>` says that the run is one, by its pinned base. The verb then prints
`deploy.parents — land · spec run · 0 unit(s) built` and reads
neither a parent nor `deps.landing`. Where the rows allow it and another part does not, it prints `no spec run · <why>`, an answer
that did not come among the reasons, so a project whose `.unattended.conf` sets no `ASKS_CMD` has no such landing. The rows are read when the verb is asked, so a spec run sets its units DEFERRED,
renders the build index and commits first (DEPL-dShippedRelease-82). Asked ahead of that commit the verb holds as for any
build, and where no row reads CLOSED one more line names the flip it owes. Asked again after it, it exits 0.

`test_parents_admit(build, root)` is that `land` as a yes or no, for a caller that lands nothing: it is true exactly
where the verb answers `land`, prints nothing, declares no wait and moves no link. A refused read, a tip the remote did not
give and a missing kit are no answer, and raise (DEPL-dShippedRelease-125). Both take every read from `read_landing_parents`, and the verb takes its `land` from the test, so there is
one rule. The plant `parents-one-rule` asks both over a table of builds.

A refused read exits 2. Under `deps.landing = "test-decides"` a parent not landed admits the landing where
`check_carries_unlanded` finds no commit both `<tip>..<head>` and `<tip>..<the parent's kept branch>` hold,
the branch read at its local and its remote-tracking ref, and `loop_transition.py`'s `check_tree_verdict`
reads the head's tree GREEN. `read_policy_value(key, root)` takes the key first, the shape the policy kit's
reader scan counts, and refuses a landed file that sets that key to a value its row refuses. Each parent
that holds declares one `parent-landing` wait through the runtime kit's `waits.py`, `on` the parent's
mailbox prefix `refs/gov/mail/<parent>/`, where its `landed` notice is posted; a wait that cannot be
declared is said on the parent's line and the hold stands.

What it does not check: work the parent landed under other commits, a squash or a cherry-pick, which
`test-decides` reads as neither carried nor landed; why the parent's mailbox moved, so any mail wakes the wait,
and the next run declares it again with a full ceiling; product a spec run committed under units that are all
deferred, which lands; a wait left open past a landing no notice announced,
which the sweep raises and whose route reads `none`; and a terminal move recorded on no commit HEAD reaches.

```bash
python <prefix>/loop/deploy_items.py parents --build <slug> [--root <path>]
python <prefix>/loop/deploy_items.py --fixture --plant parent-held [--value test-decides]
python <prefix>/loop/deploy_items.py --selftest
```

`--selftest` runs each plant once, in a process of its own and a few at a time, and `check-wired` over the tree it is in. Gov's leg
`deploy items selftest` runs it.

### The landing queue and the landing

THE QUEUE is one ref per default branch, `refs/gov/landing-queue/<branch>`, whose first-parent chain is its order:
each commit, over the empty tree, is one entry with the keys `slug`, `tree`, `sha`, `parents-admit` and `fleet-tag`,
or one exit row with `exit`, `slug`, `tree` and `why`. `write_queue_entry(slug, tree, sha, root)` appends an entry
unless the chain holds one of that slug and tree still standing: once an exit row has taken it out, the same tree joins
again at the tail (DEPL-dShippedRelease-103). Its `parents-admit` is `yes` where `test_parents_admit` is true on
the node that queues it, the one that holds the build's rows and head, and `no` otherwise; an entry without the key
reads `no`. Queued again on a tree whose entry stands, a build gets one more entry only where that answer has changed, as a verdict
that turns green changes it under `test-decides`, and it keeps the place of its first; where the parents do not read, no entry is
written (DEPL-dShippedRelease-125). A spec run queued ahead of its flip reads `no`, and its
flip is a new tree, whose own entry is the build's newest and is the one judged.
`write_queue_exit(slug, tree, why, root)` appends an exit row (DEPL-dShippedRelease-71), after which every entry of that
slug and tree before it is passed over, and under the `why` `landed` every entry of that slug, whatever its tree; no entry
is taken off the chain. The verb `queue-exit --slug <slug> --tree <tree> --why <why>` is its shell door; without `--tree` each tree
of the build still standing leaves, but for `landed`. `--sha <sha> --why contained` is of a commit found on the default branch: the
entries whose own `sha` is that commit or one before it leave, a row for each of their trees. Both append through `write_queue_row`, which reads
and writes through the unattended driver, sourced by `breakpoints.py`'s `run_sourced`: `read_gov_namespace`,
`build_gov_commit` and `write_gov_ref`, whose lost compare-and-swap is read again and retried once. The record door scans
the ref and judges no writer, since an entry grants nothing.

`derive_landing_queue(root)` answers the value of `landing.order` and the entries, each with a `skip`. A build's
newest entry still standing is judged once: `idle` where its build lease does not read `live` in `--claims`, the
`held` of a paused build included, so its place is kept and it holds nobody back; `over` where
the lease reads `terminal`, or `derive_parent_state` reads the build `landed`, `withdrawn` or `superseded`; `parent`
where its `parents-admit` does not read `yes` and a parent its README names, at the commit it queued, is not `landed`.
An entry that left by an exit row reads
`left`, or `over` once its build's lease is not `live`. The first entry with no skip is the head.
What nobody can read holds up no other build (DEPL-dShippedRelease-144). A commit on the chain that is neither an entry nor an exit row is
passed over, `landing queue — <sha8> · passed over · it is no entry and no exit row`, since nothing takes a commit off the chain. An entry
whose build cannot be judged, its README broken or two builds replacing it, reads `idle` with why and keeps its place, and is a refusal,
exit 2, to that build's own ask alone. A git or a remote that did not answer says nothing of an entry, so it is a refusal to every ask.
The leases are read first, so an old entry costs no read of its build.

`check_landing_admitted(build, root)`, the verb `admit --slug <slug>`, exits 0 where `build` is the head's, or where
there is no head and its own skip is not `parent`, and 3 otherwise. Under `owner-orders` the order is the owner's:
`check_owner_order` raises one `landing-order` item for the build through the runtime kit's `owner_items.py` and
admits it once that item reads `land-next`. `read_build_items` asks the same kit's `owner_items.py read`, the one reader of an answer:
the owner's word with its terminal proof, or what the silence rule decided past the item's deadline. Any other reply, whoever sent it and
whatever it says, leaves the item open. A refused read exits 2, naming the key or the
read, and a remote that does not answer exits 4, `RemoteUnanswered`, which the driver's own offline flag decides. The
lander lands on 0 alone: 3 is its `held`, 4 its `unreachable`, and every other exit its `admission-error`.

NO ENTRY, AND RECORDS ALONE (DEPL-dShippedRelease-59). A build with no standing entry is queued by its own ask, with the
HEAD of the tree that asked, and then answered as any other, so a lander typed by hand neither passes the queue nor waits
on a row nobody wrote. One that left the queue joins again the same way, unless the default branch holds that HEAD, so a
landed build is not put back. A landing of records alone is admitted whatever the order, `admit — <slug> · records-only ·
no queue order`, and still takes the ticket. `test_records_landing(slug, root)`, the verb `records-landing --slug <slug>`,
is true where every non-merge commit HEAD holds past the default branch changes that build's records alone and carries
`Pass: none`, or is the commit of its move or of the card saved after it, and a landing record that reads names the build.
Its records are its folder and `RECORDS_RENDERS`, the `LIVE.md` that the commit hook renders again. It reads the tree too, every
path HEAD would change on the default branch, so a merge that adds a file by hand is seen (DEPL-dShippedRelease-106). A merge
the lander prepared passes, unless it had a kit version to mint or another file to regenerate.

THE OWNER'S EXIT. A `landing-turn` wait past its deadline raises a `wait-deadline` item for its build, the runtime
kit's `turn-ceiling` outcome, whose option `leave-queue` no other wait offers. When another build asks `admit` and
that build is the head, `write_owner_exit` reads the answer, writes the exit rows with `why` `owner` and the queue is
read again. One answer is spent once: a tree the build queues afterwards keeps its place.

THE LANDED EXIT, AND THE REFUSED ONE. The lander writes the row with `why` `landed` itself, through `queue-exit`, once it has recorded the class
`landed-gated` or `landed-ungated`, so a landing typed by hand leaves the queue as `land` does
(DEPL-dShippedRelease-93). Under `nothing-pushed`, the commit held already, it takes out the entries that commit holds alone, `why`
`contained`: the lander that landed it may have died ahead of its row, and an entry it does not hold is the build's next run's. A landing
that the queue or the ticket held back is recorded `held`, though the branch it stood on is one the remote holds, and writes no row. It writes one `refused` row for each tree of the build still standing where the queue had admitted a
landing typed by hand and a later step refused it (DEPL-dShippedRelease-106); under `land` it leaves that to `land`. A spec run needs the landed one: it ships no unit, so its build reads `held` once landed, and its entry would
hold the queue again as soon as the build run takes the lease. The row names the tree that landed, which a close that
commits on the prepared merge makes another than the one queued. A tree the build queues afterwards joins behind the row and
keeps its place. A row that cannot be written prints `queue exit not written · <why>` and changes no exit, since the landing
stands.

THE LANDING. `run_deploy_land(build, root)` queues HEAD, runs the lander at the tool root with one attempt, and maps its
class to the outcome and the route of the item's own row. The lander asks `admit` itself, so a landing typed by
hand meets the same queue; on its exit 5 or 6 the outcome is `held` and one `landing-turn` wait is declared,
`on` the landing ticket; on `refused` the ticket is released and, where the queue had admitted the landing, the build
leaves the queue, an exit row with `why` `refused` for each tree of it still standing. Where admission was not reached, no gate
judged the tree, so no row is written and the build keeps its place (DEPL-dShippedRelease-103). Where `admit` refused a read or
crashed, or there is no python to ask with, the lander's class is `admission-error`: the ticket is released, the place kept, nothing
goes back to Test, and `write_admission_item` raises one owner item, `landing-admission`, keyed by the commit
(DEPL-dShippedRelease-106).
`run_queued_lander` tells the two apart by a file: it hands the lander a path in the environment name `GOV_ADMIT_MARK`, and
`admit` makes the file where it exits 0. `read_landing_outcome(sha, root)`, the verb `outcome
<sha>`, reads the record the lander wrote on this node, `<git common dir>/gov/landing-outcome/<sha>`, and derives from the
remote where there is none. A record that says a commit landed is never replaced: a later run adds the class it found as `again`,
which is what `land` routes that run by.

THE DERIVED PRIOR TIP (DEPL-dShippedRelease-52). With no record, `derive_landing_prior_tip(sha, root)` answers the first
parent of the nearest merge on the first-parent line of `<sha>` that the lander prepared, and `outcome` prints it as
`landing_prior_tip` beside `prior-source: prior-derived`. It knows such a merge by its subject, which names the tip it was
made on. Any other merge is passed over, since its first parent can be a commit of the build: a close that is itself a merge,
or the reconcile of an attended landing. A landing with no prepared merge of its own therefore answers an older tip. Where no
such merge is found, or `<sha>` is not on the default branch's first-parent line and so ended no landing, the class still
prints, the tip is `-` and `prior-source` reads `prior-underived · <why>`. `derive_landing_merge` is the one walk to a merge on that
line. In a shallow clone a commit not found under the tip is no `unlanded`: the read is refused, exit 2 (DEPL-dShippedRelease-106).

| outcome | exit of `land` |
|---|---|
| `landed-gated`, `landed-ungated`, `already-held` | 0 |
| `held`, `unreachable`, `admission-error` | 3 |
| `refused` | 4 |
| `argument`, and a refused read | 2 |

What it does not check: that a queued tree is green, since the push bar is that check; who wrote an entry, an exit row
or an owner's answer, which the mailbox's own verbs keep; a build at the head whose admission fails each time, which holds the
others until it is repaired or its owner answers `leave-queue`; a landing with no `--slug`, which names no build and so
writes none either; a head no `landing-turn` wait was declared for, which
has no owner item; an entry's node, which is written for a reader; a build that landed once and
runs again, which reads `landed` and so holds nobody back; and, from another node, whether a bar ran.

```bash
python <prefix>/loop/deploy_items.py admit --slug <slug> [--root <path>]
python <prefix>/loop/deploy_items.py land --build <slug> [--root <path>]
python <prefix>/loop/deploy_items.py outcome <sha> [--root <path>]
python <prefix>/loop/deploy_items.py queue-exit --slug <slug> --tree <tree> --why landed [--root <path>]
python <prefix>/loop/deploy_items.py queue-exit --slug <slug> --sha <sha> --why contained [--root <path>]
python <prefix>/loop/deploy_items.py --fixture --plant two-nodes-one-turn
python <prefix>/loop/deploy_fixture.py --case engine-spec-run-land
```

### The landing record

One ref per landed commit, `refs/gov/landing/<sha>` (DEPL-dShippedRelease-1), so a node that did not land it can read
what landed. Its first commit holds the whole record and each later one the record with one field changed. The text
is the header `gov-landing <sha>`, a blank line and one `<key>: <value>` line per field of `LANDING_FIELDS`, in order.

This kit renders, parses and judges the text; the unattended kit's driver owns the ref. `run_deploy_record(build, sha,
root)`, the verb `landing-body`, prints the record `--deploy record` creates, and `print_landing_change`, the verb
`landing-change`, the record with one field set, its value on stdin, for `--deploy field`. Neither writes. The fields
of `LANDING_UNSET` start unset and are the ones an item may set; the rest are the landing's identity. `handover-epoch`
(DEPL-dShippedRelease-95) is `-` until `deploy.unlease` hands the build lease over, and `CLOSER_FIELD` names it since that closer
alone writes it: the driver refuses it at `--deploy field`, exit 2, as it does `record-epoch` (DEPL-dShippedRelease-123).
`record-epoch`, by `derive_record_epoch`, is the epoch at which the landing held the build lease, `-` where the remote holds none. A
landing that handed its lease over before it had a record gets the hand-over's epoch, since the next run may hold the lease by
then. A lease that does not read is exit 2 and no record. A record written before either field was one is refused,
`it has the missing field(s) record-epoch`, exit 1, as any record with a field missing is.

`read_landing(sha, root)`, the verb `read-landing <sha>`, is the one reader. It answers `(state, got)`:

| state | `got` | exit of `read-landing` |
|---|---|---|
| `recorded` | the fields | 0 |
| `absent` | None: no landing was recorded, which is no failed landing | 1 |
| `refused` | why the claim fails | 1 |
| `dead probe` | why nothing was read | 2 |

The text comes from `read_record_message(root, at, tries)`, which `read_core_verdict` asks too (DEPL-dShippedRelease-165). A
`git log` that fails says nothing of the commit, so the dead probe reads `the record's commit <sha8> does not read: git log exited
<n>, <git's own last line>`. Where the same call's fetch named the commit it has to be here, so git is asked twice; for a commit that
`--at` names, once. A first try that failed is not told where the second one answered.

A push grant is enough to write the ref, so the reader refuses a record whose header or `sha` is not the ref's, one
with a field missing, unknown, repeated or misplaced, one whose outcome is none of `LANDING_CLASSES`, and one whose
commit the default branch does not contain. The writer runs the last check too, so it leaves no record that its own
reader refuses.

What it does not check: `core` and `review` against what they stand for, so a reader that decides on one reads its
source as well; and that the units named are what the commits hold.

WHAT A LANDING CARRIED (DEPL-dShippedRelease-27). `derive_landing_carries(sha, root)`, the verb `landing-carries` behind
`--deploy carries <sha>`, gives the field `carries` its value: the range from the tip before the landing to its commit, the count
of its commits that are no merge, and a clause each for squashes that lost their trailers, for commits outside a landing and for a
derived range. The tip is `read_landing_prior`'s: the lander's record, but `derive_landing_prior_tip`'s answer where that record
names a tip that holds the commit already, as a landing run again leaves it. Where neither answers, `PriorUnderived`, the value is
`- · prior underived` and no range is read (DEPL-dShippedRelease-106). The list is never stored: `read_landing_carries(sha,
root)` reads it off the range, and refuses a field whose range ends elsewhere or holds another count. A clone that derives its
range leaves a recorded one as it is.

`derive_outside_commits(prior, root)` counts the commits of the default branch before the landing that no landing names, back to the
newest commit with a landing record and `OUTSIDE_BOUND` commits at most, which is where a squash made by a host's button shows. A
landing nobody recorded leaves commits that count too, and with no landing record on the remote nothing is counted.

A SQUASH. `derive_squash_commits(range, root)` finds the commits whose message holds the line git opens a squash's own message on,
and whether each carries `Gov-Squash: union`. `check_squash_landing(prior, sha, root, mode)`, the verb `check-squash` that the lander
calls ahead of both its pushes, prints `squash — <sha8> · none`, `· kept`, `· lossy` or `· refused` with the count, and exits 1 for
`refused` alone, `commits.squash` reading `refuse`. `derive_squash_union(text)`, the verb `squash-union <file>` that
`.githooks/prepare-commit-msg` calls, prints the trailers such a message owes: every key of the trailer table but the runtime kit's
`GOV_KEYS`, each line once, `Pass: none` left out beside a unit, and the mark last. What none of them sees is a squash whose message
somebody wrote anew.

A PUBLICATION. `write_publication(sha, url, root)`, the verb `publish <sha> <url>`, writes one release record of the integrations kit
for the commit in the environment `artifact:<url>`, once per pair. It refuses an address that is not `https`, one that names a user or
a password and one with a parameter named as a credential is, and a commit the default branch does not contain, exit 2. The one part
of an address it does not judge is the path.

`item.deploy.distill` (DEPL-dShippedRelease-2) confirms that the decision rows `item.build.distill` writes are in the
log at the landed commit. Nothing writes them yet, so the item runs unarmed: `run_deploy_distill(slug, sha, root)`, the
verb `landing-distill`, prints `distill: unarmed · stand-in <owner> · <sha>` for `--deploy distill`, which sets the
field and prints the line. It is never green. `check_distill_field`, the verb `check-distill <sha>`, reads the field
back and refuses any other value with `empty join read green`, exit 1. The build that lands the rows removes its
`[[stand-in]]` row and brings `read_distill_join` and the join in one landing. With the row gone and no reader here, the
reason reads `no join reader` and a `NOTE` names that build.

`item.deploy.core` (DEPL-dShippedRelease-13) is the full bar on the landed commit. `run_deploy_core(slug, sha, root)`, the
verb `core <slug> <sha>`, is what `--deploy core` runs. `read_core_verdict(sha, root)`, the verb `read-core-verdict`, is
the one reader of `refs/gov/core-verdict/<sha>`, which the run-gates kit's post-merge script writes. It answers as
`read_landing` does, `absent` exiting 0 since no verdict yet is an answer. Where a clone holds its own copy too, a verdict
answers before a refusal, which judged nothing, and the later `stamped` decides between two of one kind, because a ref
write that failed leaves the newer one in the copy alone.

| the verdict | the route | exit of `core` |
|---|---|---|
| `GREEN` | `core: green` on the landing record | 0 |
| `RED` | the patch filed through the runtime kit's `intake.py file --origin landing`, then `patch-key` and `core: red` | 0 |
| `REFUSED` | one re-run after a fetch, then `core: refused` and the owner item `core-verdict` | 3, then 4 |
| none | the bar started, or found running; past `runtime.act-ceiling` hours, or where nothing here says when it began, the owner item | 3, then 4 |
| a refused read, a dead probe, a field not written | nothing | 2 |

A green opens the release slot (DEPL-dShippedRelease-15). `run_release_slot(sha, root)` starts each `release-runner` row at
`point.flow.release` of the runtime kit's registry in a process of its own, keeps what it says in
`<common-dir>/release/slot-<sha8>.log`, and prints `release slot — <n> runner(s)` above the `core —` line. It reads the core's
own point and names no kit, so a tree with no such row starts none. It decides nothing: the exit is the verdict's.

Asked before the landing has a record, it finds the driver's `--deploy field` answering `absent`, ends its line on
`record pending` and keeps the verdict's exit. `run_deploy_record` then copies the verdict as it renders the record, through
`derive_core_fields(sha, root)` (DEPL-dShippedRelease-53), so the first answer is not lost. A red's `patch-key` is copied only
where this node filed the patch, because `core-settled` reads that field as the filing; the next `core` sets it otherwise.

A `published: failed` beside either verdict is published once more after the verdict took its route, then raises the
item. What was spent, the re-run and the second publication, is marked in `<common-dir>/gate-post-merge.d/`, so each node
spends its own. `derive_red_key(sha)` is the key of the text `default-branch-red <sha>`, so two filings of one red, from
two nodes or from Maintain, are one request.

`read_core_settlement(sha, root)`, the verb `core-settled <sha>`, answers whether the landing may close: `settled` for a
green, an exception that excuses `landing:<sha>`, or a green landing on top of it of the build whose claim carries the
patch's key; `open` for any other green, for a red nobody filed and for no verdict.

The ceiling counts from `read_core_start(sha, root)`: the stamp `<common-dir>/gate-post-merge-<sha8>.started` that the lander leaves
beside the log as the bar starts, else its start record where that names the commit. The start record is one file that a later landing
replaces, and the log's own time moves for as long as the bar writes, so it is never read (DEPL-dShippedRelease-106).

What it does not check: that a bar ran, since any push grant can write the ref; and a `ci` run that never answers, which reads
`running` with no clock of its own.

### The walk over the items

`run_deploy_items(slug, sha, root, before, after)` (DEPL-dShippedRelease-4), the verb `run`, walks the items of
`step.deploy` for `--deploy run`. The order is `derive_needs_order` over the rows' `needs`, typed nowhere: with `--to-land`
the items before `item.deploy.land`, else those after it. Each runs through the unattended driver's `--deploy <item>`, which
`read_deploy_verbs` finds on the driver's own two lists, so an item joins the walk by joining the driver. One a
`[[stand-in]]` row holds prints `stand-in`, one with no verb `unarmed`, and neither stops the walk. The first exit that is
not 0 does, and is its own.

One stop is passed first. `WALK_RECORD_ON_HOLD` (DEPL-dShippedRelease-56) names `item.deploy.record` beside `item.deploy.core`:
where the core item exits 3, 2 for no answer, or 4 with its route left to the owner, the walk runs the record item and then stops, on the
core item's own exit. So a landing is on record, `core` reading `pending`, for the length of its bar, where nobody may run one, and where
its bar died and the owner is asked (DEPL-dShippedRelease-144), and a killed walk leaves it for another node.
Where the record item fails, the walk's exit is that one's, since a landing with no record is no wait on a bar (DEPL-dShippedRelease-106). The re-run meets the core item again, which sets the verdict on that record, and the
record item then prints `already recorded`. No other item is passed on a stop, and no other exit of the core item is.

One step is no item. The `landing review` is a breakpoint (DEPL-dShippedRelease-14), so the walk takes that review's name and
place from `STAGE_REVIEWS` in `breakpoints.py` and its verb from the constant `REVIEW_VERB` in `deploy_items.py`, and runs
`--deploy review` ahead of `item.deploy.notify`, whatever the policy says, because the verb is what writes `not-placed`.
`check-wired` joins items alone, so it does not see that verb.

`check_deploy_items_wired(root)` (DEPL-dShippedRelease-58), the verb `check-wired`, joins every item of `step.deploy` that no
`[[stand-in]]` row holds to a verb of the driver, for the walk, and to one row at the runtime kit's
`point.command-adapters` whose `run` is that verb, for the supervisor. It exits 1 naming each item that lacks one. A row's
`owed` names the unit that builds a verb the driver lacks: the item then prints `unarmed · owed <unit>`, and once the driver
holds the verb the field is refused. Its last line counts the items and the adapter rows that serve them. It does not check that a
verb does its item's work.

| the item | its function | what it reads |
|---|---|---|
| `current` | `run_deploy_current` | the landing merge HEAD holds, on the advertised tip under `verdict.tree`, and the run-gates kit's `verdict_backends.py read`; it writes the `comparison` record |
| `mandate` | `run_deploy_mandate` | `autonomy`, then the driver's `--authorization`, a placed patch's ratification or its held gates |
| `notify` | `run_deploy_notify` | the build's sent mail, for the `landed` message each dependent is owed |
| `released` | `run_deploy_released` | `closes` of the landing record, `build.release-hold`, and what `run_release_step` reads |
| `snapshot` | `run_deploy_snapshot` | nothing: the kickoff engine's terminal card follow |
| `close` | `run_deploy_close` | `check_unleased`, `check_released`, `check_core_settled`, `check_landing_review`, in that order |

`run_deploy_review(slug, sha, root)` (DEPL-dShippedRelease-14), the verb `review`, asks `read_review_cause` for the reviewer's
breakpoint before `item.deploy.notify`. With none it sets the landing record's `review` to `not-placed · review.deploy=<value>`,
exit 0. With one it reads the pin of the review harness's `review_pin.py --landing <sha>`, fires the driver's `--trigger` with
that breakpoint's cause, sets `pending` and prints the pin, exit 3. It reads the field before any of that
(DEPL-dShippedRelease-60), so a walk run again neither fires a second review nor writes over a disposal. A `pending` review has one
wait, `landing-review`, which `write_review_wait` declares to `flow.wait-ceiling` and the disposal closes. Past it the runtime kit's
sweep raises the owner item `landing-review-stalled`, and no walk declares it again. Its answers run nothing: `re-fire` is this verb
with `--refire`, which fires a `pending` review once more, and one that `check_review_field` answers `PIN_ANSWERS` for
(DEPL-dShippedRelease-144), and refuses any other, and `dispose-with-reason` is the verb below
(DEPL-dShippedRelease-106). Where the pin refuses with a class, no review could run: nothing fires, the field stays, `write_pin_item`
raises that same item once, its key naming the class and `dispose-with-reason` recommended, and the verb exits 3
(DEPL-dShippedRelease-125):

| `review` | what the verb does | exit |
|---|---|---|
| `disposed · …`, `not-placed · …`, as `REVIEW_PASSES` reads them | prints it | 0 |
| `pending`, which only this verb writes, once the trigger exited 0 | prints `fired already` and the pin, or why this node cannot pin | 3 |
| `unfired`, its value from `LANDING_UNSET` | asks for the breakpoint, as above, and names the class of a pin that refuses | 0 or 3 |
| any other value | names it, fires and writes nothing | 2 |
| no record, or one that is refused | prints that state | 1 |
| a dead probe | prints that state | 2 |

`run_review_disposal(sha, report, root, base_dir)`, the verb `dispose-landing <sha> <report> [--root <the return's root>]`,
files each confirmed finding of the report through `write_review_patches`, one patch request
per text `landing-review <sha> <finding id>`, and then sets `disposed`. The runtime kit's intake files no other text under a landing but that
one and a red's, and before it ratifies one of these it asks `confirmed-finding <sha> <finding id>`: `read_disposed_findings` gives the
ids the disposed report confirms, off the default branch, or off this tree until a records landing carried the report there, so a finding
of a review not disposed yet, or a refuted one, ratifies nothing. A path `test_report_path` refuses files nothing, exit 2, printing
`dispose — <sha8> · report outside reviews · <path>`, and is not opened, and so does any report in an install that has no review harness kit to read it, printing `dispose — <sha8> · no workflows kit`.
A report whose opening is not this landing's by `test_report_names_landing` files nothing too, exit 2. The line is
`dispose — <sha8> · report states <base8>...<head8>`, or `none` or `ambiguous` in place of the range (DEPL-dShippedRelease-110).
A report that `test_report_bound` finds bound as no review of a diff is refused before its verdict and its table are read, exit 2,
printing `dispose — <sha8> · report carries no diff-review binding`, and one whose range has a name for an end prints
`dispose — <sha8> · range unreadable · symbolic end`, exit 2 (DEPL-dShippedRelease-112). One whose table confirms another number of
findings than the harness's own `review-shape` line states prints `dispose — <sha8> · <rows> row(s) against confirmed=<n>`, exit 2
(DEPL-dShippedRelease-117). One that holds no table where `check_report_table` asks for one prints
`dispose — <sha8> · no appendix under <verdict>`, exit 2 (DEPL-dShippedRelease-115), and one whose table lists nothing, or nothing
confirmed beside another verdict than `CLEAN`, prints `dispose — <sha8> · table holds no row` or
`dispose — <sha8> · no confirmed row under <verdict>`, exit 2 (DEPL-dShippedRelease-136). One with a finding that `check_row_verdicts`
flags prints `dispose — <sha8> · <k> finding(s) not adjudicated`, exit 2 (DEPL-dShippedRelease-118).
It writes no byte into the report: a range it stamped there would be its own word, which the close would then read back as the
review's.

The harness returns the path its writer spelled, absolute as often as not, beside `root`, the tree the review ran in. The verb works on
the tree it is called in, and its `--root` is that other one, that same tree where it is not given.
`derive_report_path(report, base_dir, root)` (DEPL-dShippedRelease-133) leaves the path from the root of what `report` says, ahead
of every read, and the field holds that. It compares text by `derive_path_key`, the inline block `path_key_py`, and asks no disk. A `base_dir` that is no absolute path is taken from `root` (DEPL-dShippedRelease-144):

| the report's path | what becomes of it |
|---|---|
| relative | a path from the root of `base_dir` already |
| absolute, spelled `C:/x`, `c:/x`, `C:/X` or `C:\x`, and on Windows `/c/x`, and so `base_dir` | reduced: `base_dir` is stripped, and what is left keeps its own letters |
| either, with a slash at its end or doubled, a `.`, or a `..` that stays within `base_dir` | those are folded away |
| either, climbing out of `base_dir` by a `..`, or absolute and anywhere else, a folder that only starts as `base_dir` does among it | refused |
| absolute and spelling `base_dir` in another way: a short 8.3 name, a link that leads into it, and off Windows another case with no drive letter ahead | refused: pass the `root` that the harness returned, or name the report by its path from the root |

A refused one prints `dispose — <sha8> · report outside <root> · <report>`, exit 2. `test_report_path` stays the one rule of what a
report's path may be, and is asked of what is left. `read_review_bytes(report, base_dir, root)` (DEPL-dShippedRelease-144) then reads the
bytes at that path:

| the tree the verb is called in | the tree the review ran in | what the verb does |
|---|---|---|
| holds the file | is the same one, holds no file, or holds the same bytes | reads it |
| holds none | holds the file | judges those bytes, and once every check let them by copies them here ahead of the first filing, `dispose — <sha8> · copied from the tree the review ran in · <path>`; a filing that raises takes the copy away again |
| holds the file | holds other bytes | prints `dispose — <sha8> · report differs in this tree · <path>`, exit 2 |
| holds none | holds none | prints `dispose — <sha8> · report not in this tree · <path>`, exit 2 |

What it does not check: that `--root` names a tree at all, and that the file's name has the letter case the path gives it, on a disk
that takes either.

A review that found nothing has no report to dispose: `tier2-review.js` returns `report: null` where no finding was raised and
where every one was refuted. `write_clean_record(sha, harness_return, root)` (DEPL-dShippedRelease-113), the verb
`record-clean <sha> <return.json>`, writes that one down, as `reviews/<date>-review-<first unit>-landing-<sha8>.md` of the build
that landed, and hands it to `run_review_disposal`:

| the return, by `derive_unclean_key`, or the landing | `record-clean` | exit |
|---|---|---|
| a clean one of this landing: each key of the table below says what it has to, and its `key` names this landing's range | writes the record and disposes it | the disposal's |
| `report` null and `exit` `deferred-platform`, by `derive_deferred_agents` | prints `landing review — <sha8> · deferred-platform · <pending>` | 3 |
| any other object | prints `record-clean — <sha8> · not a clean return · <key>`, the first key that fails: `report` where the review wrote one, which `dispose-landing <sha> <report> --root <the return's root>` files | 2 |
| a clean one whose `key` names another landing's range, or another round than its `round` | prints `record-clean — <sha8> · not a clean return · key` | 2 |
| a clean one that ends on this landing and starts past the tip which this node derives | prints `record-clean — <sha8> · unpinned · <why>` | 2 |
| a clean one that ends on this landing, where the pin refuses | prints `record-clean — <sha8> · pin refused · <why>`, in the pin's words | 2 |
| a clean one, in an install with no review harness kit to pin the landing (DEPL-dShippedRelease-138) | prints `record-clean — <sha8> · no workflows kit` | 2 |
| a file that does not read or parse, or holds no object | says so | 2 |
| a landing disposed already | prints the field | 0 |
| a landing whose record names no unit, or whose pin is a dead probe | says so | 2 |
| a record of this landing there already that says what this one would, whatever its date | disposes that one | the disposal's |
| one there that says something else | names it | 2 |

`CLEAN_RETURN` is what a clean return says, key by key, in the order the keys are read (DEPL-dShippedRelease-135). It lists what has to
hold, so a key the return lacks, one of another type and a word nobody declared are each refused by name:

| key | what a clean return says | what else it could be |
|---|---|---|
| `report` | null | a path, which `dispose-landing` files |
| `exit` | `complete` | `deferred-platform`, the row above, or a review that did not end |
| `pending` | an empty list | the agents that never came back |
| `confirmed` | an empty list, or 0 | a count of findings: a review that found something and whose report names no path |
| `unverified`, `uncertain` | 0, or the key is not there | findings nobody judged. The harness leaves both keys out where no finding was raised |
| `blockers` | null, since a review that wrote no report tallied none | a count, 0 among them: a review whose synthesis ran, and so one that wrote a report |
| `note` | one of `CLEAN_NOTES` | a path of the harness this verb does not know |
| `shape` | opens on `review-shape kind=diff-review`. The line's later field `shape=` is never taken for the kind | the audit of a spec |
| `round`, `appendix` | a number from 1, and a text | a file that is not the whole return: the record is written from both |
| `key` | opens `diff-review-r<round>-<base12>-<head12>-`: the round, and twelve digits of each end of the range the review ran over | the key of another kind of review, or an `unresolved-` one: the review ran over a name, such as a branch, and is bound to no commits |

A `false` is no zero. The words among these are the harness's own, `CLEAN_WORDS`, and the row `clean-words-one-set` below holds them to
its script. Every other key is ignored: nothing in the record depends on it.

The `key` binds the return to its landing (DEPL-dShippedRelease-142): the harness's `deriveReviewKey` puts it together. What stands in
it is read once more after that table, against the return's own `round` and against this landing, by `test_range_names_landing`, the
rule a report's range is held to. So the clean return of an earlier landing is refused, and the honest one of another node is not: the
table of `test_report_names_landing` below holds for it row by row, `not a clean return · key` standing for `forged · landing`. A
landing disposed already is printed over a return of another one too, and nothing is written.

A deferred return is no result (DEPL-dShippedRelease-114): an agent of that review died, so the field stays as it was, the close is
held on it, and the harness is run again. `<pending>` names the agents that never came back, `-` where the return names none. A
landing disposed already is printed over such a return too. A `complete` return reaches a passed close with no owner item, so a clean
review is never a matter for the owner.

It writes nothing in any row but the first. The write goes through `policy_edit.py`'s
`write_guarded`, a temporary file and a rename, so a disposal that raises, or answers anything but 0, takes the record written here away
again. The record stays in one case (DEPL-dShippedRelease-144): the landing's `review` names it by then, since the field's write landed and
its answer was lost, or nobody can read whether it does. A second run then disposes the record that is there. The note is one of two, so none
states a second verdict. The range in the record is the one the `key` names, so the term `landing` reads there what the review ran
over. What this does not check: that the harness wrote the return, since its `key` is no signature and a session that can write a return
can write its key, and which round of this landing's review a return is of, since each round ran over the same commits.

A review that nobody can finish has no report either: its agents died and are not run again, or a finding stays without a verdict.
`run_reason_disposal(sha, reason, root)` (DEPL-dShippedRelease-130), the verb `dispose-with-reason <sha> --reason <text>`, ends it by a
person's word. `write_reason_record(sha, reason, ref, root, base)` writes a report that reads `BLOCKED` over one confirmed finding, whose
`reason` cell holds that text, whose `lens` is `owner` and whose `ref` is `landing:<sha8>`, or `pin:<class>` where the pin refuses. So the reason is filed as one patch request,
and the field reads `disposed · 1 finding(s) · <record>`:

| the reason, or the landing | `dispose-with-reason` | exit |
|---|---|---|
| any text, on a landing whose range the pin answers | writes the record and disposes it | the disposal's |
| blank, or `-`, which the harness writes for an empty cell | says so | 2 |
| a landing disposed already | prints the field | 0 |
| a range the pin refuses | prints `no range · <class> · <why>`, writes a report that states none and disposes it, as `test_pin_excused` admits | the disposal's |
| a pin that is a dead probe, or a landing whose record names no unit | says so | 2 |
| any text, in an install with no review harness kit | prints `no workflows kit` | 2 |
| another record of this landing there already | as `record-clean` | as `record-clean` |

It writes nothing in the rows that exit 2. `test_pin_excused(facts, verdict, sha, root)` is the one way a report without a range names a
landing (DEPL-dShippedRelease-125): it reads `BLOCKED` on one confirmed finding whose `ref` is `pin:<class>`, and the pin refuses with that
class now. A report without a range that is any other, by its verdict, its `ref` or its rows, files nothing, `report states none`, exit 2,
and is `forged · landing` at the close (DEPL-dShippedRelease-131). On a node where the pin answers, the same report disposes nothing either,
so run this verb first on the node that landed the commit. The close holds on `pin now answers` there and calls nothing forged, and
`--deploy review --refire` fires the review that is possible now (DEPL-dShippedRelease-144). `read_landing_records(sha, root)` is every
record these two verbs left of a landing: where there are two, neither verb writes or disposes any, and both are named.
`render_cell` folds the reason as the review harness folds a cell, each run of line ends to a space and each bar escaped, so no reason
makes a second row, a heading or a verdict of its own.

Both verbs write by one opening and one road. `render_landing_record(units, base, sha, round, verdict, title, body)` is the only place
that spells a report's opening, `read_undisposed_landing` prints what stands on a landing disposed already, and `write_landing_report`
puts the record there once and disposes it. What none of them checks: who gave the reason, and that it is true.
`check_opening_sites(source)` holds the module to that opening (DEPL-dShippedRelease-138): the label of the range is the one constant
`LANDING_RANGE_LABEL`, which that function alone reads, so no reader of a report goes by a label that each writer words as it likes, and
the binding line is spelled there alone. The plants `opening-one-writer` and `opening-second-reader` of `--selftest` ask it, and so does
the case `engine-walk`. What it does not check: any other module, and a text put together at run time.

The table of findings has one parser, the review harness kit's, and this kit writes it in one place. `check_table_sites(source)` holds
`deploy_items.py` to that: it walks the module's syntax tree for the heading that `write_reason_record` spells, and a second place that
spells it, or a comparison with it, is a miss that names the function. Two callers ask it, the cases `table-one-writer` and
`table-second-reader` of `--selftest`, the second over a planted reader, and the case `engine-walk` of `deploy_fixture.py`. What it does
not check: another module, a heading put together at run time, and a reader that goes by the columns alone.

Any push grant can write that field, so `check_landing_review` lets the close pass on two readings alone, and each only where
`check_review_field` finds it borne out by what no writer of the field controls (DEPL-dShippedRelease-73):

| `review` | the close |
|---|---|
| `not-placed · <value>`, and `read_review_cause` places no review of the landing | passes, printing `landing review — <sha8> · not placed · <value>` |
| `disposed · <n> finding(s) · <report>`, and each term of the table below holds | passes |
| `pending`, `unfired` | held, the word itself |
| `disposed` and any other text, where a term does not hold | held, `forged · <term>`, the first that fails |
| `disposed`, each other term holding, on a node whose pin refuses the landing | held, `pin refused · <class> · <why>` |
| `disposed`, each other term holding, on a node that derives an older tip than the report starts at | held, `unpinned · <why>` |
| `disposed`, each other term holding, over a report whose range has a name for an end | held, `range unreadable` |
| `disposed`, `path` and `verdict` holding, in an install with no review harness kit | held, `no workflows kit` |
| any other value, an empty or absent field, or a `not-placed` not borne out | held, `forged` |
| a record that does not read | held, its state |
| a placement, a default branch or a report's findings that do not read | refused, exit 2 |

`read_review_cause` reads the policy and the build's folder as the landed commit holds them, through `read_breakpoints` with that
commit as its `at`, for the verb that writes `not-placed` and for the close alike, so nothing changed since turns an honest
answer into a forged one.

`read_landing_report(slug, value, root, rev)` (DEPL-dShippedRelease-83) is the one read of a `disposed` field: it answers the
count, the path and the text of the report, or `None`. `check_review_field` tests these over it, in this order:

| the term | it holds where |
|---|---|
| `path` | the value parses, its path sits directly under the build's `reviews` folder and ends in `.md`, by `test_report_path`, and a file is there in the commit read |
| `verdict` | the report states one member of `REPORT_VERDICTS`, by `read_report_verdict`, and `test_verdict_borne_out` holds: `BLOCKED` with no finding is refused |
| `count` | the count the field states is `derive_report_count` of the report, which one that lost its table, or that lists a finding nobody judged, has none of |
| `landing` | the report's first line binds it as a `diff-review`, by `test_report_bound`, and the one range its opening states is this landing's, by `test_report_names_landing` |

The two askers of the close's terms read the report in two places. `--deploy close` reads the tip the
remote advertises. The records landing that brings the report reads its own HEAD, since no tip holds the report before that push.

`read_report_verdict(text)` (DEPL-dShippedRelease-84) is the one read of a report's verdict: the text after the report's only
`## Verdict:` line, or `None` where there is no such line, a second one, or a text outside `REPORT_VERDICTS`. `dispose-landing`
asks it and `test_verdict_borne_out` before it files anything, so it writes no field that the close then calls forged. The set
is the one the memory-tree kit's `check-memory-hygiene.sh` grades review records by in its check 22, and `check_verdict_set(case)`
holds the two equal: it reads that script's own compares and names `REPORT_VERDICTS` where they differ. Where that kit does not
resolve it prints `not graded · no memory-tree kit`.

Each row of `VERDICT_SETS` is one such pair, of verdicts or of other words two kits have to share, asked by its name:

| `case` | the constant | the script | what is read there |
|---|---|---|---|
| `verdicts-one-set` | `REPORT_VERDICTS` | the memory-tree kit's `check-memory-hygiene.sh` | the literals its check compares a verdict with |
| `row-verdicts-one-set` | `REPORT_ROW_VERDICTS` | the workflows kit's `tier2-review.js` | what its ledger writes for a finding, and what its verify schema asks a skeptic for, each with the ledger's word for no verdict |
| `clean-words-one-set` | `CLEAN_WORDS` | the same script | the `exit` and the `note` of each return with no report, in the arm that did not defer, the opening of its `shape` line with the kind a run has where its caller names none, and the opening of its `key`, whose two ends are cut to twelve digits |

Two callers ask each row: `--fixture --plant <case>`, a case of `--selftest`,
and the case `engine-walk` of `deploy_fixture.py`, which the `deploy items` leg runs. A word more on either side, or one respelled, is a
miss there. What the last row does not check: the counts of a clean return, and a third clean return that the harness puts together in
another way than those two.

`read_report_facts(text, root)` (DEPL-dShippedRelease-116) is how this kit reads a report's findings and its range. The table under
the report's appendix has one parser, the review harness kit's `read_appendix_table`, and the range its opening states has one, that
kit's `read_report_range` (DEPL-dShippedRelease-109). Since a kit imports no sibling both are asked as one process,
`review_replay.py --facts -`, the report's bytes on its stdin and one line of JSON back: `table`, `rows`, `why`, `range`,
`kind` and `shape`. A line without `kind` or `shape` is a dead probe, as one without a range is. A `null` in `kind` says that the
report has no binding, and one in `shape` that it has no line of the harness's to count by. It is
bounded by `WAIT_BOUND_S`. Its answers and its failures are three kinds, and none stands for another:

| the reader | `read_report_facts` | the close | `dispose-landing` |
|---|---|---|---|
| answers `ok`, `no-appendix` or `malformed`, a range, `none`, `ambiguous` or `symbolic`, a kind or `null`, and a count, `-` or `null` | returns it | grades the report by it | files the rows, or refuses the report, exit 2 |
| is not in this install | raises `LookupError` | held, `no workflows kit`, exit 3 | `no workflows kit`, exit 2 |
| does not start, exits other than 0, runs past its bound, or prints no JSON or JSON without those facts | raises `ValueError`, `dead probe` and why | refused, exit 2 | refused, exit 2 |

`derive_report_count(facts, verdict)` (DEPL-dShippedRelease-85) is how many findings a report confirms, and `dispose-landing` writes its
answer into the field that the term `count` then holds to it. It counts what `derive_confirmed_rows(facts, verdict)` lists, the rows whose
`verdict` cell reads `confirmed`, and those same rows are what `write_review_patches` files.
A table that cannot be counted by raises, and says why: one that is `malformed`, which has no `id`, `lens`, `ref` or `verdict` column,
no separator line under its head (DEPL-dShippedRelease-143), a row that is not as long as the head or a row below the end of the
table (DEPL-dShippedRelease-137), or a confirmed finding with no id of its own.
`dispose-landing` then files nothing, exit 2, and the close reads `forged · count`.

A finding that nobody confirmed or refuted is no finding to file and none to leave out: the review is not over. `derive_confirmed_rows`
asks `check_row_verdicts(rows)` for those rows first (DEPL-dShippedRelease-118), whatever the report's verdict:

| the `verdict` cell | the row |
|---|---|
| `confirmed` | is counted and filed |
| `refuted` | is passed over |
| `uncertain`, a skeptic could not say, or `unverified`, none gave a usable answer | is flagged |
| anything else, an empty cell and `Confirmed` among them | is flagged |

One flagged row raises `RowsUnjudged`: `dispose-landing` prints how many there are, files nothing and exits 2, and the close reads
`forged · count`. The field stays `pending`, so the close is held until the review is run again. Nothing raises that wait to the owner
yet (DEPL-dShippedRelease-106).

An agent copies the table into the report, so a copy that lost a row agrees with itself. `derive_confirmed_rows` therefore holds the
rows to the one number the report states apart from them, `shape` (DEPL-dShippedRelease-117). Both callers ask that one function:

| `shape`, over a table that reads | the rows |
|---|---|
| their own number | are the count |
| another number | `ShapeDiffers`: `dispose-landing` prints both numbers, exit 2, and the close reads `forged · count` |
| `-`, a line with no count, or `null`, no such line | are the count, and nothing compares them |

The line is never the count itself: the rows are what gets filed.

A report that lost its table or its rows and one that never had a finding confirm nothing alike, so the count cannot tell them apart.
`derive_confirmed_rows` therefore asks `check_report_table(facts, verdict)` ahead of that compare, which goes by the report's verdict,
by its rows (DEPL-dShippedRelease-136) and, where it has no table, by that same line (DEPL-dShippedRelease-115). The harness writes
no table over no finding, so one with a head and no row is a copy that lost them. Both callers ask it through that one function. Which
rule answers which report, the first line that fits:

| the table | its rows | the verdict | `shape` | the answer |
|---|---|---|---|---|
| `malformed` | - | any | any | raises, and says what is wrong with the table |
| none | - | `CLEAN` | `null`, no such line, or 0 | passes, and counts none |
| none | - | `CLEAN` | another number, or `-` | `AppendixMissing` |
| none | - | `CLEAN WITH FIXES`, `BLOCKED` | any | `AppendixMissing` |
| reads | one that nobody judged, whatever stands beside it | any | any | `RowsUnjudged` |
| reads | none | any | any | `FindingsMissing`, `table holds no row` |
| reads | none that is confirmed | `CLEAN WITH FIXES`, `BLOCKED` | any | `FindingsMissing`, `no confirmed row under <verdict>` |
| reads | any other | any | any | passes, and the compare above follows |

On `AppendixMissing` and `FindingsMissing` `dispose-landing` prints the line, files nothing and exits 2, and the close reads
`forged · count`. A field that counts 0 over a `BLOCKED` report is held ahead of them, by the term `verdict`.

`test_report_names_landing(facts, verdict, sha, root)` (DEPL-dShippedRelease-90) ties a report to its landing by the words of the review. The
`range` of its facts is stated between the report's first line and its `## Verdict:` line, by two hex ends and whatever its label, and
it has to be this landing's: its head a prefix of `<sha>`, its base a prefix of the tip before the landing, seven digits or more. A
report that reads `none`, an end of fewer than seven digits among them, or `ambiguous`, a second range, names no landing, and
neither does one whose first line is no `diff-review` binding, whatever its range (DEPL-dShippedRelease-112). The two ends alone are
`test_range_names_landing(start, end, sha, root)`'s, which `record-clean` asks of a return's `key`. One that reads `symbolic`,
`HEAD` or a branch for an end, raises `RangeUnreadable`: nobody can compare it, so it is no other landing's range either, and the
close holds on it and never calls it forged. That is a word on the report, where `unpinned` is one on this node and another node may
answer. The tip before the landing is the one the review was pinned from: `read_pin_range(sha, root)` (DEPL-dShippedRelease-109)
asks the harness's own `review_pin.py --landing` for
its `base` and where that is from. A refusal of the pin raises `PinRefused`, its class first, a landing whose range writes no one run
record among them, and the close holds on `pin refused · <class>` (DEPL-dShippedRelease-125). A pin that does not
start, answer in time, name a class or print a base is a dead probe, which `close` and `dispose-landing` refuse, exit 2: a clone cut
short is one, where the pin names none (DEPL-dShippedRelease-131). The pin takes the tip from
`outcome`, so two nodes can answer two of them for one landing, the one derived from the graph never the later:

| the report starts at | the node whose lander recorded the tip | a node that derives it |
|---|---|---|
| the recorded tip | passes | passes where it is the derived one too, else `unpinned` |
| the derived tip | passes: the range is the wider one | passes |
| a commit between the derived tip and `<sha>` | `forged · landing` | `unpinned`: it may be the recorded tip |
| any other commit | `forged · landing` | `forged · landing` |

A node that has no record and derives no tip answers `pin refused` for every report that ends on `<sha>`. So an honest report of one
node is never called forged on another. `dispose-landing` refuses what reads `unpinned` too, exit 2, and says why.

What this does not check: that whoever wrote the range read it, since a session able to land a report can state any range in it;
that a `CLEAN` report which lost both its table and the harness's line had no finding; that one which lost that line and kept a
refuted row had no confirmed one; that the
harness's line and the table were not changed together, or that a line which lost its own spelling was meant as one; that a row nobody
judged was not lost with its line's `unverified=` still counting it, since that number is not read; that the hygiene script reads
the line as this kit does, since the compare is of the two sets alone; and
a trigger that fired where the field was then not written, or two walks at once, each of which fires a second review of the
one landing.

`check_unleased` asks one of two things. Where `test_carry_forward_landing` finds a `DEFERRED` row in the build's units table at
the landed commit, the landing owes the slug another run (DEPL-dShippedRelease-69), so the driver's closer, which asks the verb
`carry-forward --slug <slug> --sha <sha>`, hands the build lease over and with it the lease of each unit that verb names. The
verb exits 0 and prints the units, 1 and `no unit deferred`, or 2 and `dead probe` on a landing it cannot read: a commit this clone
lacks, no README of the build in it, or a units table with no row that reads, which is no table of finished units
(DEPL-dShippedRelease-138). The closer takes neither exit without its line. The term then reads no lease's state, which is the next run's by now, but whether the hand-over happened
(DEPL-dShippedRelease-95). The record's `handover-epoch` is a claim, so `check_handed_over` takes it only where nothing it can
read denies it (DEPL-dShippedRelease-123): it is no earlier than `record-epoch`, the epoch `read_lease_epoch` finds by the
driver's `--lease status` is at or past it, and `read_handover_epoch` finds that landing handed over at that epoch.

| the landing | what `check_unleased` answers |
|---|---|
| carried units, and each of the three holds | passes, `carried · epoch <n> ≥ <the hand-over's>` |
| carried units, and the record, the lease, its epoch or its history does not read | held, `dead probe`, or the record's state |
| carried units, and one of the three fails, or `handover-epoch` is no epoch | held, `forged · handover-epoch · <why>` |
| carried units, and `handover-epoch` is `-` | as the next row, `--deploy unlease` named |
| any other | passes with the build lease terminal, no unit lease held and the mailbox closed |

A unit lease that reads `released` under a terminal build lease is nobody's and nothing would end it, so it holds no close
(DEPL-dShippedRelease-161). `read_handovers` is the one reader of the hand-overs on a lease's history. Over it `read_handover_epoch`, the verb `handover-epoch --slug <slug> --sha <sha>`, finds a hand-over in the
lease's own history, by the line `handover: <sha>` its record ends on, exit 1 for none. The closer asks it first and again after
the release, so a walk killed between the two writes is finished with the epoch of its own hand-over, and `notify` asks it so
that no notice goes into the next run's mailbox. The verb `handover-landing --slug <slug> --epoch <n>` asks the same history the other
way, for the driver's `--lease released`: exit 0 and the landing, 1 for none, 2 where a record names a landing and is no release. A
lease released by hand names no landing, so no epoch of one bears a hand-over out. What this does not check: who wrote the
lease's history, which any push grant can.
`test_spec_run_landing` asks something else: whether every unit is deferred, so that the landing carries no product.
`build-status --slug <slug> --sha <sha>` prints a build's status word at a commit, exit 0 where
that is closed, for the driver's `--lease acquire --for draw`.

THE WAIT FOR A RELEASE (DEPL-dShippedRelease-5). A landing whose record reads `closes: after-release-verifies` closes once its
release ended. `run_release_step(build, sha, root)` moves that hold as far as the records on the remote let it go, and every caller asks
that one function: `--deploy released`, the walk's item; `released-wake`, which the runtime kit's sweep runs where the end of a
release or an owner's answer arrived; `release-hold`, which it runs past the deadline; and `close`, held on `check_released`. The
first line that fits is what it does:

| what the remote holds | what it does |
|---|---|
| the hold's chain ends on `verified` or `close-unreleased` | nothing more: the close may go on |
| the newest end of a release that contains the commit reads `verified` | writes `verified`, with that record's id |
| no environment in `release.environments`, or no integrations kit | what `policy-file.on-missing-expansion` says: exit 2, or a reported pass |
| the chain ends on `parked`, or on the `KEEP_WAITING_LIMIT`th `keep-waiting` | `check_keep_waiting_limit` (DEPL-dShippedRelease-30): writes `parked` where it is not there yet, closes both waits, and prints `released — <sha8> · parked at the third keep-waiting answer`. No later ceiling asks |
| the owner's item is answered | writes the answer once, and reads again |
| the item is open, a release ended otherwise and no answer names that end yet, or the deadline passed | the item raised, or found, and the wait `release-hold` on the answer |
| anything else | the wait `deploy.released`, with the seconds `derive_release_clock` leaves |

The chain is `refs/gov/release-hold/<build>/<sha>`, one commit per answer, `write_hold_answer` its one writer and
`read_hold_answers` its one reader. `measure_keep_waiting`, the verb `measure-keep-waiting <slug> <sha>`, counts its `keep-waiting` answers, and
one more than that count is in the item's key, so an answer counted twice writes nothing the second time, and each ceiling asks one
question. An answer is mail to the project, posted under the project's name and not the build's, so the wait on it looks at
`refs/gov/mail/project/`.

A parked hold ends by a release that verifies, or by the owner's `hold-close <slug> <sha>`, which writes `close-unreleased` and runs what a
wake runs. It is admitted where `policy_edit.py`'s `check_terminal_proof` finds an interactive terminal, and refused before any read
elsewhere, exit 2, so an agent's shell ends none. A pty wrapper that gives an agent a terminal passes, as it does for that kit's other
owner verbs.

`derive_release_clock` counts `build.release-ceiling` from this node's first sighting of the landing record, or of the last
`keep-waiting`, by the change feed. A node that never saw it counts nothing as elapsed.

No step holds a hold in memory. The sweep writes the wait `raised` before it runs the outcome, and `run_release_hold` closes that wait last, after
the item and the wait on its answer, so a node that dies in between leaves a `raised` wait, which the next sweep runs again to the
same item. Under `close-only` the item `released` raises none, since `unlease` is about to prune the build's mail with it: `close`
asks, after that. A hold that ended goes on to the close by the walk from past `item.deploy.snapshot`, as the items before it
commit in the tree they run in, and a sweep's tree is anybody's. A close another term holds, exit 3, is asked again
`CLOSE_AGAIN_S` seconds on.

What this does not check: who wrote the end of a release, which any push grant can. A reply to the item that is no answer, one with no
terminal proof among them, leaves the item open here, and `run_release_step` goes on waiting; the runtime kit's `owner_items.py read` says
on standard error what the reply lacks.

`close` judges the terms and writes nothing: exit 0 says the default branch is owed row T3, exit 5 that it holds it. The
driver then has `landing-records --closing` record that row through `loop_transition.py record`, `release-outcome` a field
of it where one is given, in a worktree of its own, and lands it by the lander's `--records-after-close`, since the lease
that `check_unleased` finds over, or another run's, can fence nothing (DEPL-dShippedRelease-68).

WHOSE LEASE LETS IT BY (DEPL-dShippedRelease-94). `test_late_records_lease(slug, root)`, the verb `late-records --slug
<slug>`, is asked by `close` before it owes the driver a landing, and by the lander before its turn and again before each
push. It exits 0 or 1 and prints one line, `late-records — <slug> · terminal`, `· carry-forward · <cause>` or
`· refused · <why>`, and 2 where a read is dead, on which the close holds as `dead probe` (DEPL-dShippedRelease-125):

| the lease, by `--claims` and the driver's `--lease fence` | the newest landing defers a unit | exit |
|---|---|---|
| `terminal` | either | 0 |
| `released`, or no lease on the remote | yes | 0 |
| another run's | yes | 0 |
| this session's | either | 1, since the plain `--land` is fenced on it |
| not terminal | no | 1 |
| not read: `--claims`, `offline`, exit 2, a record that reads `unknown`, or a line or a cause it does not know | either | 2 |

A slug names no commit, so `test_newest_carried` takes the landing off the landing records: the one no other recorded landing
of the build contains. What this does not check: a lease the next run takes between the last read and the push, beside which
one landing of records alone then reaches the default branch.

The records landing before a close asks `check_close_due`, its last three terms, while the lease is still live, so the
transition rides the landing that carries the mailbox's copies: `run_landing_records`, the verb `landing-records`, commits
those copies, the review records of the build's `reviews/` and that transition, and refuses a tree holding any other work.
Exit 5 of `close` or `landing-records`, `NOTHING_OWED`, is its word for nothing left to land, so no crash reads as one. A filed red
declares the runtime kit's wait `core-settled`, its clock the landing record's first commit.

What the walk does not check: that the lander was reached through it, since `--land` reads no comparison record; a mail ref
holding only owner items, which the sweep may raise about a build that is over and which keeps no mailbox open; and a
core verdict written between a close's read of it and the wait it declares, which the wait's deadline answers.

`deploy_fixture.py --all` runs `CASE_JOBS` cases at once, each in a process and a temp directory of its own, and prints
each case's lines whole and in the declared order. A case past `CASE_BOUND_S`, or one that ends without its closing
line, is a miss by name.

```bash
python <prefix>/loop/deploy_items.py read-landing <sha> [--root <path>]
python <prefix>/loop/deploy_items.py check-distill <sha> [--root <path>]
python <prefix>/loop/deploy_items.py read-core-verdict <sha> [--root <path>]
python <prefix>/loop/deploy_items.py core-settled <sha> [--root <path>]
python <prefix>/loop/deploy_items.py derive-red-key <sha> [--root <path>]
python <prefix>/loop/deploy_items.py released | released-wake | release-hold | measure-keep-waiting | hold-close <slug> <sha> [--root <path>]
python <prefix>/loop/deploy_items.py dispose-landing <sha> <report> [--root <the return's root>]
python <prefix>/loop/deploy_items.py record-clean <sha> <return.json> [--root <path>]
python <prefix>/loop/deploy_items.py dispose-with-reason <sha> --reason <text> [--root <path>]
python <prefix>/loop/deploy_items.py publish <sha> <url> [--root <path>]
python <prefix>/loop/deploy_items.py check-wired [--root <path>]
python <prefix>/loop/deploy_fixture.py --all
python <prefix>/loop/deploy_fixture.py --case distill-empty-join
python <prefix>/loop/deploy_fixture.py --case squash-refuse
python <prefix>/loop/deploy_fixture.py --case engine-walk
python <prefix>/loop/deploy_fixture.py --case release-ceiling-twice
```

## The transition record

`loop_transition.py` (TOOL-dDeclaredLoop-3) records a build's stage move three ways, the channels the
policy key `transitions.record` selects, any non-empty subset and all three by default, read through the
policy kit's `resolve` at one revision per move: HEAD for the writer, each trailer's commit for the check.

```text
Gov-Transition: <from> -> <to> · build=<slug> · item=<tag> · sha=<sha8>[ · <name>=<value>]...
<date>-build-<anchor id>-transition-<n>.md   Build · From · To · Item · Sha · then each extension field
transition — <slug> · <from> → <to> · <item tag> · <sha>
```

The trailer is the source. The log record is the memory-tree kit's typed `transition` kind, written
through its `write_record` under the lowest unit id a spec H1 under the build defines; a move made
before the build's first spec writes none, and the next move after it back-fills one per earlier
trailer. The micro-format line is printed, never stored, by `render_transition_line` from
`TRANSITION_LINE`, and the charter's micro-format block defines it, the owner's progress line
`PROGRESS_LINE` defined beside it. An extension field's name is one of
`TRANSITION_FIELDS`, which holds `stand-in`, written where the item has a `[[stand-in]]` row,
`composition`, the pin the writer derives on every move and refuses from a `--field` (`composition.py`),
and `scenario` and `scenario-settled`, the build's scenarios and any conflict settled between them, which
the writer derives through `scenario.py`'s `derive_move_scenarios` and refuses from a `--field` too, and
`budget` and `draw`, `BUDGET_FIELDS`, a move's rework budget rows, which the writer derives through
`budget.py`'s `render_budget_fields` where a set without `log` leaves the build no record, and refuses
from a `--field` as well, and `disposed`, the mail the move disposed, derived and refused as they are,
and `release-outcome`, what a build's release came to, which `--deploy close --release-outcome` gives.

**The mail guard** (KICK-dKeptSession-5 S9, S10). After the set is read and before `derive_move`, the
writer runs the unattended kit's `--mail read <slug>` once, `read_mail_rows`, under
`MAIL_GUARD_SECONDS`, its bash the inline resolver's. The acks follow the computed move
(KICK-dKeptSession-79 S2): `derive_move`, the patch hold, the witness checks, the field loop, the tree
verdict, the stand-in, the composition, the disposal over the read's rows, `derive_move_scenarios`, the
VALUE check and the staged-index check all run first, each reading and refusing and writing nothing,
so a move refused by any of them posts no ack. Only then, over that one read, does the move acknowledge each
notice it has consumed, `write_consumed_acks` (KICK-dKeptSession-42): every open `landed`, `superseded`
or `withdrawn`, and per parent holding an open `confirmed` or `changed` of subject `interfaces
<parent>`, one `check_parent_interfaces` call, whose `interface — current <id>` line consumes that row
and every such row of the parent it supersedes, one whose `content-key` equals the current row's or
which `derive_mail_chain` places before it (KICK-dKeptSession-53): the chain is placed over every
message the parent wrote, a row preceding a later `seq` on its ref and, through the `after` of the ref's
`seq` 1 row, every row of the session it took over, transitively, never by `first-seen` or arrival, and
a row the chain places after the current one or cannot place stays open. To order a parent's notices
the move also reads every message that parent wrote, with the unattended kit's `--mail read <parent>
--local --sent`, from the copy its first read fetched (KICK-dKeptSession-61), so a take-over naming its
predecessor's message to another dependent still places it, while the ids acknowledged stay the rows of
the build's own read; a chain read that does not answer prints `mail — interfaces <parent> unread ·
<why>` and acknowledges nothing from that parent. The acks are all or nothing
(KICK-dKeptSession-55): the consumed ids are computed first, posting nothing, and posted only where every
`open` row of the read is consumed; otherwise none is posted and the refusal names every open row, so a
consumed `withdrawn` beside an open `question` stays open and is never acknowledged unread. The
consumed ids are posted in one call of the
unattended kit's `--mail ack <slug> <id> [<id> ...]` through `breakpoints.py`'s `run_sourced`, which
lands every ack in one ref update or none (KICK-dKeptSession-62), a posted call printing `mail — acked
<kind> <id> from build:<parent>` per id on stderr as it happens, so a move refused after the acks
still shows it, a failed call `mail — ack not posted <id> · rc <n|->` there per id, and a check
that does not read `mail — interfaces <parent> unread · <why>`. A `question`, `intake` or `overlap` is
never acknowledged, nor a `confirmed` or `changed` the check neither names nor finds superseded. A row
still reading `open`, a message addressed to the
build or one of its units neither answered, acknowledged nor past its deadline, raises `MailHeld`, a
`TransitionRefused` printed `refused — <slug> · mail open <id> …`, exit 1, writing nothing; where every
row it holds is one whose owed ack was refused, for no `CLAUDE_CODE_SESSION_ID` or an origin out of
reach, `write_consumed_acks` has recorded each ack's own cause and the refusal names it instead,
`refused — <slug> · mail ack not posted: <id> · <the ack's first line>`, one per row joined by `; `
(KICK-dKeptSession-56 S32); a row
acknowledged here is disposed by the build's next move; `claim.py`
catches it before a row miss and prints `claim held`. A message this node first saw more than its
`deadline` hours ago reads `expired` (KICK-dKeptSession-24) and holds nothing. `mail — off`, no unattended kit, or a repository with no
`.unattended.conf` pass with one `loop: mail · unarmed · <why>` line; a driver no bash sees, a read
silent within the bound, or a non-zero read with no row is `mail unknown`, exit 2. Past the guard each
`answered`, `acked` or `expired` row no earlier move names is written into `disposed=<id>+<id>`, and
where the set holds `log`, `write_mail_records` writes one `mailbox-message` record per id, its fields
and its body in one `~~~~` block, after the move's own record and in its commit.

**The notices** (KICK-dKeptSession-7 S4, S9). On a move from designing to building, after the card
follow, `write_dependency_notices` posts the build's frozen interfaces to each build
`loop_transition.py dependents --build <slug>` lists, every one the "Child builds" line of the build's
own README's rendered `<!-- gen:build-edges -->` region names, the memory-tree kit's inversion of
`parents:` read by its `GEN_REGIONS` markers (KICK-dKeptSession-44 S20), so a dependent opened after
that README's last `gen_build_index.py --write` is not notified until the next render: the unattended kit's `--mail post` of kind `confirmed`,
subject `interfaces <slug>`, its interface `derive_interface_listing`'s bytes of `git ls-tree -r` over
the build's `spec/` folder at the transition commit (HEAD where the set makes none), its body that
commit's sha and `--pass <n>`, `<n>` the Design-exit ordinal, one plus the moves from designing to
building in the `read_transitions` result `write_transition` already holds (KICK-dKeptSession-35), so
a later exit is a new message rather than a duplicate the mailbox refuses; `changed` where
`read_mail_rows` over the dependent already holds a `confirmed` of that subject from the build. A
dependent whose mailbox does not read gets nothing and one `loop: notice · unread · <dependent> · <why>`
line; a failed post prints its line and, where it exits non-zero, `notice — not posted <kind> to
build:<dependent> · rc <n> · <its first line>`; neither fails the move. A refused or lost notice is
posted again (KICK-dKeptSession-56 S33): every other move after a Design exit calls
`write_dependency_notices` with `repost=True` over the latest exit's commit and ordinal, and per
dependent runs the unattended kit's `check_interface_notice <dependent> "interfaces <slug>" <listing>`
through `run_sourced` first, posting that exit's notice again only on its exit 1, `unconfirmed`; exit 2
or a raise prints the `unread` line, and a dependent holding the current interface is never posted to
again. The unattended kit's
`--landed` posts `landed` to the same list with `--pass <sha8>`, the landed sha's first eight hex, and
the same `notice — not posted` line for a refused post; a refused `landed` is posted again by running
`--landed <slug>` again, whose recorded exit posts once more, a notice already on the ref refusing as a
duplicate by its content-derived id. The position engine's dependency gate
reads the notices back through `check_parent_interfaces`, the confirmation that lets a dependent's Build
run under `deps.early-build`'s default.

**The progress** (KICK-dKeptSession-11). The policy key `notify.owner`, read in process at HEAD by
`read_policy_value`, the read `read_record_channels` makes of `transitions.record`, picks the events the
owner hears of as `progress — <slug> · <event> · <detail>`, `PROGRESS_LINE`, which
`render_progress_line` alone fills. `NOTIFY_OWNER_EVENTS` maps `turn-micro-formats`, the default, to no
event, `park-and-landing` to `park` and `landing`, `every-transition` to those and `transition`, and
`park-only` to `park`; `derive_owner_events` reads it. No value pushes anything. `loop_transition.py
progress --build <slug> --event <e> --detail <text>` prints the line where the value selects the event,
nothing otherwise, exit 0; an event outside the three is refused before any read, exit 2. `record`
reads the key once beside the set and, where it selects `transition`, appends the move's line, detail
`<from> → <to> · <item tag>`, after every other order line; a key that does not resolve is one `loop:
progress · unread · <why>` line there and never refuses the move. The unattended kit's `--park` and
`--landed` run the verb at a park that wrote and at each landing.

`record` (`write_transition`) answers the move by `derive_move` first, so a move no row holds prints
`refused` and writes nothing; it resolves the witness to HEAD or its ancestor, refuses a staged index,
and commits the records, or an empty commit, as `loop transition(<slug>): <from> -> <to>` with the
trailer where selected. `check` (`check_transition_channels`) holds each record to its trailer field by
field, names a record no trailer backs, prints `pending` while moves wait on the first spec and
`unstored` where the set stores nothing, and holds the two definitions in `AGENTS.md` to `TRANSITION_LINE`
and `PROGRESS_LINE`, each found by its head word (`check_line_definition`).
`read_transitions(build, repo)` returns the build's moves newest first, each with its `direction`
derived on read by `derive_direction` over this kit's definition. A backward move goes through the same
writer, channels and fields as a forward one, and `record` prints its direction on its
`loop: recorded · <from> -> <to> · <direction> · commit <sha8>` line; no trailer or record stores it. Both verbs exit 2 on a policy
refusal naming `transitions.record`, and 2 `unarmed` where the policy kit does not resolve, since this
kit takes no edge to it. `--fixture --plant <case>` runs both over a scratch repository: `default`,
`subset-trailer-line`, `subset-log`, `empty-set`, `log-drift`, `orphan-log`, `no-row`, `line-drift`,
`pre-spec`, `field`, and the two over `BACKWARD_MOVES`, three moves forward and three back:
`backward-rows`, printing each trailer and read with its direction, and `skip-backward`, the newest
record deleted so the check names the move back owing it; `descope-spent`, the move back refused on
a spent rework budget, then a descope; `mail-open` and `mail-disposed`, the
driver's conf and a bare remote holding an open question, then its `ack`; `mail-expired`, that
question carrying `deadline: 30`, first sighted 31 hours ago (PINNED) and never answered, disposed as
`expired` (KICK-dKeptSession-24); and the three over the
guard's launch, each rebinding the name the guard imports inside its function and restoring it:
`mail-argv`, the mailbox read's argv recorded and held to the located driver and `resolve_bash`'s
bash, `mail-no-driver`, the driver's locator over an empty directory, the move recorded unarmed, and
`mail-no-bash`, `resolve_bash` answering `None`, the move refused as `mail unknown`; `mail-read-crash`,
the read exiting 3 with no output, the move refused as `mail unknown` naming that exit, no commit
(KICK-dKeptSession-44 S29); and `deps-notices`, a dependent naming the build in `parents:` and the
build's README holding the region `render_edges` renders over it, the move out of Design posting it one `confirmed` keyed
over the listing at the move's commit and a second exit posting `changed`; `notices-two-dependents`,
two dependents and three exits from Design, back through B21 between them, each dependent reading one
`confirmed` and two `changed` whose commits carry `pass:` 1, 2 and 3; and `notices-refused`, the post
to the first dependent rebound to exit 1, the move still recording and printing its `notice — not
posted` line; `notices-repeat-key`, one dependent and three exits from Design, the spec edited after
the first exit alone, so the third repeats the second's listing, kind and key, its pass `3` alone
telling it apart, and every notice still posted; `notices-reposted`, the Design exit's post to the
first dependent rebound to exit 2, then B7, no exit, posting that notice again to it alone, each
dependent then holding one `confirmed` of pass 1 (KICK-dKeptSession-56 S33); and the ten over `write_consumed_acks`, each rebinding the launcher to record every ack
and restoring it: `acks-landed`, a parent's `landed` acknowledged by the move that records past it;
`acks-confirmed`, a `confirmed` keyed over the parent's listing at its lease's witness, acknowledged
over the real chain; `acks-superseded`, `check_parent_interfaces` stood in, a `confirmed` and the later
`changed` it names current both acknowledged, then another parent's pair under an unconfirmed check
refusing B5; `acks-failed`, one ack across B4 and B5, then an ack exiting 1 and one raising
`LookupError`, each on stderr, refusing B7 naming each ack's cause; `acks-no-session`, `acks-landed`'s
move with `CLAUDE_CODE_SESSION_ID` unset, the real ack refused and B4 refused naming its `no session id`,
the row still `open` (KICK-dKeptSession-56 S32); `acks-takeover`, a take-over's `changed` naming its
predecessor in `after`, keyed over the parent's listing and sighted before that predecessor's
`confirmed`, both acknowledged over the real chain and the chain read the same with their `first-seen`
swapped; `acks-later-key`, the check stood in naming the take-over's `changed` current and a later
`changed` pushed onto its ref as `seq` 2, through `placement.py`'s `write_fixture_gov_ref` and its
`parent`, left open, so B4 posts no ack and is refused naming all three; `acks-withdrawn`, a parent's lone
`withdrawn` acknowledged by B4, which records, its `mail — acked` line read off stderr;
`acks-withdrawn-question`, a `withdrawn` beside another parent's open `question`, B4 posting no ack and
refused naming both, the `withdrawn` read `open` after it; `acks-refused-witness`, `acks-refused-field`
and `acks-refused-scenario`, `acks-landed`'s `landed`, then B4 refused for `--witness deadbeef`, for
`--field composition=3f9c2a71`, or for a `ScenarioConflict` that `scenario.derive_move_scenarios`,
stood in, raises, each recording no ack call, the row read `open` and no ref under
`refs/gov/mail/tFix/` on the bare remote (KICK-dKeptSession-79 AC3); and `chain-two-dependents`, a parent's session
posting a `confirmed` to `tFix` and then to `tTwo`, and its take-over a `changed` to each, the first
naming in `after` the message to `tTwo`, so `tFix`'s own rows cannot place its `confirmed`: `tFix`'s and
`tTwo`'s B4 each acknowledge both their rows over the chain read of every message the parent wrote, its
chain line printing that read and `tFix`'s rows alone apart, then that sent read's four rows, each
`acked`, and the sent read of the sender's `build:` address refused; and the six over `notify.owner`: `notify-micro`,
`notify-park-landing`, `notify-every` and `notify-park-only`, B4 under that value, `NOTIFY_SETS`
committing it and `notify-micro` none, then a park and a landing run through `progress`, each printing
`loop: fixture · progress <n>`, the progress lines the three printed, `notify-shape`, an `AGENTS.md`
whose progress definition drops ` · <detail>`, owing the check one finding, and
`notify-composition-unread`, B4 under `every-transition`, then B5 through the pinned branch with
`composition.write_ended_orders` stood in to answer unread, owing B5's progress line beside its
`loop: composition · unread` line and no `loop: progress · unread` line, since the progress pair is
bound as `progress_events` and `progress_unread` (KICK-dKeptSession-79 AC6). `check --selftest` holds the
tree's own two definitions, then runs every plant, and is gov's `loop transition record` leg.

```bash
python <prefix>/loop/loop_transition.py record --build <slug> --from <state> --item <tag> --outcome <o> --witness <sha>
python <prefix>/loop/loop_transition.py check --build <slug> [--root <path>]
python <prefix>/loop/loop_transition.py progress --build <slug> --event <event> --detail <text>
python <prefix>/loop/loop_transition.py --fixture --plant default
python <prefix>/loop/loop_transition.py check --selftest
```

## The rework budget

Contract: TOOL-dDeclaredLoop-30, its merge rule TOOL-dDeclaredLoop-49 and TOOL-dDeclaredLoop-62, its adopter
route and its concurrent patches TOOL-dDeclaredLoop-67. `budget.py` writes a build's draw rows to its
newest transition log record, `<MEMORY_ROOT>/builds/<slug>/build/<date>-build-<id>-transition-<n>.md`, before
its first record to its run-state file, and to its `Gov-Transition` trailers under a set without `log`.
A log record only gains rows, so two worktrees drawing on one build's budget each append a row at its
end, where a text merge conflicts. The weighing `.gitattributes` records beside the transition-record
line: `union`, git's built-in driver, keeps both sides' appended rows with no per-node config, ours
first, and the reader re-derives the count from them; the row driver `merge=rows` conflicts on every such
pair, since a draw row is no `- ` bullet; and `union` introduced a duplicate in 147 of 151
`DECISIONS.md` conflicts, which is why that file keeps the row driver, while a draw row is only
appended. `union` keeps two byte-identical appended rows once, and the draw id every draw row ends in,
`<UTC yyyymmddThhmmssZ>-<6 hex>` (TOOL-dDeclaredLoop-61), keeps two draws two rows.
A class-keyed `%P` census in the memory-tree kit's `merge-rows.py` was weighed against `union` too:
keyed by draw id, the way that driver's `check_build_backlog` keys a build's `BACKLOG.md` by its path, it
would count each side's rows by class, and `union` is kept because a transition record is written once
and only appended to, and the draw id already keeps two draws two rows (TOOL-dDeclaredLoop-75 S33).

An adopter's tree carries the rule by one line of its own `.gitattributes`, since no descriptor key
installs a merge driver:

```
<MEMORY_ROOT>/builds/*/build/*-transition-*.md merge=union
```

After a draw appended to a log record, `draw` reads `git check-attr merge` on that record once, and
where it answers anything but `union` it prints one `loop: budget · notice · <record> merges as
<answer>, not union: add <MEMORY_ROOT>/builds/*/build/*-transition-*.md merge=union to .gitattributes`
line after the verdict, the root the module resolves. The draw stands either way; the notice is the
route. `origin --build <slug>` prints `loop: budget · origin · <slug|none>`, the build a patch build's
draws land on: `resolve_budget_root` (DEPL-dShippedRelease-69) walks from the build it patches through each claim's
`origin-slug`, or a patch's README where this node holds no claim of it, to the build that patches nothing, so a patch of a
patch draws on the root and never on the patch between, and a cycle or a chain past `ROOT_STEPS` is refused by name. The
plants `attr-missing` and `patch-of-patch` observe both. `count --build <slug> --item <item>` prints `count_returns`' answer for
one item, `<n> converging|non-converging`, its draws against `flow.route-backs`: the adopt program's
decisions verb draws one `re-dispatch` per below-floor round and reads it, so its round bound is the
budget's and never a caller's flag (TOOL-dLinkedLibrary-8 S6). `disposition --build <slug> --item <tag>`
prints `loop: budget · disposition · <tag> · <word> · <path>`, exit 0, for the newest disposition record of
that item, its path last, or `… · <tag> · unrecorded`, exit 1; the runtime kit's `ratify.py` finds the
commit of the owner's plan-gate record through it (TOOL-dWellOiledMachine-1003).

**The draw on a root** (DEPL-dShippedRelease-30). A patch build's draw, and each `release-retry`, is no row in a file: it is one
record on the root's build lease. `deploy_items.py`'s `run_root_draw` takes that lease with the driver's
`--lease acquire build <root> --for draw`, counts the budget by `read_root_budget` over the hold it has just made, and writes the
row with `--lease draw`, whose one push is the append and the release. The row is the record's `draw` key, the status is `landed`
again and the epoch one on. The count and the write are bound to one commit by `--after <tip>`, so no draw made between the two
is missed, and a hold is given back on every way out but a kill. A killed draw's hold is ended by the next draw: at once by one of
its own session, and by another's once it reads stale, `leases.expiry-hours` on. It answers one of these:

| Answer | `budget.py draw` | What happened |
|---|---|---|
| `drawn` | exit 0 | one record on the lease holds the row |
| `exhausted` | exit 3 | the lease was given back with no row |
| `contention` | exit 4 | the root's own run has the lease, live, paused or between two runs, or the root is still open, or another draw held it for `DRAW_ATTEMPTS` tries `DRAW_PAUSE_S` seconds apart. Nothing is drawn, and the caller's next act asks again |
| a refusal | exit 2 | the default branch holds no such build, or the remote did not answer |
| `off` | | the repository takes no leases, so the row goes to a file as every other draw's does |

**One red, one patch.** The patch a landing's red files is a request whose text is `default-branch-red <sha>` and nothing else, so
two nodes, or a cadence that finds the same commit red, file one key. `derive_patch_slug` gives that key one slug: the node letter
of the build that landed, `Patch`, and the key with each digit `0` to `9` written `g` to `p`, since a build slug holds letters
alone. `placement.py record` prints it as `slug: <slug>`, `claim.py body` refuses another, and the create of
`refs/gov/claims/<slug>` is the fence. A later filer reads `patch — already filed · <slug>`, exit 0, at `placement.py check` or at
its lost `--entry-claim`, and draws nothing. The case `double-filing` observes it over three clones.

`state`, `ending`, `target` and `count` read a budget by `read_drawn_budget`, the build's rows and the draws on this node's copy
of its lease, so a node that has not fetched a lease since a draw counts one fewer until it does; the draw itself reads the lease
it holds. No claim is read: two live patches of one root draw one after the other. The cases `concurrent-draws` and `patch-chain`
of `deploy_fixture.py` observe it over two clones.

```bash
python <prefix>/loop/budget.py draw --build <slug> --cause <cause> --item <item>
python <prefix>/loop/budget.py origin --build <slug>
python <prefix>/loop/budget.py count --build <slug> --item <item>
python <prefix>/loop/budget.py disposition --build <slug> --item <tag>
python <prefix>/loop/budget.py --fixture --plant attr-missing
```

## The policy file's guard

Contract: TOOL-dDeclaredLoop-2. Three modules, each reading the policy kit through `read_policy_kit`,
its directory put first on `sys.path` so its `guard` is never this kit's file of that name:

- `floor.py`: `FLOOR_INVARIANTS`, the floor's four members, `verdict-before-move`, `record-changes`,
  `guard-self` and `no-actor-witness`, and `read_floor(repo, rev=None)`, which reads the `[floor]`
  table at the landed revision through the policy kit's `read_revision`, every absent member `on`, an
  unknown member or a value other than `on` and `off` a `LoopError`, and every member `on`, the reason
  printed once, where the policy kit does not resolve or refuses. `floor.py get <member>` prints it.
  Its readers report at `off` instead of refusing: the pre-push hook's `gate RED` line, the guard's
  record step and push arm, `loop_transition.py`'s check, the guard's guard-self step, and
  `loop_lib.py`'s two refusals of an actor witness no list row names, `--grade-site`'s and `--check`'s.
- `guard.py`: the commit verdict, `--staged`, which the pre-commit block runs in place of the policy
  kit's minimal guard wherever this kit resolves; the push arm, `--push-range <base>..<tip>`, which
  the pre-push hook runs over a default-branch update; and the expansion rule,
  `check_expansion_value(key, value, points)`, over this definition's `[[selects]]` rows, each a key,
  a value and the layer point that value needs, and with `kit` and `anchor` the home of the optional kit
  that fills it and one file of that kit, whose absence from this install is refused as an undeclared point
  is (DEPL-dShippedRelease-22 S9), printed by the verb `--expansion`, which judges each
  `<key>=<toml value>` line on stdin by that rule, prints one `loop-guard: refused · stdin:<n> · <why>`
  line per refused pair or unreadable line, and exits 2 on any, else 0, so the policy kit's
  `presets.py load` reaches the rule by subprocess and copies none of it (KICK-dKeptSession-1 S8). One
  row, `build.closes` = `after-release-verifies` at `point.flow.release`, the release slot the core
  Flow row declares, is the presets' own. The verdict reads its rule from the landed revision:
  guard-self before the value's rule, the live run's admission before guard-self, a change record for
  every change, then `policy-file.guard`, the minimal guard run as a subprocess for every shape it
  admits. The run's admission is the minimal guard's `check_run_mandate` over the path each step judges:
  the list of guarded paths under every value, the policy file only where the landed `policy-file.guard`
  is `agents-with-reason` or `agents-within-mandate`. Under `owner-only` a live run's own change to the
  policy file is refused but for the raised cap, and the owner commits it from a terminal
  (TOOL-dBoundRoles-95); the value is the minimal guard's `read_guard_value`, one reading for each step,
  and a landed file that reads invalid is `owner-only` there, whatever an older revision set
  (TOOL-dBoundRoles-96).
  The help page's section "Who may change the policy file" is the user's statement.
- `policy_edit.py`: the policy file's one write path, `set`, `raise` and `propose`, each write through
  the guarded write, the block `guarded_write_py` it carries inline, writing the file and its change
  record, both staged, and printing the `Gov-Policy:` trailer line.

`guard.py --fixture --plant <case>` runs one plant's scenarios in a scratch repository under the host
temp directory, this tree's kits found beside this one, and prints each scenario `held` or `MISSED`;
`--selftest` runs every plant and is gov's `loop guard fixtures` leg.

```bash
python <prefix>/loop/guard.py --staged
python <prefix>/loop/guard.py --push-range <base>..<tip>
printf '%s\n' 'build.closes="after-release-verifies"' | python <prefix>/loop/guard.py --expansion
python <prefix>/loop/guard.py --fixture --plant raise-admitted
python <prefix>/loop/guard.py --selftest
python <prefix>/loop/floor.py get guard-self
python <prefix>/loop/policy_edit.py set review.max-rounds 4 --build <slug> --unit <id>
```

## The claim keys

`claims.py` (TOOL-dDeclaredLoop-8) keys a stored claim over its sources and trusts it by that key and
by its weakest source. `derive_claim_key` is `k1:` and the first sixteen hex digits of the SHA-1 of the
sources sorted bytewise and joined by NUL, `k1:?` before the digits where a source is spelled `?`.
`CLAIM_CLASSES` holds the five source classes strongest first, and `derive_claim_verdict` answers
`evidence`, `fresh` or `re-derived`; the `remote` class's age bound is the caller's, never this
module's. `derive_card_keys` is the orientation card's view and remote keys over the working directory
git runs in, and `CARD_CELL_CLASSES` joins each card cell to one of them. The card's `keys —` cell, its
replay's re-key and the sixth field of the unattended driver's `--claims --with-key` each find the module beside them by
`resolve_kit_dir`; it reads git alone, through its inline copy of the remote ladder, so it takes no
edge. `--fixture --plant <case>` runs one of `PLANTS`, and `--selftest` runs every case through
`run_selftest_cases`; it is gov's `loop claims fixtures` leg.

```bash
python <prefix>/loop/claims.py key commit=<sha> base=<sha>
python <prefix>/loop/claims.py verdict --stored <k> --class view --recomputed <k>
python <prefix>/loop/claims.py card-keys
python <prefix>/loop/claims.py --selftest
```

## The request key

`request.py` (TOOL-dPlacedRequest-19) keys an owner's request by its text alone, the key I11 names
`request_content_key`. `derive_request_content_key` is the first twelve hex digits of the SHA-256 over
the UTF-8 bytes of the memory-tree kit's `derive_content_key` of the text, so case, whitespace, ISO
dates, emphasis and links fold away and two typings of one request key alike; a text that normalises
to nothing is refused. `key <file>` reads the file as bytes and decodes them strictly as `utf-8-sig`,
so a byte-order mark never reaches the key, and refuses an undecodable byte by its offset with exit 2.
The unattended driver's `--request` finds the module by `resolve_kit_dir` and records the request under
that key. `--fixture --plant <case>` runs one of `PLANTS`, and `--selftest` runs every case through
`run_selftest_cases`; it is gov's `loop request fixtures` leg.

```bash
python <prefix>/loop/request.py key <file>
python <prefix>/loop/request.py --selftest
```

## The probe program

`probe.py` (TOOL-dPlacedRequest-7) is the tool of the probe program, the eight `item.probe.*` rows at step
`none`. `trigger` opens a probe for a cause the `[[trigger-cause]]` rows of the program `probe` hold,
read by `read_trigger_causes`, where the policy keys `probe.points`, `probe.raise` and
`probe.observations` admit it, and writes a `probe-trigger` record through the memory-tree kit's
`write_record`, or, for a request before placement, `<key>.probe-trigger.md` beside the request's text in
the git common dir's `requests/` store. `pin` writes the `probe` record's head and commits it alone before
any command runs; `design` appends one method entry until a run line freezes the record; `run` calls
`loop_witness.py rerun` once at the pinned commit; `judge` computes the verdict from the run lines against
the predictions; `return` prints the line the asking item is re-entered with. A role item's `probe`
outcome routes to `PROBE_STAND_IN`, and `check_probe_outcomes` refuses a role item without it and a probe
item with it. `--fixture --plant <case>` runs one of `PLANTS` in a throwaway repository and `--selftest`
runs every case through `run_selftest_cases`; it is gov's `loop probe fixtures` leg.

```bash
python <prefix>/loop/probe.py trigger --cause owner --asker <item tag> --subject <text> --build <slug> --unit <id>
python <prefix>/loop/probe.py --selftest
```

## The position engine

`position.py` (TOOL-dDeclaredLoop-7) answers where a build is and what runs next from witnesses alone.
`derive_position(repo, slug, definition=None)` reads the run branch's `--first-parent` commits and
their `Pass:` trailers through the memory-tree kit's `read_commits` and `derive_attribution` in the
`replace` view, the build's moves through `read_transitions`, each held by a build row through
`loop_table.check_recorded_move`, the tables through `read_transition_rows`, the items through
`loop_items.read_composed_items` at the build's pin (TOOL-dDeclaredLoop-26), the commit
`read_step_composition` reads from its newest move, or HEAD's where that move carries none, printed as
the read `composition@<sha8> · pinned` or `· unpinned`, gov's own rows where that composition is
unarmed in the tree, the witnesses its moves name through `derive_carried_witnesses`, the acceptance
records through `read_records` with `read_acceptance`, the run-state file's facts through the policy
kit's `read_run_fact`, and the default branch's remote-tracking tip. A parsed `definition` replaces the
shipped one and the composition for that call, which is how the plants are made in memory.
`check_recorded_move` matches a move to a build row by its item, its `from` through the expansion
`derive_from_states` shares with `derive_move`, and its `to`, `@prior` or `@reentry`, since a record
holds no outcome to replay.

Each unit's M2 state is the unattended driver's: `--plan` hands its rows over in
`GOV_POSITION_STATES` with the first undecided ask, each parent's derived phase, `RESUME_STALE_BOUND`
and the owed park sets, which the engine does not read, and the engine run standalone asks `--plan`
with the variable set empty, which answers with those lines in place of `next:`. A unit is `designed` on a READY spec, `built` on a pass
commit an acceptance record names, or, while the `acceptance` computed witness's writer has the
`ROUTE_STAND_IN` form, on its pass commit alone where no record names it, its `unit —` line then
ending `· acceptance unarmed` (TOOL-dDeclaredLoop-45), `tested` on the `gates-run` tip containing it, `deployed` on the
remote-tracking tip containing it. The build's step is its least-advanced unit's next step, and the
next item the first of that step whose witness does not hold and whose needs are witnessed, keyed
`<item>@<unit>#<inputs>` by `derive_instance_key`. The answer is one of `ANSWERS` by the spec's
precedence, `render_next_line` maps it onto `--plan`'s five shapes in `NEXT_SHAPES`, and every claim
prints with its key and verdict through `claims.py`. The driver's `--plan` prints that line as `next:`
and `--status` prints the engine's lines after its own; both find the module by `resolve_kit_dir`.

The engine reads the witness of three kinds of item itself: a step's exit, the unit table's forward items and an
item a recorded move names. For every other it asks `WITNESS_READERS` in `witness_readers.py`, one entry per armed
item tag, a reader `reader(repo, slug) -> (held, inputs)`, `held` a bool and `inputs` the witnessing commits, newest
first; an item no entry names reads `unread` (TOOL-dIndexedDesign-1). The build that owns an item arms it in one
landing: it adds the entry and deletes the item's `[[stand-in]]` row. An entry beside a kept row, or naming no
declared item, answers `invalid-input`. Two items are armed: `item.design.decompose`, held where the build holds a
committed `feature-design` record and the memory-tree kit's `design_lib.py --decompose <slug>` exits 0
(TOOL-dIndexedDesign-8), and `item.design.reentry`, held where it holds a committed `diff` record
(TOOL-dIndexedDesign-20).

`<slug> --mail-interrupts [--local]` (KICK-dKeptSession-10) prints the build's open mail as `interrupt —
mailbox` lines, `read_mail_interrupts` reading `mailbox.reads` through the policy kit's `resolve` and the
mailbox through the transition guard's one launch, `read_mail_rows`, with `--local` appended under
`local`; the kickoff engine's boundary verb runs it after a crossing, and every other call keeps the
`unarmed` mailbox line.

The `owner-decision` interrupts are the parked `decision` rows `read_open_decisions` finds open, their `cause`
`row`, and, its `cause` `hold`, a hold while the `phase` fact reads `HELD` (TOOL-aAnsweredPark-1), which replaces the interrupt wording of
TOOL-dDeclaredLoop-7, where every owed kind counted. A row is answered by its own disposition record, read
through `adapt.py`'s `read_newest_dispositions`: `Item` the tag `item.parked.<timestamp>` the interrupt
prints, ending `.2` on the second row of one timestamp, `Disposition` `answered` and a `Reason`, the newest tracked one of the tag deciding. A
row's reason ends in a tail `parse_decision_tail` reads (TOOL-dSettledFork-1), typed to the driver's `--park` as
`--pick <resolution>` or `--withheld <class>`: a picked row settles itself and every earlier untailed row of its
item unless its own record says a word other than `answered`, and each one prints a `NOTE · pick` line. A
withheld or untailed row stays open, and `derive_held_units` has it hold the unit its item's first word names
while that spec is open, or every unit under `withheld policy` naming the build or `flow.on-exhausted`. The pick
of the next item leaves out held units and the `DEFERRED` and `WONTDO` ones, so a row answers `awaiting` only
where no item can run. The driver's `--park` writes no row for an item, reason and tail already
parked, so a question asked again in the same words after its answer raises no interrupt and must be parked
with a different reason; a second `flow.on-exhausted` ending keeps the first row (ask TOOL-aAnsweredPark-6).
The record is written by `build_records.py new disposition`, and an agent types it, so the quoted words in its
`Reason` are the evidence. `<slug> --open-decisions` (TOOL-dSettledFork-2) is that reader's command line:
`render_open_decisions` prints each open row and `loop: open decisions · <n>` and derives no position, exit 2 where
the run-state file does not read, and the unattended driver's `--handoff --code owner-decision` reads its count.

`--fixture --plant <case>` runs one of `PLANTS` over a scratch repository and bare remote, the `FX_DRIVER`
plants over the unattended driver, and `--selftest` runs every case through `run_selftest_cases`; it is gov's
`loop position fixtures` leg.

```bash
python <prefix>/loop/position.py <slug> [--json | --next-line]
python <prefix>/loop/position.py <slug> --mail-interrupts [--local]
python <prefix>/loop/position.py <slug> --open-decisions
python <prefix>/loop/position.py --fixture --plant steps
python <prefix>/loop/position.py --selftest
```

## The stage claims

`stage_coverage.py` (TOOL-dDeclaredLoop-4) joins every part of the product both ways to the stage it
serves. A claim is a non-empty list of the `[[step]]` tags `check_loop` admits, or `["none"]`; any other
value is no claim. A dossier keeps its claim in its fence's top-level `stage` key, read through the
codebase-map kit's `load_map_tree`; a gate leg in its manifest row's last key `stage`; a workflow in
its `[[workflow]]` row's `step`; a role through its `workflow:` front-matter key, read by
`read_role_defaults`, and that row; and a hook in a `[[hook]]` row of the definition, one per key of the
map's `git-hooks` and `harness-hooks` inventories, its `{prefix}/` expanded to the tool root's
repo-relative path. `derive_part_claims` feeds the five populations and one owner, `stage-claims`, to
the memory-tree kit's `compute_coverage` with an empty baseline, so an unclaimed part and a stale claim
are each red; an empty population prints `unarmed` and is red. `derive_stage_witnesses` prints each
step's exit item and its witness class through `check_loop` and `check_witness_classes`, whose refusal
is the red. The codebase-map and roles kits are found by `resolve_kit_dir` with no edge, and the
module exits 2 `unarmed` where either does not resolve. `--fixture --plant <case>` runs one of
`PLANTS` in memory, and `--selftest` runs the tree, then every case, through `run_selftest_cases`; it
is gov's `loop stage coverage` leg.

```bash
python <prefix>/loop/stage_coverage.py
python <prefix>/loop/stage_coverage.py --fixture --plant stale-hook
python <prefix>/loop/stage_coverage.py --selftest
```

## The item kind

The items are a registered kind (TOOL-dDeclaredLoop-24): the kinds register's `kind.item` row names
`loop_items.py new` as its factory, `item-schema.toml` beside this file as its row schema, and the leg
`loop item kind` as its gate. A repository adds an item, or patches or excludes one of gov's, from its
overlay, `.governance/instructions.toml`, as it does any registered kind's row; its own item's tag holds
`adopter` at the schema's owner seat, segment 2. The schema declares each key of a gov item but `tag` as
a field: `needs` an open set widened by removing a need, `inputs` and `routes` open sets widened by
adding, `routes` patched whole, and `allow`, which no gov item carries, widened by adding;
`step`, `witness` and `outcomes` fixed by a principle, and `actor`, `allowance`, `returns`, `owner` and `script` fixed by their undeclared class. Its `[[fixed-row]]` set is each
step's exit item and the floor item `item.test.verdict`, which no repository row amends, supersedes or
excludes.

`check` composes the repository through the playbook kit's `overlay_rows.py compose --kind item`, run as
a subprocess, so this kit imports no playbook module; it exits 2, `unarmed`, where that kit does not
resolve, the schema is absent, or HEAD holds no definition. It then grades the definition holding the
composed rows: `check_program`, `check_witness_classes` and `check_item_declarations` above; the
`[[fixed-row]]` set joined with the step exits and the floor item, both ways; each `[[record-version]]`
row of the definition, its `fields` the hash of its kind's row in the memory-tree kit's record table, or, for
a kind that table does not type, of its record-kind registry row's schema fields (TOOL-dIndexedDesign-8),
refused when the hash moved while the `version` did not; and each record input of a composed item,
`<layer tag>:record-kind.<name>` or `...@<n>`, joined to an item of its needs closure returning that
kind at that version, an unversioned value reading the kind's current version. `new` appends one gov
item to the definition, grades the file as written and restores its bytes on a refusal.
`read_item_members` and `write_item_plant` are the step gate's `item` class. `--fixture --plant <case>`
runs `check` in a scratch repository holding a copy of the kits it reaches, with one plant committed,
and `check --selftest` runs `check` and every plant through `run_selftest_cases`.

```bash
python <prefix>/loop/loop_items.py check
python <prefix>/loop/loop_items.py check --selftest
python <prefix>/loop/loop_items.py --fixture --plant amended-cycle
python <prefix>/playbook/core.py new item <name> --step <step> --actor <kind:name> --witness-by <text> --owner <build>
```

## The stage kind

A repository's own stage is spliced between two adjacent gov stages (TOOL-dDeclaredLoop-25): the kinds
register's `kind.stage` row names `splice.py new` as its factory, `stage-schema.toml` beside this file as
its row schema, owner seat 1, and the leg `loop splice check` as its gate. The stage is a `[[stage]]` row
of the overlay tagged `step.adopter.<name>`, its `after` and `before` two adjacent gov steps A and B, its
`pin` the pin of the build row R from A's state on A's exit into B's state, and its `exit` an overlay
`[[item]]` tagged `item.adopter.<name>.<item>`, which the item schema's owner seats `[2, 1]` and
`check_program`'s `stages` argument admit. `derive_splice_rows` splits R into R1, from A's state into
`adopter-<name>`, and R2, from there on the stage's exit into B's state, each with R's outcome and
witness; every other row stays as shipped, and gov's `loop.toml` is never edited.

`check_splices` holds the frame: a stage naming a gov step tag a change record succeeds is re-pointed
through its `Successor` first; then the tag, no excluded gov step, adjacency in order, one stage per
pair, R held and pinned by `derive_row_pin`, the exit an item of the stage routing R's outcome to
`transition`, each stage item witnessed, and `check_program` over the composed items. `check` composes
both kinds at HEAD through `loop_items.read_composition` and reads `instructions.exclude` and the change
records; `new` validates, derives both rows through `loop_items.derive_new_item_row`, grades them in
memory and appends them to the overlay. Every plant but `factory` runs in memory over the definition.
`read_stage_members` and `write_stage_plant` are the step gate's `stage` class: gov's `[[step]]` tags,
witnessed by the change records, as the `item` class is. The move engine does not read the spliced table
yet.

```bash
python <prefix>/loop/splice.py check
python <prefix>/loop/splice.py check --selftest
python <prefix>/loop/splice.py --fixture --plant two-splices
python <prefix>/playbook/core.py new stage <name> --after <step> --before <step> --actor <kind:name> --witness-by <text> --owner <build>
```

## The upstream field, `upstream.py`

An `[[item]]` row may carry `upstream` (TOOL-dDeclaredLoop-29), a list of one-line inline tables `{ item =
"<tag>", gate = "record" | "measured" }`, a `measured` entry with `measured-by`, a path HEAD holds, and
`measured-line`, a line that blob holds whole; `item-schema.toml` declares the field a set that widens by
removal, with no `ref`; gov's `item.design.decompose` carries it, handed the reuse scout's seams at `record`.
`check_upstream_rows` holds every composed row to that
shape, reads the measured entries' blobs in one `read_blobs_at` batch, and refuses an item with an
`upstream` list whose outcome set lacks `finding`; `loop_items.py check` calls it after its own grades and
prints `loop: upstream edges · <n> record · <m> measured`. `derive_upstream_rows` turns each upstream
item's return's `## Establishes` rows into handed rows `<upstream item>#<row id> · <kind> · <text>`, and
`check_upstream_answers` joins them with the item's `## Upstream` answers: each handed id answered,
`dropped` or `doubled`, an unhanded id `invented`, an answer `bad-answer` or `no-reason`, and `bypassed`
a finding on either edge, every finding graded on its edge's gate so only a `measured` edge refuses.
`write_upstream_record` writes the join as a log record under the build's `build/` folder. Both
verbs read the composition through `loop_items.read_composed_items`, which `position.py` reads too.

```bash
python <prefix>/loop/upstream.py rows <item> --return <upstream item>=<path>
python <prefix>/loop/upstream.py join <item> --rows <rows file> --return <return path> [--write --build <slug> --unit <id>]
python <prefix>/loop/upstream.py --fixture --plant drop-gating
python <prefix>/loop/upstream.py --selftest
```

## The composition pin, `composition.py`

A build runs each step under the composition it entered that step with and moves to a newer one at its
next step boundary (TOOL-dDeclaredLoop-26). `derive_composition_revision` is the commit HEAD names, and
the transition writer records its first eight hex digits on every move as `composition`.
`read_step_composition(root, moves)` answers the newest move's pin, `pinned`, or HEAD's commit,
`unpinned`, where no move or the newest carries none, so a build recorded before this module reads the
tip until its next move pins. `read_composition_at(root, rev)` answers `read_composition`'s triple at
`rev`, in place at HEAD and otherwise in a scratch worktree detached at `rev` and removed in a
`finally`; `loop_items.read_composed_items(root, rev)` reads through it and keeps the one mapping of its
exits. A tag absent from the composition at a pin is redirected where the playbook kit's tag resolver,
`gov_tag.py show <tag> --json`, found by `resolve_kit_dir` under the repository being read, answers
exactly one successor that the composition holds: `derive_carried_witnesses` carries a witness to it,
`write_ended_orders` files one `item-ended` order per held tag that is not redirected at a move whose
previous pin is another commit, and `read_tag_policy(key, root, build)` reads a tag-valued key at the
pin through the policy kit's `resolve`, redirecting each member and filing one `policy-renamed` order
for the owner to re-pin the guarded file. `write_loop_order` writes each order as
`.governance/outbox/loop-<kind>-<slug>.md`. This kit parses no change record. `--fixture --plant
<case>` runs one of `PLANTS`, `rename`, `ended`, `split`, `policy-rename` and `unpinned`, over a
`build_scratch_tree` repository whose branch is named `main`, and `--selftest` runs every plant over one
base reset per plant; it is gov's `loop composition fixtures` leg.

```bash
python <prefix>/loop/composition.py --fixture --plant rename
python <prefix>/loop/composition.py --selftest
```

## The scenario kind, `scenario.py`

A build records what kind of work it is, and the flow it runs follows (TOOL-dDeclaredLoop-27). The
register's `kind.scenario` row names `scenario-schema.toml` as its schema, owner seat 1 and seven scalar
fields, `extends`, `admits`, `entry`, `activates`, `then`, `preset` and `overrides`, the last two the
slot (KICK-dKeptSession-20); gov's pack is `scenarios.toml`, the
`scenario` namespace's source, holding five rows that activate nothing, and a repository adds its own
in its overlay. Every read composes through the playbook kit's `compose --kind scenario`, reached by
`loop_items.read_composition`, and `derive_extended_rows` reads each row through its `extends` chain.
`derive_admitted_scenarios(facts, rows, default)` places a request under every scenario whose `admits`
holds over its facts, `scenario.<default>` where none does, the default `flow.scenario-default` read
through the policy kit. `derive_activated_rows(placed, rows, mode)` merges the placed scenarios'
activated rows per kind and row tag in declared order; a field two of them set differently raises
`ScenarioConflict` under `flow.scenario-conflict = "refuse"` and is settled for the later one under
`declared-order`. Each kind's rows reach its composition as `compose --kind <kind> --rows -`, through
`read_composition`'s `rows` and `composition.read_composition_at`'s `kind` and `rows`, so every refusal
an overlay row meets an activated one meets. The transition writer derives `scenario` and
`scenario-settled` on every move through `derive_move_scenarios`: admission over the move's facts at a
build's first pinned move, the previous move's scenarios after, each whose `then` names the step the
move leaves giving way (`derive_step_scenarios`). `position.py` reads the newest move's scenarios'
activated item rows at its pin through `read_activated_rows` and lists `scenario=<tags> · <n>
activated`. `check_scenarios(rows, data, kinds)` holds the rules, the activatable kinds read from the
register through the playbook kit's `pins.read_row_kinds` and the cycles through `scan_cycles`.

The slot scopes policy to the builds a scenario places: `preset`, a shipped preset's name, and
`overrides`, a table from a dotted policy key to its value, each inherited through `extends` whole.
`check` holds each slotted row to `check_scenario_policy`, which runs the policy kit's `presets.py slot`
and `presets.py pairs` as subprocesses, so a slot setting a key presets never touch, a value outside its
key's schema or a value breaking a pair rule is refused. `slots --build <slug> --rev <rev>` prints the
slot a build reads as JSON: the scenarios its newest move carrying `scenario` names, their slots composed
in declared order by `derive_slot_policy`, a disagreement settled as `flow.scenario-conflict` says, and
`null` where no placed row carries one. The policy kit's `get <key> --build <slug>` runs it, and reads
the slot after the file's own values and before the repository's preset.

`select`, `check` and `slots` are the CLI, and `--fixture --plant <case>` runs one of `PLANTS` over
`composition.py`'s base with a second build `tFix2`; `check --selftest` is gov's `loop scenario
fixtures` leg.

```bash
python <prefix>/loop/scenario.py select --fact entry=patch
python <prefix>/loop/scenario.py check
python <prefix>/loop/scenario.py slots --build <slug> --rev HEAD
python <prefix>/loop/scenario.py check --selftest
```

## The termination check, `termination.py`

Every composition a build can run is checked before it runs (TOOL-dDeclaredLoop-33).
`read_termination_inputs(root, build=None)` reads one: gov's at HEAD, the definition's build table spliced
with the composed stages, the composed items and the programs `check_program` returns, with `gov`, the
definition's own rows and the builds the policy kit's `derive_landed_owners` reads landed; or a build's
at its pin, its items through `position.py`'s `read_build_items`, the one composition reader the position
engine shares, its stages with its scenarios' and its applied stage changes, and its flow rows.
`check_termination(composition)` runs `check_terminal`, `check_reachable`, `check_counted`, `check_wait`,
`check_limit`, `check_raise` and `check_decline`, each returning `(rule, subject, why)` findings. The counted rule builds
the build table's and the item routes' graphs with every set-aside edge left out, a counted backward row,
an item route whose outcome its `draws` maps to one of `budget.py`'s `CAUSES`, an ending, a dynamic return,
an owner edge, an item's declared wait on itself and a route whose `limits` entry resolves, and hands each
to `scan_cycles`. `limits` maps an outcome to the limit on taking its route, `policy.<key>` of a loop bound
type or `{prefix}/<file>#<NAME>` in a shipped script, which must use the constant outside its comment lines
(`check_constant_used`), and `on-limit` is the outcome taken past it; the route draws nothing. `derive_passed_limits` grades both for `check_limit` and for the counted rule, so a limit that
does not resolve gives a `limit` finding and leaves its cycle `counted`. The six item fields `draws`, `waits`,
`deadline`, `on-deadline`, `limits` and `on-limit` are fixed in `item-schema.toml`, so no overlay or flow
change patches gov's bound. `termination-pending.txt`, shrink-only, lists the waits and cycles whose bound
a build not yet landed declares; `check` without `--build` reds a row that build's landing, its item's
own deadline or a vanished cycle makes stale, and every other composition reads the list only to excuse.
The transition writer runs the check after `write_flow_states` writes an `applied` row, and a finding or a
program `check_program` refuses refuses the move. `check --selftest` is gov's `loop termination` leg.

```bash
python <prefix>/loop/termination.py check
python <prefix>/loop/termination.py check --build <slug>
python <prefix>/loop/termination.py --fixture --plant stage-self-loop
```

### The waits outside the composition

The check grades the waits a composition declares. A wait that lives in code, with a deadline of its
own, is not graded. None is listed: the lander's wait on a claim push went with
`TOOL-dPlacedRequest-11`, which left the lander nothing to wait on.

## The factories, `factories.py`

Seven more kinds of the register take their factory from `factories.py` (TOOL-dDeclaredLoop-6): the
rows `kind.command`, `kind.policy-key`, `kind.preset`, `kind.hook`, `kind.role`, `kind.workflow` and
`kind.scenario` each name one of its subcommands, so `core.py new <kind> <name> ...` runs it; the
scenario factory appends a gov row to `scenarios.toml` and refuses the name `adopter`, its gate
`scenario.py check` (TOOL-dDeclaredLoop-27); the seventh, `preset <name> --from <preset>`, appends a
`[preset.<name>]` table copying the shipped preset `--from` names to the policy kit's `presets.toml`
and adds the name to the catalogue's `preset` row's `of`, its gate `PRESET_ARMS`, the policy kit's
`arm_presets` run in process as the policy key's arms are, and a `--from` naming no preset of the
store refused before any write (KICK-dKeptSession-1 S6). Each validates its arguments first and exits
2 on a bad one, before any write; holds every path it writes, and the path a renderer it runs writes,
through `write_guarded` from `policy_edit.py`, one call per path, nested; and runs the kind's gate as the
innermost record step, so a red gate puts every byte back and removes every created path, prints the
gate's output and exits 1. The gates are the existing ones, wrapped, never copied: `check-commands`
here for a command, a `[[command]]` row of a kit descriptor; `POLICY_KEY_ARMS`, the four arms of the
policy kit's `check_policy.py` that read no render at a revision, run in process through its `run_arm`,
for a policy key, a `[[key]]` row of its catalogue, the mirror left to the caller's next commit;
`check-hook-destinations.sh` for a hook, run with `GIT_INDEX_FILE` naming a throwaway copy of the
caller's index holding the written files, since it grades tracked fragments only; and the roles kit's
`check_roles.py`, through its `--write` render, for a role and a workflow, the workflow's loop row also
graded by `loop_lib.py --check`. A role carries its `--ceiling` as its `budget` front-matter key, the byte
ceiling of its whole static block, `## Charter` included, which the roles checker's R5 grades; a workflow
is one entry and one loop row, the roles checker reading its names from the composed registry and from no
closed set in code (TOOL-dBoundRoles-20 S4). The stage kind is pending for
TOOL-dDeclaredLoop-25's repository stage. `--fixture --plant <case>` runs one of seventeen plants, each factory's instance green and a hand-made one red under the same
gate plus the restore, in a scratch clone of the working tree the policy kit's `build_source_snapshot`
builds, and `--selftest` runs `check-commands` and every plant over one such clone through
`run_selftest_cases`.

```bash
python <prefix>/loop/factories.py check-commands
python <prefix>/loop/factories.py --fixture --plant hook-new
python <prefix>/loop/factories.py --selftest
```

## The reader, `loop_lib.py`

| function | returns |
|---|---|
| `load_loop(kit_dir)` | the checked definition, `{"step": [...], "workflow": [...], "dispositions": [...]}` |
| `read_steps(kit_dir)` | the step rows, in the loop's order |
| `read_workflow_order(kit_dir)` | `{workflow name: order}` |
| `read_workflow_reach(kit_dir)` | `{workflow name: reach word}` |
| `read_dispositions(kit_dir)` | the members of the disposition set, in file order |
| `resolve_disposition(kit_dir, word)` | the member a member or an alias means |
| `read_outcome_set(kit_dir, item)` | the closed outcome set of the `[[item]]` row tagged `item`, or `None` |
| `check_disposition_record(kit_dir, record)` | `True` where the record's `Disposition` is in its `Item`'s outcome set, `None` for an undeclared item |
| `check_computed_witnesses(data, where)` | each `[[computed-witness]]` row graded, `{name, serves, class, writer, armed-by}`, its class derived from the served item |
| `read_computed_witnesses(kit_dir)` | the definition's computed witnesses, graded |
| `read_checklist_rows(kit_dir)` | the `[[checklist]]` rows in file order, ungraded |
| `check_checklist_rows(rows, registries, items)` | `(lines, refusals)`: the rows checked both ways against the two core registries' handles and the declared items |
| `read_witness_classes(kit_dir)` | `{"classes": [...], "refused": [...]}`, the definition's witnesses graded |
| `check_witness_classes(data, where)` | `(site, class, by)` per witness, after grading `[witnesses]`, the witness aliases, every step's `witness` and every item's |
| `check_alias_rows(rows, members, table, where)` | nothing; refuses an alias row of either table whose `word` is a member or repeats, or whose `means` is no member |
| `resolve_alias(rows, word)` | the `means` of the row holding `word`, or `None` |
| `read_actor_rows(kit_dir)` | the actor list's non-blank lines, the list's one reader |
| `read_actor_base(kit_dir)` | `(rows, base)` of the list at the compare base, or `(None, why)` for no comparison |
| `read_builds_dir(kit_dir, root)` | `(builds_dir, "")` where the conf at `root` sets `DESIGN_RECORD`, under the root `resolve_memory_root` answers, or `(None, why)`: no memory-tree kit, no `DESIGN_RECORD`, or a records root that does not resolve, the `records root:` refusal of two confs naming two roots among them |
| `read_driver_conf(tree, names)` | `{name: value}` for each of `names` the unattended driver's `.unattended.conf` at the top of `tree`'s work tree sets, sourced in bash as the driver sources it, `{}` where the file is absent, held for the process; `ValueError` on a name that is no variable name, `LoopError` `driver conf unreadable` where the conf does not source |
| `resolve_memory_root_source(tree)` | `(root, source)`: the root a build's records sit under: `.unattended.conf`'s `MEMORY_ROOT` through `read_driver_conf`, `memory` where unset, wherever that conf is a file, source `.unattended.conf`; else `.memory-tree.conf`'s, `memory` where unset, wherever that conf is a file, source `.memory-tree.conf`; else `memory`, source `default`; held per tree and conf bytes; `ValueError` `records root:` where the two confs name different roots |
| `resolve_memory_root(tree)` | the root of `resolve_memory_root_source`'s pair, the one reader every loop module takes the root from |
| `derive_import_aliases(tree)` | `{local name: dotted name}` for each name an absolute `import` or `from ... import` of a parsed module binds, aliased or not; a relative or star import binds none; `derive_conf_reads` resolves a reader call's name through it |
| `derive_conf_constants(loop_lib_path)` | the module-level names that file binds, a class and no list of value shapes: charge rule 2's whole predicate, the rule-2, module-qualified slice of the memory-tree kit's one charge walk, `derive_constant_charges`, its needle `check_conf_name`, so every name in the targets, a tuple or subscript target's included, of an assignment, an annotated assignment, one with no value included, or an augmented assignment that no function and no class encloses, every module-level compound statement descended, a `for` or `while` body included, where a string constant naming a conf, `.memory-tree.conf` or `.unattended.conf`, an f-string's literal part included, sits anywhere in that statement's syntax subtree: in a target, in the annotation or in the value; together with every name `derive_conf_rebinds` answers over the same parse; its docstring's `NOT SEEN` clause names a conf name composed at run time from pieces, which holds no single constant and is outside the class; read by `ast.parse`, never an import; `LoopError` naming the path where the file is missing or does not parse, before any `tree_lib` load, and `load_tree_lib`'s refusal |
| `derive_conf_rebinds(tree, docs)` | the module names a parsed `loop_lib.py` binds outside an assignment's value: every name a `global` declares and a store binds in a `def`, `async def` or `class` whose subtree holds a conf name outside the docstring ids `docs`, a class being a loader too, and every name in the target of a module-level walrus, `for` or `with` whose source holds one, the walk reading of each definition only the parts Python evaluates in module scope, a decorator, a default argument and a class base or keyword, as `_MODULE_SCOPE_PARTS` names them; its docstring's `NOT SEEN` clause names every other way a module name is bound |
| `load_tree_lib()` | the memory-tree kit's `tree_lib`, imported inside the call; one `LoopError` naming the loaded file, every name of `TREE_LIB_SYMBOLS` it lacks, in tuple order joined by `, `, and `govkit update --kits memory-tree`, the tuple holding every `tree_lib` name this module reads on the loaded module, `derive_docstring_ids` then `derive_constant_charges`, tested in that order, and naming the same command where `read_memory_tree` cannot locate that kit, keeping the places it looked, or where the import raises any other exception, naming its class (TOOL-dDeclaredLoop-94 S21) |
| `derive_conf_reads(path)` | `[(line, kind)]` sorted by line: one `reader call` per call of a member of `CONF_READERS`, the module tuple holding `read_design_conf`, `read_driver_conf` and `parse_conf`, an aliased name resolved through `derive_import_aliases`; one `conf name` per string constant holding `.memory-tree.conf` or `.unattended.conf` anywhere in it, outside a docstring the memory-tree kit's `derive_docstring_ids` answers; one `conf constant` per name or attribute reaching a name `derive_conf_constants` answers over the `loop_lib.py` beside the module, a `from loop_lib import *` binding every such name; graded on the module's syntax tree, passing over every node a definition `derive_fixture_boundary` answers encloses; `SyntaxError` where the module does not parse, `LoopError` where that `loop_lib.py` is missing or does not parse, or where the memory-tree kit's `tree_lib`, loaded inside the call, lacks a name of `TREE_LIB_SYMBOLS`, naming `govkit update --kits memory-tree`; the `no-own-conf-read` plants of `budget.py` and `breakpoints.py` run it over their own file |
| `derive_conf_openers(loop_lib_path)` | the sorted names of that file's module-level `def` and `async def` nodes outside `derive_fixture_boundary` whose own body, a nested `def`, `async def` or `class` excluded, both builds a conf path and opens content: a conf path is an expression `check_conf_name` answers, a name or attribute naming a member of `derive_conf_constants`' answer, or a name the body binds to one by an assignment, an annotated assignment or a walrus, read to a fixpoint, and it is built where it is an operand of `/`, a positional or keyword argument of a `join`, `Path`, `PurePath`, `open` or `parse_conf` call, or the receiver of an `open`, `read_bytes` or `read_text` attribute call; an open is a call of `parse_conf`, `open`, `read_bytes` or `read_text` or of an attribute of `subprocess`; read by `ast.parse`, never an import, `derive_conf_constants`' refusals being its own; the `conf-readers-declared` plant compares its answer both ways with `CONF_READERS` and `CONF_ROUTES`, the module tuple holding `resolve_memory_root_source`, the sanctioned route that opens the driver's conf to key its cache and that the rule never grades |
| `derive_fixture_boundary(tree)` | the fixture code of a parsed module, sorted by line: every `def` and `async def`, nested ones included, whose name split on `_` holds the whole token `fixture` or `plant`; a class, a module constant and any other name stay out; the `no-own-conf-read` plants print its names as their `fixture boundary:` line |
| `check_actor_list(rows, base_rows, sites, builds_dir)` | one refusal per list row not three fields, absent at the base, naming no actor witness of its site or a site that is neither a step nor `DOD_CORE`, or, with a `builds_dir`, naming a build with no folder there; and per actor witness no row lists |
| `check_site_witnesses(kit_dir, site, entries)` | `(lines, refusals)` for one declaration site's `<item>:<word>` entries, joined to the aliases, and for `DOD_CORE` to the list both ways; a `DOD_EXTRA` actor entry is admitted, `adopter-declared` |
| `derive_outcome_set(row, members, where)` | one item row's closed outcome set, `members` for `"dispositions"`; the rule `read_outcome_set` and `check_program` share |
| `check_program(data, where, layers)` | `{step tag: [item tags in needs order]}` once the item rows hold as each step's program |
| `read_layer_tags(kit_dir)` | the playbook kit's layer tags; `LookupError` where that kit does not resolve |
| `read_items(kit_dir)` | the `[[item]]` rows in file order, once `check_loop` and `check_program` hold |
| `read_role_defaults(kit_dir, root=None)` | `(roles, "")`, the roles kit's catalogue as its `load_roles` reads it, or, with `root`, the roles composed in the repository there, or `(None, why)` where that kit does not resolve or read; `LoopError` where that composition refuses |
| `derive_composed_declaration(row, roles, members, where)` | the object the `declaration` verb prints for one composed item row, its role actor read at the slot it names; `LoopError` for an `adopter.` actor at a slot another tag holds |
| `resolve_item_declaration(item, roles)` | `{inputs, allowance, returns, source}` of one item row, a role item's absent fields its role's, `source` per field `item`, `role:<slot>`, `pending` or `unarmed` |
| `check_item_declarations(items, roles, why)` | `(lines, refusals)`: one `loop: item` line per item and the count line, and a refusal per actor, missing field, copy, widened allowance or malformed `script` or `allow` |
| `derive_item_scope(kit_dir, root, tags, units=None)` | one `loop: scope` line per item, its load set as `load_sets.py derive` lists it, or `unarmed` |
| `check_attendance_rows(rows)` | `(lines, refusals)`: one `loop: attendance` line per `[[attendance]]` row, and a refusal per row shape that does not hold, a member outside `ATTENDANCE_INTERACTIONS` included |
| `read_attendance(kit_dir)` | `{value: adds}` of the `[[attendance]]` rows once they hold; `LoopError` naming the first refusal, or a definition declaring no row |

Each refuses a definition that does not hold with `LoopError`, a `ValueError` naming the file and
the row: the gov steps missing, repeated or out of order; a workflow named twice; an `order` that is
not an integer at or above 0; a `step` that is absent or is neither a step tag nor `none`; a `reach`
outside `REACH_WORDS`; a disposition set that is empty, holds a word twice or holds what is not one
word; an alias row whose `word` is a member or repeats, or whose `means` is no member.

The disposition table is graded where a definition holds it: `load_loop` returns an empty
`dispositions` for a definition with none, and `read_dispositions` and `--check` refuse it.
`resolve_disposition` raises `LoopError` for a word that is neither a member nor an alias, and
`check_disposition_record` for a word outside the item's set, naming the item and the set.

The witnesses are graded by `check_witness_classes` alone, called from `read_witness_classes`,
`check_site_witnesses` and `--check`, never from `load_loop`: a reader that copies this module with a
definition holding no witness keeps reading. `read_actor_base` takes the repository root and the
list's path from `git rev-parse`, finds the memory-tree kit with its inline `resolve_kit_dir`, and
imports that kit's `resolve_compare_base` inside the function. `read_builds_dir` finds the same kit
the same way and imports its `read_design_conf` inside the function, as `resolve_memory_root_source` does,
`load_tree_lib` finds it the same way and imports its `tree_lib` inside the function, refusing one
it cannot locate, one that does not import and one lacking a name of `TREE_LIB_SYMBOLS`, for
`derive_conf_reads` and for `derive_conf_constants`, which reads that module's `derive_constant_charges`,
the kit's one charge walk,
and `read_role_defaults` finds the roles kit the same way and imports its `roles_lib` there.
`read_driver_conf` sources the driver's `.unattended.conf` in the bash `loop_witness.py`'s
`resolve_bash` finds, imported inside the function. Those six are the only reaches outside the
standard library.

A kit reads it by finding this kit's directory with its own `resolve_kit_dir` and importing the
module from there. Three readers do today: the roles kit's `roles_lib.read_workflow_order`, which its
catalogue checker joins with the workflow table both ways (rule R6) and its adopter binds the
Skill's stage headings to; and the playbook kit's drive section and load-set check, which sort the
drive rows by `order` and pick each role's practices by its reach word.

## The commands

- `python loop_lib.py --check` reads the definition and prints one line per step and per workflow,
  the disposition set on one line and one line per alias, then the witness classes, one line per
  witness alias and per witness, one line per actor-list row with its build, and the list's base line:
  the base it compared against, or `no comparison` and why, never read as an empty list. Then
  `loop: actor-list builds · <folder>`, or `loop: actor-list builds · foreign · <why>`, each row's line
  ending `foreign build, not graded` in that case, then one `loop: computed-witness <name> · serves
  <tag> · class <class> · writer <writer> · armed by <build>` line per computed witness. Exit 0 read,
  1 refused with the reason on one line or each list refusal as `loop: refused · ...`. It prints
  `loop: program <step> · <n> item(s) · <tags>` per step, after `loop: inputs unarmed` and why where
  the playbook kit's layer tags do not resolve. Then one line per item in file order and the count,
  before the witness lines:

  ```text
  loop: item <tag> · <actor> · inputs from <source> · allowance <value> from <source> · returns from <source>
  loop: item <tag> · <actor> · pending · the roles kit holds no <slot> role
  loop: item <tag> · <actor> · unarmed · <why>
  loop: items · <n> read · <p> pending · <u> unarmed
  ```

  Then one `loop: attendance <value> · adds <members|none>` line per `[[attendance]]` row, before the
  witness lines. Each item refusal and each attendance refusal prints `loop: refused · ...` beside the
  list's, exit 1. It is the
  `loop definition` gate leg, and it runs no scope derivation.
- `python loop_lib.py --scopes` reads and checks the definition as `--check` does, then prints
  `loop: scope <tag> · <derive's item line> · <the tags it lists, or none>` per item. Exit 0, every
  line `unarmed` included; 1 on a refused definition, or on a derive that exits non-zero, naming the
  item, the exit and derive's first line.
- `python loop_lib.py --fixture --plant <case>` reads the shipped definition and list with one break
  made in memory, the list's base being the shipped list as read, so nothing runs git, and exits 1 on
  the refusal that break must draw. The cases are `missing-step`, `reordered`, `bad-step`,
  `bad-reach`, `disposition-unknown` (`ask` given twice in the set), `disposition-alias` (the
  `defer` row meaning no member), `witness-no-class`, `witness-bad-class` (class `agent-said`),
  `witness-actor-unlisted` (step.plan's class `actor`), `witness-actor-listed` (that, and listed, which
  reads clean), `actor-list-grown` (a row the base lacks), `actor-list-stale` (a row for step.design,
  whose witness is `history`), `actor-list-no-build` (a row naming `dNoSuchBuild`) and
  `actor-list-foreign` (the builds folder set to foreign after the read, which reads clean). The program
  cases are `needs-cycle`, `step-none-outside-review` (item.plan.place's step set to `none`),
  `review-step-named` (item.review.pin's step set to `step.design`), `needs-unresolved` (a missing tag
  inside an any-of entry),
  `outcome-unrouted`, `route-unresolved`, `input-no-layer` and `exit-missing`. The actor cases are
  `actor-two` (item.build.unit-pass given a list of two actors), `actor-bad-kind` (its actor
  `agent:x`), `witness-missing` (its witness taken off), `allowance-missing` (item.plan.place's
  allowance taken off), `role-copy` (item.build.unit-pass given its role's `writes`, `product`),
  `role-widen` (item.design.seams, a `role:gov-reuse-scout` item, given `product`), `allow-not-list`
  (item.build.unit-pass given the string `x` as `allow`) and `script-empty` (its `script` empty), each exiting 1;
  `role-pending` (item.build.unit-pass's actor `role:gov-no-such-role`, printed `pending`) and
  `roles-no-kit` (the roles kit resolved from an empty scratch directory under the host temp
  directory, every role item printed `unarmed`), each exiting 0. `scope-selected` and
  `scope-no-kit` run the read and then the scope verb, exiting 0 when it behaves: the first over a
  scratch manifest under the host temp directory scoping one unit to one item, which must be listed
  on that item's line alone; the second with a scratch directory as the kit directory, where the
  inputs and every scope line must read `unarmed`. `computed-actor` (the item the `acceptance`
  computed witness serves given class `actor`) and `computed-unserved` (that row serving the
  build item's acceptance tag cut one letter short) each exit 1 naming the row. `conf-readers-declared` reads no definition: it
  compares `derive_conf_openers` over this file both ways with `CONF_READERS` and `CONF_ROUTES`,
  exiting 1 on an empty answer, an opener in neither tuple or a member this module binds that opens
  no conf, and 0 printing
  `loop: conf readers declared · <n> opener(s) · <names> · outside this module <names or none>`, the
  members defined in another kit named and never checked. `conf-opener-literal`, `conf-opener-constant`
  and `conf-opener-local` run that comparison over a scratch copy of this file, written by
  `write_conf_plant` under the host temp directory, given a function declared nowhere that opens a
  conf by its literal name, through a module constant or through a local name, each exiting 1 naming
  it; `conf-route-opens-none` and `conf-openers-none` empty the route's body, or every declared
  opener's, each exiting 1 on `opens no conf` or `no conf opener found`; `conf-module-unparsable`
  adds a definition that does not parse and exits 1 on `derive_conf_constants`' refusal.
  `attendance-actor` (the `confirm-acts` attendance row given an `actor` key handing an item to the
  owner), `attendance-member` (`driver:owner` added to its `adds`) and `attendance-twice` (a second
  `confirm-acts` row) each exit 1 naming the row. `CONF_PLANTS`
  names the seven cases that read no definition. `PLANTS` names what each breaks. Nothing on disk
  changes but the scratch, which is removed after.
- `python loop_lib.py --grade-site <site> <entry>...` grades one declaration site, `DOD_CORE` or
  `DOD_EXTRA`, whose entries are `<item>` or `<item>:<word>`. The word resolves through
  `[[witness-alias]]` alone. It prints `loop: site <site> · <item> · <word> · <class>` per entry,
  `· until <build>` on a listed actor entry, then each refusal: an entry with no word, a word no alias
  row holds, and for `DOD_CORE` an actor entry the list does not hold and a list row no actor entry
  holds. A `DOD_EXTRA` actor entry reads no list row; its line ends `· adopter-declared, not on the
  shipped list`, and check 53's report names it.
  Exit 0, 1 on a refusal, 2 on usage or a site outside `DECLARATION_SITES`. It reads the list in this
  directory and runs no git. The unattended kit's check 53 calls it, which is why that kit requires
  this one.
- `python loop_lib.py declaration --item <item tag> --json [--root <dir>]` prints one composed item's
  declaration as one line of sorted JSON (TOOL-dBoundRoles-3 §8 F5, F6; TOOL-dBoundRoles-91):
  `resolve_item_declaration`'s `inputs`, `allowance`, `returns` and `source` for the row, a role item's absent
  fields its role's through `read_role_defaults`, beside the row's `tag`, `actor`, `step`, `outcomes` as
  `derive_outcome_set` derives them, `witness`, `script` and `allow`, null where the row has none. Gov's definition is checked through `read_items` first; the
  row is then the composed one `read_composed_items` answers for the git work tree holding `--root`, the working
  directory where absent, at its HEAD, so an item, a patch or a role of the repository's overlay counts, and gov's
  row where the composition is unarmed. An actor `role:adopter.<name>` takes the fields of the composed role whose
  slot is `<name>`, its `source` naming that slot. Exit 0; 1 on stderr naming the tag for an item no composed row
  declares, or on a definition or a composition that does not hold, an `adopter.` actor at a slot another role's
  tag holds, or a directory in no git work tree; 2 on usage. The roles kit's `handoff.py render --item` runs it as a
  subprocess to cut one item's work order. `loop_items.py`'s `declaration-` plants show each answer.
- `bash adopt-loop.sh --check` runs the first through the resolved python. The kit renders
  nothing, so its adopter has no `--scaffold`.

## What it does not check

That a workflow row names a workflow the roles kit holds: the roles catalogue checker joins the two
both ways. That a step tag or an item tag is registered: the tag index reads the `[[step]]` rows as
the `step` namespace. That a `command:` name names a real command, that a `hook:` event exists, or
that a pending role's slot is the stem a later build ships. A non-role item's allowance beyond being
non-empty: the allowance vocabulary of a role's `writes` is the roles kit's. A need on an item outside the five programs; that a stand-in path
exists. The transition tables check no witness, no stand-in owner's landing, no reachability or
termination, which `termination.py` checks, and no feature or unit row against the routes, nor that every terminal is entered by
a row. The parent route reads no parent planning ending, no hold past the wait ceiling, and no
`withdrawn` post. The transition record judges no witness beyond resolving it and records no feature or
unit move, and it pairs records with trailers by order. That a disposition
record's `Item` names a declared item, which reads `None`, or that a writer resolved an alias before
it wrote. An unknown key on a row is neither read nor refused. That a witness's `by` is true. That
the build an actor-list row names will compute its witness. The guard does not see a change to the
list of guarded paths alone, which the pre-commit block never hands it; a live run's own switch of the
floor where the landed `policy-file.guard` opens the policy file to it, which only its change record and
the push arm witness; what the minimal guard's header lists as passing the run admission; a pty wrapper giving an agent a
terminal, `--no-verify`, or that a change record's argument is true.
