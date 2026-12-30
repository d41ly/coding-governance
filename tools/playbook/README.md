# playbook — the charter renderer

Fills `coding-governance-agents.template.md` into a target repo's charter, as a re-renderable region.

```bash
python <prefix>/govkit/govkit.py intake --target <repo> --kits playbook,playbook-render,…
bash  <prefix>/playbook/adopt-playbook.sh --target <repo>
bash  <prefix>/playbook/adopt-playbook.sh --target <repo> --check
python <prefix>/playbook/render_playbook.py --render-scope <charter|entry-files> [--target <repo>]
python <prefix>/playbook/render_playbook.py --check-render [--scope <charter|entry-files|claims>] [--target <repo>]
```

## The one renderer of record

`render_playbook.py` writes two scopes and compares three, `--target` defaulting to this kit's repository.
`charter` is the region below, and `--check` is its compare. `entry-files` is `CLAUDE.md` and every other
harness alias, the pointer or copy the retired agent-instructions kit's adopter used to write itself: the scope
takes `--aliases`, `--mode` and `--force`, and with no `--aliases` it wires the ones `renderers.toml` assigns
it. `claims`, compare only, runs `check-playbook-parity.sh`'s arms until the charter's
stated values render from sourced fact units. Every write records the target's row in
`.governance/instructions.lock`. The agent files are not a scope: `render_agents.py` keeps them.

`--check-render` with no scope is the render gate, the `instruction render (one renderer of record)` leg, gov's
own: every scope; `renderers.toml`, where an instruction file claimed by two rows or none is red, the closed
population being `INSTRUCTION_PATHSPECS` in `instruction_units.py`; the status arm, where a malformed `change`
record is red; and `instructions-legacy.txt`, under `<MEMORY_ROOT>/project/` and never in this kit, a ledger
population whose row per instruction file not yet rendered from units is its path then the count, SHA and
disposition, under the policy key `instructions.legacy`; `instruction_units.py legacy --list` prints its seed. A template's `<!-- units: <selector> -->` line
expands to the lines of the units that selector selects, each unit active, and to nothing of its own.
A `fact` unit sourced `cmd:<command>` renders that command's one line of output, run in the target with the
caller's git variables aside and a 30-second bound. The command must be one of `REGISTERED_COMMANDS` in
`instruction_units.py`, a closed list a target cannot widen: any other reds the schema and refuses the
render, and so do a second line of output, a non-zero exit and a timeout.

`instruction_units.py schema` grades each unit row's fields and `one-fact` reds two active units holding one
fact or defining one term. `python <prefix>/playbook/core.py new instruction-unit <name> --kit <kit> --type <t>
--level <n> --text <line>` prints a row the schema passes and the command that writes it, and writes nothing.

## Why this exists

The charter used to ship with a prose companion telling an agent to fill every placeholder by hand
and delete the conditional blocks their project had no kit for. A catalogue and a program are two
answers to one question, and the catalogue is the copy that rots — so the catalogue is now a
declaration the engine reads, and what a program genuinely cannot decide moved to
`WIRE-INTO-PROJECT.md`.

## What it refuses

It never guesses. Every refusal names what the operator must supply:

- a placeholder the descriptor declares nowhere;
- an `asked` placeholder with no answer in `deploy.toml`;
- a `derived` placeholder whose probe returned nothing and that nothing answers — it does NOT fall
  back to a default it never declared, because a probe quietly returning the empty string is how a
  charter ships with a blank where a branch name belongs;
- a template that is its own charter: the template the render reads resolving to the `--charter` file;
- a `[charter]` entry that fails its grading (below);
- a `kit:` fence naming something that is not a registry entry;
- a `when:` fence naming a block the descriptor does not declare;
- a `drop_blocks` member that matches no fence and, where the template carries `{{PRACTICES}}`, names no
  catalogue row;
- a template carrying `{{PRACTICES}}` with a catalogue that does not read, or an active set the policy
  reader refuses, that cannot resolve, or that leaves no practice to render;
- a template carrying `{{OVERRIDE_RULE}}` where the policy reader refuses `charter.override` for any reason
  but a missing policy kit, `{{INSTRUCTION_MAP}}` over a document registry that does not read, or
  `{{PRINCIPLES}}` or `{{DECISION_PRINCIPLES}}` over a principle registry that does not read.

## The practice catalogue

`practices.toml` holds one `[[practice]]` row per practice: its tag, its one-line rule, what it changes at
each step, and the kit a line needs, where it needs one. A template's `{{PRACTICES}}` line expands to one
`- [<name>] <line>` per active row, before placeholders are collected, so a token inside a line resolves
as it would in the template, and a template with no such line reads neither the catalogue nor the key.
`instruction_units.py practices` lists, checks and resolves it. The active set is the policy key
`charter.practices`, and the render takes the `foundation` set where that key is a derived default or no
policy kit answers, printing which. A `drop_blocks` member naming a row leaves the active set, noted
`retired`, and still cuts the fenced text the template carries. `help/charter.md` is the adopter's page.

The charter carries one line per practice and never its reach: `instruction_units.py practices
--check-charter <path>` reds a line of a rendered charter's practices region that no catalogue row spells,
or that repeats a practice. The reach reaches agents in work orders instead: `load_sets.py derive` lists,
for a role reader, one unit `practice.<name>.<step>` per active practice reaching the step of its
workflow row, and `check --reach` prints them for the roles kit's handoff (PLAY-dOrderedCharter-21).

## The re-founded charter

From template v5.0 the charter reads in the front door's order, no heading numbered, its practices
between `<!-- gov:practices -->` and `<!-- /gov:practices -->`, the markers the roles kit reads its rule tags
between (PLAY-dOrderedCharter-2). Four more lines expand before placeholders are collected, each only where
the template carries it: `{{OVERRIDE_RULE}}`, the override rule's sentence for the value of `charter.override`
at the landed revision, `CHARTER_OVERRIDE_DEFAULT`'s where no policy kit answers, with a note naming the
value and its source; `{{INSTRUCTION_MAP}}`, `instruction_units.render_instruction_map`'s lines over the
target's document registry, one level each, then a `held —` line while a row carries `hold`, then the `preset —` line;
`{{PRINCIPLES}}` and `{{DECISION_PRINCIPLES}}`, one `- P<n> <line>` per row of `principles.toml`, the
decision principle, `principle.p18`, alone under the second. An older v4.x template, which only a fixture
plants now, renders as it did and reads no `charter.override`.

## Where a value comes from

In order: `deploy.toml`'s `[charter]` table, then `[answers]`, then the probe for a `derived`
placeholder or the declared default for a `defaulted` one. **An answer outranks a probe**, so a probe
that answers wrongly can be corrected without forking the descriptor. The render prints the answer
beside what the probe would have derived, and says when the two are equal. That is a note, never a
failure.

## `playbook_path` is retired

The render reads the template this kit ships beside its engine, at
`<prefix>/playbook/coding-governance-agents.template.md` in an install and at gov's root in gov, and
writes the charter named by `--charter` (default `AGENTS.md`). The two may not be one file. The copy at
`playbook_path` is no input of the render: an answer naming it prints one `retired` note, and nothing
of its bytes reaches the charter (PLAY-dOrderedCharter-34). The `playbook` entry no longer seeds that
copy (PLAY-dOrderedCharter-31): its seed rule and the placeholder hole that probed the copy left
together, the registry's `[[retired]]` row `playbook/seeded-template` names the copy, and `update` keeps
an adopter's, reading it `retired-edited` if edited and `withdrawn` if not. `--check` reports a
placeholder that survives the render.

## The `[charter]` table

`[charter]` holds values whose only consumer is this renderer. govkit's token context never reads
it, so nothing in it reaches an argv, and it may carry prose `[answers]` refuses: an em dash, a
backtick, angle brackets. That is where a commit trailer such as
`Co-Authored-By: Name <address>` belongs. The render refuses, naming the key:

- a key that names no declared placeholder;
- a key that names a token an argv or destination needs (it belongs in `[answers]`, where the argv
  can read it; `govkit check` makes the same join over every selected kit);
- a control character other than a newline, the `{{` opener, or a `gov:playbook` region marker.

## One-line regions, and section 2

A region between `<!-- one-line -->` and `<!-- /one-line -->` holds rules a reader takes in at a
glance. After substitution, every non-blank line in one must be a `- ` bullet of at most
`ONE_LINE_MAX` characters; a continuation line, an over-length rule, a nested opener or an unclosed
region is a refusal naming the line. The template fences its governing practices this way, and
section 2 around `{{ADOPTER_RULES}}`, which a target answers as a multi-line `[charter]` string:

```toml
[charter]
adopter_rules = """
- Mobile-first: every screen is designed at 375 px before any wider breakpoint.
- Every design starts as a Figma frame, and the code follows the frame.
"""
```

Unanswered, it renders a single `- none` line. The markers survive into the charter, so a reader
can see where the shape applies.

## Nodes — one tag per machine, in every repository

`fleet.toml` beside the engine names every node once: its tag, user, host, the directory its
checkouts sit under, and its machine-level quirks. Gov is the only place a tag is handed out, and the
file ships into every adopter with this kit, so `{{NODE_TABLE}}` renders the same tag for the same
machine everywhere. A new node claims its tag in gov's own checkout, then every repository it works
in re-renders:

```bash
python <prefix>/playbook/render_playbook.py --claim-node --user <user> --host <host> --projects-root <dir>
```

A node's primary tree is `<projects_root>/<checkout_dir>`, where `checkout_dir` is an `[answers]`
key defaulting to `project_name`: a committed answer, never the directory the rendering clone
happens to sit in, so every node renders the same charter.

One user holds one tag. Every reader of the table matches the user alone, so a second row for the
same user, or one user name inside another, is refused: the readers could not tell them apart.
Claiming in gov also means rendering gov's own charter again in the same commit: `govkit update`
never reaches gov.

The claim takes the lowest letter the fleet has not used and refuses a second claim for one identity.
In an installed copy it refuses outright, because the next update would overwrite the edit. A
repository overrides one node's `primary_tree`, `worktree_root` or `variances` under
`[nodes.<tag>]` in its own `deploy.toml`. `--answers worktree_root --user <user>`, or `--node <tag>`,
prints one node's worktree root: that override, else the `worktree_root` the repository states for
every node, else `<primary tree>/.claude/worktrees`. A user or tag the registry does not hold is
refused, and with neither flag no override is read. The render notes, rather than refuses, a `drop_blocks`
member naming a block v4.0 retired, and notes a `## Node registry` the charter carries outside the
region, which readers would take first.

## The role roster

`{{ROLE_ROSTER}}` is filled by the roles kit's own `roster` verb, found through the sibling
resolver as the gate runner is, so this kit names no sibling kit by literal and the roles kit stays
the one reader of role files. The verb's lines arrive verbatim: this engine adds no `- `, cuts
nothing and reorders nothing, and the one-line region grades the result. A missing kit, a verb that
cannot start, a non-zero exit or an empty stdout prints a `render-playbook: ROLE_ROSTER:` line naming
the cause, and the render refuses unless `role_roster` is answered. A role edit that changes the
roster stales the region, which `--check` reports.

## Two namespaces, and neither reads a boolean

`kit:<id>` drops when the target did not select that kit. `when:<name>` drops when the name is a
MEMBER of `drop_blocks`. Membership rather than truthiness is load-bearing: govkit writes every
answer as a quoted string, so a key "answered false" would arrive as the string `false`, read as
true, and leave the block standing.

## `--check` asserts two things, separately

Region parity and placeholder completeness are different questions, and they fail with different
messages. A target whose descriptor declares nothing for a key renders a region that is perfectly in
sync and still tells the agent to invoke a placeholder's name. The comparison normalises line
endings first — this fleet runs `core.autocrlf=true`, and a charter with no `eol` attribute holds
CRLF in the worktree against an LF blob.

Because that comparison is against a FRESH render, a new renderer makes the old region drift. The
descriptor therefore declares a `[[regenerate]]` block, the adopter's own write mode, and govkit's
`update` runs it after landing a new engine unless GOVKIT_RERENDER=0 is exported
(DEPL-aHalvedInstall-3). Without it every renderer change rolled this kit back at every adopter.

## The region reader is this kit's own

The memory-tree kit's region helper raises when no marker pair is present, so it serves neither the
absent-charter nor the charter-without-a-region state. This engine CONFORMS to the marker-region
contract and is a fifth reader in its case table; it does not import that implementation, which
would be the cross-kit edge the contract forbids.

## The layer register and the layer check

`layers.toml` beside the engine is the product's layer register (PLAY-dOrderedCharter-16): one
`[[layer]]` row per layer, with its `tag` (`layer.<seg>(.<seg>)*`), its `kind` (`core`, `optional`
or `expansion`), `of` (the core row an `optional` row belongs to), its `definition`, the extension
points it `declares` and the ones it `uses`, and `homes` for a tool directory with no descriptor. A
top-level `shared` list names the directories of inline-copied primitives, which hold no layer.
An expansion row also registers what it owns: `roles` and `lenses`, by slot and by name
(TOOL-dBoundRoles-1), and `programs`, the item programs its roles act on, each an item tag's second
segment (DEPL-dShippedRelease-23). The loop kit's item check admits a registered role on an item of a
listed program and refuses it on every other. No core row carries any of the three.

Every kit descriptor joins a layer with two keys of its own, so a layer's kits are derived and never
typed in the register:

```toml
layer = "layer.memory"
optional = [{ part = "gen_build_index.py", point = "point.memory.live-column", fallback = "the Landed-unclosed column renders not-installed: drift-audit" }]
```

`optional` is a core kit's declared slot: an edge from the file it names as `part` to a non-core kit
is allowed, its `point` declared by exactly one core row, its `fallback` what the core does when the
component is absent. A `part` is relative to the kit's home; a flat entry, `home = "."` under
`govkit/entries/`, spells a file under the tool root `{prefix}/<file>`, and a part spelling the tool
root literally is a contract red that names the spelling to write.

A slotted site prints its state on one line, one spelling for every site, after the site's own
prefix (PLAY-dOrderedCharter-17): `slot <point> · <state>`, the state `filled` when the optional
kit returned something, `searched-empty` when it ran and found nothing, or
`not-installed: <fallback>` when it is absent, and never an empty result. The `not-installed` line
takes the place of the site's free-worded skip; a site that printed nothing on success prints
`filled` on stderr, so stdout contracts are unchanged, and every site keeps its exit code. A test
suite's arm that needs an absent kit skips with the same line and counts its assertions.

```
python check_layers.py                 # the gate: the contract, the edges and EX-1 over the tree
python check_layers.py --list          # every row, every descriptor and every edge, allowed or red
python check_layers.py --new <tag> --kind <kind> [--of <tag>] --definition <text>
python check_layers.py --fixture [--plant <case>] [--list]
```

The check reds a row the contract refuses, a descriptor with no layer or an unknown one, a tool
directory nothing claims, a core layer with no kit, a point declared by a non-core row or used where
no single core row declares it (EX-1), and every edge from a file a core kit ships to a non-core kit
that no `optional` row allows. Edges are found by kind: `import`, `dynamic`, `probe`, `copy`,
`shell` and `requires-if`. A spelled path `<home>/<rest>` is an edge only when `<rest>` names a
file the tree tracks under that home, or a directory or glob matching one, that no core kit owns; an
empty `<rest>`, or one opening on a variable, names the home itself and stays an edge. A bare kit
name in a shell file is read from the code memory-tree's `scan_shell_lines` leaves, its quoting
carried across lines; a script whose quoting does not balance is read line by line and named on a
`layers:` line. It does not read a path computed at run time, JavaScript, a file no descriptor
claims, a path that names no file the kit ships (a journal under the git directory, an id shaped
like a path, a file a non-core kit writes but does not track), or a bare kit name inside a string or
a here-document, and says so on every run. `--new` appends a row the contract admits and prints the
descriptor key a kit adds to join it. The imports come from memory-tree's `import_walk.py`, and the shell lexer from its `check-arms.py`. The leg is gov's own; `adopt-playbook.sh --selftest` runs every
fixture plant.

## The kit factory

DEPL-dShippedRelease-10. `kit-schema.toml` declares the kit descriptor's top-level keys, one `[[field]]`
row each with its `type` and whether every descriptor carries it, read through
`overlay_rows.read_schema_file`. No row declares `widens` and the kinds register gives `kind.tool-kit` no
`schema` key, so no overlay row may name a kit. A new top-level key owes its row there in the commit that
first writes it, or the gate reads it as unknown. `kit_factory.py` holds the kind's gate, its factory and
two readers:

```
python kit_factory.py --conform                    # the gate, leg `kit conformance`
python kit_factory.py --list                       # every kit, in install order
python kit_factory.py --floor                      # the interpreter floor gov declares
python kit_factory.py --fixture [--plant <case>]   # one planted fault in a throwaway tree
python core.py new tool-kit <name> --layer <tag> --purpose <text>   # the factory, through the kinds register
```

The gate grades every descriptor `check_layers.read_descriptors` returns: a key no field names, a key
every kit carries and this one lacks, a `purpose` that is blank, over one line or past memory-tree's
`PURPOSE_BYTES`, a value off its type, a `records` or `policies` member its registry
has no row for, `version_from.none` on a kit that ships a file, a kit marked `installable = false` that
says no `why_not_installable`, ships a file or declares a leg, and each sibling kit a shipped file names
in a literal `resolve_kit_dir` call against `requires`, `requires_if`, `resolves` and the `optional` rows,
both ways. A sibling goes in `resolves` where the kit still installs and passes its own `[check]` without
it, and in `requires` where it does not. A registry the tree lacks prints one `not graded here` line, so
the leg runs in an adopter; no descriptor at all is a refusal.

What it does not check is a nested key, which the deployer's selfcheck grades in gov, joined to this
schema by that kit's own selftest; the layer and the points, which `check_layers.py` grades, a descriptor
in a `shared` directory of `layers.toml` carrying no layer; whether a purpose describes its kit; whether a
kit lists every record and policy it uses; and a sibling reached by a path literal or a computed home.

`read_kit_rows(root, ids)` answers the descriptors in install order, each kit after what it `requires`,
refusing a cycle by name, and `read_python_floor(root)` answers the interpreter floor gov declares once,
refusing where the declaration is absent or malformed.

## Tags, the index and the resolver

PLAY-dOrderedCharter-19. A tag is `<ns>.<seg>(.<seg>)*`, each segment `[a-z0-9][a-z0-9-]*`, at most 64
bytes; `tag_index.py` compiles it once as `TAG_RE` and `TAG_MAX_BYTES`, and `parse_tag` names the rule a
string breaks. The namespace words are the rows of `namespaces.toml`, each with its `owner`, `layer`,
`source`, `extractor` (`<module>:<function>`), `role`, `purpose-source` and `join-armed-by`, read by
`read_namespaces`. This kit registers `doc` (the charter, the guides, `HYGIENE.md` and
`TEMPLATE-SPEC.md`, a section per `##` heading) and `unit` (each `[[unit]]` row of a kit's
`instructions.toml`, its `scope` values as selector rows, empty and printed `unarmed` until rows land).

PLAY-dOrderedCharter-10 registers eight more, each read from its declaring source by an `extract_<ns>`
function in `tag_index.py` and printed `unarmed` while that source declares nothing: `reader`
(`readers.toml`: `reader.every`, `reader.driver`, `reader.subagent`), `practice` (`practices.toml`),
`level` (`LEVELS` in `instruction_units.py`), `layer` (`layers.toml`), `principle` (`principles.toml`),
`kind` (`kinds.toml`), `kit` (the top-level `id` of every `kit.toml` and `*.kit.toml`, in
`layer.distribution`) and `repo` (`.governance/instructions.toml`'s units). `check` adds the shape check
(every defined tag and selector value in a registered namespace, every segment in shape, at most 64
bytes before any `#`, no name of two or more segments whose first is a namespace word, a registry word
outside the segment shape a red and never a word), the joins (every citation a member; every `reader` and `practice` member
selecting a unit once some unit's `scope` names a tag of its namespace, a unit scoped `reader.every`
selected by every reader since it is in the set every reader loads) and the name-check slot, `point.instruction.name-check`, where the
lexicon's `--tags` grades the same names. A cited span that is the base name of a tracked file is counted
as a file name, never red.

TOOL-dDeclaredLoop-18 registers four more, their extractors beside the eight: `step` and `item` (each
`[[step]]` and `[[item]]` row's `tag` in the loop definition, the loop kit's `loop.toml`, both
`selects`; `step` is armed since TOOL-dDeclaredLoop-1 landed that file, and `item` stays `unarmed` until it
holds an `[[item]]` row), `policy` (`policy.<name>` for each `[[key]]` row of the
policy kit's `catalogue.toml` whose name is all literal segments) and `command` (`command.<id>.<verb>` for
each `[[command]]` row, `verb` and `run`, of a kit descriptor, `unarmed` until a descriptor holds one). A
catalogue name carrying a `<word>` or `*` segment is no member: its literal prefix is one `family` row,
shape-graded, and a citation under it is declared where the policy kit's own row matcher finds a row for
the key, read in process through `policy_value.read_declared_keys`; `check` prints the count on its
`join policy · families` line, and a refused policy read declares nothing. What the family join does not
check: what a placeholder stands for, so `policy.review.<anything>` is declared by `review.<stage>`.

dBoundRoles registers `role` and `field` (TOOL-dBoundRoles-14): `role.<slot>` for each role file of the
roles kit, read through that kit's `check_roles.py --print-tag-rows role` by subprocess, and
`field.<family>.<name>` for each read key of its `READ_FAMILIES`, with `field.stage.<seg>` for each harness
stage key of its `workflows.toml`, folded by the same verb's `stage` mode. `check` adds the role binding
join, each unit's `role.` scope against each role's `rules` both ways, `unarmed` while no unit names a
`role.` selector.

A namespace row may also name `rows`, a `<module>:<function>` resolved as its `extractor` is, and
`overlay_rows.py compose` then reads that kind's gov rows through it, once per blob, a `source` holding
`*` or `?` naming every blob HEAD holds one segment under its directory that it matches
(TOOL-dBoundRoles-81). The `role` row names `tag_index:read_roles_rows`, which runs the roles kit's
`check_roles.py --print-rows role` by subprocess, as the tag index runs `--print-tag-rows`: one row per
role file, tagged `role.<name>`, each front-matter value folded by its `role-schema.toml` shape, a
`list` or `entries` value to a list and a `class` value to a list of its one class. Its `workflow` mode
prints one row per `[[workflow]]` entry, tagged `workflow.<name>`. A file the grammar refuses refuses the
composition, exit 1, naming the file and the verb's line; a glob matching nothing, or a roles kit that
does not resolve, leaves the kind `unarmed`, exit 2. The reader reads and grades nothing: the roles
kit's `check_roles.py` grades a role file and an entry.

TOOL-dTotalRecall-9 registers the memory layer's five, their extractors in `record_extract.py` beside the
registry, reaching memory-tree's modules through `tag_index.load_memory_tree`: `record` (each `[[record-kind]]`
row of memory-tree's `record-kinds.toml` at its row, and one `record` row per record under the memory root, keyed
by its id or its file stem, a kind no definition counts), `section` (each heading of a build record or a spec,
its tag authored, mapped by its kind's `sections` table, or derived as `memory.legacy-anchors` admits),
`feature` (each feature-tag anchor of tracked code and each map dossier's header, armed as an instruction selector by TOOL-dLinkedLibrary-20), `class` (each gotcha
record of kind `class`) and `marker` (each `gov` marker word of tracked text, once per file).

The later namespaces are not registered, so their tags red until the build that arms each adds its row:

| Namespace | Armed by |
|---|---|
| `record` | dTotalRecall |

The index is `<git-common-dir>/gov/index-s<INDEX_SCHEMA>.db`, `tag_index.derive_index_path`'s, one SQLite
file per node shared by every worktree, never committed; a file of another stamp is rebuilt in place inside
one `BEGIN IMMEDIATE` transaction, never unlinked (PLAY-dOrderedCharter-55). Rows are keyed by blob, so a
commit re-parses only the blobs it changed and one blob at two paths is parsed once; a worktree's
uncommitted edits are its own `dirty_path` rows, keyed by `derive_worktree_key`, served to it alone.
Freshness is keyed on the blob, the extractor and the extractor's version, the first 12 hex of the
SHA-256 over its module file and its import closure (`import_walk.derive_module_closure`), ordered by file name
and never by where the checkout lies. The closure is read with the memory-tree the registry's own directory
finds, so a worktree reads another's extractors with that one's own copy of memory-tree and derives the versions
that one derives for itself (TOOL-aFaithfulMirror-1); a registry with no kit beside it, a fixture's, is read with
the running kit's, and a kit that finds none is refused (TOOL-aGoodNeighbour-1). The key is kept in `blob_parsed`, written when a run yields no row too: a newly registered
extractor reads the old blobs, an edited module or helper re-runs its extractors, and a blob that yields nothing is
not read again (PLAY-dOrderedCharter-44). A set of rows is stored once, under `derive_row_key`, a key made from
the rows, their order, the extractor, the blob and, for the names a path gives them, the path. Each version keeps
two ledgers of the sets it is served, `blob_parsed` for `blob_row` and `path_named` for `path_row`, so a version
whose answers are the same adds ledger rows alone (TOOL-aSharedRows-1). Two
worktrees whose extractor bytes differ share the file: a build never deletes a row a live version's ledger names, and
every read reaches the rows through the ledger rows of the reading
worktree's own `{extractor: version}` map, so a worktree is served only what its own extractors gave
(PLAY-dOrderedCharter-51). A read of the whole view starts from that worktree's versions and walks their range of
`path_named`'s primary key, so stored versions it does not derive cost it nothing; a read of one tag or one path
starts from that name's own index (TOOL-aPrunedIndex-1). A build finds a path already named by one seek of
that primary key however many versions are stored,
and a build or overlay with no blob reads no `blob_parsed` (TOOL-aPrunedIndex-2). A tree is fresh under `tree_built(tree, versions)`, `versions` the first 12 hex of the SHA-256 of that map's
sorted `extractor=version` lines and a `conf=<key>` line. The key is the conf's `MEMORY_ROOT` and `CHARTER`
and the kit's path from the repository's root hashed, since they decide which path is the charter, which are
guides and which files are the kit's own: every `path_named` row carries it, every
read joins the reading worktree's own key, and a conf edit, committed or not, is served its own names
(PLAY-dOrderedCharter-70). `gov_tag.py --gc` deletes the ledger rows of every version and every conf key no worktree
`git worktree list` names derives, each read from that worktree's own registry and modules, and the rows no
ledger then names. It skips a
worktree that predates the registry, one holding no `namespaces.toml` at the kit path on disk or in its HEAD
tree, printing `tag-index — skipped: worktree <top> predates <kit>/namespaces.toml` for each; it refuses,
exit 2, when any other cannot be read: the disk lacks a registry its HEAD holds or a `.memory-tree.conf` that
should be there, its own memory-tree kit cannot be found, or its kit lacks a module its registry names
(TOOL-aGoodNeighbour-1). It refuses too when no worktree yields a version (TOOL-aPrunedIndex-4) and when its own kit
sits outside the repository; it prints `tag-index — collected: <n> rows of <m> versions`. A
build that adds a version collects the same dead versions once it has committed, with no lock held while it reads the
worktrees, and prints that line on stderr; where `--gc` would refuse, it prints `tag-index — collected nothing:
<the reason>` and its own answer stands. A build that adds no version, and one that finds only its own versions
stored, reads no worktree. A worktree deleted without `git worktree prune` keeps its rows until it
is pruned. A build clears only the rows that the trees and the gone worktrees' dirty rows it let go of held
and nothing else holds, up to two seeks per released pair against the trees, and up to two scans of
`dirty_path` for each pair no tree holds, and an overlay clears none, keying each edit by the
blob of the very bytes it parses: the rows of an old edit, one a worktree edited again, reverted or
committed over, wait for `--gc`, which alone sweeps the ledgers whole (TOOL-aPrunedIndex-3). A helper imported from another
module is outside that version, so its edit needs `--rebuild`. The file is stamped `user_version` =
`INDEX_SCHEMA`; a file of another stamp is rebuilt from nothing, printing `tag-index — rebuilt: schema
<old> to <new>`. A change to how a version, a conf key or a versions digest is derived moves `INDEX_SCHEMA` too, as
a change of the tables does: each worktree reads its neighbours by its own rule, so two rules sharing one file
would collect each other's rows.
Blobs are read through memory-tree's `tree_lib.read_blobs_at` and the conf through its `id_grammar`, both
reached with the inline `resolve_kit_dir`, as `policy_value.py` reaches the policy kit's `policy.py get`.

`gov_tag.py` is the resolver, standing in for `gov tag`: `show`, `where`, `refs` and `check`, with
`--rebuild`, `--gc`, `--list-positional` and `--fixture --plant <case>`. `check` grades the backticked and
bracketed Markdown spans outside `<MEMORY_ROOT>/builds/` (`resolves`, `retired`, the bare-name rule and
`owned`) and counts what it does not grade. `aliases.toml` maps each positional label that never moved
to its section; `positional-refs.txt`, under `<MEMORY_ROOT>/project/` and never in this kit, keeps the
live positional references as the ledger population `positional-refs`, one row each, its key fields `<path>` TAB
`<ref>` as `--list-positional` prints them, then the count, SHA and disposition (TOOL-dWitnessedBar-18), read and
written through memory-tree's ledger factory; `positional.py list` prints its seed, and a fresh render writes it as
the header and the factory's unarmed line. An unlisted file:line citation in a `<MEMORY_ROOT>/builds/`
record is printed `positional — grandfathered: <path>:<line>` and never red when every line holding
it was written, as `git blame -M` over the working tree reads it, by a commit that does not descend
from the commit that added `positional.py`, since it was written on a branch that never held the check
(PLAY-dOrderedCharter-47, -53). The key is the line's commit, never the file's: a citation appended
to an old record later, or not yet committed, is graded, and a rename keeps each line's first writer. A
saved prompt log, a Markdown file directly under a build's `prompts/` folder whose own `gov:handoff` marker the
roles kit's `extract_unfenced_marker` reads, is frozen at its spawn, so no pin check grades it (TOOL-aScopedCheck-2):
`positional.read_prompt_logs` answers the set, and both `positional.py`, for each of its four citation kinds, and
`writing_practice.py check pinned-facts` pass over every file in it and count `saved prompt logs passed over` in
their summary. Every other file of the folder is graded: a brief, a fold, a file that quotes a marker inside a fence.
A list row for a log is a note, `positional — listed log: <path> <ref> is in a saved prompt log, which no pin check
grades` or `pinned-facts: listed log · <path> · …`: it is not red and not counted as stale, and each check's shrink
drops it. The class is a place and a marker: a record written by hand there with a marker line pasted at its head is
passed over too, and the marker's hashes are the spawn guard's to check. The roles kit is reached through
`tag_index.load_roles_lib`, only when a file of such a folder has a line that opens as a marker does; one with no roles kit
installed is a refusal naming `roles_lib.py`. Every `git grep` here is read by `read_git_grep` in `positional.py`, which
ends a record at a newline alone and raises a failed grep as a refusal, and a file whose lines are joined with
git's numbers is read by `read_tracked_text`, so a Unicode break or a lone carriage return moves no line. The sources that tell a writer what to cite are a query, not a list:
`positional.py producers` prints every line of the directive sources (`PRODUCER_PATHSPECS`: the role and
workflow sources, `skills/`, the charter template and the kits' `.template.` sources) spelling
`file:line`, `path and line` or `<path>:<line>`, a render's lines carried by its `.template.` source.
`positional-producers.txt`, beside it, keeps the hits that direct no line citation as the ledger population
`positional-producers`, one row each, its key fields `<path>` TAB `<line text>` then the count, SHA and disposition,
seeded once by `producers --seed` (`producers --list` prints the seed); a hit is kept later through
`ratchet.py widen positional-producers`, whose widen record holds the reason; the arm's `producers` limb reds a hit
neither kept nor naming `path#symbol` or a blob-pinned line, and a kept row no hit carries
(PLAY-dOrderedCharter-48). Every Markdown reader here, `scan_unfenced`, walks memory-tree's
`tree_lib.unfenced_lines`, so the fence rule is the one the hygiene kit reads; a blob that ends inside a
fence gets an `unclosed` row at the line the fence opens, and `check_unclosed` reds it as
`<path>:<line> · unclosed fence ·`, or prints `unclosed fence, frozen record, printed` under
`<MEMORY_ROOT>/builds/` (PLAY-dOrderedCharter-68). The `tags` leg runs `check`; the user page is `help/tags.md`.

PLAY-dOrderedCharter-22 adds the `purpose` arm to `check`. Each registry row's `owner` names a build of
the chain registry, `memory/project/chain.toml` (one `[[build]]` row per build, its `slug` and its
`purpose`), and its `purpose-source` grades the namespace's members: `<path>` a tracked file, read
path-only; `<path>#<field>` a field each member's row carries in a `.toml` file or an assignment in a
`.py` file; `#<field>` a field each member's own file carries, `h1` being a Markdown file's first `# `
line. A source the tree does not hold yet is printed `pending` and never graded. An `owner` the chain
registry does not hold is printed `owner '<owner>' · unarmed` and never red, as is a native class of
such an owner (PLAY-dOrderedCharter-78). Where the conf declares
the design (`DESIGN_RECORD`, `DESIGN_BASELINE`, `DESIGN_VIEW`, `DESIGN_NODES`), the chain registry's
slugs are joined both ways with the design view's builds, and a row with no `purpose` is legal only for a
build the baseline already names; with those keys blank `check` prints that there is no chain to read.

## Edges, their registry and their parser

PLAY-dOrderedCharter-24. `edges.toml` is the edge-type registry: one `[[edge]]` row per type of one
closed set, with `type`, `inverse`, `from`, `to`, `pin` (`none`, `tag` or `clause`), `status`
(`declared` or `derived`) and `declared-at`, read by `edge_grammar.read_edge_types`. It holds P33's
twelve declared types and the derived `cites`; an inverse is derived from its row by
`derive_inverse_edges`, never declared. A row's `to` names namespace words, `any` (every registered
namespace and every native id) or `selects` (every namespace whose `namespaces.toml` row has
`role = "selects"`), so a later selector namespace needs no edit here; a word not registered yet admits
nothing. At a Markdown site an edge is a column-0 line `**Edges:** type=target[,target]`, one per type;
`parse_edge_lines` walks memory-tree's `tree_lib.unfenced_lines` and names every malformed line in one
refusal, and `parse_edge_target` classifies a target as `tag`, `pinned-tag`, `section`, `id`, `id#tag`
or `pinned-id`. `check_edges` reds an unregistered type, a declared inverse or `cites`, a target outside
its row's `to` and a pin on a `pin = "none"` row. `edge_grammar.py --list`, `--parse <file>` and
`--fixture --plant <case>` are its CLI, and the selftest runs every plant. A pin's hash is
`design_lib.derive_pin_hash`, memory-tree's one normaliser, which `derive_clause_hash` calls.

PLAY-dOrderedCharter-28 adds the memory plan's twelve types (`serves`, `made-by`, `caused-by`, `follows`,
`answers`, `runs-in`, `carries`, `carries-clause`, `pinned-at`, `reads`, `writes`, `promoted-from`),
widens `decides` and `after`, and gives a row an optional `writer`: `promoted-from`'s is
`instructions.edit`, so the type read at any other site is red. `edges.toml`'s `[[trailer]]` rows map each
commit trailer key to its type, read by `read_trailer_keys`; a row with no `type` (`Gov-Transition`,
`Gov-Policy`, `Red-fix`, TOOL-dDeclaredLoop-23) registers a key that carries a value and no edge, which
`read_trailer_keys` passes over while still refusing a key two rows name, and which memory-tree's
`commit_trailers.read_commits`, the one trailer reader, reads beside the typed keys, refusing a key no
row registers. `namespaces.toml`'s `[[native]]` rows
register the native-id classes, `family-id` (pattern `id_grammar:grammar_for`, resolver `corpus_ids.py
--print-defined-ids`), `clause-id` (pattern `design_lib:_CL`, resolver `read_design_view`) and `commit`
(pattern `commit_trailers:SHA_RE`, the full sha, resolver `commit_trailers.py --print-commits`), read by
`read_native_classes`; `gov_tag.py check` prints each with its owner and population
(`check_native_classes`). A pinned tag is legal only where a row's `pin` is `tag` and resolves when some
committed revision of its unit's text hashes to it (`read_text_history` over `tree_lib.read_blobs_at`);
a pinned clause id only where `pin` is `clause` (`carries-clause`, `caused-by`, `implements`), resolving against every committed revision of the
design view, the baseline's included. One adapter per site reads edges: `check_header_edges`
(memory-tree's one header reader, `tree_lib.read_header_edges`: `**Serves:**` through
`tree_lib.read_bindings`, an untyped record's column-0 `**Caused-by:**` and `**Made-by:**`, a typed
record's `- **Caused-by:**` and `- **Made-by:**` fields; its targets graded by `check_site_targets`, a key
given twice one refusal), `read_section_edges`,
`read_unit_edges`, `read_note_refs`, `read_trailer_edges`, `read_handoff_edges` (the roles kit's
`MARKER_RE`) and `read_carries_edges` (`design_lib.parse_binding_lines`, the carries line's one parser).
`resolve_edge` resolves one target; `--check [--base <rev>]` runs every adapter over the tree and the
trailers since the compare base, and is the `edges` leg of the `tags` pack. It does not grade an edge's
`from`, since no source namespace is registered; an `id#tag` target resolves through the section
reader `record show` runs, memory-tree's `record_find.read_section` (TOOL-dTotalRecall-9 S5), and `gov_tag.py
show <id>#<tag>` prints the same section; a `serves` id no spec defines is counted, check 21's verdict.

## The code record

`code_record.py` derives what a tree's code defines, calls, invokes and registers (TOOL-dTotalRecall-8), one text
per tree, read from the blobs git tracks and cached in the one index file beside the tag index. It is the core's
answer to "who calls this" and "what does this file define"; the codebase map's `symbols.json` stays the
optional map's own.

```bash
python <prefix>/playbook/code_record.py --check                    # the leg `code record`: the cached text re-derived
python <prefix>/playbook/code_record.py --dump [--tree <rev>]      # the text itself
python <prefix>/playbook/code_record.py neighbourhood <path>...    # definitions, callers, callees, tests, siblings
python <prefix>/playbook/code_record.py --time [--tree <rev>]      # one cold derivation: seconds, bytes, facts
python <prefix>/playbook/code_record.py --fixture adopter          # the adopter-scale repository, then --time there
```

The text is UTF-8, LF-ended, its paths sorted, a TAB between cells. An ordinal is a line's place, from 0, among the
`f` and `d` lines, so an `f` line's is its module's own:

```
code-record 1	<extractors>	<languages>
f	<path>                                 a code file
i	<module>[:<name>,…] …                  its imports, for a shell file the files it sources
d	<depth>[C]	<name>	<line>-<end>	<hash12>   a definition, C a class, its depth under its file
c	<ordinal> …                            calls out of the f or d line above
m	<name> …                               mentions out of it
x	<ordinal> …                            files it invokes
r	<leg or kit>	<ordinal>                  a registry edge
a	<language>	<ambiguous>/<sites>          that language's edges ship as mentions
s	<path>	<reason>                        a skipped input
```

A Python call resolves through its enclosing definitions, its module, its imports and, for a method, the class it
is called on and that class's bases; one that reaches nothing is a mention where some Python definition carries its
name. A shell word or a JavaScript call resolves in its own file, then in the files it sources, then in its kit,
and one with two candidates at the first level holding any is ambiguous: past 10% of a language's sites, that
language's edges all ship as mentions and an `a` line says so. A reader in Python calls `derive_code_record(root)`,
whose `code_row`, `code_file`, `code_edge` and `code_meta` also answer what the text leaves to the listing: tests,
kits and a call's line.

`memory.code-languages` says which extractors read the tree; under a ctags value a missing ctags is exit 2 naming
the key. `linguist-vendored` and `linguist-generated` paths are left out by the tree's own `.gitattributes`, and
binary, LFS, oversized and unparsed files leave an `s` line. A derivation past its time ceiling prints `degraded`,
exits 2 and is never cached; its reader uses `git grep`. A cached text that differs from its derivation is red, and
deleting the index costs one rebuild.

The header's `languages` cell names each definition-carrying extension no extractor reads as `none:<ext>`, so a Go
file under `builtin` reads `python,shell,javascript,none:go`, and a reader falls back to `git grep` for it. A ctags
value needs Universal Ctags: a ctags whose `--version` fails or names another build stops the run naming the key, and
ctags runs with `--options=NONE` in a scratch directory with `CTAGS` and `ETAGS` dropped, so no option file or
variable of the adopter's adds to it. A ctags overload is a row of its own, keyed `#2`, `#3` in line order. The user
page is `help/code-languages.md` in gov.

`gov_code.py` is the record's reader for an agent (TOOL-dLinkedLibrary-14): `show`, `callers` and `tests` of one
definition, `where` for a whole word over the tracked files, and `map [<kit>]` for the code by kit, each reading
`derive_code_record` in process. On a degraded record, or a file whose `none:<ext>` the `languages` cell holds,
`show`, `callers` and `tests` name why and fall to `where`, one `git grep` that carries the `scan_words_py` block
inline. The user page is `help/code.md` in gov.

`code_enrich.py` gives each definition a purpose (TOOL-dLinkedLibrary-15), and `show` ends its line with it: the
first sentence of its docstring or header comment, cached per blob in the index, else the second source
`memory.code-enrich` names, a slot of `code-purposes.tsv` keyed to the body hash by default, stale once the hash
moves. `pending --brief` prints an agent's task over the definitions with none, `write <file>` is the slots' one
writer, and the `code-purpose-pending` population, rendered by `--write` and joined both ways by `--check`, holds
the definitions still without one. A row the working list lacks, such as one a `merge=ours` merge dropped, is
rendered with the values the compare base holds for its key, so a committed merge or `push-main.sh --prepare`
re-dates no row nobody changed; only a key that base lacks takes HEAD's sha (TOOL-dHeldStamp-1). A render during a
merge still in progress reads the fork point as its base and stamps HEAD's sha on a row main added after it
(TOOL-dHeldStamp-2). The user page is `help/code.md` in gov.
