# Role agents and `/build`

**What it is.** Every piece of LLM work in a governed repository runs as a declared workflow: <!-- usage: command:build 03924a5c -->
orientation, research, reuse, spec writing, spec review, building, the closing review, the gate bar,
handoffs and bookkeeping. Spec writing, spec review, building and the closing review run only inside
role agents. The main session orients, hands work off and keeps the records. Hooks refuse the
bypasses, so this holds without anyone remembering it. The charter states this as its `[roles]`
rule and lists every role under `## Agent roles`, a section generated from the role files.

The kit is `<prefix>/roles/`, which is `tools/roles/` in this repository. Its README is the full
reference; this page is the short version.

## How a task reaches an agent

1. **The orientation scout writes the card.** At session start `/session-kickoff` spawns
   `gov-orienter` once, in a sidechain, from a rendered work order whose `question` is your message and
   the session id. The scout runs the kickoff's steps, appends the card and returns it; the main session
   puts the card's `## open` rows into the one question it may ask before it opens the build's run, or, where
   no run can open, to you at the card. Where the kit ships no scout, or no build folder exists yet to
   render its work order under, the main session runs the steps itself. The card's `## task` block carries
   the goal, scope, cut-line, To-do, Reuse, acceptance check and gates. Each record under `## records` is
   re-checked once, as the card is appended: a record older than a source it cites gets a
   `RECALL — stale <record> stale=<source>@<blob>` line beneath its row, so re-read that source before you
   act on the record. A `RECALL — unchecked: <why>` line means the check could not answer, not that the
   records are fresh. Above those sections the card holds a `project-map —` cell, the project map's header
   and the build's neighbourhood in it: its layer, its chain build's line, its features, its gap areas and
   the live builds its write set overlaps. The scout composes it and the append checks the header's shape,
   never the rows. It reads `project-map — not-installed: …` where the tree holds no map renderer.
2. **The orientation scout places a request; you record its placement and check it.** Handed a request
   to place, the orientation scout, `gov-orienter`, returns `outcome: placed`, the `disposition`,
   `reason`, `evidence` and `observations` lines of its placement, and an `answers` line naming the
   work order it was handed. You place nothing yourself. Write the return to a file, record it with
   the loop kit's `placement.py place --request <content key> --return <file> --agent <agent id>`, the
   agent id the scout's call returned, then run `placement.py check --request <content key>`, and act
   only on a check that passes. With `--agent`, `place` first runs the roles kit's
   `handoff.py agent-return --agent <agent id>`, which prints the agent's type and its last text as
   one JSON object, and refuses a file that is not that text byte for byte, or an agent that is not
   `gov-orienter`, so text you typed is never recorded as the scout's placement. Before it reads
   a line, `place` runs the roles kit's `handoff.py check-return-file --role gov-orienter --file <file>`:
   a return missing a field its template requires, `outcome` and `establishes` among them, naming no work order, or
   answering a work order whose marker names another role is refused, one
   `placement: refused — return — <defect>` line each, and nothing is recorded. The return is `key:
   value` lines or one JSON object, and a return the return check sent back is the JSON; `place` reads
   either, each value of the JSON a string on one line. A return reading `outcome: refused` carries no
   placement: `place` refuses it, in either shape, naming its rule, its actor and
   `handoff.py route-refusal --return <file>`, which prints where it goes. The scout is spawned again from
   its work order only on a `self` route, a malformed return or a refusal of either command. The
   `/build` Skill's Stage 1 states this step.
3. **A role supplies the constant part.** Each role is one file under `<prefix>/roles/agents/`: its
   instructions, the inputs it reads, the file class it may write and the tags of the charter's
   practices it needs, under `rules`. It also says when the role is mandatory, under `mandatory`, and
   where its output goes, under `output`. Its limits are under `never`, each paired with the hook,
   gate leg or stated absence that enforces it, and what it hands back is the typed template under
   `return`, which always holds a closed `outcome`. Every role also returns `establishes`: the rows its work
   settles for whatever follows, each `<row id> · <kind> · <text>`, or an empty list. Its agent carries those rule lines, the
   charter's Facts section whole and the protocol sections it names under `slices`, and its role text
   closes with `## Never`,
   `## Ceiling` (its tools, its write class and the gate legs it may run), `## Return` and
   `## Trust`, what it may act on without checking again (see "What each agent line tells you").
4. **The handoff renderer joins them.** `handoff.py render` writes one prompt file under the build's
   `prompts/` folder, with `## Role` and then `## Task`, filled from the card, the build's brief and
   any `--input` values. A spec writer's task also carries the brief's `## The prompt`, the owner's
   own words, as its `brief:prompt` block. Every shipped role that reads the brief is also handed its
   `### Limitations`, word for word, as its `brief:limitations` block. When the brief has none, or
   still holds the skeleton's placeholder there, the task names `brief:limitations` as not supplied
   and renders all the same. A role reading `upstream:rows?` is handed, beside any
   `--input`, the rows file `--upstream` names: the commitments its upstream items established, which
   the loop kit's `upstream.py rows` prints, then the line telling the agent to answer each row
   `used`, `bypassed` or `not-applicable` in its return. Without `--upstream` the task names the key as
   not supplied; for a role not reading it, `--upstream` is refused, and so is a file with a line that is no
   such row. Every task also carries a `### return-schema` block, the JSON Schema of that one order's return: with
   rows handed, a return that leaves a row out, answers one twice or answers a row nobody handed fails it and is
   sent back naming the row. For the unit harness, `handoff.py return-schema --role gov-builder --part rows` prints
   the part you pass as `returnRows`. A required input that is missing
   or still a placeholder refuses by name. Every prompt rendered for a unit carries a `### bug-classes` block: the bug
   classes the unit's spec lists under `### Bug classes`, each with its description and its record's path, after the
   universal ones. A spec writer handed no spec yet gets the classes the unit's reuse scout named, once
   scouts are asked to name any. Its `slot bug-classes ·` line reads `filled`, `searched-empty` where none is named, or
   `not-installed` where no memory-tree kit can look them up, and a class the catalogue does not hold refuses the
   render. A build's agent checks its change against exactly those, where it once ran a checklist chosen by the
   files it touched; only a review still does that. The prompt carries no charter text: the charter rides once, in the agent file.
   Eight more blocks hand material in the same shape, each with a line `slot <name> · <state>`:
   - `### memory`, in every prompt: the records and sections you name with `--read`, each with its bytes, under
     `memory.item-budget`. It reads `searched-empty` where you name none.
   - `### code-notes`, in every prompt: notes on the code of the features the task touches, at most 2 KB. One policy key
     says how `### code-notes` arrives, `annotations.delivery`: `work-order` (the default), `on-demand` or `off`. The first
     puts the notes in the block, the second only the commands that print them, and `off` leaves the block out. No reader
     hands a prompt its feature tags yet, so the block reads `not-installed`.
   - `### instructions`, in every prompt for an item of the loop: the instructions scoped to those same features that the
     role does not already carry, each as its text or, where `instructions.slices` is `pointer`, as the command that shows
     it. It too reads `not-installed` until a reader hands a prompt its feature tags.
   - `### legacy`, for a role that writes product code: the findings your baseline ledgers still tolerate in the files the
     item may write, one line per file with each ledger's name and count. The policy key `retrofit.slot-bytes` limits it to
     `512`, `1024` (the default) or `2048` bytes; past that, one line says how many files were left out and where they are read.
   - `### house-index`, for the reuse scout alone, ahead of its other material. The policy key
     `roles.orientation.house-index` chooses `handed` (the default), the whole index, which can take a minute or more to
     generate, so give that render a timeout above three minutes; `pointer`, the command that prints it; or `off`, no block.
   - `### map`, the project map: one line per part of the project, for the roles one policy key names:
     `memory.project-map`: `structural-roles` (the default), `every-role` or `owner-only`.
     The structural roles are the orientation scout, the planner, the architect, the spec writer, the reviewer and the
     researcher, and for an item of the loop they get it only where its row says `map = "base"`. A role you left out with
     `instructions.exclude` is left out of the set too, and the render prints one line naming it. A role in the set whose
     file is gone and that you did not exclude also fails `check_roles.py`. `every-role` is every
     role that acts as an item, so all but the prompt writer, and `owner-only` is no role. A second key says which
     namespaces are unfolded after the map, written out part by part:
     `memory.map-unfold`: `item-declared` (the default), `none` or `all`.
     `item-declared` takes the ones the item's `unfolds` lists, and `all` every registered one. Until the tree holds a map
     renderer, `gov_map.py`, the block reads `not-installed` and names the unfolds that role would get.
     `memory.map-budget` and `memory.map-overflow` are the renderer's own limit, and a map it refuses refuses the render,
     naming `memory.map-budget`.
   - `### code`, the code around the files the item is about to touch: each definition in them, then what calls it, what it
     calls, what tests it and the other files of its kit, one line each, a path with its line range and a name and never
     the code itself. A file your commit does not hold yet has nothing to list. One policy key names the roles:
     `memory.code-roles`: `every-role` (the default), `working-roles` or `structural-roles`.
     The working roles are the spec writer, the builder, the tester, the researcher, the architect and the reviewer. A
     second key is the most it may take, counted in units of 1,024 bytes:
     `memory.code-budget`: `<n>k`, `16k` by default, so 16,384 bytes.
     Past it, a line says how many rows were left out and gives the `code_record.py neighbourhood` command that lists them,
     ready to run from the repository root; where the files are too many for the line, ` (and <n> more seed path(s))` after
     the command counts the ones it leaves out.
     It reads `not-installed` with the reason where the prompt names no item, the item names no files, or git or
     `code_record.py` does not answer, and `searched-empty` where those files define nothing.
   - `### problems`, in every prompt cut for an item with `--item`: the problems other sessions filed on the remote
     with `--register problem` whose path is one of the files the item may write, holds one or sits inside one. Each is a
     row, `problem#<id> · finding · <path> — <the first line of its text>`, and the agent's answer must say `used`,
     `bypassed` or `not-applicable` for each, or it goes back to be corrected. The remote is read again at each render,
     so a problem filed a minute ago is there. The same read by hand is
     `bash tools/unattended/unattended.sh --problems-for <item>`, the files on stdin, one per line. <!-- usage: verb:unattended.sh:--problems-for 2cef379e -->
     It reads `not-installed` with the reason where `RUN_CLAIMS` is not on, the remote did not answer, the item names no
     files or the unattended kit is not installed, and `searched-empty` where the problems were read and none is about
     those files. Nothing marks a problem as solved yet, so a solved one still shows, and a problem filed about something
     other than a path is left out.

   The prompt writer gets no `### map` and no `### code` of its own: the prompt it frames, rendered with `--for`, carries the
   ones of the role it frames.

   A state is `filled`; `searched-empty`, looked and found nothing; `not-installed`, with the reason nothing could be
   looked up; or, for `### legacy`, `not-seeded`, naming each ledger that was never filled, so an empty answer from it
   would prove nothing.

   What a render hands for the spec, the brief and the session card is the policy key
   `roles.handoff-inputs`. Under `reference`, the default in every preset, `--input spec=<path>` and
   `--input prompt=<path>` are each handed as the fact line pinning the file's blob and one line
   inside the fence telling the agent to read that file whole, never a copy of it; the card is
   neither copied nor pinned, so the task carries no `## Card` block, `card:route` is the line
   `build <slug> · unit <unit> · spec <path>`, and any other card or task field the role reads is one
   line naming the card's path and the section to read. Appending to your card then no longer refuses
   a rendered handoff, while a spec that moved after the render is still refused at the spawn. Under
   `content`, every value is handed as its content, as before the key: set `roles.handoff-inputs =
   "content"` in `.governance/policy.toml` to keep the copies. Under `reference` nothing checks that the
   agent reads the file, that the file is unchanged when it does, or that the card still holds the
   section a pointer names. A brief section, `input:code` and the upstream rows are content under both.
   Each handed block opens with one fact line,
   `<!-- gov:fact key=<key> class=<class> -->`. The key names what the value was cut from:
   `record:<path>@<12 hex>` for a record or the card, `blob:<path>@<12 hex>:1-<n>` for `input:code`,
   `cmd:` for a typed argument. The class, `witnessed`, `decided` or `claimed`, is derived from the key
   and its source, never typed. A `claimed` record older than a source it cites is still handed, its line
   closing `class=claimed stale=<source>@<12 hex> -->`, or `@absent` where the source is gone. `stale=unchecked`
   means nothing looked, because the codebase-map kit is missing or could not answer, so do not take that record as
   fresh; the render prints one `recall unchecked: <why>` line. The content follows its fact line inside a fence of backticks one
   longer than any backtick run it holds, so a fact line or `gov:handoff` marker line the content
   quotes, as a spec often does, is read as text, never as a fact or a marker. A typed input,
   `--input question=` or `--input diff=`, is your own text and is written without a fence. A line
   of it that reads as a `### ` heading, a fact line, a `gov:handoff` marker line or a `Framed by:`
   line is refused, inside a fence or not, and a carriage return before it hides none of them. So is
   a `# ` or `## ` heading outside a fence, and a fence it opens and never closes, such as one line of
   a pair. The refusal names `input:<name>` and the line. To quote such lines, hand them in a file
   with `--input spec=<path>`. The task is checked block by block:
   a render in which a block would start inside a fence an earlier block left open, a handed block's
   content would be read outside its own fence, or the task would end inside an unclosed fence is
   refused, naming the block and the line, and nothing is written. `handoff.py facts --build <slug> --unit <id> --input prompt=<brief>
   --input spec=<spec>` prints the same cut as one JSON list for a caller that hands it on, each text
   inside its fence: the unit harness takes it as `facts` wherever `roles.builder` travels, and refuses a call without it.
   Its `gov:handoff` marker line names the item the work order was cut for as `item=`: pass
   `--item <tag>`, a tag in the `item.<step>.<name>` shape, or the marker reads `item=-`. A tag in
   any other shape is refused and nothing is written.

   With `--item`, the render reads that item's row from the loop definition and cuts the work order
   for it. The item must be declared there and its actor must be the role you render, else it is
   refused and nothing is written; so is a render with no loop kit installed. The task then ends
   with seven blocks: `### item` (the tag, its step and its outcomes), `### inputs` (each input the
   item reads, handed under its own heading, but one the blocks above already handed, which the
   block names on one `Handed above:` line instead), `### allowance` (the paths the role may
   write), `### script` and `### allow` (the item's `script` and `allow`: the harness script its act calls
   and the shell commands that act may run, each `none` where the item names none), `### return` (what to
   hand back) and `### witness` (what proves the work was done). The two launch blocks only show the
   values: editing them in a work order grants nothing. The
   allowance follows the role's write class: a role writing specs gets the build's `spec/` folder,
   one writing reviews its `reviews/` folder, one writing records the memory root, and an item
   narrowed to `none` writes nothing. A builder's item writes product files, and you grant each
   path with `--allowance <path>`, repeated: pass the files the unit's dispatch declared, never a
   whole product folder. With no `--allowance`, or a path outside the conf's `ROUTED_PATHS`, the
   render is refused. `handoff.py check <file>` refuses an item's work order missing any of the other
   five blocks; an older one without `### script` and `### allow` still passes. The
   spawn guard admits that work order only in a session whose orientation card routes
   its unit; from any other session the `Agent` call is refused, naming the unit and the card.

   A research return records the work order it answers as `**Answers:** <work order path>
   task-sha=<12hex>`, beside its `**Serves:**` line, the `task-sha` copied from the work order's
   marker. `check_roles.py`'s R16 refuses a work order whose marker carries no `item=`, and a return
   with no such line, one naming another work order or one whose `task-sha` differs. The paths
   `work-order-legacy.txt` lists, the records written before the rule armed, are not refused.
5. **The prompt writer frames the task: render it with `--for`, spawn it, spawn the role with what it returns.**
   While the policy key `prompts.author` is `prompt-writer`, its default, a direct spawn of any role
   takes these three steps. First `handoff.py render --role gov-prompt-writer --for <role> --build <slug>
   --unit <id> --input question=<your details> --part pointer`, adding the `--input` values the role reads and any
   `--item`, `--allowance` or `--read` it needs, and
   spawn the prompt writer with the two lines and the name it prints. `--for` hands it your details under
   `input:question` and the role's whole work order under `input:work-order`: its role text, every input
   it reads, its allowance and its return template. Only `--for` fills that input, and
   `--input work-order=` is refused. The order's last block, `### destination`,
   records the arguments you gave. The prompt writer runs `handoff.py frame <its own prompt file>` with its
   framing, `job`, `open` and `nostop`, and `population` and `added` where it has them, as one JSON object on
   standard input. `open` lists what the role opens first, at most twelve lines of `- <path>` or
   `- <path>#<symbol>`; a path git does not track or a symbol the file does not define is refused, and so is a
   framing with no `open` when you gave a `spec`. That checks the framing, renders the role's prompt file from
   the recorded arguments and prints the role's two lines and its name. The prompt writer returns `framed` with those lines as `spawn` and the name as
   `description`, and you spawn the role with them. It may return a refusal instead (see "When a role refuses
   its item").

   Give the prompt writer what it needs to read: `--input spec=` and `--input prompt=` name the spec and the brief,
   and your details name any previous return by its path. With a spec, and only for a role that writes
   product paths, as `gov-builder` does, its order also carries `input:spec-drift`: the paths under the spec's
   `### Files touched` that are gone since the spec's revision was committed, and the commits since that touched one.
   The commits of the spec's own unit, and the paths they deleted, stand apart in it under `this unit's own commits`,
   and are never a reason to refuse. Only the render fills it, so `--input spec-drift=` is refused. Where the spec no
   longer matches the tree, the prompt writer returns a refusal with `actor` `producer` and renders nothing. Its
   `remedy` names the spec and what no longer holds: spawn `gov-spec-writer` on that spec, then start this step again.
   The framing of `gov-spec-writer` carries no drift block, so that spawn is not refused for the same drift.

   Several tasks of one role at one item take one prompt-writer call while `prompts.batch` is `per-batch`, its default:
   render the prompt writer once with `--item <tag>`, one `--unit <id>` per unit and no `--input spec=`. It returns
   `tasks`, one framing per unit, and renders nothing; run the `--framed-by` line below once per unit with that one agent id.

   Where the prompt writer cannot render, it returns the framing itself, `job` and `nostop` with no `spawn`. Then
   `handoff.py render --role <role> ... --framed-by <the prompt writer's agent id> --part pointer` reads that
   return from the prompt writer's own transcript in your session, so you retype none of it, and you spawn the
   role with the two lines it prints. The agent must be typed `gov-prompt-writer`, its first message a prompt writer's
   work order of the same build, and its return must pass the return check with `outcome` `framed`,
   `job` and `nostop`; anything else is refused, naming what failed. Where either return is `key: value`
   lines, each framing field runs on to the next line naming a field, so a stop list arrives with all
   its items, and a framing holding lines that belong to no field is refused with those lines named.
   The role's task then ends with one
   block per field, `### framing:job`, `### framing:open`, `### framing:population`, `### framing:added` and
   `### framing:no-stop`, each holding the field as the prompt writer wrote it, and the job block closes
   with `Framed by: <the prompt writer's prompt path> task-sha=<12hex>`. The blocks sit inside the bytes
   the task-sha covers. The prompt writer's own task is your details as you gave them, and is never
   framed. Under `requesting-worker-rendered` you render the role's task yourself, with no
   `--framed-by`. Work handed to another session is framed there: see "How work passes to another session".

   Several tasks of one role at one item, such as five spec writers, need one prompt-writer call and not
   five. The policy key `prompts.batch` decides: `per-batch`, its default, frames them together, and
   `per-task` frames each alone. For a batch, give the first render `--item <tag>` and one `--unit <id>`
   per task, and leave `--input spec=` out, because each unit's spec is found in the build's `spec/`
   folder by the id on its first line. The batch work order holds one `### input:work-order:<unit id>`
   block per unit, and the prompt writer returns `tasks`, one entry per unit. Then render the role once
   per unit, each with that one agent id in `--framed-by`: the render splits the return and hands each
   agent its own entry. The batch is refused, naming the cause, when the role does not act at that item,
   when it holds more units than `runtime.agents-in-flight`, or when either cannot be read. A return that
   leaves a unit out, adds one, repeats one or holds a badly formed entry goes back to the prompt writer to be
   corrected, each fault named as `tasks · dropped · <unit>`, `doubled` or `invented`. One that still fails is
   refused for every unit, and you render the prompt writer again. With no policy kit each unit takes its own three calls.

   After the opening line, the task's blocks always run in one order, the frame, whatever order the
   render met them in: the role and its job (`### item`, `### framing:job`), the material (each input
   block, then `### inputs`, then `### framing:open`), the boundaries (`### allowance`), the population
   (`### framing:population`), the upstream rows (`### upstream:rows`), the row contract
   (`### row contract`, one row per member: id, evidence of search, a verdict from the role's
   `outcome` set or `undecided`, and a reason) and the return's schema (`### return-schema`), the added hunts (`### framing:added`), the no-stop
   line (`### framing:no-stop`, which then defines "incomplete" against the population), and the
   return contract last (`### return`, `### witness`). A part with no block is left out. Every list
   is bounded: a population lists at most twelve entries, its lines opening with `- `, and closes with
   `… and <n> more; the full list is <the prompt writer's transcript>`. An item's `### return` states
   `<field>: at most <n> entries` for each list field, `n` the population's entry count or twelve,
   and the return check refuses a reply whose list is longer, naming the field and the bound. With
   upstream rows handed, `### return` repeats the rule for answering them under `## Upstream`. An
   item's task framed by a prompt writer whose return carries no `population` is refused, naming
   `framing:population`: no item lists its own population, so the prompt writer's steps for finding
   it are the population. A backticked span opening `blob:`, `record:` or `cmd:` is an anchor, a
   pointer at a handed fact by its key: the render refuses a work order whose framing or other
   authored text points at a fact it does not hand, or spells an anchor malformed, one
   `anchor <span>` line each, and writes nothing. Handed content itself is never graded.

   An order that hands `gov-spec-writer` one unit whose spec is still an unfilled scaffold says that it is complete. It
   opens with that, and adds `### closing the pass`, which holds the form of each section and the return, and
   `### your budget`, the number of calls a pass takes. The writer runs no checker, and its `summary` names the one that is owed.
   You, the dispatcher, run it: `python <prefix>/check-spec-tokens.py --run-checks <spec path>`. When it exits other than 0, send <!-- usage: script:tools/check-spec-tokens.py 27e8b25f -->
   the red lines to the same agent, which still holds its context, and run the command again after the fix.
   When it returns the unit in `refused` as blocked, read what is missing, supply it and send the same agent on.
   For a fork it left open, which `summary` names, ask `handoff.py owner-question --kind fork --build <slug>` again. On `resolve`, settle it by `principle.p18` with its record. On any other answer it is the owner's.
   An order for a written spec, for an item or for any other role has none of this, and neither has one in a repository without `check-spec-tokens.py`.
6. **The agent runs as a native type.** Each role is rendered into `.claude/agents/gov-<role>.md`,
   which starts without the full charter and at the reasoning effort the policy file sets, held to
   the floor `medium` that only your own policy key goes below (see "The effort floor" below). It
   carries the practices its role cites, the charter's Facts section and its method slices, first.
   A method slice is one section of a protocol document, the build method's M6 for the reviewer say,
   that the role declares under `slices`. The policy key `instructions.slices` says how it travels:
   `handed`, the default, puts the section's text in the agent file, and `pointer` puts one line there
   naming its file and its lines. When you edit a protocol section a role carries, or move it down
   its file, the role files that carry it go stale, and `render_agents.py --check` names them until you
   run `render_agents.py --write`. A section whose document your install does not hold is one line
   saying so, never a refusal.
   The dispatcher passes the level for the model in use: a harness call carries `efforts`, the JSON
   `handoff.py stage-efforts <workflow> --model <id>` prints, where `<id>` is the session's own
   model id as its environment states it. `handoff.py stage-rows <harness>` prints, for every
   workflow whose harness is that script, its driver, its build order and each stage's role, fan
   and cap. A harness call at another level is refused by the spawn
   guard, which names the stage, both levels and that command; pass what it prints. A stage that
   neither `roles` nor `efforts` names is refused too. A build or review harness call also carries
   `retries`, what `policy.py get roles.retries` prints: a stage outside a fan that only reads and
   returns nothing is spawned again up to that many times, at most 4, and a value that is no integer
   in that range is refused. A stage that writes is spawned once, the unit harness's builder included,
   since one that returned nothing may already have written.
7. **Each block carries its level.** With the playbook kit installed, every block a subagent gets
   sits in an envelope, `[<doc> · Level <n> · <direction>]` up to `[/<doc>]`, so it ranks them as
   the main session does. The agent file holds the charter at level 0 inside its own level 5. The
   task part holds the practices at its step at level 0, then the task at level 6.
   `handoff.py check <file>` refuses an envelope left open or a level that falls within a part.
   Without the playbook kit the render prints one `envelope — unarmed` note and ranks nothing.

## When a render checks a role's load set

Before it writes, the handoff renderer, and the agent-type render for every agent at once, asks the
playbook kit which instruction units the role loads. A unit can name the readers that must load it,
under `required-by`. When the role's set lacks such a unit, the policy key `instructions.checks`
decides:

- `refuse`, the default: nothing is written. The refusal reads
  `load-set — refused · role.<name> · missing <unit> · instructions.checks=refuse`, and the remedy is
  to scope the unit to that role, or to drop the role from its `required-by`.
- `warn`: the render is written with a `Missing required unit: <unit> · role.<name>` line where the
  agent reads it, in the handoff's task opening or the agent type's body.
- `record`: the render is written, and the handoff's prompt file gains a `**Load gaps:**` line under
  its `**Serves:**` line. The agent's text is unchanged.

No value skips the check, and `budgets.enforce` never softens it. The same render measures the role
block against its body ceiling: under `budgets.enforce = "warn"` an oversized block prints a
`BUDGET WARN` note, and under `refuse` the render is refused. With no playbook kit installed, the
render prints one `load-set — unarmed` note and proceeds.

## The practices at the work order's step

Each workflow has a reach word, the step its work orders load practices at: `entry`, `plan`, `design`,
`build`, `test`, `deploy`, `review`, or `none`. It is the loop definition's, `<prefix>/loop/loop.toml`,
and no key of the roles kit: the workflow's row there gives it as `reach` where it carries one, else as
the last word of its `step` ([the loop definition](loop.md)). A work order carries what each active
practice changes at its role's step: the handoff's task section ends with a `### Practices at <step>`
block, one `- [<name>] <reach>` line per practice that reaches that step. A builder's reads, for example,
`- [yagni] delete rather than disable`. The charter keeps one line per practice and carries no reach.

The active practices are the policy key `charter.practices`, the foundation set when unset. A step of
`none`, a step no active practice reaches, or an install with no playbook kit or no loop kit renders no block.
`python <prefix>/playbook/load_sets.py derive --reader role.<name>` lists the units as <!-- usage: script:tools/playbook/load_sets.py#derive c95f3b73 -->
`practice.<name>.<step>`.

## The code input every role carries

Every role's load set has a `code` slot, so a handoff can carry code ranges, the definitions with
their callers, callees and tests, without any role file naming it. Pass a file with
`--input code=<path>`: the handoff gains an `### input:code` block holding that file's text. Leave it
out and the task opening names `input:code` among the optional inputs not supplied.

The slot's budget is the policy key `memory.code-budget`, `16k` by default, which is 16,000 bytes;
`python <prefix>/playbook/load_sets.py derive --reader role.<name>` prints it as
`code — slot · budget 16000 · memory.code-budget default 16k`. A block over it obeys the size switch
as the role block does: `BUDGET WARN · code · <bytes> bytes over code-slot <budget>` under `warn`, a
refused render under `refuse` or with `code-slot` in `budgets.pinned`. A value that is not `<n>k`
refuses the render, naming the key.

This is the text you pass yourself. The `### code` block the renderer fills on its own is measured apart from it, against the
same key read as 1,024 bytes a `k`; see "How a task reaches an agent".

## How to use it

- **Run an attended build:** type `/build`, or say in your own words that you want to attend. The build's run
  opens held, and goes on once you have run the one line the session gives you. [Opening a build](open-build.md)
  says whose words count. In a project where no run can open, a build with no run starts after the owner's go at
  kickoff's READY card. `/build` walks the workflows in the order the loop definition gives them, each workflow's
  `order` in `<prefix>/loop/loop.toml`, and calls the same harnesses `/unattended` uses.
- **Check a spec before it is committed:** a spec writer runs
  `unattended.sh --check-specs <slug> <unit>` before returning, and the spec commit refuses on it. <!-- usage: verb:unattended.sh:--check-specs 131e24bd -->
  It prints each refusal `--dispatch` would make from the spec files, in its words, so a defect is
  fixed before the spec commit rather than after a builder was dispatched. It also names each spec that
  is forked, with a fork in its section 8 still open, and each whose status reads `DEFERRED`. Both may be
  committed, so neither changes its exit, but `--dispatch` holds the first until its forks are resolved
  and refuses the second until its spec is set back to `INPROGRESS`.
- **Hand one task to one agent:**

  <!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and placeholders -->
  ```bash
  python tools/roles/handoff.py render --role gov-builder --build <slug> --unit <unit-id> --part pointer
  ```

  It writes the prompt file and prints two lines: the marker line, and a line telling the agent to read
  its task from that file. Pass those two lines, unchanged, as the prompt of an `Agent` call whose `subagent_type` is <!-- usage: script:tools/roles/handoff.py#render 6d672651 -->
  `gov-builder`. An edited line, or a word beside the two, is refused. The agent reads the file after the
  spawn, so leave it alone until the agent is done: an edit before that read reaches the agent unchecked, and
  one after the spawn refuses the agent's shell writes. For an agent started in another worktree, which does
  not hold the file, use `--part task`: it prints the whole task, still works, and is passed the same way. Pass the name it prints on stderr after
  `handoff: description — ` as the call's `description`; any other name is refused.

  While a run of the build is live, a builder's work order waits for the unit's brief row, the line in `RUN.md` that
  records what the builder was handed. The last commit must hold it, and a staged row is not enough. Until then the
  render is refused and writes nothing, and so are the prompt writer's `--for` render, its `frame` and `handoff.py facts`
  with a `--unit`:

  ```text
  handoff: TOOL-aFoo-1 has no usable brief row in the run record at HEAD, so no work order is cut for it. …
  ```

  Record the brief with `unattended.sh --brief <slug> --unit <unit-id> --path <the brief>`. Then commit `RUN.md` and
  the brief in a records commit whose message ends `Pass: none`, and render again. An edited brief needs both steps again.
  Where the unattended kit is missing or could not answer, the order is cut, and one line says `no brief row was asked
  for` and why. A render for any other role is never asked.

  That `Agent` call also carries `effort`: the role's value in the JSON
  `handoff.py role-efforts --model <id>` prints. A spawn at another level is refused, and the
  refusal names the level to pass and that command. The guard reads the model from the call's
  `model`, else from the session's transcript. When it cannot read one, or two profiles match it,
  or `CLAUDE_CODE_EFFORT_LEVEL` is set, the call goes through with one line saying the level was not
  checked. It does not check the agents a harness spawns itself, the `committer` and `probe`
  stages, which workflow a call to a harness serving two runs, a default subagent model or an
  effort ceiling in your settings, or a role index edited by shell.
- **Change how a role behaves:** add a level-5 unit selecting the role to your overlay,
  `.governance/instructions.toml`, never an edit of the file under `agents/`. Write it through the
  overlay's door, `instructions_edit.py add --manifest overlay`, as one row typed `adopter-rule` at
  `level = 5`, with `scope = ["role.<role>"]`, `budget = "block"` (600 bytes of text) and your rules in
  `text`. Commit it, then re-run `--scaffold`: the render reads the overlay at `HEAD`, and places the
  unit's text after the role's body between `<!-- gov:repo -->` and `<!-- /gov:repo -->`. Updates
  never overwrite your overlay. The text takes no `#` or `##` heading, no token but `{{MEMORY_ROOT}}`
  and no protocol's file name, and a unit selecting a role no role file defines is refused: the
  catalogue checker names each by its tag under R10.
- **Your house files moved into the overlay.** The rules a role once took from a seeded house file
  under the kit's `house/` folder are units of your overlay now. The upgrade step
  `roles/house-overlays-to-instructions` moves each house file that holds text into one unit tagged
  `repo.house.<role>` at your next `govkit update`, removes every house file, and keeps
  `house/policy.toml`. It stops, exit 1 with nothing written, on a file over 600 bytes, naming it:
  shorten it and run the update again. It stops, exit 2, where your overlay already holds that tag.
  Its down restores the files and the overlay from the before-image under `.governance/steps/`. Until
  it runs, a house file is read by no render, and the catalogue checker prints one note per file
  naming the step.
- **Change a role's effort or model:** set a key in `.governance/policy.toml` and commit it:
  `roles.effort.<role>`, `roles.effort.<workflow>.<stage>` for one harness stage,
  `roles.effort.default` for every role, or `roles.model.<role>.claude-code`. A set key wins over
  `<prefix>/roles/house/policy.toml`, whose `[effort]` tables set levels per role and per harness stage
  where no key is set; with neither, a role runs at the `effort` its role file declares.
- **Change a role's harness or credential:** set `roles.harness.<role>`, the harnesses the role's acts
  run on, first one first, or `roles.auth.<role>`, its credential order, in `.governance/policy.toml`
  and commit it. Unset, a role reads `runtime.act-harness` and `runtime.act-auth`. A role that sets its
  own `roles.auth.<role>` reads its own stored setup token, `act_setup_token_<role>`, so a judge or a
  head can run on its own subscription; `api-key` must come last there too. The runtime kit's page,
  `help/runtime.md`, says how to store the token and what refuses a launch.
- **The effort floor is `medium`.** No role or stage runs below `medium` unless you, the owner, set a
  lower level as a `roles.effort.*` key in `.governance/policy.toml`, the file the policy guard
  keeps an agent's change out of. That key is the one exception, and it holds only while
  `policy-file.guard` is `owner-only`, its default. Under `agents-with-reason` or
  `agents-within-mandate` a level below `medium` there is refused, naming `policy-file.guard`,
  because those values let an agent's change write the file. Everywhere else a level below `medium`
  is refused, naming the level, where it came from, the floor and the key to set instead: the house
  file's `[effort]` and `[effort.profiles.<name>]` tables (an R12 defect), a role file's `effort` (an
  R2 defect), and a stage row's own `effort` when it resolves. The floor cannot tell your commit from
  another's; the policy guard does that at the commit. Under `owner-only` it refuses a live run's own
  change to the policy file, so you commit a level from a terminal. A level an agent wrote while the key
  read another value stays after you set `owner-only` again: read the file when you close the key.
- **Change the gates a role may run:** a role's `gates` field lists the only gate legs its agent may
  run, and a `[gates]` row of the house file applies only to a role carrying no such field.
  `gov-spec-writer` and `gov-builder` carry theirs as fields, so a house row does not change them.
  The spec writer runs its four gates with one command, `check-spec-tokens.py --run-checks <spec>...`,
  where the repository has that checker: memory hygiene's check 12, the spec tokens, the lexicon and
  the pinned-facts arm of `writing practice (records and units)`, side by side, with one verdict line
  each. That arm reds a figure with no PINNED, DERIVED or id mark, and it reads the specs it is
  handed, so it grades a spec the writer has just created and not yet committed. Where its order says it is
  complete, the writer runs none of them and you run that command after it returns.
- **Give a model its own levels:** add one `[effort.profiles.<name>]` table to the same file, with
  `match`, the words of the model id it answers, and `default`; `roles` and `stages.<workflow>`
  tables under it are optional. No code changes. The seeded `[effort.profiles.fable]` runs every
  role, and every stage a workflow's `stages` table keys, at `medium` on any Claude Fable version. A profile reaches an agent only through
  the two calls above, never through its rendered agent type, so it takes effect on the next call
  with no re-render and no new session.
- **Render in this order.** After changing a role file, re-render the charter first with
  `bash tools/playbook/adopt-playbook.sh --target .`, because its Agent roles section is generated <!-- usage: script:tools/playbook/adopt-playbook.sh 814e2edf -->
  from the role files. After changing a role, an overlay, the policy or a charter rule, run
  `python tools/roles/render_agents.py --write`. Then start a new session: a running session cannot <!-- usage: script:tools/roles/render_agents.py ee6e2d2c -->
  spawn an agent type written after it started.

## How agents are named

Every agent's name says what it is doing now: the build, the unit and the action.

- **An agent the main session spawns** is named by `handoff.py render`, which prints the name on
  stderr as `handoff: description — <name>`. It reads `<build> · <unit> · <workflow>`, for example
  `aOrientedCast · TOOL-aOrientedCast-27 · build`, or `<build> · <workflow>` when the render names no
  unit. The workflow is the role's, from its role file. A spawn whose `description` is missing or
  differs is refused, and the refusal prints the right name.
- **An agent a harness spawns** carries the label `<build> · <scope> · <stage>`. The scope is the
  unit it serves, the units of a spec writer's group, or a review's kind and round, as in
  `aOrientedCast · diff-review round 1 · synth`.
- **A harness run** keeps its script's name, `unattended-build`, `unattended-unit` or `tier2-review`:
  the tool fixes a run's title from the script's `meta` block, and no call can change it. The run
  says what it is in its first log line, `<build> · <scope> · <action>`, and in the `identity` field
  that leads its return.

## What each agent line tells you

The main session reports every agent it dispatches or receives with two lines. It pastes them
unchanged from `handoff.py agents --handoff <path>` for an agent it spawned itself, or from
`handoff.py agents --run <run-id>` for a harness run.

- **The `agent` line** says which role ran and at what effort and model. It also gives the unit or
  label it worked on, the prompt file it was handed, the file class it may write and the gate legs
  it may run. A harness agent's unit comes from its label: the one unit id the label names, else the
  whole label. It ends with the run and the agent's id, or `direct` for an agent spawned without a
  harness.
- **The `returned` line** appears once the agent has finished. It says what the agent produced:
  `committed <sha>`, `not committed`, `failed`, or how many files it wrote. It then gives the wall
  time, the output tokens and the same run and agent id. When the policy key `notices.record` asks for
  them, what the agent produced is followed by ` + notice <class> <names>` for each kind of warning the
  harness attached to the return: `security` when the agent's answer matched its prompt-injection
  patterns, `failure` when an MCP server did not connect, and `other` for anything else. Read a return
  marked `security` before you act on it. The key's default, `none`, adds nothing, and a run-log kit that
  is missing or cannot answer leaves the line without them and says so in one `notices unread` note.
- **`unknown`** means nothing has recorded that field yet: for example, a model the agent has not
  replied with and its call did not report. Such a line is not added to the ledger until a later
  run fills the field.
- **`--json`.** A script reading a run's agents passes `--json` with `--run`, and gets one JSON
  object per started agent with its id, label, type, effort and token count, `null` where nothing
  recorded it. It writes nothing, so it refuses `--write`.
- **`handoff.py run-state`.** A script watching its harness runs passes `--session <file>`, and gets one
  JSON object per `Workflow` call of the session: its call id, its run id, whether its task
  notification has arrived and its status. The last line is the byte offset it read to. Passing that
  offset back as `--from` prints only the calls that moved since.
- **`handoff.py shape-line <head> --doc <path> --field <name>=<value>`.** A script printing one of the
  charter's shapes passes the shape's head keyword, the doc holding the micro-format fence, and one
  `--field` per placeholder, its name spelled as between the angle brackets. It gets the filled line.
  An optional `[ · …]` group prints only when every field in it is given. A missing doc, an
  undefined head, an unknown field or a left-out one is refused, exit 2, naming it.
- **The ledger.** A run with `--write` adds every complete line once to the build's agent ledger,
  `<memory root>/builds/<slug>/build/<date>-build-<unit id>-agent-ledger.md`. One ledger per build
  holds every agent of that build, in the order the lines were added. A run without it writes
  nothing, so a mid-pass call leaves your tree clean; pass `--write` only at a bookkeeping step,
  when no pass is running.
- **The metrics file.** The same run adds each returned agent's counts to
  `<memory root>/builds/<slug>/build/<date>-build-<unit id>-role-metrics.tsv`, a tab-separated table you can open
  in a spreadsheet and sum by role or by item. The file opens with two `#` lines, `Serves` and `Caused-by`, naming
  the units it serves, which the memory check reads, so commit it as written. Skip those two lines when you open it
  in a spreadsheet. Its classes say what the agent's calls were spent on: `state`,
  reading git's state; `locate`, finding a record; `method`, reading a method document; `content`, everything
  else. They also say how often the answered-call hook refused, warned on or recorded a call, or failed, and
  how many `security` and `failure` notices the agent's return carried. A count of 0 means it was measured
  and there were none; a missing row means it was not measured. A note on the run says why, except in two
  cases: notices are not counted while `notices.record` is `none`, and an agent whose transcript file is gone
  has no counts of its calls or notices. A note of `off-matrix` names a role
  that worked on an item it is not declared to act in.
- **The record.** So that a call reads only what the session added since the last one, the verb
  keeps one record per session file in `handoff-calls/` under the repository's git common dir, the
  `.git` folder every worktree shares. The folder may be deleted at any time: the next call reads
  the whole session again and prints the same lines. A record from another version of the verb, or
  for a session file that was edited, is never used.

An agent's own text says what it trusts. Its role file's `verifies` names the inputs its job is to
check again: `subject`, the artifact a reviewer reads; `claim`, a finding a skeptic judges or a claimed
probe verdict a tester judges; `verdict`, a red a tester judges; or `none`, for a role that acts on what
it is handed. Beside it, `subject-reads` names the slots a verifier re-checks, `input:diff` for one, or
`none`: these, and the code handed under `input:code`, are the only reads the answered-call hook never refuses it. Every
role that verifies something may read its `input:code` again with nothing to declare, and a role that verifies nothing is
refused it. No prompt hands a `subject-reads` slot by line range today, so that half waits until one does. Slots joined by `|`, as the
reviewer's `input:diff|input:spec`, are a group and name one subject, the first slot the work order hands:
a diff review checks its diff again and takes the spec as given, and a spec review checks its spec. The `## Trust` block at the end of its role text states that, and two policy keys word it:

- **`roles.trust`** is `keyed` by default: an agent acts on every keyed fact its work order hands it.
  Under `witnessed-only` it first re-checks a fact another agent claimed.
- **`roles.verifier-context`** is `cold` by default: a reviewer or skeptic is not handed the author's
  reasoning, and a diff review does not tell its readers to read the commit messages. Under `warm` it may be.

Commit the key, then run `render_agents.py --write` for the agent files and
`check-protocol-parity.test.sh --render` for the review harness, and start a new session.

The `gov-tester` role plays four acts, and its task names which: <!-- usage: agent:gov-tester -->

- **Attribute a red.** The Test step hands it an OWN or blocking MIXED red, and it answers whether the code
  missed or the spec was wrong: `code-miss` or `spec-wrong`.
- **Answer the Test step's question.** It returns `answered`, with the answer and its evidence.
- **Design a probe.** For a pinned probe it writes the method and the outcome that would make the probe
  lose, before anything runs, and returns `designed`.
- **Judge a claimed probe verdict.** It reads the recorded outputs and returns `judged`.

It writes an experiment's files under the scratch path its task names, and nothing in the repository. A visual
check needs a browser tool, which no harness grants it yet, so it designs one as unrunnable and says so.

The `gov-reviewer` role reviews a spec set or a diff through one lens, read-only; it replaced the
separate spec and diff reviewer roles, and both review stages spawn it. It writes nothing.
<!-- usage: agent:gov-reviewer -->

The `gov-prompt-writer` role frames the task a role agent is handed. It is a cycle role: the
driver calls it around an item, and no checklist item names it as its actor. The one file it writes is the
next role's prompt, through `handoff.py frame`. Its route, `--for`, its spawn, then the role's spawn with the lines
it returns, is step 5 of "How a task reaches an agent".
<!-- usage: agent:gov-prompt-writer -->

The `gov-planner` role drafts and judges a build's plan, and the `gov-architect` role inventories a
build's scope and decomposes it into units. Both write records only, under the build's folder. The planner also
groups a build's units into streams, through the `plan-streams` harness, where
[`design.streams-when`](policy.md) says so.
<!-- usage: agent:gov-planner --> <!-- usage: agent:gov-architect -->

## Which items a role acts in

Run `python tools/loop/loop_items.py matrix` to see who acts where. <!-- usage: script:tools/loop/loop_items.py#matrix fa8887f6 -->
It prints one row per role, then one per other kind of actor (`command`, `executor`, `hook`, `owner`), and one
column per step, each cell naming the items. The table is worked out from the loop's items each time you run it,
your overlay's items and roles included, and is stored nowhere.

- **One role:** add `--role gov-builder` to print that role's items alone, each with its inputs and its return.
- **For a script:** add `--json`.
- **A role with an empty row** acts in no item. `gov-reviewer`, `gov-skeptic` and `gov-synthesizer` are spawned by
  the review workflows instead, and `gov-prompt-writer` works around an item. A role that acts nowhere at all
  fails `check_roles.py`.
- **A line opening `loop: undeclared`** names an item whose role your install does not hold.

Each agent file carries its own role's items under `## Items`, and no other role's. An edit to an item therefore
makes the agent files out of date: run `python tools/roles/render_agents.py --write`, then start a new session.
Without the loop kit the files carry no such block, and the render says `items unresolved: no loop kit`.

## When no role agent can be spawned

Inline work is refused: the main session does not write a spec, review one, build a unit or run the
closing review itself. A stand-in declares itself by rendering the role's handoff with
`handoff.py render ... --stand-in`, and the policy key `roles.no-spawn` decides whether that render
is admitted at all:

- `executor-role-session`, the default: every `--stand-in` is refused. The refusal names the route
  that is always open, spawning the role through an `Agent` call or a listed harness. An item no
  agent can take goes to a role session that an executor starts, and that executor is
  dWellOiledMachine's, not yet built.
- `refuse`: every `--stand-in` is refused, naming the key.
- `recorded-stand-in`: a stand-in is admitted only where an owner has waived it in
  `role-stand-in-waiver.txt` under `<memory root>/project/`, which holds an owner's row per build
  and role.

So under the default a waiver row alone admits nothing: set `roles.no-spawn = "recorded-stand-in"`
through the policy file's one door, `policy_edit.py`, first. Where the policy kit is not installed,
the waiver row decides, as before the key. A waiver never admits a write the hooks refuse. For the
row grammar, read the roles README's "Standing in for a role" section; no tree holds the registry
until an owner writes its first row.

A fork a role meets while you are away is answered by the policy key `run.on-owner-question`, which `handoff.py owner-question --kind fork` prints: under the default, `best-effort-recorded`, it prints `resolve`, and the role resolves the fork by `principle.p18` and writes its record in the spec's open-questions item, `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.<tag>`; `park-item`, `park-build` and `stop-run` print themselves. `--kind owner-gate` and `--kind refusal`, an `owner` refusal's, read the same key, while `--kind ratification` and `--kind owner-write` always print `owner`, and an unknown kind exits 2. `unattended.sh --dispatch` refuses a FORKED unit with check 49 under every answer: `resolve` names the record each open fork owes, `park-item` parks the unit as a decision row naming its open forks, `park-build` parks the build as one decision row naming every FORKED unit, and `stop-run` names `--abort` as the next verb. <!-- usage: policy:run.on-owner-question c89d20e3 -->

While you attend, every question is yours whatever that key reads, so the door prints `owner`. It prints one line, `<answer> · <source>`, and the source says why you count as attending or away. No flag says it: one function, `derive_attended` of the roles kit, reads it for every caller. You attend where the `attendance` value in force adds `ask-live`, which `announce`, `confirm-steps` and `confirm-acts` do, or where you opened the session's newest turn; you are away where its newest turn is a scheduled wake. A line that is only an app notice, which the desktop app writes into the transcript when a session it started ends a turn, is no turn of yours; the same line with your words in it is one. `handoff.py owner-question --kind fork --build <slug>` reads that build's own attendance override, and the policy value without `--build`; `--session <sid>` names the session whose turns are read, this one by default. Inside a run, whose start `--since <utc>` hands the door, or which the door reads from the run-state file of the `--build` it is given while this session holds that run, you attend by a turn only where you typed it after the run started: the prompt that launched the run never counts, nor does a turn typed in the very second it started, so type again if you did. The source then names your newest turn's time, or `no owner turn since` the start, and `--since` takes `YYYY-MM-DDTHH:MM:SSZ` alone, exiting 2 on any other value. Outside a run, where the attendance value or the turns cannot be read, the source opens `unread:` with the reason, and you count as attending, so the question is held rather than decided for you. Inside a run, a posture the run cannot read, such as an attendance value with no loop kit or policy kit to answer it, leaves the turns to decide: you are away unless you typed after the run started. Turns that cannot be read there count you as away too. In short, presence the run cannot read is away, unless it reads that you typed after the run started. In each case the source opens `away: unread since` the start with the reason, such as a missing kit or transcript, or both reasons where neither can be read, and `run.on-owner-question` then decides, because a question held there would wait for nobody. With no policy kit nothing answers that key, so the door exits 2 naming the kit. To be asked live whatever the transcript says, set an `attendance` value that adds `ask-live`.

A held question is asked at once: `--dispatch` of a FORKED unit prints `owner question — asked live · <unit>#<F-id> · fork` for each open fork, writes each as a decision row and refuses, until your answer stands in the fork as `RESOLVED (owner, <date>)`. An answer that comes after the run decided the fork itself is placed as an amendment, as [the loop page](loop.md#placing-a-request-a-disposition-its-reason-and-its-check) says.

## When a builder's spec and the code disagree

A typed builder, the `gov-builder` role spawned by the unit harness, often finds that its spec and
the code disagree: a path that moved, a symbol renamed, a count, a line, a files-touched entry, a
criterion. The policy key `build.divergence` decides what it does. The main loop reads it once with <!-- usage: policy:build.divergence c6cf0e36 -->
`python tools/policy/policy.py get build.divergence` before the first unit dispatch and passes the
value to every unit harness call as `divergence`. The harness refuses a typed call without it, a
value outside the two below, and an untyped call that carries it, since an untyped builder changes
its spec first.

- `proceed-recorded`, the default in every preset: the builder builds what the spec's goal and
  acceptance criteria require, and writes each mismatch as one entry of `deviations` in its pass file. The
  command that closes its pass, `close_pass.py`, writes one deviation record per entry, in its build's
  `build/` folder, in the same pass commit. The record
  departs from `<unit>@rev-N`, its hand-off is `spec-to-code`, its cause `builder discovery`, its
  approver the author under this key, its follow-through `usage spec-revised`, and its `Risk` is the
  builder's own class: editorial, additive, stricter, loosening or breaking. The builder returns
  `committed` and lists the records in `deviations`; the harness passes on only the paths shaped as
  that unit's own records in its own build. No spec revision and no re-dispatch comes before the
  commit. The commit check, check 23 of the unattended leg and the pass selector each admit those
  records without a `--dispatch`, and only that unit's own.
- `hand-back`: the builder returns without a commit and a `why` opening `DIVERGENCE:`, and the spec
  writer revises the spec before the unit is dispatched again. This is the behaviour before the key.

A builder rendered by hand, `handoff.py render --role gov-builder`, finds the
same value in its task, under its own heading:

```
### build.divergence

proceed-recorded
```

The render writes that block for every policy key the role's text names in backticks that
`roles_lib.HANDED_POLICY_KEYS` holds, today `build.divergence` alone, with the value the policy kit
answers, its default where the file sets none. With no policy kit no block is written, and the builder
takes its stated default. The catalogue checker's rule R17 (`check_roles.py`) is red when a role's own text,
as gov ships it, names a policy key that the render or a harness spawning the role does not hand. Its rule R19 is red
when a role gov ships that writes product does not name `close_pass.py`, the command that closes its pass, and a note
says so when no role writes product.

Your own rules for a role may name a policy key too. Where an overlay unit in
`.governance/instructions.toml` cites one in backticks and a route that spawns the role does not hand its
value, the checker prints a note and never a defect. The note names the unit's tag, the key and each such
route. The agent on that route reads the key's name without its value, so state the value in the unit's own
text. Excluding a role reds nothing under this rule either.

Under either value, a spec whose goal and acceptance criteria cannot hold together is still handed
back. Set `build.divergence = "hand-back"` through the policy file's door, `policy_edit.py`, to keep
every mismatch for the spec writer.

The deviation join checks what was recorded. With `DEVIATION_BUILDS_CUTOFF` set in
`.memory-tree.conf`, every build whose README `opened:` date is on or after it joins the join's
population: a spec revised after its unit's first pass, with no deviation record departing from that
revision, reds the routed-commits leg at the close. The join does not see:

- a mismatch the builder met and did not record, where the spec never moves after the pass. The
  closing diff review judges code that silently departs.
- whether a record's `Risk` class is honest, or whether a loosening or breaking record should stand:
  read the build's `build/` folder for them, and revert the unit where one should not.
- a build opened before the cutoff, which reads as it did, and whether a README's `opened:` date is
  true.

## How a builder closes its pass

A builder's last act is one command, which writes the pass's records, runs its checks and commits:

```
python tools/roles/close_pass.py <pass file> --build <slug> --unit <unit-id>
```

The pass file is one JSON object in the builder's scratch folder. `subject`, one line naming the unit, `body` and
`files` are needed. `grown` says why a shell file grew, `acceptance` lists what was observed for each criterion, and
`deviations` lists each place the build departs from the spec. The command stages the files by name, raises the
`shell-role` row of a shell file that grew, writes the acceptance ledger and a deviation record per entry, runs
`positional.py check` and `writing_practice.py check pinned-facts` over what is staged, renders the codebase map where a
file outside the memory tree is staged, and commits through the hooks, the message ending in `Pass: <unit-id>` and the
charter's trailer. A shell file is a `.sh`, or a file with no extension that opens with a shell's `#!` line. A step whose kit you have not installed, or whose list
you never seeded, is one `note:` line and is left out.

| Exit | First line | What to do |
|---|---|---|
| 0 | `committed <sha>`, then the commit's files and the notes | read each `note:` line: a check of the `commit-msg` hook that did not run says so there. The pass is closed |
| 1 | `not committed`, then every fault found so far | fix them and run the same line again |
| 2 | the usage, or every defect of the pass file | fix the pass file; nothing was written |
| 3 | `still going: run the same line again` | run the same line again, which joins the run in flight |

Running the line again is always safe. It joins a run that is still alive and prints that run's answer. Otherwise it
starts anew after a fault or a run that died, with one exception: a fault that no call printed in its first minutes is
printed once more, and its last line then says that nothing was run and that the same line run again starts anew. A
committed answer is printed again as long as your branch holds that commit and its files are unchanged. A record that a
corrected entry replaces is taken out, and so are the staged change, the widen record and the raised row of a file you no
longer list. Your work tree keeps the file itself. Beside the pass file,
`<pass file>.log` holds every step's full output. The commit takes the whole index, as a commit by hand does, so a path
someone else staged in the same tree goes with it, and the answer lists it. The map is rendered from the work tree, so it
may name a file someone else has not committed yet. The commit holds the map's README too where the render wrote it, and
leaves alone one you wrote by hand. You may run the command yourself, for a pass
you built by hand.

The same pass file path may be used again, for another unit or for a later pass of the same one. Each pass that lists
`acceptance` writes a ledger of its own, and the records of other units and of committed passes stay as they are.

## When a role asks for a probe

Any role can ask for a test it was not handed. It returns `outcome: probe` with three fields: `subject`, what
the probe is about; `question`, what it should settle; and `kind`, one of `verification`, `reproduction` or
`experiment`. Every agent file shows this shape under `## Return`, after the refusal. The return check
refuses one with an empty field or another kind, naming the field, and the catalogue checker refuses a role
file whose own `outcome` set holds `probe`.

The driver then opens the probe with `probe.py trigger --cause raised --asker <the item> --subject <subject>`
and pins it with the return's question and kind. The policy key `probe.raise` says whether a role may ask:
where it refuses, no probe opens and the item goes on without one.

## When a handed fact is wrong

A work order hands a role facts with a key each, and a fact can be wrong: the record it came from was mistaken, or
its source moved. The role then works from what it read, never from the false fact, and declares the repair in its
return. Where it finishes its item, the repair is one `establishes` row of the kind `repair`, holding the key of the
fact it was handed, what it found and the key of what it read. Where it cannot finish, it returns
`outcome: contradicted` with the same three fields, `handed`, `found` and `read`. A repair changes no record but
the role's own return, and one that would change what the role was asked to produce is a divergence instead. The
return check refuses a repair whose key is no fact key or whose `found` is empty, naming the field.

The policy key `roles.on-contradiction` decides where a repair goes.

- `repair-and-record`, the default: the build whose record holds the fact is asked to fix it, with one low ask in
  that build's backlog.
- `return`: the item goes back to the one that produced the fact, and is not offered again. Where the work order
  names no such item, the driver takes it.
- `ask`: the owner is asked.

The key is applied when the return is routed. Nothing hands its value to the role, so a role may finish with a
`repair` row under any of the three.

File and route the repairs of one return with the unattended driver's `--repaired <slug> --return <file>`, the slug the
build whose role returned it. <!-- usage: verb:unattended.sh:--repaired 9507c7ae --> It prints one route line per
repair. An ask is filed in the producing build's backlog only where `ASKS_CMD` is declared in `.unattended.conf`;
otherwise the verb prints the rows and writes nothing. A second repair of the same fact with the same finding
prints `reused` and the ask's id. One with a different finding files one ask holding both, and prints
`route route-back` naming the producing build, since two roles disagree about its record. To see the routes and file
nothing, run `handoff.py route-repair --return <file> --build <slug>`.

## When a role refuses its item

Every role's return also carries the refusal. An agent that cannot do its
item returns `outcome: refused` with three fields: `rule`, the name of the rule that refused; `remedy`,
one line saying what would let the item go on; and `actor`, who can perform that remedy: `self`, the
agent itself; `producer`, the item whose output it was handed; `driver`; `owner`; or `build:<slug>`,
another build. The shape is declared once, in the roles kit's `role-schema.toml`, and every agent file
shows it under `## Return`, after the role's own fields. A role file whose own `outcome` set holds `refused` is refused by
the catalogue checker. The return check refuses a refusal whose actor is none of the five, whose
`build:` slug is not letters alone, or whose rule or remedy is empty, naming the field. Two more fields,
`breaker` and `count`, are optional: the refusal breaker writes them and no role does.

`handoff.py route-refusal --return <file>` reads such a return and prints one `refusal —` line saying
where it goes:

- `self`: `route retry · re-offer bounded`. The same item goes back to the agent, at most
  `roles.retries` times; past that, the driver takes it.
- `producer`: `route route-back · re-offer never · item <tag>`. It goes back to the item of the first
  upstream row of the work order the return answers. With no such row it is `route driver`, and the
  line says why.
- `driver`: `route driver · re-offer never`. The driver performs the remedy, then dispatches afresh.
- `owner`: `route owner · re-offer never`, with the answer `run.on-owner-question` gives the kind
  `refusal` while you are away. Add `--budget-spent` once the build's rework budget is spent: the
  default then answers `choose-ending · endings park-item > park-build > stop-run`, never `resolve`, so
  best effort picks one ending, most work kept first, records the pick as a fork's record, and takes
  no further lap.
- `build:<slug>`: `route ask build:<slug> · re-offer never`. The main loop files an ask for that build.

Only a `self` refusal ever goes back to the agent that refused. Each line ends with the build and the
rework draw you are to make.

A return whose `breaker` reads `open` comes from an act the refusal breaker ended, and the verb makes that
draw itself: one `re-dispatch` on the rework budget of the build its work order names, before it prints the
route. The line then ends `draw none · budget drawn`, so draw nothing more. Once the budget is spent it ends
`draw none · budget exhausted`, and the route is the one `--budget-spent` gives. Run the verb once per
return, since each run draws. Where it cannot draw it exits 2 and prints no route: the return answers no
work order, the work order names no build or no item, no loop kit is installed, or the budget refuses the
draw. If the draw ran out of time it may have landed, and the message names the `budget.py state` command
to read first.

Record the refusal with the unattended driver's `--refused` and its `--rule`, `--remedy`
and `--actor` flags, as the loop page says. The verb exits 0 printing the line, 1 naming each defect
of a return that is no valid refusal, and 2 when a reader it asks refuses or a breaker's draw is not made.

## How work passes to another session

No role writes a prose prompt for another session. Work leaves your session in one of two ways.

- **A question, a review or any other piece of work** goes as one mailbox message of kind `intake`, sent
  with the roles kit's `handoff.py`:
  `handoff.py send --to build:<slug> --build <your slug> --for <role> --input question=<file>`,
  adding `--input goal=<file>`, `todo=<file>` or `route=<file>` where you have them.
  `--to` names the build whose driving session takes the work, or `unit:<id>` for one of its units;
  that session's boundary read surfaces the message. `--build` is your own build, whose mail ref the
  message is posted on. `--for` names the role the work is for. The message body is a `for: <role>`
  line, then each input under its name. The question's first line is the subject. The mailbox needs
  `RUN_CLAIMS` on. The verb prints `handoff — sent · intake · <message id> · <to>`. If the mailbox
  refuses, you see its line instead, such as `mail — refused · recipient`, and the same exit. A `node:`
  or `project` recipient is refused: no session's boundary read surfaces it.
- **A unit's work** is offered at placement, with the runtime kit's
  `unit_holder.py offer <slug> <unit> --to <fleet tag>[/<session>]`, as the runtime page says.
  `handoff.py send --unit <id>` is refused, printing `handoff — refused · a unit is offered: unit_holder.py offer <slug> <id> --to <target>`.

**The receiving session renders the work order.** When its driver reads an `intake` message at an item
boundary, it frames the message through the prompt writer:
`handoff.py render --role gov-prompt-writer --build <slug> --for <role> --input question=<the message body> --part pointer`,
`<role>` being the one its `for:` line names. It spawns
the prompt writer with that task, then spawns the role with the lines it returns, as step 5 of
"How a task reaches an agent" says. A role the receiving catalogue does not hold is refused by that
render's `--for`, and nothing is spawned.

Repositories that installed the kit before this change hold the retired role `gov-session`. The roles
kit's upgrade step `roles/gov-session-to-intake` removes its file and its row of `.claude/roles.json` on
your next `govkit update`. A house-rule unit for `gov-session` in your overlay is your own text: the step
keeps it and names it.

## What the hooks refuse

- An `Agent` call whose type is not a `gov-*` role, or whose prompt is not a rendered handoff. Each
  such refusal ends by naming the policy key `prompts.author` and its value: `prompt-writer`, the
  default, or `requesting-worker-rendered`. Under both, the prompt must be a handoff that
  `handoff.py render` produced.
- An unframed spawn under `prompt-writer`: an `Agent` call of any role but `gov-prompt-writer` whose
  task carries no single `### framing:job` block, no single `Framed by:` line inside it, or a
  `Framed by:` line naming anything but a prompt writer's work order under the build's `prompts/`
  folder whose marker holds that task-sha. The refusal names the key, its value and the prompt
  writer's route: render it with `--for`, spawn it, spawn the role with the lines it returns, with
  `--framed-by` for a prompt writer that could not render.
- A framing by anyone else: `handoff.py frame` from any caller but a `gov-prompt-writer` agent, your own session
  among them. The refusal shows the caller and the command. Render the prompt writer with `--for` and spawn it.
  A prompt writer is held to its own work order: `frame` on any other file is refused, as is one on its own file
  after you rendered that file again, and so is every `handoff.py render` it runs. That refusal adds the reason.
- A changed pointer: an `Agent` call whose prompt holds no `## Task` section and is not exactly the two lines
  `handoff.py render --part pointer` prints. The refusal shows the line 2 it wanted. Resend those lines, or
  render again if the prompt file changed.
- A misnamed spawn: an `Agent` call whose `description` is not the name `handoff.py render` printed.
- A stale handoff: an `Agent` call whose handoff was rendered from role text other than the text its
  agent type was rendered from. The marker's `role-sha` must equal the `role-sha` the role index
  holds for that role; the refusal names both values. Re-render the handoff, or the index with
  `render_agents.py --write` where the role changed after it. An index holding no `role-sha` for the
  role, as one rendered before the key existed does, refuses every spawn of it until it is re-rendered.
- A handoff whose handed fact moved: a `blob:` or `record:` key whose source now holds other bytes
  than the ones it was cut from, or none. The refusal names the key and both blob ids. Re-render the
  handoff, which cuts it fresh. A handoff rendered before fact lines existed carries none and passes.
  A fact line or marker line inside a fence is content and is neither re-cut nor counted.
- A handoff whose `## Task` section ends inside a fence that never closes. The refusal names the line
  of the file the fence opened at. Re-render the handoff.
- A handoff whose typed input block, `### input:question` or `### input:diff`, holds a fact line, a
  `gov:handoff` marker line or a `Framed by:` line, inside a fence or not, or leaves a fence open. It is
  checked in the prompt and then in the file, before the marker lines of either are counted. The
  refusal names the block and the line. Correct the value and re-render the handoff.
- A handoff whose fences were moved across its blocks: a fact line that does not sit two lines below
  its block's heading, or a handed block whose content does not sit inside its own fence, or whose
  fence is followed by anything but blank lines before the next block. A typed input is written
  unfenced, so its block is held to the first rule only. The task envelope's closing
  line may follow the last one. The refusal names the block and the line of the file. Re-render the
  handoff.
- A tool write to `.claude/roles.json`, or to the agent file `.claude/agents/<role>.md` of a role the
  index names, from any writer, the main session included. `render_agents.py --write` is their one
  writer. Your own files under `.claude/agents/` are not affected. The policy kit's commit guard also
  admits a commit of these files only as `render_agents.py --write` leaves them.
- A `Workflow` call that runs anything other than a listed harness with its `roles` argument.
- A `Workflow` call whose listed harness is not at its landed blob: the file differs from the bytes the
  landed revision holds for it, the default branch's tip the policy kit names, or the landed revision
  holds no such file. An edit committed and not yet landed is refused like one never committed, since
  the merge bar has not read it. The refusal names the harness and the landed revision's first eight
  hex digits; land the edit, or run the harness at its landed bytes. Every listed harness it nests
  through its own `workflow()` call is held the same way, as deep as they nest and whatever the call's
  arguments, so running at landed bytes means all of those files for the whole call. A nested call that
  names no quoted listed harness is refused too, naming its line. The nested calls are read from the
  script's text, so one hidden from it, or a nested file edited after admission, is not seen. A checkout
  with CRLF line endings compares through git's own filters, so it is not refused for them. Without
  the policy kit no landed revision can be read, and every listed harness is refused, naming the kit to install.
  <!-- usage: hook:spawn-guard 66668593 -->
- A role agent's direct return that fails its role's `return` template: no `json` block or
  `key: value` fields to read, a required field missing, a field the template does not name, a value
  of the wrong type or outside its set, a `sha` naming no commit, a `path` naming no file, or an
  `answers` naming another work order. The stop is sent back to the agent with every defect named, up
  to `roles.retries` times (3 unless your policy file sets another, at most 4, the most a build or review
  harness takes; a larger value is an invalid policy file); after that the stop goes ahead and the
  record under `.git/return-check/` says the return stayed invalid. A failed check never blocks a stop.
  <!-- usage: hook:return-check 2329c48d -->
- A role agent's `Read`, `Grep` or one-command shell read whose answer its work order already holds: lines
  inside a file range handed there, while the file is unchanged; a whole method document whose slice is
  handed; or a `git rev-parse`, `git branch --show-current`, `git merge-base` or `git ls-files` whose handed
  value still holds. The refusal names the call, the block and the key it is handed under: use the text
  there. The policy key `roles.answered-calls` decides it: `refuse`, the default; `warn`, which runs the call;
  or `record`, which runs it and says nothing. Under each, one line goes to the session's file under
  `.git/gov/answered-calls/`. Never counted: a read of any line the work order does not hold, a file that changed, a
  verifier's read of what it verifies or of the code handed under `input:code`, an agent holding no rendered work order, and the main session. If the
  hook itself fails it records that, and the call runs on Claude Code below 2.1.295. With no hooks kit installed it
  checks nothing, prints one line naming the kit, and the call runs.
  <!-- usage: hook:answered-calls 6869b5bd -->
- A spec write from anything but the spec writer, and a product write from anything but the builder
  on a specced unit. The main loop may still flip a spec's `**Status:**` line.
- Any file write from a role declaring `writes = none`: such a role writes nothing in the repository.
- A write from a role declaring `writes = review` outside a build's reviews folder,
  `<MEMORY_ROOT>/builds/<slug>/reviews/`. A review harness run with its default `reviewDir` is
  refused there; pass `reviewDir` under that folder. Where `roles.json` was rendered before it held
  the `classes` map that spells the folder, every such write is refused until
  `render_agents.py --write` re-renders it.
- A role agent running the bar, the self-test runner or any suite, beyond what its grant allows.
  A gate run by its full path from a directory outside every checkout is judged by the index of the
  checkout that holds the script. Where neither sits in a checkout, no grant can be read, so the bar
  runners and the suites are refused there with or without `roles.json`.
- A role agent's polling wait: a `tail` that follows a file, a `sleep` inside a `while`
  or `until` loop, in PowerShell a `for` or `foreach` one too, or a `sleep` of 5 s or more.
- In a session routed to a live build, a final message that leaves out the `agent` or `returned`
  line of an agent its turn dispatched or received. It is refused once per turn end, and the
  refusal prints the lines to paste, derived for it by `handoff.py agents`; where it cannot derive
  one, it names that verb instead. This one switches on with the route, not with
  `roles.json`, and only where the governing doc's micro-formats define both lines.

All of these switch on where `.claude/roles.json` exists. Where it is missing but `.claude/agents/`
still holds an agent file the kit rendered, the hooks refuse every spec and product write, every
other file write from a role agent, every role agent's gate run and every `Agent` and `Workflow` call, naming the index, until
`render_agents.py --write` restores it. In a repository that never adopted the kit, a missing index
switches nothing on.

The main session's reads are held too, by the policy key `driver.reads`, wherever the policy kit is
installed, with or without `roles.json`. Under its default, `state-reads-only`, the main session's
`Grep` and `Glob` are refused: a search is a scout's task. The refusal names the key, its value and
the remedy, dispatching the `gov-researcher` role through a rendered handoff. Its `Read` of a named
file is still admitted. Under `none-scout-only` its `Read` is refused too. Under `read-only-probes`
all three are admitted. A role agent's reads are never refused by this key. Without the policy kit,
every read is admitted with one stderr line saying `driver.reads unarmed`. To change the value, set
it through the policy file's one door, `policy_edit.py`.

A role agent's writes made through Bash or PowerShell are held too. A redirect, `tee`, `touch`,
`mkdir`, `cp`, `mv`, `sed -i`, `perl -i`, `git apply`, or a literal write call inside `python -c`,
`node -e` or a `python -` heredoc meets the same refusal an `Edit` of that file would. Where the
agent's work order hands an allowance, the write must also lie under one of its paths; an allowance
of `none` admits no write in the repository. With no allowance found, the write is held to the
role's write class alone. The refusal names the file, the shell shape and the allowance, and leaves
the remedy to whoever dispatched the agent: re-scope the work order, or route the write to a role
whose class covers it.

The command is read the way the shell reads it: a comment, an escape and a here-string are read before quotes pair.
So an apostrophe inside a `#` comment, an escaped quote such as `it\'s`, a PowerShell backtick, block
comment or `@' '@` here-string, and a shift such as `(( n = 1<<k ))` do not hide a write on a later line.
The same holds inside a quoted `"$( )"` or backtick pair: a heredoc holding a quote, as in
`git commit -m "$(cat <<EOF ... EOF)"`, hides no later write. A command whose quoted `$( )` is never
closed is refused for a role agent, since the hook cannot tell where it ends; the shell would refuse to
run it anyway.

The hooks do not see the main session's shell writes, its `grep`, `find` or `cat` run through
Bash, a write made from inside a script file a command runs, a path built at run time (a variable
or a joined path), `rm`, `git checkout`, `git restore`, `git stash`, a patch piped into
`git apply`, `--bare` runs, agents a harness spawns internally, session-to-session messages, or a
`roles.json` the main session edited by shell and never committed. A word such as `install` or
`touch` left unquoted as an argument, as in `grep -n install notes.md`, reads as a write; quote it.

## In a repository that adopts the kit

`govkit apply` installs it by default, and `govkit update --write` adds it to older installs. It
needs the kickoff and memory-tree kits.

- The base roles, workflow table and scripts are the kit's and are replaced on every update.
- The overlays and `policy.toml` are seeded once and then belong to the adopter.
- `adopt-roles.sh --scaffold` renders the `/build` Skill, the agent types and `roles.json`. With no
  governing doc at the memory-tree conf's `CHARTER`, it renders the Skill alone and exits 3, and no
  hook check turns on.
- The `/build` Skill names each harness where the install holds it. Only
  a `workflow`-driver harness of the workflow table resolves as the role index does, from the tool
  root, so a kit govkit landed under its id is named there. Every other tool-root citation of the
  template, the merge bar's among them, resolves from the roles kit directory as `derive_kit_paths`
  resolves a rendered guide's: a receipt row can place it, and at a prefixed install a file at the
  repository root never answers it. The plain prefix fills whatever neither holds. `apply` runs the
  adopter before the harnesses are rendered, so a first install names the plain path until the next
  `--scaffold`, which `govkit update` runs; `--check` reads the Skill out of sync until then.
- `/build`'s harnesses ship in the `review-harness` kit, which is not a default. Without it the role
  agents and handoffs still work, and three tools print a note naming the missing harness: the
  catalogue checker `check_roles.py`, `render_agents.py`, and check-wiring's session-start report.
  `roles.json` lists only the harnesses the install holds, so the spawn guard never admits a path
  that does not exist; an index naming one the install lacks reads out of sync under
  `adopt-roles.sh --check` until `--scaffold` renders it again.
  `render_agents.py`, run by `adopt-roles.sh --check` and the `roles render wiring` leg, is the one
  reader that prints `misplaced`. It does so for a harness absent where the resolver looks, while
  a file of its name sits directly inside a directory under the tool root beside the harness's
  template or a `kit.toml` declaring its home: its kit holds it elsewhere, and the leg fails on it.
  A harness its kit ships with no template, `unattended-unit.js`, is marked by `kit.toml` alone. A
  file of its name beside neither mark is not counted as its kit's, and reads as the note.
  check-wiring's note names `adopt-roles.sh --check` as the command that says which.
- The `[roles]` rule and the Agent roles section ship with template v4.4. The render reads the
  template the renderer kit ships beside its engine, so an update brings them; a copy seeded earlier
  at `playbook_path` is no longer read. Without the playbook renderer,
  fill `{{ROLE_ROSTER}}` from `python <prefix>/roles/handoff.py roster`. <!-- usage: script:tools/roles/handoff.py#roster 739c5825 -->
- A line of `check_roles.py` carrying `R18` means the kickoff kit's brief and the roles kit's list of what
  a role can be handed no longer agree, and it names the sub-head or the key. In the repository that
  develops the kits there are two remedies for a new sub-head: add its key to the `brief` family of
  `READ_FAMILIES` in `roles_lib.py` and to the `reads` of each role that needs it, or declare it with its
  reason in `UNHANDED_BRIEF_HEADS` beside that list. Neither works for a `### Prompt` sub-head, whose
  matter belongs under `## The prompt`: remove the sub-head. In your repository both files belong to the kits
  and an update brings them together, so a red means one was edited or left behind: restore that file.
  With no kickoff checker, or no bash to run it, the check prints `R18 unarmed` and grades no sub-head.
- The upgrade step `roles/reviewers-to-gov-reviewer` renames the `gov-spec-reviewer` and `gov-diff-reviewer` agents to `gov-reviewer`, and stops writing nothing where the two reviewers differ.
  `govkit update` reaches it in an install older than the merge of the two reviewers. It needs the
  repository's own roles kit, so the update stops before it and leaves an order under
  `.governance/outbox/` naming the command to run by hand. The step stops, exit 1, with no file
  changed, where the two reviewers hold a `[gates]` row or a policy key the catalogue names with a
  `<role>` segment, such as `roles.model.<role>.<harness>`, differently, one of them unset included,
  naming both and the key, though never for an effort level;
  where an overlay row's `edges` names either retired reviewer's role tag, whose pin
  you re-point at `role.gov-reviewer`; and where a file it would change is not committed. Otherwise
  it keeps every stage at the level it ran at: in the house file and the policy file it writes one
  `gov-reviewer` level, the higher of the two where both held one, and a stage entry wherever a
  stage would move. It moves each `[gates]` row and policy key the two held alike, re-spells each
  overlay value that was an old tag, appends a filled old house overlay to `house/gov-reviewer.md`
  under a line naming it, removes the two old role files, and re-renders the agent types and
  `.claude/roles.json`. Its down restores every file from the before-image under
  `.governance/steps/`, and refuses one edited since. A session started before the step keeps the
  old agent types until it restarts.

## Adding your own role or workflow

A role or workflow of your own is a row in your overlay, `.governance/instructions.toml`, never a file
under the kit's `agents/` or a line in its `workflows.toml`: the kit's files are replaced on every
update, and your row is not. Every reader takes the composition of gov's rows and yours at HEAD, so
commit the row before you check it: `check_roles.py`, `render_agents.py` (the agent types and
`.claude/roles.json`) and `handoff.py` read it, each through the playbook kit's
`overlay_rows.py compose --kind role` and `--kind workflow`, run by the loop kit's `composition.py`.
See [overlay rows](overlay-rows.md) for the edge grammar, pins and exclusions every kind shares.

Gov's own rows are the ones your rows compose beside: each role is `role.<name>` and each workflow
entry `workflow.<name>`, the tags an `amends`, a `supersedes` or an `instructions.exclude` names.
Run `python tools/roles/check_roles.py` to grade the composition. <!-- usage: script:tools/roles/check_roles.py 59023e37 -->
<!-- usage: role:role.gov-architect --> <!-- usage: role:role.gov-builder --> <!-- usage: role:role.gov-orienter --> <!-- usage: role:role.gov-planner --> <!-- usage: role:role.gov-prompt-writer --> <!-- usage: role:role.gov-researcher --> <!-- usage: role:role.gov-reuse-scout --> <!-- usage: role:role.gov-reviewer --> <!-- usage: role:role.gov-skeptic --> <!-- usage: role:role.gov-spec-writer --> <!-- usage: role:role.gov-synthesizer --> <!-- usage: role:role.gov-tester -->
<!-- usage: workflow:workflow.orient --> <!-- usage: workflow:workflow.reuse --> <!-- usage: workflow:workflow.spec-write --> <!-- usage: workflow:workflow.spec-review --> <!-- usage: workflow:workflow.build --> <!-- usage: workflow:workflow.closing-review --> <!-- usage: workflow:workflow.gate-bar --> <!-- usage: workflow:workflow.research --> <!-- usage: workflow:workflow.handoff --> <!-- usage: workflow:workflow.bookkeeping --> <!-- usage: workflow:workflow.plan --> <!-- usage: workflow:workflow.design -->

- **Your own role** is a `[[role]]` row tagged `role.adopter.<name>`, its `name` that `<name>`. It
  carries every key a role file's front matter carries, each a TOML value: `tools`, `shapes`, `reads`,
  `rules`, `writes`, `verifies`, `subject-reads` and `never` as lists, the rest as strings, `budget` among them. The catalogue
  checker grades it by every field rule gov's roles meet, the shape kinds of `shapes` included, and the
  role index lists it with `origin: repository`. A row holds no body, so no agent type renders for it,
  no handoff renders it, and R5's body and static-block arms pass it over with one note; a role that
  needs a body stays a file under the kit's `agents/` until it moves.
- **Your own workflow** is a `[[workflow]]` row tagged `workflow.adopter.<name>`, its `name` that
  `<name>`, carrying the keys a `workflows.toml` entry carries. Its roles are gov's slots or yours, and
  no loop row places it. The tag index reads it as a member of the `workflow` namespace beside gov's
  entries, each `workflow.<name>`.
- **A scenario's rows.** A scenario that activates `kind.role` or `kind.workflow` rows reaches the
  composition only for the build placed under it:
  `python tools/roles/check_roles.py --scenario-rows <file>` grades the composition with the rows
  `<file>` holds, `{kind tag: [row]}`, and prints each composed tag with its `origin`, `scenario` for
  those rows.
- **Acting in one of gov's items.** Your role acts in a gov item only through a pinned `amends` of
  that item's `actor` to `role:adopter.<name>`. The loop kit's item check runs
  `python tools/roles/check_roles.py --check-actor-patch <file>` for it, `<file>` holding the composed
  item and gov's actor, and admits the patch only where your role's `return` holds every row of the
  gov role's `return`, its `writes` holds the gov role's class, and its `shapes` holds the shape kind
  the item runs in. Each refusal names the role, the item and what is missing.

What is fixed. The role kind's row schema, `tools/roles/role-row-schema.toml`, opens `tools`,
`writes`, `gates` and `shapes` to widening by `add`, and `budget` to rising only; every other key is
fixed, `return` by the typed-record principle. A core role's `writes`, a role whose `layer` is
`layer.roles`, is fixed besides, and a role acting as `cycle` is fixed whole: no row amends,
supersedes or excludes it. The workflow kind's schema, `tools/roles/workflow-schema.toml`, opens
`roles` to `add` and fixes every other key, `driver` among them. An `instructions.exclude` of a leg a
role's `gates` names is refused naming the role, and one of a role an active item names as its actor
is refused naming the item. A role acting as `item` that no composed entry lists and no composed item
names reds the catalogue check, unless you take it out with what left it idle.

How a widening is reported: each `amends` that widens an open field is a classified operation of the
composition, printed by `overlay_rows.py compose` under `operations` and by `govkit update`'s delta
report, as every kind's widening is.
